"""Find neutral C1–C2 surface penetration in the scene's registered frame."""

import argparse
from collections import defaultdict
from hashlib import sha256
import json
from math import cos, radians, sin
from pathlib import Path

from check_authored_10d import read_review_mesh


def geometry(assembly, part):
    source = (assembly / part['leaf']).read_bytes()
    _, quantized, faces, bounds = read_review_mesh(source)
    origin = part['origin']
    vertices = [tuple(origin[i] + bounds[i] + vertex[i] * (bounds[i + 3] - bounds[i]) / 65535
                      for i in range(3)) for vertex in quantized]
    return vertices, faces, sha256(source).hexdigest()


def penetration_samples(vertices, faces, samples):
    lower = tuple(min(point[i] for point in vertices) for i in range(3))
    upper = tuple(max(point[i] for point in vertices) for i in range(3))
    divisions = 32

    def cell(value, axis):
        fraction = (value - lower[axis]) / (upper[axis] - lower[axis])
        return min(divisions - 1, max(0, int(divisions * fraction)))

    columns = defaultdict(list)
    for face in faces:
        a, b, c = (vertices[index] for index in face)
        u = tuple(b[i] - a[i] for i in range(3))
        v = tuple(c[i] - a[i] for i in range(3))
        determinant = u[0] * v[2] - u[2] * v[0]
        if abs(determinant) < 1e-12:
            continue
        xs, _, zs = zip(a, b, c)
        for x in range(cell(min(xs), 0), cell(max(xs), 0) + 1):
            for z in range(cell(min(zs), 2), cell(max(zs), 2) + 1):
                columns[x, z].append((a, u, v, determinant))

    distances = []
    for x, y, z in samples:
        if not all(lo < value < hi for value, lo, hi in zip((x, y, z), lower, upper)):
            continue
        intersections = []
        for a, u, v, determinant in columns[cell(x, 0), cell(z, 2)]:
            dx, dz = x - a[0], z - a[2]
            s = (dx * v[2] - dz * v[0]) / determinant
            t = (u[0] * dz - u[2] * dx) / determinant
            if min(s, t, 1 - s - t) >= -1e-10:
                intersections.append(a[1] + s * u[1] + t * v[1])
        distinct = []
        for height in sorted(intersections):
            if not distinct or abs(height - distinct[-1]) > 1e-7:
                distinct.append(height)
        if not distinct or len(distinct) % 2:
            continue
        separation = min(abs(y - height) for height in distinct)
        if separation > 0.0001 and sum(height > y for height in distinct) % 2:
            distances.append(separation)
    return {'sourceVertexCount': len(samples), 'strictlyInteriorVertices': len(distances),
            'maxSampledVerticalSeparationCm': max(distances, default=0)}


def rotate(vertices, pivot, axis, degrees):
    j, k = (axis + 1) % 3, (axis + 2) % 3
    c, s = cos(radians(degrees)), sin(radians(degrees))
    points = []
    for vertex in vertices:
        point = list(vertex)
        u, v = point[j] - pivot[j], point[k] - pivot[k]
        point[j] = pivot[j] + c * u - s * v
        point[k] = pivot[k] + s * u + c * v
        points.append(point)
    return points


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('assembly', type=Path)
    parser.add_argument('report', type=Path)
    parser.add_argument('--c1-offset-cm', type=float, action='append')
    parser.add_argument('--sample-motion', action='store_true')
    args = parser.parse_args()
    motion = (args.assembly / 'cervical-motion.json').read_bytes()
    parts = {part['id']: part for part in json.loads(motion)['parts']}
    c1, c1_faces, c1_digest = geometry(args.assembly, parts['c1'])
    c2, c2_faces, c2_digest = geometry(args.assembly, parts['c2'])
    poses = [('neutral', 0, 0.0)]
    if args.sample_motion:
        for axis, mode in enumerate(('flexion', 'rotation', 'bending')):
            degrees = parts['c1']['motion'][axis]
            poses.extend((mode, axis, fraction * degrees) for fraction in (-1.0, -0.5, 0.5, 1.0))
    cases = []
    for offset in args.c1_offset_cm or [0.0]:
        shifted = [(x, y + offset, z) for x, y, z in c1]
        for mode, axis, degrees in poses:
            moved = rotate(shifted, parts['c1']['pivot'], axis, degrees) if degrees else shifted
            cases.append({'c1SuperiorOffsetCm': offset, 'mode': mode, 'degrees': degrees,
                          'c1InC2': penetration_samples(c2, c2_faces, moved),
                          'c2InC1': penetration_samples(moved, c1_faces, c2)})
    result = {
        'scope': 'Vertex-in-solid witnesses for the selected poses. Offsets are diagnostic. Vertical separation is measured along the ray.',
        'leafHashes': {'c1': c1_digest, 'c2': c2_digest},
        'motionSha256': sha256(motion).hexdigest(),
        'cases': cases,
    }
    with args.report.open('x', encoding='utf-8') as out:
        json.dump(result, out, indent=2)
        out.write('\n')


if __name__ == '__main__':
    main()
