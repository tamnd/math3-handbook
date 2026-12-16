"""S22, Chapter 1, fig:sty-salk.

The rates of polio per 100,000 children in the field trial of 1954, from Table 1 of Meier (1972). (a) The areas
with a randomized, double-blind design: vaccine 28, placebo 71, no consent 46. (b) The areas with observed controls:
the vaccinated second grade 25, the first and third grades 54, the second grade without consent 44.
"""
from mhb.figlib import FULL, figure

from s22_sty_draw import SALK_OBSERVED, SALK_RANDOM, bar, rate

assert [rate(g) for g in SALK_RANDOM.values()] == [28, 71, 46]
assert [rate(g) for g in SALK_OBSERVED.values()] == [25, 54, 44]


@figure("s22-sty-salk", size=(FULL, 2.0), panels=2, aspect="auto", alt="Two bar charts of polio cases per 100,000 children. Left, the randomized areas: vaccine 28, placebo 71, no consent 46. Right, the areas with observed controls: vaccine 25, grades 1 and 3 54, no consent 44.")
def salk(a, b):
    for c, data, cap in ((a, SALK_RANDOM, "randomized"), (b, SALK_OBSERVED, "observed controls")):
        for i, (name, g) in enumerate(data.items()):
            x = i * 1.6
            v = rate(g)
            bar(c, x, x + 1.0, v / 10, k=0.55 if name == "vaccine" else 0.88)
            c.label((x + 0.5, v / 10), str(v), pos="above", size="footnotesize")
            c.text((x + 0.5, 0), name, pos="below", size="footnotesize")
        c.segment((-0.2, 0), (4.4, 0), width=0.5)
        c.caption = cap
