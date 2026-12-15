---
title: Convex hulls
---

A set of points in the plane is convex when it contains the segment between any two of its points. A disc, a triangle and a half-plane are convex. A polygon is convex when its inside, together with its sides, is a convex set. In this chapter a finite set of points is in general position when no three of its points lie on one line. Chapter 5 asked in addition that no two points have the same $x$-coordinate; here we do not need this.

## Corners of a finite set

Let $S$ be a finite set of points. A point $p$ of $S$ is a corner of $S$ when some line through $p$ has all other points of $S$ strictly on one side. The point of $S$ with the least $x$-coordinate, and the least $y$-coordinate among those, is always a corner. To see this, turn the vertical line through it a little, so that the points above it on the vertical line move to the right side.

The corners of $S$, joined in their order round the set, form a convex polygon that contains $S$. This polygon is the convex hull of $S$, and its corners are the corners of $S$. @fig:cgeo-hull shows a set and its hull. A rubber band stretched round nails at the points of $S$ takes the shape of the hull. We use these facts as working facts; the monotone chain below builds the hull and so shows that it exists.

::: figure fig:cgeo-hull {fig=d11-cgeo-hull}
Left: twelve points and their convex hull. The corners are the filled dots; each hollow dot lies inside a triangle of three corners. Right: the lower chain of the monotone chain, built from left to right. The new point $r$ makes a turn to the right with the last edge, so the point $q$ leaves the chain (dashed edges), and the chain goes on to $r$.
:::

A point inside a triangle of other points of $S$ is not a corner. For points in general position the converse holds as well, and this gives a test that uses only triangles.

::: proposition prop:cgeo-corner (Corners and triangles)
Let $S$ be a finite set of points in general position, and let $p$ be a point of $S$. Then $p$ is a corner of $S$ if and only if $p$ lies in no triangle whose corners are three other points of $S$.
:::

::: proof
Suppose first that $p$ lies in the triangle $abc$, where $a$, $b$ and $c$ are other points of $S$. Let $\ell$ be a line through $p$. If $a$, $b$ and $c$ lay strictly on one side of $\ell$, that open half-plane would contain the whole triangle, since it is convex. But $p$ lies on $\ell$. So no line through $p$ has all other points on one side, and $p$ is not a corner.

Now suppose that $p$ is not a corner, and take another point $a$ of $S$. No third point of $S$ lies on the line $pa$. Suppose that all points other than $p$ and $a$ lay strictly on one side of this line. Then we could turn the line a little about $p$, so that $a$ moves to the same side and no other point crosses it. Then $p$ would be a corner. So there are points of $S$ on both sides of the line $pa$.

Measure the angle of each ray from $p$ counterclockwise from the ray towards $a$. Points on the left of the line from $p$ to $a$ have angles between $0°$ and $180°$, and points on the right have angles between $180°$ and $360°$. Let $b$ be the point on the left with the largest angle $\beta$, and let $c$ be the point on the right with the smallest angle $\gamma$. All points lie at angles in $[0°, \beta]$ or in $[\gamma, 360°)$.

If $\gamma - \beta \ge 180°$, all rays from $p$ lie in an angle of $360° - (\gamma - \beta) \le 180°$, from $\gamma$ round to $\beta$. Equality would put $b$, $p$ and $c$ on one line, which general position forbids. So all rays lie in an angle less than $180°$, and a line through $p$ outside this angle has all other points on one side. Then $p$ is a corner, which is false. Hence $\gamma - \beta < 180°$.

The three angles between the rays to $a$, $b$ and $c$ are $\beta$, $\gamma - \beta$ and $360° - \gamma$, and each is less than $180°$. Three rays from $p$ with all three angles between them less than $180°$ do not lie in a half-plane bounded by a line through $p$, so $p$ lies inside the triangle $abc$.
:::

A finite set is in convex position when every point of it is a corner. A corner of $S$ is also a corner of each subset of $S$ that contains it, since the same line works. So @prop:cgeo-corner gives a test with four points.

::: corollary cor:cgeo-four (Four points decide)
A finite set in general position is in convex position if and only if every four of its points are in convex position.
:::

::: proof
If the set is in convex position, so is every subset. If a point $p$ is not a corner, @prop:cgeo-corner gives three other points $a$, $b$, $c$ with $p$ in the triangle $abc$. Then the four points $a$, $b$, $c$, $p$ are not in convex position.
:::

So a convex polygon with $n$ corners hides in a set exactly when $n$ of its points have no point inside a triangle of three others. Chapter 5 proved that five points in general position always contain a convex quadrilateral (@prop:php-klein), and that $\binom{2n-4}{n-2} + 1$ points contain a convex $n$-gon (@cor:php-convex-polygon). The next example uses an extremal choice in the style of Chapter 4.

::: example ex:cgeo-empty-triangle (An empty triangle)
Every set of $n \ge 3$ points in general position has three points whose triangle contains no other point of the set.

There are finitely many triangles, and each has a positive area, since no three points lie on a line. Take a triangle $abc$ of the least area. If a point $d$ of the set lay inside it, the triangle $abd$ would lie inside $abc$ and have a smaller area. So $abc$ is empty.
:::

## The monotone chain

To compute the hull we need a test for the direction of a turn. For points $o$, $a$, $b$ let

$$\operatorname{cross}(o, a, b) = (a_x - o_x)(b_y - o_y) - (a_y - o_y)(b_x - o_x).$$ {#eq:cgeo-cross}

This is twice the signed area of the triangle $oab$. It is positive when the path $o \to a \to b$ turns left, that is, counterclockwise, negative when it turns right, and zero when the three points lie on one line. The test uses only products and differences, so it is exact for integer coordinates.

The monotone chain of A. M. Andrew sorts the points from left to right and builds the lower part of the hull and then the upper part [@andrew1979].

::: algorithm alg:cgeo-hull (The monotone chain)
1. sort the points by $x$, and by $y$ when the $x$-coordinates are equal
2. lower chain: take the points in this order. Before adding a point $r$, remove the last point of the chain while the chain has two points $q'$, $q$ at its end and $\operatorname{cross}(q', q, r) \le 0$. Then add $r$
3. upper chain: take the points in the reverse order and continue the same chain with the same rule, but never remove a point of the lower chain
4. the last point of the chain is the first point again; drop it. The chain lists the corners counterclockwise
:::

In the lower chain a point $q$ leaves when $q'$, $q$, $r$ turn right or go straight. Then $q$ lies on or above the segment $q'r$, between $q'$ and $r$ from left to right. Every line through $q$ that is not vertical has $q'$ or $r$ on it or below it. So no such line has all the points read so far strictly above it, and $q$ is not a corner of the lower part. The points that stay make left turns only, and the chain is the lower boundary of the hull of the points read so far. @exr:cgeo-chain-proof asks for the details, and @fig:cgeo-hull shows one removal. The program examples/D11/hull follows the algorithm.

```go file=examples/D11/hull/hull.go region=chain
var h []Point
for _, a := range p {
    for len(h) >= 2 && Cross(h[len(h)-2], h[len(h)-1], a) <= 0 {
        h = h[:len(h)-1]
    }
    h = append(h, a)
}
lower := len(h) + 1
for i := len(p) - 2; i >= 0; i-- {
    a := p[i]
    for len(h) >= lower && Cross(h[len(h)-2], h[len(h)-1], a) <= 0 {
        h = h[:len(h)-1]
    }
    h = append(h, a)
}
```

Each point enters the chain at most twice, once in each part, and each removal undoes an entry. So the work after the sort is linear in $n$, and the sort takes $O(n \log n)$ steps. The tests of the program compare the corners with the triangle test of @prop:cgeo-corner on random sets in general position.

::: check chk:cgeo-hull
1. Let $S$ be the set of the points $(0, 0)$, $(4, 0)$, $(4, 4)$, $(0, 4)$, $(1, 2)$, $(3, 2)$. Which points are corners? For each other point, name a triangle of three points of $S$ that contains it.
2. Run the lower chain of @alg:cgeo-hull on $(0, 0)$, $(1, 2)$, $(2, 1)$, $(3, 3)$, $(4, 0)$. Which points does it remove, and when?
3. Five points are in general position. Can exactly three of them be corners? Exactly two?
4. Why does the proof of @ex:cgeo-empty-triangle need general position?
:::
