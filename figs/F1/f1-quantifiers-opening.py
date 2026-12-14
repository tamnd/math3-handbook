"""F1, Chapter 2, fig:quant-opening. Cards and doors: a card for each door, and one master card for all doors.

(a) Three doors, each with its own card: for each door there is a card that opens it. (b) One master card with an
arrow to each of the three doors: there is a card that opens each door. The program checks the two statements on
the drawn relation.
"""

from mhb.figlib import FULL, figure, tint

DOORS = [0, 1, 2]
OPENS_A = {(c, d) for c in DOORS for d in DOORS if c == d}          # card c opens door d
OPENS_B = {("M", d) for d in DOORS}
assert all(any((c, d) in OPENS_A for c in DOORS) for d in DOORS)      # for each door, a card
assert not any(all((c, d) in OPENS_A for d in DOORS) for c in DOORS)  # no master card in (a)
assert any(all((c, d) in OPENS_B for d in DOORS) for c in ["M"])      # master card in (b)

ALT = ("Two panels. (a) Three cards on the left, labelled 1, 2 and 3, and three doors on the right, labelled 1, 2 "
       "and 3. Each card has one arrow to the door with the same number. (b) One card on the left, labelled M, "
       "with three arrows, one to each of the three doors.")

DX, DW, DH = 2.0, 0.34, 0.55       # door x, door width, door height
CW, CH = 0.42, 0.26                # card width, card height
YS = [0.75, 0.0, -0.75]            # door centres


def doors(c):
    for k, y in enumerate(YS):
        c.rounded_rect(DX, y - DH / 2, DX + DW, y + DH / 2, 0.03, color="ink", width=0.7,
                       fill=tint("ink", 0.92))
        c.point((DX + DW - 0.07, y), color="ink", r=0.025)
        c.label((DX + DW + 0.08, y), rf"\text{{door }} {k + 1}", pos="right", size="scriptsize")


def card(c, y, name):
    c.rounded_rect(0, y - CH / 2, CW, y + CH / 2, 0.05, color="accent", width=0.8,
                   fill=tint("accent", 0.85))
    c.label((CW / 2, y), name, pos="center", size="footnotesize")


@figure("f1-quantifiers-opening", size=(FULL, 1.75), panels=2, alt=ALT)
def hotel(a, b):
    doors(a)
    for k, y in enumerate(YS):
        card(a, y, str(k + 1))
        a.arrow((CW + 0.05, y), (DX - 0.05, y), color="accent")
    a.caption = r"$\forall d \, \exists c \, P(c, d)$"
    doors(b)
    card(b, 0.0, r"\mathrm{M}")
    for y in YS:
        b.arrow((CW + 0.05, 0.0), (DX - 0.05, y), color="accent")
    b.caption = r"$\exists c \, \forall d \, P(c, d)$"
