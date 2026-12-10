# pylsuq

Python binding for the LS-UQ (Uncertainty Quantification) information model
from the OpenSCALING project. It maps LS-UQ XML documents to Python dataclasses
and back, and includes the SSP elements (SSC, SSD, SSV) that the model reuses.

The package has four parts:

- the LS-UQ and SSP dataclasses (`pylsuq.lsuq`, `pylsuq.ssc`, `pylsuq.ssd`,
  `pylsuq.ssv`);
- a small XML <-> dataclass mapper (`pylsuq.domelem`) with `load_xml`,
  `save_xml` and bundled XSD validation;
- an optional `geometry` extra that exposes the 2D `Hull` region primitive from
  `pyssp-vv` and the `to_pylsuq` conversion;
- optional `plotting` extras for domain and boundary plots.

## Requirements

- Python 3.11+ (`requires-python >=3.11`); CI tests 3.11 and 3.12.
- `lxml` (installed automatically).
- `pyssp-vv >= 0.4.0` only for the `geometry` extra.
- `numpy`, `scipy` and either `plotly` or `matplotlib` only for the plotting
  extras.

## Install

From a checkout:

```sh
python -m venv .venv
. .venv/bin/activate
pip install -e ".[dev]"      # pytest + ruff; add geometry to run the full suite
```

For use without the test dependencies, `pip install -e .` is enough.

With hull geometry (the extra pins the `pyssp-vv` 0.4.0 release wheel; it is
not on PyPI yet):

```sh
pip install -e ".[geometry]"
```

Inside the pyssp_dev workspace, install pylsuq with `--no-deps` and use the
editable `pyssp_vv` instead, so one provider stays in the venv.

Plotting is optional too: `pip install -e ".[plotting]"` (Plotly) or
`pip install -e ".[plotting-matplotlib]"` (Matplotlib). The base install stays
`lxml`-only: `import pylsuq` does not load numpy, pyssp_vv, plotly or matplotlib.

## Quickstart

Build an `UncertaintyQuantification` document with one operating domain and
round-trip it through XML:

```python
from pylsuq import (
    Axes, Axis, Boundary, ConvexHull, Domains, Point,
    TypedOperationalDomain, TypedOperationalDomainKind,
    UncertaintyQuantification, load_xml, save_xml,
)

axes = Axes([Axis(name="mach", unit="1"), Axis(name="alt", unit="m")])
boundary = Boundary(ConvexHull([
    Point([0, 0]), Point([0, 0.8]),
    Point([18000, 0.8]), Point([18000, 2.8]),
]))

domains = Domains()
domains.add_typed_operational_domain(TypedOperationalDomain(
    id="OD1",
    kind=TypedOperationalDomainKind.OPERATIONAL_DESIGN_DOMAIN,
    axes=axes,
    boundary=boundary,
))
document = UncertaintyQuantification(name="operational-domain", domains=domains)

save_xml("uq.xml", document, validate="raise")
loaded = load_xml("uq.xml")
print(type(loaded).__name__, len(loaded.domains.typed_operational_domains))
# UncertaintyQuantification 1
```

`load_xml` chooses the class from the document root tag, so no factory call is
needed. `validate="raise"` checks the document against its bundled XSD before
you rely on it; the default for `save_xml` is `"warn"` and for `load_xml` it is
`"off"`.

## Examples

Runnable scripts in `examples/`, each writing to the system temp directory and
printing the XML it produced:

| Script | Shows | Needs |
| --- | --- | --- |
| `examples/01_operational_domain.py` | `UncertaintyQuantification` root with a `TypedOperationalDomain` | base |
| `examples/02_hull_binding.py` | `Hull` -> `to_pylsuq` -> `Boundary`, round-trip | `[geometry]` |
| `examples/03_custom_xml_mapping.py` | the mapper on a non-LS-UQ dataclass tree | base |
| `examples/04_uq_experiment.py` | forward-UQ activity with a normal distribution | base |

From the repository root:

```sh
python examples/01_operational_domain.py
python examples/02_hull_binding.py
python examples/03_custom_xml_mapping.py
python examples/04_uq_experiment.py
```

The remaining scripts are model-specific helpers: `spec_of_*.py` write sample
XML to `examples/output/` (base install), while `load_and_plot_L90LS.py` and
`plot_domains.py` render domains and need a `plotting` extra. Some of the
`spec_of_*.py` roots are not registered documents, so `load_xml` cannot reload
their output.

## Model map

- Root: `UncertaintyQuantification` (document, bound to
  `UncertaintyQuantification.xsd`).
- Domains: `Domains`, `TypedOperationalDomain` (`TypedOperationalDomainKind`),
  `ActivityDomain`, `OperationalDomain`; boundary shapes `ConvexHull`,
  `HyperRectangle`; `Boundary`, `Point`, `Points`, `PointSet`,
  `ExperimentPoints`.
- Parameters and distributions: `Parameters`, `ParameterSet`,
  `UncertainParameter`; `Normal`, `Uniform`, `Weibull`, `Cauchy`,
  `MonotoneSplineCDF`, their `*Tolerance` forms, and the `GDistribution` alias.
- Activities: `Activities`, `ForwardUncertaintyQuantification`, `Verification`,
  `Calibration`, `Validation`, `SensitivityAnalysis`; `ObservedVariable`,
  `ObservedVariables`, `SamplingMethod`, `Results`, `ResultSet`.
- Model: `Model`.
- SSP: `pylsuq.ssc`, `pylsuq.ssd`, `pylsuq.ssv`.

The classes are dataclasses; schema attributes are fields and absent optional
attributes are `None`. Schema coverage is partial: fields not yet modelled are
left commented in `pylsuq/lsuq.py`.

## Schema validation

The LS-UQ and SSP XSD files ship in `src/pylsuq/schema/`. A document class
declares its entry-point schema (`schema="UncertaintyQuantification.xsd"`), and
`save_xml`/`load_xml` accept `validate="raise" | "warn" | "off"`. Saving writes
the file first and then validates the written XML, so a violating document can
still be inspected and errors carry real line/column numbers. Mapping failures
raise `pylsuq.XmlMappingError`; schema failures raise
`pylsuq.XmlSchemaValidationError` (or warn as
`pylsuq.XmlSchemaValidationWarning`).

## Geometry binding

`Hull` belongs to `pyssp_vv.region`; `pylsuq` re-exports it and adds the LS-UQ
conversion:

```python
from pylsuq import Boundary, Hull, to_pylsuq

hull = Hull.from_points([(0, 0), (0, 1), (1, 1), (1, 0)])
print(hull.area, hull.contains((0.5, 0.5)), hull.signed_margin((0.5, 0.5)))
# 1.0 True 0.5

shape = to_pylsuq(hull)    # pylsuq.ConvexHull of pylsuq.Point
boundary = Boundary(shape) # ready for a domain
```

`Hull` also provides `from_box`, `from_json`, `empty`, `intersection`, `union`,
and `variables` labels. The full script is `examples/02_hull_binding.py`.

## XML <-> Python mapping

`pylsuq.domelem` maps dataclass fields to XML. Mark XML attributes with
`xml_attr`; child-element fields need no metadata. `xml_metadata` customises a
field (for example `use_class_ns`, or the key of a `dict`), and
`is_document=True` makes a class a loadable root, so `load_xml` dispatches on
the root tag (add `schema=` to validate it). Child lists, optionals, unions,
and keyed dicts work:

```python
from dataclasses import dataclass, field

from pylsuq.domelem import DomElem, xml_attr


@dataclass
class Child(DomElem):
    name: str = field(metadata=xml_attr())
    age: int = field(metadata=xml_attr())
```

See `examples/03_custom_xml_mapping.py` for the complete custom document.

## Testing

```sh
pip install -e ".[dev,geometry]"   # pytest, ruff and the geometry binding
python -m pytest
```

The full suite needs the `geometry` extra because `tests/test_geometry.py`
imports `pyssp_vv.region` at module load, so with `.[dev]` alone collection
fails; this matches the CI install. Plotting tests skip cleanly when their
extra is not installed.

`tests/test_documents.py` covers the UQ document round-trips;
`tests/test_geometry.py` covers the geometry binding. `pyproject.toml` puts
`src/` on the test path, so the suite runs from the checkout without an
install.

## Development

```sh
ruff check src tests                 # same command CI runs
python -m pytest -m "not slow"
```

CI (`.github/workflows/tests.yml`) runs ruff and the non-slow tests on Python
3.11 and 3.12. `wheels.yml` builds the wheel and sdist, verifies the bundled
schemas, and smoke-tests the installed wheel.
