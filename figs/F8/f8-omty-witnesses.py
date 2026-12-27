"""F8 Chapter 8, fig:omty-witnesses. The task list of the proof of the omitting types theorem.

Nine boxes stand for the steps 0 to 8. Step 3k decides sigma_k, step 3k + 1 adds a witness for sigma_k, and step
3k + 2 keeps the tuple e_k out of Sigma_{j_k}. The program checks that the label of each box comes from its number
modulo 3 and that the boxes do not overlap.
"""

from mhb.figlib import FULL, figure, tint

N = 9
W, GAP = 1.0, 0.18
KINDS = ["decide", "witness", "omit"]
SHADE = [0.85, 0.7, 0.55]


def label(i):
    k, r = divmod(i, 3)
    return [rf"\sigma_{k}", rf"\exists \to c", rf"e_{k} \notin \Sigma_{{j_{k}}}"][r]


XS = [i * (W + GAP) for i in range(N)]
assert all(b - a > W for a, b in zip(XS, XS[1:]))
assert [KINDS[i % 3] for i in range(N)] == KINDS * 3
assert [label(i) for i in (0, 4, 8)] == [r"\sigma_0", r"\exists \to c", r"e_2 \notin \Sigma_{j_2}"]

ALT = ("A row of nine boxes numbered 0 to 8, in three groups of three, and three dots after them. In each group the "
       "first box decides a sentence sigma k, the second box adds a witness constant, and the third box makes the "
       "tuple e k fail to realize the type Sigma j k.")


@figure("f8-omty-witnesses", size=(FULL * 0.9, 1.2), alt=ALT)
def witnesses(c):
    for i, x in enumerate(XS):
        r = i % 3
        c.rounded_rect(x, 0, x + W, 0.7, 0.12, fill=tint("accent", SHADE[r]), color="muted", width=0.5)
        c.label((x + W / 2, 0.35), label(i), pos="center", size="scriptsize")
        c.label((x + W / 2, 0.7), str(i), pos="above", size="footnotesize", gap=2)
        if i < 3:
            c.text((x + W / 2, 0), KINDS[r], pos="below", size="scriptsize", gap=3)
    for t in range(3):
        c.point((XS[-1] + W + 0.3 + 0.2 * t, 0.35), r=0.8, color="muted")
