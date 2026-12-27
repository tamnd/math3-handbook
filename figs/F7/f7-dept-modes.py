"""F7, Chapter 7, fig:dept-modes. The bidirectional rules of alg:dept-check, inference above and checking below.

In a rule of inference the type comes out of the term (⇒); in a rule of checking the type goes in (⇐). The top row
holds the rules var, ann, app and the projections; the bottom row holds λ, the pair and the switch, which changes
mode and asks for the conversion A' ≡ A. The program checks that each rule has a term former of its own: the
introductions (λ, pair) check, the eliminations and variables infer, and only the switch has no former.
"""

from f7dept import rule, tw

from mhb.figlib import FULL, figure

INFER = [
    ("var", [], r"\Gamma \vdash x \Rightarrow A", r"(x : A \in \Gamma)"),
    ("ann", [r"\Gamma \vdash A \Rightarrow s", r"\Gamma \vdash t \Leftarrow A"], r"\Gamma \vdash (t : A) \Rightarrow A", ""),
    ("app", [r"\Gamma \vdash f \Rightarrow \Pi x{:}A.B", r"\Gamma \vdash a \Leftarrow A"],
     r"\Gamma \vdash f\,a \Rightarrow B[x := a]", ""),
    ("snd", [r"\Gamma \vdash p \Rightarrow \Sigma x{:}A.B"], r"\Gamma \vdash \mathrm{snd}\,p \Rightarrow B[x := \mathrm{fst}\,p]", ""),
]
CHECK = [
    ("lam", [r"\Gamma, x : A \vdash b \Leftarrow B"], r"\Gamma \vdash \lambda x.b \Leftarrow \Pi x{:}A.B", ""),
    ("pair", [r"\Gamma \vdash a \Leftarrow A", r"\Gamma \vdash b \Leftarrow B[x := a]"],
     r"\Gamma \vdash (a, b) \Leftarrow \Sigma x{:}A.B", ""),
    ("switch", [r"\Gamma \vdash t \Rightarrow A'", r"A' \equiv A"], r"\Gamma \vdash t \Leftarrow A", ""),
]
FORMER = {"var": "variable", "ann": "annotation", "app": "elimination", "snd": "elimination", "lam": "introduction",
          "pair": "introduction", "switch": None}
assert all(FORMER[n] != "introduction" for n, *_ in INFER) and all(FORMER[n] in ("introduction", None) for n, *_ in CHECK)
H = 2.45
COLW = (FULL - 0.12) / 2


def width(r):
    _, prem, concl, side = r
    return max(tw(concl), sum(tw(p) for p in prem) + 0.22 * max(len(prem) - 1, 0))


ALT = ("Two boxes of rules side by side. Left box, infer, the type comes out: var, Gamma proves x infers A when x : "
       "A is in Gamma; ann, from A infers a sort s and t checks against A, (t : A) infers A; app, from f infers Pi x "
       ": A dot B and a checks against A, f a infers B with a put for x; snd, from p infers Sigma x : A dot B, snd p "
       "infers B with fst p put for x. Right box, check, the type goes in: lam, from Gamma, x : A proves b checks "
       "against B, lambda x dot b checks against Pi x : A dot B; pair, from a checks against A and b checks against "
       "B with a put for x, the pair (a, b) checks against Sigma x : A dot B; switch, from t infers A prime and A "
       "prime is convertible with A, t checks against A.")


@figure("f7-dept-modes", size=(FULL, H), alt=ALT)
def modes(c):
    c.view(0, FULL, 0, H)
    for col_i, (rules, col, head) in enumerate([(INFER, "series1", r"\text{infer: the type comes out}"),
                                               (CHECK, "series2", r"\text{check: the type goes in}")]):
        x0 = 0.02 + col_i * (COLW + 0.08)
        c.rounded_rect(x0, 0.02, x0 + COLW, H - 0.02, 0.06, color=col, width=0.6)
        c.label((x0 + COLW / 2, H - 0.14), head, pos="center", size="scriptsize", color=col)
        step = (H - 0.32) / len(INFER)
        for i, r in enumerate(rules):
            name, prem, concl, side = r
            assert width(r) + (tw(side) if side else 0) < COLW - 0.5, (name, width(r))
            yb = H - 0.32 - step * i - step / 2 + 0.02
            mid = x0 + 0.42 + (COLW - 0.5) / 2
            c.text((x0 + 0.06, yb), name, pos="right", size="scriptsize", color="muted")
            hw = rule(c, mid, yb, prem, concl, col=col)
            if side:
                c.label((mid + hw + 0.06, yb), side, pos="right", size="scriptsize", color="muted", gap=0)
