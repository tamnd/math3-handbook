"""D12, Chapter 10, fig:str-fine-wilf. The graph behind the theorem of Fine and Wilf for the periods 5 and 3.

For a length n, join positions i and i + 3, and i and i + 5, inside 0, ..., n - 1. A word of length n has periods 3
and 5 exactly when it is constant on each component of this graph. The program finds the components: for n = 6 =
p + q - gcd(p, q) - 1 there are two, {1, 4} and {0, 2, 3, 5}, so abaaba has periods 3 and 5 but not period 1. For
n = 7 = p + q - gcd(p, q) the graph is connected, so a word of length 7 with periods 3 and 5 has period 1, as
thm:str-fine-wilf states. The program also checks these two facts by brute force over all words on {a, b}.
"""

from itertools import product
from math import gcd

from mhb.figlib import FULL, figure, style, tint

P, Q = 5, 3


def components(n):
    parent = list(range(n))

    def find(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for d in (P, Q):
        for i in range(n - d):
            parent[find(i)] = find(i + d)
    groups = {}
    for i in range(n):
        groups.setdefault(find(i), []).append(i)
    return sorted(groups.values(), key=len)


def has_period(w, r):
    return all(w[i] == w[i + r] for i in range(len(w) - r))


N6, N7 = P + Q - gcd(P, Q) - 1, P + Q - gcd(P, Q)
assert components(N6) == [[1, 4], [0, 2, 3, 5]] and len(components(N7)) == 1
W = "abaaba"
assert has_period(W, P) and has_period(W, Q) and not has_period(W, 1)
for w in product("ab", repeat=N7):
    if has_period(w, P) and has_period(w, Q):
        assert has_period(w, 1)

ALT = ("Two panels. Left: six positions 0 to 5 labelled by the letters of abaaba. Solid arcs join positions that "
       "differ by 3, dashed arcs join positions that differ by 5. The positions 1 and 4, holding b, form one "
       "component in the accent colour; the other four hold a. Right: seven positions 0 to 6 with the same arcs; "
       "the arc from 1 to 6 joins the two parts, so the graph is connected and all letters must be equal.")

D = 0.55


def panel(c, n, word):
    comps = components(n)
    hot = set(comps[0]) if len(comps) > 1 else set()
    for d, dash, up in ((Q, "solid", 1), (P, "dashed", -1)):
        for i in range(n - d):
            a, b = (i * D, 0), ((i + d) * D, 0)
            h = up * (0.22 + 0.06 * d)
            c.path([(a[0], up * 0.16), ((a[0] + b[0]) / 2, h + up * 0.1), (b[0], up * 0.16)],
                   color="accent" if i in hot else "muted", width=style.CTRL, dash=dash, smooth=True)
    for i in range(n):
        c.circle((i * D, 0), 0.16, color="accent" if i in hot else "ink", width=style.CTRL,
                 fill=tint("accent", 0.7) if i in hot else "white")
        c.label((i * D, 0), "\\mathtt{" + word[i] + "}", pos="center", size="footnotesize")
        c.text((i * D, -0.95), str(i), pos="center", size="scriptsize", color="muted")
    c.text(((n - 1) * D / 2, -1.25), f"n = {n}", pos="below", size="footnotesize")


@figure("d12-str-fine-wilf", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.15), share=True, alt=ALT)
def fine_wilf(a, b):
    panel(a, N6, W)
    panel(b, N7, "a" * N7)
