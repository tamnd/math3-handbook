"""C1, Chapter 9, fig:evc-opening. The eigenvalues of 200 random perturbations of a normal and of a non-normal
matrix. The normal matrix is diag(1, ..., 6). The non-normal matrix is upper triangular with the same diagonal and
the entry 50 everywhere above it. Each perturbation E has complex Gaussian entries scaled to ||E||_2 = 2e-8 (numpy seed
7).
The program checks that the eigenvalues of the normal matrix move by at most 2e-8 (Bauer-Fike with kappa(V) = 1),
that those of the non-normal one move by more than 0.1 for some E, and that the condition numbers of its
eigenvalues lie between 1e6 and 1e8. Around each eigenvalue it draws the disc of radius cond * 2e-8 that the
first-order bound of Section 1 allows, and checks that every computed eigenvalue lies in its disc."""

import numpy as np

from mhb.figlib import FULL, figure

N, EPS = 6, 2e-8
D = np.diag(np.arange(1.0, N + 1))
U = D + 50 * np.triu(np.ones((N, N)), 1)
RNG = np.random.default_rng(7)
PTS = {"normal": [], "non-normal": []}
MOVE = {"normal": 0.0, "non-normal": 0.0}
for _ in range(200):
    E = RNG.standard_normal((N, N)) + 1j * RNG.standard_normal((N, N))
    E *= EPS / np.linalg.norm(E, 2)
    for name, A in (("normal", D), ("non-normal", U)):
        ev = np.linalg.eigvals(A + E)
        PTS[name] += [(z.real, z.imag) for z in ev]
        MOVE[name] = max(MOVE[name], max(min(abs(ev - k)) for k in range(1, N + 1)))
assert MOVE["normal"] <= EPS and MOVE["non-normal"] > 0.1, MOVE
W, V = np.linalg.eig(U)
ORDER = np.argsort(W.real)
V = V[:, ORDER]
Y = np.linalg.inv(V)
COND = [np.linalg.norm(V[:, i]) * np.linalg.norm(Y[i, :]) for i in range(N)]
assert 1e6 < min(COND) and max(COND) < 1e8, COND
for x, y in PTS["non-normal"]:
    k = round(x)
    assert abs(complex(x, y) - k) <= COND[k - 1] * EPS, (x, y)

ALT = ("Two panels of the complex plane, one above the other, from 0.5 to 6.5 on the real axis. In panel (a), for "
       "the normal matrix, the 1,200 computed eigenvalues sit on the six points 1 to 6 and cannot be told apart. In "
       "panel (b), for the non-normal matrix, each eigenvalue has become a cloud of points inside a dashed circle; "
       "the circles around 3 and 4 have radius about 0.5, those around 2 and 5 about 0.23 and 0.29, and those around 1 and "
       "6 are small.")


def thin(pts, cell):
    """The points with only the first of those in each cell by cell square (about a quarter of a point wide on the
    page), to keep the file small; the dots have radius 0.6 points, so the picture does not change."""
    seen, out = set(), []
    for x, y in pts:
        k = (round(x / cell), round(y / cell))
        if k not in seen:
            seen.add(k)
            out.append((x, y))
    return out


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("c1-evc-opening", size=(FULL, 2.8), panels=2, cols=1, aspect="equal", alt=ALT)
def opening(a, b):
    for c, name in ((a, "normal"), (b, "non-normal")):
        halo_axes(c, 0.4, 6.6, -0.62, 0.62, xlabel="\\operatorname{Re}", ylabel="\\operatorname{Im}",
                  xticks=[1, 2, 3, 4, 5, 6], yticks=[-0.5, 0.5], xticklabels=["1", "2", "3", "4", "5", "6"],
                  yticklabels=["-0.5", "0.5"], origin=(0.4, 0), grid=False, over=0.05)
        if name == "non-normal":
            for k in range(1, N + 1):
                c.circle((k, 0), COND[k - 1] * EPS, color="muted", width=0.5, dash="dashed")
        for p in thin(PTS[name], 0.004):
            c.point(p, r=0.6, color="accent")
        for k in range(1, N + 1):
            c.point((k, 0), r=1.4, color="ink", hollow=True)
        c.caption = "normal matrix" if name == "normal" else "non-normal matrix"
