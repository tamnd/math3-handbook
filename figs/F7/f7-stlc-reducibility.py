"""F7, Chapter 2, fig:stlc-reducibility. The reducible terms of the types o, o → o and (o → o) → o.

Each panel has the pure terms (outer box), the strongly normalizing terms SN (middle box) and Red_A (inner box); at
the atom o the inner box is SN itself. The program checks with f7kit what it can check by reduction: Ω reduces to
itself, so it is not in SN; λx.xx, λx.x, λf.fy and λf.fωω (ω = λx.xx) are normal, so they are in SN; λx.xx applied
to λx.xx is Ω, so λx.xx is not in Red_{o→o}; and λf.fωω applied to λa.a, which is in Red_{o→o}, reduces to Ω in two
steps, so λf.fωω is not in Red_{(o→o)→o}. The terms in the inner boxes are there by the theorem of Tait (y : o is a
variable) or, for λx.xx at (o → o) → o, since N N is in SN for each N in Red_{o→o}.
"""

from f7kit import key, parse, reduce, redexes, show

from mhb.figlib import FULL, figure

W = "(λx.xx)"
OMEGA = parse(W + W)
TRACE, NORMAL = reduce("normal", OMEGA, 3)
assert not NORMAL and all(key(t) == key(OMEGA) for t in TRACE)
for s in ["λx.xx", "λx.x", "λf.fy", "y", f"λf.f{W}{W}"]:
    assert redexes(parse(s)) == [], s
TR, _ = reduce("normal", parse(f"(λf.f{W}{W})(λa.a)"), 2)
assert key(TR[-1]) == key(OMEGA) and len(TR) == 3
assert show(TR[1]) == "(λa.a)(λx.xx)(λx.xx)"

PANELS = [
    (r"o", r"\mathrm{SN} = \mathrm{Red}_o", [r"y", r"\lambda x.x x"], []),
    (r"o \to o", r"\mathrm{Red}_{o \to o}", [r"\lambda x.x"], [r"\lambda x.x x"]),
    (r"(o \to o) \to o", r"\mathrm{Red}_{(o \to o) \to o}", [r"\lambda f.f y", r"\lambda x.x x"],
     [r"\lambda f.f\,\omega\,\omega"]),
]
H = 2.0
GAP = 0.12
PW = (FULL - 2 * GAP) / 3
ALT = ("Three panels, for the types o, o to o and (o to o) to o. In each, an outer box of all pure terms, with Omega "
       "in it, outside a middle box SN. For o the inner box is SN itself and holds y and lambda x dot x x. For o to "
       "o the inner box Red holds lambda x dot x; lambda x dot x x is in SN but outside it. For (o to o) to o the "
       "inner box holds lambda f dot f y and lambda x dot x x; lambda f dot f omega omega is in SN but outside it.")


@figure("f7-stlc-reducibility", size=(FULL, H), alt=ALT)
def reducibility(c):
    c.view(0, FULL, 0, H)
    for i, (ty, red, inner, middle) in enumerate(PANELS):
        a = i * (PW + GAP)
        b = a + PW
        mid = (a + b) / 2
        c.label((mid, H - 0.13), r"A = " + ty, pos="center", size="footnotesize")
        top = H - 0.3
        c.rounded_rect(a + 0.01, 0.02, b - 0.01, top, 0.06, color="muted", width=0.5)
        c.text((a + 0.08, 0.16), "all terms", pos="right", size="scriptsize", color="muted", gap=0)
        c.label((b - 0.2, 0.16), r"\Omega", pos="center", size="footnotesize")
        c.rounded_rect(a + 0.08, 0.32, b - 0.08, top - 0.07, 0.06, color="series1", width=0.6)
        if middle:
            c.label((a + 0.15, top - 0.2), r"\mathrm{SN}", pos="right", size="scriptsize", color="series1", gap=0)
            c.rounded_rect(a + 0.15, 0.68, b - 0.15, top - 0.33, 0.06, color="series2", width=0.8)
            c.label((a + 0.22, top - 0.46), red, pos="right", size="scriptsize", color="series2", gap=0)
            for j, t in enumerate(middle):
                c.label((mid, 0.5), t, pos="center", size="footnotesize")
            ys = [0.93] if len(inner) == 1 else [1.0, 0.8]
        else:
            c.label((a + 0.15, top - 0.2), red, pos="right", size="scriptsize", color="series2", gap=0)
            ys = [1.1, 0.75]
        for t, y in zip(inner, ys):
            c.label((mid, y), t, pos="center", size="footnotesize")
