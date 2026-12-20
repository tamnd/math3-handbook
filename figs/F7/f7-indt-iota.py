"""F7, Chapter 8, fig:indt-iota. One ι-step on the list [1, 2].

A list is a tree of constructors. The program applies the ι-rule of List.rec (the rule that `indt -decl List`
prints) to List.rec a f (cons 1 (cons 2 nil)): the case f gets the head, the tail, and the recursor on the tail. It
checks the result against the ι-step of the text, f 1 [2] (List.rec a f [2]), and draws both terms as trees, with
the consumed cons in orange and the two copies of the tail in blue.
"""

from f7indt import layout

from mhb.figlib import FULL, figure

IOTA = "List.rec nil cons (List.cons head tail) ⟶ cons head tail (List.rec nil cons tail)"


def lst(xs):
    t = ("nil", [])
    for x in reversed(xs):
        t = ("cons", [(str(x), []), t])
    return t


def iota(rec, t):
    """One ι-step at the root of the recursor rec applied to the list t."""
    assert rec == "List.rec a f" and t[0] == "cons"
    head, tail = t[1]
    return ("f", [head, tail, (rec, [tail])])


def show(t):
    if t[0] == "cons":
        return "[" + ", ".join(show_items(t)) + "]"
    if t[0] == "nil":
        return "[]"
    if t[1]:
        return t[0] + " " + " ".join(f"({show(a)})" if a[1] and a[0] not in ("cons", "nil") else show(a)
                                     for a in t[1])
    return t[0]


def show_items(t):
    while t[0] == "cons":
        yield t[1][0][0]
        t = t[1][1]


LEFT = ("List.rec a f", [lst([1, 2])])
RIGHT = iota(LEFT[0], LEFT[1][0])
assert show(LEFT) == "List.rec a f [1, 2]" and show(RIGHT) == "f 1 [2] (List.rec a f [2])"
assert IOTA.split(" ⟶ ")[1].count("tail") == 2

TEX = {"List.rec a f": r"\mathrm{List.rec}\,a\,f", "cons": r"\mathrm{cons}", "nil": r"\mathrm{nil}"}

H = 1.3
ALT = ("Two trees joined by an arrow marked iota. Left, List.rec a f above the list [1, 2], drawn as the tree cons "
       "with the children 1 and cons, whose children are 2 and nil; the top cons is marked, and so is f on the right. Right, the tree f with "
       "three children: 1, the list [2], and List.rec a f above another copy of the list [2]. The two copies of the "
       "tail are marked alike.")


def draw(c, tree, x0, y0, marks):
    nodes = layout(tree, dx=0.42, dy=0.36)
    for k, (lab, (x, y), par) in enumerate(nodes):
        p = (x0 + x, y0 + y)
        if par is not None:
            q = nodes[par][1]
            c.segment((x0 + q[0], y0 + q[1] - 0.08), (p[0], p[1] + 0.08), color="muted", width=0.5)
        c.label(p, TEX.get(lab, lab), pos="center", size="footnotesize", color=marks.get(k, "ink"))
    return nodes


def tail_marks(nodes, tail):
    """The nodes of each copy of the tail [2]: a cons whose first child is 2, and its two children."""
    out = {}
    for k, (lab, _, par) in enumerate(nodes):
        if lab == "cons" and nodes[k + 1][0] == tail:
            out.update({k: "series1", k + 1: "series1", k + 2: "series1"})
    return out


@figure("f7-indt-iota", size=(FULL, H), alt=ALT)
def iota_fig(c):
    c.view(0, FULL, 0, H)
    left = layout(LEFT)
    mk = tail_marks(left, "2")
    mk[1] = "series2"
    draw(c, LEFT, 0.55, H - 0.15, mk)
    right = layout(RIGHT)
    mr = tail_marks(right, "2")
    mr[0] = "series2"
    draw(c, RIGHT, 3.0, H - 0.15, mr)
    c.arrow((1.75, H - 0.7), (2.65, H - 0.7), width=0.7, color="series2")
    c.label((2.2, H - 0.7), r"\iota", pos="above", size="footnotesize", color="series2")
