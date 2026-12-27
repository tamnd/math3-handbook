"""S11, Chapter 8, fig:fra-plan. The plan for an equation, with the long example (x - 1)/2 - (x - 3)/3 = 2 - x/6 beside each step.
The program checks every line at the solution x = 9/2 and at another number that each line is equivalent to the
next."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from fractions import Fraction as F

from mhb.figlib import figure  # noqa: E402

STEPS = [
    ("start", "\\tfrac{x - 1}{2} - \\tfrac{x - 3}{3} = 2 - \\tfrac{x}{6}",
     lambda x: ((x - 1) / 2 - (x - 3) / 3, 2 - x / 6)),
    ("1. clear the fractions", "3(x - 1) - 2(x - 3) = 12 - x", lambda x: (3 * (x - 1) - 2 * (x - 3), 12 - x)),
    ("2. expand the brackets", "3x - 3 - 2x + 6 = 12 - x", lambda x: (3 * x - 3 - 2 * x + 6, 12 - x)),
    ("3. collect like terms", "x + 3 = 12 - x", lambda x: (x + 3, 12 - x)),
    ("4. move the terms", "2x = 9", lambda x: (2 * x, F(9))),
    ("5. divide", "x = \\tfrac{9}{2}", lambda x: (x, F(9, 2))),
]


ALT = ("A chain of six boxes from top to bottom: 1 clear the fractions, 2 expand the brackets, 3 collect like "
       "terms, 4 move the terms, 5 divide, and 6 check in a dashed box. Beside the chain stands an example. It "
       "starts with x minus 1 over 2, minus x minus 3 over 3, equals 2 minus x over 6, and the next lines lead to "
       "2x equals 9, x equals 9 halves, and the check 5 quarters equals 5 quarters.")


@figure("s11-fra-plan", alt=ALT)
def tikz(_canvas) -> str:
    sol = F(9, 2)
    for _, _, f in STEPS:
        l, r = f(sol)
        assert l == r
        for t in (F(0), F(1), F(7)):           # not a solution of any line
            l, r = f(t)
            assert l != r
    out = ""
    for i, (name, tex, _) in enumerate(STEPS):
        y = -i * 0.85
        if i:
            out += f"\\filldraw[draw=ink, fill=accent!15, line width={VECTOR}pt, rounded corners=3pt] (0,{y - 0.3:.2f}) rectangle (4.2,{y + 0.3:.2f});\n"
            out += f"\\draw[ink, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] (2.1,{y + 0.55:.2f}) -- (2.1,{y + 0.32:.2f});\n"
        out += text(0.15 if i else 2.1, y, name, anchor="west" if i else "center")
        out += text(4.7, y, f"${tex}$", anchor="west")
    y = -len(STEPS) * 0.85
    out += f"\\filldraw[draw=ink, fill=white, line width={VECTOR}pt, dashed, rounded corners=3pt] (0,{y - 0.3:.2f}) rectangle (4.2,{y + 0.3:.2f});\n"
    out += f"\\draw[ink, line width={VECTOR}pt, -{{Stealth[length=5pt]}}] (2.1,{y + 0.55:.2f}) -- (2.1,{y + 0.32:.2f});\n"
    out += text(0.15, y, "6. check", anchor="west")
    l, r = STEPS[0][2](sol)
    out += text(4.7, y, f"${num(l)} = {num(l)}$", anchor="west")
    return out
