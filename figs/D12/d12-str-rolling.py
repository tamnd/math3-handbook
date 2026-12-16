"""D12, Chapter 10, fig:str-rolling. Rolling fingerprints of the windows of length 3 in the digits 2718281828.

Each window of three digits is read as a decimal number and reduced modulo 11, as in def:str-fingerprint with base
10. The program computes the fingerprints both directly and by the rolling rule h' = (10 (h - 100 d) + e) mod 11 of
alg:str-rabin-karp, and checks that they agree. The pattern 828 has fingerprint 3. Three windows share it: two are
true occurrences (accent colour) and one, the window 718, is a false match (dashed).
"""

from mhb.figlib import FULL, figure, style, tint

T, P, Q, B = "2718281828", "828", 11, 10
M = len(P)
WIN = [int(T[s:s + M]) for s in range(len(T) - M + 1)]
DIRECT = [w % Q for w in WIN]
ROLL, h = [], int(T[:M]) % Q
for s in range(len(WIN)):
    ROLL.append(h)
    if s + M < len(T):
        h = (B * (h - int(T[s]) * B ** (M - 1)) + int(T[s + M])) % Q
assert ROLL == DIRECT
HP = int(P) % Q
HITS = [s for s in range(len(WIN)) if DIRECT[s] == HP]
TRUE = [s for s in HITS if T[s:s + M] == P]
FALSE = [s for s in HITS if s not in TRUE]
assert HP == 3 and TRUE == [3, 7] and FALSE == [1]

ALT = ("The ten digits 2 7 1 8 2 8 1 8 2 8 in a row of boxes, numbered 0 to 9. Two rows under them give, below each "
       "shift s from 0 to 7, the window of three digits that starts there and its fingerprint modulo 11: " +
       ", ".join(f"{w} gives {d}" for w, d in zip(WIN, DIRECT)) + ". The pattern 828 has fingerprint 3. Bars above "
       "the digits mark the three windows with fingerprint 3: the windows at shifts 3 and 7 are true matches in "
       "the accent colour, and the window 718 at shift 1 is a false match, drawn dashed.")

S = 0.62


def box(c, x, y, txt, fill="white", color="muted", dash="solid"):
    c.polygon([(x, y), (x + S, y), (x + S, y + 0.4), (x, y + 0.4)], color=color, width=0.3 if color == "muted" else
              0.9, fill=fill, dash=dash)
    c.label((x + S / 2, y + 0.2), txt, pos="center", size="footnotesize")


@figure("d12-str-rolling", size=(FULL, 2.3), alt=ALT)
def rolling(c):
    for i, d in enumerate(T):
        box(c, i * S, 0, d)
        c.text((i * S + S / 2, -0.02), str(i), pos="below", size="scriptsize", color="muted")
    for s, (w, d) in enumerate(zip(WIN, DIRECT)):
        if s in TRUE:
            kw = dict(fill=tint("accent", 0.6), color="accent")
        elif s in FALSE:
            kw = dict(color="ink", dash="dashed")
        else:
            kw = {}
        box(c, s * S, -0.85, str(w), **kw)
        box(c, s * S, -1.3, str(d), **kw)
    for lvl, s in enumerate(HITS):
        y = 0.55 + 0.18 * (lvl % 2)
        col, dash = ("accent", "solid") if s in TRUE else ("ink", "dashed")
        c.segment((s * S + 0.05, y), ((s + M) * S - 0.05, y), color=col, width=1.0, dash=dash)
    xl = -0.15
    c.text((xl, 0.2), "t", pos="left", size="footnotesize")
    c.text((xl, -0.65), "window", pos="left", size="footnotesize")
    c.text((xl, -1.1), "mod 11", pos="left", size="footnotesize")
    xr = len(T) * S + 0.4
    c.text((xr, 0.2), "pattern 828, fingerprint 3", pos="right", size="footnotesize")
    c.text((xr, -0.65), "true match: shifts 3, 7", pos="right", size="footnotesize", color="accent")
    c.text((xr, -1.1), "false match: shift 1", pos="right", size="footnotesize")
