"""D12, Chapter 10, fig:str-doubling. The ranks of the suffixes of banana in the rounds of prefix doubling.

Round 0 ranks each suffix of s = banana by its first letter. A round with length k sorts the pairs (rank of s[i:],
rank of s[i+k:]), with 0 for an empty second half, and gives equal pairs equal ranks; the new rank orders the first
2k letters (thm:str-prefix-doubling). The program runs the rounds, checks after each round that the ranks order the
prefixes of length 1, 2 and 4 of the suffixes, and checks that the ranks are all distinct after the round k = 2, so
that two rounds suffice for n = 6.
"""

from mhb.figlib import FULL, figure, style, tint

S = "banana"
N = len(S)


def dense(keys):
    order = sorted(set(keys))
    return [order.index(x) + 1 for x in keys]


ROUNDS = [(1, dense([S[i] for i in range(N)]))]
k = 1
while len(set(ROUNDS[-1][1])) < N:
    r = ROUNDS[-1][1]
    pairs = [(r[i], r[i + k] if i + k < N else 0) for i in range(N)]
    ROUNDS.append((2 * k, dense(pairs)))
    k *= 2
for length, r in ROUNDS:
    assert r == dense([S[i:i + length] for i in range(N)])
assert [L for L, _ in ROUNDS] == [1, 2, 4] and sorted(ROUNDS[-1][1]) == list(range(1, N + 1))

ALT = ("A table with a row for each suffix of banana, from position 0 to 5, and three column groups for the "
       "prefix lengths 1, 2 and 4. Each cell shows the prefix of that length and its rank. " +
       " ".join(f"Length {L}: ranks " + ", ".join(map(str, r)) + "." for L, r in ROUNDS) +
       " In the last group all six ranks differ, which is drawn in the accent colour.")

H = 0.36


@figure("d12-str-doubling", size=(FULL, 2.8), alt=ALT)
def doubling(c):
    c.label((0, 0.1), "i", pos="above", size="footnotesize")
    for g, (L, r) in enumerate(ROUNDS):
        x0 = 0.6 + g * 2.3
        last = g == len(ROUNDS) - 1
        c.text((x0 + 0.8, 0.1), f"first {L} letter" + ("s" if L > 1 else ""), pos="above", size="footnotesize")
        for i in range(N):
            y = -i * (H + 0.08) - H / 2
            c.label((x0 + 0.5, y), "\\mathtt{" + S[i:i + L] + "}", pos="center", size="footnotesize")
            col = "accent" if last else "ink"
            c.circle((x0 + 1.55, y), 0.15, color=col, width=style.CTRL,
                     fill=tint("accent", 0.75) if last else "white")
            c.label((x0 + 1.55, y), str(r[i]), pos="center", size="scriptsize")
    for i in range(N):
        c.label((0, -i * (H + 0.08) - H / 2), str(i), pos="center", size="footnotesize", color="muted")
