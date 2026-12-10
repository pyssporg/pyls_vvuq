from __future__ import annotations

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
    TypedOperationalDomain,
    TypedOperationalDomainKind,
    UncertainParameter,
    UncertaintyQuantification,
    load_xml,
    save_xml,
)


def _axes() -> Axes:
    return Axes([Axis(name="mach", unit="1"), Axis(name="alt", unit="m")])


def _boundary() -> Boundary:
    return Boundary(
        ConvexHull(
            [
                Point([0, 0]),
                Point([0, 0.8]),
                Point([18000, 0.8]),
                Point([18000, 2.8]),
            ]
        )
    )


def test_root_and_typed_domain_round_trip(tmp_path):
    domains = Domains()
    domains.add_typed_operational_domain(
        TypedOperationalDomain(
            id="OD1",
            kind=TypedOperationalDomainKind.OPERATIONAL_DESIGN_DOMAIN,
            axes=_axes(),
            boundary=_boundary(),
        )
    )
    document = UncertaintyQuantification(name="operational-domain", domains=domains)

    path = tmp_path / "operational_domain.xml"
    save_xml(path, document, validate="raise")
    loaded = load_xml(path)

    assert isinstance(loaded, UncertaintyQuantification)
    assert loaded.name == "operational-domain"
    domain = loaded.domains.typed_operational_domains[0]
    assert domain.id == "OD1"
    assert domain.kind is TypedOperationalDomainKind.OPERATIONAL_DESIGN_DOMAIN
    assert [axis.name for axis in domain.axes] == ["mach", "alt"]
    assert len(domain.boundary.shape) == 4


def test_forward_uq_activity_round_trip(tmp_path):
    activity_domain = ActivityDomain(
        id="DoUQ_1",
        kind="UncertaintyQuantification",
        axes=_axes(),
        boundary=_boundary(),
    )
    forward_uq = ForwardUncertaintyQuantification(
        parameter_set=ParameterSet(
            parameters=Parameters(
                uncertain_parameters=[
                    UncertainParameter(
                        distribution=Normal(mu=1.0, sigma=0.1), name="gain"
                    )
                ]
            )
        ),
        activity_domain_ref=activity_domain.id,
    )
    activities = Activities()
    activities.add_forward_uq(forward_uq)
    domains = Domains()
    domains.add_activity_domain(activity_domain)
    document = UncertaintyQuantification(
        name="uq-experiment", domains=domains, activities=activities
    )

    path = tmp_path / "uq_experiment.xml"
    save_xml(path, document, validate="raise")
    loaded = load_xml(path)

    assert isinstance(loaded, UncertaintyQuantification)
    loaded_activity = loaded.activities.activities[0]
    assert isinstance(loaded_activity, ForwardUncertaintyQuantification)
    assert loaded_activity.activity_domain_ref == "DoUQ_1"
    parameter = loaded_activity.parameter_set.parameters.uncertain_parameters[0]
    assert parameter.name == "gain"
    assert parameter.distribution.mu == 1.0
    assert parameter.distribution.sigma == 0.1
