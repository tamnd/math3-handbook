"""N15, Chapter 2, fig:hart-transform. The absolute value of the Cauchy transform of the unit disc.

The program computes the transform by a sum over directions and compares it with |z| inside and 1/|z| outside.
"""

import numpy as np

from mhb.figlib import WIDE, figure


def transform(x, n=200000):
    """The transform at the real point x > 0, with the length of the ray in the disc for each direction."""
    t = 2 * np.pi * (np.arange(n) + 0.5) / n
    y = -x * np.sin(t)
    h = np.sqrt(np.clip(1 - y ** 2, 0, None))
    length = np.maximum(x * np.cos(t) + h, 0) - np.maximum(x * np.cos(t) - h, 0)
    return np.sum(length * np.exp(-1j * t)) * 2 / n


for x in (0.2, 0.6, 0.9, 1.3, 2.0, 3.5):
    assert np.allclose(transform(x), min(x, 1 / x), atol=1e-5)

ALT = ("A chart with |z| from 0 to 4 across and |u| from 0 to 1 upward. The curve rises as a straight line from 0 to the "
       "value 1 at |z| = 1. Then it falls and has the value 0.25 at |z| = 4. The part from 0 to 1 is shaded and has the "
       "label f = 1. To the right of it stands f = 0.")


@figure("n15-hart-transform", size=(WIDE * 0.85, 2.1), alt=ALT, aspect="auto")
def chart(c):
    c.view(-0.35, 4.7, -0.2, 1.32)
    c.region([(0, 0), (1, 0), (1, 1.08), (0, 1.08)], k=0.88)
    c.axes(0, 4.1, 0, 1.1, xlabel=r"\lvert z \rvert", ylabel=r"\lvert u \rvert", xticks=(1, 2, 3, 4), yticks=(0.5, 1),
           zero="0", over=0.12)
    x = np.linspace(1, 4, 120)
    c.path([(0, 0), (1, 1)], color="accent", width=1.5)
    c.path(np.column_stack([x, 1 / x]), color="accent", width=1.5)
    c.label((0.32, 0.86), "f = 1", pos="center", size="footnotesize")
    c.label((2.9, 0.86), "f = 0", pos="center", size="footnotesize")
    c.label((1.75, 1 / 1.75), r"1 / \lvert z \rvert", pos="above right", size="footnotesize", color="accent")
