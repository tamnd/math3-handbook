"""S3, Chapter 10, fig:bgr-practice. The pets of class 3D, with the title "Our pets": a scale of twos from 0 to 10, and bars for dog 8, cat 6, fish 3 and bird 5.

Method: bar_graph() of the kit with a step of 2. The code checks 22 pets.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import bar_graph, check

PETS = [8, 6, 3, 5]


@figure("s3-bgr-practice", size=(WIDE, 2.2))
def practice(c):
    kid(c)
    bar_graph(c, PETS, ["dog", "cat", "fish", "bird"], 2, 10, sh=0.45, w=0.7, gap=0.5, title="Our pets")
    check("pets", sum(PETS), 22)
