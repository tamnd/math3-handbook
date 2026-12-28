"""F13, Chapter 8, fig:frag-map. The theories of arithmetic with their provably total functions and the proofs of consistency.
"""

from mhb.figlib import FULL, figure, tint

# theory, functions that it proves total, height of the row
ROWS = [
    (r"\mathsf{PA}", r"\text{bounded by } F_\alpha, \ \alpha < \varepsilon_0"),
    (r"\mathsf{I}\Sigma_3", r"\text{bounded by } F_\alpha, \ \alpha < \omega^{\omega^\omega}"),
    (r"\mathsf{I}\Sigma_2", r"\text{bounded by } F_\alpha, \ \alpha < \omega^\omega"),
    (r"\mathsf{B}\Sigma_2", r"\text{the primitive recursive ones}"),
    (r"\mathsf{I}\Sigma_1", r"\text{the primitive recursive ones}"),
    (r"\mathsf{PRA}", r"\text{the primitive recursive ones}"),
    (r"\mathsf{I}\Sigma_0", r"\text{bounded by polynomials, } 2^x \text{ is not one}"),
]
PROVES = [(0, 1), (1, 2), (2, 4)]  # the first row proves that the second one is consistent
assert all(a < b for a, b in PROVES)

HI = 3.15
ALT = ("A column of seven boxes, the strongest theory at the top: PA, I sigma 3, I sigma 2, B sigma 2, I sigma "
       "1, PRA, I sigma 0. Dots stand between PA and I sigma 3. Beside each box stands its class of functions: "
       "bounded by F alpha with alpha below epsilon 0, below a tower of three omegas, below omega to the omega. "
       "Then three times the primitive recursive ones, in one shaded band, and at the bottom the functions "
       "bounded by polynomials. On the right side arrows with two right angles and the words proves consistent "
       "lead from PA to I sigma 3, from I sigma 3 to I sigma 2, and from I sigma 2 to I sigma 1.")


@figure("f13-frag-map", size=(FULL, HI), alt=ALT)
def the_map(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x, w, far = 1.35, 0.8, 9.35
    ys = [H - 0.4 - 1.35 * (i > 0) - 1.13 * (i - 1) * (i > 0) for i in range(len(ROWS))]
    band = [i for i, (_, f) in enumerate(ROWS) if "primitive" in f]
    c.rounded_rect(0.1, ys[band[-1]] - 0.48, W - 0.1, ys[band[0]] + 0.48, 0.1, width=0.4, color="muted", fill=tint("accent", 0.88))
    for i, ((name, funs), y) in enumerate(zip(ROWS, ys)):
        c.rounded_rect(x - w, y - 0.3, x + w, y + 0.3, 0.08, width=0.8, color="ink", fill="white")
        c.label((x, y), name, pos="center", size="small")
        c.label((3.0, y), funs, pos="right", size="small", gap=0)
        if i:
            c.segment((x, ys[i - 1] - 0.32), (x, y + 0.32), width=0.8, color="muted", dash="dotted" if i == 1 else "solid")
    for a, b in PROVES:
        p, q = ys[a] - 0.12, ys[b] + 0.12
        c.path([(far, p), (far + 0.8, p), (far + 0.8, q), (far, q)], width=1.2, color="accent", arrow="->")
        c.text((far + 1.0, (p + q) / 2), "proves consistent", pos="right", size="footnotesize", color="accent", gap=0)
