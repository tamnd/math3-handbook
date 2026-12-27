"""F4, Chapter 11, fig:m3l-libraries. The libraries of math3-lean and the graph of volumes.

The arrows are the field requires of volumes.json of math3-lean at the commit 58fce46 (tag v0.2.8), restricted to the
volumes with a library: A2 requires A1 and N1, N1 requires F1, N2 requires N1 and A1, D1 requires F1, P1 requires N1 and
D1. F1 and A1 require S24, and S11 and S23 require school volumes, none of which has a library yet. The box of F4 is
dashed: its volume.yaml asks for F1 and A1, and at the pin it has no library.
"""

from mhb.figlib import FULL, figure, style, tint

POS = {"F1": (1.0, 1.2), "A1": (3.4, 1.2), "N1": (1.0, 2.3), "D1": (-0.6, 2.3), "F4": (4.6, 2.3),
       "A2": (2.2, 3.4), "N2": (3.6, 3.4), "P1": (0.2, 3.4),
       "S1": (7.0, 1.2), "S11": (8.2, 1.2), "S23": (9.4, 1.2)}
REQ = {"A2": ["A1", "N1"], "N1": ["F1"], "N2": ["N1", "A1"], "D1": ["F1"], "P1": ["N1", "D1"],
       "F4": ["F1", "A1"]}
W, H = 0.9, 0.42

ALT = ("A graph of boxes. At the bottom a wide box Lean and Mathlib, above it a wide box Core. Above Core, the "
       "first-year volumes F1 and A1, then N1 and D1, which require F1, then P1, A2 and N2. Arrows show the "
       "requirements: A2 to A1 and N1, N2 to N1 and A1, P1 to N1 and D1. A dashed box F4 requires F1 and A1. To the "
       "right, the school volumes S1, S11 and S23 require only Core. At the top right, a box Exercises points to the "
       "left to the volumes, and a box Solutions above it points down to Exercises.")


def box(c, p, name, dashed=False, color="series1"):
    x, y = p
    if dashed:
        c.path([(x - W / 2, y - H / 2), (x + W / 2, y - H / 2), (x + W / 2, y + H / 2), (x - W / 2, y + H / 2)],
               color=color, width=style.CTRL, dash="dashed", closed=True)
    else:
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.06, color=color, width=style.CTRL,
                       fill=tint(color, 0.85))
    c.text(p, name, size="scriptsize")


def edge(c, a, b):
    (xa, ya), (xb, yb) = POS[a], POS[b]
    c.arrow((xa, ya - H / 2), (xb, yb + H / 2), color="muted" if a == "F4" else "ink", width=style.CTRL, dash="dashed" if a == "F4" else "solid")


@figure("f4-m3l-libraries", size=(FULL, 2.6), aspect="auto", alt=ALT)
def libraries(c):
    c.rounded_rect(-1.1, -0.95, 10.0, -0.55, 0.06, color="muted", width=style.CTRL, fill=tint("muted", 0.9))
    c.text((4.45, -0.75), "Lean and Mathlib", size="scriptsize")
    c.rounded_rect(-1.1, 0.0, 10.0, 0.45, 0.06, color="series3", width=style.CTRL, fill=tint("series3", 0.85))
    c.text((4.45, 0.225), r"\texttt{Math3Core}: the attribute \texttt{book}", size="scriptsize")
    c.arrow((4.45, 0.0), (4.45, -0.55), color="ink", width=style.CTRL)
    for a, bs in REQ.items():
        for b in bs:
            edge(c, a, b)
    for name, p in POS.items():
        box(c, p, name, dashed=(name == "F4"), color="series1")
    for name in ("F1", "A1", "S1", "S11", "S23"):
        x, y = POS[name]
        c.arrow((x, y - H / 2), (x, 0.47), color="muted", width=style.CTRL)
    c.text((8.2, 1.75), "school volumes", size="scriptsize", color="muted")
    c.text((5.25, 2.3), "no library yet", pos="right", size="tiny", color="muted")
    # Exercises and Solutions
    c.rounded_rect(6.3, 3.2, 8.1, 3.62, 0.06, color="series2", width=style.CTRL, fill=tint("series2", 0.85))
    c.text((7.2, 3.41), r"\texttt{Exercises}", size="scriptsize")
    c.rounded_rect(6.3, 4.1, 8.1, 4.52, 0.06, color="series2", width=style.CTRL, fill=tint("series2", 0.85))
    c.text((7.2, 4.31), r"\texttt{Solutions}", size="scriptsize")
    c.arrow((7.2, 4.1), (7.2, 3.64), color="ink", width=style.CTRL)
    c.arrow((6.3, 3.3), (4.1, 3.4), color="ink", width=style.CTRL)
    c.text((5.2, 3.6), "imports the volumes", size="tiny", color="muted")
