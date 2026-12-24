"""N12, Chapter 12, fig:scat-poles. The paths of the first three resonance poles of two point barriers.

The poles of eq:scat-two-barriers with d = 1 are the zeros of F(k) = (2ik - alpha)^2 - alpha^2 e^{2ik}. For each
n = 1, 2, 3 Newton's method starts at alpha = 60 from the expansion n pi/(1 + 2/alpha) - 2i n^2 pi^2/alpha^2 of
ex:scat-two-barriers and follows the zero as alpha falls to 3 in 2000 steps of equal size in log alpha. The curves are
the paths in the k-plane, with dots at alpha = 5, 10, 20, 40. The program checks |F| < 1e-10 at each point, the values
k_1, k_2, k_3 of ex:scat-two-barriers at alpha = 20 to four digits, that each path stays in the lower half plane,
and that Im k grows (towards 0) with alpha along each path.
"""

import numpy as np

from mhb.figlib import FULL, figure


def f(k, al):
    return (2j * k - al) ** 2 - al ** 2 * np.exp(2j * k)


def df(k, al):
    return 4j * (2j * k - al) - 2j * al ** 2 * np.exp(2j * k)


def newton(k, al):
    for _ in range(50):
        step = f(k, al) / df(k, al)
        k = k - step
        if abs(step) < 1e-14:
            break
    assert abs(f(k, al)) < 1e-10 * max(1.0, al ** 2), (k, al)
    return k


ALS = np.exp(np.linspace(np.log(60), np.log(3), 2001))
MARK = (5.0, 10.0, 20.0, 40.0)
PATHS, DOTS = {}, {}
for n in (1, 2, 3):
    k = n * np.pi / (1 + 2 / 60) - 2j * n ** 2 * np.pi ** 2 / 60 ** 2
    path = []
    for al in ALS:
        k = newton(k, al)
        path.append(k)
    for m in MARK:
        DOTS[(n, m)] = newton(path[int(np.argmin(np.abs(ALS - m)))], m)
    path = np.array(path)
    assert (path.imag < 0).all()
    assert (np.diff(path.imag) < 0).all()      # alpha falls along the path, so Im k falls
    PATHS[n] = path
EXPECT = {1: 2.8619 - 0.0360j, 2: 5.7552 - 0.1330j, 3: 8.6956 - 0.2664j}
for n, k in EXPECT.items():
    assert abs(DOTS[(n, 20.0)] - k) < 6e-5, (n, DOTS[(n, 20.0)])
LOW = min(float(p.imag.min()) for p in PATHS.values())

ALT = ("The lower half of the k-plane, Re k from 0 to 10 and Im k from -2 to 0, with the real axis dashed and "
       "marked at pi, 2 pi and 3 pi. Three curves, one for each pole, start at the lower left at heights about "
       "%.1f, %.1f and %.1f and rise to the right towards the real axis as alpha grows to 60, ending a little to "
       "the left of and below pi, 2 pi and 3 pi. Four dots on each curve mark alpha = 5, 10, 20 and 40."
       % tuple(float(PATHS[n].imag.min()) for n in (1, 2, 3)))


@figure("n12-scat-poles", size=(FULL, 2.4), aspect="auto", alt=ALT)
def poles(a):
    y0 = float(np.floor(LOW * 2)) / 2 - 0.2
    a.axes(0, 10, y0, 0.3, xlabel="\\operatorname{Re} k", ylabel="\\operatorname{Im} k", xticks=[2, 4, 6, 8, 10],
           yticks=np.arange(0, y0, -0.5).tolist(), origin=(0, y0), zero="", over=0.2)
    a.path([(0, 0), (10, 0)], color="muted", dash="dashed")
    for n, col in ((1, "series1"), (2, "series2"), (3, "series3")):
        p = PATHS[n]
        a.curve([(float(z.real), float(z.imag)) for z in p], color=col)
        for m in MARK:
            z = DOTS[(n, m)]
            a.point((float(z.real), float(z.imag)), color=col, r=1.3)
        a.tick((n * np.pi, 0), (0, 1))
        a.label((n * np.pi, 0), f"{n}\\pi" if n > 1 else "\\pi", pos="above", size="scriptsize")
