"""F5, Chapter 9, fig:ginc-derivability. The three derivability conditions, each as a move from premises to a
conclusion.

D1 goes from a theorem of T to the theorem Box phi; D2 from Box(phi -> psi) and Box phi to Box psi inside T; D3 from
Box phi to Box Box phi inside T, as D1 for a Sigma_1 sentence that PA proves
equivalent to Box phi. The program checks that the three panels
name D1, D2 and D3 in order and that only D1 has a premise outside T.
"""

from f5kit import box

from mhb.figlib import FULL, figure

PANELS = [("D1", [r"T \vdash \varphi"], r"T \vdash \mdlgwhtsquare \varphi", True),
          ("D2", [r"\mdlgwhtsquare (\varphi \to \psi)", r"\mdlgwhtsquare \varphi"], r"\mdlgwhtsquare \psi", False),
          ("D3", [r"\mdlgwhtsquare \varphi"], r"\mdlgwhtsquare \mdlgwhtsquare \varphi", False)]
assert [p[0] for p in PANELS] == ["D1", "D2", "D3"]
assert [p[3] for p in PANELS] == [True, False, False]

ALT = ("Three panels side by side. D1: from T proves phi, an arrow to T proves Box phi, marked a theorem about T. "
       "D2: from Box of phi implies psi and Box phi, an arrow to Box psi, marked modus ponens inside T. D3: from Box "
       "phi, an arrow to Box Box phi, marked D1 inside T, since Box phi is Sigma_1 in PA.")

NOTES = [r"\text{a theorem about } T", r"\text{modus ponens in } T", r"\mdlgwhtsquare \varphi \text{ is } \Sigma_1 \text{ in } \mathsf{PA}"]


@figure("f5-ginc-derivability", size=(FULL, 1.2), alt=ALT)
def derivability(c):
    c.view(-0.2, 11.2, -0.9, 1.0)
    for k, (name, prem, concl, outside) in enumerate(PANELS):
        x0 = 3.75 * k
        c.label((x0 + 1.75, 0.8), rf"\mathrm{{{name}}}", pos="center", size="scriptsize", color="accent")
        for i, p in enumerate(prem):
            c.label((x0 + 0.9, 0.25 - 0.45 * i), p, pos="center", size="scriptsize")
        y = 0.25 - 0.225 * (len(prem) - 1)
        c.arrow((x0 + 1.75, y), (x0 + 2.35, y), width=0.5, color="accent")
        box(c, x0 + 2.4, y - 0.28, x0 + 3.5, y + 0.28, concl, size="scriptsize", math=True)
        c.label((x0 + 1.75, -0.65), NOTES[k], pos="center", size="tiny", color="muted")
