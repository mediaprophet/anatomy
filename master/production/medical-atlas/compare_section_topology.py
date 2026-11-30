"""Compare enclosed openings in paired STL and Q42SDF16 cross sections."""
import argparse
from bisect import bisect_right
from collections import deque
import json
from pathlib import Path
import struct


def read_source(path):
    data = path.read_bytes()
    count = struct.unpack_from("<I", data, 80)[0]
    if count == 0 or len(data) != 84 + 50 * count:
        raise ValueError("Expected a complete binary STL")
    return [tuple(struct.iter_unpack("<3f", data[i + 12:i + 48]))
            for i in range(84, len(data), 50)]


def read_field(path):
    data = path.read_bytes()
    magic, n, *bounds = struct.unpack_from("<8sI6f", data)
    if magic != b"Q42SDF16" or n < 3 or len(data) != 36 + 4 * n**3:
        raise ValueError("Expected a complete Q42SDF16 field")
    return n, bounds[:3], bounds[3:], struct.unpack_from(f"<{n**3}f", data, 36)


def section_segments(triangles, z):
    for triangle in triangles:
        points = []
        for i in range(3):
            p, q = triangle[i], triangle[(i + 1) % 3]
            if (p[2] > z) != (q[2] > z):
                t = (z - p[2]) / (q[2] - p[2])
                points.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
        if len(points) == 2:
            yield points


def source_section(segments, xs, ys):
    mask = []
    for y in ys:
        crossings = sorted(
            x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            for (x1, y1), (x2, y2) in segments if (y1 > y) != (y2 > y)
        )
        mask.append([(len(crossings) - bisect_right(crossings, x)) % 2 == 1 for x in xs])
    return mask


def field_section(values, n, origin, spacing, xs, ys, z):
    def index_at(coordinate, axis):
        grid = (coordinate - origin[axis]) / spacing[axis]
        if grid < -0.001 or grid > n - 1 + 0.001:
            raise ValueError("Sampling plane is outside the field")
        grid = min(max(grid, 0), n - 1)
        lower = min(int(grid), n - 2)
        return lower, grid - lower

    x_samples = [index_at(x, 0) for x in xs]
    z_index, fz = index_at(z, 2)
    mask = []
    for yy in ys:
        y, fy = index_at(yy, 1)
        row = []
        for x, fx in x_samples:
            layers = []
            for layer in (z_index, z_index + 1):
                i = (layer * n + y) * n + x
                lower = (1 - fx) * values[i] + fx * values[i + 1]
                upper = (1 - fx) * values[i + n] + fx * values[i + n + 1]
                layers.append((1 - fy) * lower + fy * upper)
            row.append((1 - fz) * layers[0] + fz * layers[1] < 0)
        mask.append(row)
    return mask


def enclosed_openings(mask):
    size = len(mask)
    unvisited = {(x, y) for y in range(size) for x in range(size) if not mask[y][x]}
    openings = 0
    while unvisited:
        pending = deque([unvisited.pop()])
        reaches_edge = False
        while pending:
            x, y = pending.popleft()
            if x in (0, size - 1) or y in (0, size - 1):
                reaches_edge = True
            for neighbour in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if neighbour in unvisited:
                    unvisited.remove(neighbour)
                    pending.append(neighbour)
        if not reaches_edge:
            openings += 1
    return openings


def compare(source, field, sampling_grid=None):
    triangles = read_source(source)
    n, origin, spacing, values = read_field(field)
    if sampling_grid:
        planes, sampling_origin, sampling_spacing, _ = read_field(sampling_grid)
    else:
        planes, sampling_origin, sampling_spacing = n, origin, spacing
    ox, oy, oz = sampling_origin
    sx, sy, sz = sampling_spacing
    subdivisions = 4
    points = range((planes - 1) * subdivisions + 1)
    xs = [ox + i * sx / subdivisions for i in points]
    ys = [oy + i * sy / subdivisions for i in points]
    mismatches = []
    for index in range(1, planes - 1):
        z = oz + index * sz
        segments = list(section_segments(triangles, z))
        source_holes = enclosed_openings(source_section(segments, xs, ys))
        field_holes = enclosed_openings(field_section(values, n, origin, spacing, xs, ys, z))
        if source_holes != field_holes:
            mismatches.append(
                {"plane_z_mm": round(z, 4), "slice": index,
                 "source_openings": source_holes, "field_openings": field_holes}
            )
    return {"source": str(source), "field": str(field), "grid": n,
            "sampling_grid": planes, "interior_source_xy_slices": planes - 2,
            "mismatches": mismatches}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("field", type=Path)
    parser.add_argument("--sampling-grid", type=Path, help="use this field's physical planes and XY sampling")
    args = parser.parse_args()
    report = compare(args.source, args.field, args.sampling_grid)
    print(json.dumps(report, indent=2))
    raise SystemExit(int(bool(report["mismatches"])))
