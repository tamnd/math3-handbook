"""D12, Chapter 2, fig:srt-radix. Three passes of radix sort on ten numbers of three digits.

The first column is the input. Each later column is the list after one stable pass of counting sort on one digit: the
last digit, then the middle digit, then the first digit. The digit that the pass sorted on is in bold. The method: the
program runs the three passes with a stable sort, checks after pass t that the numbers are sorted by their last t
digits (prop:srt-radix-correct), and that the last column is sorted.
"""

from mhb.figlib import FULL, figure, style, tint

A = [318, 251, 742, 135, 627, 413, 956, 284, 571, 461]
COLS = [A]
for t in range(3):
    COLS.append(sorted(COLS[-1], key=lambda v: v // 10 ** t % 10))   # Python's sort is stable
    m = 10 ** (t + 1)
    assert all(COLS[-1][k] % m <= COLS[-1][k + 1] % m for k in range(len(A) - 1))
assert COLS[-1] == sorted(A)
assert COLS[1][:3] == [251, 571, 461]   # the three numbers that end in 1 keep their input order

ALT = ("Four columns of ten numbers joined by arrows. The input column reads 318, 251, 742, 135, 627, 413, 956, 284, "
       "571, 461. After sorting on the last digit: 251, 571, 461, 742, 413, 284, 135, 956, 627, 318. After the middle "
       "digit: 413, 318, 627, 135, 742, 251, 956, 461, 571, 284. After the first digit: 135, 251, 284, 318, 413, 461, "
       "571, 627, 742, 956.")

DX, DY = 1.45, 0.25
HEAD = [r"\text{input}", r"\text{last digit}", r"\text{middle digit}", r"\text{first digit}"]


def shown(v, t):
    s = f"{v:03d}"
    if t is None:
        return s
    k = 2 - t
    return s[:k] + r"\mathbf{" + s[k] + "}" + s[k + 1:]


@figure("d12-srt-radix", size=(FULL * 0.75, 2.8), alt=ALT)
def radix(c):
    for col, keys in enumerate(COLS):
        x = col * DX
        c.label((x, 0.3), HEAD[col], pos="center", size="footnotesize", color="accent" if col else "ink")
        for k, v in enumerate(keys):
            c.label((x, -k * DY), shown(v, col - 1 if col else None), pos="center", size="footnotesize")
        if col:
            c.arrow((x - DX + 0.32, -4.5 * DY), (x - 0.32, -4.5 * DY), color="muted", width=style.CTRL)
