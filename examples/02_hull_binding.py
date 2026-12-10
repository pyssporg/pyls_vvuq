"""Convert a pyssp-vv Hull to an LS-UQ boundary and round-trip the document.

Demonstrates the ``geometry`` binding: ``Hull.from_points`` builds a convex
region with area, containment and signed-margin queries, ``to_pylsuq`` maps it
to an LS-UQ ``ConvexHull``, and the wrapped ``OperationalDomain`` survives a
save/load round-trip.

Run from the repository root:

    python examples/02_hull_binding.py

Prerequisites: the ``geometry`` extra, e.g. ``pip install -e ".[geometry]"``.
"""

import os
import tempfile

from pylsuq import (
    Axes,
    Axis,
    Boundary,
    ExperimentPoints,
    Hull,
    OperationalDomain,
    load_xml,
    save_xml,
    to_pylsuq,
)

path = os.path.join(tempfile.gettempdir(), "pylsuq_02_hull_binding.xml")

hull = Hull.from_points([(0, 0), (0, 1), (1, 1), (1, 0)])
assert hull.area == 1.0
assert hull.contains((0.5, 0.5))
assert hull.signed_margin((0.5, 0.5)) == 0.5

domain = OperationalDomain(
    axes=Axes([Axis(name="x"), Axis(name="y")]),
    boundary=Boundary(to_pylsuq(hull)),
    experiment_points=ExperimentPoints(point_sets=[]),
)

save_xml(path, domain)
loaded = load_xml(path)
assert len(loaded.boundary.shape) == 4

print(f"saved to: {path}")
print(f"hull area: {hull.area}")
print(f"contains (0.5, 0.5): {hull.contains((0.5, 0.5))}")
print(f"signed margin: {hull.signed_margin((0.5, 0.5))}")
print(f"boundary points after round-trip: {len(loaded.boundary.shape)}")
with open(path) as handle:
    print(handle.read())
