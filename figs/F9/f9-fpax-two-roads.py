"""F9, Chapter 12, fig:fpax-two-roads. Boolean values and countable models, from one poset to one theorem."""

from mhb.figlib import FULL, figure, tint

UP = [(r"\mathbb{B} = \operatorname{RO}(2^{\omega_2 \times \omega})", (3.6, 1.3)),
      (r"\mathbf{V}^{\mathbb{B}}", (6.7, 1.3)), (r"\lVert \mathrm{CH} \rVert = 0", (9.4, 1.3))]
DOWN = [(r"M \text{ and } G", (3.6, -1.3)), (r"M[G]", (6.7, -1.3)),
        (r"M[G] \vDash \neg \mathrm{CH}", (9.4, -1.3))]
START, END = (0, 0), (12.8, 0)
assert all(p[1] > 0 for _, p in UP) and all(p[1] < 0 for _, p in DOWN) and len(UP) == len(DOWN)

ALT = ("Two roads from a box on the left, the poset Fn(omega_2 times omega, 2), to a box on the right, no proof of CH. "
       "The upper road goes over the regular open algebra of 2 to the omega_2 times omega, the class V^B, and the value "
       "of CH is 0. Above it are the words Boolean values, Lean 3. The lower road goes over M and G, M[G], and not CH "
       "is true in M[G]. Below it are the words countable models, Isabelle/ZF. The last arrow of the lower road is dashed.")


@figure("f9-fpax-two-roads", size=(FULL, 2.0), alt=ALT)
def roads(c):
    h = 0.42

    def box(p, w, words, fill):
        c.polygon([(p[0] - w, p[1] - h), (p[0] + w, p[1] - h), (p[0] + w, p[1] + h), (p[0] - w, p[1] + h)],
                  color="ink", width=0.9, fill=fill)
        c.label(p, words, pos="center", size="scriptsize")

    widths = (1.45, 0.75, 1.15)
    for road, s in ((UP, 1), (DOWN, -1)):
        c.arrow((START[0] + 0.6, s * h), (road[0][1][0] - widths[0], road[0][1][1]), color="ink", width=0.9)
        for (_, p), (_, q), w, u in zip(road, road[1:], widths, widths[1:]):
            c.arrow((p[0] + w, p[1]), (q[0] - u, q[1]), color="ink", width=0.9)
        c.arrow((road[-1][1][0] + widths[-1], road[-1][1][1]), (END[0] - 0.6, s * h), color="ink", width=0.9,
                **({} if s == 1 else {"dash": "dashed"}))
        for (words, p), w in zip(road, widths):
            box(p, w, words, tint("accent", 0.88) if s == 1 else "white")
    box(START, 1.35, r"\operatorname{Fn}(\omega_2 \times \omega, 2)", "white")
    c.polygon([(END[0] - 1.35, -h), (END[0] + 1.35, -h), (END[0] + 1.35, h), (END[0] - 1.35, h)], color="ink", width=0.9,
              fill="white")
    c.text(END, "no proof of CH", size="scriptsize")
    c.text((6.7, 1.3 + h), "Boolean values, Lean 3", pos="above", size="scriptsize", gap=5, color="accent")
    c.text((6.7, -1.3 - h), "countable models, Isabelle/ZF", pos="below", size="scriptsize", gap=5, color="accent")
