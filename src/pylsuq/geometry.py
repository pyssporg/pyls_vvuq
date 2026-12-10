"""LS-UQ binding for hull geometry.

The geometry is owned by :mod:`pyssp_vv.region`; this module only adapts it to
the LS-UQ document model.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from pyssp_vv.region import Hull

if TYPE_CHECKING:
    from pylsuq.lsuq import ConvexHull

__all__ = ["Hull", "to_pylsuq"]


def to_pylsuq(hull: Hull) -> ConvexHull:
    """Convert a :class:`pyssp_vv.region.Hull` to an LS-UQ ``ConvexHull``."""
    from pylsuq.lsuq import ConvexHull, Point

    return ConvexHull(points=[Point([x, y]) for x, y in hull.vertices])
