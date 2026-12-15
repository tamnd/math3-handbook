"""D11, Chapter 3, fig:mono-stop. A monovariant as a staircase that goes down towards the floor 0.

The method: the program runs the pentagon process of IMO 1986, Problem 3, from 3, 1, -5, 2, 0 (sum 1), acting at
the first negative number, and records the monovariant f after each step. It checks that the process stops after 21
steps, that f falls at every step, by 2|y| at least 2, from 92 to 2, and so that the bound f/2 = 46 on the number of
steps holds.
"""

from mhb.figlib import FULL, figure, tint

START = [3, 1, -5, 2, 0]


def f(x):
    return sum((x[(i + 1) % 5] - x[(i - 1) % 5]) ** 2 for i in range(5))


def run(x):
    out = [tuple(x)]
    while any(v < 0 for v in x):
        i = next(j for j in range(5) if x[j] < 0)
        y = x[i]
        x = list(x)
        x[(i - 1) % 5] += y
        x[i] = -y
        x[(i + 1) % 5] += y
        out.append(tuple(x))
    return out


F = [f(s) for s in run(START)]
assert sum(START) == 1 and len(F) == 22 and F[0] == 92 and F[-1] == 2
assert all(F[t] - F[t + 1] >= 2 for t in range(len(F) - 1))
assert len(F) - 1 <= F[0] // 2

ALT = ("A staircase of 22 steps going down from left to right. The horizontal axis counts the steps of the pentagon "
       "process from 0 to 21, the vertical axis shows the value of f, from 92 at step 0 down to 2 at step 21. A "
       "dashed line at height 0 is labelled floor.")

W, H = 0.18, 1.9


@figure("d11-mono-stop", size=(FULL, 2.2), aspect="auto", alt=ALT)
def stop(c):
    pts = []
    for t, v in enumerate(F):
        y = H * v / F[0]
        pts += [(t * W, y), ((t + 1) * W, y)]
        c.polygon([(t * W, 0), ((t + 1) * W, 0), ((t + 1) * W, y), (t * W, y)], color=tint("accent", 0.6),
                  width=0.2, fill=tint("accent", 0.85))
    c.polyline(pts, color="accent", width=1.0)
    c.segment((0, 0), (len(F) * W + 0.2, 0), color="ink", width=0.5, dash="dashed")
    c.text((len(F) * W + 0.25, 0), "floor 0", pos="right", size="footnotesize")
    c.segment((0, 0), (0, H + 0.1), color="ink", width=0.5)
    for v in (0, 46, 92):
        c.tick((0, H * v / F[0]), direction=(-1, 0))
        c.label((0, H * v / F[0]), str(v), pos="left", size="footnotesize", gap=2)
    for t in (0, 10, 21):
        c.label(((t + 0.5) * W, 0), str(t), pos="below", size="footnotesize", gap=2)
    c.text((len(F) * W / 2, -0.35), "steps", size="footnotesize")
    c.label((0.3, H + 0.1), r"f", pos="right", size="footnotesize")
