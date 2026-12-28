"""G14, Chapter 1, fig:shfc-filtration. A sheaf with three layers, and the two short exact sequences that build it.

The program checks with dimensions that the two sequences together count each layer once.
"""

from mhb.figlib import FULL, figure

LAYERS = (2, 3, 1)
F1 = LAYERS[0]
F2 = F1 + LAYERS[1]
assert F2 + LAYERS[2] == sum(LAYERS)

ALT = ("Left: a box with three layers, from below F_1, F_2 modulo F_1 and F modulo F_2, with the name F at its left. "
       "Right: two short exact sequences. The lower one goes from F_1 to F_2 to F_2 modulo F_1. The upper one goes "
       "from F_2 to F to F modulo F_2. An arrow leads from F_2 in the lower one to F_2 in the upper one.")
F, A, B = r"\mathcal{F}", r"\mathcal{F}_1", r"\mathcal{F}_2"


@figure("g14-shfc-filtration", size=(FULL, 1.6), alt=ALT)
def filtration(c):
    for k, (name, w) in enumerate(((A, 0.45), (f"{B}/{A}", 0.28), (f"{F}/{B}", 0.12))):
        box = [(0, k), (2.5, k), (2.5, k + 1), (0, k + 1)]
        c.region(box, color="accent", k=w)
        c.polygon(box, color="ink", width=0.8)
        c.label((1.25, k + 0.5), name, pos="center")
    c.brace((-0.15, 0), (-0.15, 3), F)
    xs = (4.2, 5.8, 7.9, 10.2, 12.0)
    for y, terms in ((0.6, ("0", A, B, f"{B}/{A}", "0")), (2.4, ("0", B, F, f"{F}/{B}", "0"))):
        for k, t in enumerate(terms):
            c.label((xs[k], y), t, pos="center", color="accent" if t == B else "ink")
            if k:
                a = xs[k - 1] + (0.8 if k == 4 else 0.45 if k > 1 else 0.25)
                b = xs[k] - (0.8 if k == 3 else 0.45 if k < 4 else 0.25)
                c.arrow((a, y), (b, y), color="ink", width=0.8)
    c.arrow((xs[2] - 0.3, 0.95), (xs[1] + 0.3, 2.05), color="accent", width=1.0)
