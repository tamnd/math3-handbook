"""S17, Chapter 1, fig:dom-temperature (01-dom-machine.md).

The table function T of ex:dom-temperature as five points (hour, temperature), with the five temperatures marked on
the vertical axis as the range.
"""
from mhb.figlib import WIDE, figure

T = {6: 14, 9: 19, 12: 25, 15: 24, 18: 18}
assert sorted(set(T.values())) == [14, 18, 19, 24, 25]


@figure("s17-dom-temperature", size=(WIDE, 2.2), aspect="auto", alt="Five points at the hours 6, 9, 12, 15 and 18 with the heights 14, 19, 25, 24 and 18. Dashed lines join each point to the vertical axis, where the five heights are marked.")
def temperature(c):
    c.axes(0, 20, 0, 28, xticks=[6, 9, 12, 15, 18], yticks=[5, 10, 15, 20, 25], xlabel=r"\text{hour}", ylabel=r"\text{°C}", grid=True)
    for h, t in T.items():
        c.segment((0, t), (h, t), color="muted", dash="dashed")
        c.point((h, t), color="ink")
        c.point((0, t), color="accent")
