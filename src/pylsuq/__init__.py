from pylsuq.domelem import load_xml, save_xml
from pylsuq.lsuq import (
    Axes,
    Axis,
    Boundary,
    Box,
    ConvexHull,
    ExperimentPoints,
    ExperimentSet,
    ExperimentSetup,
    ForwardUncertaintyQuantification,
    Model,
    OperationalDomain,
    Parameter,
    Parameters,
    ParameterSet,
    Point,
    Points,
    PointSet,
    UncertainParameter,
)

__all__ = [
    "Axes",
    "Axis",
    "Boundary",
    "Box",
    "ConvexHull",
    "ExperimentPoints",
    "ExperimentSet",
    "ExperimentSetup",
    "ForwardUncertaintyQuantification",
    "Hull",
    "Model",
    "OperationalDomain",
    "Parameter",
    "ParameterSet",
    "Parameters",
    "Point",
    "PointSet",
    "Points",
    "UncertainParameter",
    "load_xml",
    "save_xml",
    "to_pylsuq",
]

_GEOMETRY_NAMES = frozenset({"Hull", "to_pylsuq"})


def __getattr__(name: str):
    if name in _GEOMETRY_NAMES:
        try:
            import importlib

            geometry = importlib.import_module("pylsuq.geometry")
        except ImportError as exc:
            raise ImportError(
                "pylsuq geometry support requires pyssp_vv; "
                "install it with `pip install pylsuq[geometry]`"
            ) from exc
        return getattr(geometry, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
