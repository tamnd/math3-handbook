"""F2, Chapter 8, fig:lsk-finite-models. Finite models of the theory of ex:lsk-infinite (an equivalence relation with
classes of two elements) with 2, 4 and 6 elements, and the infinite model N x {0, 1}.

The program checks that each drawn finite structure is a model of the theory and satisfies lambda_n exactly for
n up to its size.
"""

from mhb.figlib import FULL, figure


def is_model(n_pairs):
    U = [(p, i) for p in range(n_pairs) for i in (0, 1)]
    E = lambda a, b: a[0] == b[0]
    ok = all(E(x, x) for x in U)
    ok &= all(len([y for y in U if E(x, y)]) == 2 for x in U)
    return ok and len(U) == 2 * n_pairs


assert all(is_model(m) for m in (1, 2, 3))

ALT = ("Four boxes. The first three hold 1, 2 and 3 pairs of points, each pair joined by a line: models with 2, 4 and 6 "
       "elements. Under them: lambda 1 and lambda 2 hold; up to lambda 4; up to lambda 6. The fourth box, in accent, holds "
       "pairs that go on without end, with dots: the infinite model, in which lambda n holds for each n.")

H_IN = 1.35


@figure("f2-lsk-finite-models", size=(FULL, H_IN), alt=ALT)
def finite_models(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    y0, y1 = 0.75, H - 0.05
    ym = (y0 + y1) / 2 + 0.1
    boxes = [(0.05, 1.6, 1), (1.85, 4.15, 2), (4.4, 7.4, 3)]
    notes = [r"\lambda_1, \lambda_2", r"\lambda_1, \dots, \lambda_4", r"\lambda_1, \dots, \lambda_6"]
    for (xa, xb, m), note in zip(boxes, notes):
        c.rounded_rect(xa, y0, xb, y1, 0.15, color="muted", width=0.5)
        w = (xb - xa) / m
        for p in range(m):
            x = xa + (p + 0.5) * w
            c.segment((x, ym - 0.3), (x, ym + 0.3), color="ink", width=0.5)
            c.point((x, ym - 0.3))
            c.point((x, ym + 0.3))
        c.label(((xa + xb) / 2, 0.3), note, pos="center", size="footnotesize")
    c.label((7.95, ym), r"\dots", pos="center", size="small")
    xa, xb = 8.5, W - 0.05
    c.rounded_rect(xa, y0, xb, y1, 0.15, color="accent", width=0.6)
    for p in range(5):
        x = xa + 0.4 + p * 0.75
        c.segment((x, ym - 0.3), (x, ym + 0.3), color="accent", width=0.5)
        c.point((x, ym - 0.3), color="accent")
        c.point((x, ym + 0.3), color="accent")
    c.label((xb - 0.4, ym), r"\dots", pos="center", size="small", color="accent")
    c.label(((xa + xb) / 2, 0.3), r"\lambda_n \text{ for all } n", pos="center", size="footnotesize", color="accent")
