"""T6, Chapter 2, fig:clfm-functorial. The four rules of thm:clfm-functorial as commutative squares.

The program checks the four squares on the class formation (Zhat, Z) with K = K_1, K' = K_2, L = K_6, M = K_12,
where rec_{K_n/K_m}(a) = a F_{K_m} and F_{K_m} = m in Zhat / n Zhat. The Galois groups are written additively.
The transfer of the abelian group m Zhat / n Zhat to a subgroup of index e is multiplication by e, computed here from
the coset formula of thm:tcoh-transfer.
"""

from mhb.figlib import FULL, figure


def rec(n, m, a):
    # rec_{K_n/K_m}(a) = a F_{K_m} in m Zhat / n Zhat, as a residue modulo n.
    return (a * m) % n


def transfer(n, m, mp, g):
    # Ver from m Zhat/n Zhat to mp Zhat/n Zhat by the coset formula: representatives t = 0, m, ..., (e-1)m with
    # e = mp/m; t + g = h(g, t) + t' with t' a representative and h(g, t) in the subgroup; the result is sum h(g, t).
    e = mp // m
    reps = [(i * m) % n for i in range(e)]
    total = 0
    for t in reps:
        s = (t + g) % n
        tp = next(r for r in reps if (s - r) % mp == 0)
        total += (s - tp) % n
    return total % n


n_small, n_big, k, kp = 6, 12, 1, 2
for a in range(12):
    # 1. projection
    assert rec(n_big, k, a) % n_small == rec(n_small, k, a)
    # 2. norm and inclusion: N_{K_2/K_1} is multiplication by 2
    assert rec(n_small, k, 2 * a) == rec(n_small, kp, a)
    # 3. inclusion and transfer
    assert transfer(n_small, k, kp, rec(n_small, k, a)) == rec(n_small, kp, a)
    # 4. conjugation by sigma = s in Zhat/12: sigma K_1 = K_1 and sigma L = L, since the subgroups are stable,
    # sigma acts trivially on C = Z, and c_sigma(g) = sigma + g - sigma. The group is abelian and the action is
    # trivial, so both sides are the same element; the loop computes them.
    for s in range(12):
        assert {(s + x - s) % 12 for x in range(0, 12, k)} == set(range(0, 12, k))
        assert {(s + x - s) % 12 for x in range(0, 12, n_small)} == set(range(0, 12, n_small))
        assert (s + rec(n_small, k, a) - s) % n_small == rec(n_small, k, a)

SQUARES = [
    (r"\text{projection}", r"C_K/N_{M/K}C_M", r"\operatorname{Gal}(M/K)^{\mathrm{ab}}",
     r"C_K/N_{L/K}C_L", r"\operatorname{Gal}(L/K)^{\mathrm{ab}}", "", r"\pi"),
    (r"\text{norm and inclusion}", r"C_{K'}/N_{L/K'}C_L", r"\operatorname{Gal}(L/K')^{\mathrm{ab}}",
     r"C_K/N_{L/K}C_L", r"\operatorname{Gal}(L/K)^{\mathrm{ab}}", r"N_{K'/K}", r"\iota"),
    (r"\text{inclusion and transfer}", r"C_K/N_{L/K}C_L", r"\operatorname{Gal}(L/K)^{\mathrm{ab}}",
     r"C_{K'}/N_{L/K'}C_L", r"\operatorname{Gal}(L/K')^{\mathrm{ab}}", r"\subseteq", r"\operatorname{Ver}"),
    (r"\text{conjugation}", r"C_K/N_{L/K}C_L", r"\operatorname{Gal}(L/K)^{\mathrm{ab}}",
     r"C_{\sigma K}/N_{\sigma L/\sigma K}C_{\sigma L}", r"\operatorname{Gal}(\sigma L/\sigma K)^{\mathrm{ab}}",
     r"\sigma", r"c_\sigma"),
]
ORIGINS = [(0.0, 3.0), (7.0, 3.0), (0.0, 0.0), (7.0, 0.0)]
XL, XR = 1.35, 5.15      # centres of the left and right columns inside a square
YT, YB = 1.75, 0.35      # rows inside a square
HALF_LEFT, HALF_RIGHT = 1.22, 0.95

ALT = ("Four commutative squares in a grid of two by two. In each square the top and bottom rows are reciprocity "
       "maps from a quotient C over a norm group to an abelianized Galois group. Top left, projection: from the "
       "layer M over K to the layer L over K, with the quotient map and pi. Top right, norm and inclusion: from L over "
       "K prime to L over K, with the norm from K prime to K and the map iota. Bottom left, inclusion and transfer: "
       "from L over K to L over K prime, with the inclusion and Ver. Bottom right, conjugation: from L over K to "
       "sigma L over sigma K, with the action of sigma and conjugation by sigma.")


@figure("t6-clfm-functorial", size=(FULL, 2.6), alt=ALT)
def plot(c):
    c.view(-0.3, 13.6, -0.25, 5.45)
    for (title, tl, tr, bl, br, left, right), (ox, oy) in zip(SQUARES, ORIGINS):
        c.label((ox + (XL + XR) / 2, oy + YT + 0.62), title, pos="center", size="footnotesize", color="accent", gap=0)
        c.label((ox + XL, oy + YT), tl, pos="center", size="footnotesize", gap=0)
        c.label((ox + XR, oy + YT), tr, pos="center", size="footnotesize", gap=0)
        c.label((ox + XL, oy + YB), bl, pos="center", size="footnotesize", gap=0)
        c.label((ox + XR, oy + YB), br, pos="center", size="footnotesize", gap=0)
        for y in (YT, YB):
            a, b = ox + XL + HALF_LEFT + 0.1, ox + XR - HALF_RIGHT - 0.1
            c.arrow((a, oy + y), (b, oy + y), color="ink", width=0.6)
            c.label(((a + b) / 2, oy + y + 0.22), r"\operatorname{rec}", pos="center", size="scriptsize", gap=0)
        for xx, name, side in ((XL, left, "left"), (XR, right, "right")):
            c.arrow((ox + xx, oy + YT - 0.28), (ox + xx, oy + YB + 0.28), color="ink", width=0.6)
            if name:
                dx = -0.12 if side == "left" else 0.12
                c.label((ox + xx + dx, oy + (YT + YB) / 2), name, pos=side, size="scriptsize", gap=0)
