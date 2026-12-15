"""S4, Chapter 11, fig:s4-est4-check-work. Two written products of 46 x 25: (a) Ben forgot the 0 in the second row
and wrote 92 for 46 x 20, so he got 322; (b) with the 0, the second row is 920 and the product is 1150. The estimate
50 x 20 = 1000 shows that 322 is too small.

Method: the rows are 46 x 5 = 230 and 46 x 20 = 920; the code checks 230 + 92 = 322 and 230 + 920 = 1150.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_est4 import written  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

assert 46 * 5 == 230 and 46 * 20 == 920 and 230 + 92 == 322 and 230 + 920 == 1150 == 46 * 25


@figure("s4-est4-check-work", size=(FULL * 0.8, 2.0), panels=2, ratios=(1, 1), share=True, alt="Two written products of 46 times 25 on squared paper. In the first, the rows are 230 and 92, and the answer is 322. In the second, the rows are 230 and 920, and the answer is 1150.")
def check_work(a, b):
    kid(a)
    written(a, ["46", "x25", "230", "92", "322"], rules=(1, 3), color_rows=(3, 4))
    a.caption = "Ben"
    kid(b)
    written(b, ["46", "x25", "230", "920", "1150"], rules=(1, 3), color_rows=(3,))
    b.caption = "with the 0"
