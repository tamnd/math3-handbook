"""F9, Chapter 1, fig:absm-two-views. The set P of the reals of a countable model M, seen from M and from V."""

from mhb.figlib import FULL, figure, tint

N = 5
H = {0: 1, 1: 4, 2: 0, 3: 2, 4: 1}     # a list h in M: it misses the element 3 of P
G = {0: 2, 1: 0, 2: 4, 3: 1, 4: 3}     # the bijection g in V
MISSED = set(range(N)) - set(H.values())
assert MISSED == {3} and sorted(G.values()) == list(range(N))

ALT = ("Two panels, each with a frame labelled M that contains a column of dots for omega and a column of dots for P. "
       "Left panel: solid arrows of a list h go from omega to P, and one ringed dot d_h of P has no arrow. Right panel: "
       "dashed arrows of g go from omega to P and reach every dot. The letter g and a hollow point d stand outside the "
       "frame.")


@figure("f9-absm-two-views", size=(FULL * 0.95, 2.4), panels=2, alt=ALT)
def two_views(a, b):
    for c, f, dash in ((a, H, "solid"), (b, G, "dashed")):
        c.rounded_rect(-0.7, -0.75, 3.1, 2.95, 0.2, color="ink", width=0.8, fill=tint("accent", 0.96))
        c.label((-0.7, 2.95), "M", pos="below right", size="footnotesize", gap=4)
        for k in range(N):
            c.point((0.2, 2.0 - 0.5 * k), r=1.9)
            c.label((0.2, 2.0 - 0.5 * k), str(k), pos="left", size="scriptsize", gap=4)
            c.point((2.2, 2.0 - 0.5 * k), r=1.9)
        for x, s in ((0.2, r"\omega"), (2.2, "P")):
            c.label((x, 2.4), s, pos="center", size="footnotesize")
            c.label((x, -0.4), r"\vdots", pos="center", size="scriptsize")
        for k, v in f.items():
            y0, y1 = 2.0 - 0.5 * k, 2.0 - 0.5 * v
            t = 0.12 / 2.0
            c.arrow((0.2 + 0.12, y0 + t * (y1 - y0)), (2.2 - 0.12, y1 - t * (y1 - y0)), dash=dash, width=0.7,
                    color="ink" if dash == "solid" else "accent")
        c.point((3.9, 2.9), r=0.1, color="white")      # the two panels keep the same width
    for k in MISSED:
        a.circle((2.2, 2.0 - 0.5 * k), 0.15, color="accent", width=0.9)
        a.label((2.2, 2.0 - 0.5 * k), "d_h", pos="right", size="footnotesize", color="accent", gap=6)
    a.label((1.2, 2.25), "h", pos="center", size="footnotesize")
    b.label((3.5, 1.9), "g", pos="center", size="footnotesize", color="accent")
    b.point((3.4, 0.6), r=2.1, hollow=True, color="accent")
    b.label((3.4, 0.6), "d", pos="right", size="footnotesize", color="accent", gap=4)
    a.caption = "in $M$"
    b.caption = "in $\\mathbf{V}$"
