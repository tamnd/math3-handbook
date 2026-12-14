"""S11, Chapter 4, fig:sam-opening. Three machines get the same input 5: A adds 3 and doubles, B doubles and adds 6,
C doubles and adds 3. The outputs are computed here; A and B agree (16), C does not (13)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

X = 5
MACHINES = [("A", ["+\\,3", "\\times 2"], lambda x: (x + 3) * 2),
            ("B", ["\\times 2", "+\\,6"], lambda x: 2 * x + 6),
            ("C", ["\\times 2", "+\\,3"], lambda x: 2 * x + 3)]


def tikz() -> str:
    out = ""
    for i, (name, steps, f) in enumerate(MACHINES):
        y = -i * 1.7
        out += text(-1.0, y, f"\\textbf{{{name}}}", anchor="east", size="\\large")
        out += machine(0.0, y, steps, f"{X}", f"{f(X)}")
    assert MACHINES[0][2](X) == MACHINES[1][2](X) == 16 and MACHINES[2][2](X) == 13
    return out
