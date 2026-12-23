"""N12, Chapter 10, fig:schr-hydrogen. The normalized radial functions u_nl of hydrogen.

u_10 = r e^(-r/2)/sqrt 2, u_20 = r (1 - r/4) e^(-r/4)/4, u_21 = r^2 e^(-r/4)/(16 sqrt 3),
u_30 = r (1 - r/3 + r^2/54) e^(-r/6)/(3 sqrt 6), u_31 = r^2 (1 - r/12) e^(-r/6)/(27 sqrt 3),
u_32 = r^3 e^(-r/6)/(324 sqrt 15). (a) n = 1, 2; (b) n = 3. The program checks the normalization, the radial
equation -u'' + (l(l+1)/r^2 - 1/r) u = -u/(4n^2) by finite differences, the orthogonality of u_10, u_20, u_30,
and the zeros 4, 9 - 3 sqrt 3, 9 + 3 sqrt 3 and 12.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

U = {
    (1, 0): lambda r: r * np.exp(-r / 2) / math.sqrt(2),
    (2, 0): lambda r: r * (1 - r / 4) * np.exp(-r / 4) / 4,
    (2, 1): lambda r: r ** 2 * np.exp(-r / 4) / (16 * math.sqrt(3)),
    (3, 0): lambda r: r * (1 - r / 3 + r ** 2 / 54) * np.exp(-r / 6) / (3 * math.sqrt(6)),
    (3, 1): lambda r: r ** 2 * (1 - r / 12) * np.exp(-r / 6) / (27 * math.sqrt(3)),
    (3, 2): lambda r: r ** 3 * np.exp(-r / 6) / (324 * math.sqrt(15)),
}
R = np.linspace(0, 200, 400001)[1:]
DR = R[1] - R[0]
for (n, l), u in U.items():
    y = u(R)
    assert abs(np.sum(y * y) * DR - 1) < 1e-8
    d2 = (y[2:] - 2 * y[1:-1] + y[:-2]) / DR ** 2
    rr = R[1:-1]
    res = -d2 + (l * (l + 1) / rr ** 2 - 1 / rr) * y[1:-1] + y[1:-1] / (4 * n * n)
    assert np.max(np.abs(res)) < 1e-5
for p, q in (((1, 0), (2, 0)), ((1, 0), (3, 0)), ((2, 0), (3, 0)), ((2, 1), (3, 1))):
    assert abs(np.sum(U[p](R) * U[q](R)) * DR) < 1e-8
for (n, l), z in (((2, 0), 4.0), ((3, 0), 9 - 3 * math.sqrt(3)), ((3, 0), 9 + 3 * math.sqrt(3)), ((3, 1), 12.0)):
    assert abs(U[(n, l)](np.array([z]))[0]) < 1e-12

ALT = ("Two panels of curves against r. Left, r from 0 to 22: u_10, a single hump near r = 2; u_20, a hump, a zero "
       "at r = 4 and a negative lobe; u_21, a single wider hump near r = 8. Right, r from 0 to 45: u_30 with zeros "
       "near 3.8 and 14.2, u_31 with a zero at 12, and u_32, a single hump near r = 18.")

COLS = ("series1", "series2", "series3")
DASH = ("solid", "dashed", "dotted")


@figure("n12-schr-hydrogen", size=(FULL, 2.1), panels=2, aspect="auto", share=False, alt=ALT)
def hydrogen(a, b):
    a.axes(0, 22, -0.45, 0.65, xlabel="r", ylabel="", xticks=[4, 8, 12, 16, 20], yticks=[-0.4, 0.4], over=0.06)
    for i, (key, name) in enumerate((((1, 0), "u_{10}"), ((2, 0), "u_{20}"), ((2, 1), "u_{21}"))):
        r = np.linspace(0, 22, 400)
        a.curve(list(zip(r.tolist(), U[key](r).tolist())), color=COLS[i], width=0.8, dash=DASH[i])
        rm = r[np.argmax(np.abs(U[key](r)))]
        a.label((rm, float(U[key](np.array([rm]))[0])), name, pos="above right", size="scriptsize",
                color=COLS[i])
    b.axes(0, 45, -0.3, 0.4, xlabel="r", ylabel="", xticks=[10, 20, 30, 40], yticks=[-0.2, 0.2], over=0.04)
    for i, (key, name) in enumerate((((3, 0), "u_{30}"), ((3, 1), "u_{31}"), ((3, 2), "u_{32}"))):
        r = np.linspace(0, 45, 500)
        b.curve(list(zip(r.tolist(), U[key](r).tolist())), color=COLS[i], width=0.8, dash=DASH[i])
        rm = r[np.argmax(np.abs(U[key](r)))]
        b.label((rm, float(U[key](np.array([rm]))[0])), name, pos="above right", size="scriptsize",
                color=COLS[i])
    a.caption = r"$n = 1, 2$"
    b.caption = r"$n = 3$"
