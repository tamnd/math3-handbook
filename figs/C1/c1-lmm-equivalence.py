"""C1, Chapter 11, fig:lmm-equivalence. A diagram of the proof of Dahlquist's equivalence theorem. Two boxes on the
left, consistency (rho(1) = 0 and rho'(1) = sigma(1)) and zero-stability (the root condition), lead to the box
convergence on the right by the sufficiency part: the method as a one-step map on k values, a norm in which the
companion matrix has norm at most 1, and the discrete Gronwall lemma. Two arrows back carry the necessity parts: the
problem y' = 0 gives the root condition, and y' = 0 with y' = 1 gives consistency. The program places the boxes and
checks that they do not overlap."""

from mhb.figlib import FULL, figure, tint

BOX = {"cons": (0.0, 1.5, 3.2, 2.5), "zero": (0.0, -0.5, 3.2, 0.5), "conv": (6.8, 0.5, 9.6, 1.5)}


def overlap(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])


names = list(BOX)
assert not any(overlap(BOX[a], BOX[b]) for i, a in enumerate(names) for b in names[i + 1:])

ALT = ("A diagram with three rounded boxes. On the left, one above the other: consistent, rho(1) = 0 and rho'(1) = "
       "sigma(1); and zero-stable, the root condition. On the right: convergent. Two solid arrows go from the left "
       "boxes to the right box, labelled with the three steps of the proof of sufficiency: one-step form in k values, "
       "a norm with norm of A at most 1, and the discrete Gronwall lemma. Two dashed accent arrows go back from "
       "convergent to the left boxes: y' = 0 to the root condition, and y' = 0 and y' = 1 to consistency.")


@figure("c1-lmm-equivalence", size=(FULL, 2.0), aspect="equal", alt=ALT)
def plot(c):
    text = {"cons": ("consistent", "\\rho(1) = 0,\\ \\rho'(1) = \\sigma(1)"),
            "zero": ("zero-stable", "\\text{root condition}"), "conv": ("convergent", "")}
    for key, (x0, y0, x1, y1) in BOX.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="ink", width=0.7, fill=tint("accent", 0.92))
        head, sub = text[key]
        cy = (y0 + y1) / 2
        c.text(((x0 + x1) / 2, cy + (0.18 if sub else 0)), head, pos="center", size="small")
        if sub:
            c.label(((x0 + x1) / 2, cy - 0.2), sub, pos="center", size="footnotesize")
    c.arrow((3.3, 1.95), (6.7, 1.15), width=0.8)
    c.arrow((3.3, 0.05), (6.7, 0.85), width=0.8)
    c.text((5.0, 1.12), "one-step form,", pos="center", size="footnotesize")
    c.label((5.0, 0.8), "\\lVert A \\rVert \\le 1,\\ \\text{Gronwall}", pos="center", size="footnotesize")
    c.arrow((6.7, 1.35), (3.3, 2.25), color="accent", dash="dashed", width=0.7)
    c.arrow((6.7, 0.65), (3.3, -0.25), color="accent", dash="dashed", width=0.7)
    c.label((5.0, 1.95), "y' = 0,\\ y' = 1", pos="above", size="footnotesize", color="accent")
    c.label((5.0, 0.2), "y' = 0", pos="below", size="footnotesize", color="accent")
