"""S11, Chapter 10, fig:ine-tickets. A bar model of 50 euros and tickets of 7 euros, at scale 0.2 cm for each euro.
Seven tickets (49 euros) end before the accent line at 50; eight tickets (56 euros) cross it. The program computes
50 // 7 = 7 and asserts 7 * 7 <= 50 < 7 * 8."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

BUDGET, PRICE, SC = 50, 7, 0.2


def tikz() -> str:
    n = BUDGET // PRICE
    assert PRICE * n <= BUDGET < PRICE * (n + 1)
    out, end = bar(0, 1.6, [(BUDGET, "50", "e")], scale=SC)
    out += text(-0.2, 1.9, "you have", anchor="east", size="\\small")
    code, e7 = bar(0, 0.8, [(PRICE, "7", "n")] * n + [(BUDGET - PRICE * n, "", "w")], scale=SC)
    out += code + text(-0.2, 1.1, f"${n}$ tickets", anchor="east", size="\\small")
    out += text(end + 0.2, 1.1, f"${PRICE * n} \\le {BUDGET}$", anchor="west", size="\\small")
    code, e8 = bar(0, 0.0, [(PRICE, "7", "n")] * n + [(PRICE, "7", "e")], scale=SC)
    out += code + text(-0.2, 0.3, f"${n + 1}$ tickets", anchor="east", size="\\small")
    out += text(e8 + 0.2, 0.3, f"${PRICE * (n + 1)} > {BUDGET}$", anchor="west", size="\\small")
    out += f"\\draw[accent, line width={CURVE}pt] ({end:.3f},-0.25) -- ({end:.3f},2.45);\n"
    return out
