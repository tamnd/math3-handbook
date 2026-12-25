"""D14, Chapter 1, fig:tihi-classes. The time classes of the chapter and what is known of their inclusions.

The program checks that the two dashed arcs join classes that are two lines apart, with no known strict line between them.
"""

from mhb.figlib import WIDE, figure

AT = {"D1": (0.0, 0.0), "D2": (0.0, 1.2), "P": (0.0, 2.4), "EXP": (0.0, 4.8),
      "N1": (4.4, 1.2), "NP": (4.4, 3.6), "NEXP": (4.4, 6.0)}
NAME = {"D1": r"\mathrm{DTIME}(n)", "D2": r"\mathrm{DTIME}(n^2)", "P": r"\mathrm{P}", "EXP": r"\mathrm{EXP}",
        "N1": r"\mathrm{NTIME}(n)", "NP": r"\mathrm{NP}", "NEXP": r"\mathrm{NEXP}"}
# True: the inclusion is known to be strict, by the theorem of 1983 or by a hierarchy theorem.
LINES = {("D1", "N1"): True, ("D1", "D2"): True, ("D2", "P"): True, ("N1", "NP"): True,
         ("P", "NP"): False, ("NP", "EXP"): False, ("EXP", "NEXP"): False}
ARCS = [("P", "EXP"), ("NP", "NEXP")]
assert all(AT[a][1] < AT[b][1] for a, b in LINES)   # the larger class is higher
for a, b in ARCS:
    steps = [m for m in AT if (a, m) in LINES and (m, b) in LINES]
    assert len(steps) == 1 and not LINES[a, steps[0]] and not LINES[steps[0], b]

ALT = ("Seven classes in two columns, joined by lines that go up from a class to a larger one. The left column has, "
       "from below, DTIME(n), DTIME(n squared), P and EXP. The right column has NTIME(n), NP and NEXP. Thick lines "
       "go from DTIME(n) to NTIME(n) and to DTIME(n squared), from DTIME(n squared) to P, and from NTIME(n) to NP. "
       "Thin lines go from P to NP, from NP to EXP and from EXP to NEXP. A dashed arc at the left goes from P to EXP, "
       "and one at the right goes from NP to NEXP.")


@figure("d14-tihi-classes", size=(WIDE, 3.3), aspect="auto", alt=ALT)
def classes(c):
    w = {"D1": 0.72, "D2": 0.76, "N1": 0.72, "P": 0.3, "EXP": 0.42, "NP": 0.32, "NEXP": 0.5}
    h = 0.26
    for (a, b), strict in LINES.items():   # the white boxes cover the ends of the lines
        c.segment(AT[a], AT[b], width=2.0 if strict else 0.6, color="accent" if strict else "ink")
    for (a, b), side in zip(ARCS, (-1, 1)):
        (x, y0), (_, y1) = AT[a], AT[b]
        pts = []
        for i in range(41):
            s = i / 40
            edge = (1 - s) * w[a] + s * w[b]   # from the side of one box to the side of the other
            pts.append((x + side * (edge + 4 * 0.6 * s * (1 - s)), y0 + s * (y1 - y0)))
        c.path(pts, color="accent", width=1.2, dash="dashed")
    for n, (x, y) in AT.items():
        c.rounded_rect(x - w[n], y - h, x + w[n], y + h, 0.08, color="muted", width=0.4, fill="white")
        c.label((x, y), NAME[n], pos="center", size="footnotesize")
    c.view(-1.4, 5.8, -0.4, 6.4)
