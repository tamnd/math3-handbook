"""F7, Chapter 8, fig:indt-acc. The accessibility tree of 3 under < on ℕ.

A proof of Acc r x is Acc.intro x h, with a proof of Acc r y for each y such that r y x. For r = < on ℕ the program
builds this tree for 3: the node n has a branch to each m < n. It checks that the tree for n has 2 to the n nodes and
that each branch ends at 0, and draws it with the leaves 0 in blue.
"""

from f7indt import layout

from mhb.figlib import FULL, figure


def acc(n):
    """The tree of a proof of Acc (· < ·) n: n over the trees of 0, 1, ..., n - 1."""
    return (str(n), [acc(m) for m in range(n)])


def count(t):
    return 1 + sum(count(s) for s in t[1])


def leaves(t):
    return [t[0]] if not t[1] else [x for s in t[1] for x in leaves(s)]


TREE = acc(3)
assert [count(acc(n)) for n in range(6)] == [2 ** n for n in range(6)]
assert set(leaves(TREE)) == {"0"} and len(leaves(TREE)) == 4

H = 1.5
ALT = ("A tree with the root 3. The root has three children 0, 1 and 2. The node 2 has two children 0 and 1, and each "
       "node 1 has one child 0. Every 0 is a leaf, drawn in blue; there are eight nodes in all. On the right, the "
       "notes: a node n is Acc.intro n h, with one branch h m p for each m < n, and a leaf 0 has no branch.")


@figure("f7-indt-acc", size=(FULL, H), alt=ALT)
def acc_fig(c):
    c.view(0, FULL, 0, H)
    nodes = layout(TREE, dx=0.55, dy=0.42)
    xs = [p[0] for _, p, _ in nodes]
    x0 = 0.5 - min(xs)
    y0 = H - 0.15
    for lab, (x, y), par in nodes:
        p = (x0 + x, y0 + y)
        if par is not None:
            q = nodes[par][1]
            c.segment((x0 + q[0], y0 + q[1] - 0.08), (p[0], p[1] + 0.08), color="muted", width=0.5)
        c.label(p, lab, pos="center", size="footnotesize", color="series1" if lab == "0" else "ink")
    xt = x0 + max(xs) + 0.7
    c.text((xt, y0 - 0.25), r"a node $n$ is $\mathrm{Acc.intro}\,n\,h$", pos="right", size="scriptsize", color="muted")
    c.text((xt, y0 - 0.5), r"with one branch $h\,m\,p$ for each $m < n$", pos="right", size="scriptsize",
           color="muted")
    c.text((xt, y0 - 0.75), r"a leaf $0$ has no branch", pos="right", size="scriptsize", color="series1")
