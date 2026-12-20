"""F5, Chapter 8, fig:cenum-inseparable. No decidable set separates A = {e : phi_e(e) = 0} from B = {e : phi_e(e) = 1}.

The strip is N; the shaded part is a decidable set C with A inside it and B outside it; the index c of chi_C has no
place. The program checks the case analysis of the proof of thm:cenum-inseparable: whether c is in C or not, the
value chi_C(c) = phi_c(c) puts c in B inside C or in A outside C, and both break the separation.
"""

from mhb.figlib import FULL, figure, tint

for c_in_C in (True, False):
    value = 1 if c_in_C else 0
    c_in_A, c_in_B = value == 0, value == 1
    separated = (c_in_C or not c_in_A) and not (c_in_C and c_in_B)
    assert not separated

ALT = ("A long strip marked N. Its left part is shaded and marked C, decidable. Dots marked A lie inside C, and dots "
       "marked B lie outside it, in the right part. A hollow dot marked c sits on the border of C with a question "
       "mark. An arrow into C says: then phi_c(c) = 1, so c is in B. An arrow out of C says: then phi_c(c) = 0, so "
       "c is in A.")

A_PTS = [(0.8, 1.2), (1.6, 0.7), (2.3, 1.4), (3.0, 0.9)]
B_PTS = [(6.6, 1.3), (7.4, 0.8), (8.2, 1.4), (9.0, 0.9)]
OTHER = [(5.6, 1.5), (5.9, 0.6), (9.6, 1.6), (3.6, 1.6)]


@figure("f5-cenum-inseparable", size=(FULL * 0.85, 1.9), alt=ALT)
def inseparable(c):
    c.view(-0.3, 10.3, -1.15, 2.6)
    c.rounded_rect(0.0, 0.0, 10.0, 2.2, 0.2, color="muted", width=0.5)
    c.label((9.85, 2.05), r"\mathbb{N}", pos="below left", size="footnotesize", color="muted")
    c.rounded_rect(0.25, 0.2, 4.8, 2.0, 0.2, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.label((0.4, 1.85), r"C \text{, decidable}", pos="below right", size="scriptsize", color="accent")
    for p in A_PTS:
        c.point(p, r=1.8)
    c.label((1.6, 0.7), "A", pos="below", size="scriptsize")
    for p in B_PTS:
        c.point(p, r=1.8, color="muted")
    c.label((7.4, 0.8), "B", pos="below", size="scriptsize", color="muted")
    for p in OTHER:
        c.point(p, r=1.0, color="muted", hollow=True)
    c.point((4.8, 1.1), r=2.4, hollow=True, color="accent")
    c.label((4.8, 1.1), "c\\,?", pos="above right", size="footnotesize", color="accent")
    c.arrow((4.8, 1.1), (3.6, -0.55), color="accent", width=0.5)
    c.label((3.6, -0.55), r"c \in C\text{: then } \varphi_c(c) = 1 \text{, so } c \in B", pos="left",
            size="scriptsize")
    c.arrow((4.8, 1.1), (6.0, -0.55), color="accent", width=0.5)
    c.label((6.0, -0.55), r"c \notin C\text{: then } \varphi_c(c) = 0 \text{, so } c \in A", pos="right",
            size="scriptsize")
