#! python3  # noqa: E265

from qgis.core import Qgis

from .compactness_expressions import compactness_pp
from .compactness_expressions import compactness_schwartz
from .compactness_expressions import compactness_reock
from .compactness_expressions import compactness_box_reock
from .compactness_expressions import compactness_lw

if Qgis.QGIS_VERSION_INT > 34200:
    from .compactness_expressions import compactness_skew


