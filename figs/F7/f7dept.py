"""Shared code for the figures of F7, Chapter 7 (no figure here): rule boxes and a small evaluator.

The evaluator follows examples/F7/dept: a term is ("var", x), ("lam", x, body) or ("app", f, a); evaluation turns a λ
into a Python closure, and read-back feeds each closure a fresh variable. The figures use it to compute the normal
forms that they draw, and check them against the outputs that the tests of the Go package print.
"""

from f7stlc import text_width


def tw(s, size="scriptsize"):
    return text_width(s, size)


def rule(c, mid, yb, prem, concl, name="", col="ink", size="scriptsize", gap=0.22):
    """A rule with its premises above a bar at the height yb, its conclusion below and its name at the right end of
    the bar, centred at mid. It gives the half width of the bar."""
    c.label((mid, yb - 0.13), concl, pos="center", size=size)
    top = tw(concl, size)
    if prem:
        pw = [tw(p, size) for p in prem]
        span = sum(pw) + gap * (len(prem) - 1)
        px = mid - span / 2
        for p, q in zip(prem, pw):
            c.label((px + q / 2, yb + 0.13), p, pos="center", size=size)
            px += q + gap
        top = max(top, span)
    else:
        top = max(top, 0.4)
    c.segment((mid - top / 2, yb), (mid + top / 2, yb), color="ink", width=0.5)
    if name:
        c.label((mid + top / 2 + 0.02, yb), name, pos="right", size="scriptsize", gap=0.5, color=col)
    return top / 2


# ------------------------------------------------------------------------------- normalization by evaluation
def evaluate(env, t):
    if t[0] == "var":
        return env.get(t[1], ("nvar", t[1]))
    if t[0] == "lam":
        return ("vlam", t[1], lambda v: evaluate({**env, t[1]: v}, t[2]))
    f, a = evaluate(env, t[1]), evaluate(env, t[2])
    return f[2](a) if f[0] == "vlam" else ("napp", f, a)


def quote(used, v):
    if v[0] == "nvar":
        return ("var", v[1])
    if v[0] == "napp":
        return ("app", quote(used, v[1]), quote(used, v[2]))
    y = v[1]
    while y in used:
        y += "'"
    return ("lam", y, quote(used | {y}, v[2](("nvar", y))))


def show(t, p=0):
    if t[0] == "var":
        return t[1]
    if t[0] == "lam":
        s = "λ" + t[1] + ". " + show(t[2])
        return "(" + s + ")" if p > 0 else s
    s = show(t[1], 1) + " " + show(t[2], 2)
    return "(" + s + ")" if p > 1 else s


def lam(x, b):
    return ("lam", x, b)


def app(f, *args):
    for a in args:
        f = ("app", f, a)
    return f


def var(x):
    return ("var", x)
