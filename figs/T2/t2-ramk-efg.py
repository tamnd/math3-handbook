"""T2, Chapter 4, fig:ramk-efg. The primes over 5, 7 and 31 in Q(2^(1/3)) as three trees with residue degrees.

The program counts the roots of x^3 - 2 modulo p. None gives one prime with f = 3, one gives f = 1, 2, three give
f = 1, 1, 1. It checks that p does not divide the discriminant -108 and that the residue degrees add to 3.
"""

from mhb.figlib import FULL, figure

DEGREES = {}
for p in (5, 7, 31):
    roots = [x for x in range(p) if (x ** 3 - 2) % p == 0]
    assert 108 % p and len(roots) in (0, 1, 3)
    DEGREES[p] = {0: [3], 1: [1, 2], 3: [1, 1, 1]}[len(roots)]
assert DEGREES == {5: [1, 2], 7: [3], 31: [1, 1, 1]}
assert all(sum(f) == 3 for f in DEGREES.values())
NAMES = {5: [r"\mathfrak{p}", r"\mathfrak{q}"], 7: ["(7)"],
         31: [r"\mathfrak{p}_1", r"\mathfrak{p}_2", r"\mathfrak{p}_3"]}
SUMS = {5: "1 + 2 = 3", 7: "3", 31: "1 + 1 + 1 = 3"}

ALT = ("Three trees. The point 5 has two branches marked f = 1 and f = 2. The point 7 has one branch marked f = 3. The "
       "point 31 has three branches, each marked f = 1.")


@figure("t2-ramk-efg", size=(FULL, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.1, 10.0, -1.15, 2.0)
    c.label((-1.3, 1.5), r"\mathbb{Q}(\sqrt[3]{2})", pos="center", size="footnotesize")
    c.label((-1.3, 0), r"\mathbb{Q}", pos="center", size="footnotesize")
    c.segment((-1.3, 0.25), (-1.3, 1.2), color="muted", width=0.5)
    for (p, fs), x0 in zip(DEGREES.items(), (1.2, 4.3, 7.8)):
        n = len(fs)
        for k, (f, name) in enumerate(zip(fs, NAMES[p])):
            x = x0 + (k - (n - 1) / 2) * 1.5
            c.segment((x0, 0), (x, 1.5), color="accent", width=1.0)
            c.point((x, 1.5), name, pos="above", color="accent", r=2.2, size="footnotesize")
            t = 0.55 if x == x0 else 0.5
            side = "left" if x < x0 else "right"
            c.label((x0 + t * (x - x0), 1.5 * (0.8 if n == 3 and x == x0 else t)), f"f = {f}", pos=side, size="scriptsize", gap=3.0)
        c.point((x0, 0), str(p), pos="below", color="accent", r=2.2)
        c.label((x0, -0.62), SUMS[p], pos="below", size="footnotesize")
