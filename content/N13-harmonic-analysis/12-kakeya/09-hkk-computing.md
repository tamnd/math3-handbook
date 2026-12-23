---
title: Computing
---

The union of $2^k$ triangles has a boundary with many corners. But its area has a simple formula. If we go around a region with the region on the left, $\frac12 \oint (x \, dy - y \, dx)$ is the area. The boundary of the union consists of the parts of the sides that are not inside another triangle, and each side meets a convex set in one interval.

::: algorithm alg:hkk-union-area (Area of a union of triangles)
Input: triangles with their vertices in counterclockwise order.

1. For each side from $q$ to $q'$ and each other triangle, find the interval of the $t \in [0, 1]$ for which $q + t(q' - q)$ is in this triangle. If two triangles have parts of sides on one line in the same direction, only the first triangle keeps the common part.
2. Sort the intervals of the side by their left ends, and go through them. This gives the parts of $[0, 1]$ that no interval covers.
3. For each free part, with the end points $a$ and $b$ in the plane, add $\frac12 (a_1 b_2 - a_2 b_1)$ to the area.
:::

```go file=examples/N13/kakeya/kakeya.go region=union
cuts = cuts[:0]
for j, other := range ts {
    if lo, hi := covered(p, d, other, j < i); j != i && lo < hi {
        cuts = append(cuts, [2]float64{lo, hi})
    }
}
sort.Slice(cuts, func(a, b int) bool { return cuts[a][0] < cuts[b][0] })
end := 0.0
for _, c := range append(cuts, [2]float64{1, 1}) {
    if c[0] > end { // the part from end to c[0] is on the boundary
        area += cross(along(p, d, end), along(p, d, c[0])) / 2
    }
    end = math.Max(end, c[1])
}
```

::: example ex:hkk-union (Two triangles by hand)
Let $T_1$ have the vertices $(0, 0)$, $(2, 0)$, $(0, 2)$, and let $T_2$ be $T_1$ moved to the left by $1$. The common part has the vertices $(0, 0)$, $(1, 0)$, $(0, 1)$, so the area of the union is $2 + 2 - \frac12 = \frac72$. Now follow the algorithm.

The sides on the line $y = 0$ add $0$, because $a_1 b_2 - a_2 b_1 = 0$ for points on a line through $0$. The same is true for the side of $T_1$ on the line $x = 0$. The side of $T_1$ from $(2, 0)$ to $(0, 2)$ does not meet $T_2$, and it adds $\frac12 (2 \cdot 2 - 0) = 2$. The side of $T_2$ from $(1, 0)$ to $(-1, 2)$ is in $T_1$ for $t \in [0, \frac12]$. Its free part goes from $(0, 1)$ to $(-1, 2)$ and adds $\frac12 (0 \cdot 2 - 1 \cdot (-1)) = \frac12$. The side of $T_2$ from $(-1, 2)$ to $(-1, 0)$ is free and adds $\frac12 (0 + 2) = 1$. The sum is $2 + \frac12 + 1 = \frac72$.
:::

The result is exact up to rounding errors. For $N$ triangles the cost is $O(N^2 \log N)$, and $k = 10$ with $1024$ triangles takes a few seconds. The tree itself is a short loop over the steps of @thm:hkk-perron.

::: algorithm alg:hkk-tree (The tree of Perron)
Input: a triangle and ratios $\alpha_1, \dots, \alpha_k$ in $[\frac12, 1)$. Lengths are multiples of the base.

1. Cut the base into $2^k$ parts. Each thin triangle is a group with a heart of base $\beta = 2^{-k}$. All translations are $0$.
2. For $i = 1, \dots, k$: join the groups in pairs. Translate each triangle of the right group so that the base of its heart begins at the distance $\beta - 2(1 - \alpha_i)\beta$ to the right of the start of the left heart. Then replace $\beta$ by $2\alpha_i\beta$.
3. Return the thin triangles with their translations.
:::

@fig:hkk-area compares the areas with the bounds. For equal ratios $\alpha_k$ the area is a little below the bound of the proof, because some ears overlap. The ratios $\alpha_i = \frac{k + 2 - i}{k + 3 - i}$ of @exr:hkk-best-ratio lower the height of the heart by the same length $\frac{1}{k+2}$ in each step. For them the computed area is $\frac{2}{k+2} |T|$ up to rounding errors, so here the ears do not overlap. The number $\frac{2}{k+2}$ is the least value of the bound, but not of the area. Other ratios give a slightly smaller area, because some ears overlap. For $k = 3$ and the ratios $\frac23$, $\frac78$, $\frac23$ it is $\frac{1553}{3888} |T| = 0.3994 \, |T|$, which is less than $\frac25 |T|$ (@exr:hkk-search).

::: figure fig:hkk-area {fig=n13-hkk-area width=0.85}
The area of the tree in multiples of $|T|$ for $2 \le k \le 10$. The circles are the bound @eq:hkk-perron with $\alpha = \alpha_k$, and the dark points are the computed area for this ratio. The light points are the computed area with the ratios of @exr:hkk-best-ratio. They are on the curve $\frac{2}{k+2}$ (dashed).
:::

::: check chk:hkk-computing
1. Why does a side of a triangle that lies inside another triangle add nothing to the area?
2. How many sides does the tree with $k = 10$ have, and how many intervals does step 1 compute at most?
:::
