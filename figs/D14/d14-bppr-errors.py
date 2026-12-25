"""D14, Chapter 5, fig:bppr-errors. The fractions of accepting coin words that the classes RP, coRP, BPP and PP allow."""

from mhb.figlib import FULL, figure, tint

# name: (values for a member, values for a word outside the set)
RULES = {"RP": ((1 / 2, 1), (0, 0)), "coRP": ((1, 1), (0, 1 / 2)), "BPP": ((2 / 3, 1), (0, 1 / 3)),
         "PP": ((1 / 2, 1), (0, 1 / 2))}
for name, (yes, no) in RULES.items():
    assert no[1] <= yes[0] and (yes[0] - no[1] > 0.3) == (name != "PP")

ALT = ("Four pairs of bars over the interval from 0 to 1. For RP the upper bar goes from 1/2 to 1, and below it "
       "there is only a dot at 0. For coRP there is a dot at 1, and the lower bar goes from 0 to 1/2. For BPP "
       "the upper bar goes from 2/3 to 1 and the lower bar from 0 to 1/3. For PP the bars go from 1/2 to 1 and "
       "from 0 to 1/2. The left end of the upper bar is an empty dot and the right end of the lower bar is a "
       "filled dot.")

W, GAP = 3.3, 1.75


@figure("d14-bppr-errors", size=(FULL, 1.75), alt=ALT)
def errors(c):
    for k, (name, rule) in enumerate(RULES.items()):
        x0, y0 = (k % 2) * (W + GAP), -(k // 2) * 1.45
        c.label((x0 - 0.25, y0 + 0.36), rf"\mathrm{{{name}}}", pos="left", size="small")
        c.segment((x0, y0), (x0 + W, y0), width=0.5)
        cuts = {"RP": [(0.5, r"\frac12")], "coRP": [(0.5, r"\frac12")], "PP": [(0.5, r"\frac12")],
                "BPP": [(1 / 3, r"\frac13"), (2 / 3, r"\frac23")]}[name]
        for x, words in [(0, "0"), *cuts, (1, "1")]:
            c.tick((x0 + W * x, y0), (0, 1))
            c.label((x0 + W * x, y0), words, pos="below", size="footnotesize", gap=3)
        for (lo, hi), y, dark in ((rule[0], y0 + 0.52, True), (rule[1], y0 + 0.2, False)):
            fill = "accent" if dark else tint("ink", 0.6)
            if lo == hi:
                c.circle((x0 + W * lo, y), 0.075, color=None, fill=fill)
            else:
                c.polygon([(x0 + W * lo, y - 0.07), (x0 + W * hi, y - 0.07), (x0 + W * hi, y + 0.07),
                           (x0 + W * lo, y + 0.07)], color=None, fill=fill)
        if name == "PP":
            c.circle((x0 + W / 2, y0 + 0.52), 0.075, color="accent", width=0.9, fill="white")
            c.circle((x0 + W / 2, y0 + 0.2), 0.075, color=None, fill=tint("ink", 0.6))
