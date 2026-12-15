"""Helpers for the figures of S6 Chapter 8 (the metric system). It has no @figure, so it draws nothing by itself.

ruler() draws a ruler in centimetres with a tick at each millimetre; thing() draws an object lying over a ruler, as a
long box with dashed lines down to its two ends.
"""

from _s6 import LIGHT, rect


def ruler(c, lo_mm=0, hi_mm=100, u=0.9, at=(0.0, 0.0), h=1.0, unit="cm", size="normalsize"):
    """A ruler from lo_mm to hi_mm millimetres (whole centimetres at the ends); u is the drawing length of 1 cm. The
    top edge is at y = at[1]; the ticks hang down from it. Gives back the map from a length in mm to its x."""
    assert lo_mm % 10 == 0 and hi_mm % 10 == 0 and lo_mm < hi_mm
    x0, y0 = at

    def X(mm):
        return x0 + (mm - lo_mm) * u / 10

    rect(c, X(lo_mm) - 0.3, y0 - h, X(hi_mm) + 0.3, y0, fill=LIGHT)
    for mm in range(lo_mm, hi_mm + 1):
        t = 0.45 if mm % 10 == 0 else (0.3 if mm % 5 == 0 else 0.18)
        c.segment((X(mm), y0), (X(mm), y0 - t), color="ink", width=0.8 if mm % 10 == 0 else 0.4)
        if mm % 10 == 0:
            c.label((X(mm), y0 - 0.5), str(mm // 10), pos="below", size=size, gap=0.5)
    if unit:
        c.text((X(hi_mm) + 0.4, y0 - 0.5), unit, pos="right", size=size)
    return X


def thing(c, X, a_mm, b_mm, y, h=0.4, name=None, fill="white", down_to=0.0):
    """An object from a_mm to b_mm over a ruler: a box of height h with its bottom at y, a dashed line from each end
    down to the ruler edge at down_to, and its name on the left."""
    assert a_mm < b_mm
    rect(c, X(a_mm), y, X(b_mm), y + h, fill=fill)
    for mm in (a_mm, b_mm):
        c.segment((X(mm), y), (X(mm), down_to), color="muted", width=0.5, dash="dashed")
    if name:
        c.text((X(a_mm) - 0.1, y + h / 2), name, pos="left", size="normalsize")
