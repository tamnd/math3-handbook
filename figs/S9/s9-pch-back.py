"""S9, Chapter 7, fig:pch-back. Back to the start: after an increase of 20 % a price is 90. On the double number line,
120 % is over 90, so 20 % is over 15 and 100 % is over 75."""

from mhb.figlib import FULL, figure
from _s9 import double_line


@figure("s9-pch-back", size=(FULL, 1.3), alt="A double number line with 0, 20, 100 and 120 percent over 0, 15, an unknown and 90.")
def back(c):
    double_line(c, [0, 20, 100, 120], [0, 15, 75, 90], length=9.0, names=(r"\%", "price"), marked=(2,),
                top_labels=[r"0\,\%", r"20\,\%", r"100\,\%", r"120\,\%"], bottom_labels=["0", "15", "?", "90"])
