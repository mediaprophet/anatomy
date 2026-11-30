"""Verify the twelve sealed thoracic review meshes and their vertebral foramina."""

import argparse
import json
from pathlib import Path

from author_thoracic_hmc import CANAL_Z, LEVELS
from check_authored_10d import inspect, read_review_mesh
from compare_section_topology import section_segments, source_section
from verify_cervical_hmc import classify_voids, line_surface_hits, mesh_connectivity


def check(path):
    sections, vertices, faces, bounds = read_review_mesh(path.read_bytes())
    points = [tuple(bounds[axis] + value * (bounds[axis + 3] - bounds[axis]) / 65535
                    for axis, value in enumerate(vertex)) for vertex in vertices]
    axial = [(x, z, y) for x, y, z in points]
    triangles = [tuple(axial[i] for i in face) for face in faces]
    shell_count, euler = mesh_connectivity(vertices, faces)
    count = 161
    xs = [bounds[0] - .1 + (bounds[3] - bounds[0] + .2) * i / (count - 1) for i in range(count)]
    zs = [bounds[2] - .1 + (bounds[5] - bounds[2] + .2) * i / (count - 1) for i in range(count)]
    seed = (min(range(count), key=lambda i: abs(xs[i])), min(range(count), key=lambda i: abs(zs[i] - CANAL_Z)))
    slices = []
    for y in (-.24, -.16, -.08, 0, .08, .16, .24):
        mask = source_section(list(section_segments(triangles, y)), xs, zs)
        labels, exterior, cavities = classify_voids(mask)
        canal = labels.get(seed)
        slices.append({'heightCm': y, 'enclosedOpenings': cavities,
                       'vertebralForamenDistinct': canal is not None and canal not in exterior})
    result = inspect(path)
    hits = line_surface_hits(triangles, 0, CANAL_Z)
    result.update(connectedShells=shell_count, eulerCharacteristic=euler, vertebralAxisSurfaceHits=hits,
                  axialSlices=slices, sourceProvenance=sections.get(7, b'').startswith(b'PRV1'))
    result['passed'] = (
        result['holographicSection'] and result['sourceProvenance'] and shell_count == 1 and euler == 0
        and hits == 0 and all(row['vertebralForamenDistinct'] for row in slices)
        and not any(result[key] for key in ('coincidentVertexTriangles', 'boundaryEdges',
                                           'nonmanifoldEdges', 'opposedEdgeFailures'))
    )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('export_dir', type=Path)
    args = parser.parse_args()
    results = [check(args.export_dir / f'{level}.10d') for level in LEVELS]
    print(json.dumps(results, indent=2))
    return int(not all(result['passed'] for result in results))


if __name__ == '__main__':
    raise SystemExit(main())
