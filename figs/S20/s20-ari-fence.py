"""S20, Chapter 2, fig:ari-fence (02-ari-nth-term.md).

A fence of 50 m with a post every 10 m, from the first metre to the last. The posts stand at 0, 10, ..., 50: an
arithmetic sequence with 6 terms but only 5 gaps.
"""
from mhb.figlib import FULL, figure

posts = list(range(0, 51, 10))
assert len(posts) == 6 and len(posts) - 1 == 5 == (50 - 0) // 10
U = 0.1   # one metre


@figure("s20-ari-fence", size=(FULL * 0.85, 1.25), alt="A fence from 0 to 50 metres with posts at 0, 10, 20, 30, 40 and 50 metres and two rails between them. Braces under the five gaps say 10 m. There are 6 posts and 5 gaps.")
def fence(c):
    for y in (0.35, 0.75):
        c.segment((0, y), (50 * U, y), color="muted", width=1.2)
    for i, x in enumerate(posts, start=1):
        c.region([(x * U - 0.07, 0), (x * U + 0.07, 0), (x * U + 0.07, 1.0), (x * U - 0.07, 1.0)], color="accent", k=0.3, edge="ink")
        c.label((x * U, 1.0), str(i), pos="above", size="scriptsize")
    for x0, x1 in zip(posts, posts[1:]):
        c.brace((x1 * U - 0.08, -0.05), (x0 * U + 0.08, -0.05), r"10\text{ m}", size="scriptsize")
    c.text((50 * U + 0.3, 0.55), "6 posts, 5 gaps", pos="right", size="small")
