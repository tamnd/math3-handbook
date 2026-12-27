"""F14, Chapter 12, fig:dlgn-jordan. The products of the Jordan blocks J_r and J_s for p = 5.

The program finds the block sizes from the ranks of the powers of g⊗g - 1 over the field with 5 elements. It checks
the rule J_2 ⊗ J_k = J_{k-1} + J_{k+1} for k < 5 and that the crossed rows are those of length 5.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

P = 5


def rank(m):
    m, r = m.copy() % P, 0
    for c in range(m.shape[1]):
        q = next((i for i in range(r, len(m)) if m[i, c]), None)
        if q is None:
            continue
        m[[r, q]] = m[[q, r]]
        m[r] = m[r] * pow(int(m[r, c]), -1, P) % P
        for i in range(len(m)):
            if i != r:
                m[i] = (m[i] - m[i, c] * m[r]) % P
        r += 1
    return r


def blocks(r, s):
    g = [np.eye(n, dtype=int) + np.eye(n, k=1, dtype=int) for n in (r, s)]
    n = r * s
    m, power, ranks = np.kron(*g) - np.eye(n, dtype=int), np.eye(n, dtype=int), [n]
    while ranks[-1]:
        power = power @ m % P
        ranks.append(rank(power))
    ranks.append(0)
    return [k for k in range(1, len(ranks) - 1) for _ in range(ranks[k - 1] - 2 * ranks[k] + ranks[k + 1])]


for k in range(1, P):
    assert blocks(2, k) == [j for j in (k - 1, k + 1) if j]
PAIRS = [(2, 2), (2, 3), (2, 4), (3, 3), (3, 4), (4, 4)]
SIZES = {rs: blocks(*rs) for rs in PAIRS}
assert SIZES[3, 3] == [1, 3, 5] and SIZES[3, 4] == [2, 5, 5] and SIZES[4, 4] == [1, 5, 5, 5]

ALT = ("Six products of Jordan blocks for p = 5, each drawn as rows of boxes. J_2 times J_2 has rows of length 1 and 3. "
       "J_2 times J_3 has 2 and 4. J_2 times J_4 has 3 and 5. J_3 times J_3 has 1, 3 and 5. J_3 times J_4 has 2, 5 and 5. "
       "J_4 times J_4 has 1, 5, 5 and 5. All rows of length 5 are grey and crossed by a line.")


@figure("f14-dlgn-jordan", size=(FULL, 1.6), alt=ALT)
def draw(a):
    B, STEP, GAP = 0.2, 0.32, 0.42
    x = 0.0
    for (r, s) in PAIRS:
        rows = SIZES[r, s]
        w = max(max(rows), 3.5) * B
        a.label((x + w / 2, 0.12), f"J_{r} \\otimes J_{s}", pos="above", size="small")
        for i, n in enumerate(rows):
            y = -i * STEP
            dead = n == P
            for j in range(n):
                q = [(x + j * B, y), (x + (j + 1) * B, y), (x + (j + 1) * B, y - B), (x + j * B, y - B)]
                a.polygon(q, fill=tint("muted", 0.75) if dead else tint("accent", 0.7),
                          color="muted" if dead else "accent", width=style.CONSTR)
            if dead:
                a.segment((x - 0.05, y - B / 2), (x + n * B + 0.05, y - B / 2), color="ink", width=1.2)
        x += w + GAP
