"""S4, Chapter 10, fig:kgl-mm-ruler. A ruler from 0 to 6 cm with a tick at each millimetre. A brace over the first
centimetre shows its 10 millimetres. A key lies over the ruler from 0 to 43 mm: it is 4 cm and 3 mm long, which is
43 mm.

Method: the ruler is drawn from millimetres; the key ends at KEY = 43 mm, and the code checks that
43 = 4 x 10 + 3.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_kgl import FILL, rect, ruler  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

KEY = 43
CM, MM = divmod(KEY, 10)
assert (CM, MM) == (4, 3) and CM * 10 + MM == KEY
U = 0.95


@figure("s4-kgl-mm-ruler", size=(WIDE, 2.0), alt="A ruler from 0 to 6 centimetres with small marks for the millimetres. The first centimetre has 10 small spaces. A key over the ruler reaches from 0 to 4 centimetres and 3 millimetres.")
def mm_ruler(c):
    kid(c)
    X = ruler(c, 0, 6, u=U, at=(0.0, 0.0), h=1.0)
    y = 0.35
    rect(c, X(0), y, X(KEY) - 0.25, y + 0.3, fill=FILL)
    c.circle((X(KEY) - 0.25, y + 0.15), 0.25, color="ink", width=0.8, fill=FILL)
    c.circle((X(KEY) - 0.2, y + 0.15), 0.08, color="ink", width=0.5, fill="white")
    for mm in (0, KEY):
        c.segment((X(mm), y), (X(mm), 0.0), color="muted", width=0.5, dash="dashed")
    c.segment((X(KEY), y - 0.05), (X(KEY), y + 0.35), color="muted", width=0.5, dash="dashed")
    c.brace((X(10), -1.15), (X(0), -1.15), "10\\ \\text{mm}", size="normalsize")
    c.label((X(KEY), y + 0.4), "43\\ \\text{mm}", pos="above", color="accent", size="normalsize")
