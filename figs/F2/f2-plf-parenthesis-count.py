"""F2, Chapter 1, fig:plf-parenthesis-count. The running count of left minus right parentheses along a formula.

The program counts along the official string and checks the claim of the parenthesis count lemma: the count is positive
on each proper initial segment and 0 at the end.
"""

from mhb.figlib import FULL, figure

TEX = {"¬": r"\neg", "∧": r"\wedge", "∨": r"\vee", "→": r"\to", "↔": r"\leftrightarrow", "⊥": r"\bot"}


def official(t):
    """The official string of a formula given as a nested tuple: a variable, ("¬", a) or (c, a, b)."""
    if isinstance(t, str):
        return t
    if t[0] == "¬":
        return "¬" + official(t[1])
    return "(" + official(t[1]) + " " + t[0] + " " + official(t[2]) + ")"


def tex(t, outer=False):
    """The formula in LaTeX, with the outer parentheses left out unless outer is true."""
    def go(u):
        if isinstance(u, str):
            return TEX.get(u, u)
        if u[0] == "¬":
            return r"\neg " + go(u[1])
        return "(" + go(u[1]) + " " + TEX[u[0]] + " " + go(u[2]) + ")"
    s = go(t)
    return s[1:-1] if not outer and not isinstance(t, str) and t[0] != "¬" else s


def value(t, v):
    """The value of the formula under the assignment v, by recursion on the tuple."""
    if isinstance(t, str):
        return 0 if t == "⊥" else v[t]
    if t[0] == "¬":
        return 1 - value(t[1], v)
    a, b = value(t[1], v), value(t[2], v)
    return {"∧": min(a, b), "∨": max(a, b), "→": max(1 - a, b), "↔": int(a == b)}[t[0]]


def layout(t, x0=0.0, dx=1.0, dy=1.0):
    """The nodes of the formation tree as (subtree, (x, y), parent index), the leaves dx apart from left to right and
    each level dy below the one above; a node with two children sits midway between them."""
    nodes = []
    nxt = [x0]

    def go(u, depth, parent):
        i = len(nodes)
        nodes.append([u, None, parent])
        if isinstance(u, str):
            x = nxt[0]
            nxt[0] += dx
        else:
            xs = [nodes[go(c, depth + 1, i)][1][0] for c in u[1:]]
            x = sum(xs) / len(xs)
        nodes[i][1] = (x, -depth * dy)
        return i

    go(t, 0, None)
    return nodes


PHI = ("→", ("∧", "p", "q"), ("¬", ("∨", "r", "p")))
SYMBOLS = list(official(PHI).replace(" ", ""))
assert "".join(SYMBOLS) == "((p∧q)→¬(r∨p))"
COUNT = []
for s in SYMBOLS:
    COUNT.append((COUNT[-1] if COUNT else 0) + (s == "(") - (s == ")"))
# the lemma: positive on every proper initial segment that is not made of signs ¬ only, and 0 at the end
assert all(k > 0 for k in COUNT[:-1]) and COUNT[-1] == 0
assert COUNT == [1, 2, 2, 2, 2, 1, 1, 1, 2, 2, 2, 2, 1, 0]

ALT = ("A step graph over the fourteen symbols of the formula ((p and q) implies not (r or p)), written along the "
       "horizontal axis. The height after each symbol is the number of left parentheses minus the number of right "
       "parentheses read so far. It rises to 1 and to 2, falls to 1 after the first right parenthesis, rises to 2 "
       "again, and stays at 1 or more until the last symbol, where it falls to 0.")


@figure("f2-plf-parenthesis-count", size=(FULL, 1.7), alt=ALT)
def paren_count(c):
    w, h = 1.0, 0.9
    n = len(SYMBOLS)
    c.segment((0, 0), (n * w + 0.3, 0), color="ink", width=0.5)
    c.segment((0, 0), (0, 2.4 * h), color="ink", width=0.5)
    for k in (1, 2):
        c.segment((0, k * h), (n * w, k * h), color="light", width=0.4)
        c.label((-0.15, k * h), str(k), pos="left", color="muted")
    c.label((-0.15, 0), "0", pos="left", color="muted")
    pts = [(0, 0)]
    for i, k in enumerate(COUNT):
        pts += [(i * w, k * h), ((i + 1) * w, k * h)]
    c.polyline(pts, color="accent", width=1.2)
    for i, s in enumerate(SYMBOLS):
        c.label(((i + 0.5) * w, -0.35), TEX.get(s, s), pos="center")
    c.text((n * w + 0.4, 0.15), "end: 0", pos="right", color="accent")
