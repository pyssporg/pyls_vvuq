"""Build and round-trip an LS-UQ UncertaintyQuantification document.

Shows the document root, its ``Domains`` container and a
``TypedOperationalDomain`` with axes and a convex-hull boundary. The document
is saved as XML under the system temp directory, loaded back, and printed.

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
    Domains,
    Point,
    TypedOperationalDomain,
    TypedOperationalDomainKind,
    UncertaintyQuantification,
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
domains = Domains()
domains.add_typed_operational_domain(
    TypedOperationalDomain(
        id="OD1",
        kind=TypedOperationalDomainKind.OPERATIONAL_DESIGN_DOMAIN,
        name="operating envelope",
        geometryKind="convex-hull",
        axes=axes,
        boundary=boundary,
    )
)
document = UncertaintyQuantification(name="operational-domain", domains=domains)

save_xml(path, document, validate="raise")
loaded = load_xml(path)

assert isinstance(loaded, UncertaintyQuantification)
domain = loaded.domains.typed_operational_domains[0]
assert [axis.name for axis in domain.axes] == ["mach", "alt"]
assert len(domain.boundary.shape) == 4

print(f"saved to: {path}")
print(f"domains: {len(loaded.domains.typed_operational_domains)}")
print(f"axes: {len(domain.axes)}")
print(f"boundary points: {len(domain.boundary.shape)}")
with open(path) as handle:
    print(handle.read())
