"""T5, Chapter 9, fig:lwit-growth. The number of terms of S_n for p = 2 and p = 3 on a logarithmic scale.

The small polynomials are computed here. The two large ones (p = 2, n = 4 and n = 5) come from examples/T5/witt,
where TestGrowth computes n = 4; n = 5 was computed with the same program.
"""

from math import log10

from mhb.figlib import FULL, figure

TERMS = {2: [2, 3, 8, 40, 454, 12576], 3: [2, 4, 24, 640]}


def mul(f, g):
    r = {}
    for m, a in f.items():
        for n, b in g.items():
            k = tuple(x + y for x, y in zip(m, n))
            r[k] = r.get(k, 0) + a * b
    return {k: a for k, a in r.items() if a}


def power(f, e):
    r = None
    while e:
        if e & 1:
            r = f if r is None else mul(r, f)
        e >>= 1
        if e:
            f = mul(f, f)
    return r


def terms(p, size):
    """The number of terms of S_0, ..., S_(size-1)."""
    s = []
    for n in range(size):
        r = {}
        for i in range(n + 1):
            for j in (i, size + i):
                k = [0] * (2 * size)
                k[j] = p ** (n - i)
                r[tuple(k)] = p ** i
        for i, f in enumerate(s):
            for k, a in power(f, p ** (n - i)).items():
                r[k] = r.get(k, 0) - p ** i * a
        assert all(a % p ** n == 0 for a in r.values())
        s.append({k: a // p ** n for k, a in r.items() if a})
    return [len(f) for f in s]


assert terms(2, 4) == TERMS[2][:4] and terms(3, 3) == TERMS[3][:3]

ALT = "A graph with n from 0 to 5 and a logarithmic scale for the number of terms. " + " ".join(
    f"For p = {p} the points are {', '.join(map(str, v))}." for p, v in TERMS.items())


@figure("t5-lwit-growth", size=(0.8 * FULL, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.75, 5.75, -0.65, 4.55)
    c.segment((0, 0), (5.4, 0), color="ink", width=0.9)
    c.segment((0, 0), (0, 4.35), color="ink", width=0.9)
    for k in range(5):
        if k:
            c.segment((0, k), (5.4, k), color="light", width=0.6)
        c.label((-0.08, k), "1" if k == 0 else "10" if k == 1 else f"10^{k}", pos="left", size="scriptsize")
    for n in range(6):
        c.segment((n, 0), (n, -0.08), color="ink", width=0.8)
        c.label((n, -0.1), str(n), pos="below", size="scriptsize")
    c.label((5.5, 0), "n", pos="right", size="footnotesize")
    for p, color in ((2, "accent"), (3, "ink")):
        q = [(n, log10(t)) for n, t in enumerate(TERMS[p])]
        for a, b in zip(q, q[1:]):
            c.segment(a, b, color=color, width=1.2)
        for (x, y), t in zip(q, TERMS[p]):
            c.point((x, y), color=color, r=2.4)
            if x:
                side = ("right", 0.12, -0.12) if p == 2 else ("left", -0.1, 0.14)
                if (p, x) == (2, 5):
                    side = ("left", -0.14, 0.1)
                c.label((x + side[1], y + side[2]), str(t), pos=side[0], size="scriptsize", color=color)
    c.label((4.55, log10(454) + 0.75), "p = 2", pos="right", size="footnotesize", color="accent")
    c.label((3.08, log10(640) + 0.2), "p = 3", pos="above", size="footnotesize", color="ink")
