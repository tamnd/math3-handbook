"""S11, Chapter 2, fig:wri-exr-bars. Three bar models for an exercise, drawn with n = 6: (A) two bars n and a part 4;
(B) the bar n with a dashed part 2 taken off; (C) the bar n cut into two equal parts."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

N = 6
SC = 0.3


ALT = ("Three bars. Bar A is made of two parts n and a grey part 4. Bar B has the whole length n, and its last "
       "piece of length 2 is dashed and empty. Bar C has the length n and is cut into two equal parts; the first "
       "part holds a question mark.")


@figure("s11-wri-exr-bars", alt=ALT)
def tikz(_canvas) -> str:
    out = ""
    assert (N - 2) + 2 == N and N / 2 + N / 2 == N
    rows = [("A", [(N, "n", "x"), (N, "n", "x"), (4, "4", "n")]),
            ("B", [(N - 2, "", "x"), (2, "", "e")]),
            ("C", [(N / 2, "", "x"), (N / 2, "", "x")])]
    out += text(-0.2, 0.3, "A", anchor="east")
    c, e = bar(0, 0, rows[0][1], scale=SC)
    out += c
    y = -1.3
    out += text(-0.2, y + 0.3, "B", anchor="east")
    c, e = bar(0, y, rows[1][1], scale=SC)
    out += c + span(0, N * SC, y + 0.9, "n") + span((N - 2) * SC, N * SC, y - 0.3, "2", above=False)
    y = -3.4
    out += text(-0.2, y + 0.3, "C", anchor="east")
    c, e = bar(0, y, rows[2][1], scale=SC)
    out += c + span(0, N * SC, y + 0.9, "n") + text(N / 4 * SC, y + 0.3, "?")
    return out
