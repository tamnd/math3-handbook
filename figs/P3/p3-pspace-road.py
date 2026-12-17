"""P3, Chapter 1, fig:pspace-road. From the statements of P1 to the chapters of P3 that prove them in general.

Each row joins a statement that P1 proved in a special case, or stated, to the chapter of P3 that proves it in
full. The program checks that the rows name chapters 1 to 13 of the plan only and that no chapter repeats.
"""

from mhb.figlib import FULL, figure, tint

ROWS = [
    ("probability on a σ-algebra (P1, 1)", "1  laws and σ(X)"),
    ("zero-one laws stated (P1, 2)", "3  Kolmogorov's 0-1 law"),
    ("strong law, fourth moment (P1, 10)", "4  strong law, finite mean"),
    ("mgf fixes the law (P1, 9)", "6  characteristic functions"),
    ("CLT with an mgf (P1, 11)", "7  Lindeberg-Feller"),
    ("E[X | Y] for discrete Y (P1, 8)", "9  E[X | G] for a σ-algebra G"),
    ("Wald's identity stated (P1, 8)", "10  optional stopping"),
    ("chains in discrete time (P1, 12)", "12  chains in continuous time"),
]
CH = [int(r.split()[0]) for _, r in ROWS]
assert len(set(CH)) == len(CH) and all(1 <= c <= 13 for c in CH) and CH == sorted(CH)

ALT = ("Two columns of eight boxes with an arrow from each left box to the right box in its row. Left, the "
       "statements of P1: probability on a sigma-algebra, zero-one laws stated, the strong law with a fourth moment, "
       "the moment generating function fixes the law, the CLT with a moment generating function, conditional "
       "expectation given a discrete variable, Wald's identity stated, and chains in discrete time. Right, "
       "the chapters of P3: 1 laws and sigma(X), 3 Kolmogorov's 0-1 law, 4 strong law with a finite mean, "
       "6 characteristic functions, 7 Lindeberg-Feller, 9 conditional expectation given a sigma-algebra, "
       "10 optional stopping, 12 chains in continuous time.")

LW, RW, GAP, H, STEP = 4.6, 4.3, 1.3, 0.42, 0.55


@figure("p3-pspace-road", size=(FULL, 2.9), aspect="auto", alt=ALT)
def road(c):
    c.text((LW / 2, 0.55), "P1: special cases", color="muted", size="footnotesize")
    c.text((LW + GAP + RW / 2, 0.55), "P3: in general", color="accent", size="footnotesize")
    for i, (left, right) in enumerate(ROWS):
        y = -i * STEP
        c.rounded_rect(0, y - H / 2, LW, y + H / 2, 0.08, color="muted", width=0.5, fill="white")
        c.text((0.12, y), left, pos="right", size="footnotesize")
        x0 = LW + GAP
        c.rounded_rect(x0, y - H / 2, x0 + RW, y + H / 2, 0.08, color="accent", width=0.5,
                       fill=tint("accent", 0.9))
        c.text((x0 + 0.12, y), right, pos="right", size="footnotesize")
        c.arrow((LW + 0.08, y), (x0 - 0.08, y), width=0.5)
