"""F5, Chapter 9, fig:ginc-lob. The proof of Löb's theorem as a chain of theorems of T.

The diagonal lemma gives L with L <-> (Box L -> phi). D1, D2 and D3 give Box L -> Box phi, the hypothesis gives
Box L -> phi, which is L by its choice; D1 gives Box L, and modus ponens gives phi. The program checks the chain: each
step names its reason, the reasons of thm:ginc-lob appear in order, and the last line is phi.
"""

from f5kit import box

from mhb.figlib import FULL, figure

CHAIN = [(r"L \leftrightarrow (\mdlgwhtsquare L \to \varphi)", None),
         (r"\mdlgwhtsquare L \to \mdlgwhtsquare \varphi", r"\mathrm{D1}, \mathrm{D2}, \mathrm{D3}"),
         (r"\mdlgwhtsquare L \to \varphi", r"\text{hypothesis}"),
         (r"L", r"\text{choice of } L"),
         (r"\mdlgwhtsquare L", r"\mathrm{D1}"),
         (r"\varphi", r"\text{modus ponens}")]
assert CHAIN[-1][0] == r"\varphi" and all(r for _, r in CHAIN[1:])
assert [r for _, r in CHAIN].index(r"\mathrm{D1}") == 4

ALT = ("Six boxes in two rows of three, joined by arrows, each a theorem of T. Top row: L if and only if Box L "
       "implies phi, from the diagonal lemma; then Box L implies Box phi, by D1, D2 and D3; then Box L implies phi, "
       "by the hypothesis. Bottom row: L, by the choice of L; then Box L, by D1; then phi, by modus ponens.")

W, GAP = 2.4, 1.3


@figure("f5-ginc-lob", size=(FULL, 1.75), alt=ALT)
def lob(c):
    c.view(-1.4, 10.6, -2.1, 1.05)
    c.label((-0.1, 0.0), r"\text{diagonal lemma}", pos="left", size="tiny", color="muted")
    c.label((0.0, 0.45), r"\text{theorems of } T", pos="above right", size="tiny", color="muted")
    for k, (t, why) in enumerate(CHAIN):
        row, col = divmod(k, 3)
        x0, y = col * (W + GAP), -1.4 * row
        box(c, x0, y - 0.3, x0 + W, y + 0.3, t, accent=k == len(CHAIN) - 1, size="scriptsize", math=True)
        if why and col:
            c.arrow((x0 - GAP + 0.05, y), (x0 - 0.05, y), width=0.5)
            c.label((x0 - GAP / 2, y + 0.05), why, pos="above", size="tiny", color="muted")
        elif why:
            c.arrow((2 * (W + GAP) + W / 2, -0.32), (W / 2, y + 0.32), width=0.5)
            c.label((W / 2 + 0.1, y + 0.5), why, pos="right", size="tiny", color="muted", halo=True)
