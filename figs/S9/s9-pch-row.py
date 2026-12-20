"""S9, Chapter 7, fig:pch-row. Up by 10 % and then down by 10 % does not come back: 200 goes up to 220, and 10 % of
220 is 22, so it comes down to 198. Three bars to one scale."""

from mhb.figlib import FULL, figure
from s9kit_pch import change_bar


@figure("s9-pch-row", size=(FULL, 2.4), alt="Three bars: 200; then 220 after a rise of 10 percent; then 198 after a fall of 10 percent of 220, a little shorter than the first bar.")
def row(c):
    u = 0.065
    assert 200 * 11 // 10 == 220 and 220 * 9 // 10 == 198
    change_bar(c, 2.6, 100, 100, u, value_new="200", name="start", pct_new="")
    change_bar(c, 1.3, 100, 110, u, value_base="200", value_new="220", name=r"up 10\,\%", pct_base="", pct_new="")
    change_bar(c, 0, 110, 99, u, value_base="220", value_new="198", name=r"down 10\,\%", pct_base="", pct_new="")
    # the dashed line at 200 stops above the values under each bar, so it does not cross them
    for y0, y1 in [(2.6, 3.35), (1.3, 2.15), (0, 0.85)]:
        c.path([(100 * u, y0), (100 * u, y1)], color="muted", width=0.5, dash="dashed")
