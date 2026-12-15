"""T1, Chapter 11, fig:prt-factoring-records. The RSA challenge numbers by the year they were factored.

The data, from the list of RSA numbers: digits and year (with the month as a fraction) for RSA-100 (1991.3) to
RSA-250 (2020.2). RSA-576, RSA-640, RSA-704 and RSA-768 have 174, 193, 212 and 232 digits. Each point that set a
new record for the number of digits is drawn in the accent colour and joined to the next record; the others are
muted. The program checks that the records rise and that RSA-250 is the last.
"""

from mhb.figlib import FULL, figure

DATA = [(100, 1991.3), (110, 1992.3), (120, 1993.5), (129, 1994.3), (130, 1996.3), (140, 1999.1), (155, 1999.6),
        (160, 2003.3), (174, 2003.95), (150, 2004.3), (200, 2005.4), (193, 2005.9), (232, 2009.95),
        (170, 2009.95), (180, 2010.4), (190, 2010.9), (212, 2012.55), (210, 2013.7), (220, 2016.4),
        (230, 2018.6), (240, 2019.9), (250, 2020.15), (232, 2020.15)]
DATA.sort(key=lambda t: (t[1], -t[0]))
REC, best = [], 0
for d, y in DATA:
    if d > best:
        REC.append((y, d))
        best = d
assert REC[0] == (1991.3, 100) and REC[-1] == (2020.15, 250) and len(REC) == 13

ALT = ("A plot of digits against year from 1990 to 2021. Record points climb from 100 digits in 1991 through 129 "
       "in 1994, 155 in 1999, 200 in 2005 and 232 in 2009 to 240 in 2019 and 250 in 2020, joined by a staircase. "
       "Other factored challenge numbers sit below the staircase.")


@figure("t1-prt-factoring-records", size=(FULL * 0.8, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.axes(1990, 2021.5, 90, 260, xlabel=r"\text{year}", ylabel=r"\text{digits}", xticks=[1990, 2000, 2010, 2020],
           yticks=[100, 150, 200, 250], origin=(1990, 90), zero="", over=0.8)
    c.path([q for a, b in zip(REC, REC[1:]) for q in (a, (b[0], a[1]))] + [REC[-1]], color="accent", width=0.6)
    for d, y in DATA:
        c.point((y, d), color="accent" if (y, d) in REC else "muted", r=1.3 if (y, d) in REC else 1.0)
    for name, (y, d), pos in [("RSA-100", REC[0], "above left"), ("RSA-129", REC[3], "above left"),
                              ("RSA-768", REC[10], "above left"), ("RSA-250", REC[-1], "left")]:
        c.label((y, d), name, pos=pos, size="tiny", math=False, color="accent")
