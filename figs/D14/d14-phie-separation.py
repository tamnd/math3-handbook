"""D14, Chapter 4, fig:phie-separation. The first three stages of the construction of the oracle B.

The program runs the stages of the example with three small machines, and checks at the end that each machine gives
its wrong answer also with the final B.
"""

import math

from mhb.figlib import FULL, figure, tint


def word(k, n):
    return format(k, f"0{n}b")


def first(count, good):
    """A machine that asks the first count(n) words of length n and accepts if good(number of yes answers)."""
    return lambda n, ask: good(sum(ask(word(k, n)) for k in range(count(n))))


MACHINES = [(first(lambda n: 1, lambda y: y > 0), lambda n: 2 * n),
            (first(lambda n: n, lambda y: y > 0), lambda n: 2 * n * n),
            (first(lambda n: 2 * n, lambda y: y % 2 == 0), lambda n: 4 * n * n)]
B, NS, BOUNDS, ADDED, low = set(), [], [], [], 0
for run, bound in MACHINES:
    n = low + 1
    while bound(n) >= 2 ** n:
        n += 1
    asked = set()

    def ask(w):
        asked.add(w)
        return w in B

    new = None
    if not run(n, ask):
        new = next(word(k, n) for k in range(2 ** n) if word(k, n) not in asked)
        B.add(new)
    NS.append(n)
    BOUNDS.append(bound(n))
    ADDED.append(new)
    low = max(n, bound(n))
assert NS == [3, 7, 99] and BOUNDS == [6, 98, 39204] and ADDED == ["001", "0000111", None]
for (run, _), n in zip(MACHINES, NS):   # the final B: each machine is wrong about "B has a word of length n"
    assert run(n, lambda w: w in B) != any(len(w) == n for w in B)

ALT = ("Three rows for the stages 1, 2 and 3 above a logarithmic axis of lengths from 1 to 100000. Each row names "
       "its stage and the length n i, and has a shaded bar from the length n i to the bound p i of n i: from 3 to 6, "
       "from 7 to 98 and from 99 to 39204. Filled dots at the left ends of the first two bars stand for the words "
       "001 and 0000111. The third bar starts with an empty dot and the text no word is added. A thin dashed line "
       "goes down from the start of each bar to the axis.")


@figure("d14-phie-separation", size=(FULL, 2.6), alt=ALT)
def separation(c):
    def x(length):
        return 1.8 * math.log10(length)

    c.arrow((-0.1, 0.0), (9.45, 0.0), width=0.9)
    for e in range(6):
        c.segment((x(10 ** e), -0.08), (x(10 ** e), 0.08), width=0.8)
        c.label((x(10 ** e), -0.12), ("1", "10")[e] if e < 2 else f"10^{e}", pos="below", size="footnotesize")
    c.text((9.4, 0.12), "length", pos="above", size="footnotesize")
    for i, (n, b, w) in enumerate(zip(NS, BOUNDS, ADDED)):
        y = 3.2 - 1.1 * i
        c.segment((x(n), y), (x(n), 0.0), color="muted", width=0.5, dash="dashed")
        c.polygon([(x(n), y - 0.14), (x(b), y - 0.14), (x(b), y + 0.14), (x(n), y + 0.14)], color=None,
                  fill=tint("accent", 0.6))
        c.circle((x(n), y), 0.11, color="accent", width=1.0, fill="accent" if w else "white")
        shown = f"{b // 1000}\\,{b % 1000:03d}" if b > 9999 else str(b)
        c.label((x(b) + 0.1, y), rf"p_{i + 1}(n_{i + 1}) = {shown}", pos="right", size="footnotesize")
        if w:
            c.label((x(n), y + 0.16), w, pos="above", size="footnotesize")
        else:
            c.text((x(n), y + 0.16), "no word is added", pos="above", size="footnotesize")
        c.text((-2.4, y), f"stage {i + 1}:", pos="right", size="footnotesize", color="muted")
        c.label((-1.2, y), rf"n_{i + 1} = {n}", pos="right", size="footnotesize")
    c.view(-2.5, 10.9, -0.6, 3.8)
