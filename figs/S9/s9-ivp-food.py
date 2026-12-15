"""S9, Chapter 11, fig:ivp-food. Food for 6 people for 10 days is 60 person-days. After 2 days, 12 person-days are
eaten (tinted) and 48 are left. Then 2 more people come: the 48 person-days left feed 8 people for 6 days."""

from mhb.figlib import FULL, figure, tint
from s9kit_ivp import area_rect

PEOPLE, DAYS, AFTER, MORE = 6, 10, 2, 2
U = 0.26


@figure("s9-ivp-food", size=(FULL, 1.9), panels=2, ratios=(1.25, 1), share=True, alt="Left: a rectangle of 10 days by 6 people, with the first 2 days shaded. Right: the 48 squares that are left, put as 6 days by 8 people.")
def food(a, b):
    total = PEOPLE * DAYS
    eaten = PEOPLE * AFTER
    left = total - eaten
    area_rect(a, AFTER, PEOPLE, unit=U, fill=tint("accent", 0.55))
    area_rect(a, DAYS - AFTER, PEOPLE, at=(AFTER * U, 0), unit=U, fill="white")
    a.label((DAYS * U / 2, 0), f"{DAYS} days", pos="below", math=False, size="small", gap=3)
    a.label((0, PEOPLE * U / 2), f"{PEOPLE} people", pos="left", math=False, size="small", gap=3)
    a.caption = f"{total} person-days, {eaten} eaten"
    n = PEOPLE + MORE
    assert left % n == 0
    d = left // n
    area_rect(b, d, n, unit=U, fill="white", wname=f"{d} days", hname=f"{n} people")
    b.caption = f"{left} person-days left"
