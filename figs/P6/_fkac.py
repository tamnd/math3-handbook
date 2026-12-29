"""Helpers for the figures of P6, Chapter 12 (Diffusions, generators and the Feynman-Kac formula).

The random numbers come from SplitMix64 with the Box-Muller transform, the generator of the Go package
examples/P6/feynmankac, so that the figures and the worked examples read the same numbers. The seeds are those of
feynmankac_test.go: 122 for the formula of Feynman and Kac, 123 for the exit from the disk, 124 for the
Ornstein-Uhlenbeck density, 125 for the Langevin path, 126 for the reversed equation and 127 (with 128 for the
exponential times) for Kac's transform. The path of fig:fkac-generator has the seed 120.
"""

import math

import numpy as np

GAMMA = 0x9E3779B97F4A7C15
_erfc = np.frompyfunc(math.erfc, 1, 1)


def uniforms(seed, count, start=0):
    """The uniforms number start, ..., start + count - 1 of the Source with the seed: the k-th state of SplitMix64
    is seed + k * 0x9E3779B97F4A7C15 modulo 2^64."""
    k = np.arange(start + 1, start + count + 1, dtype=np.uint64)
    z = np.uint64(seed) + k * np.uint64(GAMMA)
    z = (z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    z = (z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    z = z ^ (z >> np.uint64(31))
    return ((z >> np.uint64(11)).astype(np.float64) + 0.5) / float(1 << 53)


def normals(seed, count, start=0):
    """The normals number start, ..., start + count - 1 of the Source with the seed, by Box-Muller on consecutive
    pairs of uniforms, the cosine first. start and count are even."""
    x = uniforms(seed, count, start)
    u, v = x[0::2], x[1::2]
    r = np.sqrt(-2 * np.log(u))
    out = np.empty(count)
    out[0::2], out[1::2] = r * np.cos(2 * np.pi * v), r * np.sin(2 * np.pi * v)
    return out


def Phi(x):
    """The standard normal distribution function, for a number or an array."""
    x = np.asarray(x, dtype=float)
    out = 0.5 * np.asarray(_erfc(-x / math.sqrt(2)), dtype=float)
    return float(out) if out.ndim == 0 else out


def gauss(y, m, v):
    """The density of N(m, v) at y."""
    y = np.asarray(y, dtype=float)
    return np.exp(-(y - m) ** 2 / (2 * v)) / np.sqrt(2 * np.pi * v)


def blocks(seed, paths, n, size=500):
    """The normals of paths consecutive paths of n normals each, as arrays of at most size rows: row i of the whole
    is the path i, with the normals number i n, ..., (i + 1) n - 1. n is even."""
    for first in range(0, paths, size):
        rows = min(size, paths - first)
        yield normals(seed, rows * n, first * n).reshape(rows, n)


def time_above(z):
    """TimeAbove for each row of normals z: the fraction of the points k/n, k = 1, ..., n, of the path with the
    steps z / sqrt(n) at which it is above 0."""
    n = z.shape[1]
    return (np.cumsum(math.sqrt(1 / n) * z, axis=1) > 0).sum(axis=1) / n


def kac_simulated(seed, n, paths, alpha, lambdas):
    """KacSimulated: the means of e^{-lambda T A_1} / alpha and their standard errors, with T = -log U / alpha from
    the Source with the seed + 1."""
    a = np.concatenate([time_above(z) for z in blocks(seed, paths, n)])
    t = -np.log(uniforms(seed + 1, paths)) / alpha
    mean, se = [], []
    for lam in lambdas:
        w = np.exp(-lam * t * a) / alpha
        m = w.mean()
        mean.append(float(m))
        se.append(float(math.sqrt(((w * w).mean() - m * m) / paths)))
    return mean, se, a


def fk_paths(seed, n, paths, t=1.0):
    """The Brownian paths from 0 of FeynmanKacMC with b = 0 and sigma = 1, n steps on [0, t], and the weights
    exp(-int_0^t B_s^2 ds) by the trapezoid rule. It returns the first 50 paths (with their points) and all the
    weights."""
    h = t / n
    first, weights = [], []
    for z in blocks(seed, paths, n):
        x = np.concatenate([np.zeros((len(z), 1)), np.cumsum(math.sqrt(h) * z, axis=1)], axis=1)
        v = x * x
        integral = 0.5 * h * (v[:, :-1] + v[:, 1:]).sum(axis=1)
        weights.append(np.exp(-integral))
        if not first:
            first = list(x[:50])
    return first, np.concatenate(weights)


def disk_exit(seed, x0, h, paths, keep=0, chunk=1 << 15):
    """MeanExit: planar paths from (x0, 0), one after the other from one Source, each step with two normals, until
    x^2 + y^2 >= 1. It returns the exit times, and the points of the first keep paths up to the first point outside."""
    sq = math.sqrt(h)
    cursor, times, kept = 0, [], []
    for i in range(paths):
        x, y, steps, pts = x0, 0.0, 0, [np.array([[x0, 0.0]])]
        while True:
            z = normals(seed, 2 * chunk, cursor)
            px = x + np.cumsum(sq * z[0::2])
            py = y + np.cumsum(sq * z[1::2])
            out = np.flatnonzero(px * px + py * py >= 1)
            if len(out):
                k = int(out[0]) + 1
                steps += k
                cursor += 2 * k
                if i < keep:
                    pts.append(np.stack([px[:k], py[:k]], axis=1))
                break
            steps += chunk
            cursor += 2 * chunk
            x, y = float(px[-1]), float(py[-1])
            if i < keep:
                pts.append(np.stack([px, py], axis=1))
        times.append(steps * h)
        if i < keep:
            kept.append(np.concatenate(pts))
    return np.array(times), kept


def ou_simulate(seed, x0, t, n, paths):
    """OUSimulate: dX = -X dt + dB from x0 to the time t by the scheme of Euler and Maruyama with n steps; the
    values of all the paths at t."""
    h = t / n
    sq = math.sqrt(h)
    out = []
    for z in blocks(seed, paths, n):
        x = np.full(len(z), float(x0))
        for k in range(n):
            x += -x * h + sq * z[:, k]
        out.append(x)
    return np.concatenate(out)


def langevin(seed, x0, h, n):
    """Langevin for the double well U(x) = (x^2 - 1)^2: the n + 1 points of dX = -U'(X) dt + sqrt(2) dB from x0 by
    the scheme of Euler and Maruyama with the step h."""
    z = (math.sqrt(2 * h) * normals(seed, n + (n % 2))).tolist()
    out = [x0]
    x = x0
    for k in range(n):
        x += -4 * x * (x * x - 1) * h + z[k]
        out.append(x)
    return np.array(out)


def score(t, x):
    """The gradient in x of log p_t for dX = -X dt + sqrt(2) dB from mass 1/2 at -1 and at 1."""
    m, v = math.exp(-t), 1 - math.exp(-2 * t)
    return (-x + m * np.tanh(m * x / v)) / v


def mixture(t, y):
    """The density p_t of the same process: the mixture with equal weights of N(m, v) and N(-m, v)."""
    m, v = math.exp(-t), 1 - math.exp(-2 * t)
    return 0.5 * (gauss(y, m, v) + gauss(y, -m, v))


def reverse(seed, T, delta, n, particles):
    """Reverse: the particles from p_T, the first half from N(m, v) and the second half from N(-m, v), run by the
    reversed equation dY = (Y + 2 score(T - s, Y)) ds + sqrt(2) dW for s from 0 to T - delta in n steps. It returns
    the starts and the ends."""
    m, v = math.exp(-T), 1 - math.exp(-2 * T)
    z = normals(seed, particles * (n + 1))
    sign = np.where(2 * np.arange(particles) >= particles, -1.0, 1.0)
    start = sign * m + math.sqrt(v) * z[:particles]
    y = start.copy()
    h = (T - delta) / n
    sq = math.sqrt(2 * h)
    for k in range(n):
        s = k * h
        y = y + (y + 2 * score(T - s, y)) * h + sq * z[particles * (k + 1): particles * (k + 2)]
    return start, y


def thin(t, y, cols=300):
    """The points (t, y) of a long path, with the least and the largest value kept in each of cols columns."""
    keep = {0, len(t) - 1}
    for part in np.array_split(np.arange(len(t)), min(cols, len(t))):
        keep.add(int(part[np.argmin(y[part])]))
        keep.add(int(part[np.argmax(y[part])]))
    return [(round(float(t[i]), 4), round(float(y[i]), 4)) for i in sorted(keep)]


def curve(f, t0, t1, n=200):
    """The points (t, f(t)) on a grid of n + 1 points of [t0, t1]."""
    return [(round(float(t), 4), round(float(f(t)), 4)) for t in np.linspace(t0, t1, n + 1)]


def bars(c, edges, heights, color="series1", k=0.35):
    """A histogram: one shaded bar for each bin [edges[i], edges[i + 1]) with the height heights[i]."""
    for a, b, y in zip(edges[:-1], edges[1:], heights):
        if y > 0:
            c.region([(a, 0), (b, 0), (b, y), (a, y)], color=color, k=k, edge=color, width=0.3)


def legend(c, x, y, dy, length, entries):
    """A key in the corner of a plot: for each (text, colour, dash) a short line from (x, y) of the given length and
    the text on its right, one entry below the other, dy apart."""
    for i, (text, color, dash) in enumerate(entries):
        yy = y - i * dy
        c.segment((x, yy), (x + length, yy), color=color, width=1.0, dash=dash)
        c.label((x + length, yy), text, pos="right", size="footnotesize", color=color)
