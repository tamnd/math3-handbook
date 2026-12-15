---
title: Rotating lines
---

A line with a chosen direction has a left side and a right side. In this section $S$ is a set of $n \ge 2$ points in general position, and we watch lines that pass through one or two points of $S$ while they turn. The number of points on the left of such a line changes only when the line passes a point. This makes it a good candidate for an invariant.

## Lines with a given count

A direction is special when it is parallel to a line through two points of $S$. There are at most $\binom{n}{2}$ special directions, and we avoid them when we choose a direction.

::: lemma lem:cgeo-parallel (One line for each count)
Let $u$ be a direction that is not special, and let $0 \le k \le n - 1$. Exactly one point $p$ of $S$ has the following property: the line through $p$ with direction $u$ has exactly $k$ points of $S$ on its left.
:::

::: proof
The $n$ lines with direction $u$ through the points of $S$ are parallel, and they are different, since $u$ is not special. List them from the left to the right, looking along $u$. The line in place $j$ has exactly the $j - 1$ earlier points on its left. So the count $k$ belongs to the line in place $k + 1$ and to no other.
:::

Now fix a point $q$ of $S$ and turn a line about $q$. The other points cross the line one at a time, since no two of them lie on one line with $q$. Each crossing moves one point from one side to the other, so the count on the left changes by exactly one. @fig:cgeo-halving shows both facts.

::: figure fig:cgeo-halving {fig=d11-cgeo-halving}
Left: seven points, and through each one the line with a fixed direction. Each point carries the number of points on the left of its line. The numbers are $0, 1, \dots, 6$, and only one line has $3$. Right: a line turns clockwise about $Q$. In its three drawn positions it has 1, 2 and 3 points on its left; the count changes by one at each point that the line passes.
:::

::: lemma lem:cgeo-turn (The middle count)
Let $k = \lfloor (n - 1)/2 \rfloor$, and let $q$ be a point of $S$. There is a direction $u$ that is not special such that the line through $q$ with direction $u$ has exactly $k$ points of $S$ on its left.
:::

::: proof
Start with a direction $u_0$ that is not special, and let $j$ be the number of points on the left of the line through $q$ with direction $u_0$. Turn the direction by $180°$. The line through $q$ is then the same line with the opposite direction, so its left side holds the $n - 1 - j$ points that were on the right. On the way the count changes by one at a time, so it takes every value between $j$ and $n - 1 - j$. One of these two numbers is at most $\frac{n-1}{2}$ and the other at least $\frac{n-1}{2}$, so $k$ lies between them. The count $k$ holds on a whole interval of directions, and we take a direction in it that is not special.
:::

## The windmill

::: example ex:cgeo-imo2011 (IMO 2011, Problem 2)
Let $S$ be a finite set of at least two points in the plane. Assume that no three points of $S$ are collinear. A windmill is a process that starts with a line $\ell$ going through a single point $P \in S$. The line rotates clockwise about the pivot $P$ until the first time that the line meets some other point belonging to $S$. This point, $Q$, takes over as the new pivot, and the line now rotates clockwise about $Q$, until it next meets a point of $S$. This process continues indefinitely. Show that we can choose a point $P$ in $S$ and a line $\ell$ going through $P$ such that the resulting windmill uses each point of $S$ as a pivot infinitely many times.

This is Problem 2 of the olympiad held in Amsterdam [@imo2011]. Its solution needs no formula, only careful counting.
:::

Give the line of the windmill a direction at the start, and let the direction turn with the line. While the line turns about one pivot, no point crosses it, since a point that reaches the line stops the turn. The question is what happens at a change of pivot.

::: lemma lem:cgeo-swap (The count survives a change of pivot)
Directly before and directly after a change of pivot, the line of a windmill has the same number of points on its left.
:::

::: proof
Let the line turn about $P$ and meet $Q$. Choose coordinates with $P = (0, 0)$, the line along the $x$-axis and its direction $(1, 0)$. Suppose first that $Q = (t, 0)$ with $t > 0$. Directly before the change, the line passes through $P$ with direction $(1, \varepsilon)$ for a small $\varepsilon > 0$, since it turns clockwise towards the $x$-axis. At $x = t$ this line has height $\varepsilon t > 0$, so $Q$ lies below it, on its right. Directly after the change, the line passes through $Q$ with direction $(1, -\varepsilon)$. At $x = 0$ it has height $\varepsilon t > 0$, so $P$ lies below it, on its right as well.

If $Q = (t, 0)$ with $t < 0$, the same computation gives heights $\varepsilon t < 0$ in both places, and both $Q$ before and $P$ after lie on the left. In both cases $P$ ends on the side where $Q$ was. The other points do not move between the sides, since none of them lies on the line $PQ$. So the count on the left is the same before and after.
:::

::: proposition prop:cgeo-windmill (The windmill)
Let $k = \lfloor (n - 1)/2 \rfloor$. Start a windmill with a line through a single point of $S$ that has a direction that is not special and exactly $k$ points of $S$ on its left. Then every point of $S$ is a pivot infinitely many times.
:::

::: proof
Such a start exists by @lem:cgeo-parallel. By @lem:cgeo-swap, whenever the line passes through a single point, it has exactly $k$ points on its left.

The line turns clockwise at all times. At each change of pivot its direction is special, and two changes in a row happen at different special directions, since no three points lie on one line. So between two changes the line turns at least by the least angle between two special directions. Hence the total turn grows without bound, and the direction passes through every angle once in each full turn.

Take a point $q$ of $S$. By @lem:cgeo-turn there is a direction $u_q$ that is not special for which the line through $q$ with direction $u_q$ has exactly $k$ points on its left. Look at a moment when the direction of the windmill is $u_q$. Since $u_q$ is not special, the line passes through its pivot only. It has the direction $u_q$ and $k$ points on its left, so by the uniqueness in @lem:cgeo-parallel it is the line through $q$. Hence $q$ is the pivot at this moment. This happens once in each full turn, so $q$ is a pivot infinitely many times.
:::

The proof never follows the windmill step by step. It uses two invariants, the count on the left and the fact that the direction keeps turning, and an existence statement for each point. A start with another count can fail: a line with no point on its left runs round the hull, and its pivots are the corners only (@exr:cgeo-windmill-hull).

The program examples/D11/hull runs the windmill. At each step it finds the point that the line meets first. For each other point $a$ it measures the angle by which the line must turn clockwise about the pivot to reach $a$, modulo $180°$, and it takes the smallest.

```go file=examples/D11/hull/hull.go region=step
next, best := -1, math.Inf(1)
for i, a := range pts {
    if i == p {
        continue
    }
    phi := math.Atan2(float64(a.Y-pts[p].Y), float64(a.X-pts[p].X))
    d := math.Mod(theta-phi, math.Pi)
    if d < 0 {
        d += math.Pi
    }
    if d < 1e-12 {
        d += math.Pi
    }
    if d < best {
        next, best = i, d
    }
}
```

The tests run the windmill on random sets of up to 15 points. From a start with $k$ points on the left, every point is a pivot within one full turn, and the count on the left never changes.

## A line through a red and a blue point

::: proposition prop:cgeo-red-blue (A line that halves both colours)
Let $S$ consist of $n$ red and $n$ blue points in general position, $n \ge 1$. Some line through a red and a blue point of $S$ has as many red as blue points on each of its sides.
:::

::: proof
Let $p$ be the lowest point of $S$, and the leftmost among the lowest if there are two. Say $p$ is red; the other case is the same with the colours exchanged. All other points lie above the horizontal line through $p$ or to its right on it. List them by the angle of the ray from $p$, from $0°$ to $180°$. The angles are different, since no two other points lie on one line with $p$.

Walk along the list. Start at height 0, go up by one at a red point and down by one at a blue point. The list has $n - 1$ red and $n$ blue points, so the walk ends at height $-1$. Let $q$ be the first point at which the walk reaches $-1$. The step to $q$ goes down, so $q$ is blue, and the walk was at height 0 before $q$. So the points before $q$ in the list contain as many red as blue points. @fig:cgeo-red-blue shows the walk.

The points before $q$ lie on one side of the line $pq$, and the points after $q$ on the other side. The first group is balanced. The whole set without $p$ and $q$ is balanced too, so the second group is balanced as well.
:::

::: figure fig:cgeo-red-blue {fig=d11-cgeo-red-blue}
Red points are filled dots and blue points are hollow dots. Left: the lowest point $p$, and the other seven points numbered by the angle of the ray from $p$. The line from $p$ through the blue point 5 has two points of each colour on its right and one of each on its left. Right: the walk that goes up at red points and down at blue points. It first reaches $-1$ at point 5.
:::

The proposition gives a second proof of the matching of Putnam 1979, Problem A4, which Chapter 4 proved by the shortest total length (@ex:xtr-putnam).

::: corollary cor:cgeo-matching (Matchings without crossings)
Let $S$ consist of $n$ red and $n$ blue points in general position. The points can be joined in $n$ red and blue pairs by segments, no two of which meet.
:::

::: proof
We use induction on $n$. For $n = 0$ there is nothing to do. For $n \ge 1$ take the line $pq$ of @prop:cgeo-red-blue and join $p$ to $q$. Each side of the line holds a balanced set with fewer points, which by the induction hypothesis has a matching without crossings. The segments of one side lie in an open half-plane, so they meet neither the segments of the other side nor the segment $pq$.
:::

::: check chk:cgeo-rotating
1. A set has 6 points in general position. What is $k$ in @prop:cgeo-windmill, and how many points lie on the right of the line?
2. In the proof of @lem:cgeo-swap, do the computation for $Q = (t, 0)$ with $t < 0$.
3. In the proof of @prop:cgeo-red-blue, why does the walk reach $-1$ at all?
4. Why must the direction of the windmill be not special at the moment used in the proof of @prop:cgeo-windmill?
:::
