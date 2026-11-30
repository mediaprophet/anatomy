"""Inspect the sealed cervical HOLO payloads and export meshless audit fixtures."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import struct

from author_cervical_hmc import LEVELS


def crc32c(data):
    value = 0xffffffff
    for byte in data:
        value ^= byte
        for _ in range(8):
            value = (value >> 1) ^ (0x82f63b78 if value & 1 else 0)
    return value ^ 0xffffffff


def read_sections(data):
    if len(data) < 64 or data[:6] != b'10d\0\2\0':
        raise ValueError('Expected a 10D v2 container')
    whole_crc, table, count = struct.unpack_from('<3I', data, 52)
    if crc32c(data[:52] + bytes(4) + data[56:]) != whole_crc:
        raise ValueError('Invalid 10D file checksum')
    end = table + count * 24
    if table < 64 or end > len(data):
        raise ValueError('Invalid 10D table range')
    sections = {}
    for kind, tier, reserved, offset, size, stride, items, checksum in struct.iter_unpack(
            '<BBH5I', data[table:end]):
        if reserved or offset < end or offset + size > len(data) or kind in sections:
            raise ValueError('Invalid 10D section descriptor')
        payload = data[offset:offset + size]
        if crc32c(payload) != checksum:
            raise ValueError('Invalid 10D section checksum')
        sections[kind] = (tier, stride, items, payload)
    return sections


def digest(data):
    return sha256(data).hexdigest()


def holo_record(sections):
    identity = sections[15][3]
    header_size, declared, count = struct.unpack_from('<HIH', identity, 6)
    if identity[:4] != b'MID2' or header_size != 112 or declared != len(identity) or declared != 112 + 48 * count:
        raise ValueError('Invalid typed field manifest')
    candidates = [identity[index:index + 48] for index in range(header_size, declared, 48)
                  if struct.unpack_from('<H', identity, index + 8)[0] == 0x0306]
    if len(candidates) != 1:
        raise ValueError('Expected one typed HOLO payload')
    record = bytearray(candidates[0])
    section, offset, length = struct.unpack_from('<I4xQQ', record, 20)
    payload = sections[section][3][offset:offset + length]
    if section != 8 or len(payload) != length or length < 64 or payload[:4] != b'HOLO':
        raise ValueError('Invalid HOLO field payload range')
    body_crc, header_crc = struct.unpack_from('<2I', payload, 56)
    if crc32c(payload[:60]) != header_crc or crc32c(payload[64:]) != body_crc:
        raise ValueError('Invalid HOLO checksum')
    isolated = bytearray(identity[:header_size]) + record
    struct.pack_into('<IH', isolated, 8, len(isolated), 1)
    struct.pack_into('<Q', isolated, header_size + 28, 0)
    return bytes(isolated), payload


def meshless_fixture(data, sections, identity, holo):
    # Retain PROV verbatim and remap the MID2 reference to the exact HOLO bytes.
    # Mesh, mesh-dependent fields, and the procedural preview header are absent.
    retained = [(7, sections[7][3]), (8, holo), (15, identity)]
    out = bytearray(data[:64]) + bytearray(24 * len(retained))
    struct.pack_into('<3I', out, 52, 0, 64, len(retained))
    for index, (kind, payload) in enumerate(retained):
        out.extend(bytes((-len(out)) % 64))
        struct.pack_into('<BBH5I', out, 64 + index * 24, kind, 3, 0,
                         len(out), len(payload), 0, 0, crc32c(payload))
        out.extend(payload)
    out.extend(bytes((-len(out)) % 64))
    struct.pack_into('<I', out, 52, crc32c(out))
    stored = read_sections(bytes(out))
    if set(stored) != {7, 8, 15} or holo_record(stored)[1] != holo:
        raise ValueError('Audit fixture changed the HOLO payload')
    return bytes(out)


def check(asset, expected_hash, out):
    data = asset.read_bytes()
    if digest(data) != expected_hash:
        raise ValueError(f'{asset.name} differs from the verified package export')
    sections = read_sections(data)
    identity, holo = holo_record(sections)
    version, flags, segments, waves, maximum_order, steps, _, lens_kind = struct.unpack_from('<4H4B', holo, 4)
    if (version, flags, segments, waves, lens_kind, len(holo)) != (1, 0, 1, 0, 0, 128):
        raise ValueError(f'Unexpected HOLO representation in {asset.name}; inspect before classifying')
    x0, y0, z0, x1, y1, z1 = struct.unpack_from('<6f', holo, 16)
    parameters = LEVELS[asset.stem]
    x_lateral, z_lateral = parameters[8:10]
    seeds = {'vertebral': (0, parameters[5]), 'left-transverse': (x_lateral, z_lateral),
             'right-transverse': (-x_lateral, z_lateral)}
    axes = {}
    for name, (x, z) in seeds.items():
        if not (x0 < x < x1 and z0 < z < z1 and y0 < 0 < y1):
            raise ValueError(f'{asset.name} {name} axis is outside the proxy interior')
        axes[name] = {'xz': [x, z], 'proxyEntryExitY': [y0, y1], 'openInBoxProxy': False}
    fixture = meshless_fixture(data, sections, identity, holo)
    (out / asset.name).write_bytes(fixture)
    return {'leaf': asset.name, 'sourceSha256': expected_hash, 'fixtureSha256': digest(fixture),
            'holoPayloadSha256': digest(holo), 'holoSegments': segments, 'wavefields': waves,
            'maxHarmonicOrder': maximum_order, 'raymarchStepLimit': steps, 'proxyLensKind': lens_kind,
            'proxyBounds': [[x0, y0, z0], [x1, y1, z1]], 'foramina': axes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('exports', type=Path)
    parser.add_argument('topology_report', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    topology = json.loads(args.topology_report.read_text(encoding='utf-8-sig'))
    hashes = {row['name']: row['sha256'] for row in topology if row['passed']}
    fixtures = args.output / 'fixtures'
    fixtures.mkdir(parents=True)
    leaves = [check(args.exports / f'{level}.10d', hashes[f'{level}.10d'], fixtures)
              for level in LEVELS]
    (fixtures / 'index.html').write_text(
        '<!DOCTYPE html><meta charset="utf-8"><title>Cervical HOLO audit</title>'
        '<canvas id="audit" width="768" height="768" style="width:768px;height:768px"></canvas>',
        encoding='utf-8')
    (args.output / 'holo-payloads.json').write_text(json.dumps({
        'schema': 'qualia.anatomy.cervical-holo-audit/v1',
        'scope': 'Sealed field payload and synthetic proxy intersection checks',
        'proxyAxesObstructed': sum(len(row['foramina']) for row in leaves),
        'referenceHarmonicCutoffs': [2, 4, 8, 12],
        'fieldOnlyLodRenderVerified': False,
        'leaves': leaves,
    }, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
