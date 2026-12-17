"""G3, Chapter 9, fig:lgb-foucault.

Foucault's pendulum (prop:lgb-foucault). (a) The angle 360 sin(v0) degrees by which the plane of the swing turns in
one sidereal day of 23.93 hours, against the latitude v0 from -90 to 90 degrees; the dot marks Paris, at 48.85
degrees north, with 271 degrees a day. (b) The hours 23.93 / |sin(v0)| for one full turn, for the latitudes from 15
to 90 degrees north; the dot marks Paris, with 31.8 hours.

The method: the program takes the turn per day from thm:lgb-holonomy, as the holonomy angle 2 pi (1 - sin v0) of
the latitude circle minus the full turn 2 pi of the frame of the Earth, and checks the values for Paris that the
text and exr:lgb-paris use: sin(48.85 d) = 0.7530, 271 degrees a day, 11.3 degrees an hour, 31.8 hours.
"""

import math

from mhb.figlib import FULL, figure

DAY = 23.93
PARIS = 48.85


def per_day(lat):
    s = math.sin(math.radians(lat))
    hol = 2 * math.pi * (1 - s)                      # the holonomy angle of the latitude circle
    return math.degrees(2 * math.pi - hol)           # the turn against the ground, clockwise in the north


def hours(lat):
    return DAY / abs(math.sin(math.radians(lat)))


assert round(math.sin(math.radians(PARIS)), 4) == 0.7530
assert round(per_day(PARIS)) == 271 and round(per_day(PARIS) / DAY, 1) == 11.3 and round(hours(PARIS), 1) == 31.8
assert abs(per_day(-30) + 180) < 1e-9

# page units: 30 degrees of latitude to one unit; 120 degrees of turn and 20 hours to one unit
XS, YS, HS = 30.0, 120.0, 20.0
ALT = ("Two graphs. Left: a sine-shaped curve of the daily turn against the latitude, from minus 360 degrees at the "
       "south pole through 0 at the equator to 360 degrees at the north pole, with a dot for Paris near 271. Right: "
       "the hours for a full turn against the latitude in the north, very large near the equator and falling to "
       "about 24 hours at the pole, with a dot for Paris near 32 hours.")


@figure("g3-lgb-foucault", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def foucault(a, b):
    a.aspect = "auto"
    a.axes(-3, 3.4, -3, 3, xlabel="v_0", ylabel="", xticks=[-3, -1.5, 1.5, 3],
           xticklabels=[r"-90^\circ", r"-45^\circ", r"45^\circ", r"90^\circ"], yticks=[-3, -1.5, 1.5, 3],
           yticklabels=["-360", "-180", "180", "360"], origin=(0, 0), zero="")
    a.label((0, 3.35), r"\text{degrees a day}", pos="right", size="footnotesize")
    a.function(lambda x: per_day(x * XS) / YS, -3, 3, color="accent", width=1.1)
    p = (PARIS / XS, per_day(PARIS) / YS)
    a.path([(p[0], 0), p, (0, p[1])], color="muted", width=0.4, dash="dotted")
    a.point(p, label=r"\text{Paris}", pos="below right", size="footnotesize")

    b.aspect = "auto"
    b.axes(0, 3.4, 0, 5, xlabel="v_0", ylabel=r"\text{hours}", xticks=[1, 2, 3],
           xticklabels=[r"30^\circ", r"60^\circ", r"90^\circ"], yticks=[1.2, 2.5, 5],
           yticklabels=["24", "50", "100"], zero="")
    b.function(lambda x: hours(x * XS) / HS, 15 / XS, 3, color="accent", width=1.1)
    b.path([(0, DAY / HS), (3, DAY / HS)], color="muted", width=0.4, dash="dashed")
    q = (PARIS / XS, hours(PARIS) / HS)
    b.path([(q[0], 0), q], color="muted", width=0.4, dash="dotted")
    b.point(q, label=r"\text{Paris}", pos="above right", size="footnotesize")
