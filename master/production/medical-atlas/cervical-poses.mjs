const identity = [1, 0, 0, 0, 1, 0, 0, 0, 1];
const radians = Math.PI / 180;

export const modes = { flexion: 0, rotation: 1, bending: 2 };

function rotated(matrix, vector) {
  return [0, 1, 2].map(index => {
    const i = index * 3;
    return matrix[i] * vector[0] + matrix[i + 1] * vector[1] + matrix[i + 2] * vector[2];
  });
}

function composed(left, right) {
  return identity.map((_, index) => {
    const row = Math.floor(index / 3) * 3;
    const col = index % 3;
    return left[row] * right[col] + left[row + 1] * right[col + 3] + left[row + 2] * right[col + 6];
  });
}

function spin(axis, angle) {
  const c = Math.cos(angle);
  const s = Math.sin(angle);
  return [
    [1, 0, 0, 0, c, -s, 0, s, c],
    [c, 0, s, 0, 1, 0, -s, 0, c],
    [c, -s, 0, s, c, 0, 0, 0, 1],
  ][axis];
}

const add = (a, b) => a.map((v, i) => v + b[i]);
const subtract = (a, b) => a.map((v, i) => v - b[i]);

export function transformPoint(pose, point) {
  return add(pose.position, rotated(pose.rotation, point));
}

export function solvePose(scene, mode, intensity, selected = 'all') {
  const axis = modes[mode];
  if (axis === undefined || !Number.isFinite(intensity) || Math.abs(intensity) > 1) {
    throw new RangeError('Unknown motion mode or intensity outside the authored interval');
  }
  const rest = new Map(scene.parts.map(part => [part.id, part]));
  if (selected !== 'all' && !rest.get(selected)?.parent) {
    throw new RangeError('The selected joint has no parent in the cervical chain');
  }
  const pose = new Map();
  for (const part of scene.parts) {
    if (!part.parent) {
      pose.set(part.id, { position: part.origin, rotation: identity, localDegrees: 0 });
      continue;
    }
    const parent = pose.get(part.parent);
    const localDegrees = (selected === 'all' || part.id === selected) ? part.motion[axis] * intensity : 0;
    const worldPivot = transformPoint(parent, subtract(part.pivot, rest.get(part.parent).origin));
    const rotation = composed(parent.rotation, spin(axis, localDegrees * radians));
    const position = add(worldPivot, rotated(rotation, subtract(part.origin, part.pivot)));
    pose.set(part.id, { position, rotation, worldPivot, localDegrees });
  }
  return pose;
}

// The sealed leaf remains untouched. This reads the compact review coordinates
// used for QualiaPortal's authored-span updates after native decoder admission.
export function bindPositions(bytes) {
  const data = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
  if (data.getUint32(0, true) !== 0x00643031 || data.getUint16(4, true) !== 2) {
    throw new TypeError('Expected a version 2 10D leaf');
  }
  const start = data.getUint32(56, true);
  const count = data.getUint32(60, true);
  if (!count || count > 1024 || start < 64 || start + count * 24 > data.byteLength) {
    throw new RangeError('Invalid 10D section table');
  }
  for (let desc = start; desc < start + count * 24; desc += 24) {
    if (data.getUint8(desc) !== 1) continue;
    const offset = data.getUint32(desc + 4, true);
    const length = data.getUint32(desc + 8, true);
    if (length < 40 || offset + length > data.byteLength) throw new RangeError('Invalid mesh section');
    const vertices = data.getUint32(offset + 4, true);
    if (!vertices || offset + 40 + vertices * 6 > offset + length) throw new RangeError('Invalid vertex array');
    const min = [0, 1, 2].map(i => data.getFloat32(offset + 12 + i * 4, true));
    const step = min.map((low, i) => (data.getFloat32(offset + 24 + i * 4, true) - low) / 65535);
    const positions = new Float32Array(vertices * 3);
    for (let i = 0; i < positions.length; i++) {
      const axis = i % 3;
      positions[i] = min[axis] + step[axis] * data.getUint16(offset + 40 + i * 2, true);
    }
    return positions;
  }
  throw new TypeError('Cervical animation needs the admitted quantized mesh section');
}

export function writePose(target, original, pose, scale) {
  const [x, y, z] = pose.position;
  const [a, b, c, d, e, f, g, h, i] = pose.rotation;
  for (let v = 0; v < original.length; v += 3) {
    const u = original[v];
    const w = original[v + 1];
    const q = original[v + 2];
    target[v] = scale * (x + a * u + b * w + c * q);
    target[v + 1] = scale * (y + d * u + e * w + f * q);
    target[v + 2] = scale * (z + g * u + h * w + i * q);
  }
}
