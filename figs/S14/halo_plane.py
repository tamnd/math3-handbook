"""The coordinate plane of _s14 with its numbers and its axis letters on white boxes.

In some graphs of S14 a line, a region edge or a slope triangle runs through the numbers of an axis. A figure of
that kind calls plane(halo(c), ...): the plane is the same, but each label of plane() sits on a white box, so the
numbers stay readable over the lines (figlib v0.2.45, label(halo=True)). The other figures of S14 do not import
this file, so their pictures and records do not change.
"""

from __future__ import annotations


class Halo:
    """The canvas c, with each label() on a white box. Every other call goes to c itself."""

    def __init__(self, c):
        self._c = c

    def __getattr__(self, name):
        return getattr(self._c, name)

    def label(self, *args, **kw):
        kw.setdefault("halo", True)
        return self._c.label(*args, **kw)


def halo(c) -> Halo:
    """The canvas c for plane() of _s14: plane(halo(c), ...) puts the labels of the plane on white boxes."""
    return Halo(c)
