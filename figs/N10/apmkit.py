"""Shared computing for the figures of N10, Chapter 12 (no figure here): orbits of the standard map, its periodic
orbits by Newton's method on the equations theta_{k+1} - 2 theta_k + theta_{k-1} = K sin theta_k, Greene's residue,
the billiard map in an ellipse and in a stadium, and the Henon-Heiles system with its Poincare section.

These follow alg:apm-standard-map and alg:apm-billiard of the Go package examples/N10/symplectic, in floating point;
here the next point of a billiard orbit comes from a closed formula, not from a search along the curve.
"""

import math

import numpy as np

TWO_PI = 2 * math.pi


def standard_orbits(K, th, r, n):
    """n steps of the standard map from the arrays th and r of starting points, all at once, reduced to [0, 2 pi)^2.
    Returns two arrays of shape (n + 1, len(th))."""
    th = np.mod(np.asarray(th, float), TWO_PI)
    r = np.mod(np.asarray(r, float), TWO_PI)
    T, R = [th], [r]
    for _ in range(n):
        r = np.mod(r + K * np.sin(th), TWO_PI)
        th = np.mod(th + r, TWO_PI)
        T.append(th)
        R.append(r)
    return np.array(T), np.array(R)


def stretch(K, th, r, n):
    """The mean of log |DT^k u|^(1/k) growth over n steps, from u = (1, 0), for the arrays of starts th, r: near 0 on
    an invariant circle or island, clearly positive in a chaotic zone."""
    th, r = np.array(th, float), np.array(r, float)
    u, w, s = np.ones_like(th), np.zeros_like(th), np.zeros_like(th)
    for _ in range(n):
        c = K * np.cos(th)
        u, w = (1 + c) * u + w, c * u + w
        nr = np.hypot(u, w)
        s += np.log(nr)
        u, w = u / nr, w / nr
        r = r + K * np.sin(th)
        th = th + r
    return s / n


def portrait(K, m, n, N, sea=100000, cut=0.02):
    """The cells of an N by N grid on the torus that m orbits of n steps visit, m/2 started on theta = pi and the rest
    on theta = 0: those of the orbits with stretch below cut (regular), and those of the orbit of (0.001, 0.001) for
    sea steps that are not regular (the chaotic zone around the fixed point (0, 0))."""
    th0 = np.concatenate([np.full(m // 2, math.pi), np.full(m - m // 2, 0.0)])
    r0 = np.concatenate([np.linspace(0, TWO_PI, m // 2, endpoint=False) + 0.03,
                         np.linspace(0, TWO_PI, m - m // 2, endpoint=False) + 0.05])
    T, R = standard_orbits(K, th0, r0, n)
    reg = stretch(K, th0, r0, n) < cut
    k = np.nonzero(reg)[0]
    regular = grid(T[:, k].ravel(), R[:, k].ravel(), N)
    T2, R2 = standard_orbits(K, [0.001], [0.001], sea)
    return regular, grid(T2.ravel(), R2.ravel(), N) - regular, int(reg.sum())


def grid(xs, ys, N):
    i = np.minimum((xs / TWO_PI * N).astype(int), N - 1)
    j = np.minimum((ys / TWO_PI * N).astype(int), N - 1)
    return set(zip(i.tolist(), j.tolist()))


def standard_lift(K, th, r):
    r = r + K * np.sin(th)
    return th + r, r


def jacobian(K, th):
    c = K * math.cos(th)
    return np.array([[1 + c, 1.0], [c, 1.0]])


def periodic_orbit(K, p, q, c):
    """The angles of the lift of the periodic orbit of type p/q found by Newton's method from c + 2 pi p k / q."""
    th = c + TWO_PI * p * np.arange(q) / q
    shift = TWO_PI * p
    for _ in range(60):
        nxt = np.append(th[1:], th[0] + shift)
        prv = np.insert(th[:-1], 0, th[-1] - shift)
        e = nxt - 2 * th + prv - K * np.sin(th)
        if np.max(np.abs(e)) < 1e-12:
            return th
        A = np.diag(-2 - K * np.cos(th))
        for k in range(q):
            A[k, (k + 1) % q] += 1
            A[k, (k - 1) % q] += 1
        th = th - np.linalg.solve(A, e)
    raise ValueError(f"no orbit {p}/{q} at K = {K}")


def orbit_points(th, p):
    """The points (theta_k, r_k) mod 2 pi of the orbit with the lifted angles th, r_k = theta_k - theta_{k-1}."""
    prv = np.insert(th[:-1], 0, th[-1] - TWO_PI * p)
    return np.mod(th, TWO_PI), np.mod(th - prv, TWO_PI)


def residue(K, th):
    M = np.eye(2)
    for t in th:
        M = jacobian(K, t) @ M
    return (2 - np.trace(M)) / 4


def shoelace(pts):
    x, y = np.asarray(pts).T
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def refine(curve, f, tol):
    """Map the closed polygon curve by f, inserting midpoints (mapped again) until the images of neighbours are within
    tol of each other."""
    pts = [np.asarray(p, float) for p in curve]
    img = [f(p) for p in pts]
    while True:
        out_p, out_i, done = [], [], True
        for k in range(len(pts)):
            a, b = pts[k], pts[(k + 1) % len(pts)]
            out_p.append(a)
            out_i.append(img[k])
            if np.linalg.norm(img[(k + 1) % len(pts)] - img[k]) > tol:
                m = (a + b) / 2
                out_p.append(m)
                out_i.append(f(m))
                done = False
        pts, img = out_p, out_i
        if done:
            return pts, img


# ---------------------------------------------------------------------------------------- billiards
def ellipse_bounce(a, b, x, v):
    """The next point and outgoing velocity in the ellipse x^2/a^2 + y^2/b^2 = 1, from the point x on it with the
    unit velocity v into it. With A = diag(1/a^2, 1/b^2) the chord has length -2 <Ax, v>/<Av, v>."""
    A = np.array([1 / a ** 2, 1 / b ** 2])
    t = -2 * np.dot(A * x, v) / np.dot(A * v, v)
    y = x + t * v
    n = A * y
    n /= np.linalg.norm(n)
    return y, v - 2 * np.dot(v, n) * n


def ellipse_arclength(a, b):
    """A function from the parameter t in [0, 2 pi] of (a cos t, b sin t) to the arc length from t = 0, by
    Gauss-Legendre quadrature with 64 nodes, and the full length."""
    xg, wg = np.polynomial.legendre.leggauss(64)

    def s_of_t(t):
        u = t / 2 * (xg + 1)
        return t / 2 * float(np.dot(wg, np.hypot(a * np.sin(u), b * np.cos(u))))
    return s_of_t, s_of_t(TWO_PI)


def stadium_bounce(L, R, x, v):
    """The next point and outgoing velocity in the stadium: the points within R of the segment from (-L, 0) to
    (L, 0). The ball leaves the boundary point x with the unit velocity v. The new point is put back on its arc and
    the new velocity scaled to length 1, so that rounding errors do not pile up along a long orbit."""
    best, hit, nrm = math.inf, None, None
    for yy in (R, -R):                                  # the two flat sides
        if abs(v[1]) > 1e-15:
            t = (yy - x[1]) / v[1]
            px = x[0] + t * v[0]
            if t > 1e-9 and -L <= px <= L and t < best:
                best, hit, nrm = t, np.array([px, yy]), np.array([0.0, np.sign(yy)])
    for cx in (L, -L):                                  # the two half circles
        d = x - np.array([cx, 0.0])
        bq = np.dot(d, v)
        disc = bq * bq - (np.dot(d, d) - R * R)
        if disc >= 0:
            for t in (-bq - math.sqrt(disc), -bq + math.sqrt(disc)):
                p = x + t * v
                if t > 1e-9 and (p[0] - cx) * cx >= 0 and t < best:
                    d = p - np.array([cx, 0.0])
                    nrm = d / np.linalg.norm(d)
                    best, hit = t, np.array([cx, 0.0]) + R * nrm   # put back on the circle against rounding
    w = v - 2 * np.dot(v, nrm) * nrm
    return hit, w / np.linalg.norm(w)


def stadium_arclength(L, R, x):
    """The arc length of the boundary point x, from (L, -R) counterclockwise, as in the Go type Stadium."""
    arc = math.pi * R
    if x[0] > L - 1e-12 and abs(x[1]) < R + 1e-12 and math.hypot(x[0] - L, x[1]) > R - 1e-9:
        return R * (math.atan2(x[1], x[0] - L) + math.pi / 2)
    if x[0] < -L + 1e-12 and math.hypot(x[0] + L, x[1]) > R - 1e-9:
        return arc + 2 * L + R * (math.atan2(x[1], x[0] + L) - math.pi / 2) % TWO_PI
    if x[1] > 0:
        return arc + (L - x[0])
    return 2 * arc + 2 * L + (x[0] + L)


# ---------------------------------------------------------------------------------------- Henon and Heiles
def hh_field(z):
    x, y, px, py = z
    return np.array([px, py, -x - 2 * x * y, -y - x * x + y * y])


def hh_energy(z):
    x, y, px, py = z
    return 0.5 * (px * px + py * py) + 0.5 * (x * x + y * y) + x * x * y - y ** 3 / 3


def hh_section(starts, h, crossings):
    """For each start (x = 0, y, p_y, with p_x > 0 from the energy), the points (y, p_y) where the orbit crosses x = 0
    upward, found by the classical Runge-Kutta method with step h and a final step in x (Henon's trick: make x the
    time for one step of the field divided by p_x). starts is an array of shape (4, m). Returns the lists of
    points and the largest change of the energy at a crossing."""
    z = np.array(starts, float)
    e0, drift = hh_energy(z), 0.0
    m = z.shape[1]
    out = [[] for _ in range(m)]
    count = np.zeros(m, int)
    while count.min() < crossings:
        k1 = hh_field(z)
        k2 = hh_field(z + h / 2 * k1)
        k3 = hh_field(z + h / 2 * k2)
        k4 = hh_field(z + h * k3)
        w = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        up = (z[0] < 0) & (w[0] >= 0)
        for j in np.nonzero(up)[0]:
            # step from z back to x = 0 with x as the time, by one Runge-Kutta step of dz/dx = F/p_x
            g = lambda u: hh_field(u) / u[2]
            u = z[:, j]
            dx = -u[0]
            a1 = g(u)
            a2 = g(u + dx / 2 * a1)
            a3 = g(u + dx / 2 * a2)
            a4 = g(u + dx * a3)
            s = u + dx / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
            if count[j] < crossings:
                out[j].append((s[1], s[3]))
                drift = max(drift, abs(hh_energy(s) - e0[j]))
            count[j] += 1
        z = w
    return out, drift
