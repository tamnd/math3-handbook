"""T8, Chapter 9, fig:dsub-davenport. Davenport's lemma for the lattice {(q, q√2 - p)} and a box, with R = 3.

The box is |u_1| <= A_1 = 1, |u_2| <= A_2 = 3.5. The program finds the minima by a search, checks that v_1 = (0, 1)
attains lambda_1 on the side u_2 = lambda_1 A_2 and that 3 lambda_1 <= lambda_2, and then checks the lemma for the box
with A_2/3: nu_1 = 3 lambda_1 and lambda_2 <= nu_2 <= (C_2 2!/4) lambda_2.
"""

from math import pi, sqrt

from mhb.figlib import figure

S2 = sqrt(2)
A1, A2, R = 1.0, 3.5, 3
WX, WY = 2.4, 4.1


def vectors(qmax=6, pmax=14):
    out = []
    for q in range(-qmax, qmax + 1):
        for p in range(-pmax, pmax + 1):
            if (q, p) != (0, 0):
                out.append((q, q * S2 - p))
    return out


def minima(a1, a2):
    vs = sorted(vectors(), key=lambda u: max(abs(u[0]) / a1, abs(u[1]) / a2))
    n = lambda u: max(abs(u[0]) / a1, abs(u[1]) / a2)
    v1 = vs[0]
    v2 = next(u for u in vs if abs(u[0] * v1[1] - u[1] * v1[0]) > 1e-9)
    return n(v1), v1, n(v2), v2


L1, V1, L2, V2 = minima(A1, A2)
assert abs(L1 - 1 / A2) < 1e-12 and V1[0] == 0 and abs(abs(V1[1]) - 1) < 1e-12
assert abs(abs(V1[1]) - L1 * A2) < 1e-12        # v_1 lies on the side u_2 = lambda_1 A_2: k = 2
assert abs(L2 - 1) < 1e-12 and R * L1 <= L2
N1, W1, N2, W2 = minima(A1, A2 / R)
assert abs(N1 - R * L1) < 1e-12 and L2 - 1e-12 <= N2 <= (32 / pi) * 2 / 4 * L2
PTS = [u for u in vectors() if abs(u[0]) <= WX and abs(u[1]) <= WY] + [(0.0, 0.0)]
V1 = (0.0, 1.0)
V2 = (1.0, S2 - 1)

ALT = ("Two panels with the same lattice of dots, in columns at u_1 = -2, -1, 0, 1, 2. Left, a tall box from -1 to 1 "
       "in u_1 and from -3.5 to 3.5 in u_2, and a thin dashed box, lambda_1 times it, whose top side passes through "
       "v_1 = (0, 1). Right, the box with its height divided by 3, and the dashed box nu_1 times it, three times "
       "as wide, again through v_1. The point v_2 = (1, sqrt2 - 1) is marked in both.")


@figure("t8-dsub-davenport", size=(4.6, 3.5), panels=2, alt=ALT)
def plot(a, b):
    for c, a2, lam, cap in ((a, A2, L1, r"$A_2 = 3.5$"), (b, A2 / R, N1, r"$A_2/3$")):
        c.caption = cap
        c.view(-WX - 0.2, WX + 0.4, -WY - 0.2, WY + 0.3)
        c.axes(-WX, WX, -WY, WY, xlabel="u_1", ylabel="u_2", xticks=[-2, -1, 1, 2], yticks=[-3, -1, 1, 3], over=0.2)
        c.polygon([(-A1, -a2), (A1, -a2), (A1, a2), (-A1, a2)], color="accent", width=1.0)
        x, y = lam * A1, lam * a2
        c.polygon([(-x, -y), (x, -y), (x, y), (-x, y)], color="accent", width=0.6, dash="dashed")
        c.scatter(PTS, color="ink", r=1.2)
        c.point(V1, r=1.8, color="accent")
        c.label(V1, "v_1", pos="above left", size="footnotesize", halo=True)
        c.point(V2, r=1.8, color="accent")
        c.label(V2, "v_2", pos="right", size="footnotesize", halo=True)
