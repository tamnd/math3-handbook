"""D12, Chapter 10, fig:str-suffix-array. The sorted suffixes of banana with the suffix array and the lcp array.

The program sorts the suffixes of s = banana, so that sa = 5, 3, 1, 0, 4, 2 (def:str-suffix-array), and computes
lcp[i], the length of the longest common prefix of the suffixes at sa[i - 1] and sa[i] (def:str-lcp), with lcp[0] = 0.
It checks lcp = 0, 1, 3, 0, 0, 2 both directly and with the method of alg:str-kasai, and checks that banana has
21 - 6 = 15 distinct nonempty substrings (prop:str-distinct-substrings). The common prefix of each suffix with the one
above it is shaded.
"""

from mhb.figlib import FULL, figure, style, tint

S = "banana"
N = len(S)
SA = sorted(range(N), key=lambda i: S[i:])


def common(a, b):
    k = 0
    while k < min(len(a), len(b)) and a[k] == b[k]:
        k += 1
    return k


LCP = [0] + [common(S[SA[i - 1]:], S[SA[i]:]) for i in range(1, N)]
rank = {p: i for i, p in enumerate(SA)}
kas, h = [0] * N, 0
for i in range(N):
    if rank[i] == 0:
        h = 0
        continue
    j = SA[rank[i] - 1]
    while i + h < N and j + h < N and S[i + h] == S[j + h]:
        h += 1
    kas[rank[i]] = h
    h = max(h - 1, 0)
assert SA == [5, 3, 1, 0, 4, 2] and LCP == [0, 1, 3, 0, 0, 2] and kas == LCP
assert len({S[i:j] for i in range(N) for j in range(i + 1, N + 1)}) == N * (N + 1) // 2 - sum(LCP) == 15

ALT = ("A table with six rows and the columns i, sa[i], lcp[i] and the suffix. The rows read: " +
       "; ".join(f"{i}, {SA[i]}, {LCP[i]}, {S[SA[i]:]}" for i in range(N)) +
       ". In each row the first lcp[i] letters of the suffix are shaded: they are shared with the suffix above.")

W = 0.36
H = 0.36


@figure("d12-str-suffix-array", size=(FULL, 2.8), alt=ALT)
def suffix_array(c):
    cols = [0, 0.7, 1.5]
    for x, head in zip(cols, ["i", "sa[i]", "lcp[i]"]):
        c.label((x, 0.1), head, pos="above", size="footnotesize")
    c.text((2.3, 0.1), "suffix", pos="above right", size="footnotesize")
    for i in range(N):
        y = -i * (H + 0.08)
        c.label((cols[0], y - H / 2), str(i), pos="center", size="footnotesize", color="muted")
        c.label((cols[1], y - H / 2), str(SA[i]), pos="center", size="footnotesize")
        c.label((cols[2], y - H / 2), str(LCP[i]), pos="center", size="footnotesize",
                color="accent" if LCP[i] else "ink")
        for k, ch in enumerate(S[SA[i]:]):
            x = 2.3 + k * W
            fill = tint("accent", 0.6) if k < LCP[i] else "white"
            c.polygon([(x, y), (x + W, y), (x + W, y - H), (x, y - H)], color="muted", width=0.3, fill=fill)
            c.label((x + W / 2, y - H / 2), "\\mathtt{" + ch + "}", pos="center", size="footnotesize")
    c.text((5.2, -0.6), "s = banana", pos="right", size="footnotesize")
    c.text((5.2, -1.1), f"sum of lcp = {sum(LCP)}", pos="right", size="footnotesize")
    c.text((5.2, -1.6), f"distinct substrings: 21 - {sum(LCP)} = 15", pos="right", size="footnotesize")
