"""Verify the named through-canals and watertight review mesh after 10D sealing."""

import argparse
from collections import defaultdict, deque
import json
from pathlib import Path

from author_cervical_hmc import LEVELS
from check_authored_10d import inspect, read_review_mesh
from compare_section_topology import section_segments, source_section


def classify_voids(mask):
    size = len(mask)
    labels = {}
    exterior = set()
    label = 0
    for row in range(size):
        for column in range(size):
            start = (column, row)
            if start in labels or mask[row][column]:
                continue
            label += 1
            labels[start] = label
            queue = deque([start])
            while queue:
                x, z = queue.popleft()
                if x in (0, size - 1) or z in (0, size - 1):
                    exterior.add(label)
                for a, b in ((x - 1, z), (x + 1, z), (x, z - 1), (x, z + 1)):
                    if 0 <= a < size and 0 <= b < size and not mask[b][a] and (a, b) not in labels:
                        labels[a, b] = label
                        queue.append((a, b))
    return labels, exterior, label - len(exterior)


def line_surface_hits(triangles, x, z):
    """Count intersections of a superior-inferior line with mesh triangles."""
    count = 0
    for a, b, c in triangles:
        bx, bz = b[0] - a[0], b[1] - a[1]
        cx, cz = c[0] - a[0], c[1] - a[1]
        det = bx * cz - bz * cx
        if abs(det) < 1e-12:
            continue
        qx, qz = x - a[0], z - a[1]
        v = (qx * cz - qz * cx) / det
        w = (bx * qz - bz * qx) / det
        if v >= -1e-7 and w >= -1e-7 and v + w <= 1 + 1e-7:
            count += 1
    return count


def mesh_connectivity(vertices, faces):
    adjacency = defaultdict(set)
    for face in faces:
        a, b, c = (vertices[i] for i in face)
        for p, q in ((a, b), (b, c), (c, a)):
            adjacency[p].add(q)
            adjacency[q].add(p)
    seen = set()
    components = 0
    for vertex in adjacency:
        if vertex in seen:
            continue
        components += 1
        seen.add(vertex)
        queue = deque([vertex])
        while queue:
            for sibling in adjacency[queue.popleft()]:
                if sibling not in seen:
                    seen.add(sibling)
                    queue.append(sibling)
    edges = sum(map(len, adjacency.values())) // 2
    return components, len(adjacency) - edges + len(faces)


def check(path, level=None):
    _, vertices, faces, bounds = read_review_mesh(path.read_bytes())
    level = level or path.stem
    canal_center = LEVELS[level][5]
    x_pair, z_pair = LEVELS[level][8:10]
    seeds = {'vertebral': (0.0, canal_center), 'left-transverse': (x_pair, z_pair),
             'right-transverse': (-x_pair, z_pair)}
    positions = [tuple(bounds[i] + v[i] * (bounds[i + 3] - bounds[i]) / 65535 for i in range(3)) for v in vertices]
    projected = [(x, z, y) for x, y, z in positions]
    triangles = [tuple(projected[i] for i in face) for face in faces]
    result = inspect(path)
    components, characteristic = mesh_connectivity(vertices, faces)
    result['connectedShells'] = components
    result['eulerCharacteristic'] = characteristic
    result['channelAxisIntersections'] = {name: line_surface_hits(triangles, *point) for name, point in seeds.items()}
    size = 161
    xs = [bounds[0] - 0.10 + (bounds[3] - bounds[0] + 0.20) * i / (size - 1) for i in range(size)]
    zs = [bounds[2] - 0.10 + (bounds[5] - bounds[2] + 0.20) * i / (size - 1) for i in range(size)]
    seed_indices = {name: (min(range(size), key=lambda i: abs(xs[i] - x)),
                           min(range(size), key=lambda i: abs(zs[i] - z))) for name, (x, z) in seeds.items()}
    overlap = (-0.22, 0.22) if level == 'c1' else (-0.36, 0.33)
    slices = []
    for index in range(7):
        y = overlap[0] + (overlap[1] - overlap[0]) * index / 6
        mask = source_section(list(section_segments(triangles, y)), xs, zs)
        labels, exterior, count = classify_voids(mask)
        channels = {name: labels.get(point) for name, point in seed_indices.items()}
        valid = count == 3 and len(set(channels.values())) == 3 and all(
            value is not None and value not in exterior for value in channels.values()
        )
        slices.append({'yCm': round(y, 5), 'openings': count, 'namedCanalsDistinct': valid})
    result['axialSlices'] = slices
    result['passed'] = (result['holographicSection'] and components == 1 and characteristic == -4
                        and not any(result[key] for key in ('coincidentVertexTriangles', 'boundaryEdges',
                                                            'nonmanifoldEdges', 'opposedEdgeFailures'))
                        and not any(result['channelAxisIntersections'].values())
                        and all(item['namedCanalsDistinct'] for item in slices))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('leaves', type=Path, nargs='+')
    args = parser.parse_args()
    results = [check(path) for path in args.leaves]
    print(json.dumps(results, indent=2))
    return int(not all(result['passed'] for result in results))


if __name__ == '__main__':
    raise SystemExit(main())
