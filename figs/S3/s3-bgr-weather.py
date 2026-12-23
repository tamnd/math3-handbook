"""S3, Chapter 10, fig:bgr-weather. The weather in June as a bar graph with the title "The weather in June": a scale of twos from 0 to 16, and bars for sunny 14, rainy 9 and cloudy 7.

Method: bar_graph() of the kit with a step of 2. The code checks 30 days, the days of June.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import bar_graph, check

DAYS = [14, 9, 7]


ALT = ("A bar graph titled The weather in June. The scale on the left goes from 0 to 16 in twos. The sunny bar "
       "reaches 14, the rainy bar ends half way between 8 and 10, and the cloudy bar half way between 6 and 8.")


@figure("s3-bgr-weather", size=(WIDE, 2.2), alt=ALT)
def weather(c):
    kid(c)
    bar_graph(c, DAYS, ["sunny", "rainy", "cloudy"], 2, 16, sh=0.33, w=0.7, gap=0.55, title="The weather in June")
    check("days of June", sum(DAYS), 30)
