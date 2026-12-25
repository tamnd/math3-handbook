"""A7, Chapter 13, fig:grob-flow. The flow chart of Buchberger's algorithm.

Four steps and one end. The program walks through the chart for (xy - 1, y^2 - 1) in lex and checks that it visits
the box "append r" once, for x - y, and ends after three pairs.
"""

from mhb.figlib import WIDE, figure, tint


def reduce(p, gs):
    r = {}
    p = dict(p)
    while p:
        m = max(p)
        g = next((g for g in gs if all(a >= b for a, b in zip(m, max(g)))), None)
        if g is None:
            r[m] = p.pop(m)
            continue
        c, t = p[m] / g[max(g)], tuple(a - b for a, b in zip(m, max(g)))
        for e, v in g.items():
            k = (e[0] + t[0], e[1] + t[1])
            p[k] = p.get(k, 0) - c * v
            if p[k] == 0:
                del p[k]
    return r


def spair(f, g):
    a, b = max(f), max(g)
    top = tuple(max(x, y) for x, y in zip(a, b))
    out = {}
    for p, lead, s in ((f, a, 1), (g, b, -1)):
        for e, v in p.items():
            k = tuple(x + y - z for x, y, z in zip(e, top, lead))
            out[k] = out.get(k, 0) + s * v / p[lead]
    return {k: v for k, v in out.items() if v}


BASIS = [{(1, 1): 1, (0, 0): -1}, {(0, 2): 1, (0, 0): -1}]
pairs, seen, added = [(0, 1)], 0, []
while pairs:
    i, j = pairs.pop(0)
    seen += 1
    rest = reduce(spair(BASIS[i], BASIS[j]), BASIS)
    if rest:
        pairs += [(k, len(BASIS)) for k in range(len(BASIS))]
        BASIS.append(rest)
        added.append(rest)
assert seen == 3 and added == [{(1, 0): 1, (0, 1): -1}]

ALT = ("A flow chart. The box G = the f_i that are not 0 leads to the question: is a pair of G left? No leads to the end: G is a "
       "Gröbner basis. Yes leads to the box: r = remainder of S(g, g') on division by G. An arrow leads to the question: is "
       "r = 0? Yes leads back to the first question. No leads to the box append r to G, and from there back to the first question.")
COL = "accent"
HH = 0.5
BOX = {
    "start": (0.0, 2.4, 3.1, r"$G$: the $f_i$ that are not $0$"),
    "pair": (0.0, 1.2, 2.3, "is a pair left?"),
    "end": (4.2, 1.2, 2.9, r"$G$ is a Gröbner basis"),
    "div": (0.0, 0.0, 3.1, r"$r$ = remainder of $S(g, g')$"),
    "zero": (0.0, -1.2, 1.5, r"is $r = 0$?"),
    "add": (4.2, -1.2, 2.2, r"append $r$ to $G$"),
}


@figure("a7-grob-flow", size=(WIDE * 0.8, 3.1), alt=ALT)
def flow(c):
    for name, (x, y, w, words) in BOX.items():
        ask = name in ("pair", "zero")
        c.rounded_rect(x - w / 2, y - HH / 2, x + w / 2, y + HH / 2, 0.24 if ask else 0.06,
                       color=COL if ask else tint(COL, 0.35), width=0.8)
        c.text((x, y), words, size="footnotesize")
    e = 0.05
    for a, b in (("start", "pair"), ("pair", "div"), ("div", "zero")):
        c.arrow((0, BOX[a][1] - HH / 2 - e), (0, BOX[b][1] + HH / 2 + e), color=COL, width=0.7)
    for a, b in (("pair", "end"), ("zero", "add")):
        c.arrow((BOX[a][2] / 2 + e, BOX[a][1]), (BOX[b][0] - BOX[b][2] / 2 - e, BOX[b][1]), color=COL, width=0.7)
        c.text((1.95 if a == "pair" else 1.6, BOX[a][1] + 0.06), "no", pos="above", size="scriptsize", color="muted")
    c.text((0.05, 0.6), "yes", pos="right", size="scriptsize", color="muted")
    # back to the question: from "is r = 0?" on the left, from "append" through the middle
    c.path([(-BOX["zero"][2] / 2 - e, -1.2), (-2.1, -1.2), (-2.1, 1.2), (-BOX["pair"][2] / 2 - e, 1.2)], color=COL, width=0.7, arrow="->")
    c.text((-1.5, -1.14), "yes", pos="above", size="scriptsize", color="muted")
    c.arrow((3.6, -1.2 + HH / 2 + e), (BOX["pair"][2] / 2 + e, 1.2 - HH / 2 + 0.05), color=COL, width=0.7)
    c.text((2.75, 0.0), "new pairs", pos="right", size="scriptsize", color="muted")
