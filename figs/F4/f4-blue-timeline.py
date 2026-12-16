"""F4, Chapter 10, fig:blue-timeline. The large formal proofs of the chapter on a time axis.

A bar runs over the years of work where both ends are known from the sources of the chapter, and a dot marks the end:
the odd order theorem from May 2006 to September 2012 [gonthier2013], Flyspeck from January 2003 to August 2014
[hales2017], the Liquid Tensor Experiment from December 2020 to July 2022 [scholze2022, commelin2022], the PFR project
from November to December 2023 [gowers2025, tao2023], and the FLT project from 2024 [buzzard2024], still running. For
the Grundlagen (1977) and the four colour theorem (2005) only the year of the end is drawn, and also for the formal
proof of Fermat's Last Theorem by an AI model in September 2026 [buzzard2026b].
"""

from mhb.figlib import FULL, figure, style

# (words, system, start or None, end or None; None as end means still running)
ROWS = [
    ("Grundlagen", "Automath", None, 1977.5),
    ("four colour theorem", "Coq", None, 2005.5),
    ("odd order theorem", "Coq", 2006.4, 2012.7),
    ("Kepler conjecture", "HOL Light, Isabelle", 2003.0, 2014.6),
    ("Liquid Tensor Experiment", "Lean 3", 2020.9, 2022.5),
    ("PFR conjecture", "Lean 4", 2023.86, 2023.93),
    ("FLT project", "Lean 4", 2024.3, None),
    ("FLT by an AI model", "Lean 4", None, 2026.7),
]
X0, X1, NOW = 1965, 2028, 2026.96
for _, _, a, b in ROWS:
    assert (a is None or X0 < a < X1) and (b is None or (X0 < b <= NOW and (a is None or a < b)))

ALT = ("A time axis from 1965 to 2028 with eight rows. Grundlagen in Automath, a dot at 1977. Four colour theorem in "
       "Coq, a dot at 2005. Kepler conjecture in HOL Light and Isabelle, a bar from 2003 to 2014. Odd order theorem "
       "in Coq, a bar from 2006 to 2012. Liquid Tensor Experiment in Lean 3, a short bar from 2020 to 2022. PFR "
       "conjecture in Lean 4, a dot at the end of 2023. FLT project in Lean 4, a bar from 2024 with an open end. FLT "
       "by an AI model in Lean 4, a dot at 2026.")


@figure("f4-blue-timeline", size=(FULL, 2.3), aspect="auto", alt=ALT)
def timeline(c):
    y0 = -0.9
    c.segment((X0, y0), (X1, y0), color="ink", width=style.AXIS)
    for t in range(1970, 2030, 10):
        c.tick((t, y0), (0, 1))
        c.text((t, y0 - 0.25), str(t), pos="below", size="footnotesize")
    for i, (words, system, a, b) in enumerate(ROWS):
        y = len(ROWS) - 1 - i
        c.segment((X0, y), (X1, y), color="light", width=style.GRID)
        if a is not None:
            c.segment((a, y), (b if b is not None else NOW, y), color="series1", width=4.0)
        if b is None:
            c.arrow((NOW, y), (X1, y), color="series1", width=style.CTRL, dash="dashed")
        else:
            c.point((b, y), r=2.4, color="series1")
        label = r"\textbf{" + words + r"}, " + system
        if (a or b) < 2000:
            c.text(((b or a) + 0.8, y), label, pos="right", size="footnotesize")
        else:
            c.text(((a or b) - 0.8, y), label, pos="left", size="footnotesize")
