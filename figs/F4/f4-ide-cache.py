"""F4, Chapter 1, fig:ide-cache. What the command lake exe cache get saves: the size of Mathlib as source and as compiled files.

The numbers were measured on server3 in the Mathlib package of math3-lean (Mathlib v4.36.0, commit fc4f59e5,
2026-12-15): 8 712 Lean files with 2 368 060 lines and 118 MB of source, and 8 712 compiled .olean files with 5.9 GB.
Each Lean file gives one .olean file. lake build compiles them all on your computer; lake exe cache get
downloads the compiled files instead. The program checks that the counts agree and draws the two sizes to scale.
"""

from mhb.figlib import FULL, figure, tint

LEAN_FILES, OLEAN_FILES = 8712, 8712
LINES = 2_368_060
SOURCE_GB, BUILD_GB = 0.118, 5.9
assert LEAN_FILES == OLEAN_FILES
RATIO = BUILD_GB / SOURCE_GB
assert 45 < RATIO < 55

ALT = ("Two horizontal bars drawn to scale. The short bar is the source of Mathlib: 8 712 Lean files, 2.4 million "
       "lines, 118 MB. The long bar is the compiled Mathlib: 8 712 .olean files, 5.9 GB, about 50 times larger. An "
       "arrow goes from the short bar to the long bar. Below, two lines: lake build compiles each file on your "
       "computer; lake exe cache get downloads the compiled files.")

SCALE = 3.6 / BUILD_GB     # inches per GB


@figure("f4-ide-cache", size=(FULL, 1.5), alt=ALT)
def cache(c):
    x0 = 1.35
    rows = [(0.6, SOURCE_GB, "source", f"{LEAN_FILES:,}".replace(",", r"\,") + r" \texttt{.lean} files, "
             + f"{LINES / 1e6:.1f} million lines, 118 MB", False),
            (0.0, BUILD_GB, "compiled", f"{OLEAN_FILES:,}".replace(",", r"\,") + r" \texttt{.olean} files, 5.9 GB",
             True)]
    for y, gb, name, note, acc in rows:
        c.rounded_rect(x0, y - 0.12, x0 + gb * SCALE, y + 0.12, 0.02, color="accent" if acc else "ink", width=0.4,
                       fill=tint("accent", 0.8) if acc else tint("muted", 0.7))
        c.text((x0 - 0.1, y), name, pos="left", size="footnotesize")
        if acc:
            c.text((x0 + 0.1, y), note, pos="right", size="scriptsize")
        else:
            c.text((x0 + gb * SCALE + 0.1, y), note, pos="right", size="scriptsize")
    c.text((x0, -0.45), r"\texttt{lake build}: compile each file on your computer", pos="right",
           size="scriptsize", color="muted")
    c.text((x0, -0.7), r"\texttt{lake exe cache get}: download the compiled files", pos="right",
           size="scriptsize", color="accent")
    c.arrow((x0 + SOURCE_GB * SCALE / 2, 0.47), (x0 + SOURCE_GB * SCALE / 2, 0.14), color="muted", width=0.5)
