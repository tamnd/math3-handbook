---
title: Polyhedra and their extreme points
---

The diet region of @fig:cvxs-opening is cut out by five inequalities, and the cheapest diet is at one of its four corners. This section studies such sets in $\mathbb{R}^n$ and proves that the corners can be found from the inequalities, with no list of points given.

::: definition def:cvxs-polyhedron (Polyhedron and polytope)
A **polyhedron** is a set $P = \{ x \in \mathbb{R}^n : Ax \le b \}$, for an $m \times n$ matrix $A$ and $b \in \mathbb{R}^m$, the intersection of finitely many closed half-spaces. A **polytope** is the convex hull of finitely many points.
:::

A polyhedron is closed and convex. It can be empty, and it can be unbounded, like the diet region. A polytope is compact by @prop:cvxs-hull-compact. The cube $[0, 1]^3$ is both: it is cut out by the six inequalities $0 \le x_i \le 1$, and it is the hull of its eight corners. The theorem of Minkowski and Weyl at the end of the section says that this is always so for bounded sets. In the plane, a bounded polyhedron with a nonempty interior is a convex polygon. We write the rows of $A$ as $a_1^{\mathsf T}, \dots, a_m^{\mathsf T}$, so that $P = \{ x : a_i^{\mathsf T} x \le b_i , \ i = 1, \dots, m \}$.

## Extreme points

::: definition def:cvxs-extreme-point (Extreme point)
Let $C$ be convex. A point $x \in C$ is an **extreme point** of $C$ when it is not an inner point of a segment in $C$: if $x = (1 - t) y + t z$ with $y, z \in C$ and $0 < t < 1$, then $y = z = x$. We write $\operatorname{ext} C$ for the set of extreme points.
:::

The extreme points of a polygon are its corners, and the extreme points of a disc are the points of its circle. A half-plane, a line and an open disc have no extreme points. The extreme points of a polyhedron are also called its vertices. To find them, call the constraint $i$ active at $x \in P$ when $a_i^{\mathsf T} x = b_i$, and let $I(x)$ be the set of active constraints.

::: proposition prop:cvxs-extreme-active (Extreme points of a polyhedron)
Let $P = \{ x \in \mathbb{R}^n : Ax \le b \}$ and $x \in P$. Then $x$ is an extreme point of $P$ if and only if among the rows $a_i$ with $i \in I(x)$ there are $n$ linearly independent ones. In particular $P$ has at most $\binom{m}{n}$ extreme points.
:::

::: proof
Let the active rows contain $n$ linearly independent ones, and let $x = (1 - t) y + t z$ with $y, z \in P$ and $0 < t < 1$. For $i \in I(x)$,
$$ b_i = a_i^{\mathsf T} x = (1 - t) \, a_i^{\mathsf T} y + t \, a_i^{\mathsf T} z , $$
and both $a_i^{\mathsf T} y$ and $a_i^{\mathsf T} z$ are at most $b_i$. So both are equal to $b_i$. Then $x$, $y$ and $z$ solve the same system $a_i^{\mathsf T} w = b_i$, $i \in I(x)$, whose matrix has rank $n$. This system has only one solution, so $y = z = x$.

Conversely, let the active rows span a subspace of dimension less than $n$. Then there is $d \ne 0$ with $a_i^{\mathsf T} d = 0$ for all $i \in I(x)$. For $i \notin I(x)$ the slack $b_i - a_i^{\mathsf T} x$ is positive, so there is $\varepsilon > 0$ with $\varepsilon \, |a_i^{\mathsf T} d| \le b_i - a_i^{\mathsf T} x$ for all these $i$. Then $x + \varepsilon d$ and $x - \varepsilon d$ are in $P$, and $x$ is their midpoint, so $x$ is not extreme.

For the bound: an extreme point is the only solution of the $n$ equations of $n$ linearly independent active rows. So each extreme point is fixed by a set of $n$ rows, and there are $\binom{m}{n}$ such sets.
:::

So the extreme points of a polyhedron can be found by enumeration. For each set of $n$ rows, solve the $n$ equations. If the rows are linearly independent and the solution satisfies all $m$ inequalities, it is a vertex.

::: algorithm alg:cvxs-vertices (The vertices of a polyhedron by enumeration of active sets)
1. $V \leftarrow$ the empty list
2. for each set $J$ of $n$ rows of $A$:
3. | if the rows $a_i$, $i \in J$, are linearly independent:
4. | | solve $a_i^{\mathsf T} x = b_i$ for $i \in J$
5. | | if $Ax \le b$ and $x \notin V$: append $x$ to $V$
6. return $V$
:::

The function `Vertices` of the package `convex` runs the algorithm on integer data in exact rational arithmetic, with Gauss-Jordan elimination for each system. The work is $\binom{m}{n}$ small solves, so the method suits small polyhedra only. Chapter 5 walks from vertex to vertex instead, and visits only a few of them. For the diet region, $m = 5$ and $n = 2$, the test `TestVerticesDiet` finds the four vertices $(0, 4)$, $(1, 2)$, $(\frac32, \frac32)$ and $(6, 0)$ among the $\binom52 = 10$ pairs of rows. For the cube $[-1, 1]^3$ the test `TestVerticesCube` finds 8 vertices among the $\binom63 = 20$ triples, each with 3 active constraints.

```go file=examples/C4/convex/convex.go region=vertices
idx := make([]int, n)
var choose func(start, depth int)
choose = func(start, depth int) {
    if depth == n {
        x := solveRows(A, b, idx) // the point where the n chosen constraints are active
        if x == nil || !feasible(A, b, x) {
            return // the rows are dependent, or the point is outside the polyhedron
        }
        if k := key(x); !seen[k] {
            seen[k] = true
            out = append(out, x)
        }
        return
    }
    for i := start; i < m; i++ {
        idx[depth] = i
        choose(i+1, depth+1)
    }
}
choose(0, 0)
```

A polyhedron can have no extreme point at all. A half-plane is an example, and the reason is that it contains a line. That is the only obstacle.

::: proposition prop:cvxs-pointed (Polyhedra without lines have extreme points)
Let $P = \{ x : Ax \le b \}$ be nonempty, and assume that $P$ contains no line $\{ x + t d : t \in \mathbb{R} \}$ with $d \ne 0$. Then $P$ has an extreme point.
:::

::: proof
Choose $x \in P$ for which the active rows span a subspace of the largest dimension $r$. Suppose that $r < n$, and choose $d \ne 0$ with $a_i^{\mathsf T} d = 0$ for all $i \in I(x)$. If also $a_i^{\mathsf T} d = 0$ for all other $i$, then every point $x + td$ satisfies $Ax \le b$, and $P$ contains a line. So some $i \notin I(x)$ has $a_i^{\mathsf T} d \ne 0$. Replace $d$ by $-d$ if needed, so that $a_i^{\mathsf T} d > 0$ for some such $i$, and let $t > 0$ be the largest number with $x + td \in P$. It is the smallest of the numbers $(b_i - a_i^{\mathsf T} x)/(a_i^{\mathsf T} d)$ over the $i$ with $a_i^{\mathsf T} d > 0$. At $x + td$ the constraints of $I(x)$ are still active, since $a_i^{\mathsf T} d = 0$ for them, and one more constraint $k$ is active. Its row $a_k$ is not in the span of the rows of $I(x)$, because $a_k^{\mathsf T} d > 0$ while those rows are orthogonal to $d$. So the active rows at $x + td$ span a subspace of dimension $r + 1$, against the choice of $x$. Hence $r = n$, and $x$ is extreme by @prop:cvxs-extreme-active.
:::

If the columns of $A$ are linearly independent, then $Ad = 0$ only for $d = 0$, so $P$ contains no line. This holds for every polyhedron with the constraints $x \ge 0$, as in the standard form of a linear program. So a linear program in standard form whose feasible set is not empty has a vertex.

## Minkowski's theorem

A compact convex set is the convex hull of its extreme points. The plan of the proof has two steps.

1. A point on the boundary lies on a supporting hyperplane $H$, by @thm:cvxs-supporting. The set $K \cap H$ has a smaller dimension, and its extreme points are extreme points of $K$. Induction on the dimension does the rest.
2. A point inside lies on a segment between two boundary points.

::: theorem thm:cvxs-minkowski (Minkowski's theorem)
Every compact convex set $K \subseteq \mathbb{R}^n$ is the convex hull of its extreme points.
:::

::: proof
Since $K$ is convex, $\operatorname{conv}(\operatorname{ext} K) \subseteq K$. We prove the other inclusion by induction on the dimension $d$ of $K$, the dimension of $\operatorname{aff} K$. If $K$ is empty or a point, there is nothing to prove. Let $d \ge 1$, and let $x \in K$.

First let $x$ be a point of $K$ that is not in the relative interior. Inside the affine set $\operatorname{aff} K$, which is a copy of $\mathbb{R}^d$, the point $x$ is not an interior point of $K$. By @thm:cvxs-supporting, used inside $\operatorname{aff} K$, there is a vector $a$, parallel to $\operatorname{aff} K$ and not 0, with $\langle a, z \rangle \le \langle a, x \rangle$ for all $z \in K$. Let $H = \{ z : \langle a, z \rangle = \langle a, x \rangle \}$. The set $F = K \cap H$ is compact and convex, it contains $x$, and its affine hull lies in $H \cap \operatorname{aff} K$, which has dimension $d - 1$. By induction, $x \in \operatorname{conv}(\operatorname{ext} F)$. Each extreme point $w$ of $F$ is an extreme point of $K$: let $w = (1 - t) y + t z$ with $y, z \in K$ and $0 < t < 1$. Then $\langle a, y \rangle$ and $\langle a, z \rangle$ are at most $\langle a, x \rangle$, and their weighted mean is $\langle a, w \rangle = \langle a, x \rangle$, so both are equal to it. So $y, z \in F$, and $y = z = w$ because $w$ is extreme in $F$. Hence $x \in \operatorname{conv}(\operatorname{ext} K)$.

Now let $x \in \operatorname{ri} K$. Choose a line through $x$ inside $\operatorname{aff} K$. Since $K$ is compact and convex, the line meets $K$ in a segment $[y, z]$ that contains $x$. The end points $y$ and $z$ are not in the relative interior, since points of the line beyond them are not in $K$. By the first case $y, z \in \operatorname{conv}(\operatorname{ext} K)$, and so is $x$.
:::

The theorem carries the name of H. Minkowski, whose geometry of numbers made convex bodies a subject of their own [@minkowski1896]. For the disc it says that each point of the disc is a convex combination of points of the circle. Compactness is needed: a closed half-plane has no extreme points, and an open disc has none either. Together with @thm:cvxs-caratheodory the theorem says that each point of a compact convex set in $\mathbb{R}^n$ is a convex combination of at most $n + 1$ extreme points.

::: proposition prop:cvxs-minkowski-weyl-bounded (Minkowski and Weyl for bounded sets)
A bounded polyhedron is a polytope, and a polytope is a bounded polyhedron.
:::

::: proof
Let $P$ be a bounded polyhedron. It is closed and bounded, so it is compact, and by @thm:cvxs-minkowski it is the hull of its extreme points. By @prop:cvxs-extreme-active there are finitely many of them. So $P$ is a polytope.

Conversely, let $Q = \operatorname{conv} \{ v_1, \dots, v_N \}$, and let $V$ be the $n \times N$ matrix with the columns $v_j$. Call $(a, \beta) \in \mathbb{R}^n \times \mathbb{R}$ valid when $\langle a, v_j \rangle \le \beta$ for all $j$. Then $\langle a, x \rangle \le \beta$ holds on all of $Q$, since it holds for convex combinations of the $v_j$. A point $x$ is in $Q$ exactly when $V \lambda = x$, $\mathbf{1}^{\mathsf T} \lambda = 1$ has a solution $\lambda \ge 0$. If $x \notin Q$, @thm:cvxs-farkas gives $(y, \eta)$ with $V^{\mathsf T} y + \eta \mathbf{1} \ge 0$ and $\langle y, x \rangle + \eta < 0$. With $a = -y$ and $\beta = \eta$ this says that $(a, \beta)$ is valid and $\langle a, x \rangle > \beta$. Here $a \ne 0$, since a valid pair $(0, \beta)$ has $\beta \ge 0$. So $Q$ is the set of points that satisfy all valid inequalities.

It remains to choose finitely many of them. Let $R = \max_j \lVert v_j \rVert_1$, and let $\Lambda$ be the set of valid $(a, \beta)$ with $-1 \le a_i \le 1$ for each $i$ and $\beta \le R$. It is a polyhedron in $\mathbb{R}^{n+1}$, and it is bounded, since $\beta \ge \langle a, v_1 \rangle \ge -R$. Each valid $(a, \beta)$ with $a \ne 0$ can be scaled so that $\max_i |a_i| = 1$, and then $\beta$ can be lowered to $\max_j \langle a, v_j \rangle \le R$. Neither step changes the property that a point $x$ violates it, in the sense that $\langle a, x \rangle > \beta$ stays true after the steps. So $Q$ is the set of points that satisfy the inequalities of $\Lambda$. By the first part $\Lambda$ is a polytope, the hull of finitely many points $(a^1, \beta^1), \dots, (a^M, \beta^M)$. If $x$ satisfies $\langle a^l, x \rangle \le \beta^l$ for $l = 1, \dots, M$, and $(a, \beta) = \sum_l \mu_l (a^l, \beta^l)$ is in $\Lambda$, then $\langle a, x \rangle - \beta = \sum_l \mu_l (\langle a^l, x \rangle - \beta^l) \le 0$. So $Q = \{ x : \langle a^l, x \rangle \le \beta^l , \ l = 1, \dots, M \}$, a polyhedron, and it is bounded.
:::

The first half of the statement goes back to Minkowski, and the second half to H. Weyl [@weyl1935]. For unbounded sets the statement becomes: a polyhedron is the sum of a polytope and a finitely generated cone. Chapter 5 uses the bounded case and the vertices of @prop:cvxs-extreme-active.

## Three polytopes

The theorem gives each polytope two descriptions: by its vertices and by its facets, the faces of dimension $n - 1$, which correspond to the inequalities that cannot be left out. The numbers of the two kinds differ greatly.

1. The cube $[-1, 1]^n$ has the $2n$ facets $x_i = \pm 1$ and the $2^n$ vertices $(\pm 1, \dots, \pm 1)$. Each vertex has $n$ active constraints, one for each coordinate.
2. The cross-polytope $\{ x : \lVert x \rVert_1 \le 1 \} = \operatorname{conv} \{ \pm e_1, \dots, \pm e_n \}$ has the $2n$ vertices $\pm e_i$ and the $2^n$ facets $s_1 x_1 + \dots + s_n x_n \le 1$, one for each choice of signs $s_i = \pm 1$. For $n = 3$ it is the octahedron, with 6 vertices and 8 triangles.
3. The simplex $\operatorname{conv} \{ 0, e_1, \dots, e_n \} = \{ x : x \ge 0 , \ x_1 + \dots + x_n \le 1 \}$ has $n + 1$ vertices and $n + 1$ facets.

The cube and the cross-polytope are dual: the vertices of one correspond to the facets of the other. In $\mathbb{R}^3$, Euler's formula $V - E + F = 2$ relates the numbers of vertices, edges and facets: $8 - 12 + 6 = 2$ for the cube and $6 - 12 + 8 = 2$ for the octahedron. Cut the cube $[0, 1]^3$ by the plane $x + y + z = \frac52$, and keep the part with $x + y + z \le \frac52$. The corner $(1, 1, 1)$ goes, and a triangle with the corners $(1, 1, \frac12)$, $(1, \frac12, 1)$ and $(\frac12, 1, 1)$ comes in its place. So the cut cube has 7 facets and $7 + 3 = 10$ vertices. The test `TestVerticesCutCube` finds the 10 vertices among the $\binom73 = 35$ triples of rows. It also counts the vertices on each facet: 5 on each of the three facets $x_i = 1$, which lose a corner and gain two, 4 on each facet $x_i = 0$, and 3 on the triangle. Each edge lies on two facets, so $E = \frac12 (3 \cdot 5 + 3 \cdot 4 + 3) = 15$, and $10 - 15 + 7 = 2$. @fig:cvxs-polytope shows the cut cube with both of its descriptions.

::: figure fig:cvxs-polytope {fig=c4-cvxs-polytope width=0.95}
The unit cube cut by $x + y + z \le \frac52$, given by 7 inequalities. (a) Its 10 vertices, found by solving all 35 systems of three rows, and its 15 edges. The cut gives the vertices $(1, 1, \frac12)$, $(1, \frac12, 1)$ and $(\frac12, 1, 1)$. (b) Its 7 facets: three squares, three pentagons and the triangle of the cut. Here $V - E + F = 10 - 15 + 7 = 2$.
:::

::: check chk:cvxs-polyhedra
1. Which of the points $(0, 0)$, $(1, 0)$ and $(\frac12, \frac12)$ are extreme points of the triangle $x \ge 0$, $y \ge 0$, $x + y \le 1$? Count the active constraints at each.
2. Does the polyhedron $\{ (x, y) : x + y \le 1 , \ x - y \le 1 \}$ have an extreme point? Does $\{ (x, y) : x + y \le 1 \}$?
3. How many vertices and facets does the cube $[-1, 1]^4$ have, and how many does the cross-polytope in $\mathbb{R}^4$ have?
:::
