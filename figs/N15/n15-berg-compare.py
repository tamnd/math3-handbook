"""N15, Chapter 11, fig:berg-compare. A boundary between two model domains.

The program checks that near p the inner model lies in Omega and that Omega lies in the outer model.
"""

import numpy as np

from mhb.figlib import WIDE, figure, tint

INNER, OUTER = (1.6, 2.6), (0.45, 0.8)


def model(a, mu, n=160):
    """The boundary of y + a x^2 + mu y^2 < 0, an ellipse through 0."""
    t = np.linspace(0, 2 * np.pi, n)
    half = 1 / (2 * mu)
    pts = np.column_stack([np.sqrt(mu / a) * half * np.sin(t), half * (np.cos(t) - 1)])
    x, y = pts.T
    assert np.allclose(y + a * x ** 2 + mu * y ** 2, 0)
    return pts


def omega(x):
    return -x ** 2 - 0.12 * x ** 3


def upper(a, mu, x):
    return (-1 + np.sqrt(1 - 4 * mu * a * x ** 2)) / (2 * mu)


X = np.linspace(-0.6, 0.6, 121)
assert np.all(omega(X) <= upper(*OUTER, X) + 1e-12)
S = np.linspace(-0.24, 0.24, 121)
assert np.all(omega(S) >= upper(*INNER, S) - 1e-12)

ALT = ("A thick curve bends down to both sides from a highest point p, and the letter Omega is below it. A large ellipse "
       "touches the curve at p from outside and has the letter E minus. A small gray ellipse touches the curve at p from "
       "inside and has the letter E plus. An arrow with the letter nu goes up from p.")


@figure("n15-berg-compare", size=(WIDE * 0.6, 2.7), alt=ALT)
def compare(c):
    c.view(-0.95, 0.95, -1.3, 0.36)
    c.path(model(*INNER), color="ink", width=0.9, closed=True, fill=tint("ink", 0.85))
    c.path(model(*OUTER), color="accent", width=1.0, closed=True)
    c.path(np.column_stack([X, omega(X)]), color="ink", width=1.7)
    c.arrow((0, 0), (0, 0.26), color="ink", width=0.9)
    c.label((0, 0.26), r"\nu", pos="right", size="footnotesize", gap=4)
    c.point((0, 0), r=2.0)
    c.label((0, 0), "p", pos="above left", size="footnotesize", gap=4)
    c.label((0, -0.2), "E_+", pos="center", size="footnotesize")
    c.label((0, -0.75), r"\Omega", pos="center")
    c.label((0.62, -1.04), "E_-", pos="right", size="footnotesize", gap=4, color="accent")
