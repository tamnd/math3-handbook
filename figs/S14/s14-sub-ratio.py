"""S14, Chapter 7, fig:sub-ratio. A bar model: 40 shared in the ratio 3 : 5, eight equal parts of 5, shares 15 and 25."""

from mhb.figlib import FILL, FULL, figure, tint

S, A, B = 40, 3, 5
H = 0.6
W = 0.6


@figure("s14-sub-ratio", size=(FULL * 0.75, 1.5), alt="A bar cut into eight equal parts. The first three parts are shaded and labelled Lan, 3 parts; the last five parts are lighter and labelled Bao, 5 parts. Each part holds the number 5. A brace over the whole bar says 40. Under the bar: Lan gets 15 and Bao gets 25.")
def ratio(c):
    part = S // (A + B)
    assert part * (A + B) == S and A * part == 15 and B * part == 25
    for k in range(A + B):
        x0 = k * W
        sq = [(x0, 0), (x0 + W, 0), (x0 + W, H), (x0, H)]
        c.polygon(sq, fill=tint("accent", 0.6 if k < A else 0.88), color=None, layer=FILL)
        c.path(sq, color="ink", width=0.7, closed=True)
        c.label((x0 + W / 2, H / 2), str(part), pos="center", size="small")
    top = H + 0.12
    c.path([(0, top), (0, top + 0.1), ((A + B) * W, top + 0.1), ((A + B) * W, top)], color="ink", width=0.7)
    c.label(((A + B) * W / 2, top + 0.1), str(S), pos="above", size="small")
    c.text((A * W / 2, 0), f"Lan: {A} parts, {A * part}", pos="below", size="small")
    c.text(((A + (A + B)) * W / 2, 0), f"Bao: {B} parts, {B * part}", pos="below", size="small")
    c.path([(A * W, -0.05), (A * W, H + 0.05)], color="ink", width=1.6)
