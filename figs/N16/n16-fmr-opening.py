"""N16, Chapter 11, fig:fmr-opening. The numbers r_3(N) for N <= 27, and a largest set for each N at which r_3 grows.

The rule for the sets: the first largest set in the order of the dictionary. The search takes the numbers from low to
high, takes x before it leaves x out, and stops a branch if the numbers that are left cannot give enough elements. So
it proves the maximum. The program asserts the values of the text and that no set has a progression.
"""

from mhb.figlib import FULL, figure

M = 27


def search(n, size, r):
    """The first subset of {1, ..., n} with the given size and no progression of three terms, or None."""
    chosen = []

    def step(x):
        need = size - len(chosen)
        if need == 0:
            return True
        # a set in {x, ..., n} is a translate of a set in {1, ..., n - x + 1}
        if x > n or r[min(n - x + 1, len(r) - 1)] < need and n - x + 1 < len(r):
            return False
        if not any(2 * b - x in chosen for b in chosen):
            chosen.append(x)
            if step(x + 1):
                return True
            chosen.pop()
        return step(x + 1)

    return list(chosen) if step(1) else None


R, GROW = [0], {}
for N in range(1, M + 1):
    s = search(N, R[-1] + 1, R)
    if s:
        GROW[N] = s
        assert not any(2 * b - a in s for a in s for b in s if a < b)
    R.append(R[-1] + (1 if s else 0))
assert R[1:10] == [1, 2, 2, 3, 4, 4, 4, 4, 5] and R[14] == 8 and R[20] == 9 and R[27] == 11
assert list(GROW) == [1, 2, 4, 5, 9, 11, 13, 14, 20, 24, 26]

ALT = ("Left, a staircase of dots for N from 1 to 27 that rises from 1 to 11. Right, eleven rows of dots, one for each "
       "N at which the value grows, from 1 at the bottom to 26 at the top. Large dots mark the numbers of a largest "
       "set, and small dots the other numbers up to N.")


@figure("n16-fmr-opening", size=(FULL * 0.95, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    left.axes(0, 28, 0, 12, xlabel="N", ylabel="r_3(N)", xticks=[9, 14, 20, 27], xticklabels=["9", "14", "20", "27"],
              yticks=[1, 5, 8, 11], yticklabels=["1", "5", "8", "11"], over=0.0)
    for n in range(1, M + 1):
        left.point((n, R[n]), color="accent", r=1.7)
    for row, (n, s) in enumerate(GROW.items()):
        right.label((0, row), str(n), pos="left", size="scriptsize", gap=3)
        for x in range(1, n + 1):
            right.point((x, row), color="accent" if x in s else "muted", r=2.0 if x in s else 0.6)
