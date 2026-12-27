"""S11, Chapter 2, fig:wri-opening. Ana has n stickers, Tom has 3 more, and together they have 25. The program
solves 2n + 3 = 25 (n = 11), asserts it, and draws the bars to scale: n is 11 units long and the known part 3 units."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

N, MORE, TOTAL = 11, 3, 25
SC = 0.3


ALT = ("Two bars. The bar of Ana is one part n. The bar of Tom is one part n and a grey part 3. A bracket joins "
       "both bars and says together 2n plus 3 equals 25.")


@figure("s11-wri-opening", alt=ALT)
def tikz(_canvas) -> str:
    assert N + N + MORE == TOTAL
    out = text(-0.2, 1.25, "Ana", anchor="east") + text(-0.2, 0.3, "Tom", anchor="east")
    c, e1 = bar(0, 0.95, [(N, "n", "x")], scale=SC)
    out += c
    c, e2 = bar(0, 0, [(N, "n", "x"), (MORE, "3", "n")], scale=SC)
    out += c
    x = e2 + 0.35
    out += f"\\draw[ink, line width={VECTOR}pt] ({x - 0.12:.2f},0) -- ({x:.2f},0) -- ({x:.2f},1.55) -- ({x - 0.12:.2f},1.55);\n"
    out += text(x + 0.15, 0.78, "together $2n + 3 = 25$", anchor="west")
    return out
