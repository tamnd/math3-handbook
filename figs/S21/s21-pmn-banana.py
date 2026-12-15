"""S21, Chapter 2, fig:pmn-banana. The 12 labelled arrangements of B, A1, A2, A3, N1, N2 that give the word BANANA
when the labels are removed: 3! orders of the labels on the A's times 2! orders of the labels on the N's."""

from itertools import permutations

from mhb.figlib import FULL, figure

WORD = "BANANA"


def labelled(a_labels, n_labels):
    """The word BANANA with the labels put on its letters A and N in the given orders."""
    a, n = iter(a_labels), iter(n_labels)
    out = []
    for ch in WORD:
        if ch == "A":
            out.append(r"\mathrm{A}_{%d}" % next(a))
        elif ch == "N":
            out.append(r"\mathrm{N}_{%d}" % next(n))
        else:
            out.append(r"\mathrm{B}")
    return r"\,".join(out)


@figure("s21-pmn-banana", size=(FULL * 0.7, 1.7), alt="Twelve labelled words in two columns of six. Each word is B, A, N, A, N, A with labels 1, 2, 3 on the letters A in some order and labels 1, 2 on the letters N in some order. The left column has N1 before N2 and the right column has N2 before N1.")
def banana(c):
    a_orders = list(permutations((1, 2, 3)))
    n_orders = list(permutations((1, 2)))
    assert len(a_orders) * len(n_orders) == 12
    words = {(a, n): labelled(a, n) for a in a_orders for n in n_orders}
    assert len(set(words.values())) == 12
    for j, n in enumerate(n_orders):
        for i, a in enumerate(a_orders):
            c.label((2.0 * j, -0.26 * i), words[(a, n)], pos="center", size="footnotesize")
    c.text((1.0, 0.38), "all 12 give BANANA", pos="center", size="footnotesize")
