"""F13, Chapter 5, fig:ptot-classes. Classes of total functions, and on the edge of each a function that is outside of it.
"""

from mhb.figlib import FULL, figure, tint

# the name, the function on the edge and the right end of the region
CLASSES = [("primitive recursive", r"F_\omega", 3.7), (r"time bound below $\omega^\omega$", r"F_{\omega^\omega}", 6.8),
           (r"provably total in $\mathsf{PA}$", r"F_{\varepsilon_0}", 9.9), ("total and computable", None, 13.1)]
assert [x for *_, x in CLASSES] == sorted(x for *_, x in CLASSES)

HI = 2.0
ALT = ("Four rounded regions, one inside the other, with their left ends close together. From the inside to the outside: "
       "primitive recursive; time bound below omega to the omega; provably total in PA; total and computable. On the right "
       "edge of the first region stands a point with the name F omega, on the edge of the second one F omega to the omega, "
       "and on the edge of the third one F epsilon 0. The edge of the outer region has no point.")


@figure("f13-ptot-classes", size=(FULL, HI), alt=ALT)
def classes(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    n = len(CLASSES)
    for i, (name, f, right) in reversed(list(enumerate(CLASSES))):
        k = n - 1 - i
        x0, y0, y1 = 0.1 + 0.12 * k, 0.08 + 0.42 * k, H - 0.08 - 0.72 * k
        c.rounded_rect(x0, y0, right, y1, 0.2, color="accent" if i == 2 else "muted", width=1.0 if i == 2 else 0.6,
                       fill=tint("accent", 0.8 + 0.05 * k) if i < 3 else "white")
        c.text((right - 0.2, y1 - 0.33), name, pos="left", size="footnotesize", gap=0)
        if f:
            y = 1.7
            assert y0 < y < y1 - 0.6
            c.point((right, y), r=2.2)
            c.label((right + 0.15, y), f, pos="right", size="small", gap=0)
