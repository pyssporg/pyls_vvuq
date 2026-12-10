# pylsuq

Python binding for the LS-UQ (Uncertainty Quantification) information model
from the OpenSCALING project. It maps LS-UQ XML documents to Python dataclasses
and back, and includes the SSP elements (SSC, SSD, SSV) that the model reuses.

The package has three parts:

- the LS-UQ and SSP dataclasses (`pylsuq.lsuq`, `pylsuq.ssc`, `pylsuq.ssd`,
  `pylsuq.ssv`);
- a small XML <-> dataclass mapper (`pylsuq.domelem`) with `load_xml` and
  `save_xml`;
- an optional `geometry` extra that exposes the 2D `Hull` region primitive from
  `pyssp-vv` and the `to_pylsuq` conversion.

## Requirements

- Python 3.11 is the tested version. The LS-UQ mapping uses 3.10+ language
  features; `pylsuq.ssv` additionally needs 3.12 (`itertools.batched`).
- `lxml` (installed automatically).
- `pyssp-vv >= 0.4.0` only for the `geometry` extra.

## Install

From a checkout:

```sh
python -m venv .venv
. .venv/bin/activate
pip install -e .
```

With hull geometry:

```sh
pip install -e ".[geometry]"
```

`pyssp-vv` is not on PyPI yet. Install it from the pyssp_dev checkout first:

```sh
pip install -e ../pyssp_dev/repos/pyssp_vv
pip install -e ".[geometry]"
```

The base install is `lxml`-only: `import pylsuq` does not load `numpy` or
`pyssp_vv`; geometry is imported on first use of `Hull` or `to_pylsuq`.

## Quickstart

Build an operational domain and round-trip it through XML:

```python
from pylsuq import (
    Axes, Axis, Boundary, ConvexHull, ExperimentPoints,
    OperationalDomain, Point, load_xml, save_xml,
)

domain = OperationalDomain(
    axes=Axes([Axis(name="mach", unit="1"), Axis(name="alt", unit="m")]),
    boundary=Boundary(ConvexHull([
        Point([0, 0]), Point([0, 0.8]),
        Point([18000, 0.8]), Point([18000, 2.8]),
    ])),
    experiment_points=ExperimentPoints(point_sets=[]),
)

save_xml("operational-domain.xml", domain)
loaded = load_xml("operational-domain.xml")
print(len(loaded.axes), len(loaded.boundary.shape))  # 2 4
```

`load_xml` chooses the class from the document root tag
(`OperationalDomain`, `ExperimentSetup`), so no factory call is needed.

## Examples

Runnable scripts in `examples/`, each writing to the system temp directory and
printing the XML it produced:

| Script | Shows | Needs |
| --- | --- | --- |
| `examples/01_operational_domain.py` | build, save, load an `OperationalDomain` | base |
| `examples/02_hull_binding.py` | `Hull` -> `to_pylsuq` -> `Boundary`, round-trip | `[geometry]` |
| `examples/03_custom_xml_mapping.py` | the mapper on a non-LS-UQ dataclass tree | base |
| `examples/04_experiment_setup.py` | full `ExperimentSetup` document | base |

From the repository root:

```sh
python examples/01_operational_domain.py
python examples/02_hull_binding.py
python examples/03_custom_xml_mapping.py
python examples/04_experiment_setup.py
```

## Model map

- Points and regions: `Point`, `Points`, `PointSet`, `Box`, `ConvexHull`,
  `Boundary`.
- Axes: `Axis`, `Axes`.
- Domain: `OperationalDomain` (document).
- Experiments: `ExperimentPoints`, `Parameter`, `Parameters`,
  `UncertainParameter`, `ParameterSet`, `ForwardUncertaintyQuantification`,
  `ExperimentSet`.
- Setup: `Model`, `ExperimentSetup` (document; SSC top-level metadata).
- SSP: `pylsuq.ssc`, `pylsuq.ssd`, `pylsuq.ssv`.

The classes are dataclasses; schema attributes are fields and absent optional
attributes are `None`. Schema coverage is partial: fields not yet modelled are
left commented in `pylsuq/lsuq.py`.

## Geometry binding

`Hull` belongs to `pyssp_vv.region`; `pylsuq` re-exports it and adds the LS-UQ
conversion:

```python
from pylsuq import Boundary, Hull, to_pylsuq

hull = Hull.from_points([(0, 0), (0, 1), (1, 1), (1, 0)])
print(hull.area, hull.contains((0.5, 0.5)), hull.signed_margin((0.5, 0.5)))
# 1.0 True 0.5

shape = to_pylsuq(hull)          # pylsuq.ConvexHull of pylsuq.Point
boundary = Boundary(shape)       # ready for OperationalDomain
```

`Hull` also provides `from_box`, `from_json`, `empty`, `intersection`, `union`,
and `variables` labels. The full script is `examples/02_hull_binding.py`.

## XML <-> Python mapping

`pylsuq.domelem` maps dataclass fields to XML. Mark XML attributes with
`xml_attr`; child-element fields need no metadata. `xml_metadata` customises a
field (for example `use_class_ns`, or the key of a `dict`), and
`is_document=True` makes a class a loadable root, so `load_xml` dispatches on
the root tag. Child lists, optionals, and unions work:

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
pip install pytest
python -m pytest
```

`tests/test_documents.py` covers the document round-trips; `tests/test_geometry.py`
covers the geometry binding and needs the `geometry` extra. `pyproject.toml`
puts `src/` on the test path, so the suite runs from the checkout without an
install.
