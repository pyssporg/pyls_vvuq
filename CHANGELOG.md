# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-12-10

### Added

- `UncertaintyQuantification` document model: domains, activity domains,
  forward-UQ/verification/validation activities, distributions, sampling
  methods, results, and the typed operational-domain hierarchy.
- Bundled LS-UQ and SSP XSD schemas with `validate="raise" | "warn" | "off"`
  on `save_xml`/`load_xml`, and `pylsuq.errors` diagnostics.
- Optional `geometry` extra: the `pyssp_vv.region.Hull` primitive re-exported
  as `pylsuq.Hull`, plus `to_pylsuq` for LS-UQ `ConvexHull` boundaries.
- Four runnable examples and a getting-started README.
- CI: ruff + pytest on Python 3.11/3.12, and a wheel/sdist release workflow.

### Changed

- Document round-trip tests target the `UncertaintyQuantification` root.
- Require Python >= 3.11; `itertools.batched` has a fallback before 3.12.

### Fixed

- Matplotlib domain colours read `axes.prop_cycle` instead of a private
  `_cycler_items` attribute.

## [0.1.0] - 2026-11-09

### Added

- Python implementation of the LS-UQ standard: `load_xml` / `save_xml` with
  dataclass-backed XML mapping.
- First public release; wheel and sdist published from tagged CI builds.
