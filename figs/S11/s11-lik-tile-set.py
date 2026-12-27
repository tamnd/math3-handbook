"""S11, Chapter 3, fig:lik-tile-set. The six kinds of algebra tiles, each with its value under it. The long side of
the x tile (TX in _s11.py) is not a whole number of unit sides, because x is any number."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from _s11_lik import small_neg

from mhb.figlib import figure  # noqa: E402

KINDS = [("1", "$1$"), ("-1", "$-1$"), ("x", "$x$"), ("-x", "$-x$"), ("xx", "$x^2$"), ("-xx", "$-x^2$")]


ALT = ("Six algebra tiles in a row: a small grey square 1, a small dashed square minus 1, a long tinted tile x, a "
       "long dashed tile minus x, a large tinted square x squared, and a large dashed square minus x squared.")


@figure("s11-lik-tile-set", alt=ALT)
def tikz(_canvas) -> str:
    assert abs(TX / TU - round(TX / TU)) > 0.1
    out, x = "", 0.0
    for k, name in KINDS:
        c, w, h = tile(x, 0, k)
        out += small_neg(c)
        out += text(x + w / 2, -0.35, name, size="\\small")
        x += w + 0.7
    return out
