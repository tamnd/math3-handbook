"""F2, Chapter 11, fig:inc-map. Theories of arithmetic from left to right: Presburger arithmetic, then the chain
Q, PA, PA with Con_PA, Th(N), each with its marks for completeness and for its set of axioms.

The program checks the boxes are ordered and do not overlap, and that exactly the complete theories are shaded.
"""

from mhb.figlib import FULL, figure, tint

THEORIES = [
    (r"\mathsf{Pr}", 1.0, 1.4, True, ["complete", "decidable"]),
    (r"\mathsf{Q}", 3.7, 1.4, False, ["not complete", "decidable axioms"]),
    (r"\mathsf{PA}", 6.1, 1.4, False, ["not complete", "decidable axioms"]),
    (r"\mathsf{PA} \cup \{\mathrm{Con}_{\mathsf{PA}}\}", 8.9, 2.6, False, ["not complete", "decidable axioms"]),
    (r"\operatorname{Th}(\mathfrak{N})", 11.9, 1.8, True, ["complete", "not listable"]),
]
assert all(a[1] + a[2] / 2 + 0.5 < b[1] - b[2] / 2 for a, b in zip(THEORIES, THEORIES[1:]))
assert THEORIES[-1][1] + THEORIES[-1][2] / 2 < (FULL - 0.12) * 2.54
assert [t[3] for t in THEORIES] == [True, False, False, False, True]

ALT = ("Five boxes in a row. Left, apart from the others: Pr, shaded, marked complete and decidable. Then a chain "
       "joined by subset signs: Q, PA, and PA with Con_PA, each marked not complete and decidable axioms, under a "
       "brace labelled first incompleteness theorem; and last Th(N), shaded, marked complete and not listable.")

H_IN = 1.4
Y = 1.95


@figure("f2-inc-map", size=(FULL, H_IN), alt=ALT)
def theory_map(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    for name, x, w, complete, marks in THEORIES:
        c.rounded_rect(x - w / 2, Y - 0.32, x + w / 2, Y + 0.32, 0.15, color="accent" if complete else "muted",
                       width=0.6, fill=tint("accent", 0.85) if complete else None)
        c.label((x, Y), name, pos="center", size="footnotesize")
        for j, m in enumerate(marks):
            c.text((x, 1.15 - 0.42 * j), m, size="scriptsize", color="accent" if complete else "muted")
    for a, b in zip(THEORIES[1:], THEORIES[2:]):
        c.label((0.5 * (a[1] + a[2] / 2 + b[1] - b[2] / 2), Y), r"\subseteq", pos="center", size="footnotesize")
    c.segment((2.45, 0.3), (2.45, H - 0.3), color="light", width=0.5, dash="dashed")
    q, pc = THEORIES[1], THEORIES[3]
    c.brace((q[1] - q[2] / 2, Y + 0.45), (pc[1] + pc[2] / 2, Y + 0.45), size="scriptsize",
            label=r"\text{first incompleteness theorem}")
