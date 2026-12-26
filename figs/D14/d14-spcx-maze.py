"""D14, Chapter 3, fig:spcx-maze. A maze with 96 rooms: the marks of a search, and the shortest way.

The program builds the maze with a fixed sequence of numbers, runs the search with marks from s until it stands in t, finds
the shortest way by breadth-first search, and checks the numbers of the caption.
"""

from collections import deque

from mhb.figlib import FULL, figure, tint

W, H = 12, 8
S, T = (0, H - 1), (W - 1, 0)


def numbers(seed):
    """The generator of Park and Miller, so that the maze is the same on each computer."""
    while True:
        seed = seed * 16807 % (2**31 - 1)
        yield seed


def build(seed, extra):
    """A maze with a way between all rooms, and then `extra` more doors."""
    num = numbers(seed)
    door = {(x, y): [] for x in range(W) for y in range(H)}

    def near(r):
        x, y = r
        return [q for q in ((x + 1, y), (x, y - 1), (x - 1, y), (x, y + 1)) if q in door]
    seen, stack = {S}, [S]
    while stack:
        new = [q for q in near(stack[-1]) if q not in seen]
        if not new:
            stack.pop()
            continue
        q = new[next(num) // 7 % len(new)]
        door[stack[-1]].append(q)
        door[q].append(stack[-1])
        seen.add(q)
        stack.append(q)
    while extra:
        r = (next(num) // 7 % W, next(num) // 7 % H)
        new = [q for q in near(r) if q not in door[r]]
        if new:
            q = new[next(num) // 7 % len(new)]
            door[r].append(q)
            door[q].append(r)
            extra -= 1
    return door


def search(door):
    """The rooms in the order in which the search with marks enters them, until it is in T."""
    marks, stack = [S], [S]
    while stack[-1] != T:
        new = [q for q in door[stack[-1]] if q not in marks]
        if new:
            marks.append(new[0])
            stack.append(new[0])
        else:
            stack.pop()
    return marks


def shortest(door):
    before, queue = {S: None}, deque([S])
    while queue:
        r = queue.popleft()
        for q in door[r]:
            if q not in before:
                before[q] = r
                queue.append(q)
    way = [T]
    while before[way[-1]] is not None:
        way.append(before[way[-1]])
    return way[::-1]


DOOR = build(320, 6)
MARKS = search(DOOR)
WAY = shortest(DOOR)
MIDDLE = WAY[len(WAY) // 2]
assert len(DOOR) == 96 and len(MARKS) == 60 and len(WAY) - 1 == 24 and WAY.index(MIDDLE) == 12

ALT = ("The same maze twice, with 12 by 8 square rooms, the room s at the top left and the room t at the bottom "
       "right. In the left picture a search has marked 60 rooms, with a dot in each except s and t. In the right "
       "picture a line with 24 steps goes from s to t through the open doors, and a ring marks the room after 12 "
       "steps.")


@figure("d14-spcx-maze", size=(FULL, 1.95), panels=2, alt=ALT)
def maze(left, right):
    for c in (left, right):
        for x, y in DOOR:
            if x + 1 < W and (x + 1, y) not in DOOR[x, y]:
                c.segment((x + 0.5, y - 0.5), (x + 0.5, y + 0.5), width=0.7)
            if y + 1 < H and (x, y + 1) not in DOOR[x, y]:
                c.segment((x - 0.5, y + 0.5), (x + 0.5, y + 0.5), width=0.7)
        c.polygon([(-0.5, -0.5), (W - 0.5, -0.5), (W - 0.5, H - 0.5), (-0.5, H - 0.5)], width=1.2)
        for r, name in ((S, "s"), (T, "t")):
            x, y = r
            c.polygon([(x - 0.42, y - 0.42), (x + 0.42, y - 0.42), (x + 0.42, y + 0.42), (x - 0.42, y + 0.42)],
                      fill=tint("accent", 0.75), color=None)
            c.label(r, name, pos="center", size="footnotesize")
    for r in MARKS:
        if r not in (S, T):
            left.point(r, color="accent", r=1.6)
    pts = [(x, y) for x, y in WAY]
    pts[0] = tuple(a + 0.36 * (b - a) for a, b in zip(WAY[0], WAY[1]))
    pts[-1] = tuple(a + 0.36 * (b - a) for a, b in zip(WAY[-1], WAY[-2]))
    right.path(pts, color="accent", width=1.5)
    right.circle(MIDDLE, 0.33, color="ink", width=1.2, fill="white")
