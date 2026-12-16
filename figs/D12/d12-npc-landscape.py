"""D12, Chapter 11, fig:npc-landscape. P, NP, coNP and the complete problems, drawn under the guess that P != NP.

A scheme, with no computation. NP and coNP overlap; P lies in the overlap. The NP-complete problems form a band at the
far side of NP, and the coNP-complete problems a band at the far side of coNP. The examples are the ones the chapter
names: shortest paths and primes in P (thm:npc-p-in-np, sec:npc-conp), clique, Hamiltonian cycle and subset sum
NP-complete (Chapter 12), the graphs with no Hamiltonian cycle coNP-complete, and factoring in NP and coNP with its
place unknown.
"""

import math

from mhb.figlib import FULL, figure, style, tint


def ellipse(cx, cy, rx, ry, n=96):
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]


def band(cx, cy, rx, ry, side):
    """The part of the ellipse beyond the vertical line at 0.45 of the radius, on the given side."""
    return [(x, y) for x, y in ellipse(cx, cy, rx, ry, 240) if side * (x - cx) >= 0.45 * rx]


ALT = ("Two overlapping ovals, NP on the left and coNP on the right. A circle P sits in their overlap and holds the "
       "examples shortest paths and primes. A shaded band at the left end of NP holds the NP-complete problems: "
       "clique, Hamiltonian cycle, subset sum. A shaded band at the right end of coNP holds the coNP-complete "
       "problems, such as the graphs with no Hamiltonian cycle. Factoring sits in the overlap outside P, marked "
       "with a question mark. The caption says that the picture assumes P is not NP.")


@figure("d12-npc-landscape", size=(FULL, 2.1), alt=ALT)
def landscape(c):
    for cx, side, name, words in ((-1.0, -1, "NP", ["clique", "Hamiltonian", "cycle", "subset sum"]),
                                  (1.0, 1, "coNP", ["no", "Hamiltonian", "cycle"])):
        c.polygon(band(cx, 0, 2.2, 1.0, side), color="accent", width=style.CTRL, fill=tint("accent", 0.7))
        c.polygon(ellipse(cx, 0, 2.2, 1.0), color="ink", width=style.CTRL)
        c.label((cx + side * 0.55, 0.55), r"\mathrm{" + name + "}", pos="center", size="footnotesize")
        x = cx + side * 1.55
        c.text((x, 0.95), name + "-complete", pos="above", size="scriptsize", color="accent")
        for i, w in enumerate(words):
            c.text((x, 0.3 - 0.2 * i), w, pos="center", size="scriptsize")
    c.polygon(ellipse(0, -0.15, 0.55, 0.5), color="ink", width=style.CTRL, fill="white")
    c.label((0, 0.17), r"\mathrm{P}", pos="center", size="footnotesize")
    c.text((0, -0.12), "shortest paths", pos="center", size="scriptsize")
    c.text((0, -0.36), "primes", pos="center", size="scriptsize")
    c.text((0, 0.62), "factoring ?", pos="center", size="scriptsize")
