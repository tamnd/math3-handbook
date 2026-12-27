"""S11, Chapter 7, fig:bot-move. Moving a term is adding the same number to both sides: (1) 5x - 3 = 2x + 9,
(2) 3 added to both sides, (3) 5x = 2x + 12. The solution x = 4 is checked on each line."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

from mhb.figlib import figure  # noqa: E402

DY = 0.95


def row(y, left, right, note=""):
    out = f"\\node[ink, anchor=east] at (-0.2,{y:.2f}) {{${left}$}};\n"
    out += f"\\node[ink] at (0,{y:.2f}) {{$=$}};\n"
    out += f"\\node[ink, anchor=west] at (0.2,{y:.2f}) {{${right}$}};\n"
    if note:
        out += f"\\node[muted, anchor=west, font=\\small] at (4.0,{y:.2f}) {{{note}}};\n"
    return out


ALT = ("Three equations under each other. First 5x minus 3 equals 2x plus 9, with an arrow marked plus 3 going "
       "down on each side. Then 5x minus 3 plus 3 equals 2x plus 9 plus 3. Then 5x equals 2x plus 12, with the "
       "note minus 3 plus 3 equals 0 and 9 plus 3 equals 12.")


@figure("s11-bot-move", alt=ALT)
def tikz(_canvas) -> str:
    # the solution is the same on every line: x = 4
    x = 4
    assert 5 * x - 3 == 2 * x + 9 and 5 * x - 3 + 3 == 2 * x + 9 + 3 and 5 * x == 2 * x + 12
    out = row(0, "5x - 3", "2x + 9")
    out += row(-DY, "5x - 3 {\\color{accent}{} + 3}", "2x + 9 {\\color{accent}{} + 3}")
    out += row(-2 * DY, "5x", "2x + 12", "$-3 + 3 = 0$, $9 + 3 = 12$")
    # the same move on both sides: an arrow down from line 1 to line 2 at each end, with its label outside
    for xa, side in ((-2.35, "east"), (2.35, "west")):
        out += f"\\draw[accent, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] ({xa:.2f},-0.2) -- ({xa:.2f},{-DY + 0.2:.2f});\n"
        lab = xa - 0.1 if side == "east" else xa + 0.1
        out += f"\\node[accent, font=\\small, anchor={side}] at ({lab:.2f},{-DY / 2:.2f}) {{$+3$}};\n"
    return out
