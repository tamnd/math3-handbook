"""D12, Chapter 4, fig:dst-chaining. A hash table of size 8 with chaining.

The keys 37, 52, 18, 91, 64, 23, 75, 40, 11, 86 are inserted in this order into a table of m = 8 slots with the hash
function h(x) = ((3x + 5) mod 101) mod 8, a member of the universal family of thm:dst-universal with p = 101. Each
slot holds the chain of the keys that hash to it, in the order of insertion. The method: the program computes h for
each key, builds the chains, and checks that the load factor is 10/8, that the longest chain has 3 keys and that 1
slot is empty.
"""

from mhb.figlib import FULL, figure, style, tint

P, A, B, M = 101, 3, 5, 8
KEYS = [37, 52, 18, 91, 64, 23, 75, 40, 11, 86]


def h(x):
    return (A * x + B) % P % M


CHAINS = [[] for _ in range(M)]
for k in KEYS:
    CHAINS[h(k)].append(k)
assert max(len(ch) for ch in CHAINS) == 3 and sum(1 for ch in CHAINS if not ch) == 1

ALT = ("A column of eight slots numbered 0 to 7. From each nonempty slot an arrow leads to a row of boxes, the "
       "chain of keys stored there: " + "; ".join(
           f"slot {s}: " + (", ".join(map(str, ch)) if ch else "empty") for s, ch in enumerate(CHAINS)) + ".")

CW, CH, BW = 0.45, 0.28, 0.5


@figure("d12-dst-chaining", size=(FULL * 0.6, 2.6), alt=ALT)
def chaining(c):
    for s, ch in enumerate(CHAINS):
        y = -s * CH
        c.polygon([(0, y), (CW, y), (CW, y - CH), (0, y - CH)], color="ink", width=style.CTRL,
                  fill=tint("accent", 0.88) if ch else "white")
        c.label((-0.05, y - CH / 2), str(s), pos="left", size="scriptsize", color="muted")
        x = CW + 0.35
        prev = (CW / 2, y - CH / 2)
        if ch:
            c.point(prev, r=1.3)
        for k in ch:
            c.arrow(prev, (x, y - CH / 2), color="ink", width=style.CTRL)
            c.polygon([(x, y - 0.03), (x + BW, y - 0.03), (x + BW, y - CH + 0.03), (x, y - CH + 0.03)],
                      color="ink", width=style.CTRL, fill="white")
            c.label((x + BW / 2, y - CH / 2), str(k), pos="center", size="scriptsize")
            prev = (x + BW, y - CH / 2)
            x += BW + 0.3
    c.label((CW / 2, 0.05), r"\text{slot}", pos="above", size="footnotesize")
