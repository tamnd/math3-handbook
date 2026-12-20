"""A6, Chapter 12, fig:jrad-filtration. The layers R/J, J/J^2 and J^2 of R = T_3(k) as a left module.

The basis of R is the matrix units E_jl with j <= l. The unit E_jl lies in J^(l - j) and not in J^(l - j + 1), so the
layer J^m/J^(m + 1) has the basis E_jl with l - j = m: 3, 2 and 1 elements. The program checks that E_ii E_jl is E_jl for
i = j and 0 for i != j. So E_jl spans a copy of S_j, the simple module on which E_jj acts as 1 and the other E_ii as 0,
and the layers are S_1 + S_2 + S_3, S_1 + S_2 and S_1.
"""

from mhb.figlib import FULL, figure

N = 3


def unit_mul(a, b):
    (i, j), (k, l) = a, b
    return (i, l) if j == k else None


BASIS = [(j, l) for j in range(N) for l in range(N) if j <= l]
STRICT = [(j, l) for j, l in BASIS if j < l]
powers = [set(BASIS), set(STRICT)]
while powers[-1]:
    powers.append({unit_mul(a, b) for a in powers[-1] for b in STRICT} - {None})
layers = [sorted(powers[m] - powers[m + 1]) for m in range(N)]
assert layers == [[(0, 0), (1, 1), (2, 2)], [(0, 1), (1, 2)], [(0, 2)]]
for layer in layers:
    for j, l in layer:
        for i in range(N):
            assert unit_mul((i, i), (j, l)) == ((j, l) if i == j else None)
TYPES = [[j + 1 for j, _ in layer] for layer in layers]
assert TYPES == [[1, 2, 3], [1, 2], [1]]

ALT = ("Three rows of boxes, one per layer. Top row R mod J: boxes k E 1 1, k E 2 2, k E 3 3, copies of S 1, S 2, "
       "S 3. Middle row J mod J squared: boxes k E 1 2 and k E 2 3, copies of S 1 and S 2. Bottom row J squared: one "
       "box k E 1 3, a copy of S 1. Boxes of S 1 are in the accent colour.")

BW, BH, GAP = 1.05, 0.42, 0.18


@figure("a6-jrad-filtration", size=(FULL, 2.0), alt=ALT)
def filtration(c):
    names = ["R/J", "J/J^2", "J^2"]
    for m, (layer, name) in enumerate(zip(layers, names)):
        y = -m * (BH + GAP)
        c.label((-0.2, y - BH / 2), name, pos="left", size="footnotesize")
        for k, (j, l) in enumerate(layer):
            x = k * (BW + GAP)
            col = "accent" if j == 0 else "ink"
            c.region([(x, y), (x + BW, y), (x + BW, y - BH), (x, y - BH)], color=col, k=0.8 if j == 0 else 0.9,
                     edge=col)
            c.label((x + BW / 2, y - BH / 2), rf"kE_{{{j + 1}{l + 1}}} \cong S_{j + 1}", pos="center",
                    size="scriptsize")
