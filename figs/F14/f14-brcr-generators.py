"""F14, Chapter 5, fig:brcr-generators. The relations of B_4 as pictures.

The program checks each relation by the action on the free group, and that each strand in the accent colour is never
behind another one.
"""

from mhb.figlib import FULL, figure

from _braids14 import artin, braid, run

RELATIONS = [([1, 2, 1], [2, 1, 2], (1,)), ([2, 3, 2], [3, 2, 3], (2,)), ([1, 3], [3, 1], (1, 3))]
for u, v, front in RELATIONS:
    assert artin(u, 4) == artin(v, 4)
    assert all(b not in front for w in (u, v) for _, b in run(w, 4)[1])

ALT = ("Three equations between braids with four strands. Left: the first strand crosses in front of the second and the "
       "third, and the crossing of these two is made last on one side and first on the other side. The fourth strand is "
       "straight. Middle: the same picture for the strands two, three and four, and the first strand is straight. Right: "
       "a crossing of the strands one and two and a crossing of the strands three and four, in both orders.")


@figure("f14-brcr-generators", size=(FULL, 1.75), alt=ALT)
def generators(a):
    names = lambda w: " ".join(f"s_{i}" for i in w)
    x = 0.0
    for u, v, front in RELATIONS:
        for word in (u, v):
            end = braid(a, word, 4, x0=x, dx=0.6, dy=3.0 / len(word), colors=["accent" if s in front else "ink" for s in (1, 2, 3, 4)])
            a.label((x + 0.9, end - 0.4), names(word), pos="center", size="footnotesize")
            if word is u:
                a.label((x + 2.4, end / 2), "=", pos="center", size="small")
            x += 3.0
        x += 0.55
