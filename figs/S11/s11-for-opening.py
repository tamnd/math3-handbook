"""S11, Chapter 11, fig:for-opening. A Celsius scale and a Fahrenheit scale side by side. One height is one
temperature, so each mark of the Fahrenheit scale sits at the height of C = (F - 32) / 1.8. The program checks that
water freezes at 0 C = 32 F and boils at 100 C = 212 F, and that the oven at 350 F is at 176.7 C."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

K = 0.03            # cm for each degree Celsius
XC, XF = 0.0, 2.6   # the two scales


def f_of(c):
    return 1.8 * c + 32


def c_of(f):
    return (f - 32) / 1.8


ALT = ("Two upright scales side by side, C on the left from below 0 to 200, and F on the right from 0 to above "
       "350. Dashed lines join 0 on the left to 32, ice, on the right, and 100 on the left to 212, boiling water, "
       "on the right. A third dashed line joins 350, oven, on the right to an open dot with a question mark on the "
       "left scale.")


@figure("s11-for-opening", alt=ALT)
def tikz(_canvas) -> str:
    out = ""
    lo, hi = -20, 200
    for x in (XC, XF):
        out += f"\\draw[ink, line width={VECTOR}pt] ({x},{lo * K:.3f}) -- ({x},{hi * K:.3f});\n"
    for c in range(lo, hi + 1, 20):
        out += f"\\draw[ink, line width={CONSTR}pt] ({XC - 0.1},{c * K:.3f}) -- ({XC},{c * K:.3f});\n"
        if c % 40 == 0:
            out += text(XC - 0.15, c * K, f"${c}$", anchor="east", size="\\small")
    f = 0
    while f <= f_of(hi) + 1e-9:
        if c_of(f) >= lo:
            out += f"\\draw[ink, line width={CONSTR}pt] ({XF},{c_of(f) * K:.3f}) -- ({XF + 0.1},{c_of(f) * K:.3f});\n"
            if f % 100 == 0:
                out += text(XF + 0.15, c_of(f) * K, f"${f}$", anchor="west", size="\\small")
        f += 50
    out += text(XC, hi * K + 0.4, "$C$", size="\\large")
    out += text(XF, hi * K + 0.4, "$F$", size="\\large")
    for c, f, words in ((0, 32, "ice"), (100, 212, "boiling water")):
        assert abs(f_of(c) - f) < 1e-9
        out += f"\\draw[muted, line width={CONSTR}pt, dashed] ({XC},{c * K:.3f}) -- ({XF},{c * K:.3f});\n"
        out += dot(XC, c * K, True, r=0.06) + dot(XF, c * K, True, r=0.06)
        out += text(XF + 0.85, c * K, f"${f}$: {words}", anchor="west", size="\\small")
    oven = 350
    co = c_of(oven)
    assert abs(co - 176.67) < 0.01
    out += f"\\draw[accent, line width={VECTOR}pt, dashed] ({XC},{co * K:.3f}) -- ({XF},{co * K:.3f});\n"
    out += dot(XF, co * K, True) + f"\\filldraw[draw=accent, fill=white, line width={VECTOR}pt] ({XC},{co * K:.3f}) circle (0.09);\n"
    out += text(XF + 0.85, co * K, f"${oven}$: oven", anchor="west", size="\\small")
    out += text(XC - 0.75, co * K, "$?$", anchor="east", color="accent", size="\\large")
    return out
