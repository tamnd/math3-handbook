"""A8, Chapter 10, fig:fsi-opening. D_4 and Q_8 share the character psi, but they square differently.

The program builds D_4 from the real matrices of a quarter turn r and a mirror s, and Q_8 from the complex matrices
sigma(i), sigma(j) of the chapter. It checks that both groups have order 8, that the traces give the character
psi = (2, -2, 0, 0, 0) on 1, the center and the three other classes, and that exactly six elements of D_4 and two
of Q_8 have the square 1. The marks of the figure come from these counts.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

I2 = np.eye(2)
R = np.array([[0, -1], [1, 0]])
S = np.array([[1, 0], [0, -1]])
SI = np.array([[1j, 0], [0, -1j]])
SJ = np.array([[0, 1], [-1, 0]], dtype=complex)


def key(m):
    return tuple(np.round(np.asarray(m, dtype=complex).ravel(), 9))


def generate(gens):
    out = {key(I2): I2.astype(complex)}
    while True:
        new = dict(out)
        for a in out.values():
            for b in gens:
                m = a @ b
                new[key(m)] = m
        if len(new) == len(out):
            return list(out.values())
        out = new


D4, Q8 = generate([R, S]), generate([SI, SJ])
assert len(D4) == 8 and len(Q8) == 8


def mpow(m, k):
    out = I2.astype(complex)
    for _ in range(k):
        out = out @ m
    return out


# The elements of D_4 in the order of the figure: r^a s^b.
D_ELEMS = [mpow(R, a) @ mpow(S, b) for b in (0, 1) for a in range(4)]
D_NAMES = ["1", "r", "r^2", "r^3", "s", "rs", "r^2s", "r^3s"]
assert len({key(m) for m in D_ELEMS}) == 8
D_SQ1 = [np.allclose(m @ m, I2) for m in D_ELEMS]
assert sum(D_SQ1) == 6 and D_SQ1 == [True, False, True, False, True, True, True, True]

# The units of Q_8 at the angles 0, 45, ..., 315 degrees, so that -g is opposite g.
SK = SI @ SJ
Q_ELEMS = [I2, SI, SJ, SK, -I2, -SI, -SJ, -SK]
Q_NAMES = ["1", "i", "j", "k", "-1", "-i", "-j", "-k"]
assert len({key(m) for m in Q_ELEMS}) == 8 and {key(m) for m in Q_ELEMS} == {key(m) for m in Q8}
Q_SQ1 = [np.allclose(m @ m, I2) for m in Q_ELEMS]
assert sum(Q_SQ1) == 2 and Q_SQ1 == [True, False, False, False, True, False, False, False]

# The character psi: the trace on 1, the center, and one element of each other class.
assert [round(np.trace(m).real) for m in (I2, R @ R, R, S, R @ S)] == [2, -2, 0, 0, 0]
assert [round(np.trace(m).real) for m in (I2, -I2, SI, SJ, SK)] == [2, -2, 0, 0, 0]
assert all(abs(np.trace(m).imag) < 1e-9 for m in Q8)

ALT = ("Left: a square with its four mirror lines and a quarter turn r, and below it the eight elements of D 4; "
       "1, r squared and the four mirrors s, r s, r squared s, r cubed s are marked, since their square is 1. "
       "Middle: both groups have the character psi = 2, minus 2, 0, 0, 0. Right: the eight units 1, i, j, k and "
       "their negatives on a circle, with only 1 and minus 1 marked.")


@figure("a8-fsi-opening", size=(FULL, 2.4), alt=ALT)
def opening(c):
    o = (2.0, 0.6)
    h = 0.85
    sq = [(o[0] + h * math.cos(math.radians(45 + 90 * k)) * math.sqrt(2),
           o[1] + h * math.sin(math.radians(45 + 90 * k)) * math.sqrt(2)) for k in range(4)]
    c.polygon(sq, color="ink", width=0.8)
    for ang in (0, 45, 90, 135):
        d = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
        c.segment((o[0] - 1.45 * d[0], o[1] - 1.45 * d[1]), (o[0] + 1.45 * d[0], o[1] + 1.45 * d[1]),
                  color="muted", width=0.4, dash="dashed")
    c.arc(o, 0.4, 15, 75, color="ink", width=0.6, arrow="->")
    c.label((o[0] + 0.65 * math.cos(math.radians(67.5)), o[1] + 0.65 * math.sin(math.radians(67.5))), "r",
            pos="center", size="footnotesize")
    for idx, (name, mark) in enumerate(zip(D_NAMES, D_SQ1)):
        x = o[0] - 1.65 + 1.1 * (idx % 4)
        y = o[1] - 1.75 - 0.5 * (idx // 4)
        c.point((x, y), name, pos="right", color="accent" if mark else "ink", hollow=not mark, size="footnotesize")
    c.label((o[0] - 2.3, o[1] + 1.2), "D_4", pos="center", size="footnotesize")

    m = (6.3, 0.35)
    c.label((m[0], m[1] + 0.35), "\\psi = (2, -2, 0, 0, 0)", pos="center", size="footnotesize")
    c.arrow((m[0] - 1.3, m[1] - 0.1), (m[0] + 1.3, m[1] - 0.1), color="muted", width=0.5, both=True)

    q = (10.4, 0.35)
    rad = 1.45
    c.circle(q, rad, color="muted", width=0.4)
    for idx, (name, mark) in enumerate(zip(Q_NAMES, Q_SQ1)):
        a = math.radians(45 * idx)
        p = (q[0] + rad * math.cos(a), q[1] + rad * math.sin(a))
        c.point(p, name, pos=45 * idx, color="accent" if mark else "ink", hollow=not mark, size="footnotesize")
    c.label((q[0] + 1.75, q[1] + 1.35), "Q_8", pos="center", size="footnotesize")
