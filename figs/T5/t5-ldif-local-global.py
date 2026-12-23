"""T5, Chapter 8, fig:ldif-local-global. The completions of Q(cbrt 10) over 2, 3, 5 and 7."""

from mhb.figlib import FULL, figure

PLACES = {2: [(3, 1, 2)], 3: [(1, 1, 0), (2, 1, 1)], 5: [(3, 1, 2)], 7: [(1, 3, 0)]}

product = 1
for p, places in PLACES.items():
    assert sum(e * f for e, f, _ in places) == 3
    assert all(d == e - 1 for e, _, d in places)
    product *= p ** sum(f * d for _, f, d in places)
assert product == 300
assert pow(10, 1, 9) == 1 and all(pow(x, 3, 7) != 10 % 7 for x in range(7))

ALT = ("Four rows of boxes. Over 2 and over 5 there is one box with e = 3, f = 1, d = 2. Over 3 there is a small box "
       "with e = f = 1, d = 0 and a wider box with e = 2, f = 1, d = 1. Over 7 there is one box with e = 1, f = 3, "
       "d = 0. On the right are the factors 2^2, 3, 5^2 and 1.")


@figure("t5-ldif-local-global", size=(FULL, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.0, 8.6, -0.25, 4.25)
    for k, (p, places) in enumerate(PLACES.items()):
        y = 3.3 - 1.05 * k
        c.label((-0.35, y + 0.4), str(p), pos="left", size="normalsize", gap=0)
        x = 0.0
        for e, f, d in places:
            w = 2.3 * e * f
            box = [(x, y), (x + w - 0.1, y), (x + w - 0.1, y + 0.82), (x, y + 0.82)]
            c.region(box, color="accent" if d else "muted", edge="accent" if d else "muted", width=0.9)
            c.label((x + w / 2 - 0.05, y + 0.41), rf"{e},\ {f},\ {d}", pos="center", size="footnotesize", gap=0)
            x += w
        s = sum(f * d for _, f, d in places)
        c.label((7.45, y + 0.41), "1" if s == 0 else (str(p) if s == 1 else f"{p}^{s}"), pos="center",
                size="normalsize", gap=0)
