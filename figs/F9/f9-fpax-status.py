"""F9, Chapter 12, fig:fpax-status. Theorems of the volume and the systems that have a proof, on 25 December 2026."""

from mhb.figlib import FULL, figure, tint

SYSTEMS = ("Isabelle/ZF", "Lean 3", "Lean 4")
ROWS = [        # full: published and refereed; claim: files that only their author reports; none: we found none
    ("AC by the class L", "3", ("full", "none", "claim")),
    ("GCH holds in L", "3", ("none", "none", "none")),
    ("the forcing theorem or its Boolean form", "5", ("full", "full", "claim")),
    ("a model without CH", "6", ("full", "full", "claim")),
    ("ZFC proves neither CH nor its negation", "6", ("none", "full", "claim")),
    ("Easton's theorem", "8", ("none", "none", "none")),
    ("a model of Martin's axiom", "9", ("none", "none", "none")),
    ("a measurable cardinal gives V ≠ L", "10", ("none", "none", "none")),
    ("Borel games are determined", "11", ("none", "none", "full")),
]
FULL_ROWS = [r for r in ROWS if "full" in r[2]]
assert len(FULL_ROWS) == 5 and {r[1] for r in FULL_ROWS} == {"3", "5", "6", "11"}

ALT = ("A table with nine theorems of this volume and three systems, Isabelle/ZF, Lean 3 and Lean 4. AC by the class L, "
       "Chapter 3: published in Isabelle/ZF, claimed in Lean 4. GCH holds in L, Chapter 3: none found. The forcing "
       "theorem or its Boolean form, Chapter 5, and a model without CH, Chapter 6: published in Isabelle/ZF and in "
       "Lean 3, claimed in Lean 4. ZFC proves neither CH nor its negation, Chapter 6: published in Lean 3, claimed in "
       "Lean 4. Easton's theorem, Chapter 8, a model of Martin's axiom, Chapter 9, and a measurable cardinal gives V "
       "not equal to L, Chapter 10: none found. Borel games are determined, Chapter 11: published in Lean 4.")


@figure("f9-fpax-status", size=(FULL, 2.9), alt=ALT)
def status(c):
    step, xs = 0.56, (8.6, 10.6, 12.2)
    top = len(ROWS) * step
    c.text((0, top + 0.35), "theorem", pos="right", size="scriptsize", gap=0)
    c.text((6.9, top + 0.35), "chapter", size="scriptsize")
    for x, name in zip(xs, SYSTEMS):
        c.text((x, top + 0.35), name, size="scriptsize")
    for k, (name, chapter, marks) in enumerate(ROWS):
        y = top - (k + 0.5) * step
        if k % 2 == 0:
            c.polygon([(0, y - step / 2), (13, y - step / 2), (13, y + step / 2), (0, y + step / 2)],
                      fill=tint("accent", 0.93), color="white", width=0.1)
        c.text((0, y), name, pos="right", size="scriptsize", gap=3)
        c.text((6.9, y), chapter, size="scriptsize")
        for x, mark in zip(xs, marks):
            if mark == "none":
                c.segment((x - 0.12, y), (x + 0.12, y), color="muted", width=0.8)
            else:
                c.circle((x, y), 0.14, color="ink", width=1.0, fill="ink" if mark == "full" else "white")
    c.segment((0, top), (13, top), color="ink", width=0.9)
    c.segment((0, 0), (13, 0), color="ink", width=0.9)
