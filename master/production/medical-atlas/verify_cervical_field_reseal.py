"""Check the foraminal axes against QualiaPortal's multisegment HOLO reconstruction."""

import argparse
from bisect import bisect_right
from collections import deque
import json
from math import hypot, isfinite
from pathlib import Path
import struct

from author_cervical_hmc import LEVELS
from verify_cervical_hmc import check as check_review_mesh
from verify_cervical_holo import crc32c, digest, holo_record, meshless_fixture, read_sections


HARMONIC_CUTOFFS = (2, 4, 8, 12)


def segment_boxes(holo, cutoff):
    """Reproduce the boxes constructed by synthesize_holographic_segments_mesh."""
    ymin, ymax = (struct.unpack_from('<f', holo, offset)[0] for offset in (20, 32))
    for (segment,) in struct.iter_unpack('<64s', holo[64:]):
        x, y, z = struct.unpack_from('<3e', segment)
        half_x, half_z = struct.unpack_from('<2e', segment, 10)
        half_y, = struct.unpack_from('<e', segment, 24)
        if not isfinite(half_y) or not 0.0005 < half_y < 100:
            half_y = 0.5 * max(abs(ymax - ymin), 0.01)
        coefficients = struct.unpack_from('<12b', segment, 32)
        scale = sum(value * (0.025 / 127) / index
                    for index, value in enumerate(coefficients[:cutoff], 1))
        scale = min(0.1, max(-0.1, scale))
        radius_x = max(0.001, min(100, max(0.001, half_x)) * (1 + scale))
        radius_z = max(0.001, min(100, max(0.001, half_z)) * (1 - scale))
        radius_y = max(0.001, half_y)
        yield (x - radius_x, y - radius_y, z - radius_z), (x + radius_x, y + radius_y, z + radius_z)


def projections(boxes):
    return [(lower[0], lower[2], upper[0], upper[2]) for lower, upper in boxes]


def segment_projections(holo, cutoff):
    return iter(projections(segment_boxes(holo, cutoff)))


def solid_components(boxes):
    """Connected components of the union where boxes share positive volume."""
    remaining = set(range(len(boxes)))
    components = 0
    while remaining:
        components += 1
        pending = [remaining.pop()]
        while pending:
            lower, upper = boxes[pending.pop()]
            neighbors = {index for index in remaining
                         if all(max(a, b) < min(c, d) for a, b, c, d in
                                zip(lower, boxes[index][0], upper, boxes[index][1]))}
            remaining.difference_update(neighbors)
            pending.extend(neighbors)
    return components


def classify_axes(rectangles, seeds):
    """Classify the exact arrangement of projected boxes, without pixel sampling."""
    xs = sorted({value for x0, _, x1, _ in rectangles for value in (x0, x1)})
    zs = sorted({value for _, z0, _, z1 in rectangles for value in (z0, z1)})
    xs = [min(xs[0], *(x for x, _ in seeds.values())) - 1, *xs,
          max(xs[-1], *(x for x, _ in seeds.values())) + 1]
    zs = [min(zs[0], *(z for _, z in seeds.values())) - 1, *zs,
          max(zs[-1], *(z for _, z in seeds.values())) + 1]
    nx, nz = len(xs) - 1, len(zs) - 1
    graph = [[0] * nx for _ in range(nz)]
    for x0, z0, x1, z1 in rectangles:
        for z in range(zs.index(z0), zs.index(z1)):
            for x in range(xs.index(x0), xs.index(x1)):
                graph[z][x] = -1

    # Label disconnected open regions, beginning with the exterior.
    region = 0
    for z in range(nz):
        for x in range(nx):
            if graph[z][x]:
                continue
            region += 1
            graph[z][x] = region
            pending = deque([(x, z)])
            while pending:
                a, b = pending.popleft()
                for i, j in ((a - 1, b), (a + 1, b), (a, b - 1), (a, b + 1)):
                    if 0 <= i < nx and 0 <= j < nz and graph[j][i] == 0:
                        graph[j][i] = region
                        pending.append((i, j))

    results = {}
    for name, (x, z) in seeds.items():
        intersections = sum(x0 <= x <= x1 and z0 <= z <= z1
                            for x0, z0, x1, z1 in rectangles)
        component = graph[bisect_right(zs, z) - 1][bisect_right(xs, x) - 1]
        status = 'obstructed' if intersections else 'exterior-gap' if component == 1 else 'enclosed'
        results[name] = {'xz': [x, z], 'status': status, 'intersectingSegments': intersections,
                         'projectedOpenRegion': None if intersections else component}
    for result in results.values():
        same_region = sum(other['projectedOpenRegion'] == result['projectedOpenRegion']
                          for other in results.values())
        result['preserved'] = result['status'] == 'enclosed' and same_region == 1
    return results


def check_sections(case, boxes, rectangles, seeds, heights):
    clearances = {}
    for name, (x, z) in seeds.items():
        clearances[name] = 10 * min(hypot(max(x0 - x, x - x1, 0), max(z0 - z, z - z1, 0))
                                    for x0, z0, x1, z1 in rectangles)
    slices = []
    for y in heights:
        active = projections((lo, hi) for lo, hi in boxes if lo[1] <= y <= hi[1])
        if active:
            results = classify_axes(active, seeds)
        else:
            results = {name: {'status': 'exterior-gap', 'preserved': False} for name in seeds}
        slices.append({'yCm': y, 'foramina': results})
    return {'id': case['id'], 'fixtureSha256': case['fixtureSha256'],
            'centrelineMinimumWallClearanceMm': clearances, 'samePlaneAsReviewMesh': slices}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reseals', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--flat-exports', action='store_true', help='Read each level from cN.10d in the input directory')
    parser.add_argument('--check-sections', action='store_true', help='Compare HOLO with the seven tested mesh planes')
    args = parser.parse_args()
    fixtures = args.output / 'fixtures'
    fixtures.mkdir(parents=True)
    cases = []
    section_checks = []
    for level, parameters in LEVELS.items():
        name = f'{level}.10d' if args.flat_exports else f'{level}/{level}-archetype.10d'
        asset = args.reseals / name
        data = asset.read_bytes()
        sections = read_sections(data)
        identity, holo = holo_record(sections)
        version, flags, count, waves, max_order, _, _, lens = struct.unpack_from('<4H4B', holo, 4)
        if (version, flags, waves, max_order, lens) != (1, 0, 0, 12, 3) or count <= 1:
            raise ValueError(f'Unexpected multisegment field representation in {asset}')
        if len(holo) != 64 + 64 * count:
            raise ValueError(f'Invalid segment table size in {asset}')
        lateral_x, lateral_z = parameters[8:10]
        seeds = {'vertebral': (0, parameters[5]), 'left-transverse': (lateral_x, lateral_z),
                 'right-transverse': (-lateral_x, lateral_z)}
        if args.check_sections:
            mesh = check_review_mesh(asset, level)
            if not mesh['passed']:
                raise ValueError(f'The review surface did not pass for {level}')
            heights = [row['yCm'] for row in mesh['axialSlices']]
        source_sha = digest(data)
        for cutoff in HARMONIC_CUTOFFS:
            fixture_id = f'{level}-k{cutoff:02d}'
            limited = bytearray(holo)
            limited[12] = cutoff
            struct.pack_into('<I', limited, 60, crc32c(limited[:60]))
            fixture = meshless_fixture(data, sections, identity, bytes(limited))
            (fixtures / f'{fixture_id}.10d').write_bytes(fixture)
            boxes = list(segment_boxes(holo, cutoff))
            rectangles = projections(boxes)
            results = classify_axes(rectangles, seeds)
            case = {'id': fixture_id, 'sourceSha256': source_sha,
                    'fixtureSha256': digest(fixture), 'harmonicCutoff': cutoff,
                    'segmentCount': count, 'solidComponents': solid_components(boxes), 'foramina': results}
            cases.append(case)
            if args.check_sections:
                section_checks.append(check_sections(case, boxes, rectangles, seeds, heights))

    (fixtures / 'index.html').write_text(
        '<!DOCTYPE html><meta charset="utf-8"><title>Cervical field audit</title>'
        '<canvas id="audit" width="768" height="768" style="width:768px;height:768px"></canvas>',
        encoding='utf-8')
    (fixtures / 'field-cases.json').write_text(json.dumps(cases, indent=2) + '\n', encoding='utf-8')
    totals = {status: sum(result['status'] == status for case in cases for result in case['foramina'].values())
              for status in ('obstructed', 'exterior-gap', 'enclosed')}
    preserved = sum(result['preserved'] for case in cases for result in case['foramina'].values())
    summary = {'caseCount': len(cases), 'foramenCutoffChecks': len(cases) * 3, 'preserved': preserved,
               'singleConnectedSolid': sum(case['solidComponents'] == 1 for case in cases), **totals}
    if section_checks:
        sections = [result for case in section_checks for row in case['samePlaneAsReviewMesh']
                    for result in row['foramina'].values()]
        report = {'scope': 'Cross-sections at the same seven axial coordinates as the exact sealed review meshes, sampled from the field box union.',
                  'cutoffCases': len(section_checks), 'sampledNamedOpenings': len(sections),
                  'enclosedDistinct': sum(result['preserved'] for result in sections),
                  'minimumCentrelineClearanceMm': min(value for case in section_checks
                                                      for value in case['centrelineMinimumWallClearanceMm'].values()),
                  'records': section_checks}
        (args.output / 'section-fidelity.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
        summary.update(sectionChecks=len(sections), sectionEnclosures=report['enclosedDistinct'])
    print(json.dumps(summary))


if __name__ == '__main__':
    main()
