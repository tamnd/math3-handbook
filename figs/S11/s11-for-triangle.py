"""S11, Chapter 11, fig:for-triangle. The triangle of d, v and t as a row of panels. (a) The triangle: d over the
product vt. (b) to (d) Cover one letter; the two letters left show the formula for it. The program checks the three
formulas with d = 120, v = 60, t = 2."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

S = 2.0


def tri(cover):
    h = S * 0.87
    out = f"\\filldraw[draw=ink, fill=accent!12, line width={VECTOR}pt] (0,0) -- ({S:.2f},0) -- ({S / 2:.2f},{h:.2f}) -- cycle;\n"
    out += f"\\draw[ink, line width={VECTOR}pt] ({S * 0.21:.2f},{h * 0.42:.2f}) -- ({S * 0.79:.2f},{h * 0.42:.2f});\n"
    out += f"\\draw[ink, line width={VECTOR}pt] ({S / 2:.2f},0) -- ({S / 2:.2f},{h * 0.42:.2f});\n"
    pos = {"d": (S / 2, h * 0.62), "v": (S * 0.33, h * 0.2), "t": (S * 0.67, h * 0.2)}
    for k, (px, py) in pos.items():
        if k == cover:
            out += f"\\filldraw[draw=ink, fill=muted!70, line width={CONSTR}pt] ({px - 0.2:.2f},{py - 0.19:.2f}) rectangle ({px + 0.2:.2f},{py + 0.19:.2f});\n"
        else:
            out += text(px, py, f"${k}$", size="\\large")
    return out


def tikz() -> str:
    d, v, t = 120, 60, 2
    assert d == v * t and v == d / t and t == d / v
    items = [(tri(""), S, "the triangle"), (tri("d"), S, "$d = vt$"), (tri("v"), S, "$v = \\frac{d}{t}$"),
             (tri("t"), S, "$t = \\frac{d}{v}$")]
    return panels(items, gap=0.8, ycap=-0.2)
