"""D12, Chapter 10, fig:str-kmp-shift. KMP after a mismatch: the pattern moves by q - pi(q).

The pattern is p = ababaca and the text is t = ababababacaba. The program runs alg:str-kmp up to its first mismatch
with q > 0: q = 5 letters ababa match at shift 0, and t[5] = b differs from p[5] = c. The prefix function gives
pi(5) = 3, so the pattern moves by q - pi(q) = 2, and the 3 letters aba of the border already match. The program
checks that no shift between 0 and 2 can be an occurrence, and that p occurs in t at shift 4.
"""

from mhb.figlib import FULL, figure, style, tint

P, T = "ababaca", "ababababacaba"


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
q = 0
while P[q] == T[q]:
    q += 1
Q, MIS = q, q
assert Q == 5 and T[MIS] == "b" and P[MIS] == "c" and PI[Q] == 3
SHIFT = Q - PI[Q]
assert all(T[s:s + Q - s] != P[:Q - s] for s in range(1, SHIFT))
assert T[SHIFT:Q] == P[:PI[Q]]
assert [s for s in range(len(T) - len(P) + 1) if T[s:s + len(P)] == P] == [4]

ALT = ("Three rows of letter boxes. The top row is the text ababababacaba. The middle row is the pattern ababaca at "
       "shift 0: its first 5 letters ababa match the text and are shaded, and at position 5 the text letter b "
       "differs from the pattern letter c, marked by a cross. The bottom row is the pattern moved right by "
       "q minus pi of q, that is 5 minus 3 = 2: its first 3 letters aba sit under the last 3 matched letters "
       "and match without a new comparison; the comparison goes on at position 5.")

S = 0.42


def row(c, x0, y, w, fills):
    for i, ch in enumerate(w):
        x = x0 + i * S
        c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], color="muted", width=0.3, fill=fills(i))
        c.label((x + S / 2, y + S / 2), "\\mathtt{" + ch + "}", pos="center", size="footnotesize")


@figure("d12-str-kmp-shift", size=(FULL, 2.2), alt=ALT)
def shift(c):
    row(c, 0, 0, T, lambda i: "white")
    c.text((-0.15, S / 2), "t", pos="left", size="footnotesize")
    for i in range(len(T)):
        c.text((i * S + S / 2, S + 0.02), str(i), pos="above", size="scriptsize", color="muted")
    row(c, 0, -0.7, P, lambda i: tint("accent", 0.7) if i < Q else "white")
    c.text((-0.15, -0.7 + S / 2), "p", pos="left", size="footnotesize")
    xm = MIS * S + S / 2
    c.segment((xm - 0.1, -0.05), (xm + 0.1, -0.25), color="ink", width=style.CTRL)
    c.segment((xm - 0.1, -0.25), (xm + 0.1, -0.05), color="ink", width=style.CTRL)
    row(c, SHIFT * S, -1.4, P, lambda i: tint("accent", 0.45) if i < PI[Q] else "white")
    c.text((-0.15, -1.4 + S / 2), "p", pos="left", size="footnotesize")
    c.arrow((0.1, -0.95), (SHIFT * S + 0.1, -0.95), color="accent", width=1.0)
    xr = len(T) * S + 0.4
    c.text((xr, -0.7 + S / 2), f"q = {Q} letters match", pos="right", size="footnotesize")
    c.text((xr, -1.4 + S / 2), f"shift by q - pi(q) = {Q} - {PI[Q]} = {SHIFT}", pos="right", size="footnotesize")
