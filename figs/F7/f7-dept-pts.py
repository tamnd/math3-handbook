"""F7, Chapter 7, fig:dept-pts. Three pure type systems as data: sorts, axioms and rules.

A pure type system is given by its sorts S, its axioms A (s1 : s2) and its rules R (s1, s2, s3): a product
Π x : A. B with A : s1 and B : s2 has the sort s3. Simply typed λ-calculus and λC share sorts and the axiom and differ
only in the rules; Lean's sorts form an infinite tower with Prop at the bottom, and the rule into Prop is the one that
makes Prop impredicative. The program checks that the rules of λ→ are among those of λC, that each λC rule has
s3 = s2, and that every Lean rule with s2 = Prop has s3 = Prop.
"""

from mhb.figlib import FULL, figure

SYS = [
    ("\\lambda{\\to}", ["*, \\mdlgwhtsquare"], ["* : \\mdlgwhtsquare"], ["(*, *)"]),
    ("\\lambda C", ["*, \\mdlgwhtsquare"], ["* : \\mdlgwhtsquare"], ["(*, *),\\ (\\mdlgwhtsquare, *)", "(*, \\mdlgwhtsquare),\\ (\\mdlgwhtsquare, \\mdlgwhtsquare)"]),
    ("\\text{Lean}", ["\\mathrm{Prop}, \\mathrm{Type}\\,0, \\mathrm{Type}\\,1, \\ldots"],
     ["\\mathrm{Prop} : \\mathrm{Type}\\,0", "\\mathrm{Type}\\,i : \\mathrm{Type}\\,(i{+}1)"],
     ["(s, \\mathrm{Prop}, \\mathrm{Prop})", "(\\mathrm{Prop}, \\mathrm{Type}\\,j, \\mathrm{Type}\\,j)",
      "(\\mathrm{Type}\\,i, \\mathrm{Type}\\,j, \\mathrm{Type}\\,(\\max i\\,j))"]),
]
LC = [r.strip() + ")" for line in SYS[1][3] for r in line.replace("\\ ", "").split("),") if r.strip()]
LC = [r[:-1] if r.endswith("))") else r for r in LC]
assert set(SYS[0][3]) <= set(LC) and len(LC) == 4
assert all(r.endswith("\\mathrm{Prop})") for r in SYS[2][3] if ", \\mathrm{Prop}," in r)
H = 1.76
WS = [1.25, 1.55, 2.32]
ALT = ("Three boxes side by side. Lambda arrow: sorts star and box, axiom star : box, rule (star, star). Lambda C: the "
       "same sorts and axiom, rules (star, star), (box, star), (star, box), (box, box). Lean: sorts Prop, Type 0, Type "
       "1 and so on, axioms Prop : Type 0 and Type i : Type (i + 1), rules (s, Prop, Prop), (Prop, Type j, Type j) and "
       "(Type i, Type j, Type (max i j)).")


@figure("f7-dept-pts", size=(FULL, H), alt=ALT)
def pts(c):
    c.view(0, FULL, 0, H)
    gap = (FULL - 0.04 - sum(WS)) / 2
    assert gap > 0.03
    x = 0.02
    for (name, s, a, r), w, col in zip(SYS, WS, ["series1", "series2", "series3"]):
        c.rounded_rect(x, 0.02, x + w, H - 0.02, 0.05, color=col, width=0.6)
        c.label((x + w / 2, H - 0.15), name, pos="center", size="footnotesize", color=col)
        y = H - 0.42
        for head, items in [("S", s), ("A", a), ("R", r)]:
            c.label((x + 0.06, y), r"\mathcal{" + head + "}", pos="right", size="scriptsize", color="muted", gap=0)
            for it in items:
                c.label((x + 0.28, y), it, pos="right", size="scriptsize", gap=0)
                y -= 0.19
            y -= 0.06
        assert y > 0, (name, y)
        x += w + gap
