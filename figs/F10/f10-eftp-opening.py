"""F10, Chapter 11, fig:eftp-opening. The sentence "each number is even or odd" and the answers of a program.

For each n the program of Section 11.9 returns a pair: a witness m and a tag, tt for "even" and ff for "odd", with
n = 2m in the first case and n = 2m + 1 in the second. The figure prints these answers for n = 0, ..., 7. The program
here computes them by the same recursion as the realizer of the chapter: the answer for 0 is (tt, 0), and the answer
for n + 1 is (ff, m) when the answer for n is (tt, m), and (tt, m + 1) when it is (ff, m). It checks each answer.
"""

from mhb.figlib import FULL, figure, tint

N = 8


def answers(n):
    out = [("tt", 0)]
    for _ in range(n - 1):
        tag, m = out[-1]
        out.append(("ff", m) if tag == "tt" else ("tt", m + 1))
    return out


ROWS = answers(N)
for n, (tag, m) in enumerate(ROWS):
    assert n == (2 * m if tag == "tt" else 2 * m + 1)
    assert (tag == "tt") == (n % 2 == 0)

ALT = ("At the top the sentence: for each n there is m with n = 2m or n = 2m + 1. Below it a table with eight "
       "columns, for n = 0 to 7. The second row gives the tag: tt for even n and ff for odd n. The third row gives "
       "the witness m: 0, 0, 1, 1, 2, 2, 3, 3. The fourth row shows the equation that the pair makes true, such as "
       "5 = 2 times 2 plus 1.")


@figure("f10-eftp-opening", size=(FULL * 0.92, 1.75), aspect="auto", alt=ALT)
def opening(c):
    c.view(-1.6, N + 0.1, -0.2, 4.9)
    c.label((N / 2 - 0.8, 4.45), "\\forall n \\; \\exists m \\; (n = 2m \\vee n = 2m + 1)", pos="center")
    heads = ["n", "\\text{tag}", "m", "\\text{check}"]
    for i, h in enumerate(heads):
        c.label((-0.8, 3.0 - i * 0.9 + 0.45), h, pos="center", size="footnotesize")
    for n, (tag, m) in enumerate(ROWS):
        x0 = n
        for i in range(4):
            y0 = 3.0 - i * 0.9
            fill = tint("accent", 0.85) if (i == 1 and tag == "tt") else None
            c.path([(x0, y0), (x0 + 1, y0), (x0 + 1, y0 + 0.9), (x0, y0 + 0.9)], closed=True, color="muted",
                   width=0.4, fill=fill)
        c.label((x0 + 0.5, 3.45), str(n), pos="center", size="footnotesize")
        c.label((x0 + 0.5, 2.55), "\\mathsf{" + tag + "}", pos="center", size="footnotesize")
        c.label((x0 + 0.5, 1.65), str(m), pos="center", size="footnotesize")
        rhs = f"2 \\cdot {m}" if tag == "tt" else f"2 \\cdot {m} {{+}} 1"
        c.label((x0 + 0.5, 0.75), rhs, pos="center", size="scriptsize")
