"""D2, Chapter 7, fig:smb-motzkin. The 9 Motzkin paths of length 4.

The method: the program lists all words of length 4 in U, D and H, keeps those whose height never goes below 0 and
ends at 0, and checks that there are M_4 = 9 of them. It sorts them by the number of steps U, and checks that deleting
the steps H leaves the empty path once, the path UD six times, and UUDD and UDUD once each. The steps U and D are in
series1 and the steps H in series2.
"""

from itertools import product

from mhb.figlib import FULL, figure, style


def ok(w):
    h = 0
    for s in w:
        h += {"U": 1, "D": -1, "H": 0}[s]
        if h < 0:
            return False
    return h == 0


PATHS = sorted(("".join(w) for w in product("UDH", repeat=4) if ok(w)), key=lambda w: (w.count("U"), w[::-1]))
assert len(PATHS) == 9
kept = [w.replace("H", "") for w in PATHS]
assert kept.count("") == 1 and kept.count("UD") == 6 and kept.count("UUDD") == 1 and kept.count("UDUD") == 1

ALT = ("Nine small paths of four steps each, in one row: HHHH; the six paths with one step up and one step down, "
       "such as UDHH and HUDH; and UUDD and UDUD. The up and down steps are blue and the level steps are orange.")


@figure("d2-smb-motzkin", size=(FULL, 0.75), alt=ALT)
def motzkin(c):
    for k, w in enumerate(PATHS):
        x0 = k * 5.2
        c.segment((x0 - 0.1, 0), (x0 + 4.1, 0), color="light", width=style.GRID)
        h = 0
        for i, s in enumerate(w):
            dh = {"U": 1, "D": -1, "H": 0}[s]
            c.segment((x0 + i, h), (x0 + i + 1, h + dh), color="series2" if s == "H" else "series1",
                      width=style.CURVE)
            h += dh
        h = 0
        for i, s in enumerate(w):
            c.point((x0 + i, h), color="ink", r=1.1)
            h += {"U": 1, "D": -1, "H": 0}[s]
        c.point((x0 + 4, 0), color="ink", r=1.1)
