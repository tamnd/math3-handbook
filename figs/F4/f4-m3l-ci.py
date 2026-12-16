"""F4, Chapter 11, fig:m3l-ci. The steps of scripts/ci.sh of math3-lean and their times.

The times are the lines of build/times.tsv of one run of scripts/ci.sh at the commit 58fce46 (tag v0.2.8) on a Linux
server of the project, on 16 December 2026, with the compiled files of earlier runs in place. The run ended with
"ci.sh: all checks pass". The first step, the text checks, is not timed by the script. The colours follow the step
headers of ci.sh: the cache, the build of the main libraries, and the checks and tests.
"""

from mhb.figlib import FULL, figure, style, tint

ROWS = [
    ("text checks (grep)", None, "series3"),
    ("lake exe cache get", 85, "muted"),
    ("lake build checkimports", 4, "series3"),
    ("lake build --wfail Math3Core", 5, "series1"),
    ("lake build --wfail F1", 13, "series1"),
    ("lake build --wfail A1", 20, "series1"),
    ("lake build --wfail A2", 5, "series1"),
    ("lake build --wfail N1", 15, "series1"),
    ("lake build --wfail N2", 5, "series1"),
    ("lake build --wfail D1", 5, "series1"),
    ("lake build --wfail P1", 15, "series1"),
    ("lake build --wfail S1", 7, "series1"),
    ("lake build --wfail S11", 8, "series1"),
    ("lake build --wfail S23", 15, "series1"),
    ("lake build Exercises", 16, "series1"),
    ("lake build Solutions", 13, "series1"),
    ("lake test", 4, "series3"),
    ("lake build bookexport", 3, "series3"),
    ("lake build checkaxioms", 3, "series3"),
    ("lake exe checkaxioms", 14, "series3"),
    ("lake exe bookexport", 25, "series3"),
]
TOTAL = sum(t for _, t, _ in ROWS if t is not None)
assert TOTAL == 280

ALT = ("A horizontal bar chart with 21 rows, one per step of ci.sh, from top to bottom in the order of the script. "
       "The text checks are not timed. Then: cache get 85 seconds, build checkimports 4, the main libraries "
       "Math3Core 5, F1 13, A1 20, A2 5, N1 15, N2 5, D1 5, P1 15, S1 7, S11 8, S23 15, Exercises 16, "
       "Solutions 13, lake test 4, build bookexport 3, build checkaxioms 3, exe checkaxioms 14 and exe bookexport 25. "
       "The total is 280 seconds.")


def tt(s):
    return r"\texttt{" + s.replace("-", "-{}") + "}"


@figure("f4-m3l-ci", size=(FULL, 3.0), aspect="auto", alt=ALT)
def ci(c):
    x0, scale, dy = 4.2, 0.068, 0.3
    n = len(ROWS)
    for k, (name, t, col) in enumerate(ROWS):
        y = (n - 1 - k) * dy
        c.text((x0 - 0.15, y), tt(name), pos="left", size="tiny")
        if t is None:
            c.text((x0 + 0.05, y), "not timed", pos="right", size="tiny", color="muted")
            continue
        c.rounded_rect(x0, y - 0.1, x0 + t * scale, y + 0.1, 0.02, color=col, width=style.GRID,
                       fill=tint(col, 0.6))
        c.text((x0 + t * scale + 0.08, y), str(t), pos="right", size="tiny")
    c.segment((x0, -0.25), (x0, (n - 1) * dy + 0.2), color="ink", width=style.GRID)
    for s in (0, 20, 40, 60, 80):
        c.segment((x0 + s * scale, -0.25), (x0 + s * scale, -0.32), color="ink", width=style.GRID)
        c.text((x0 + s * scale, -0.45), str(s), size="tiny")
    c.text((x0 + 40 * scale, -0.75), "seconds", size="tiny", color="muted")
    c.text((x0 + 90 * scale + 1.6, 2.6), r"total: %d s" % TOTAL, pos="right", size="scriptsize")
    for k, (lab, col) in enumerate([("cache", "muted"), ("build", "series1"), ("checks and tests", "series3")]):
        y = 5.4 - k * 0.32
        c.rounded_rect(x0 + 90 * scale + 1.6, y - 0.08, x0 + 90 * scale + 1.9, y + 0.08, 0.02, color=col,
                       width=style.GRID, fill=tint(col, 0.6))
        c.text((x0 + 90 * scale + 2.0, y), lab, pos="right", size="tiny")
