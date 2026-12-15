"""D11, Chapter 3, fig:mono-oslo. A row of coins A and B under the chain move of IMO 2022, Problem 1.

With n = 4 and k = 5, a step finds the longest chain of equal coins that contains the fifth coin and moves it to
the left end. The method: the program runs the process from ABBABAAB, checks the rows ABBABAAB, BABBAAAB, AAABABBB,
AAAABBBB, and checks that the number of chains falls 6, 5, 4, 2, so that after three steps the leftmost four coins
are all of one type.
"""

from mhb.figlib import FULL, figure, tint

N, K = 4, 5
START = "ABBABAAB"


def chain(s, k):
    i = k - 1
    a = b = i
    while a > 0 and s[a - 1] == s[i]:
        a -= 1
    while b < len(s) - 1 and s[b + 1] == s[i]:
        b += 1
    return a, b


def step(s, k):
    a, b = chain(s, k)
    return s[a:b + 1] + s[:a] + s[b + 1:]


def chains(s):
    return 1 + sum(s[i] != s[i + 1] for i in range(len(s) - 1))


ROWS = [START]
while len(set(ROWS[-1][:N])) > 1:
    ROWS.append(step(ROWS[-1], K))
assert ROWS == ["ABBABAAB", "BABBAAAB", "AAABABBB", "AAAABBBB"]
assert [chains(r) for r in ROWS] == [6, 5, 4, 2]

ALT = ("Four rows of eight coins, each coin a circle with the letter A or B, the A coins light and the B "
       "coins dark. The rows are ABBABAAB, BABBAAAB, AAABABBB and AAAABBBB. A small triangle above the fifth "
       "place marks the coin k = 5. In the first three rows the chain that contains the fifth coin is "
       "outlined. Each row is the result of the step on the row above. At the right of each row the number "
       "of chains is written: 6, 5, 4, 2.")

D = 0.42


@figure("d11-mono-oslo", size=(FULL, 2.0), alt=ALT)
def oslo(c):
    c.polygon([((K - 0.5) * D - 0.07, 0.38), ((K - 0.5) * D + 0.07, 0.38), ((K - 0.5) * D, 0.27)], color="ink",
              width=0.4, fill="ink")
    for r, s in enumerate(ROWS):
        y = -r * 0.55
        last = r == len(ROWS) - 1
        if not last:
            a, b = chain(s, K)
            c.rounded_rect(a * D + 0.02, y - 0.2, (b + 1) * D - 0.02, y + 0.2, 0.08, color="accent", width=0.9)
        for i, ch in enumerate(s):
            p = ((i + 0.5) * D, y)
            c.circle(p, 0.16, color="ink", width=0.5, fill=tint("accent", 0.9 if ch == "A" else 0.45))
            c.label(p, rf"\mathrm{{{ch}}}", pos="center", size="scriptsize")
        c.text((len(s) * D + 0.2, y), f"{chains(s)} chains", pos="right", size="footnotesize")
