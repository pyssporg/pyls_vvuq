from __future__ import annotations

import pyssp_vv.region
import pytest

from pylsuq import Hull, Point, to_pylsuq


def test_hull_is_pyssp_vv_region_hull():
    assert Hull is pyssp_vv.region.Hull


def test_accepts_pylsuq_points():
    hull = Hull.from_points([Point([0, 0]), Point([0, 1]), Point([1, 1])])

    assert hull.area == pytest.approx(0.5)


def test_empty_and_to_pylsuq():
    empty = Hull.empty()

    assert empty.area == pytest.approx(0.0)
    assert not empty.contains((0.0, 0.0))

    xml_hull = to_pylsuq(Hull.from_box([0, 0], [1, 1]))

    assert len(xml_hull.points) == 4
    assert all(isinstance(point, Point) for point in xml_hull.points)
