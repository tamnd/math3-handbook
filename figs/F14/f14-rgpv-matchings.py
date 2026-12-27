"""F14, Chapter 6, fig:rgpv-matchings. The 14 planar matchings from 4 to 4 with their normal words.

The program lists the normal words, multiplies the generators by following the strands, and checks that the words give
14 different matchings without a closed circle. It checks for each drawing that no two curves come near each other.
"""

import numpy as np

from mhb.figlib import FULL, figure

from _strings14 import down, strand, turn

N = 4
ONE = tuple([N + i for i in range(N)] + list(range(N)))


def gen(i):
    m = list(ONE)
    for p in (i - 1, N + i - 1):
        m[p], m[p + 1] = p + 1, p
    return tuple(m)


def mul(a, b):
    """The matching a∘b with b above a, and the number of circles."""
    out, seen = [None] * (2 * N), set()
    for start in range(2 * N):
        above, p = start < N, start
        while True:
            q = (b if above else a)[p]
            if above and q < N or not above and q >= N:
                out[start] = q
                break
            mid = q - N if above else q
            seen.add(mid)
            above, p = not above, mid if above else mid + N
    circles = 0
    for m in range(N):
        if m not in seen:
            circles += 1
            q = m
            while q not in seen:
                r = a[q]
                seen |= {q, r}
                q = b[r + N] - N
    return tuple(out), circles


def normal(n):
    out = []

    def grow(w, i, j):
        out.append(w)
        for i2 in range(i + 1, n):
            for j2 in range(j + 1, i2 + 1):
                grow(w + (tuple(range(i2, j2 - 1, -1)),), i2, j2)

    grow((), 0, 0)
    return out


WORDS = sorted(normal(N), key=lambda w: (sum(map(len, w)), w))
VALUES = []
for w in WORDS:
    m, total = ONE, 0
    for i in (i for block in w for i in block):
        m, c = mul(m, gen(i))
        total += c
    assert total == 0
    VALUES.append(m)
assert len(WORDS) == 14 == len(set(VALUES))
assert mul(gen(1), gen(1)) == (gen(1), 1)
assert mul(mul(gen(1), gen(2))[0], gen(1)) == (gen(1), 0)

D, HI = 0.4, 1.5                                       # the distance of the points and the height of a picture


def curves(m, x0, y0):
    """The curves of a matching. An arc is deeper if its ends are farther apart."""
    out = []
    for p, q in enumerate(m):
        if p < q:
            if q < N:
                out.append(turn(x0 + D * p, x0 + D * q, y0 + HI, -(0.14 + 0.18 * (q - p))))
            elif p >= N:
                out.append(turn(x0 + D * (p - N), x0 + D * (q - N), y0, 0.14 + 0.18 * (q - p)))
            else:
                out.append(down([(x0 + D * p, y0 + HI), (x0 + D * (q - N), y0)], 60))
    return out


for m in VALUES:                                       # no two curves meet
    cs = [np.array(c) for c in curves(m, 0.0, 0.0)]
    for i, c in enumerate(cs):
        for d in cs[i + 1:]:
            assert np.min(np.hypot(c[:, None, 0] - d[None, :, 0], c[:, None, 1] - d[None, :, 1])) > 0.12, m


def tex(w):
    return "1" if not w else "".join("(" * (len(w) > 1) + "".join(f"e_{i}" for i in b) + ")" * (len(w) > 1) for b in w)


ALT = ("Fourteen small pictures in two rows of seven. Each one has four points above and four points below, joined in "
       "pairs by curves that do not cross, and its word stands under it. The words in the first row are "
       + ", ".join(" ".join(f"e{i}" for b in w for i in b) or "1" for w in WORDS[:7]) + ". The words in the second row are "
       + ", ".join(" ".join(f"e{i}" for b in w for i in b) for w in WORDS[7:]) + ".")


@figure("f14-rgpv-matchings", size=(FULL, 2.9), alt=ALT)
def matchings(a):
    for k, (w, m) in enumerate(zip(WORDS, VALUES)):
        x0, y0 = 2.3 * (k % 7), -2.7 * (k // 7)
        for y in (y0, y0 + HI):
            a.segment((x0 - 0.2, y), (x0 + 3 * D + 0.2, y), color="muted", width=0.5)
        for c in curves(m, x0, y0):
            strand(a, c)
        for i in range(N):
            for y in (y0, y0 + HI):
                a.point((x0 + D * i, y), size=1.6)
        a.label((x0 + 1.5 * D, y0 - 0.12), tex(w), pos="below", size="small")
