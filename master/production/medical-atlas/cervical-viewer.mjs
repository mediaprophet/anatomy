import { loadQualiaPortal, startPortalLoop } from '/qualia/js/qualia-shell.js';
import { bindPositions, solvePose, writePose } from './cervical-poses.mjs';

const element = id => document.getElementById(id);
const status = element('status');
const views = { oblique: [0.52, 0.21], front: [0, 0.04], side: [Math.PI / 2, 0.04] };
const colours = [[.88, .72, .44], [.87, .64, .42], [.86, .80, .64], [.82, .77, .61],
                 [.86, .80, .64], [.82, .77, .61], [.86, .80, .64]];

async function fetchOk(path) {
  const result = await fetch(path);
  if (!result.ok) throw new Error(`${path} returned HTTP ${result.status}`);
  return result;
}

async function start() {
  const canvas = element('cervical-canvas');
  const scene = await (await fetchOk('./cervical-motion.json')).json();
  if (scene.schema !== 'qualia.anatomy.cervical-motion/v1' || scene.parts.length !== 7) {
    throw new Error('Expected the authored seven-part cervical motion scene');
  }
  const { portal, canvas: activeCanvas } = await loadQualiaPortal(canvas, {
    allowWebGl2: true,
    requireBodyRenderer: true,
  });
  if (!portal) throw new Error('The QualiaPortal runtime is unavailable');
  portal.set_preserve_authored_frame(true);
  const parts = await Promise.all(scene.parts.map(async (part, i) => {
    const bytes = new Uint8Array(await (await fetchOk(`./${part.leaf}`)).arrayBuffer());
    const [r, g, b] = colours[i];
    const original = bindPositions(bytes);
    return { bytes, r, g, b, a: 1, id: part.id, original, posed: new Float32Array(original.length) };
  }));
  const loaded = portal.load_scene_assets(parts);
  const spans = new Map(loaded.parts.map(part => [part.id, part]));
  if (spans.size !== parts.length || (loaded.organs_refused ?? 0) !== 0) {
    throw new Error('Qualia refused one or more cervical leaves');
  }
  for (const part of parts) {
    if (spans.get(part.id).vertex_count * 3 !== part.original.length) {
      throw new Error(`The native vertex span differs from the authored mesh for ${part.id.toUpperCase()}`);
    }
  }
  for (const part of scene.parts.filter(item => item.parent)) {
    const option = document.createElement('option');
    option.value = part.id;
    option.textContent = `${part.id.toUpperCase()}–${part.parent.toUpperCase()}`;
    element('joint').append(option);
  }
  let [yaw, pitch] = views.oblique;
  const camera = () => portal.set_camera(yaw, pitch, 3.25);
  camera();
  let playing = false;
  let playStart = 0;
  let verticesWritten = 0;
  let lastPose = null;

  function applyPose(intensity) {
    lastPose = solvePose(scene, element('motion').value, intensity, element('joint').value);
    verticesWritten = 0;
    for (const part of parts) {
      const span = spans.get(part.id);
      writePose(part.posed, part.original, lastPose.get(part.id), scene.displayScale);
      portal.write_part_vertices(span.vertex_start, part.posed);
      verticesWritten += span.vertex_count;
    }
    const joint = element('joint').value;
    const degrees = joint === 'all' ? [...lastPose.values()].reduce((sum, pose) => sum + pose.localDegrees, 0)
                                    : lastPose.get(joint).localDegrees;
    element('pose').textContent = `${degrees.toFixed(1)}° ${joint === 'all' ? 'summed' : 'at joint'}`;
  }

  function stop() {
    playing = false;
    element('play').textContent = 'Play';
  }
  function manualPose() {
    stop();
    applyPose(element('position').valueAsNumber / 100);
  }
  for (const id of ['motion', 'joint', 'position']) element(id).addEventListener('input', manualPose);
  element('play').addEventListener('click', () => {
    if (playing) return stop();
    playing = true;
    playStart = performance.now();
    element('play').textContent = 'Pause';
  });
  element('reset').addEventListener('click', () => {
    element('position').value = 0;
    manualPose();
  });
  element('view').addEventListener('change', event => {
    [yaw, pitch] = views[event.target.value];
    camera();
  });
  let drag = null;
  activeCanvas.addEventListener('pointerdown', event => {
    drag = [event.clientX, event.clientY];
    activeCanvas.setPointerCapture(event.pointerId);
  });
  activeCanvas.addEventListener('pointermove', event => {
    if (!drag) return;
    yaw -= (event.clientX - drag[0]) * 0.008;
    pitch = Math.max(-1.25, Math.min(1.25, pitch + (event.clientY - drag[1]) * 0.008));
    drag = [event.clientX, event.clientY];
    camera();
  });
  for (const event of ['pointerup', 'pointercancel', 'lostpointercapture']) {
    activeCanvas.addEventListener(event, () => { drag = null; });
  }
  applyPose(0);
  startPortalLoop(activeCanvas, () => {
    if (!playing) return;
    const intensity = Math.sin((performance.now() - playStart) * Math.PI * 2 / (scene.seconds * 1000));
    element('position').value = Math.round(intensity * 100);
    applyPose(intensity);
  });
  status.textContent = `${spans.size} cervical leaves · QualiaPortal`;
  window.cervicalReview = {
    receipt: () => ({ ...portal.scene_render_receipt(), parts: loaded.parts, verticesWritten,
                      pose: Object.fromEntries(lastPose) }),
  };
}

start().catch(error => {
  status.textContent = `Qualia review could not start. ${error?.message ?? String(error)}`;
  console.error(error);
});
