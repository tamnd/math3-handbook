"""F9, Chapter 12, fig:fpax-dictionary. The words of Chapter 5 beside the words of Section 12.4."""

from mhb.figlib import FULL, figure, tint

ROWS = [
    (r"\text{a poset } \mathbb{P} \text{ in } M", r"\text{an algebra } \mathbb{B} = \operatorname{RO}(\mathbb{P})"),
    (r"\text{an entry } (\pi, p) \text{ of a name}", r"\text{an entry } (\pi, e(p)) \text{ of a name}"),
    (r"p \Vdash \varphi", r"e(p) \le \lVert \varphi \rVert"),
    (r"\mathbb{1} \Vdash \varphi", r"\lVert \varphi \rVert = 1"),
    (r"\text{a dense set of conditions}", r"\text{a join with the value } 1"),
    (r"\varphi \text{ is true in } M[G]", r"\text{no word: there is no } G"),
]
HEAD = ("Chapter 5", "Section 12.4")
W, STEP = 4.3, 0.62

ALT = ("A table with two columns, Chapter 5 and Section 12.4, and six rows. A poset P in M stands beside an algebra B, "
       "the regular open algebra of P. An entry (pi, p) of a name stands beside an entry (pi, e(p)) of a name. p forces "
       "phi stands beside e(p) is at most the value of phi. The largest condition forces phi stands beside the value of "
       "phi is 1. A dense set of conditions stands beside a join with the value 1. phi is true in M[G] stands beside "
       "no word: there is no G.")


@figure("f9-fpax-dictionary", size=(FULL * 0.85, 2.3), alt=ALT)
def dictionary(c):
    top = len(ROWS) * STEP
    c.polygon([(0, 0), (W, 0), (W, top), (0, top)], fill=tint("accent", 0.9), color="white", width=0.1)
    for x, words in ((-W / 2, HEAD[0]), (W / 2, HEAD[1])):
        c.text((x, top + STEP / 2), words, size="footnotesize")
    for k in range(len(ROWS) + 1):
        c.segment((-W, k * STEP), (W, k * STEP), color="ink" if k in (0, len(ROWS)) else "light",
                  width=0.9 if k in (0, len(ROWS)) else 0.5)
    c.segment((0, 0), (0, top + STEP), color="muted", width=0.7)
    for k, (left, right) in enumerate(ROWS):
        y = top - (k + 0.5) * STEP
        c.label((-W / 2, y), left, pos="center", size="footnotesize")
        c.label((W / 2, y), right, pos="center", size="footnotesize")
