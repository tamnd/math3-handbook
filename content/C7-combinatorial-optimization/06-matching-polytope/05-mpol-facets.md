---
title: No inequality is superfluous
---

Six players may now form any pairs, so the graph is $K_6$. There are $5 \cdot 3 \cdot 1 = 15$ perfect matchings. How many of them avoid the pair 12? The pair 12 is in three of them, one for each way to pair the other four players. So 12 matchings avoid it. How many have exactly one edge between $\{1, 2, 3\}$ and $\{4, 5, 6\}$? Choose this edge in $3 \cdot 3 = 9$ ways; the other two edges are then fixed. The six other matchings have three such edges.

So the inequality $x_{12} \ge 0$ is tight at 12 corners of $\operatorname{PM}(K_6)$, and the odd cut inequality of $\{1, 2, 3\}$ is tight at 9 corners. Are these faces large enough to be facets? We need the dimension of the polytope first.

::: proposition prop:mpol-dimension (Dimension) {lean="none: Mathlib has no polytopes of matchings"}
Let $n \ge 4$ be even. Then
$$ \dim \operatorname{PM}(K_n) = \binom n2 - n . $$
:::

::: proof
Put $x_e = \frac{1}{n-1}$ on each edge. Each vertex has the sum 1, and $x_e > 0$. A cut with $3 \le \lvert U \rvert \le n - 3$ has at least $3(n-3)$ edges. Such a set exists only for $n \ge 6$, and then $3(n - 3) > n - 1$. So $x$ is in $\operatorname{PM}(K_n)$ by @thm:mpol-edmonds, and all these inequalities are strict at $x$. The only constraints that are tight at all points are the equations of the vertices.

They are independent. Let $\sum_v \alpha_v x(\delta(v)) = 0$ for all $x \in \mathbb{R}^E$. The coefficient of the edge $uv$ is $\alpha_u + \alpha_v = 0$. For three vertices $u, v, w$ we get $\alpha_u = -\alpha_v = \alpha_w = -\alpha_u$, so all numbers are 0. The rank is $n$, and @lem:pldy-dimension gives the claim.
:::

For $K_4$ the dimension is $6 - 4 = 2$, the triangle of @ex:mpol-k4. For $K_6$ it is $15 - 6 = 9$.

## The facets of the complete graph

::: theorem thm:mpol-facets (Facets of the perfect matching polytope) {lean="none: Mathlib has no polytopes of matchings"}
Let $n \ge 6$ be even. The facets of $\operatorname{PM}(K_n)$ are the faces

1. $x_e = 0$, one for each edge $e$;
2. $x(\delta(U)) = 1$, one for each pair $\{U, V \setminus U\}$ of odd sets with at least three vertices each.

All these facets are different. Their number is $\binom n2 + 2^{n-2} - n$.
:::

::: proof
By @thm:mpol-edmonds the equations and the inequalities of the two lists describe $\operatorname{PM}(K_n)$. So each facet is given by one of these inequalities (@thm:pldy-facets, used in coordinates of the affine hull). We must show that each of them gives a facet and that no two give the same one.

Let $r$ be one of the inequalities and $F$ its face. We prove two claims.

*Claim 1: the $n$ equations and the equation of $r$ are independent.* Let a combination with the coefficients $\alpha_v$ of the vertices and $\beta$ of $r$ be 0. If $r$ is $x_{ab} \ge 0$, look at the edges other than $ab$. There are at least three vertices besides $a$ and $b$, and as before all $\alpha_v$ of these are 0. Then $\alpha_a = \alpha_b = 0$ too, by an edge to a third vertex, and $\beta = 0$. If $r$ belongs to the cut of $U$, look at the edges inside $U$. As $\lvert U \rvert \ge 3$, all $\alpha_v$ with $v \in U$ are 0. The same holds for $V \setminus U$, and so $\beta = 0$.

*Claim 2: for each other inequality $s$ of the lists, some perfect matching lies on $F$ and satisfies $s$ strictly.* Then the average of all perfect matchings on $F$ satisfies all other inequalities strictly. So on $F$ only the equations and $r$ are always tight. By Claim 1 and @lem:pldy-dimension the dimension of $F$ is $\binom n2 - n - 1$, and $F$ is a facet. It also follows that $s$ has another face than $r$.

Let first $r$ be $x_{ab} \ge 0$. We need perfect matchings without $ab$.

- *$s$ is $x_f \ge 0$.* We want $f$ in the matching. If $f$ has an end $a$ or $b$, each perfect matching with $f$ will do. If not, at least two vertices besides $a$, $b$ and the ends of $f$ are left. Join $a$ to one of them, and choose the rest freely.
- *$s$ is the cut of $W$.* We want three edges in $\delta(W)$. Exchange $W$ with its complement if necessary, so that $a \in W$. Join $a$ to a vertex outside $W$ that is not $b$, and choose two more edges in $\delta(W)$, so that the three are disjoint. An even number of vertices is left on each side. Pair them within the sides.

Now let $r$ be the cut of $U$. We need perfect matchings with exactly one edge in $\delta(U)$.

- *$s$ is $x_f \ge 0$.* If $f \in \delta(U)$, take $f$ and pair the rest within the sides. If $f$ lies in one of the sides, this side has a third vertex. Join this one to the other side, take $f$, and pair the rest within the sides.
- *$s$ is the cut of $W$.* We want three edges in $\delta(W)$. The sets $U$ and $W$ divide $V$ into four parts. Let $a, b, c, d$ be the sizes of $U \cap W$, $U \setminus W$, $W \setminus U$ and the rest. Since $a + b$, $a + c$ and $c + d$ are odd, $a$ and $d$ have one parity and $b$ and $c$ have the other one. Replace $W$ by its complement if necessary, so that $a$ and $d$ are odd. As $W \ne U$, the numbers $b$ and $c$ are not both 0. Replace both sets by their complements if necessary, so that $b \ge 2$. We name an edge by the parts of its ends. If $a \ge 3$, take two edges $ab$ and one edge $ad$. If $a = 1$, then $c \ge 2$, because $\lvert W \rvert = a + c \ge 3$. Take one edge of each kind $ab$, $bc$, $cd$. In both cases the three edges are in $\delta(W)$, and exactly one of them is in $\delta(U)$. An even number of vertices is left in each part. Pair them within the parts.

*The count.* There are $2^{n-1}$ odd sets, so $2^{n-2}$ pairs of an odd set and its complement. The $n$ pairs with a single vertex are the equations.
:::

::: example ex:mpol-k6 (Six vertices)
For $n = 6$ the theorem gives $15 + 10 = 25$ facets. The program of @sec:mpol-computing makes the list of the 15 perfect matchings and computes the dimension of the face of each inequality. Each of the 15 edges gives a face with 12 corners and the dimension 8. Each of the 10 splits into $3 + 3$ gives a face with 9 corners and the dimension 8. @fig:mpol-k6 shows one of each kind. The number of facets grows fast: it is 84 for $n = 8$ and 291 for $n = 10$. For $n = 20$ it is 262314.
:::

::: figure fig:mpol-k6 {fig=c7-mpol-k6 width=0.95}
The two kinds of facets of $K_6$. Left: a matching without the dotted edge, one of the 12 on the facet of this edge. Middle: a matching with exactly one edge across the dashed line, one of the 9 on the facet of this cut. Right: a matching with three edges across the line. It is not on this facet.
:::

What happens for $n = 4$? There is no cut of the second kind. On the triangle $\operatorname{PM}(K_4)$ we have $x_{12} = x_{34}$, so the edges 12 and 34 give the same facet. There are three facets and not six.

## The matching polytope of a graph

For a graph that is not complete, some of the inequalities are superfluous. In a triangle the inequality $x_1 + x_2 \le 1$ follows from $x_1 + x_2 + x_3 \le 1$ and $x_3 \ge 0$. For the matching polytope there is an exact answer. It has the full dimension $\lvert E \rvert$, since it contains 0 and all unit vectors. So each facet belongs to one inequality, up to a factor.

::: theorem thm:mpol-general-facets (Pulleyblank and Edmonds) {lean="none: Mathlib has no polytopes of matchings"}
Let $G$ be a graph without loops and parallel edges. The facets of $\operatorname{M}(G)$ are defined by

1. $x_e \ge 0$, for each edge $e$;
2. $x(\delta(v)) \le 1$, for each vertex $v$ with at least three neighbors, or with exactly two neighbors that are not adjacent, and $x_e \le 1$ for each edge $e$ that is a component of $G$;
3. $x(E[U]) \le \frac12 (\lvert U \rvert - 1)$, for each set $U$ with $\lvert U \rvert \ge 3$ for which $G[U]$ is [[factor-critical-graph|factor-critical]] (@def:gmat-factor-critical) and stays connected when any one vertex is deleted.
:::

The result is from [@pulleyblankedmonds1974]. The sets of the third kind are natural: a blossom inequality can be tight on many matchings only if $U$ minus any vertex can be paired within $U$. If one vertex $p$ joins two parts of $U$, the inequality is the sum of the inequalities of the two parts. In @exr:mpol-general-facets you prove the theorem in steps. We use it nowhere else.

::: pitfall pit:mpol-count (Many facets are no proof of a hard problem)
$\operatorname{PM}(K_{60})$ has more than $10^{17}$ facets, too many to write them into a linear program. This does not make the problem hard. Chapter 5 solves it without the list, and Section 6.7 finds a violated inequality without it.
:::

::: check chk:mpol-facets
1. How many perfect matchings of $K_8$ are on the facet $x_{12} = 0$?
2. In the proof the vertices of $K_6$ are divided by $U = \{1, 2, 3\}$ and $W = \{1, 4, 5\}$. Find the parts and a perfect matching with one edge in $\delta(U)$ and three in $\delta(W)$.
3. Which facets has the matching polytope of a path with the edges 12 and 23?
4. Why is $\operatorname{PM}(K_2)$ an exception to @prop:mpol-dimension?
:::
