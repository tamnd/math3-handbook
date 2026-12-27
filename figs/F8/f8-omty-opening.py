"""F8 Chapter 8, fig:omty-opening. A model of true arithmetic: the numerals form an initial segment, with a cloud
of nonstandard elements above them.

The values of the numerals 0, ..., 6 stand at x = 0, ..., 6 on the line. The cloud is a rounded box from x = 8 to
x = 12 with a few dots in it. The program checks that the numerals go up, that each dot of the cloud lies inside the
box, and that the whole box lies to the right of (above) each numeral, as part 2 of prop:pa-standard-initial says.
"""

from mhb.figlib import FULL, figure, tint

NUMERALS = list(range(7))
CLOUD = (8.0, -0.55, 12.4, 0.55)  # x0, y0, x1, y1
DOTS = [(8.5, 0.1), (9.1, -0.25), (9.6, 0.3), (10.2, -0.05), (10.8, 0.25), (11.3, -0.3), (11.9, 0.05)]

assert all(a < b for a, b in zip(NUMERALS, NUMERALS[1:]))
assert all(CLOUD[0] < x < CLOUD[2] and CLOUD[1] < y < CLOUD[3] for x, y in DOTS)
assert CLOUD[0] > max(NUMERALS) + 1

ALT = ("A row of seven dots labeled 0 to 6, the values of the numerals, followed by three small dots. To the right, "
       "above all of them in the order, a shaded cloud holds more dots. It is labeled nonstandard elements.")


@figure("f8-omty-opening", size=(FULL * 0.68, 1.1), alt=ALT)
def opening(c):
    c.segment((-0.4, 0), (CLOUD[2] + 0.4, 0), color="muted", width=0.5, arrow="->")
    for n in NUMERALS:
        c.point((n, 0), r=1.8)
        c.label((n, 0), rf"\bar{{{n}}}", pos="below", size="footnotesize", gap=4)
    for x in (6.6, 7.0, 7.4):
        c.point((x, 0), r=0.7, color="muted")
    c.rounded_rect(*CLOUD, 0.45, fill=tint("accent", 0.85), color=tint("accent", 0.5), width=0.6)
    for p in DOTS:
        c.point(p, r=1.6, color="accent")
    c.text(((CLOUD[0] + CLOUD[2]) / 2, CLOUD[3]), "nonstandard elements", pos="above", size="footnotesize", gap=3)
    c.text((3.0, 0.15), "standard part", pos="above", size="footnotesize", gap=3)
