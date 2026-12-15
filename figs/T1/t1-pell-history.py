"""T1, Chapter 8, fig:pell-history. A time line of the equation x^2 - d y^2 = 1, not drawn to scale.

The dates follow the MacTutor article on Pell's equation (Brahmagupta 628, Bhaskara II 1150, Fermat's challenge
1657) and Lenstra's survey in the Notices of the AMS (2002): the cattle problem credited to Archimedes, Lagrange's
proof written in 1768, Lessing's publication of the cattle problem in 1773, Amthor's partial solution in 1880, and
the complete computer solution of Williams, German and Zarnke in 1965.
"""

from mhb.figlib import FULL, figure

EVENTS = [
    ("c. 250 BC", "cattle problem", "(Archimedes)"),
    ("628", "Brahmagupta:", "composition"),
    ("1150", "Bhaskara II:", "chakravala"),
    ("1657", "Fermat's", "challenge"),
    ("1768", "Lagrange:", "first proof"),
    ("1773", "Lessing finds", "the cattle problem"),
    ("1880", "Amthor:", "206545 digits"),
    ("1965", "full solution", "by computer"),
]
YEARS = [-250, 628, 1150, 1657, 1768, 1773, 1880, 1965]
assert YEARS == sorted(YEARS) and len(YEARS) == len(EVENTS)

ALT = ("A horizontal time line with eight evenly spaced marks, not to scale: about 250 BC, the cattle problem "
       "credited to Archimedes; 628, Brahmagupta's composition; 1150, Bhaskara II's chakravala; 1657, Fermat's "
       "challenge; 1768, Lagrange's first proof; 1773, Lessing finds the cattle problem; 1880, Amthor finds that the "
       "answer has 206545 digits; 1965, the full solution by computer.")


@figure("t1-pell-history", size=(FULL, 1.5), aspect="auto", alt=ALT)
def plot(c):
    n = len(EVENTS)
    c.view(-0.6, n - 0.4, -1.25, 1.25)
    c.segment((-0.5, 0), (n - 0.5, 0), color="muted", width=0.8)
    for i, (year, a, b) in enumerate(EVENTS):
        up = i % 2 == 0
        s = 1 if up else -1
        c.segment((i, 0), (i, 0.25 * s), color="muted", width=0.6)
        c.point((i, 0), color="series1", r=1.4)
        c.text((i, -0.18 * s), year, pos="below" if up else "above", size="scriptsize", color="series2")
        c.text((i, 0.62 if up else -0.3), a, pos="above" if up else "below", size="scriptsize")
        c.text((i, 0.3 if up else -0.62), b, pos="above" if up else "below", size="scriptsize")
