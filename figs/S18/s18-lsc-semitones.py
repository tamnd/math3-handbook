"""S18, Chapter 11, fig:lsc-semitones (05-lsc-stars-music.md).

The 13 notes from A4 to A5: the note n semitones above A4 has the frequency f = 440 * 2^(n/12) Hz. Equal steps in n
multiply f by 2^(1/12) = 1.0595. E5 (n = 7) has 659.3 Hz and A5 (n = 12) has 880 Hz.
"""
from mhb.figlib import FULL, figure

f = lambda n: 440 * 2 ** (n / 12)
assert abs(f(12) - 880) < 1e-9 and abs(f(7) - 659.26) < 0.01 and abs(2 ** (1 / 12) - 1.0595) < 1e-4
assert abs(f(1) - f(0) - 26.2) < 0.05 and abs(f(12) - f(11) - 49.4) < 0.05


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-lsc-semitones", size=(FULL, 1.5), aspect="auto", alt="A graph of frequency in hertz against the number n of semitones above A4, from 0 to 12. Thirteen points rise along a curve that bends upwards, from 440 at n = 0 through 659.3 at n = 7 to 880 at n = 12. The steps between neighbouring points grow from about 26 to about 49 hertz.")
def fig(c):
    halo_axes(c, 0, 12, 400, 900, xlabel="n", ylabel="f", xticks=range(0, 13), yticks=[400, 500, 600, 700, 800, 900],
                 origin=(0, 400), zero="", over=0.4)
    c.function(f, 0, 12, color="muted", width=0.5)
    for n in range(13):
        c.point((n, f(n)), color="accent")
    for n, name, pos in ((0, "A4\\ 440", "above right"), (7, "E5\\ 659.3", "above left"), (12, "A5\\ 880", "above left")):
        # the curve leaves A4 at a shallow slope, so that label gets a halo
        c.label((n, f(n)), f"\\mathrm{{{name}}}", pos=pos, size="scriptsize", halo=n == 0)
    c.view(-1.2, 13, 370, 960)
