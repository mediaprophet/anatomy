"""Check the quantized review mesh in newly authored anatomy package leaves."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import struct

from compare_section_topology import enclosed_openings, section_segments, source_section


def read_review_mesh(data):
    if data[:4] != b'10d\x00' or struct.unpack_from('<H', data, 4)[0] != 2:
        raise ValueError('Expected a 10D v2 container')
    table, count = struct.unpack_from('<II', data, 56)
    if not count or table + count * 24 > len(data):
        raise ValueError('Invalid section table')
    sections = {}
    for index in range(count):
        descriptor = table + 24 * index
        kind = data[descriptor]
        offset, size = struct.unpack_from('<II', data, descriptor + 4)
        if kind in sections or offset + size > len(data):
            raise ValueError('Invalid section range or repeated section type')
        sections[kind] = data[offset:offset + size]
    mesh = sections[1]
    flags, vertex_total, face_total, *bounds = struct.unpack_from('<H2xII6f4x', mesh)
    index_size = 2 if flags & 1 else 4
    end_vertices = 40 + 6 * vertex_total
    if len(mesh) != end_vertices + 3 * index_size * face_total:
        raise ValueError('Incomplete quantized mesh')
    vertices = list(struct.iter_unpack('<3H', mesh[40:end_vertices]))
    faces = list(struct.iter_unpack('<3H' if flags & 1 else '<3I', mesh[end_vertices:]))
    if max(max(face) for face in faces) >= len(vertices):
        raise ValueError('Out-of-range triangle index')
    return sections, vertices, faces, bounds


def axial_openings(vertices, faces, bounds, heights):
    scaled = [tuple(bounds[i] + v[i] * (bounds[i + 3] - bounds[i]) / 65535 for i in range(3)) for v in vertices]
    rotated = [(x, z, y) for x, y, z in scaled]
    triangles = [tuple(rotated[i] for i in face) for face in faces]
    steps = 181
    xs = [bounds[0] - 0.1 + (bounds[3] - bounds[0] + 0.2) * i / (steps - 1) for i in range(steps)]
    zs = [bounds[2] - 0.1 + (bounds[5] - bounds[2] + 0.2) * i / (steps - 1) for i in range(steps)]
    return [enclosed_openings(source_section(list(section_segments(triangles, y)), xs, zs)) for y in heights]


def has_holographic_field(sections):
    identity = sections.get(15, b'')
    if not identity:
        return sections.get(8, b'').startswith(b'HOLO')
    if len(identity) < 112 or identity[:4] != b'MID2':
        return False
    header_size, declared_size, field_count = struct.unpack_from('<HIH', identity, 6)
    if header_size != 112 or declared_size != len(identity) or header_size + field_count * 48 != len(identity):
        return False
    for record in range(header_size, len(identity), 48):
        if struct.unpack_from('<H', identity, record + 8)[0] != 0x0306:
            continue
        section_id, offset, length = struct.unpack_from('<I4xQQ', identity, record + 20)
        section = sections.get(section_id, b'')
        return length >= 64 and offset + length <= len(section) and section[offset:offset + 4] == b'HOLO'
    return False


def inspect(path):
    data = path.read_bytes()
    sections, vertices, faces, bounds = read_review_mesh(data)
    edges = Counter()
    directional_edges = Counter()
    collapsed = 0
    for face in faces:
        triangle = [vertices[index] for index in face]
        if len(set(triangle)) != 3:
            collapsed += 1
            continue
        for first, second in zip(triangle, [*triangle[1:], triangle[0]]):
            edges[tuple(sorted((first, second)))] += 1
            directional_edges[(first, second)] += 1
    result = {
        'name': path.name, 'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data),
        'holographicSection': has_holographic_field(sections),
        'vertices': len(vertices), 'triangles': len(faces), 'coincidentVertexTriangles': collapsed,
        'boundaryEdges': sum(count == 1 for count in edges.values()),
        'nonmanifoldEdges': sum(count > 2 for count in edges.values()),
        'opposedEdgeFailures': sum(count == 2 and directional_edges[edge] != 1 for edge, count in edges.items()),
        'boundsCm': bounds,
    }
    if path.name in {'atlas-c1.10d', 'axis-body-and-arch.10d', 'atlas-arch-study.10d'}:
        heights = [-0.13, 0.0, 0.15] if path.name == 'atlas-arch-study.10d' else [-0.31, 0.0, 0.28]
        result['axialSectionHeightsCm'] = heights
        result['enclosedAxialOpenings'] = axial_openings(vertices, faces, bounds, heights)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('leaves', nargs='+', type=Path)
    arguments = parser.parse_args()
    print(json.dumps([inspect(path) for path in arguments.leaves], indent=2))


if __name__ == '__main__':
    main()
