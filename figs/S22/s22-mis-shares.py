"""S22, Chapter 11, fig:mis-shares.

Where the applicants of Berkeley in 1973 went: for each of the six departments, the percent of all men who applied
to it and the percent of all women who applied to it (Bickel, Hammel and O'Connell 1975). Under each department is
its admission rate for both sexes together. Half of the men (51.5%) applied to A and B, where over 60% were admitted;
the women applied mostly to C to F, where at most 35% were admitted.
"""
from mhb.figlib import FULL, figure, tint

from s22_mis_draw import MEN, UCB, WOMEN

SM = {d: 100 * v[1] / MEN for d, v in UCB.items()}
SW = {d: 100 * v[3] / WOMEN for d, v in UCB.items()}
RATE = {d: 100 * (v[0] + v[2]) / (v[1] + v[3]) for d, v in UCB.items()}
assert [round(SM[d], 1) for d in UCB] == [30.7, 20.8, 12.1, 15.5, 7.1, 13.9]
assert [round(SW[d], 1) for d in UCB] == [5.9, 1.4, 32.3, 20.4, 21.4, 18.6]
assert [round(RATE[d]) for d in UCB] == [64, 63, 35, 34, 25, 6]
assert round(SM["A"] + SM["B"], 1) == 51.5 and round(SW["A"] + SW["B"], 1) == 7.2


@figure("s22-mis-shares", size=(FULL, 2.3), aspect="auto", alt="Paired bars for six departments showing the percent of all male and of all female applicants who applied to each. Men: A 31, B 21, C 12, D 15, E 7, F 14 percent. Women: A 6, B 1, C 32, D 20, E 21, F 19 percent. Below the departments, their admission rates: 64, 63, 35, 34, 25 and 6 percent.")
def shares(c):
    c.axes(0, 7, 0, 36, xlabel="", ylabel="", xticks=[], yticks=[10, 20, 30], origin=(0, 0), zero="")
    for i, d in enumerate(UCB, start=1):
        c.polygon([(i - 0.34, 0), (i, 0), (i, SM[d]), (i - 0.34, SM[d])], fill="white", color="ink", width=0.6)
        c.polygon([(i, 0), (i + 0.34, 0), (i + 0.34, SW[d]), (i, SW[d])], fill=tint("accent", 0.45),
                  color="ink", width=0.6)
        c.label((i, 0), d, pos="below", size="footnotesize", gap=2)
        c.text((i, -6.5), rf"{RATE[d]:.0f}\%", size="scriptsize")
    c.text((0, -6.5), "admitted:", pos="left", size="scriptsize")
    c.text((0, 37), r"\% of the applicants of each sex", pos="above right", size="footnotesize")
    c.polygon([(5.0, 31), (5.25, 31), (5.25, 33), (5.0, 33)], fill="white", color="ink", width=0.6)
    c.text((5.3, 32), "men", pos="right", size="footnotesize")
    c.polygon([(5.0, 26), (5.25, 26), (5.25, 28), (5.0, 28)], fill=tint("accent", 0.45), color="ink", width=0.6)
    c.text((5.3, 27), "women", pos="right", size="footnotesize")
