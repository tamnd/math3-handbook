"""S1, Chapter 1, fig:tally-cars. Ben makes one tally mark for each car that goes past: 8 cars, 8 marks.

(a) The cars on the road, four in each lane. (b) The marks: a group of five (the fifth across the four) and three
more. The program counts the cars it draws and the marks it makes.
"""

from mhb.figlib import FULL, figure
from mhb.figlib.school import car, kid, road, tally

CARS = 8


ALT = ("A road with two lanes and 4 cars in each lane, 8 cars in all. Beside it, tally marks: 4 upright marks with "
       "a fifth mark across them, then 3 more marks.")


@figure("s1-tally-cars", size=(FULL, 1.75), panels=2, ratios=(2.3, 1), alt=ALT)
def tally_cars(a, b):
    kid(a)
    kid(b)
    road(a, -0.3, 7.0, 0.0, width=1.7)
    drawn = 0
    for lane, (y, left) in enumerate(((0.12, False), (-0.75, True))):
        for i in range(CARS // 2):
            car(a, (0.6 + i * 1.75 + 0.6 * lane, y), s=1.2, left=left)
            drawn += 1
    assert drawn == CARS
    a.caption = "the cars"
    tally(b, CARS, at=(0, -0.7), h=1.5, gap=0.26, group=0.5, width=1.8)
    b.caption = "the marks"
