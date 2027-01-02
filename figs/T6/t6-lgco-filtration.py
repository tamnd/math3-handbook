"""T6, Chapter 3, fig:lgco-filtration. The groups in the proof of lem:lgco-open-trivial.

The figure is a chain U_L > V = V_N > V_{N+1} > V_{N+2} > ..., with the layer k[G] of each step and the open group
U_L^{(e(N+a))} inside V. The program checks the proof on one example: L = Q_2(i) over K = Q_2, with pi = 2, e = 2,
G = {1, sigma}, the normal basis alpha = 1 + i, sigma(alpha) = 1 - i. Then M = Z_2(1 + i) + Z_2(1 - i) is the ideal
(1 + i)O_L, so 2 O_L lies in M and a = 1, N = 2. Modulo 2^PREC it checks that each V_i = 1 + 2^i M with i >= N is a
group, that V_i/V_{i+1} has 4 = |k[G]| elements, and that V_N contains U_L^{(6)} = 1 + 8 O_L.
"""

from mhb.figlib import FULL, figure
from mhb.figlib import style

PREC = 7
MOD = 2 ** PREC


def mul(x, y):
    (p, q), (r, s) = x, y
    return ((p * r - q * s) % MOD, (p * s + q * r) % MOD)


def in_m(a, b):
    """a + bi lies in M = (1 + i)O_L exactly when a and b have the same parity."""
    return (a - b) % 2 == 0


def v_group(i):
    return {((1 + 2 ** i * a) % MOD, (2 ** i * b) % MOD)
            for a in range(2 ** (PREC - i)) for b in range(2 ** (PREC - i)) if in_m(a, b)}


A, N = 1, 2
assert all(in_m(2 * a, 2 * b) for a in range(4) for b in range(4))   # 2 O_L = pi^a O_L lies in M
for i in range(N, PREC - 2):
    V = v_group(i)
    assert all(mul(x, y) in V for x in V for y in V)
    assert len(V) == 4 * len(v_group(i + 1))
U6 = {((1 + 8 * a) % MOD, (8 * b) % MOD) for a in range(2 ** (PREC - 3)) for b in range(2 ** (PREC - 3))}
assert U6 <= v_group(N)

X = [0.0, 2.0, 4.0, 6.0, 7.6]
NAMES = [r"U_L", r"V_N", r"V_{N+1}", r"V_{N+2}", r"\cdots"]
LAYERS = [r"[U_L : V_N] < \infty", r"k[G]", r"k[G]"]

ALT = ("A row of groups joined by the sign 'contains': U_L, then V_N, then V_{N+1}, then V_{N+2}, then dots. Above "
       "the first step a brace says that the index [U_L : V_N] is finite; above each later step a brace gives the "
       "layer k[G]. Under V_N a second row shows that V_N contains the open group U_L^{(e(N+a))}.")


@figure("t6-lgco-filtration", size=(FULL * 0.9, 1.5), alt=ALT)
def plot(c):
    c.view(-0.6, 8.1, -1.25, 0.95)
    for x, name in zip(X, NAMES):
        c.label((x, 0), name, pos="center", size="small", gap=0)
    for x0, x1 in zip(X, X[1:]):
        c.label(((x0 + x1) / 2, 0), r"\supseteq", pos="center", size="small", gap=0)
    for k, label in enumerate(LAYERS):
        c.brace((X[k] + 0.1, 0.3), (X[k + 1] - 0.1, 0.3), label, color="accent" if k else "muted", size="footnotesize")
    c.label((X[1], -0.42), r"\cup", pos="center", size="small", gap=0)
    c.label((X[1], -0.85), r"U_L^{(e(N+a))}", pos="center", size="small", gap=0)
