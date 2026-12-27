"""S11, Chapter 2, fig:wri-bar-parts. Ana has n cards, Ben 3 times as many, Cara 5 more than Ana: together 5n + 5.
The bar n is drawn 6 units long (any length works); the program asserts n + 3n + n + 5 = 5n + 5 at n = 6."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

N, MORE = 6, 5
SC = 0.28


ALT = ("Three bars. The bar of Ana is one part n. The bar of Ben is three parts n, 3n. The bar of Cara is one part "
       "n and a grey part 5, n plus 5. Below stands together: n plus 3n plus n plus 5 equals 5n plus 5.")


@figure("s11-wri-bar-parts", alt=ALT)
def tikz(_canvas) -> str:
    out = ""
    assert N + 3 * N + N + MORE == 5 * N + 5
    rows = [("Ana", [(N, "n", "x")], "n"), ("Ben", [(N, "n", "x")] * 3, "3n"), ("Cara", [(N, "n", "x"), (MORE, "5", "n")], "n + 5")]
    for i, (name, segs, lab) in enumerate(rows):
        y = -i * 0.85
        out += text(-0.2, y + 0.3, name, anchor="east")
        c, e = bar(0, y, segs, scale=SC)
        out += c + text(e + 0.2, y + 0.3, f"${lab}$", anchor="west")
    out += text(0, -2.25, "together: $n + 3n + n + 5 = 5n + 5$", anchor="west")
    return out
