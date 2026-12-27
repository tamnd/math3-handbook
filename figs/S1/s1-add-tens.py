"""S1, Chapter 8, fig:add-tens. 34 + 20: 3 bundles and 4 sticks, and 2 more bundles. Then there are 5 bundles and 4 sticks: 54.

Method: the bundles that are added have a lighter fill; the bundles are counted before and after, and the ones do not change.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

A, B = 34, 20
H = 1.4
GAP = 0.15


ALT = ("Top row: the number 34 beside 3 dark bundles of ten and 4 loose sticks, a plus sign, and 2 white bundles "
       "of ten beside the number 20. Bottom row: the number 54 beside 3 dark bundles, 2 white bundles and 4 loose "
       "sticks.")


@figure("s1-add-tens", alt=ALT)
def tikz(_canvas) -> str:
    ta, ua = divmod(A, 10)
    tb, ub = divmod(B, 10)
    assert ub == 0
    o = tens_and_ones(1.2, 2.3, ta, ua, H, gap=GAP)[0] + text(0.4, 2.3 + H / 2, f"${A}$", "\\huge")
    x = 1.2 + ta * (BUNDLE_W + GAP) + ua * 0.24 + 0.4
    o += text(x + 0.2, 2.3 + H / 2, "$+$", "\\huge")
    o += tens_and_ones(x + 0.8, 2.3, tb, 0, H, gap=GAP, fill="white")[0]
    o += text(x + 0.8 + tb * (BUNDLE_W + GAP) + 0.6, 2.3 + H / 2, f"${B}$", "\\huge")
    o += text(0.4, H / 2, f"${A + B}$", "\\huge")
    o += tens_and_ones(1.2, 0, ta, 0, H, gap=GAP)[0]
    x2 = 1.2 + ta * (BUNDLE_W + GAP)
    o += tens_and_ones(x2, 0, tb, 0, H, gap=GAP, fill="white")[0]
    x3 = x2 + tb * (BUNDLE_W + GAP)
    o += "".join(stick(x3 + 0.05 + k * 0.24, 0, H) for k in range(ua))
    check_count("bundles after", ta + tb, (A + B) // 10)
    return scaled(o, SCALE)
