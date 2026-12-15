"""F2, Chapter 8, fig:lsk-limits. Four properties that are not first-order axiomatizable, each with the new sentences of
the compactness argument and a model of a finite part.

The program checks the finite-part models for m = 3: the numbers 3, 2, 1, 0 decrease (well-order), the path
0-1-2-3-4 has no walk of length at most 3 from 0 to 4 (connectedness), and c = 4 lies above 0, 1, 2, 3 (standard N).
"""

import itertools

from mhb.figlib import FULL, figure

M = 3
assert all(M - (k + 1) < M - k for k in range(M))
edges = {(i, i + 1) for i in range(M + 1)} | {(i + 1, i) for i in range(M + 1)}
walks = [w for n in range(1, M + 1) for w in itertools.product(range(M + 2), repeat=n - 1)
         if all(p in edges for p in zip((0,) + w, w + (M + 1,)))]
assert walks == []
assert all(n < M + 1 for n in range(M + 1))

ROWS = [
    (r"\text{finite}", r"\lambda_n \ (n \geq 1)", r"\text{a set with } m \text{ elements}"),
    (r"\text{well-order}", r"c_{n + 1} < c_n", r"(\mathbb{N}, <), \ c_k = m - k"),
    (r"\text{connected graph}", r"\delta_n\text{: no walk of length } n \text{ from } c \text{ to } d",
     r"\text{a path of } m + 2 \text{ vertices}"),
    (r"\text{standard } \mathbb{N}", r"\bar{n} < c", r"\mathfrak{N}, \ c = m + 1"),
]

ALT = ("A table with three columns: property, new sentences, model of a finite part with n up to m. Row 1: finite; "
       "lambda n for n at least 1; a set with m elements. Row 2: well-order; c n plus 1 less than c n; N with c k equal "
       "to m minus k. Row 3: connected graph; delta n, no walk of length n from c to d; a path of m plus 2 vertices. "
       "Row 4: standard N; n bar less than c; the structure N with c equal to m plus 1.")

H_IN = 1.75


@figure("f2-lsk-limits", size=(FULL, H_IN), alt=ALT)
def limits(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    cols = [0.1, 3.1, 8.6]
    yh = H - 0.3
    for x, t in zip(cols, ["property", "new sentences", "model of a finite part"]):
        c.text((x, yh), t, pos="right", size="footnotesize", color="muted")
    c.segment((0.05, yh - 0.3), (W - 0.05, yh - 0.3), color="muted", width=0.4)
    dy = (yh - 0.5) / len(ROWS)
    for r, row in enumerate(ROWS):
        y = yh - 0.3 - (r + 0.5) * dy
        for k, (x, t) in enumerate(zip(cols, row)):
            c.label((x, y), t, pos="right", size="footnotesize", gap=0, color="accent" if k == 1 else "ink")
