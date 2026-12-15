"""S4, Chapter 2, fig:s4-grp-zeros. Two place value charts with zeros inside the number. (a) 3 040 500: the zeros keep
the places of the hundred thousands, the thousands, the tens and the ones. (b) 5 000 207: the whole thousands group
is zeros, but it is still written. The cells with a 0 are tinted.

Method: the digits come from str(n), padded to nine places with spaces; the tinted cells are the places whose digit
is 0, and the code counts them (4 and 4).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_grp import chart, groups  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

NS = [3040500, 5000207]
assert groups(5000207) == ["5", "000", "207"]
HEADS = ["H", "T", "O"] * 3


def one(c, n, want):
    kid(c)
    s = str(n).rjust(9)
    zeros = {i for i, d in enumerate(s) if d == "0"}
    assert len(zeros) == want
    chart(c, s, HEADS, cw=0.66, ch=0.75, hh=0.5, gap=0.25, names=["millions", "thousands", "ones"],
          shade=zeros, size="Large", head_size="small", nh=0.5)


@figure("s4-grp-zeros", size=(FULL, 1.6), panels=2, alt="Two place value charts. The first holds 3 040 500 and the second holds 5 000 207. The cells that hold a zero are shaded.")
def zeros(a, b):
    one(a, NS[0], 4)
    a.caption = "$3\\,040\\,500$"
    one(b, NS[1], 4)
    b.caption = "$5\\,000\\,207$"
