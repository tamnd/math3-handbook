"""N13, Chapter 2, fig:hip-real-complex. The norm of (1, 1; 1, -1) from l^p to l^p', 0 <= 1/p <= 1/2.

With complex scalars the norm is 2^(3/2 - 2/p): the theorem of Riesz and Thorin gives it as a bound, and (1, i)
attains it. With real scalars the norm is computed: by symmetry x = (1, a) with 0 <= a <= 1 is enough. The chord of
the real norm goes from 2 at 1/p = 0 to sqrt 2 at 1/p = 1/2, that is, 2^(1 - 1/p). The program checks the three values
2, sqrt 3 and 2^(3/4) at 1/p = 1/4. The vertical scale is log_2.
"""

import math

from mhb.figlib import figure


def ratio(a, s):
    q = 1 / (1 - s)                                    # p' for s = 1/p
    top = ((1 + a) ** q + (1 - a) ** q) ** (1 / q)
    return top if s == 0 else top / (1 + a ** (1 / s)) ** s


def real_norm(s):
    a = max((k / 400 for k in range(401)), key=lambda t: ratio(t, s))
    h = 1 / 400
    while h > 1e-12:
        a = max((min(1, max(0, a + j * h / 4)) for j in range(-4, 5)), key=lambda t: ratio(t, s))
        h /= 2
    return ratio(a, s)


def complex_norm(s):
    return 2 ** (1.5 - 2 * s)


for k in range(21):
    s = k / 40
    p1 = 2 ** s if s else 1.0                          # the l^p norm of (1, i)
    got = 2 ** (1 - s) * math.sqrt(2) / p1             # the l^p' norm of (1 + i, 1 - i) over it
    assert abs(got - complex_norm(s)) < 1e-12
    assert 2 ** (1 - s) - 1e-9 <= real_norm(s) <= complex_norm(s) + 1e-9
assert abs(real_norm(0.25) - math.sqrt(3)) < 1e-9 and abs(complex_norm(0.25) - 2) < 1e-12
assert abs(real_norm(0) - 2) < 1e-9 and abs(real_norm(0.5) - math.sqrt(2)) < 1e-9

ALT = ("Three graphs over 0 <= 1/p <= 1/2 with a logarithmic scale from sqrt 2 to 2 sqrt 2. The norm with complex "
       "scalars is a straight line from 2 sqrt 2 down to sqrt 2. The norm with real scalars is a curve from 2 to "
       "sqrt 2. It lies above its dashed chord and below the line. The values at 1/p = 1/4 are 2, sqrt 3 and 2^(3/4).")


@figure("n13-hip-real-complex", size=(4.0, 2.8), aspect="auto", alt=ALT)
def real_complex(c):
    c.axes(0, 0.5, 0.4, 1.5, xlabel=r"\frac1p", ylabel="", xticks=[0.25, 0.5], xticklabels=[r"\frac14", r"\frac12"],
           yticks=[0.5, 1, 1.5], yticklabels=[r"\sqrt2", "2", r"2\sqrt2"], over=0.05, origin=(0, 0.4), zero="")
    c.segment((0, 1), (0.5, 0.5), color="muted", width=0.9, dash="dashed")
    c.segment((0, 1.5), (0.5, 0.5), color="ink", width=1.2)
    c.curve([(k / 200, math.log2(real_norm(k / 200))) for k in range(101)], color="accent", width=1.4)
    c.segment((0.25, 0.4), (0.25, 1), color="light", width=0.5)
    c.point((0.25, 1), label="2", pos="above right", size="scriptsize", r=1.4)
    c.point((0.25, math.log2(3) / 2), label=r"\sqrt3", pos="above right", color="accent", size="scriptsize", r=1.4,
            gap=1.5)
    c.point((0.25, 0.75), label=r"2^{3/4}", pos="below left", color="muted", size="scriptsize", r=1.4)
    c.text((0.13, 1.33), "complex scalars", pos="right", size="scriptsize")
    c.text((0.02, 1.07), "real scalars", pos="right", color="accent", size="scriptsize")
    c.text((0.1, 0.8), "chord", pos="center", color="muted", size="scriptsize")
