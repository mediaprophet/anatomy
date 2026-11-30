import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { parseArgs } from 'node:util';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const sha256 = (bytes) => createHash('sha256').update(bytes).digest('hex');
const utf8 = new TextDecoder('utf-8', { fatal: true });
const crcTable = Uint32Array.from({ length: 256 }, (_, entry) => {
  for (let bit = 0; bit < 8; bit++) entry = (entry >>> 1) ^ ((entry & 1) ? 0x82f63b78 : 0);
  return entry;
});

function crc32c(bytes, zeroOffset = -4) {
  let crc = 0xffffffff;
  for (let index = 0; index < bytes.length; index++) {
    const byte = index >= zeroOffset && index < zeroOffset + 4 ? 0 : bytes[index];
    crc = (crc >>> 8) ^ crcTable[(crc ^ byte) & 255];
  }
  return (crc ^ 0xffffffff) >>> 0;
}

// Only the definite-length CBOR types used by the typed CBLD dictionary are needed here.
function readDictionary(body) {
  let cursor = 0;
  function read(depth) {
    assert(depth < 20 && cursor < body.length, 'incomplete CBLD dictionary');
    const head = body[cursor++];
    const major = head >> 5;
    const info = head & 31;
    if (major === 7 && info === 22) return null;
    const width = info < 24 ? 0 : [1, 2, 4, 8][info - 24];
    assert(width !== undefined && cursor + width <= body.length, 'invalid CBLD argument');
    let value = BigInt(width === 0 ? info : 0);
    for (let index = 0; index < width; index++) value = (value << 8n) + BigInt(body[cursor++]);
    if (major === 0) return value;
    assert(value <= BigInt(body.length), 'out-of-bounds CBLD length');
    const count = Number(value);
    if (major === 3) {
      assert(cursor + count <= body.length, 'truncated CBLD text');
      const text = utf8.decode(body.subarray(cursor, cursor + count));
      cursor += count;
      return text;
    }
    if (major === 4) return Array.from({ length: count }, () => read(depth + 1));
    assert(major === 5, `unsupported CBLD type ${major}`);
    const fields = new Map();
    for (let index = 0; index < count; index++) {
      const key = read(depth + 1);
      assert(typeof key === 'string' && !fields.has(key), 'invalid CBLD map key');
      fields.set(key, read(depth + 1));
    }
    return fields;
  }
  const decoded = read(0);
  assert(cursor === body.length && decoded instanceof Map, 'invalid CBLD envelope body');
  return decoded;
}

function inspectLeaf(leaf) {
  assert(leaf.length >= 64 && leaf.subarray(0, 4).equals(Buffer.from('10d\0')));
  assert.equal(leaf.readUInt16LE(4), 2, '10D v2 required');
  assert.equal(crc32c(leaf, 52), leaf.readUInt32LE(52), '10D checksum mismatch');
  const table = leaf.readUInt32LE(56);
  const count = leaf.readUInt32LE(60);
  assert(count && table + count * 24 <= leaf.length, 'invalid 10D section table');
  const sections = new Map();
  for (let index = 0; index < count; index++) {
    const row = table + index * 24;
    const kind = leaf[row];
    const start = leaf.readUInt32LE(row + 4);
    const end = start + leaf.readUInt32LE(row + 8);
    assert(end <= leaf.length && !sections.has(kind), 'invalid 10D section bounds');
    sections.set(kind, leaf.subarray(start, end));
  }
  const identity = sections.get(15);
  assert(identity?.subarray(0, 4).toString() === 'MID2', 'missing typed identity');
  assert(identity.length >= 112 && (identity.length - 112) % 48 === 0);
  const fields = [];
  const lexicon = new Map();
  let nquins = 0;
  for (let row = 112; row < identity.length; row += 48) {
    const kind = identity.readUInt16LE(row + 8);
    const section = sections.get(identity.readUInt32LE(row + 20));
    const offset = Number(identity.readBigUInt64LE(row + 28));
    const size = Number(identity.readBigUInt64LE(row + 36));
    assert(section && offset + size <= section.length, 'invalid typed field pointer');
    const bytes = section.subarray(offset, offset + size);
    const tag = bytes.subarray(0, 4).toString('ascii');
    fields.push({ kind, tag, bytes: size });
    if (kind !== 0x0305) continue;
    assert(tag === 'CBLD' && size >= 16 && bytes.readUInt32LE(8) === size - 16, 'invalid CBLD envelope');
    assert.equal(crc32c(bytes.subarray(16)), bytes.readUInt32LE(12), 'CBLD checksum mismatch');
    const graph = readDictionary(bytes.subarray(16));
    nquins += graph.get('nquins').length;
    for (const entry of graph.get('lexicon')) {
      const iri = entry.get('iri_utf8');
      const id = entry.get('term_hash').toString(16).padStart(16, '0');
      assert(!lexicon.has(id) || lexicon.get(id) === iri, 'conflicting semantic hash');
      lexicon.set(id, iri);
    }
  }
  const provenance = [...sections.values()].find(bytes => bytes.subarray(0, 4).toString() === 'PRV1');
  let licence = null;
  let provenanceMetadataBytes = 0;
  if (provenance?.length >= 80 && provenance.readUInt16LE(4) === 2) {
    const start = 80 + provenance.readUInt32LE(56) + provenance.readUInt32LE(60);
    const end = start + provenance.readUInt32LE(64);
    assert(end <= provenance.length, 'invalid PRV1 licence range');
    assert.equal(crc32c(provenance.subarray(80, 80 + provenance.readUInt32LE(56))), provenance.readUInt32LE(8), 'PRV1 source checksum mismatch');
    licence = utf8.decode(provenance.subarray(start, end));
    provenanceMetadataBytes = provenance.readUInt32LE(72);
  }
  assert(fields.some(entry => entry.kind === 0x0306 && entry.tag === 'HOLO'), 'missing HOLO field');
  return { fields, provenancePresent: Boolean(provenance), licence, provenanceMetadataBytes, lexicon: Object.fromEntries(lexicon), nquins };
}

const { positionals, values } = parseArgs({ allowPositionals: true, options: { 'extract-q42': { type: 'string' } } });
const [kitDir, bundlePath, leafKey, stagedLeafPath, ...expectedIris] = positionals;
assert(stagedLeafPath, 'Usage: node review_hmc_members.mjs <Qualia pkg> <HMC> <member key> <staged leaf> [expected CBLD IRI ...] [--extract-q42 <new file>]');
const kit = await import(pathToFileURL(join(kitDir, 'qualia.js')).href);
const wasm = readFileSync(join(kitDir, 'qualia_bg.wasm'));
kit.initSync({module: wasm});
const bundle = readFileSync(bundlePath);
const entries = kit.list_hmc_bundle_entries_wasm(bundle);
const member = (key) => Buffer.from(kit.read_hmc_bundle_entry_wasm(bundle, key));
const leaf = member(leafKey);
assert(leaf.equals(readFileSync(stagedLeafPath)), 'HMC member differs from staged .10d');
const inspection = inspectLeaf(leaf);
assert(inspection.provenancePresent && inspection.licence, 'missing embedded leaf provenance or licence');
const present = new Set(Object.values(inspection.lexicon));
assert(present.size > 0, 'missing CBLD lexicon');
for (const iri of expectedIris) assert(present.has(iri), `missing CBLD identity ${iri}`);
const semantic = entries.find(entry => entry.key === 'semantic_model.q42');
assert(semantic, 'missing embedded semantic model');
const model = member(semantic.key);
if (values['extract-q42']) writeFileSync(values['extract-q42'], model, { flag: 'wx' });
console.log(JSON.stringify({
  bundleSha256: sha256(bundle), leafKey, leafSha256: sha256(leaf),
  admissionWasmSha256: sha256(wasm), entries: entries.map(entry => ({ ...entry, sha256: sha256(member(entry.key)) })),
  semanticModelSha256: sha256(model), inspection,
}, null, 2));
