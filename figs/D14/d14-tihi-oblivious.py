"""D14, Chapter 1, fig:tihi-oblivious. Head paths of a machine that is not oblivious, and of its simple simulation.

The machine goes right on its work tape for each letter 0 and left for each letter 1, and it halts with its ninth step
at the blank after the input. The simple oblivious simulation makes two sweeps to and fro over the cells -9, ..., 9 for
each of the nine steps, and its path is computed without the input.
"""

from mhb.figlib import FULL, figure

WORDS = ("00110101", "11100010")
N = 8
B = N + 1   # the bound: eight steps for the letters, and one for the blank


def path(word):
    """The position of the work head after 0, 1, ..., B steps. In the last step it stays."""
    p = [0]
    for s in word:
        p.append(p[-1] + (1 if s == "0" else -1))
    return p + [p[-1]]


PATHS = [path(w) for w in WORDS]
assert all(len(w) == N and len(p) == B + 1 for w, p in zip(WORDS, PATHS)) and PATHS[0] != PATHS[1]
assert all(abs(x) <= B for p in PATHS for x in p)


def simulation():
    """The turning points (time, position) of the simulation. It depends on B only."""
    t, pts = B, [(0, 0), (B, -B)]
    for _ in range(2 * B):   # two sweeps to and fro for each step
        pts += [(t + 2 * B, B), (t + 4 * B, -B)]
        t += 4 * B
    return pts


SIM = simulation()
assert SIM[-1][0] == B + 2 * B * 4 * B == 657
assert sum(x == B for _, x in SIM) == 2 * B == 18

ALT = ("Two graphs of the position of a head against the time, with the cells -9, 0 and 9 marked. "
       "Left, two paths over nine steps that start at cell 0. The solid one goes up to cell 2, back to 0, and "
       "then twice up to cell 1 and back. The dashed one goes down to cell -3, back to 0, and "
       "then once down to cell -1 and back. Right, one regular zigzag line "
       "over 657 steps that goes eighteen times from cell -9 to cell 9 and back.")


@figure("d14-tihi-oblivious", size=(FULL, 2.1), panels=2, aspect="auto", ratios=(1.0, 1.6), alt=ALT)
def oblivious(a, b):
    for c, last, ticks in ((a, B, [0, 3, 6, 9]), (b, SIM[-1][0], [0, 200, 400, 657])):
        c.axes(0, last, -11, 11.5 - last / 40, xlabel="", ylabel="", xticks=ticks, yticks=[-9, 0, 9], origin=(0, -11), zero="",
               over=last / 40)
        c.segment((0, 0), (last, 0), color="light", width=0.5)
        c.text((last / 2, -16.5), "steps", size="footnotesize")
    a.path(list(enumerate(PATHS[0])), color="accent", width=1.1)
    a.path(list(enumerate(PATHS[1])), color="ink", width=1.1, dash="dashed")
    a.label((4.4, 2.2), WORDS[0], pos="above", size="footnotesize", color="accent")
    a.label((4.4, -3.2), WORDS[1], pos="below", size="footnotesize")
    tips = [(t + d, x) for t, x in SIM[1:-1] for d in (-0.7, 0.7)]   # blunt tips, so that no tip goes over the cell 9
    b.path([SIM[0], *tips, SIM[-1]], color="accent", width=0.7)
    a.text((B / 2, 10.4), "the machine", pos="above", size="footnotesize")
    b.text((SIM[-1][0] / 2, 10.4), "the simulation", pos="above", size="footnotesize")
