"""Helpers for the figures of the S4 front matter. It has no @figure, so it draws nothing by itself, and its name
does not start with _, so a change here draws again only the figures that import it.

    box, cube, rod, flat, big_cube   base ten blocks seen from the front, the top and the side
    grouped_chart                    a place value chart whose places come in groups of three (ones, thousands, ...)
    groups                           the digits of a whole number in groups of three, from the right

Look: outlines in ink, fills in tints of the accent, so that the picture reads in grey. Labels are short; the
captions say the rest.
"""

from __future__ import annotations

from mhb.figlib import tint

LINE = 0.8
THIN = 0.5
FILL = tint("accent", 0.55)
LIGHT = tint("accent", 0.85)
TOP = tint("accent", 0.7)
SIDE = tint("accent", 0.4)
DX, DY = 0.5, 0.32      # the depth of a box, as a part of its width: to the right and up


def box(c, x, y, w, h, d, fill=FILL, cells=(0, 0, 0), u=0.16):
    """A box with the front face w by h at (x, y) and depth d. cells = (nx, ny, nz) draws the lines of the small
    cubes of side u on the faces (nx across, ny up, nz deep)."""
    ox, oy = DX * d, DY * d
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="ink", width=LINE, fill=fill)
    c.polygon([(x, y + h), (x + w, y + h), (x + w + ox, y + h + oy), (x + ox, y + h + oy)], color="ink",
              width=LINE, fill=TOP)
    c.polygon([(x + w, y), (x + w + ox, y + oy), (x + w + ox, y + h + oy), (x + w, y + h)], color="ink",
              width=LINE, fill=SIDE)
    nx, ny, nz = cells
    t = THIN * 0.6
    for k in range(1, nx):                                  # across: front and top
        c.segment((x + k * u, y), (x + k * u, y + h), color="ink", width=t)
        c.segment((x + k * u, y + h), (x + k * u + ox, y + h + oy), color="ink", width=t)
    for k in range(1, ny):                                  # up: front and side
        c.segment((x, y + k * u), (x + w, y + k * u), color="ink", width=t)
        c.segment((x + w, y + k * u), (x + w + ox, y + k * u + oy), color="ink", width=t)
    for k in range(1, nz):                                  # deep: top and side
        px, py = DX * k * u, DY * k * u
        c.segment((x + px, y + h + py), (x + w + px, y + h + py), color="ink", width=t)
        c.segment((x + w + px, y + py), (x + w + px, y + h + py), color="ink", width=t)


def width(w, d):
    """The width on the page of a box of front width w and depth d."""
    return w + DX * d


def cube(c, x, y, u=0.16):
    box(c, x, y, u, u, u, u=u)
    return width(u, u)


def rod(c, x, y, u=0.16):
    """Ten cubes in a row, standing up."""
    box(c, x, y, u, 10 * u, u, cells=(1, 10, 1), u=u)
    return width(u, u)


def flat(c, x, y, u=0.16):
    """Ten rods side by side, standing up like a page."""
    box(c, x, y, 10 * u, 10 * u, u, cells=(10, 10, 1), u=u)
    return width(10 * u, u)


def big_cube(c, x, y, u=0.16):
    """Ten flats, one behind the other: a cube of 10 small cubes on each side."""
    box(c, x, y, 10 * u, 10 * u, 10 * u, cells=(10, 10, 10), u=u)
    return width(10 * u, 10 * u)


def groups(n: int) -> list[str]:
    """The digits of n in groups of three from the right: 3040500 gives ['3', '040', '500']."""
    s = str(n)
    out = []
    while s:
        out.insert(0, s[-3:])
        s = s[:-3]
    assert "".join(out) == str(n) and all(len(g) == 3 for g in out[1:])
    return out


def grouped_chart(c, n: int, names=("millions", "thousands", "ones"), at=(0.0, 0.0), cw=0.62, ch=0.62, gap=0.22,
                  size="large"):
    """A place value chart for n in groups of three places (hundreds, tens, ones of each group), with the name of each
    group over it and a gap between groups. Empty places to the left of n stay empty. Gives back the right edge."""
    k = len(names)
    digits = str(n).rjust(3 * k)
    assert len(digits) == 3 * k, "the chart is too small for the number"
    x0, y0 = at
    x = x0
    for g in range(k):
        gx = x
        c.polygon([(gx, y0 + ch), (gx + 3 * cw, y0 + ch), (gx + 3 * cw, y0 + 2 * ch), (gx, y0 + 2 * ch)],
                  color="ink", width=LINE, fill=LIGHT)
        c.text((gx + 1.5 * cw, y0 + 1.5 * ch), names[g], pos="center", size="small")
        for j in range(3):
            cx = gx + j * cw
            c.polygon([(cx, y0), (cx + cw, y0), (cx + cw, y0 + ch), (cx, y0 + ch)], color="ink", width=THIN,
                      fill="white")
            d = digits[3 * g + j]
            if d != " ":
                c.label((cx + cw / 2, y0 + ch / 2), d, pos="center", size=size)
        c.polygon([(gx, y0), (gx + 3 * cw, y0), (gx + 3 * cw, y0 + 2 * ch), (gx, y0 + 2 * ch)], color="ink",
                  width=LINE)
        x = gx + 3 * cw + gap
    return x - gap
