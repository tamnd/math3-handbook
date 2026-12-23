"""T5, Chapter 5, fig:lext-complex. The steps from Q to C_p: completion, algebraic closure, completion."""

from mhb.figlib import FULL, figure, tint

FIELDS = [(r"\mathbb{Q}", False, False, r"p^{\mathbb{Z}}", r"\mathbb{F}_p"),
          (r"\mathbb{Q}_p", True, False, r"p^{\mathbb{Z}}", r"\mathbb{F}_p"),
          (r"\bar{\mathbb{Q}}_p", False, True, r"p^{\mathbb{Q}}", r"\bar{\mathbb{F}}_p"),
          (r"\mathbb{C}_p", True, True, r"p^{\mathbb{Q}}", r"\bar{\mathbb{F}}_p")]
STEPS = ["completion", "closure", "completion"]
for (_, c0, a0, v0, k0), (_, c1, a1, v1, k1), step in zip(FIELDS, FIELDS[1:], STEPS):
    if step == "completion":
        assert c1 and (v0, k0, a0) == (v1, k1, a1)
    else:
        assert a1 and v0 != v1 and k0 != k1

ALT = ("Four boxes in a row for Q, Q_p, the algebraic closure of Q_p, and C_p, with arrows named completion, closure and "
       "completion. Below, the value groups are p^Z, p^Z, p^Q, p^Q, and the residue fields are F_p, F_p, its closure "
       "and its closure. The fields Q_p and C_p are complete, and the last two are algebraically closed.")


@figure("t5-lext-complex", size=(FULL, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.view(-3.2, 11.9, -4.6, 1.5)
    x = [0.0, 3.6, 7.2, 10.8]
    for i, (name, comp, closed, group, res) in enumerate(FIELDS):
        c.rounded_rect(x[i] - 0.8, -0.55, x[i] + 0.8, 0.55, 0.2, color="accent", width=1.0,
                       fill=tint("accent", 0.6 if comp and closed else 0.88))
        c.label((x[i], 0), name, pos="center", size="small")
        for y, v in ((-1.4, group), (-2.2, res)):
            c.label((x[i], y), v, pos="center", size="footnotesize")
        for y, v in ((-3.05, comp), (-3.85, closed)):
            c.text((x[i], y), "yes" if v else "no", pos="center", size="footnotesize", color="ink" if v else "muted")
    for i, step in enumerate(STEPS):
        c.arrow((x[i] + 0.9, 0), (x[i + 1] - 0.9, 0), color="ink", width=1.0)
        c.text(((x[i] + x[i + 1]) / 2, 1.0), step, pos="center", size="scriptsize")
    for y, name in ((-1.4, "value group"), (-2.2, "residue field"), (-3.05, "complete"), (-3.85, "alg. closed")):
        c.text((-1.1, y), name, pos="left", size="scriptsize", color="muted")
    for y in (-0.95, -1.8, -2.62, -3.45):
        c.segment((-3.1, y), (11.8, y), color="light", width=0.5)
