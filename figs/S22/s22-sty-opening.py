"""S22, Chapter 1, fig:sty-opening.

The prediction of the Literary Digest for 1936 and the result of the election, as shares of the vote in percent. The
numbers are from Lusinchi (2012): the poll gave Landon 54 and Roosevelt 41; Roosevelt won 60.8 and Landon 36.5.
"""
from mhb.figlib import FULL, figure, tint

POLL = {"Roosevelt": 41, "Landon": 54}
VOTE = {"Roosevelt": 60.8, "Landon": 36.5}
assert sum(POLL.values()) <= 100 and sum(VOTE.values()) <= 100
assert POLL["Landon"] > POLL["Roosevelt"] and VOTE["Roosevelt"] > VOTE["Landon"]


@figure("s22-sty-opening", size=(FULL, 1.35), alt="Two bars of length 100 percent. The top bar, the poll of the Literary Digest, gives 41 percent to Roosevelt and 54 percent to Landon. The bottom bar, the election, gives 60.8 percent to Roosevelt and 36.5 percent to Landon. The rest of each bar is other candidates.")
def opening(c):
    s = 0.1   # units per percent
    for y, name, d in ((1.0, "Digest poll", POLL), (0.0, "election", VOTE)):
        r, l = d["Roosevelt"], d["Landon"]
        c.polygon([(0, y), (r * s, y), (r * s, y + 0.6), (0, y + 0.6)], fill=tint("accent", 0.6), color="ink", width=0.6)
        c.polygon([(r * s, y), ((r + l) * s, y), ((r + l) * s, y + 0.6), (r * s, y + 0.6)], fill=tint("muted", 0.8),
                  color="ink", width=0.6)
        c.polygon([((r + l) * s, y), (10, y), (10, y + 0.6), ((r + l) * s, y + 0.6)], color="ink", width=0.6)
        c.text((-0.15, y + 0.3), name, pos="left")
        c.text((r * s / 2, y + 0.3), rf"Roosevelt {r:g}\%")
        c.text(((r + l / 2) * s, y + 0.3), rf"Landon {l:g}\%")
    for p in (0, 25, 50, 75, 100):
        c.tick((p * s, -0.05), (0, 1))
        c.label((p * s, -0.05), f"{p}", pos="below", size="footnotesize", gap=2)
