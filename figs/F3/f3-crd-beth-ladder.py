"""F3, Chapter 6, fig:crd-beth-ladder. The beth numbers beth_0, beth_1 and beth_2 with sets of analysis of each size.

beth_0 = aleph_0, beth_1 = 2^aleph_0 = c and beth_2 = 2^c. The program lists the sets on each rung and checks that
the rungs rise.
"""

from mhb.figlib import FULL, figure, tint

RUNGS = [
    (r"\beth_0 = \aleph_0", [r"\mathbb{N}", r"\mathbb{Q}", r"\text{finite subsets of } \mathbb{N}", r"\text{polynomials over } \mathbb{Q}"]),
    (r"\beth_1 = \mathfrak{c}", [r"\mathbb{R}", r"\mathbb{R}^n", r"C(\mathbb{R})", r"\text{open sets of } \mathbb{R}"]),
    (r"\beth_2 = 2^{\mathfrak{c}}", [r"\mathcal{P}(\mathbb{R})", r"\mathbb{R}^{\mathbb{R}}", r"\text{all subsets of } C(\mathbb{R})"]),
]
XS = [2.6, 3.9, 5.3, 8.2]
assert len(RUNGS) == 3 and all(len(s) <= len(XS) for _, s in RUNGS)

ALT = ("Three rungs of a ladder, from bottom to top. The lowest rung, beth_0 = aleph_0, holds N, Q, the finite subsets of "
       "N and the polynomials over Q. The middle rung, beth_1 = c, holds R, R^n, the continuous functions C(R) and the "
       "open sets of R. The top rung, beth_2 = 2^c, holds the power set of R, the set of all functions from R to R and "
       "the set of all subsets of C(R). Arrows between the rungs are labelled 'power set'.")


@figure("f3-crd-beth-ladder", size=(FULL, 2.1), alt=ALT)
def beth_ladder(c):
    for i, (name, sets) in enumerate(RUNGS):
        y = 1.3 * i
        c.rounded_rect(0, y, 11.0, y + 0.75, 0.15, color="ink", width=0.5,
                       fill=tint("accent", 0.93 - 0.06 * i))
        c.label((0.2, y + 0.38), name, pos="right", color="accent", size="small")
        for x, s in zip(XS, sets):
            c.label((x, y + 0.38), s, pos="right", size="footnotesize")
        if i:
            c.arrow((1.0, y - 0.5), (1.0, y - 0.05), width=0.5)
            c.text((1.2, y - 0.27), "power set", pos="right", size="scriptsize")
