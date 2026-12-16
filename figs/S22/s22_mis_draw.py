"""Data for the figures of S22, Chapter 11.

UCB gives, for the six largest departments A to F of the graduate school of the University of California, Berkeley,
in the autumn of 1973, the numbers (men admitted, men who applied, women admitted, women who applied). The numbers
are those of the data set UCBAdmissions of R, which reproduces the six departments of Bickel, Hammel and O'Connell
(1975).
"""
UCB = {
    "A": (512, 825, 89, 108),
    "B": (353, 560, 17, 25),
    "C": (120, 325, 202, 593),
    "D": (138, 417, 131, 375),
    "E": (53, 191, 94, 393),
    "F": (22, 373, 24, 341),
}
MEN_IN = sum(v[0] for v in UCB.values())
MEN = sum(v[1] for v in UCB.values())
WOMEN_IN = sum(v[2] for v in UCB.values())
WOMEN = sum(v[3] for v in UCB.values())
assert (MEN_IN, MEN, WOMEN_IN, WOMEN) == (1198, 2691, 557, 1835) and MEN + WOMEN == 4526
