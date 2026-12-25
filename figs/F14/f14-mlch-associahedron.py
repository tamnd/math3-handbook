"""F14, Chapter 2, fig:mlch-associahedron. The 14 bracketings of five factors with the 21 steps, drawn flat.

The program finds all words from (((ab)c)d)e by steps (xy)z → x(yz). Each face belongs to one block: the words that
contain a given inner product. The outer face belongs to the block bcd and is a square. The program checks the numbers
of points, edges and faces, that no two edges cross, and that the marked routes follow the steps.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

from _words14 import LONG, SHORT, blocks, steps, tex

todo, WORDS = [SHORT[0]], []
while todo:
    w = todo.pop()
    if w not in WORDS:
        WORDS.append(w)
        todo += steps(w)
EDGES = [(v, w) for v in WORDS for w in steps(v)]
assert (len(WORDS), len(EDGES)) == (14, 21)

# half of the places; the other half comes from the turn by 180 degrees, which reverses the order of the letters
HALF = {"(((ab)c)d)e": (1.75, 2.6), "((a(bc))d)e": (2.0, 4.2), "(a((bc)d))e": (0.0, 5.4), "(a(b(cd)))e": (0.0, 0.0),
        "((ab)(cd))e": (2.3, 1.15), "((ab)c)(de)": (4.1, 2.75), "(a(bc))(de)": (4.3, 4.05)}


def turn(w):
    return w if isinstance(w, str) else (turn(w[1]), turn(w[0]))


def rename(w):
    return "edcba"["abcde".index(w)] if isinstance(w, str) else tuple(rename(s) for s in w)


AT = {}
for w in WORDS:
    if tex(w) in HALF:
        x, y = HALF[tex(w)]
        AT[w], AT[rename(turn(w))] = (x, y), (10.0 - x, 5.4 - y)
assert set(AT) == set(WORDS)


def crosses(e, f):
    if set(e) & set(f):
        return False
    (p, q), (r, s) = [(AT[u], AT[v]) for u, v in (e, f)]
    side = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return side(p, q, r) * side(p, q, s) < 0 and side(r, s, p) * side(r, s, q) < 0


assert not any(crosses(e, f) for e, f in combinations(EDGES, 2))
FACES = {b: [w for w in WORDS if b in blocks(w)] for b in {b for w in WORDS for b in blocks(w)}}
assert sorted(len(f) for f in FACES.values()) == [4] * 3 + [5] * 6 and len(FACES) == 9
assert {tex(w) for w in FACES["bcd"]} == {"(a((bc)d))e", "(a(b(cd)))e", "a(((bc)d)e)", "a((b(cd))e)"}
LABEL = {"(((ab)c)d)e": "left", "((a(bc))d)e": -35, "(a((bc)d))e": "above", "(a(b(cd)))e": "below",
         "((ab)(cd))e": 35, "((ab)c)(de)": -40, "(a(bc))(de)": "above", "(ab)((cd)e)": "below",
         "(ab)(c(de))": 140, "a(((bc)d)e)": "above", "a((b(cd))e)": "below", "a((bc)(de))": 215,
         "a(b((cd)e))": 145, "a(b(c(de)))": "right"}
PLACE = {"abc": (3.05, 3.2), "cde": (6.95, 2.2), "abcd": (0.8, 3.6), "bcde": (9.2, 1.8)}

ALT = ("A graph with 14 points, each with its bracketing of a, b, c, d, e, and 21 edges. The outer face is a square, and "
       "inside it are two more squares with the letter s and six pentagons with the letter p. A solid route with three "
       "arrows goes from (((ab)c)d)e on the left through the middle to a(b(c(de))) on the right. A dashed route with "
       "six arrows between the same words goes up, around the outer square on its left and lower sides, and up again.")


@figure("f14-mlch-associahedron", size=(FULL, 3.55), alt=ALT)
def associahedron(a):
    short, long = list(zip(SHORT, SHORT[1:])), list(zip(LONG, LONG[1:]))
    for v, w in EDGES:
        if (v, w) not in short + long:
            a.segment(AT[v], AT[w], color="muted", width=0.7)
    for route, dash in ((short, "solid"), (long, "dashed")):
        for v, w in route:
            p, q = AT[v], AT[w]
            n = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
            u = ((q[0] - p[0]) / n * 0.1, (q[1] - p[1]) / n * 0.1)
            a.path([(p[0] + u[0], p[1] + u[1]), (q[0] - u[0], q[1] - u[1])], color="accent", width=1.4, dash=dash,
                   arrow="->")
    for w in WORDS:
        end = w in (SHORT[0], SHORT[-1])
        a.point(AT[w], color="accent" if end else "ink", r=2.6 if end else 1.8)
        a.label(AT[w], tex(w), pos=LABEL[tex(w)], size="scriptsize", color="accent" if end else "ink")
    for b, f in FACES.items():
        if b != "bcd":
            c = PLACE.get(b, (sum(AT[w][0] for w in f) / len(f), sum(AT[w][1] for w in f) / len(f)))
            a.text(c, "s" if len(f) == 4 else "p", size="footnotesize", color="muted")
