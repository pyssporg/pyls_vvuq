"""Build and round-trip a forward-UQ activity in an LS-UQ document.

Shows the pieces of a forward UQ run: an ``ActivityDomain``, an uncertain
parameter with a normal ``Normal`` distribution inside a ``ParameterSet``, the
``ForwardUncertaintyQuantification`` activity that references the domain, and
the ``UncertaintyQuantification`` root that holds both containers.

Run from the repository root:

    python examples/04_uq_experiment.py

Prerequisites: the base install (``lxml``).
"""

import os
import tempfile

from pylsuq import (
    Activities,
    ActivityDomain,
    Axes,
    Axis,
    Boundary,
    ConvexHull,
    Domains,
    ForwardUncertaintyQuantification,
    Normal,
    Parameters,
    ParameterSet,
    Point,
    UncertainParameter,
    UncertaintyQuantification,
    load_xml,
    save_xml,
)

path = os.path.join(tempfile.gettempdir(), "pylsuq_04_uq_experiment.xml")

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
activity_domain = ActivityDomain(
    id="DoUQ_1",
    kind="UncertaintyQuantification",
    name="altitude study",
    axes=axes,
    boundary=boundary,
)

parameters = Parameters(
    uncertain_parameters=[
        UncertainParameter(distribution=Normal(mu=1.0, sigma=0.1), name="gain")
    ]
)
forward_uq = ForwardUncertaintyQuantification(
    parameter_set=ParameterSet(parameters=parameters),
    activity_domain_ref=activity_domain.id,
)
activities = Activities()
activities.add_forward_uq(forward_uq)

domains = Domains()
domains.add_activity_domain(activity_domain)
document = UncertaintyQuantification(
    name="uq-experiment", domains=domains, activities=activities
)

save_xml(path, document, validate="raise")
loaded = load_xml(path)

activity = loaded.activities.activities[0]
assert activity.activity_domain_ref == "DoUQ_1"
assert activity.parameter_set.parameters.uncertain_parameters[0].name == "gain"

print(f"saved to: {path}")
print(f"activities: {len(loaded.activities)}")
print(f"activity domain ref: {activity.activity_domain_ref}")
print(f"uncertain parameter: {activity.parameter_set.parameters.uncertain_parameters[0].name}")
with open(path) as handle:
    print(handle.read())
