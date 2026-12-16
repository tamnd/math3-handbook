"""C1, helpers of the figure programs of Chapter 12. They follow the Go functions of examples/C1/stiff: the stability
function R(z) = 1 + z b^T (I - zA)^{-1} 1 of a Runge-Kutta method, the largest root of rho - z sigma for a linear
multistep method, the boundary locus, the three-stage Radau IIA method with simplified Newton and step size control
by step doubling, and Robertson's problem. It also has a small contour routine (marching squares) that turns a
function on a grid into the curves where it vanishes, for the stability regions."""

import math

import numpy as np

# Butcher tableaux (A, b, c).
EULER = ([[0.0]], [1.0], [0.0])
HEUN = ([[0, 0], [1, 0]], [0.5, 0.5], [0, 1])
RK3 = ([[0, 0, 0], [0.5, 0, 0], [-1, 2, 0]], [1 / 6, 2 / 3, 1 / 6], [0, 0.5, 1])
RK4 = ([[0, 0, 0, 0], [0.5, 0, 0, 0], [0, 0.5, 0, 0], [0, 0, 1, 0]], [1 / 6, 1 / 3, 1 / 3, 1 / 6], [0, 0.5, 0.5, 1])
IMPLICIT_EULER = ([[1.0]], [1.0], [1.0])
TRAPEZOID = ([[0, 0], [0.5, 0.5]], [0.5, 0.5], [0, 1])
S3 = math.sqrt(3)
GAUSS2 = ([[1 / 4, 1 / 4 - S3 / 6], [1 / 4 + S3 / 6, 1 / 4]], [0.5, 0.5], [0.5 - S3 / 6, 0.5 + S3 / 6])
RADAU2 = ([[5 / 12, -1 / 12], [3 / 4, 1 / 4]], [3 / 4, 1 / 4], [1 / 3, 1])
S6 = math.sqrt(6)
RADAU3 = ([[(88 - 7 * S6) / 360, (296 - 169 * S6) / 1800, (-2 + 3 * S6) / 225],
           [(296 + 169 * S6) / 1800, (88 + 7 * S6) / 360, (-2 - 3 * S6) / 225],
           [(16 - S6) / 36, (16 + S6) / 36, 1 / 9]],
          [(16 - S6) / 36, (16 + S6) / 36, 1 / 9], [(4 - S6) / 10, (4 + S6) / 10, 1.0])


def dopri_tableau():
    from _osm import DP_A, DP_B5, DP_C
    A = [list(row) + [0.0] * (7 - len(row)) for row in DP_A]
    return (A, DP_B5, DP_C)


def stab(tab, z):
    """R(z) for an array z, by solving (I - zA) k = 1 at each point."""
    A, b, _ = tab
    A, b = np.array(A, dtype=complex), np.array(b, dtype=complex)
    s = len(b)
    z = np.asarray(z, dtype=complex)
    M = np.eye(s) - z[..., None, None] * A
    k = np.linalg.solve(M, np.ones(z.shape + (s, 1), dtype=complex))[..., 0]
    return 1 + z * (k @ b)


def maxroot(alpha, beta, z):
    """The largest size of the roots of rho(zeta) - z sigma(zeta), for an array z (alpha_k - z beta_k != 0)."""
    alpha, beta = np.array(alpha, dtype=float), np.array(beta, dtype=float)
    k = len(alpha) - 1
    z = np.asarray(z, dtype=complex)
    c = alpha[None, :] - z.reshape(-1)[:, None] * beta[None, :]  # coefficients, constant term first
    C = np.zeros((c.shape[0], k, k), dtype=complex)
    if k > 1:
        C[:, 1:, :-1] = np.eye(k - 1)
    C[:, :, -1] = -c[:, :k] / c[:, k:k + 1]
    return np.abs(np.linalg.eigvals(C)).max(axis=1).reshape(z.shape)


def locus(alpha, beta, n=2000):
    """The boundary locus z = rho(e^{i theta}) / sigma(e^{i theta}) for theta in [0, 2 pi]."""
    th = np.linspace(0, 2 * math.pi, n + 1)
    zeta = np.exp(1j * th)
    rho = sum(float(a) * zeta ** j for j, a in enumerate(alpha))
    sig = sum(float(b) * zeta ** j for j, b in enumerate(beta))
    return rho / sig


def grid(x0, x1, y0, y1, nx=401, ny=401):
    xs, ys = np.linspace(x0, x1, nx), np.linspace(y0, y1, ny)
    return xs, ys, xs[None, :] + 1j * ys[:, None]


def contours(xs, ys, G):
    """The curves G = 0 of a function on the grid (G[j, i] at (xs[i], ys[j])), by marching squares. Returns a list
    of polylines; closed ones end at their start."""
    segs = []
    ny, nx = G.shape

    def cut(p, q, gp, gq):
        t = gp / (gp - gq)
        return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))

    for j in range(ny - 1):
        for i in range(nx - 1):
            corners = [(xs[i], ys[j]), (xs[i + 1], ys[j]), (xs[i + 1], ys[j + 1]), (xs[i], ys[j + 1])]
            g = [G[j, i], G[j, i + 1], G[j + 1, i + 1], G[j + 1, i]]
            keys = [("h", i, j), ("v", i + 1, j), ("h", i, j + 1), ("v", i, j)]
            pts = []
            for e in range(4):
                a, b = e, (e + 1) % 4
                if (g[a] > 0) != (g[b] > 0):
                    pts.append((keys[e], cut(corners[a], corners[b], g[a], g[b])))
            if len(pts) == 2:
                segs.append(pts)
            elif len(pts) == 4:
                segs.append(pts[:2])
                segs.append(pts[2:])
    ends = {}
    for s_ in segs:
        for (key, _) in s_:
            ends.setdefault(key, []).append(s_)
    used = set()
    lines = []
    for s_ in segs:
        if id(s_) in used:
            continue
        used.add(id(s_))
        line = [s_[0], s_[1]]
        for direction in (1, 0):
            while True:
                key = line[-1][0] if direction else line[0][0]
                nxt = [t for t in ends.get(key, []) if id(t) not in used]
                if not nxt:
                    break
                t = nxt[0]
                used.add(id(t))
                other = t[1] if t[0][0] == key else t[0]
                if direction:
                    line.append(other)
                else:
                    line.insert(0, other)
        lines.append([p for _, p in line])
    return lines


def fill_regions(c, xs, ys, G, color="accent", k=0.75):
    """Shade the set G < 0 inside the window. The border of the grid counts as outside, so each part of the set
    is a closed curve; curves inside others (holes) are filled white after the outer ones."""
    H = G.copy()
    H[0, :] = H[-1, :] = H[:, 0] = H[:, -1] = 1.0
    loops = [ln for ln in contours(xs, ys, H) if len(ln) > 3]

    def inside(p, poly):
        x, y = p
        n, res = len(poly), False
        for i in range(n):
            (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                res = not res
        return res

    depth = [sum(inside(lp[0], other) for other in loops if other is not lp) for lp in loops]
    for d in sorted(set(depth)):
        for lp, dd in zip(loops, depth):
            if dd == d:
                if d % 2 == 0:
                    c.region(lp, color=color, k=k)
                else:
                    c.path(lp, color=None, closed=True, fill="white", layer=1)


def fill_outside(c, xs, ys, G, color="accent", k=0.85):
    """Shade the set G < 0 when it is the outside of bounded curves: tint the whole window, then fill the parts
    where G > 0 (which must stay away from the border) with white."""
    x0, x1, y0, y1 = xs[0], xs[-1], ys[0], ys[-1]
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, k=k)
    H = -G.copy()
    H[0, :] = H[-1, :] = H[:, 0] = H[:, -1] = 1.0
    for lp in contours(xs, ys, H):
        if len(lp) > 3:
            c.path(lp, color=None, closed=True, fill="white", layer=1)


def draw_boundary(c, xs, ys, G, color="ink", width=0.8, dash="solid"):
    for ln in contours(xs, ys, G):
        if len(ln) > 2:
            c.path(ln, color=color, width=width, dash=dash)


# Robertson's problem.
def robertson(t, y):
    return np.array([-0.04 * y[0] + 1e4 * y[1] * y[2],
                     0.04 * y[0] - 1e4 * y[1] * y[2] - 3e7 * y[1] ** 2,
                     3e7 * y[1] ** 2])


def robertson_jac(t, y):
    return np.array([[-0.04, 1e4 * y[2], 1e4 * y[1]],
                     [0.04, -1e4 * y[2] - 6e7 * y[1], -1e4 * y[1]],
                     [0.0, 6e7 * y[1], 0.0]])


ROBERTSON_40 = np.array([0.7158270687193267, 9.185534764529382e-6, 0.2841637459658862])


def radau_step(f, jac, t, y, h, tab=RADAU3, maxit=10):
    """One step of a stiffly accurate collocation method (Radau IIA) by simplified Newton: the Jacobian is taken
    at (t, y) once. Returns the new value and the number of evaluations of f, or None if Newton fails."""
    A, _, cc = tab
    A = np.array(A)
    s, n = len(cc), len(y)
    J = jac(t, y)
    M = np.eye(s * n) - h * np.kron(A, J)
    Z = np.zeros((s, n))
    ev = 0
    for _ in range(maxit):
        F = np.array([f(t + cc[i] * h, y + Z[i]) for i in range(s)])
        ev += s
        G = Z - h * A @ F
        d = np.linalg.solve(M, -G.reshape(-1)).reshape(s, n)
        Z = Z + d
        if np.max(np.abs(d)) <= 1e-12 * (1 + np.max(np.abs(y))):
            return y + Z[-1], ev
    return None, ev


def radau(f, jac, t0, t1, y0, rtol, atol, h0):
    """Radau IIA with 3 stages and step size control by step doubling: one step of size h against two of size
    h/2; the difference divided by 2^5 - 1 estimates the error of the two half steps."""
    t, y, h = t0, np.array(y0, dtype=float), h0
    ts, ys, hs, evals, rej = [t], [y], [], 0, 0
    while t < t1 * (1 - 1e-14):
        h = min(h, t1 - t)
        y1, e1 = radau_step(f, jac, t, y, h)
        ym, e2 = radau_step(f, jac, t, y, h / 2)
        y2, e3 = (radau_step(f, jac, t + h / 2, ym, h / 2) if ym is not None else (None, 0))
        evals += e1 + e2 + e3
        if y1 is None or y2 is None:
            h, rej = h / 4, rej + 1
            continue
        sc = atol + rtol * np.maximum(np.abs(y), np.abs(y2))
        err = np.max(np.abs(y2 - y1) / sc) / 31
        if err <= 1:
            t, y = t + h, y2
            ts.append(t)
            ys.append(y)
            hs.append(h)
        else:
            rej += 1
        h *= min(4.0, max(0.2, 0.9 * (1 / max(err, 1e-10)) ** (1 / 6)))
    return np.array(ts), np.array(ys), np.array(hs), evals, rej
