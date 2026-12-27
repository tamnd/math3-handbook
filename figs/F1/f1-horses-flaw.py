"""F1, Chapter 7, fig:horses-flaw. The false proof that all horses have one colour, and the step where it breaks.

The "proof" takes a set of n + 1 horses, removes the last horse to get n horses of one colour, removes the first to
get n horses of one colour, and joins the two groups through a horse that is in both. (a) For n + 1 = 4 the two
groups {h1, h2, h3} and {h2, h3, h4} share h2 and h3. (b) For n + 1 = 2 the groups {h1} and {h2} share no horse, so
nothing ties their colours. The method: the program forms the two groups for each case and checks the size of their
intersection, 2 for n + 1 = 4 and 0 for n + 1 = 2.
"""

from mhb.figlib import figure


def groups(m):
    horses = list(range(1, m + 1))
    return horses[:-1], horses[1:]


for m, want in ((4, 2), (2, 0)):
    first, last = groups(m)
    assert len(set(first) & set(last)) == want

ALT = ("Two panels with horses drawn as dots. (a) Four dots h1 to h4; a coloured frame holds h1, h2, h3 and a dashed "
       "frame holds h2, h3, h4; the frames share h2 and h3. (b) Two dots h1 and h2; one frame holds h1 and the other "
       "holds h2, and the frames share nothing.")


def draw(c, m):
    first, last = groups(m)
    for h in range(1, m + 1):
        c.point((h, 0), r=2.4)
        c.label((h, 0), f"h_{h}", pos="above", gap=4)
    c.rounded_rect(first[0] - 0.32, -0.17, first[-1] + 0.32, 0.5, 0.15, color="accent", width=0.8)
    c.rounded_rect(last[0] - 0.36, -0.3, last[-1] + 0.36, 0.62, 0.18, color="ink", width=0.8, dash="dashed")


@figure("f1-horses-flaw", size=(4.25, 1.1), panels=2, ratios=(1.6, 1.0), alt=ALT)
def horses(a, b):
    draw(a, 4)
    a.caption = "$n + 1 = 4$: the groups overlap"
    draw(b, 2)
    b.caption = "$n + 1 = 2$: no overlap"
