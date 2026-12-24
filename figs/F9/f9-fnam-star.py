"""F9, Chapter 5, fig:fnam-star. One round of the recursion for equality of names."""

from mhb.figlib import FULL, figure, tint

ALT = ("Four rows of boxes with arrows down. The first row is the question sigma = tau. The second row has the "
       "questions pi in sigma and pi in tau, for pi in the two domains. The third row has pi = rho with rho in the "
       "domain of sigma, and pi = rho with rho in the domain of tau. Dashed arrows lead to the last row, the "
       "question: empty name = empty name. A long arrow at the right side says that the levels go down.")


@figure("f9-fnam-star", size=(FULL * 0.85, 2.6), alt=ALT)
def star(c):
    def box(x, y, s, w, on=False):
        c.rounded_rect(x - w, y - 0.26, x + w, y + 0.26, 0.08, color="accent" if on else "ink", width=0.8,
                       fill=tint("accent", 0.88) if on else "white")
        c.label((x, y), s, pos="center", size="footnotesize")

    def down(p, q, **kw):
        c.arrow((p[0], p[1] - 0.26), (q[0], q[1] + 0.3), color="muted", width=0.8, **kw)

    x = 1.9
    for s in (-1, 1):
        down((s * 0.35, 4.2), (s * x, 3.1))
        down((s * x, 3.1), (s * x, 2.0))
        down((s * x, 2.0), (s * 0.35, 0.5), dash="dashed")
    box(0, 4.2, r"\sigma = \tau", 0.9, on=True)
    box(-x, 3.1, r"\pi \in \sigma", 0.8)
    box(x, 3.1, r"\pi \in \tau", 0.8)
    box(-x, 2.0, r"\pi = \rho", 0.8, on=True)
    box(x, 2.0, r"\pi = \rho", 0.8, on=True)
    box(0, 0.5, r"\emptyset = \emptyset", 0.9, on=True)
    c.label((-x - 0.8, 2.0), r"\rho \in \operatorname{dom}(\sigma)", pos="left", size="footnotesize", color="muted", gap=5)
    c.label((x + 0.8, 2.0), r"\rho \in \operatorname{dom}(\tau)", pos="right", size="footnotesize", color="muted", gap=5)
    c.label((-x - 0.8, 3.1), r"\pi \in \operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)", pos="left",
            size="footnotesize", color="muted", gap=5)
    c.arrow((5.2, 4.4), (5.2, 0.3), color="accent", width=1.0)
    c.text((5.75, 2.35), "level", size="scriptsize")
