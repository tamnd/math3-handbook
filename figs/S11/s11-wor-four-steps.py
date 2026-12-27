"""S11, Chapter 9, fig:wor-four-steps. The four steps of a word problem as panels (a) to (d), with the numbers of the
example of the shirts: 6 euros a shirt, 15 euros delivery, a bill of 117 euros. The program solves 6n + 15 = 117 and
asserts the check of step (d)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

PRICE, DELIVERY, BILL = 6, 15, 117
N = (BILL - DELIVERY) // PRICE
W, H = 2.7, 1.5


def card(lines):
    out = f"\\filldraw[draw=ink, fill=accent!15, line width={VECTOR}pt, rounded corners=3pt] (0,0) rectangle ({W},{H});\n"
    k = len(lines)
    for i, s in enumerate(lines):
        out += text(W / 2, H / 2 + ((k - 1) / 2 - i) * 0.45, s)
    return out


ALT = ("Four boxes joined by arrows. (a), name: n shirts. (b), write: 6n plus 15 equals 117. (c), solve: 6n equals "
       "102, n equals 17. (d), check, answer: 17 times 6 plus 15 equals 117, 17 shirts. A dashed arrow marked the "
       "story goes from the last box back to the first.")


@figure("s11-wor-four-steps", alt=ALT)
def tikz(_canvas) -> str:
    assert PRICE * N + DELIVERY == BILL
    items = [
        (card(["$n$", "shirts"]), W, "name"),
        (card([f"${PRICE}n + {DELIVERY} = {BILL}$"]), W, "write"),
        (card([f"${PRICE}n = {BILL - DELIVERY}$", f"$n = {N}$"]), W, "solve"),
        (card([f"${N} \\cdot {PRICE} + {DELIVERY} = {BILL}$", f"{N} shirts"]), W, "check, answer"),
    ]
    G = 0.7
    out = panels(items, gap=G, ycap=-0.15)
    for k in range(3):
        x = (k + 1) * W + k * G
        out += f"\\draw[ink, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] ({x + 0.08:.3f},{H / 2:.3f}) -- ({x + G - 0.08:.3f},{H / 2:.3f});\n"
    xe = 3 * (W + G) + W / 2
    out += f"\\draw[accent, line width={VECTOR}pt, dashed, -{{Stealth[length=5pt]}}] ({xe:.2f},{H:.2f}) -- ({xe:.2f},{H + 0.45:.2f}) -- ({W / 2:.2f},{H + 0.45:.2f}) -- ({W / 2:.2f},{H:.2f});\n"
    out += text((xe + W / 2) / 2, H + 0.7, "the story", size="\\small")
    return out
