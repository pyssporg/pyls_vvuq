from __future__ import annotations

from pylsuq import (
    Axes,
    Axis,
    Boundary,
    ConvexHull,
    ExperimentPoints,
    ExperimentSet,
    ExperimentSetup,
    ForwardUncertaintyQuantification,
    Model,
    OperationalDomain,
    ParameterSet,
    Point,
    load_xml,
    save_xml,
)


def test_operational_domain_round_trip(tmp_path):
    domain = OperationalDomain(
        axes=Axes([Axis(name="mach", unit="1"), Axis(name="alt", unit="m")]),
        boundary=Boundary(
            ConvexHull(
                [
                    Point([0, 0]),
                    Point([0, 0.8]),
                    Point([18000, 0.8]),
                    Point([18000, 2.8]),
                ]
            )
        ),
        experiment_points=ExperimentPoints(point_sets=[]),
    )

    path = tmp_path / "operational_domain.xml"
    save_xml(path, domain)
    loaded = load_xml(path)

    assert isinstance(loaded, OperationalDomain)
    assert [axis.name for axis in loaded.axes] == ["mach", "alt"]
    assert len(loaded.boundary.shape) == 4
    assert len(loaded.experiment_points) == 0


def test_experiment_setup_round_trip(tmp_path):
    setup = ExperimentSetup(
        Model(name="Example model", file="Example.fmu"),
        ExperimentSet(ForwardUncertaintyQuantification(ParameterSet())),
        name="Example setup",
    )

    path = tmp_path / "experiment_setup.xml"
    save_xml(path, setup)
    loaded = load_xml(path)

    assert isinstance(loaded, ExperimentSetup)
    assert loaded.name == "Example setup"
    assert loaded.model.name == "Example model"
    assert loaded.model.file == "Example.fmu"
    assert isinstance(loaded.experiment_set.forward_uq.parameter_set, ParameterSet)
