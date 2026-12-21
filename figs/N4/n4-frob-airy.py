"""N4, Chapter 6, fig:frob-airy. Ai and Bi with the large-|t| forms eq:frob-airy-plus and eq:frob-airy-minus.

The program integrates y'' = t y by rk4 from t = 0 to 2.5 and to -12 (6000 steps each way) with the values
Ai(0) = c_1, Ai'(0) = -c_2, Bi(0) = sqrt(3) c_1, Bi'(0) = sqrt(3) c_2 of eq:frob-ai-bi, where c_1 and c_2 come from
the gamma function. It checks the Wronskian 1/pi to 1e-9, Ai(1) and Bi(1) against the tabulated values to 1e-8,
that for t <= -6 the functions differ from cos(z - pi/4) / (sqrt(pi) |t|^(1/4)) and -sin(z - pi/4) / (sqrt(pi)
|t|^(1/4)), z = (2/3)|t|^(3/2), by less than 0.006, and that the ratio of Ai and Bi to the forms for t > 0 is
within 4 percent of 1 at t = 2.5 and moves toward 1 as t grows.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style
from n4kit import rk4

C1 = 3 ** (-2 / 3) / math.gamma(2 / 3)
C2 = 3 ** (-1 / 3) / math.gamma(1 / 3)
S3 = math.sqrt(3)
assert abs(C1 - 0.355028053887817) < 1e-14 and abs(C2 - 0.258819403792807) < 1e-14
assert abs(2 * S3 * C1 * C2 - 1 / math.pi) < 1e-15


def f(t, x):
    return np.array([x[1], t * x[0], x[3], t * x[2]])


X0 = [C1, -C2, S3 * C1, S3 * C2]
TP, XP = rk4(f, X0, 0.0, 2.5, 6000)
TM, XM = rk4(f, X0, 0.0, -12.0, 6000)
TS = np.concatenate([TM[::-1], TP[1:]])
XS = np.concatenate([XM[::-1], XP[1:]])
AI, BI = XS[:, 0], XS[:, 2]
assert np.max(np.abs(XS[:, 0] * XS[:, 3] - XS[:, 1] * XS[:, 2] - 1 / math.pi)) < 1e-9
assert abs(XP[2400, 0] - 0.135292416312881) < 1e-8 and abs(XP[2400, 2] - 1.20742359495287) < 1e-8
NEG = TM <= -6.0
Z = 2 / 3 * np.abs(TM[NEG]) ** 1.5
AMP = 1 / (math.sqrt(math.pi) * np.abs(TM[NEG]) ** 0.25)
assert np.max(np.abs(XM[NEG, 0] - AMP * np.cos(Z - math.pi / 4))) < 0.006
assert np.max(np.abs(XM[NEG, 2] + AMP * np.sin(Z - math.pi / 4))) < 0.006


def ai_plus(t):
    return math.exp(-2 / 3 * t ** 1.5) / (2 * math.sqrt(math.pi) * t ** 0.25)


def bi_plus(t):
    return math.exp(2 / 3 * t ** 1.5) / (math.sqrt(math.pi) * t ** 0.25)


RA = [XP[k, 0] / ai_plus(TP[k]) for k in (2400, 4800, 6000)]
RB = [XP[k, 2] / bi_plus(TP[k]) for k in (2400, 4800, 6000)]
assert abs(RA[-1] - 1) < 0.04 and abs(RB[-1] - 1) < 0.04, (RA, RB)
assert abs(RA[0] - 1) > abs(RA[1] - 1) > abs(RA[2] - 1) and abs(RB[0] - 1) > abs(RB[1] - 1) > abs(RB[2] - 1)

ALT = ("Over t from minus 12 to 2.5, a solid and a dashed curve. For negative t both oscillate with zeros that come "
       "closer toward the left, inside two thin envelope curves that shrink slowly, and they touch the envelope in "
       "turn. For positive t the solid curve decays to 0 and the dashed curve rises steeply, and a dotted curve "
       "runs close to each of them.")
H_IN = 2.4
HI = 1.6


def clip(ts, ys, lo=-0.7):
    return [(float(t), float(y)) for t, y in zip(ts, ys) if lo <= y <= HI]


@figure("n4-frob-airy", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def airy(c):
    c.view(-12.7, 3.2, -0.75, 1.85)
    c.axes(-12.2, 2.8, -0.7, 1.7, xlabel="t", ylabel="y", xticks=[-12, -8, -4, 2], yticks=[-0.5, 0.5, 1, 1.5], halo=True)
    tn = np.linspace(-12.0, -0.6, 300)
    env = [(float(t), float(1 / (math.sqrt(math.pi) * abs(t) ** 0.25))) for t in tn]
    c.path(env, color="muted", width=style.CTRL)
    c.path([(t, -y) for t, y in env], color="muted", width=style.CTRL)
    tp = np.linspace(0.6, 2.5, 120)
    c.path(clip(tp, [ai_plus(t) for t in tp]), color="ink", width=style.CTRL, dash="dotted")
    c.path(clip(tp, [bi_plus(t) for t in tp]), color="ink", width=style.CTRL, dash="dotted")
    c.path(clip(TS[::6], BI[::6]), color="series2", width=style.VECTOR, dash="dashed")
    c.path(clip(TS[::6], AI[::6]), color="series1", width=style.CURVE)
    c.label((1.6, 0.06), r"\mathrm{Ai}", pos="above right", color="series1", size="footnotesize")
    c.label((1.15, 1.45), r"\mathrm{Bi}", pos="left", color="series2", size="footnotesize")
