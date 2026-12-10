"""Build and round-trip an LS-UQ OperationalDomain document.

Shows how to assemble ``Axes``, a convex-hull ``Boundary`` and empty
``ExperimentPoints``, save the document as XML under the system temp
directory, load it back, and print the resulting XML.

Run from the repository root:

    python examples/01_operational_domain.py

Prerequisites: the base install (``lxml``).
"""

import os
import tempfile

from pylsuq import (
    Axes,
    Axis,
    Boundary,
    ConvexHull,
    ExperimentPoints,
    OperationalDomain,
    Point,
    load_xml,
    save_xml,
)

path = os.path.join(tempfile.gettempdir(), "pylsuq_01_operational_domain.xml")

axes = Axes([Axis(name="mach", unit="1"), Axis(name="alt", unit="m")])
boundary = Boundary(
    ConvexHull(
        [
            Point([0, 0]),
            Point([0, 0.8]),
            Point([18000, 0.8]),
            Point([18000, 2.8]),
        ]
    )
)
domain = OperationalDomain(
    axes=axes,
    boundary=boundary,
    experiment_points=ExperimentPoints(point_sets=[]),
)

save_xml(path, domain)
loaded = load_xml(path)

assert len(loaded.axes) == 2
assert len(loaded.boundary.shape) == 4

print(f"saved to: {path}")
print(f"axes: {len(loaded.axes)}")
print(f"boundary points: {len(loaded.boundary.shape)}")
with open(path) as handle:
    print(handle.read())
