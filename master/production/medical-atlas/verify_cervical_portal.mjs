import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { createHash } from 'node:crypto';
import { createReadStream } from 'node:fs';
import { mkdir, mkdtemp, readFile, stat, writeFile } from 'node:fs/promises';
import { createServer } from 'node:http';
import { extname, join, relative, resolve, sep } from 'node:path';
import { setTimeout as delay } from 'node:timers/promises';
import { modes, solvePose, transformPoint } from './cervical-poses.mjs';

const [exportPath, qualiaPath, receiptPath, chrome, auditMode, cataloguePath] = process.argv.slice(2);
if (!chrome) throw new Error('Use: node verify_cervical_portal.mjs EXPORT_DIR QUALIA_DOCS RECEIPT_DIR CHROME|--poses-only [--holo-audit|--bundle-stream-audit] [CATALOGUE_JSON]');
const assetRoot = resolve(exportPath);
const docsRoot = resolve(qualiaPath);
const wasmOverride = process.env.CERVICAL_QUALIA_WASM_DIR;
const destination = resolve(receiptPath);
const holoAudit = auditMode === '--holo-audit';
const bundleAudit = auditMode === '--bundle-stream-audit';
const catalogueOverride = bundleAudit && cataloguePath ? resolve(cataloguePath) : null;
const forceWebGpu = bundleAudit || (holoAudit && process.env.CERVICAL_AUDIT_WEBGPU === '1');
const scene = holoAudit || bundleAudit ? null : JSON.parse(await readFile(join(assetRoot, 'cervical-motion.json'), 'utf8'));
await mkdir(destination, { recursive: true });
const pivotChecks = scene ? await verifyPivots(scene) : 0;
if (chrome === '--poses-only') {
  console.log(`${pivotChecks} cervical joint pivot checks passed`);
  process.exit(0);
}

const mime = {
  '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript',
  '.json': 'application/json', '.wasm': 'application/wasm',
};
async function verifyPivots(scene) {
  const rest = new Map(scene.parts.map(part => [part.id, part]));
  const delta = (a, b) => a.map((v, i) => v - b[i]);
  let count = 0;
  for (const mode of Object.keys(modes)) {
    for (const selected of ['all', ...scene.parts.filter(part => part.parent).map(part => part.id)]) {
      for (let sample = -10; sample <= 10; sample++) {
        const intensity = sample / 10;
        const poses = solvePose(scene, mode, intensity, selected);
        assert.deepEqual(poses.get('c7').position, rest.get('c7').origin);
        for (const part of scene.parts.filter(part => part.parent)) {
          const child = poses.get(part.id);
          const parent = poses.get(part.parent);
          const fromParent = transformPoint(parent, delta(part.pivot, rest.get(part.parent).origin));
          const fromChild = transformPoint(child, delta(part.pivot, part.origin));
          assert(Math.hypot(...delta(fromChild, fromParent)) < 1e-12, `Pivot drift at ${part.id}`);
          const expected = selected === 'all' || selected === part.id ? intensity * part.motion[modes[mode]] : 0;
          assert.equal(child.localDegrees, expected);
          count++;
        }
      }
    }
  }
  await writeFile(join(destination, 'cervical-pose-checks.json'), JSON.stringify({
    testedModes: Object.keys(modes), sampleCountPerModeAndSelection: 21,
    jointSelections: 7, pivotChecks: count, pivotToleranceCm: 1e-12, passed: true,
  }, null, 2) + '\n');
  return count;
}

async function auditHolo(command, evaluate, screenshot, url, browserVersion) {
  await command('Page.navigate', { url: url + '/index.html' });
  for (let attempt = 0; attempt < 30; attempt++) {
    if (await evaluate('!!document.querySelector("#audit")')) break;
    await delay(100);
  }
  await evaluate(`(async () => {
    const qualia = await import('/qualia/js/qualia-shell.js');
    const { portal, canvas } = await qualia.loadQualiaPortal(document.querySelector('#audit'), {
      anatomyBackend: ${forceWebGpu ? '"webgpu"' : 'undefined'},
      allowWebGl2: true, requireBodyRenderer: true,
    });
    if (!portal) throw new Error('QualiaPortal unavailable');
    qualia.startPortalLoop(canvas);
    window.fieldAudit = {
      load: async id => {
        const response = await fetch(id + '.10d');
        if (!response.ok) throw new Error('Missing audit fixture ' + id);
        const bytes = new Uint8Array(await response.arrayBuffer());
        let scene;
        let standalone;
        try { standalone = portal.load_10d(bytes); }
        catch (error) { standalone = { error: String(error) }; }
        try { scene = portal.load_scene_assets([{id, bytes, r:0.78, g:0.76, b:0.68, a:1}]); }
        catch (error) { scene = { error: String(error) }; }
        portal.set_camera(0, 1.35, 2.9);
        return { scene, standalone };
      },
      receipt: () => portal.scene_render_receipt(),
    };
  })()`);
  const results = [];
  let cases;
  try {
    cases = JSON.parse(await readFile(join(assetRoot, 'field-cases.json'), 'utf8'));
  } catch (error) {
    if (error.code !== 'ENOENT') throw error;
    cases = Array.from({length: 7}, (_, index) => ({id: 'c' + (index + 1)}));
  }
  for (const {id, fixtureSha256, harmonicCutoff, segmentCount} of cases) {
    const fixtureDigest = createHash('sha256').update(await readFile(join(assetRoot, id + '.10d'))).digest('hex');
    if (fixtureSha256) assert.equal(fixtureDigest, fixtureSha256, `Field fixture digest differs for ${id}`);
    const loaded = await evaluate(`window.fieldAudit.load(${JSON.stringify(id)})`);
    let render;
    for (let attempt = 0; attempt < 30; attempt++) {
      await delay(100);
      render = await evaluate('window.fieldAudit.receipt()');
      if (render.success || loaded.scene.error) break;
    }
    await screenshot(`qualia-meshless-${id}`);
    const matchingStandaloneField = harmonicCutoff === undefined ? undefined : Boolean(
      loaded.standalone.vertex_count === 8 * segmentCount && loaded.standalone.triangle_count === 12 * segmentCount &&
      loaded.standalone.field_representation === 'HolographicMultiSegmentField' &&
      loaded.standalone.holo_segment_count === segmentCount && loaded.standalone.active_harmonic_order === harmonicCutoff);
    const matchingSceneField = harmonicCutoff === undefined ? undefined : Boolean(
      render.success && render.vertex_count === 8 * segmentCount && render.index_count === 36 * segmentCount);
    results.push({ id, loaded, render, harmonicCutoff, segmentCount, matchingStandaloneField, matchingSceneField,
                   boxProxy: render.success && render.vertex_count === 8 && render.index_count === 36,
                   fixtureSha256: fixtureDigest });
  }
  const wasm = join(wasmOverride || join(docsRoot, 'pkg/qualia'), 'qualia_bg.wasm');
  const wasmSha256 = createHash('sha256').update(await readFile(wasm)).digest('hex');
  const backend = await evaluate('window.__qualiaAnatomyInit');
  const proxyRenders = results.filter(result => result.boxProxy).length;
  const standaloneProxies = results.filter(result => result.loaded.standalone.vertex_count === 8 &&
                                                      result.loaded.standalone.triangle_count === 12).length;
  const matchedStandaloneFields = results.filter(result => result.matchingStandaloneField).length;
  const matchedSceneFields = results.filter(result => result.matchingSceneField).length;
  await writeFile(join(destination, 'qualia-meshless.json'), JSON.stringify({
    browserVersion, wasmSha256, backend, proxyRenders, standaloneProxies, matchedStandaloneFields, matchedSceneFields, results,
  }, null, 2) + '\n');
  console.log(JSON.stringify({ browserVersion, proxyRenders, standaloneProxies, matchedStandaloneFields, matchedSceneFields }));
}
async function auditBundleStreaming(command, evaluate, screenshot, url, browserVersion) {
  await command('Page.navigate', { url: url + '/element-index.json' });
  for (let attempt = 0; attempt < 30; attempt++) {
    if (await evaluate('location.pathname === "/element-index.json" && document.readyState === "complete"')) break;
    await delay(100);
  }
  const audit = await evaluate(`(async () => {
    const {loadQualiaPortal, startPortalLoop} = await import('/qualia/js/qualia-shell.js');
    document.body.replaceChildren();
    const canvas = document.createElement('canvas');
    canvas.width = canvas.height = 640;
    document.body.append(canvas);
    const loaded = await loadQualiaPortal(canvas, {anatomyBackend:'webgpu', requireBodyRenderer:true});
    const {portal, mod} = loaded;
    if (!portal?.load_hmc_mesh) throw new Error('Qualia HMC loader unavailable');
    portal.set_camera(0, 1.20, 3.0);
    startPortalLoop(loaded.canvas);
    const catalogue = await (await fetch('./element-index.json')).json();
    window.streamAudit = {
      select: async element => {
        const response = await fetch(element.bundleUri);
        if (!response.ok) throw new Error('Bundle unavailable ' + element.elementId);
        const buffer = await response.arrayBuffer();
        const hash = await crypto.subtle.digest('SHA-256', buffer);
        const digest = Array.from(new Uint8Array(hash), b => b.toString(16).padStart(2,'0')).join('');
        if (digest !== element.bundleSha256) throw new Error('Bundle digest differs ' + element.elementId);
        const bytes = new Uint8Array(buffer);
        const selected = portal.load_hmc_mesh(bytes, element.memberKey);
        const replay = portal.load_hmc_mesh(bytes, element.memberKey);
        let missingMember;
        try { portal.load_hmc_mesh(bytes, 'outputs/nonexistent.10d'); }
        catch (error) { missingMember = String(error); }
        let section;
        if (element.sectionMemberKey) {
          try {
            const extract = key => mod.read_hmc_bundle_entry_wasm(bytes, key);
            const descriptor = JSON.parse(new TextDecoder().decode(extract(element.sectionMemberKey)));
            if (descriptor.source_sha256 !== element.leafSha256) throw new Error('Section descriptor has a different source leaf');
            const result = portal.set_section_plane(extract(element.memberKey), new Float64Array(descriptor.plane_abcd), descriptor.slab_thickness_m);
            const resolvedPicks = descriptor.pick_groups.map(group => {
              const {instance_slot, semantic_id_hex, surface_region, iri} = group;
              const reverse = portal.section_picks_for_iri(iri);
              return {
                iri,
                resolves: portal.section_iri_for_pick(instance_slot, semantic_id_hex, surface_region) === iri,
                reversible: reverse.some(pick => pick.instance_slot === instance_slot && pick.semantic_id_hex === semantic_id_hex && pick.surface_region === surface_region),
              };
            });
            const countsMatch = result.cut_wall_triangles === descriptor.cut_wall_triangles && result.lumen_triangles === descriptor.lumen_triangles;
            const invalidTupleRejected = portal.section_iri_for_pick(0xffffffff, '0000000000000000', 0) === '';
            section = {
              result, countsMatch, resolvedPicks, invalidTupleRejected,
              passed: resolvedPicks.length > 0 && resolvedPicks.every(pick => pick.resolves && pick.reversible) && countsMatch && invalidTupleRejected,
            };
          } catch (error) {
            section = {passed: false, error: String(error)};
          }
        }
        return { digest, selected, replay, missingMember, section };
      }
    };
    return {elements: catalogue.elements, continueOnElementError: catalogue.continueOnElementError === true};
  })()`);
  const results = [];
  for (const element of audit.elements) {
    let result;
    try {
      result = await evaluate(`window.streamAudit.select(${JSON.stringify(element)})`);
    } catch (error) {
      if (!audit.continueOnElementError) throw error;
      results.push({ ...element, admissionError: error.message.split('\n')[0] });
      continue;
    }
    const {selected, replay, missingMember} = result;
    assert(selected.vertex_count > 8 && selected.triangle_count > 12, element.elementId);
    assert.notEqual(selected.governance_refused, true, element.elementId);
    if (element.expectedGeometry) {
      assert.equal(selected.vertex_count, element.expectedGeometry.vertices, element.elementId);
      assert.equal(selected.triangle_count, element.expectedGeometry.triangles, element.elementId);
    }
    assert.equal(selected.generation, replay.generation);
    assert.equal(selected.upload_count, replay.upload_count);
    assert(missingMember, `Unresolved member did not fail for ${element.elementId}`);
    const fieldRepresentationMatches = element.expectedFieldRepresentation === undefined
      ? undefined
      : selected.field_representation === element.expectedFieldRepresentation;
    results.push({ ...element, ...result, fieldRepresentationMatches });
    const level = element.elementId.split(':').at(-1);
    if (['c1', 't6', 't12'].includes(level)) {
      await delay(200);
      await screenshot('qualia-bundle-' + level);
    }
  }
  const backend = await evaluate('window.__qualiaAnatomyInit');
  const wasm = join(wasmOverride || join(docsRoot, 'pkg/qualia'), 'qualia_bg.wasm');
  const wasmSha256 = createHash('sha256').update(await readFile(wasm)).digest('hex');
  await writeFile(join(destination, 'qualia-bundle-stream.json'), JSON.stringify({
    browserVersion, wasmSha256, backend, checked: results.length,
    rejected: results.filter(result => result.admissionError).length,
    fieldRepresentationsMatched: results.filter(result => result.fieldRepresentationMatches).length,
    sectionPassed: results.filter(result => result.section?.passed).length, results,
  }, null, 2) + '\n');
  console.log(JSON.stringify({browserVersion, backend, checked: results.length}));
}

const profile = await mkdtemp(join(destination, 'chrome-'));
const server = createServer(async (req, res) => {
  const uri = new URL(req.url, 'http://127.0.0.1').pathname;
  const qualia = uri.startsWith('/qualia/');
  const portalPkg = '/qualia/pkg/qualia/';
  const replacement = wasmOverride && uri.startsWith(portalPkg);
  const root = replacement ? resolve(wasmOverride) : qualia ? docsRoot : assetRoot;
  try {
    const target = catalogueOverride && uri === '/element-index.json' ? catalogueOverride
      : resolve(root, decodeURIComponent(uri.slice(replacement ? portalPkg.length : qualia ? 8 : 1)));
    const requested = relative(root, target);
    if (requested === '..' || requested.startsWith('..' + sep)) {
      res.writeHead(403).end();
      return;
    }
    if (!(await stat(target)).isFile()) {
      res.writeHead(404).end();
      return;
    }
    res.writeHead(200, {
      'Content-Type': mime[extname(target)] ?? 'application/octet-stream',
      'Cross-Origin-Opener-Policy': 'same-origin',
      'Cross-Origin-Embedder-Policy': 'require-corp',
      'Cross-Origin-Resource-Policy': 'same-origin',
    });
    createReadStream(target).on('error', () => res.destroy()).pipe(res);
  } catch {
    res.writeHead(404).end();
  }
});
await new Promise((ready, reject) => server.listen(0, '127.0.0.1', ready).once('error', reject));
const browser = spawn(chrome, [
  '--headless=new', '--remote-debugging-port=0', '--remote-debugging-address=127.0.0.1',
  '--no-first-run', '--disable-background-networking', '--disable-component-update',
  '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--window-size=1200,920',
  ...(forceWebGpu ? ['--enable-unsafe-webgpu'] : []),
  `--user-data-dir=${profile}`, 'about:blank',
], { windowsHide: true, stdio: 'ignore' });
let socket;
try {
  let debugPort;
  for (let attempts = 0; attempts < 100 && !debugPort; attempts++) {
    debugPort = await readFile(join(profile, 'DevToolsActivePort'), 'utf8')
      .then(value => Number(value.split(/\r?\n/)[0]), () => 0);
    if (!debugPort) await delay(150);
  }
  assert(debugPort, 'Chrome debugging endpoint unavailable');
  const devTools = `http://127.0.0.1:${debugPort}`;
  const tabs = await (await fetch(devTools + '/json/list')).json();
  const { Browser: browserVersion } = await (await fetch(devTools + '/json/version')).json();
  socket = new WebSocket(tabs.find(tab => tab.type === 'page').webSocketDebuggerUrl);
  await new Promise((ready, reject) => {
    socket.addEventListener('open', ready, { once: true });
    socket.addEventListener('error', reject, { once: true });
  });
  let nextId = 0;
  const pending = new Map();
  const browserErrors = [];
  socket.addEventListener('message', event => {
    const { id, result, error, method, params } = JSON.parse(event.data);
    if (method === 'Runtime.exceptionThrown') browserErrors.push(params.exceptionDetails);
    if (method === 'Runtime.consoleAPICalled' && params.type === 'error') {
      browserErrors.push(params.args.map(arg => arg.value ?? arg.description));
    }
    const request = pending.get(id);
    if (request) {
      pending.delete(id);
      if (error) request.reject(new Error(error.message));
      else request.ready(result);
    }
  });
  function command(method, params = {}) {
    const id = ++nextId;
    return new Promise((ready, reject) => {
      pending.set(id, { ready, reject });
      socket.send(JSON.stringify({ id, method, params }));
    });
  }
  async function evaluate(expression) {
    const response = await command('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
    if (response.exceptionDetails) {
      const { exception, text } = response.exceptionDetails;
      throw new Error(exception?.description ?? exception?.value ?? text);
    }
    return response.result.value;
  }
  async function screenshot(name) {
    const png = await command('Page.captureScreenshot', { format: 'png', captureBeyondViewport: false });
    await writeFile(join(destination, name + '.png'), Buffer.from(png.data, 'base64'));
  }
  async function canvasDigest() {
    const clip = await evaluate(`(() => {
      const {x,y,width,height} = document.querySelector('#cervical-canvas').getBoundingClientRect();
      return {x,y,width,height,scale:1};
    })()`);
    const png = await command('Page.captureScreenshot', { format: 'png', clip });
    return createHash('sha256').update(Buffer.from(png.data, 'base64')).digest('hex');
  }
  await command('Runtime.enable');
  if (bundleAudit) {
    await auditBundleStreaming(command, evaluate, screenshot, `http://127.0.0.1:${server.address().port}`, browserVersion);
  } else if (holoAudit) {
    await auditHolo(command, evaluate, screenshot, `http://127.0.0.1:${server.address().port}`, browserVersion);
  } else {
    await command('Page.navigate', { url: `http://127.0.0.1:${server.address().port}/cervical-review.html` });
    let status = '';
    for (let attempts = 0; attempts < 150; attempts++) {
      status = await evaluate('document.querySelector("#status")?.textContent ?? ""');
      if (status.includes('could not start') || await evaluate('!!window.cervicalReview')) break;
      await delay(160);
    }
    if (status.startsWith('Qualia review could not start')) {
      const staticLoads = await evaluate(`(async () => {
        const shell = await import('/qualia/js/qualia-shell.js');
        const canvas = document.createElement('canvas');
        document.body.append(canvas);
        const {portal} = await shell.loadQualiaPortal(canvas, {allowWebGl2:true});
        return await Promise.all(Array.from({length:7}, async (_,i) => {
          const leaf = 'c' + (i+1) + '.10d';
          try {
            const bytes = new Uint8Array(await (await fetch(leaf)).arrayBuffer());
            return {leaf,...portal.load_10d(bytes)};
          } catch (error) { return {leaf,error:String(error)}; }
        }));
      })()`);
      await writeFile(join(destination, 'qualia-refusal.json'), JSON.stringify({
        status, backend: await evaluate('window.__qualiaAnatomyInit'), staticLoads, browserErrors,
      }, null, 2) + '\n');
    }
    assert.equal(status, '7 cervical leaves · QualiaPortal', JSON.stringify(browserErrors));
    await delay(500);
    const neutral = await evaluate('window.cervicalReview.receipt()');
    const backend = await evaluate('window.__qualiaAnatomyInit');
    assert.equal(neutral.parts.length, 7);
    assert(neutral.verticesWritten > 7);
    assert(backend.renderer, 'No Qualia renderer armed');
    assert(neutral.success && neutral.frames_presented > 0, JSON.stringify(neutral));
    await screenshot('qualia-neutral');
    const canvasDigests = { neutral: await canvasDigest() };
    const readScene = () => evaluate('window.cervicalReview.receipt()');
    async function setPose(mode, selected, position) {
      const receipt = await evaluate(`(() => {
        document.getElementById('motion').value = ${JSON.stringify(mode)};
        document.getElementById('joint').value = ${JSON.stringify(selected)};
        const slider = document.getElementById('position');
        slider.value = ${position};
        slider.dispatchEvent(new Event('input'));
        return window.cervicalReview.receipt();
      })()`);
      assert.equal(receipt.verticesWritten, neutral.verticesWritten);
      const expected = solvePose(scene, mode, position / 100, selected);
      for (const [id, value] of expected) assert.equal(receipt.pose[id].localDegrees, value.localDegrees);
      return receipt;
    }

    const poses = {};
    for (const [name, mode, position] of [
      ['flexion', 'flexion', 100], ['extension', 'flexion', -100],
      ['axial-rotation', 'rotation', 100], ['lateral-bending', 'bending', 100],
    ]) {
      poses[name] = await setPose(mode, 'all', position);
      await delay(250);
      await screenshot('qualia-' + name);
      canvasDigests[name] = await canvasDigest();
      assert.notEqual(canvasDigests[name], canvasDigests.neutral, `Rendered canvas did not change at ${name}`);
    }

    const joints = [];
    for (const part of scene.parts.filter(part => part.parent)) {
      const angles = {};
      for (const mode of Object.keys(modes)) {
        const negative = await setPose(mode, part.id, -100);
        const positive = await setPose(mode, part.id, 100);
        angles[mode] = [negative.pose[part.id].localDegrees, positive.pose[part.id].localDegrees];
      }
      const mode = part.id === 'c1' ? 'rotation' : 'flexion';
      const restPose = await setPose(mode, part.id, 0);
      await evaluate('document.getElementById("play").click()');
      const minimum = part.motion[modes[mode]] * 0.45;
      let playing;
      for (let attempt = 0; attempt < 50; attempt++) {
        await delay(100);
        playing = await readScene();
        if (playing.frames_presented > restPose.frames_presented && playing.pose[part.id].localDegrees >= minimum) break;
      }
      assert(playing.frames_presented > restPose.frames_presented, `No presented frames while playing ${part.id}`);
      assert(playing.pose[part.id].localDegrees >= minimum, `Play did not move ${part.id}`);
      assert.equal(playing.verticesWritten, neutral.verticesWritten);
      for (const [id, pose] of Object.entries(playing.pose)) {
        if (id !== part.id) assert.equal(pose.localDegrees, 0, `Unselected joint ${id} moved during ${part.id} playback`);
      }
      await evaluate('document.getElementById("play").click()');
      await screenshot(`qualia-joint-${part.id}-${part.parent}`);
      const canvas = await canvasDigest();
      assert.notEqual(canvas, canvasDigests.neutral, `Rendered canvas did not change for ${part.id}`);
      await evaluate('document.getElementById("reset").click()');
      const reset = await readScene();
      assert.deepEqual(reset.pose, neutral.pose);
      joints.push({ child: part.id, parent: part.parent, angles, playbackMode: mode,
                    playbackDegrees: playing.pose[part.id].localDegrees,
                    framesPresentedDuringSample: playing.frames_presented - restPose.frames_presented,
                    canvasDigest: canvas, resetPassed: true });
    }
    assert.equal(joints.length, 6);
    const wasm = join(wasmOverride || join(docsRoot, 'pkg/qualia'), 'qualia_bg.wasm');
    const wasmSha256 = createHash('sha256').update(await readFile(wasm)).digest('hex');
    await writeFile(join(destination, 'qualia-runtime.json'), JSON.stringify({
      browserVersion, wasmSha256, backend, pivotChecks, neutral, poses, canvasDigests, joints,
      animationAndResetPassed: true,
    }, null, 2) + '\n');
    console.log(JSON.stringify({ browserVersion, backend, pivotChecks, joints: joints.length,
                                 verticesWritten: neutral.verticesWritten }));
  }
} finally {
  socket?.close();
  browser.kill();
  server.close();
}
