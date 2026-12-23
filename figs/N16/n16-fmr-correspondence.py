"""N16, Chapter 11, fig:fmr-correspondence. A set of integers as a point of the shift, and the share of a pattern.

The rule for E, fixed before the run: the integers m >= 0 with an odd number of digits 1 in base 2. The interval I has
the 24 places 0, ..., 23. The program marks each m in I with m and m + 2 in E, and asserts the number of them.
"""

from mhb.figlib import FULL, figure, tint

L = 24
W = [bin(m).count("1") % 2 for m in range(L + 2)]
GOOD = [m for m in range(L) if W[m] and W[m + 2]]
assert W[:8] == [0, 1, 1, 0, 1, 0, 0, 1] and sum(W[:L]) == 12
assert GOOD == [2, 11, 14, 19]
for m in range(L):      # the point T^m w has a one at the places 0 and 2 exactly for the marked m
    shifted = W[m:]
    assert (shifted[0] == 1 and shifted[2] == 1) == (m in GOOD)

ALT = ("A row of 26 boxes with zeros and ones for the places 0 to 25. The boxes with a one are shaded. A brace above "
       "the first 24 boxes has the name I. Under the row four arcs go from a place m to the place m + 2, where both "
       "boxes have a one. They start at 2, 11, 14 and 19.")


@figure("n16-fmr-correspondence", size=(FULL * 0.95, 1.35), alt=ALT)
def correspondence(s):
    s.label((-0.4, 0.5), r"\omega", pos="left", size="footnotesize", gap=3)
    for m, w in enumerate(W):
        s.polygon([(m, 0), (m + 1, 0), (m + 1, 1), (m, 1)], fill=tint("accent", 0.7) if w else "white", color="muted",
                  width=0.4)
        s.label((m + 0.5, 0.5), str(w), pos="center", size="footnotesize")
    s.brace((0, 1.15), (L, 1.15), "I", size="footnotesize")
    for i, m in enumerate(GOOD):
        a, b = m + 0.5, m + 2.5
        pts = [(a + (b - a) * t / 20, -0.15 - 3.2 * (t / 20) * (1 - t / 20)) for t in range(21)]
        s.polyline(pts, color="accent", width=1.0, arrow="->")
        s.label((a, -0.15), str(m), pos="below left", size="scriptsize", gap=2)
