"""Chapter 2: 5 birds and one more come to 6; 5 birds and one flies away leave 4."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403



def wire(x0: float, x1: float, y: float) -> str:
    return f"\\draw[ink,line width=1pt] {pt(x0, y)} -- {pt(x1, y)};\n"


def tikz() -> str:
    o = panel(-0.4, -1.0, 5.3, 2.4, "") + panel(5.7, -1.0, 11.4, 2.4, "")
    o += wire(-0.2, 5.1, 0.3) + wire(5.9, 11.2, 0.3)
    for k in range(5):
        o += bird(0.3 + k * 0.85, 0.55, 0.9)
    o += bird(4.6, 1.75, 0.9, fill="white")
    o += arrow(4.4, 1.45, 4.55, 0.95, color="muted", width="0.8pt")
    o += text(2.4, -0.55, "5 and one more: 6", "\\large")
    for k in range(5):
        if k == 4:
            o += f"\\draw[muted,{THIN},dash pattern=on 2pt off 2pt] {pt(6.4 + k * 0.85, 0.55)} ellipse (0.3 and 0.2);\n"
            continue
        o += bird(6.4 + k * 0.85, 0.55, 0.9)
    o += bird(10.6, 1.8, 0.9, fill="white")
    o += arrow(9.95, 0.85, 10.35, 1.5, color="muted", width="0.8pt")
    o += text(8.5, -0.55, "5 and one flies away: 4", "\\large")
    return o
