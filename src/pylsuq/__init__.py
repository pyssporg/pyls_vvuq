from pylsuq.domelem import load_xml, save_xml
from pylsuq.errors import (
    XmlMappingError,
    XmlSchemaValidationError,
    XmlSchemaValidationWarning,
)
from pylsuq.lsuq import (
    Activities,
    ActivityDomain,
    Axes,
    Axis,
    Boundary,
    Calibration,
    Cauchy,
    CauchyTolerance,
    ConvexHull,
    Domains,
    ErrorMetric,
    ExperimentPoints,
    ForwardUncertaintyQuantification,
    GDistribution,
    HyperRectangle,
    LatinHypercube,
    Model,
    MonotoneSplineCDF,
    Normal,
    NormalTolerance,
    ObservedVariable,
    ObservedVariables,
    OperationalDomain,
    Parameters,
    ParameterSet,
    Point,
    Points,
    PointSet,
    PseudoRandom,
    Results,
    ResultSet,
    SamplingMethod,
    SensitivityAnalysis,
    TypedOperationalDomain,
    TypedOperationalDomainKind,
    UncertainParameter,
    UncertaintyQuantification,
    Uniform,
    UniformTolerance,
    Validation,
    VendorSpecific,
    Verification,
    Weibull,
)


__version__ = "0.2.0"


# Lightweight wrappers for plotting functions, to avoid auto-import of plotly, numpy and scipy
def add_domain_plot(*args, **kwargs):
    from .plotting import add_domain_plot as _add_domain_plot

    return _add_domain_plot(*args, **kwargs)


def add_boundary_plot(*args, **kwargs):
    from .plotting import add_boundary_plot as _add_boundary_plot

    return _add_boundary_plot(*args, **kwargs)


__all__ = [
    "Activities",
    "ActivityDomain",
    "Axes",
    "Axis",
    "Boundary",
    "Calibration",
    "Cauchy",
    "CauchyTolerance",
    "ConvexHull",
    "Domains",
    "ErrorMetric",
    "ExperimentPoints",
    "ForwardUncertaintyQuantification",
    "GDistribution",
    "Hull",
    "HyperRectangle",
    "LatinHypercube",
    "Model",
    "MonotoneSplineCDF",
    "Normal",
    "NormalTolerance",
    "ObservedVariable",
    "ObservedVariables",
    "OperationalDomain",
    "ParameterSet",
    "Parameters",
    "Point",
    "PointSet",
    "Points",
    "PseudoRandom",
    "ResultSet",
    "Results",
    "SamplingMethod",
    "SensitivityAnalysis",
    "TypedOperationalDomain",
    "TypedOperationalDomainKind",
    "UncertainParameter",
    "UncertaintyQuantification",
    "Uniform",
    "UniformTolerance",
    "Validation",
    "VendorSpecific",
    "Verification",
    "Weibull",
    "XmlMappingError",
    "XmlSchemaValidationError",
    "XmlSchemaValidationWarning",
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
