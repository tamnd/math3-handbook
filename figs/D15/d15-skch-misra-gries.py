"""D15, Chapter 6, fig:skch-misra-gries. The summary of Misra and Gries with k = 2 counters on the stream
abacadbaeabcadabacae of Section 6.1, as in ex:skch-misra-gries.

The program runs alg:skch-misra-gries and checks that the decrement steps fall at the items 4, 7, 11, 14 and
18, that a keeps a counter after every item, that the final state is {a: 4, e: 1}, and that the counters add
up to 20 - 3 * 5 = 5.
"""

from mhb.figlib import figure, style, tint

STREAM = "abacadbaeabcadabacae"
K = 2


def run(stream, k):
    t, states, dec = {}, [], []
    for j, x in enumerate(stream, start=1):
        if x in t:
            t[x] += 1
        elif len(t) < k:
            t[x] = 1
        else:
            dec.append(j)
            t = {y: v - 1 for y, v in t.items() if v > 1}
        states.append(dict(t))
    return states, dec


STATES, DEC = run(STREAM, K)
assert DEC == [4, 7, 11, 14, 18]
assert all("a" in s for s in STATES)
assert STATES[-1] == {"a": 4, "e": 1} and sum(STATES[-1].values()) == 20 - (K + 1) * len(DEC)
A = [s["a"] for s in STATES]
OTHER = [(j, y, v) for j, s in enumerate(STATES, start=1) for y, v in s.items() if y != "a"]
assert max(A) == 4 and all(v == 1 for _, _, v in OTHER)

ALT = ("A plot of the counters against the position j from 1 to 20. A solid line gives the counter of a: it "
       "starts at 1, falls after each decrement, and climbs to 4 at the end. Hollow dots at height 1 give the "
       "counter of the second pair, each labeled by its letter: b at 2 and 3, d at 6, e at 9 and 10, c at 12 "
       "and 13, b at 16 and 17, e at 20. Gray bars stand at the positions 4, 7, 11, 14 and 18.")


@figure("d15-skch-misra-gries", size=(4.5, 2.1), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 20.5, 0, 4.6, xlabel="j", ylabel="", xticks=[1, 4, 7, 11, 14, 18, 20], yticks=[1, 2, 3, 4],
           over=0.3, zero="")
    for j in DEC:
        bar = [(j - 0.3, 0), (j + 0.3, 0), (j + 0.3, 4.5), (j - 0.3, 4.5)]
        c.region(bar, color="muted", k=0.8)
    c.polyline([(j, a) for j, a in enumerate(A, start=1)], color="series1", width=style.CURVE)
    for j, a in enumerate(A, start=1):
        c.point((j, a), color="series1", r=1.4)
    for j, y, v in OTHER:
        c.point((j, v), color="series2", hollow=True, r=2.2)
        c.label((j, v), r"\mathtt{" + y + "}", pos="below", size="scriptsize", gap=3.2, color="series2")
    c.label((20, 4), r"\mathtt{a}", pos="above", size="scriptsize", gap=3, color="series1")
