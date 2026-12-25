"""A9, Chapter 2, fig:sltw-clebsch-gordan. The grid of V(3) tensor V(2) cut into hooks."""

from mhb.figlib import FULL, figure, tint

M, N = 3, 2
W = {(i, j): (M - 2 * i) + (N - 2 * j) for i in range(M + 1) for j in range(N + 1)}
HOOKS = []                      # hook s: along row s to column N - s, then down that column
for s in range(N + 1):
    HOOKS.append([(s, j) for j in range(N - s + 1)] + [(i, N - s) for i in range(s + 1, M + 1)])
assert sorted(p for h in HOOKS for p in h) == sorted(W)
for s, h in enumerate(HOOKS):
    k = M + N - 2 * s
    assert [W[p] for p in h] == list(range(k, -k - 1, -2))

S = 0.62
X0, DX = 3.0, 0.52               # the strings on the right
FILL = [tint("accent", 0.55), tint("accent", 0.82), None]
ALT = ("The grid of weights of V(3) tensor V(2) with three hooks, the outer one dark, the middle one light and the "
       "inner one white. The outer hook 5, 3, 1, -1, -3, -5 is V(5), the middle hook 3, 1, -1, -3 is V(3), and the "
       "inner hook 1, -1 is V(1). On the right each hook is laid out as a string of dots over its weights.")


@figure("a9-sltw-clebsch-gordan", size=(FULL, 2.0), alt=ALT)
def hooks(c):
    for s, h in enumerate(HOOKS):
        for i, j in h:
            x, y = j * S, -i * S
            c.polygon([(x - S / 2, y - S / 2), (x + S / 2, y - S / 2), (x + S / 2, y + S / 2), (x - S / 2, y + S / 2)],
                      fill=FILL[s], color="muted", width=0.4)
            c.label((x, y), str(W[i, j]), pos="center", size="footnotesize")
        k, y = M + N - 2 * s, -s * S
        at = [X0 + (W[p] + M + N) / 2 * DX for p in h]
        c.segment((min(at), y), (max(at), y), color="accent", width=0.8)
        for x in at:
            c.point((x, y), color="ink", r=2.6)
        c.label((X0 + 5 * DX + 0.6, y), f"V({k})", pos="center", size="footnotesize")
    base = -M * S
    c.segment((X0 - 0.35, base), (X0 + 5 * DX + 0.35, base), color="muted", width=0.5)
    for k, w in enumerate(range(-M - N, M + N + 1, 2)):
        c.label((X0 + k * DX, base - 0.24), str(w), pos="center", size="footnotesize")
