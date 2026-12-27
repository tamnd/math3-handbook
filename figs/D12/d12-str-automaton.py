"""D12, Chapter 10, fig:str-automaton. The matching states of ababaca with the links of the prefix function.

States 0 to 7 count the letters of p = ababaca matched so far. A solid arrow from q to q + 1 is labelled by p[q], the
letter that extends the match. A dashed arc from q back to pi(q) is the link that alg:str-kmp follows on a mismatch.
The program computes pi with alg:str-prefix-function and checks it against the brute force definition: the values
for q = 1, ..., 7 are 0, 0, 1, 2, 3, 0, 1.
"""

from mhb.figlib import FULL, figure, style, tint

P = "ababaca"
M = len(P)


def prefix(p):
    pi, k = [0] * (len(p) + 1), 0
    for q in range(2, len(p) + 1):
        while k > 0 and p[k] != p[q - 1]:
            k = pi[k]
        if p[k] == p[q - 1]:
            k += 1
        pi[q] = k
    return pi


PI = prefix(P)
for q in range(1, M + 1):
    w = P[:q]
    assert PI[q] == max(k for k in range(q) if w[:k] == w[q - k:])
assert PI[1:] == [0, 0, 1, 2, 3, 0, 1]

ALT = ("Eight circles in a row, the states 0 to 7. Solid arrows go from each state q to q plus 1 and are labelled "
       "by the letters a, b, a, b, a, c, a of the pattern, written above the arrows. Dashed arcs go back from each "
       "state q to pi of q: " + ", ".join(f"{q} to {PI[q]}" for q in range(1, M - 1))
       + f" and {M - 1} to {PI[M - 1]} below the row, and {M} to {PI[M]} above it. State 7 is drawn in the accent "
       "colour: there the whole pattern has matched.")

D = 1.0
R = 0.2


@figure("d12-str-automaton", size=(FULL, 2.3), alt=ALT)
def automaton(c):
    for q in range(M):
        c.arrow((q * D + R, 0), ((q + 1) * D - R, 0), color="ink", width=style.CTRL)
        c.label(((q + 0.5) * D, 0.02), "\\mathtt{" + P[q] + "}", pos="above", size="footnotesize")
    for q in range(1, M + 1):
        k = PI[q]
        x0, x1 = q * D, k * D
        up = 1 if q == M else -1     # the long link of the last state goes above the row
        depth = 0.75 if q == M else 0.25 + 0.14 * (q - k)
        c.path([(x0 - 0.05, up * R), ((x0 + x1) / 2, up * (R + depth)), (x1 + 0.05, up * R)], color="muted",
               width=style.CTRL, dash="dashed", arrow="->", smooth=True)
    for q in range(M + 1):
        hot = q == M
        c.circle((q * D, 0), R, color="accent" if hot else "ink", width=style.CTRL,
                 fill=tint("accent", 0.7) if hot else "white")
        c.label((q * D, 0), str(q), pos="center", size="footnotesize")
    c.text((M * D + 0.4, -0.6), "dashed: q to pi(q)", pos="right", size="footnotesize", color="muted")
