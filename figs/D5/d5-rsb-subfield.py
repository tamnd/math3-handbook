"""D5, Chapter 7, fig:rsb-subfield. The dimensions of RS_16[15, k] and of its binary subcode.

The binary subcode has the defining set that we get from 1, ..., 15 - k by doubling modulo 15.
"""

from mhb.figlib import FULL, figure

N = 15


def binary(k):
    t = set()
    for s in range(1, N - k + 1):
        while s not in t:
            t.add(s)
            s = 2 * s % N
    return N - len(t)


DIM = {k: binary(k) for k in range(1, 15)}
assert list(DIM.values()) == [1] * 8 + [5, 5, 7, 7, 11, 11]

ALT = ("A bar chart for k = 1 to 14. The light bar has the height k. The dark bar inside it has the height 1 for k = 1 to "
       "8, 5 for k = 9 and 10, 7 for k = 11 and 12, and 11 for k = 13 and 14. The number stands over the dark bar.")


@figure("d5-rsb-subfield", size=(FULL, 2.5), alt=ALT, aspect="auto")
def draw(c):
    for y in (5, 10):
        c.segment((0.4, y), (14.6, y), color="light", width=0.5)
        c.label((0.1, y), str(y), pos="center", size="scriptsize", gap=0, color="muted")
    for k, b in DIM.items():
        def bar(w, h, x=k):
            return [(x - w, 0), (x + w, 0), (x + w, h), (x - w, h)]

        c.region(bar(0.38, k), color="accent")
        c.region(bar(0.2, b), color="accent", k=0)
        c.label((k, (b if b < k - 1 else k) + 0.75), str(b), pos="center", size="scriptsize", gap=0)
        c.label((k, -0.9), str(k), pos="center", size="scriptsize", gap=0, color="muted")
    c.segment((0.4, 0), (14.6, 0), color="ink", width=0.8)
    c.label((14.95, -0.9), "k", pos="center", size="footnotesize", gap=0)
