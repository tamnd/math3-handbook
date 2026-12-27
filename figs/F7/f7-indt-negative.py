"""F7, Chapter 8, fig:indt-negative. The looping term built from the negative constructor lam : (D → D) → D.

The program builds the terms of thm:indt-negative, F = λf.λh.f, ω = λx.D.rec F x x and δ = lam ω, and reduces
D.rec F δ δ at the head with the β-rule and the ι-rule of D, D.rec F (lam m) → F m (λa.D.rec F (m a)). It checks
that four steps (ι, β, β, β) lead back to the first term, and draws the four terms on a cycle.
"""

import math

from mhb.figlib import FULL, figure


def V(x):
    return ("v", x)


def L(x, b):
    return ("l", x, b)


def A(*ts):
    t = ts[0]
    for u in ts[1:]:
        t = ("a", t, u)
    return t


REC = ("rec",)
F = L("f", L("h", V("f")))
OMEGA = L("x", A(REC, F, V("x"), V("x")))
DELTA = ("lam", OMEGA)
H_ = L("y", A(REC, F, A(OMEGA, V("y"))))


def subst(t, x, u):
    if t[0] == "v":
        return u if t[1] == x else t
    if t[0] == "l":
        return t if t[1] == x else ("l", t[1], subst(t[2], x, u))
    if t[0] == "a":
        return ("a", subst(t[1], x, u), subst(t[2], x, u))
    if t[0] == "lam":
        return ("lam", subst(t[1], x, u))
    return t


def spine(t):
    args = []
    while t[0] == "a":
        args.append(t[2])
        t = t[1]
    return t, args[::-1]


def head_step(t):
    """One step at the head: β, or ι for D.rec F (lam m). The terms are closed with distinct names, so substitution
    needs no renaming."""
    h, args = spine(t)
    if h[0] == "l" and args:
        return "β", A(subst(h[2], h[1], args[0]), *args[1:])
    if h == REC and len(args) >= 2 and args[1][0] == "lam":
        f, m = args[0], args[1][1]
        return "ι", A(f, m, L("y", A(REC, f, A(m, V("y")))), *args[2:])
    return None, t


START = A(REC, F, DELTA, DELTA)
TERMS, KINDS, t = [START], [], START
for _ in range(4):
    k, t = head_step(t)
    KINDS.append(k)
    TERMS.append(t)
assert KINDS == ["ι", "β", "β", "β"] and TERMS[4] == START
assert TERMS[1] == A(F, OMEGA, H_, DELTA) and TERMS[3] == A(OMEGA, DELTA)

LABELS = [r"D.\mathrm{rec}\,F\,\delta\,\delta", r"F\,\omega\,H\,\delta", r"(\lambda h.\,\omega)\,H\,\delta",
          r"\omega\,\delta"]

H = 1.9
ALT = ("Four terms on a cycle, joined by arrows: D.rec F delta delta goes by an iota step to F omega H delta, then "
       "by a beta step to (lambda h. omega) H delta, then by a beta step to omega delta, then by a beta step back to "
       "D.rec F delta delta. On the right, the definitions: F is lambda f. lambda h. f, omega is lambda x. D.rec F x "
       "x, delta is lam omega, and H is lambda y. D.rec F (omega y).")


@figure("f7-indt-negative", size=(FULL, H), alt=ALT)
def negative(c):
    c.view(0, FULL, 0, H)
    cx, cy, rx, ry = 1.75, H / 2 + 0.05, 1.15, 0.62
    angles = [90, 0, -90, 180]
    pts = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in angles]
    for p, s in zip(pts, LABELS):
        c.label(p, s, pos="center", size="footnotesize")
    for i in range(4):
        a0, a1 = angles[i] - 22, angles[(i + 1) % 4] + 22
        if a1 > a0:
            a1 -= 360
        arc = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a)))
               for a in [a0 + (a1 - a0) * k / 20 for k in range(21)]]
        col = "series2" if KINDS[i] == "ι" else "series1"
        c.path(arc, color=col, width=0.7, arrow="->")
        am = math.radians((a0 + a1) / 2)
        c.label((cx + (rx + 0.12) * math.cos(am), cy + (ry + 0.12) * math.sin(am)),
                r"\iota" if KINDS[i] == "ι" else r"\beta", pos="center", size="footnotesize", color=col)
    xd = 3.55
    defs = [r"F = \lambda f.\,\lambda h.\,f", r"\omega = \lambda x.\,D.\mathrm{rec}\,F\,x\,x",
            r"\delta = \mathrm{lam}\,\omega", r"H = \lambda y.\,D.\mathrm{rec}\,F\,(\omega\,y)"]
    for i, s in enumerate(defs):
        c.label((xd, cy + 0.42 - i * 0.28), s, pos="right", gap=0, size="footnotesize", color="muted")
