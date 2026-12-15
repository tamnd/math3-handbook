"""S18, Chapter 2, fig:rtx-semitones (04-rtx-unit-fractions.md).

Bars of height 440 * 2^(k/12) hertz for k = 0, ..., 12, from 440 to 880. A dashed chord joins the tops of the first and
the last bar; the 11 bars between them lie below it, because equal factors are not equal amounts.
"""
from mhb.figlib import FULL, figure, tint

F = [440 * 2 ** (k / 12) for k in range(13)]
assert abs(F[12] - 880) < 1e-9 and abs(F[7] - 659.255) < 1e-3
chord = lambda k: 440 + 440 * k / 12  # noqa: E731
assert all(F[k] < chord(k) for k in range(1, 12))
assert all(abs(F[k + 1] / F[k] - 2 ** (1 / 12)) < 1e-12 for k in range(12))
assert F[12] - F[11] > F[1] - F[0]


@figure("s18-rtx-semitones", size=(FULL, 2.5), aspect="auto", alt="Thirteen bars for the notes from A at 440 hertz to A at 880 hertz. Each bar is the same factor taller than the one before, so the steps grow. A dashed straight line joins the tops of the first and last bars, and the eleven bars between them stay below the line.")
def semitones(c):
    c.axes(0, 13.8, 0, 960, xticks=list(range(1, 14)), xticklabels=[str(k) for k in range(13)], yticks=[220, 440, 660, 880], xlabel="k", ylabel="hertz")
    for k, f in enumerate(F):
        c.polygon([(k + 0.68, 0), (k + 1.32, 0), (k + 1.32, f), (k + 0.68, f)], fill=tint("accent", 0.6), color="accent")
    c.segment((1, F[0]), (13, F[12]), color="ink", dash="dashed")
