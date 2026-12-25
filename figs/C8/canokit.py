"""Shared computing for the figures of C8, Chapter 8 (no figure here).

The steps of the four methods of ex:cano-pendulum-energy for the pendulum H = p^2/2 - cos q, as functions of
(q, p, h), a run, and the largest energy error so far. The other order of the drift and the kick is not used.
"""

import math


def field(q, p):
    return p, -math.sin(q)


def explicit_euler(q, p, h):
    return q + h * p, p - h * math.sin(q)


def symplectic_euler(q, p, h):
    p = p - h * math.sin(q)
    return q + h * p, p


def verlet(q, p, h):
    p = p - h / 2 * math.sin(q)
    q = q + h * p
    return q, p - h / 2 * math.sin(q)


def rk4(q, p, h):
    a, b = field(q, p)
    c, d = field(q + h / 2 * a, p + h / 2 * b)
    e, f = field(q + h / 2 * c, p + h / 2 * d)
    g, k = field(q + h * e, p + h * f)
    return q + h / 6 * (a + 2 * c + 2 * e + g), p + h / 6 * (b + 2 * d + 2 * f + k)


def energy(q, p):
    return p * p / 2 - math.cos(q)


def run(step, q, p, h, n):
    """The n + 1 points of n steps from (q, p)."""
    out = [(q, p)]
    for _ in range(n):
        q, p = step(q, p, h)
        out.append((q, p))
    return out


def worst(step, q, p, h, n):
    """The largest |H - H(0)| up to each of the steps 1, ..., n."""
    h0, top, out = energy(q, p), 0.0, []
    for _ in range(n):
        q, p = step(q, p, h)
        top = max(top, abs(energy(q, p) - h0))
        out.append(top)
    return out


def level(e, n=240):
    """The closed curve p^2/2 - cos q = e for -1 < e < 1."""
    m = math.acos(-e)
    ts = [2 * math.pi * k / n for k in range(n + 1)]
    # q = m sin t, and p has the sign of cos t
    return [(m * math.sin(t),
             math.copysign(math.sqrt(max(0.0, 2 * (e + math.cos(m * math.sin(t))))), math.cos(t))) for t in ts]
