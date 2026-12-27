"""S11, Chapter 7, fig:bot-candles (an exercise). Two candles lit at the same time: 30 cm, burning 2 cm each
hour, and 18 cm, burning 1 cm each hour. The heights are drawn to scale; after 12 hours both are 6 cm (checked)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bot import *

from mhb.figlib import figure  # noqa: E402

S = 0.1    # cm on the page for each cm of candle


def candle(x, h, label):
    out = f"\\filldraw[draw=ink, fill=muted!20, line width={VECTOR}pt] ({x:.2f},0) rectangle ({x + 0.7:.2f},{h * S:.2f});\n"
    out += f"\\draw[ink, line width={VECTOR}pt] ({x + 0.35:.2f},{h * S:.2f}) -- ({x + 0.35:.2f},{h * S + 0.15:.2f});\n"
    out += f"\\filldraw[draw=ink, fill=accent!40, line width={CONSTR}pt] ({x + 0.35:.2f},{h * S + 0.32:.2f}) ellipse (0.08 and 0.17);\n"
    out += text(x + 0.35, -0.3, label, size="\\small")
    return out


ALT = ("Two burning candles side by side. The left candle is 30 cm tall and is marked minus 2 cm per hour. The "
       "right candle is 18 cm tall and is marked minus 1 cm per hour.")


@figure("s11-bot-candles", alt=ALT)
def tikz(_canvas) -> str:
    assert 30 - 2 * 12 == 18 - 12 == 6
    out = candle(0, 30, "$30$ cm") + candle(1.3, 18, "$18$ cm")
    out += text(0.35, -0.75, "$-2$ cm/h", size="\\small") + text(1.65, -0.75, "$-1$ cm/h", size="\\small")
    out += f"\\draw[muted, line width={CONSTR}pt] (-0.3,0) -- (2.3,0);\n"
    return out
