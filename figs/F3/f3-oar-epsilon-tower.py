"""F3, Chapter 5, fig:oar-epsilon-tower. The tower omega, omega^omega, omega^(omega^omega), ... rising to epsilon_0.

The marks e_0 = omega, e_1 = omega^omega and so on sit at the fractions 1 - Q**(n+1) of the segment, so they crowd
toward its right end, where epsilon_0 is drawn as a ring. Between two marks the ordinals of the next level fill the
gap. The finite ordinals are the small dots below omega. The program checks that the marks
increase and stay below the end.
"""

from mhb.figlib import FULL, figure

L, Q, N = 10.0, 0.55, 9
MARKS = [L * (1 - Q ** (n + 1)) for n in range(N)]
NAMES = [r"\omega", r"\omega^\omega", r"\omega^{\omega^\omega}", r"\omega^{\omega^{\omega^\omega}}"]
assert all(a < b for a, b in zip(MARKS, MARKS[1:])) and MARKS[-1] < L

ALT = ("A horizontal line of ordinals from 0 to epsilon zero. Marks labelled omega, omega to the omega, omega to the "
       "omega to the omega, and so on, crowd toward the right end, where a ring marks epsilon zero. Each mark is omega "
       "raised to the one before.")


@figure("f3-oar-epsilon-tower", size=(FULL, 1.0), alt=ALT)
def epsilon_tower(c):
    c.segment((0, 0), (L, 0), color="light")
    c.point((0, 0), r=1.6)
    c.label((0, 0), "0", pos="below", size="small")
    for k in range(1, 6):
        c.point((MARKS[0] * (1 - 0.6 ** k), 0), r=0.9, color="muted")
    for n, x in enumerate(MARKS):
        c.tick((x, 0), (0, 1), length=6.0 if n < 4 else 4.0)
        if n < len(NAMES):
            c.label((x, 0), NAMES[n], pos="above" if n % 2 == 0 else "below", size="small")
    c.point((L, 0), r=2.4, hollow=True, color="accent")
    c.label((L, 0), r"\varepsilon_0", pos="above", color="accent")
