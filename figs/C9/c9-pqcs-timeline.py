"""C9, Chapter 11, fig:pqcs-timeline. The dates of the NIST process for post-quantum standards.

Each date is copied from a page of NIST, accessed on 25 December 2026: the timeline of the project (call, rounds,
choice of 2022, drafts, standards), the news of 11 March 2025 (HQC), NIST IR 8610 of May 2026 (third round of the
additional signatures) and the project page (removal of the old schemes by 2035). The program asserts that the
dates are in order and that the counts of the rounds fall: 82 submissions, 69 in round 1, 26 in round 2 and
7 + 8 = 15 in round 3.
"""

from datetime import date

from mhb.figlib import figure, style

EVENTS = [  # (date, words, side, height, place of the words)
    (date(2016, 12, 20), "call", 1, 1, "above"),
    (date(2017, 12, 21), "round 1: 69", -1, 1, "below"),
    (date(2019, 1, 30), "round 2: 26", 1, 1, "above"),
    (date(2020, 7, 22), "round 3: 7 + 8", -1, 2, "below"),
    (date(2022, 7, 5), "4 chosen", 1, 1, "above"),
    (date(2023, 8, 24), "3 drafts", -1, 1, "below"),
    (date(2024, 8, 13), "FIPS 203, 204, 205", 1, 3, "above"),
    (date(2025, 3, 11), "HQC chosen", -1, 2, "below"),
    (date(2026, 5, 14), "9 signatures in round 3", 1, 2, "above right"),
]
LATER = (2035, "old schemes removed")

DAYS = [d.toordinal() for d, *_ in EVENTS]
assert DAYS == sorted(DAYS)
ROUNDS = [82, 69, 26, 7 + 8]
assert ROUNDS == sorted(ROUNDS, reverse=True) and ROUNDS[-1] == 15


def year(d):
    start = date(d.year, 1, 1).toordinal()
    return d.year + (d.toordinal() - start) / (date(d.year + 1, 1, 1).toordinal() - start)


ALT = ("A time line from 2016 to 2036 with marks every two years. Stems above and below the line mark the call of "
       "December 2016, round 1 with 69 submissions in December 2017, round 2 with 26 in January 2019, round 3 "
       "with 7 finalists and 8 alternates in July 2020, the 4 schemes chosen in July 2022, the 3 drafts of August "
       "2023, the standards FIPS 203, 204 and 205 of August 2024, HQC chosen in March 2025 and 9 signature schemes "
       "in round 3 in May 2026. A dashed stem at 2035 marks the planned removal of the old schemes.")


@figure("c9-pqcs-timeline", size=(5.3, 1.9), aspect="auto", alt=ALT)
def timeline(c):
    c.view(2015.3, 2037.2, -3.2, 3.6)
    c.arrow((2015.5, 0), (2037, 0), width=style.AXIS)
    for y in range(2016, 2037, 2):
        c.tick((y, 0), length=3.0)
        c.label((y, 0), str(y), pos="below", size="scriptsize", gap=3) if y % 4 == 0 else None
    for d, words, side, h, place in EVENTS:
        x = year(d)
        top = side * (0.9 + 0.95 * (h - 1))
        c.segment((x, 0), (x, top), width=style.CTRL)
        c.point((x, 0), r=1.4)
        c.text((x, top), words, pos=place, size="footnotesize", gap=2)
    x, words = LATER
    c.segment((x, 0), (x, 0.9), width=style.CTRL, dash="dashed")
    c.point((x, 0), r=1.4, hollow=True)
    c.text((x, 0.9), words, pos="above", size="footnotesize", gap=2)
