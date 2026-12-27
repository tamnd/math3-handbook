"""S11, Chapter 6, fig:und-bar-two. The equation 3x + 5 = 20 as a bar model, in three steps. (a) Three parts x
and a part 5 make 20. (b) Take the 5 away: the three parts make 20 - 5 = 15. (c) Cut 15 into 3 equal parts: one
part is x = 5. The numbers are computed and asserted: 3 * 5 + 5 = 20."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

A, B, R, SC = 3, 5, 20, 0.4


ALT = ("Three bars. (a), 3x plus 5 equals 20: a bar of length 20 made of three parts x and a grey part 5. (b), 3x "
       "equals 20 minus 5 equals 15: the part 5 is dashed and crossed out, and the three parts x have the length "
       "15. (c), x equals 15 divided by 3 equals 5: the first of three equal parts is marked 5, and the other two "
       "are dashed and empty.")


@figure("s11-und-bar-two", alt=ALT)
def tikz(_canvas) -> str:
    x = (R - B) // A
    assert (R - B) % A == 0 and A * x + B == R
    out, end = bar(0, 0, [(x, "x", "x")] * A + [(B, f"{B}", "n")], scale=SC)
    out += span(0, end, 0.85, f"{R}")
    out += text(end / 2, -0.2, f"(a) ${lin(A, B)} = {R}$", anchor="north")
    y = -2.3
    code, _ = bar(0, y, [(x, "x", "x")] * A + [(B, "", "e")], scale=SC)
    out += code + cross(A * x * SC + B * SC / 2, y + 0.3, 0.25)
    out += span(0, A * x * SC, y + 0.85, f"{R - B}")
    out += text(end / 2, y - 0.2, f"(b) ${lin(A, 0)} = {R} - {B} = {R - B}$", anchor="north")
    y = -4.6
    code, _ = bar(0, y, [(x, f"{x}", "x")] + [(x, "", "e")] * (A - 1), scale=SC)
    out += code + span(0, A * x * SC, y + 0.85, f"{R - B}")
    out += text(end / 2, y - 0.2, f"(c) $x = {R - B} \\div {A} = {x}$", anchor="north")
    return out
