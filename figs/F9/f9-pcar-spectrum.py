"""F9, Chapter 7, fig:pcar-spectrum. The cardinals of M that closure and a chain condition protect."""

from mhb.figlib import FULL, figure, tint

X = {0: r"\omega", 1: r"\omega_1", 2.6: r"\kappa", 3.6: r"\kappa^+", 4.6: r"\kappa^{++}", 5.6: r"\kappa^{+3}",
     6.6: r"\kappa^{+4}"}
END = 7.8
ROWS = [(0.0, 3.6, r"\theta = \kappa^+"), (-1.7, 5.6, r"\theta = \kappa^{+3}")]
KAPPA = 2.6
GAP = [[x for x in X if KAPPA < x < theta] for _, theta, _ in ROWS]
assert [len(g) for g in GAP] == [0, 2]

ALT = ("Two rows with the same marks omega, omega_1, dots, kappa, kappa^+, kappa^++, kappa^+3 and kappa^+4. In both "
       "rows a bar with the name closed goes from omega to kappa. In the top row a second bar with the name theta-cc "
       "starts at kappa^+ and goes on to the right, so each mark has a bar. In the bottom row the second bar starts "
       "at kappa^+3. The marks kappa^+ and kappa^++ have no bar, and hollow points stand there.")


@figure("f9-pcar-spectrum", size=(FULL * 0.95, 1.75), alt=ALT)
def spectrum(c):
    for (y, theta, name), gap in zip(ROWS, GAP):
        c.segment((0, y), (END, y), color="muted", width=0.6)
        for u, v, word in ((-0.15, KAPPA + 0.15, "closed"), (theta - 0.15, END, r"$\theta$-cc")):
            c.rounded_rect(u, y - 0.13, v, y + 0.13, 0.13, color="accent", width=0.6, fill=tint("accent", 0.8))
            c.text(((u + v) / 2, y - 0.13), word, pos="below", size="scriptsize", gap=4)
        for x, s in X.items():
            c.point((x, y), r=2.0, hollow=x in gap)
            c.label((x, y + 0.1), s, pos="above", size="footnotesize", gap=5)
        c.label((1.8, y + 0.1), r"\cdots", pos="above", size="footnotesize", gap=7)
        c.label((-0.2, y), name, pos="left", size="footnotesize", gap=8)
