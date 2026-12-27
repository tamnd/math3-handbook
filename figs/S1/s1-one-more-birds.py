"""S1, Chapter 2, fig:one-more-birds. (a) 5 birds and one more bird comes: 6. (b) 5 birds and one flies away: 4.

Method: the birds of each panel sit at equal steps on a wire. In (a) the new bird lands at the next place; in (b)
the last place is left empty and its bird is drawn in the air. The number on the wire is checked for each panel.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402


SCALE = 1.0  # drawn at print size: see the width in the text
STEP = 1.55
S = 1.4


def wire(y: float) -> str:
    return f"\\draw[ink,line width=1pt] {pt(-0.2, y)} -- {pt(9.8, y)};\n"


def place(k: int) -> float:
    return 0.7 + k * STEP


def panel_a(y: float) -> str:
    """Five birds on the wire, and the new bird lands at the sixth place."""
    o = wire(y)
    on_wire = [place(k) for k in range(5)]
    for x in on_wire:
        o += bird(x, y + 0.3, S)
    new = place(5)
    o += bird(new, y + 0.3, S, fill="white")
    o += arrow(new + 0.9, y + 1.45, new + 0.25, y + 0.75, color="muted", width="0.8pt")
    check_count("birds in (a)", len(on_wire) + 1, 6)
    o += text(-0.2, y + 1.3, "(a)", "\\large", anchor="west")
    return o


def panel_b(y: float) -> str:
    """Five places; the bird of the last place flies away, four stay."""
    o = wire(y)
    stay = [place(k) for k in range(4)]
    for x in stay:
        o += bird(x, y + 0.3, S)
    gone = place(4)
    o += f"\\draw[muted,{THIN},dash pattern=on 2pt off 2pt] {pt(gone, y + 0.3)} ellipse ({f(0.32 * S)} and {f(0.2 * S)});\n"
    o += bird(gone + 1.9, y + 1.25, S, fill="white")
    o += arrow(gone + 0.45, y + 0.55, gone + 1.3, y + 1.05, color="muted", width="0.8pt")
    check_count("birds left in (b)", len(stay), 4)
    o += text(-0.2, y + 1.3, "(b)", "\\large", anchor="west")
    return o


ALT = ("Two wires with birds. Top, (a): 5 birds sit in a row, and a white bird has just landed at the end; an "
       "arrow points down to it. Bottom, (b): 4 birds sit in a row, the fifth place is an empty dashed ring, and a "
       "white bird flies away from it.")


@figure("s1-one-more-birds", alt=ALT)
def tikz(_canvas) -> str:
    return scaled(panel_a(2.2) + panel_b(0.0), SCALE)
