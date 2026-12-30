---
title: The polytope of a problem
---

Take four towns 1, 2, 3, 4 and the six roads between them. A perfect matching puts the towns into two pairs. There are three ways: $\{12, 34\}$, $\{13, 24\}$ and $\{14, 23\}$. Let the roads have these costs.

| road | 12 | 13 | 14 | 23 | 24 | 34 |
| --- | --- | --- | --- | --- | --- | --- |
| cost | 3 | 2 | 5 | 1 | 2 | 4 |

The three matchings cost 7, 4 and 6, so the second one is best. To use linear programming for such a question we turn each matching into a point.

## Sets as points

::: definition def:pldy-incidence-vector (Incidence vector)
Let $E$ be a finite set and $F \subseteq E$. The **incidence vector** of $F$ is the vector $\chi^F \in \mathbb{R}^E$ with $\chi^F_e = 1$ for $e \in F$ and $\chi^F_e = 0$ for $e \in E \setminus F$. For $x \in \mathbb{R}^E$ we write $x(F) = \sum_{e \in F} x_e$.
:::

::: lean def:pldy-incidence-vector
:::

The coordinates of $\mathbb{R}^E$ have the elements of $E$ as names. In the example $E$ is the set of six roads, and the three matchings are
$$ (1, 0, 0, 0, 0, 1), \qquad (0, 1, 0, 0, 1, 0), \qquad (0, 0, 1, 1, 0, 0) $$
in the order $12, 13, 14, 23, 24, 34$. We write costs, multipliers and other coefficient vectors as rows and points as columns. So $cx = \sum_e c_e x_e$ is a number, and
$$ c \chi^F = c(F) = \sum_{e \in F} c_e $$
is the cost of $F$. *The cost of a set is a linear function of its incidence vector.* This is the reason for all that follows.

::: definition def:pldy-polytope-of-problem (Polytope of a problem)
Let $\mathcal{F}$ be a family of subsets of a finite set $E$, the feasible sets of an instance of a problem (@def:gopt-problem). The *polytope of the problem* is
$$ P_{\mathcal{F}} = \operatorname{conv} \{ \chi^F : F \in \mathcal{F} \} \subseteq \mathbb{R}^E . $$
It is empty if $\mathcal{F}$ is empty.
:::

::: lean def:pldy-polytope-of-problem
:::

This is a [[polytope|polytope]] as in C4, since $\mathcal{F}$ is a finite family. The next statement says that it is the right object for a problem with a linear cost.

::: proposition prop:pldy-linear-over-hull (A linear function over a hull)
1. Let $S \subseteq \mathbb{R}^n$ be finite and not empty, and let $c$ be a row vector. Then $\min \{cx : x \in \operatorname{conv} S\}$ exists, and it is equal to $\min \{cs : s \in S\}$. The points of $\operatorname{conv} S$ with the smallest value form the hull of the points of $S$ with this value. The same holds for the maximum.
2. Let $\mathcal{F}$ be a family of subsets of a finite set $E$. The corners of $P_{\mathcal{F}}$ are the incidence vectors $\chi^F$ with $F \in \mathcal{F}$, and each of them is a corner.
:::

::: proof
1. Let $\mu = \min \{cs : s \in S\}$. This is a minimum of finitely many numbers. A point $x \in \operatorname{conv} S$ is a convex combination $x = \sum_{s \in S} \lambda_s s$, with $\lambda_s \ge 0$ and $\sum_s \lambda_s = 1$. So
$$ cx - \mu = \sum_{s \in S} \lambda_s (cs - \mu) \ge 0 , $$
because each term is a product of two numbers that are at least 0. The value $\mu$ is attained at a point of $S$. The sum is 0 exactly when $\lambda_s = 0$ for each $s$ with $cs > \mu$. Then $x$ is in the hull of the points with $cs = \mu$. Conversely, $cx = \mu$ for each $x$ in this hull. For the maximum, take $-c$.
2. First let $F \in \mathcal{F}$, and let $\chi^F$ be the midpoint of two points $p, q \in P_{\mathcal{F}}$. All points of $P_{\mathcal{F}}$ have coordinates from 0 to 1. A mean of two such numbers is 0 only if both are 0, and it is 1 only if both are 1. So $p = q = \chi^F$, and $\chi^F$ is a corner. Now let $x$ be a corner, and write $x = \sum_F \lambda_F \chi^F$ as a convex combination. Take a set $G$ with $\lambda_G > 0$. If $\lambda_G = 1$, then $x = \chi^G$. If $\lambda_G < 1$, then $x = \lambda_G \chi^G + (1 - \lambda_G) r$ with $r = \sum_{F \ne G} \frac{\lambda_F}{1 - \lambda_G} \chi^F \in P_{\mathcal{F}}$. Since $x$ is a corner, $\chi^G = r = x$.
:::

::: lean prop:pldy-linear-over-hull
:::

@fig:pldy-hull shows the example. Two of the incidence vectors differ in four coordinates by 1, so their distance is $\sqrt{4} = 2$. The polytope lies in a space with six dimensions, but it is a flat triangle.

::: figure fig:pldy-hull {fig=c7-pldy-hull width=0.9}
The three perfect matchings of the complete graph with four vertices, as the corners of a triangle with side 2 in $\mathbb{R}^6$. The dashed lines join points with the same cost. The cost 7 is at the left corner, and the cost falls in the direction of the arrow until the last line touches the triangle at the matching $\{13, 24\}$, with the cost 4.
:::

## The right system of inequalities

We now look for the smallest value of $cx$ over a polytope. A linear program does this if we know a system of inequalities for the polytope. By @prop:cvxs-minkowski-weyl-bounded there is one with finitely many rows, but how do we find it for a whole family of problems? There is an easy half and a hard half. Write down linear conditions that each feasible set satisfies, and let $Q$ be the set of all $x$ with these conditions. Then $Q$ contains each $\chi^F$, and since $Q$ is convex, $P_{\mathcal{F}} \subseteq Q$. So the smallest value of $cx$ over $Q$ is the value of a relaxation (@def:gopt-relaxation). The hard half is $Q \subseteq P_{\mathcal{F}}$, "no inequality is missing". For the polyhedra of this volume we use the corners.

::: corollary cor:pldy-right-system (When a system is right)
Let $Q = \{x \in \mathbb{R}^E : Ax \le b\}$ be bounded, and let the corners of $Q$ be exactly the vectors $\chi^F$ with $F \in \mathcal{F}$. Then $Q = P_{\mathcal{F}}$. If each corner of $Q$ is an integer point, $Q \subseteq [0, 1]^E$, and the integer points of $Q$ are the vectors $\chi^F$ with $F \in \mathcal{F}$, then also $Q = P_{\mathcal{F}}$.
:::

::: proof
A bounded polyhedron is the hull of its corners by @prop:cvxs-minkowski-weyl-bounded. This gives the first claim. In the second case each corner of $Q$ is an integer point of $Q$, so it is some $\chi^F$, and $Q \subseteq P_{\mathcal{F}}$. The other inclusion holds since $Q$ is convex and contains each $\chi^F$.
:::

::: lean cor:pldy-right-system
:::

::: example ex:pldy-k4 (Perfect matchings of four towns)
A perfect matching has exactly one edge at each vertex $v$. Let $\delta(v)$ be the set of the edges at $v$. So the incidence vectors satisfy
$$ x(\delta(v)) = 1 \quad (v = 1, 2, 3, 4), \qquad x \ge 0 . $$
Is this system right? The equations are
$$ \begin{aligned} x_{12} + x_{13} + x_{14} &= 1, & \quad x_{12} + x_{23} + x_{24} &= 1, \\ x_{13} + x_{23} + x_{34} &= 1, & \quad x_{14} + x_{24} + x_{34} &= 1 . \end{aligned} $$
Add the first two and subtract the last two. This gives $2x_{12} - 2x_{34} = 0$, so $x_{12} = x_{34}$. In the same way $x_{13} = x_{24}$ and $x_{14} = x_{23}$. So a solution has only three free numbers $\alpha = x_{12}$, $\beta = x_{13}$ and $\gamma = x_{14}$, all at least 0, with the sum 1. Then
$$ x = \alpha\, \chi^{\{12, 34\}} + \beta\, \chi^{\{13, 24\}} + \gamma\, \chi^{\{14, 23\}} $$
is a convex combination of the three matchings. The system is right.
:::

The same system is wrong for the complete graph with 6 vertices. Take two triangles without a common vertex, and let $x_e = 1/2$ on their six edges and $x_e = 0$ on the other nine edges. Then each vertex has the sum 1. But a perfect matching with 6 vertices has an odd number of edges between the two triangles, so at least one. Hence $x(D) \ge 1$ holds for the set $D$ of the nine edges between them, and our point has $x(D) = 0$. Chapter 6 finds the inequalities that are missing.

::: check chk:pldy-polytope
1. Let $E = \{1, 2, 3\}$, and let $\mathcal{F}$ be the family of the sets with exactly two elements. Write the three incidence vectors, and find a system of equations and inequalities for the polytope.
2. Which costs of the roads make all three matchings of the four towns optimal at the same time? Give one example with different costs.
3. The family $\mathcal{F}$ is not empty and $c(F) \ge 5$ for each $F \in \mathcal{F}$. Why is $cx \ge 5$ for each $x \in P_{\mathcal{F}}$?
:::
