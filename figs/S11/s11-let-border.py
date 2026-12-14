"""S11, Chapter 1, fig:let-border. A square pond of side n with a border of square tiles. For n = 4 the border has 4n + 4 = 20 tiles."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

N = 4
S = 0.45


def tikz() -> str:
    out = ""
    count = 0
    for i in range(N + 2):
        for j in range(N + 2):
            if i in (0, N + 1) or j in (0, N + 1):
                count += 1
                out += f"\\filldraw[draw=ink, fill=muted!40, line width=0.5pt] ({i * S:.2f},{j * S:.2f}) rectangle ({(i + 1) * S:.2f},{(j + 1) * S:.2f});\n"
    assert count == 4 * N + 4
    out += f"\\filldraw[draw=ink, fill=accent!15, line width=0.6pt] ({S:.2f},{S:.2f}) rectangle ({(N + 1) * S:.2f},{(N + 1) * S:.2f});\n"
    out += text((N + 2) * S / 2, (N + 2) * S / 2, "pond")
    out += span(S, (N + 1) * S, -0.35, f"n = {N}", above=False)
    return out
