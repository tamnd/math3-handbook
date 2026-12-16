"""D12, Chapter 12, fig:ckl-windows. Legal and illegal windows for the rule delta(odd, 0) = (odd, 0, R).

The program implements the rule nu of def:ckl-window for the parity machine (the function next of
examples/D12/sat/tableau.go) and checks each window: the first two are legal, since nu gives their lower cell, and
the last two are illegal.
"""

from mhb.figlib import FULL, figure, style, tint

DELTA = {("even", "0"): ("even", "0", 1), ("even", "1"): ("odd", "1", 1), ("odd", "0"): ("odd", "0", 1),
         ("odd", "1"): ("even", "1", 1), ("odd", "_"): ("yes", "_", 1)}


def nu(a, b, c):
    if b[0] is not None:
        if b[0] in ("yes", "no"):
            return b
        q, w, m = DELTA[b]
        return (q, w) if (m < 0 and a is None) else (None, w)
    if a is not None and a[0] is not None and a[0] not in ("yes", "no") and DELTA[a][2] > 0:
        return (DELTA[a][0], b[1])
    if c is not None and c[0] is not None and c[0] not in ("yes", "no") and DELTA[c][2] < 0:
        return (DELTA[c][0], b[1])
    return b


H0, B = ("odd", "0"), (None, "_")
WINDOWS = [((H0, B, B), ("odd", "_")), (((None, "1"), H0, B), (None, "0")), ((H0, B, B), (None, "_")),
           (((None, "1"), (None, "0"), B), (None, "1"))]
LEGAL = [nu(*top) == low for top, low in WINDOWS]
assert LEGAL == [True, True, False, False]
SHOW = {"_": r"\sqcup"}


def tex(cell):
    state, s = cell
    sym = SHOW.get(s, s)
    return sym if state is None else r"\text{" + state + "}," + sym


ALT = ("Four windows, each three cells with one cell below the middle one. First, legal: odd with 0, blank, blank "
       "above odd with blank. Second, legal: 1, odd with 0, blank above 0. Third, illegal: odd with 0, blank, blank "
       "above blank. Fourth, illegal: 1, 0, blank above 1. The illegal windows have their lower cell in the accent "
       "colour.")

W, Hh, GAP = 0.42, 0.34, 0.2


@figure("d12-ckl-windows", size=(FULL, 1.3), alt=ALT)
def windows(c):
    for k, ((a, b, d), low) in enumerate(WINDOWS):
        x0 = k * (3 * W + GAP)
        cells = [((x0 + i * W, 0), cell) for i, cell in enumerate((a, b, d))] + [((x0 + W, -Hh), low)]
        for n, ((x, y), cell) in enumerate(cells):
            bad = n == 3 and not LEGAL[k]
            c.polygon([(x, y), (x + W, y), (x + W, y + Hh), (x, y + Hh)], color="accent" if bad else "muted",
                      width=style.CURVE if bad else style.CTRL,
                      fill=tint("accent", 0.82) if cell[0] is not None else "white")
            c.label((x + W / 2, y + Hh / 2), tex(cell), pos="center", size="scriptsize")
        c.text((x0 + 1.5 * W, -Hh - 0.15), "legal" if LEGAL[k] else "illegal", pos="below", size="scriptsize",
               color="ink" if LEGAL[k] else "accent")
