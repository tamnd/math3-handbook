"""F9, Chapter 5, fig:fnam-comprehension. The name of a subset: for each name of the domain, the conditions that force."""

from mhb.figlib import FULL, figure, tint

WIDTH = 6.0
ROWS = [(r"\sigma", [(0.6, 2.9)]), (r"\rho", [(0.0, 1.2), (3.9, 5.1)]), (r"\pi", [(1.8, 4.6)])]
GENERIC = 2.4
MEETS = [any(a < GENERIC < b for a, b in parts) for _, parts in ROWS]
assert MEETS == [True, False, True]

ALT = ("Three long bars, one for each of the names sigma, rho and pi. A part of each bar is coloured. A vertical line for "
       "the generic filter G crosses the three bars. It goes through the coloured part of the first and the third bar "
       "and through a white part of the second. At the right: sigma_G is in, rho_G is not in, pi_G is in.")


@figure("f9-fnam-comprehension", size=(FULL * 0.8, 1.7), alt=ALT)
def comprehension(c):
    for k, ((name, parts), on) in enumerate(zip(ROWS, MEETS)):
        y = -0.95 * k
        for a, b in parts:
            c.polygon([(a, y - 0.25), (b, y - 0.25), (b, y + 0.25), (a, y + 0.25)], color="accent", width=0.5,
                      fill=tint("accent", 0.75))
        c.polygon([(0, y - 0.25), (WIDTH, y - 0.25), (WIDTH, y + 0.25), (0, y + 0.25)], color="ink", width=0.8)
        c.label((0, y), name, pos="left", size="footnotesize", gap=7)
        c.label((WIDTH, y), name + ("_G \\in" if on else "_G \\notin") + " B", pos="right", size="footnotesize",
                color="accent" if on else "muted", gap=7)
        if on:
            c.point((GENERIC, y), r=2.4, color="accent")
    c.segment((GENERIC, 0.55), (GENERIC, -2.4), color="accent", width=1.2)
    c.label((GENERIC, 0.55), "G", pos="above", size="footnotesize", color="accent", gap=3)
