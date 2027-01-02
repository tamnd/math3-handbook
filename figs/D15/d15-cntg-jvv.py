"""D15, Chapter 10, fig:cntg-jvv. One trial of alg:cntg-jvv-sampler on the tree of the matchings of C_4.

The program builds the tree of fig:cntg-tree (the same rule and the same checks: counts 7 = 3 + 2 + 2, 7 leaves, depth
d = 4), so eta = 1/(2d + 2) = 1/10. Its counter is exact except at three nodes: the path 2, 3, 4 (count 3) gets the
factor e^{0.1}, the edge 34 after the step 12 gets e^{-0.1}, and the edge 23 after the step 41 gets e^{0.05}. All
factors lie in [e^{-eta}, e^{eta}], so every call is good. The program computes the estimated shares at each node and
the estimated probability p~ of each leaf, and checks that the shares at each node sum to 1, that the p~ sum to 1,
that beta = e^{-(2d + 1) eta}/C(x) = e^{-0.9}/7 is at most every p~ (step 2 of the proof of thm:cntg-jvv-sampling),
so that each matching is output by a trial with probability exactly beta, and that the trial succeeds with
probability 7 beta = e^{-0.9} >= 1/e.
"""

import itertools
import math

from mhb.figlib import FULL, figure, style, tint

C4 = [(1, 2), (2, 3), (3, 4), (4, 1)]


def count(vs):
    es = [e for e in C4 if e[0] in vs and e[1] in vs]
    n = 0
    for k in range(len(es) + 1):
        for sub in itertools.combinations(es, k):
            seen = [v for e in sub for v in e]
            n += len(seen) == len(set(seen))
    return n


def build(vs, matching, depth, out):
    node = {"vs": vs, "m": matching, "depth": depth, "kids": [], "f": count(vs)}
    out.append(node)
    if vs:
        v = min(vs)
        node["kids"].append(build(vs - {v}, matching, depth + 1, out))
        for e in C4:
            if v in e:
                u = e[0] + e[1] - v
                if u in vs:
                    node["kids"].append(build(vs - {v, u}, matching | {e}, depth + 1, out))
    return node


NODES = []
ROOT = build(frozenset({1, 2, 3, 4}), frozenset(), 0, NODES)
LEAVES = [n for n in NODES if not n["kids"]]
D = max(n["depth"] for n in NODES)
assert ROOT["f"] == 7 and [k["f"] for k in ROOT["kids"]] == [3, 2, 2] and len(LEAVES) == 7 and D == 4
ETA = 1 / (2 * D + 2)
assert ETA == 0.1

# The wrong calls, by (vertices left, matching so far).
WRONG = {(frozenset({2, 3, 4}), frozenset()): 0.1,
         (frozenset({3, 4}), frozenset({(1, 2)})): -0.1,
         (frozenset({2, 3}), frozenset({(4, 1)})): 0.05}
for n in NODES:
    t = WRONG.get((n["vs"], n["m"]), 0.0)
    assert abs(t) <= ETA
    n["t"] = t
    n["C"] = n["f"] * math.exp(t)
assert sum(1 for n in NODES if n["t"]) == 3 and ROOT["t"] == 0


def shares(node, p):
    node["p"] = p
    tot = sum(k["C"] for k in node["kids"])
    for k in node["kids"]:
        k["s"] = k["C"] / tot
        shares(k, p * k["s"])
    if node["kids"]:
        assert abs(sum(k["s"] for k in node["kids"]) - 1) < 1e-12


shares(ROOT, 1.0)
PT = [l["p"] for l in LEAVES]
assert abs(sum(PT) - 1) < 1e-12
BETA = math.exp(-(2 * D + 1) * ETA) / ROOT["C"]
assert abs(BETA - math.exp(-0.9) / 7) < 1e-15 and BETA <= min(PT)
assert 7 * BETA >= math.exp(-1)
assert [round(k["s"], 2) for k in ROOT["kids"]] == [0.46, 0.25, 0.29]

DX, DY = 1.0, 1.0


def place(node, nxt=[0]):
    if not node["kids"]:
        node["x"] = nxt[0] * DX
        nxt[0] += 1
    else:
        for k in node["kids"]:
            place(k)
        node["x"] = sum(k["x"] for k in node["kids"]) / len(node["kids"])
    node["y"] = -node["depth"] * DY


place(ROOT)


def mname(m):
    ms = sorted(f"{e[0]}{e[1]}" for e in m)
    return r"\{" + ",".join(ms) + r"\}" if ms else r"\emptyset"


def cname(n):
    if not n["t"]:
        return str(n["f"])
    return rf"{n['f']}e^{{{n['t']:g}}}"


ALT = ("Two panels. Panel (a), on the left: the tree of the matchings of the cycle with four vertices, drawn with "
       "dots, with the estimated count of each inner node beside it and the estimated share on each step. The counts"
       " are exact except at three nodes, drawn in a second colour: 3 times e to the 0.1, 2 times e to the -0.1, and"
       " 2 times e to the 0.05. The root has the shares 0.46, 0.25 and 0.29. Panel (b), on the right: seven bars, "
       "one for each matching, with heights between about 0.125 and 0.153, the estimated probabilities p tilde. A "
       "dashed horizontal line marks the level beta = e^{-0.9}/7, about 0.058. The part of each bar below the line "
       "is filled and the part above it is pale, the part that the rejection step removes.")


@figure("d15-cntg-jvv", size=(FULL, 2.9), panels=2, aspect="auto", share=False, ratios=(1.15, 1), alt=ALT)
def draw(a, b):
    for n in NODES:
        for k in n["kids"]:
            a.segment((n["x"], n["y"]), (k["x"], k["y"]), color="muted", width=style.CTRL)
            mid = ((n["x"] + k["x"]) / 2, (n["y"] + k["y"]) / 2)
            if len(n["kids"]) > 1:
                a.label(mid, f"{k['s']:.2f}", pos="center", size="scriptsize", halo=True)
    for n in NODES:
        col = "series2" if n["t"] else "ink"
        a.point((n["x"], n["y"]), r=1.6, color=col)
        if n["kids"]:
            a.label((n["x"], n["y"]), cname(n), pos="right" if n is not ROOT else "above", size="scriptsize",
                    color=col, gap=3)
        else:
            a.label((n["x"], n["y"]), mname(n["m"]), pos="below", size="scriptsize", gap=3)
    order = sorted(LEAVES, key=lambda l: l["x"])
    b.axes(-0.6, 6.6, 0, 0.17, xlabel="", ylabel=r"\tilde p", xticks=(), yticks=[0.05, 0.1, 0.15],
           yticklabels=["0.05", "0.10", "0.15"], over=0.01, origin=(-0.6, 0), zero="0")
    for i, l in enumerate(order):
        x0, x1 = i - 0.3, i + 0.3
        b.polygon([(x0, BETA), (x1, BETA), (x1, l["p"]), (x0, l["p"])], fill=tint("series1", 0.85),
                  color="series1", width=style.CTRL)
        b.polygon([(x0, 0), (x1, 0), (x1, BETA), (x0, BETA)], fill=tint("series1", 0.35), color="series1",
                  width=style.CTRL)
        b.label((i, 0), mname(l["m"]), pos="below", size="scriptsize", gap=3)
    b.segment((-0.6, BETA), (6.6, BETA), color="ink", width=style.CTRL, dash="dashed")
    b.label((6.6, BETA), r"\beta", pos="right", size="footnotesize")


assert 0.125 <= min(PT) and max(PT) <= 0.153
