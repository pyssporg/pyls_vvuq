"""Convert a pyssp-vv Hull to a document boundary and round-trip the document.

Demonstrates the ``geometry`` binding: ``Hull.from_points`` builds a convex
region with area, containment and signed-margin queries, ``to_pylsuq`` maps it
to an LS-UQ ``ConvexHull``, and the enclosing document survives a save/load
round-trip.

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
    Domains,
    Hull,
    TypedOperationalDomain,
    TypedOperationalDomainKind,
    UncertaintyQuantification,
    load_xml,
    save_xml,
    to_pylsuq,
)

path = os.path.join(tempfile.gettempdir(), "pylsuq_02_hull_binding.xml")

hull = Hull.from_points([(0, 0), (0, 1), (1, 1), (1, 0)])
assert hull.area == 1.0
assert hull.contains((0.5, 0.5))
assert hull.signed_margin((0.5, 0.5)) == 0.5

axes = Axes([Axis(name="x"), Axis(name="y")])
boundary = Boundary(to_pylsuq(hull))
domains = Domains()
domains.add_typed_operational_domain(
    TypedOperationalDomain(
        id="OD1",
        kind=TypedOperationalDomainKind.OPERATIONAL_DESIGN_DOMAIN,
        axes=axes,
        boundary=boundary,
    )
)
document = UncertaintyQuantification(name="hull-binding", domains=domains)

save_xml(path, document, validate="raise")
loaded = load_xml(path)
domain = loaded.domains.typed_operational_domains[0]
assert len(domain.boundary.shape) == 4

print(f"saved to: {path}")
print(f"hull area: {hull.area}")
print(f"contains (0.5, 0.5): {hull.contains((0.5, 0.5))}")
print(f"signed margin: {hull.signed_margin((0.5, 0.5))}")
print(f"boundary points after round-trip: {len(domain.boundary.shape)}")
with open(path) as handle:
    print(handle.read())
