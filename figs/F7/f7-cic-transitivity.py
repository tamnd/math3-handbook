"""F7, Chapter 9, fig:cic-transitivity. Three terms of Lean on which definitional equality is not transitive.

TERMS are a, b and c of Section 9.7, and EQUAL the replies of Lean 4.36.0 to `rfl` for each pair (scratch files on
server3): a ≡ b and b ≡ c are accepted, a ≡ c is refused with "Not a definitional equality". The program checks that
the accepted pairs chain from a to c and that the pair of the ends is the refused one.
"""

from mhb.figlib import FULL, figure

TERMS = {
    "a": r"a = f\,F\,x\,h",
    "b": r"b = f\,F\,x\,(\mathrm{Acc.intro}\,x\,h')",
    "c": r"c = F\,x\,h'\,(\lambda y\,q.\,f\,F\,y\,(h'\,y\,q))",
}
EQUAL = {("a", "b"): (True, "proof irrelevance"), ("b", "c"): (True, r"\delta, \iota"),
         ("a", "c"): (False, "refused")}
assert [p for p, (ok, _) in EQUAL.items() if ok] == [("a", "b"), ("b", "c")]
assert not EQUAL[("a", "c")][0]

H = 1.55
POS = {"a": (0.9, 0.3), "b": (FULL / 2, H - 0.25), "c": (FULL - 1.2, 0.3)}
ALT = ("A triangle of three terms. At the top b, f F x applied to Acc.intro x h prime. Bottom left a, f F x h. "
       "Bottom right c, F x h prime applied to the function of y and q that gives f F y of h prime y q. The side "
       "from a to b is solid and labelled proof irrelevance. The side from b to c is solid and labelled delta and "
       "iota. The side from a to c is dashed and labelled refused.")


@figure("f7-cic-transitivity", size=(FULL, H), alt=ALT)
def transitivity(c):
    c.view(0, FULL, 0, H)
    for k, tex in TERMS.items():
        c.label(POS[k], tex, pos="center", gap=0, size="footnotesize")
    off = {"a": (0.25, 0.12), "b": (0.0, -0.13), "c": (-0.6, 0.12)}
    for (p, q), (ok, word) in EQUAL.items():
        P = (POS[p][0] + off[p][0] + (0.0 if p != "b" else (-0.3 if q == "a" else 0.3)), POS[p][1] + off[p][1])
        Q = (POS[q][0] + (0.0 if q != "b" else (-0.3 if p == "a" else 0.3)) + (off[q][0] if q != "c" else -0.4),
             POS[q][1] + off[q][1])
        col = "series1" if ok else "series2"
        c.segment(P, Q, color=col, width=0.7, dash="solid" if ok else "dashed")
        mx, my = (P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2
        if p == "a" and q == "c":
            c.text((mx, my - 0.13), word, size="scriptsize", color=col)
        elif word.startswith("\\"):
            c.label((mx + 0.1, my + 0.03), word, pos="right", gap=0, size="scriptsize", color=col)
        else:
            c.text((mx - 0.1, my + 0.03), word, pos="left", size="scriptsize", color=col)
