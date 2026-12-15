"""D11, Chapter 1, fig:atk-polya-loop. The four phases of work on a problem, after Polya, as a loop.

Four boxes stand at the corners of a square: understand the problem, make a plan, carry out the plan, look back.
Arrows go round the square, and a dashed arrow goes back from carrying out the plan to making a plan, for the plan
that fails. The method: the boxes are placed at the corners of a square and the arrows join the midpoints of their
facing sides.
"""

from mhb.figlib import FULL, figure, tint

BOX = {"understand": (0.0, 1.6, "Understand the problem"), "plan": (4.6, 1.6, "Make a plan"),
       "carry": (4.6, 0.0, "Carry out the plan"), "back": (0.0, 0.0, "Look back")}
W, H = 3.0, 0.62
ORDER = ["understand", "plan", "carry", "back"]

ALT = ("Four rounded boxes in a square. Top left: Understand the problem. Top right: Make a plan. Bottom right: "
       "Carry out the plan. Bottom left: Look back. Arrows go clockwise from each box to the next, and from Look back "
       "up to Understand the problem. A dashed arrow goes from Carry out the plan back up to Make a plan.")


@figure("d11-atk-polya-loop", size=(FULL, 1.6), alt=ALT)
def polya_loop(c):
    for k, (x, y, words) in BOX.items():
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.12, color="accent", width=0.8,
                       fill=tint("accent", 0.88) if k == "understand" else "white")
        c.text((x, y), words)
    g = 0.08
    (x0, y0, _), (x1, y1, _), (x2, y2, _), (x3, y3, _) = (BOX[k] for k in ORDER)
    c.arrow((x0 + W / 2 + g, y0), (x1 - W / 2 - g, y1), width=0.8)
    c.arrow((x1 + 0.35, y1 - H / 2 - g), (x2 + 0.35, y2 + H / 2 + g), width=0.8)
    c.arrow((x2 - W / 2 - g, y2), (x3 + W / 2 + g, y3), width=0.8)
    c.arrow((x3, y3 + H / 2 + g), (x0, y0 - H / 2 - g), width=0.8)
    c.arrow((x2 - 0.35, y2 + H / 2 + g), (x1 - 0.35, y1 - H / 2 - g), width=0.6, dash="dashed", color="muted")
