"""S11, Chapter 2, fig:wri-consecutive. Three consecutive integers n, n + 1, n + 2 as columns of unit squares, for
n = 4. (a) The columns 4, 5, 6; the top square of the tallest column is in the accent colour. (b) That square moved
onto the shortest column: three columns of n + 1 = 5. The program asserts 4 + 5 + 6 = 3 * 5."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

N = 4
S = 0.42
D = 1.0          # from one column to the next


def col(x, h, top=None):
    out = ""
    for j in range(h):
        fill = top if (top and j == h - 1) else "muted!30"
        out += (f"\\filldraw[draw=ink, fill={fill}, line width={CONSTR}pt] ({x:.2f},{j * S:.2f}) rectangle "
                f"({x + S:.2f},{(j + 1) * S:.2f});\n")
    return out


def labels(labs):
    return "".join(text(S / 2 + D * i, -0.3, f"${lab}$", size="\\small") for i, lab in enumerate(labs))


def tikz() -> str:
    assert N + (N + 1) + (N + 2) == 3 * (N + 1)
    a = col(0, N) + col(D, N + 1) + col(2 * D, N + 2, "accent!45") + labels(["n", "n + 1", "n + 2"])
    a += (f"\\draw[accent, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] ({2 * D + S / 2:.2f},{(N + 2) * S + 0.1:.2f}) "
          f"to[bend right=40] ({S / 2:.2f},{N * S + 0.15:.2f});\n")
    b = col(0, N + 1, "accent!45") + col(D, N + 1) + col(2 * D, N + 1) + labels(["n + 1"] * 3)
    w = 2 * D + S
    return panels([(a, w, f"${N} + {N + 1} + {N + 2}$"), (b, w, f"$3 \\cdot {N + 1} = {3 * (N + 1)}$")], gap=1.6, ycap=-0.65)
