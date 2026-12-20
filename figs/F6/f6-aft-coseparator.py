"""F6, Chapter 7, fig:aft-coseparator. A map into [0, 1] that separates two maps of compact Hausdorff spaces.

The maps f(t) = e^(iπt) and g(t) = e^(-iπt) from [0, 1] to the circle S^1 are different: f runs along the upper half of
the circle and g along the lower half, from 1 to -1. Left: the two paths on the circle. Right: the composites with
h(z) = (1 + Im z)/2 and with k(z) = (1 + Re z)/2, two continuous maps S^1 → [0, 1]. The composites h ∘ f and h ∘ g are
different, so h separates f and g, but k ∘ f = k ∘ g. The program samples t at 201 points. It checks that h ∘ f and
h ∘ g differ at each t strictly between 0 and 1, that k ∘ f = k ∘ g at each t, and that all values lie in [0, 1].
"""

import numpy as np

from mhb.figlib import FULL, figure

t = np.linspace(0.0, 1.0, 201)
f = np.exp(1j * np.pi * t)
g = np.exp(-1j * np.pi * t)


def h(z):
    return (1 + z.imag) / 2


def k(z):
    return (1 + z.real) / 2


inner = (t > 1e-9) & (t < 1 - 1e-9)
assert np.all(np.abs(h(f) - h(g))[inner] > 1e-9)
assert np.allclose(k(f), k(g))
assert all(np.all((v >= -1e-12) & (v <= 1 + 1e-12)) for v in (h(f), h(g), k(f)))

ALT = ("Left: the unit circle with the upper half drawn as the path f and the lower half as the path g, both from 1 to "
       "minus 1. Right: on the interval from 0 to 1, the graph of h of f rising and falling above one half, the graph "
       "of h of g below one half, and the graph of k of f, which equals k of g, falling from 1 to 0.")


@figure("f6-aft-coseparator", size=(FULL, 1.9), panels=2, alt=ALT)
def coseparator(a, b):
    s = np.linspace(0, 2 * np.pi, 160)
    a.path([(np.cos(x), np.sin(x)) for x in s], color="light", closed=True)
    a.path([(z.real, z.imag) for z in f], color="accent", arrow="->")
    a.path([(z.real, z.imag) for z in g], color="ink", dash="dashed", arrow="->")
    a.label((0.0, 1.0), "f", pos="above", size="footnotesize", color="accent")
    a.label((0.0, -1.0), "g", pos="below", size="footnotesize")
    a.point((1.0, 0.0), color="ink")
    a.label((1.0, 0.0), "1", pos="right", size="footnotesize")
    a.point((-1.0, 0.0), color="ink")
    a.label((-1.0, 0.0), "-1", pos="left", size="footnotesize")
    a.caption = r"two maps $[0, 1] \to S^1$"
    W = 2.4
    b.axes(0.0, W, 0.0, 1.1, xlabel="t", ylabel="", xticks=(), yticks=())
    b.path([(W * x, y) for x, y in zip(t, h(f))], color="accent")
    b.path([(W * x, y) for x, y in zip(t, h(g))], color="accent", dash="dashed")
    b.path([(W * x, y) for x, y in zip(t, k(f))], color="ink")
    b.label((W * 0.5, h(f)[100]), r"h \circ f", pos="above", size="footnotesize", color="accent")
    b.label((W * 0.5, h(g)[100]), r"h \circ g", pos="below", size="footnotesize", color="accent")
    b.label((-0.05, 1.0), r"k \circ f = k \circ g", pos="left", size="footnotesize")
    b.tick((W, 0.0))
    b.label((W, 0.0), "1", pos="below", size="footnotesize")
    b.caption = "$h$ separates, $k$ does not"
