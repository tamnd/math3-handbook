---
title: The geometry of a linear program
---

The corners of the diet region are the points where two of the five lines $2x_1 + x_2 = 4$, $x_1 + x_2 = 3$, $x_1 + 3x_2 = 6$, $x_1 = 0$, $x_2 = 0$ meet and the other three constraints hold. In standard form a corner is found by setting $n - m$ of the variables to zero and solving for the other $m$. This section makes the link exact and proves that some corner is optimal.

## Basic solutions

We write $A_j$ for the column $j$ of $A$. For a list $B = (B(1), \dots, B(m))$ of $m$ distinct column indices, $A_B$ is the $m \times m$ matrix with the columns $A_{B(1)}, \dots, A_{B(m)}$, and $x_B = (x_{B(1)}, \dots, x_{B(m)})$. The other indices form the set $N$.

::: definition def:lpsx-basic-solution (Basis and basic solution)
A *basis* of $A$ is a list $B$ of $m$ column indices for which $A_B$ is invertible. Its **basic solution** is the point $x$ with
$$ x_B = A_B^{-1} b , \qquad x_j = 0 \ \text{for } j \in N . $$ {#eq:lpsx-basic}
The variables $x_j$ with $j$ in $B$ are basic, and the others are nonbasic.
:::

::: lean def:lpsx-basic-solution
:::

The basic solution satisfies $Ax = A_B x_B = b$, but it can have negative entries.

::: definition def:lpsx-basic-feasible (Basic feasible solution)
A basic solution with $x_B \ge 0$ is a **basic feasible solution**, and then $B$ is a feasible basis.
:::

::: lean def:lpsx-basic-feasible
:::

The diet problem @eq:lpsx-diet-standard has $\binom53 = 10$ lists of three columns. All ten give invertible matrices, and four of them give basic feasible solutions:

| basis | $(x_1, x_2)$ | the other basic variables | cost |
| --- | --- | --- | --- |
| $x_2, s_2, s_3$ | $(0, 4)$ | $s_2 = 1$, $s_3 = 6$ | $8$ |
| $x_1, x_2, s_3$ | $(1, 2)$ | $s_3 = 1$ | $7$ |
| $x_1, x_2, s_1$ | $(\frac32, \frac32)$ | $s_1 = \frac12$ | $\frac{15}2$ |
| $x_1, s_1, s_2$ | $(6, 0)$ | $s_1 = 8$, $s_2 = 3$ | $18$ |

These are the four corners of @fig:lpsx-opening. The other six bases give points outside the region. For example $x_1, x_2, s_2$ gives $(\frac65, \frac85)$ with $s_2 = -\frac15$: the first and third demands are met exactly there, and the second is missed by $\frac15$.

::: proposition prop:lpsx-bfs-extreme (Basic feasible solutions are the extreme points) {lean="none: Mathlib has no link between basic feasible solutions and extreme points, and the proof needs long linear algebra"}
Let $x \in P$, and let $S = \{ j : x_j > 0 \}$ be its support. The following are equivalent.

1. $x$ is a basic feasible solution for some basis.
2. The columns $A_j$ with $j \in S$ are linearly independent.
3. $x$ is an extreme point of $P$.
:::

::: proof
*1 implies 2.* If $x$ is the basic solution of $B$, then $S$ is contained in $B$, and the columns of $A_B$ are independent.

*2 implies 1.* The columns $A_j$, $j \in S$, are independent, and $A$ has rank $m$. So we can add columns of $A$ to them until we have $m$ independent columns. Their indices form a basis $B$ that contains $S$. Since $x_j = 0$ for $j \notin B$, the equation $Ax = b$ says $A_B x_B = b$, so $x_B = A_B^{-1} b$ and $x$ is the basic solution of $B$. It is feasible since $x \ge 0$.

*2 is equivalent to 3.* Write $P$ as the polyhedron $\{ x : Ax \le b , \ -Ax \le -b , \ -x \le 0 \}$. At $x$ the active constraints are all rows of $A$ and $-A$, and the rows $-e_j^{\mathsf T}$ for $j \notin S$. By @prop:cvxs-extreme-active, $x$ is extreme if and only if these rows span $\mathbb{R}^n$, that is, if the only $d$ orthogonal to all of them is $d = 0$. A vector $d$ is orthogonal to all of them if $Ad = 0$ and $d_j = 0$ for $j \notin S$, that is, if $\sum_{j \in S} d_j A_j = 0$. So $x$ is extreme if and only if this forces $d = 0$, which is statement 2.
:::

A basis determines its basic solution, but a basic feasible solution can belong to several bases. This happens when $x_B$ has a zero entry, the case of @sec:lpsx-degeneracy. Each basis gives at most one point, so $P$ has at most $\binom{n}{m}$ extreme points. For $n = 2m$ this is about $4^m / \sqrt{\pi m}$, more than $10^{23}$ for $m = 40$.

## Minkowski and Weyl

A polytope is a bounded polyhedron (@prop:cvxs-minkowski-weyl-bounded). Feasible sets of linear programs are often unbounded, such as the diet region. For them we need the general form of the theorem, with directions in which the set goes to infinity. For vectors $d_1, \dots, d_l$ let $\operatorname{cone} \{ d_1, \dots, d_l \} = \{ \sum_j \mu_j d_j : \mu \ge 0 \}$, the cone that they generate, with $\operatorname{cone} \emptyset = \{ 0 \}$. A cone of this kind is finitely generated.

::: lemma lem:lpsx-cone-generated (Polyhedral cones are finitely generated) {lean="none: Mathlib has no proof that a polyhedral cone is finitely generated"}
Let $M$ be a $k \times n$ matrix. The cone $K = \{ z \in \mathbb{R}^n : Mz \le 0 \}$ is finitely generated.
:::

::: proof
Let $L = \{ z : Mz = 0 \}$, a subspace, and $K' = K \cap L^\perp$. Each $z \in K$ is $z = u + w$ with $u \in L$ and $w \in L^\perp$, and $Mw = Mz \le 0$. So $K = L + K'$. The subspace $L$ is generated as a cone by $\pm u_1, \dots, \pm u_r$ for a basis $u_1, \dots, u_r$ of $L$. It remains to show that $K'$ is finitely generated.

Let $g = -M^{\mathsf T} \mathbf 1$, where $\mathbf 1$ is the vector of ones. For $z \in K'$ with $z \ne 0$ we have $z \notin L$, so $Mz \ne 0$, and some entry of $Mz \le 0$ is negative. So $\langle g, z \rangle = -\sum_i (Mz)_i > 0$. The set $T = \{ z \in K' : \langle g, z \rangle = 1 \}$ is a polyhedron, since $K'$ is cut out by $Mz \le 0$ and $\langle u_i, z \rangle = 0$. It is bounded. Otherwise there are $z_k \in T$ with $\lVert z_k \rVert \to \infty$, and a subsequence of $z_k / \lVert z_k \rVert$ converges to a unit vector $w$. The set $K'$ is a closed cone, so $w \in K'$, and $\langle g, w \rangle = \lim 1 / \lVert z_k \rVert = 0$. This contradicts $\langle g, w \rangle > 0$. So $T$ is a bounded polyhedron, and by @prop:cvxs-minkowski-weyl-bounded, $T = \operatorname{conv} \{ g_1, \dots, g_N \}$ for some points $g_i$ (or $T$ is empty). Each $z \in K'$ with $z \ne 0$ is $z = \langle g, z \rangle \, (z / \langle g, z \rangle)$, a positive multiple of a point of $T$. Hence $K' = \operatorname{cone} \{ g_1, \dots, g_N \}$, and $K = \operatorname{cone} \{ \pm u_1, \dots, \pm u_r , g_1, \dots, g_N \}$.
:::

The proof uses only the first half of @prop:cvxs-minkowski-weyl-bounded, the half that Chapter 1 proved in full.

The lemma gives the **Minkowski-Weyl theorem**: every polyhedron is the sum of a polytope and a finitely generated cone, and every such sum is a polyhedron.

::: theorem thm:lpsx-minkowski-weyl (Minkowski-Weyl theorem) {lean="none: Mathlib has no Minkowski Weyl theorem"}
A nonempty set $Q \subseteq \mathbb{R}^n$ is a polyhedron if and only if there are points $v_1, \dots, v_k$ with $k \ge 1$ and vectors $d_1, \dots, d_l$ with $l \ge 0$ such that
$$ Q = \operatorname{conv} \{ v_1, \dots, v_k \} + \operatorname{cone} \{ d_1, \dots, d_l \} . $$ {#eq:lpsx-minkowski-weyl}
:::

::: proof
Let $Q = \{ x : Ax \le b \}$ be a nonempty polyhedron. The cone $C = \{ (x, t) \in \mathbb{R}^{n+1} : Ax - tb \le 0 , \ -t \le 0 \}$ is finitely generated by @lem:lpsx-cone-generated. Every generator has $t \ge 0$. Scale each generator with $t > 0$ to $t = 1$, and call these $(v_i, 1)$. Call the generators with $t = 0$ $(d_j, 0)$. Now $x \in Q$ if and only if $(x, 1) \in C$, that is,
$$ (x, 1) = \sum_i \alpha_i (v_i, 1) + \sum_j \beta_j (d_j, 0) , \qquad \alpha, \beta \ge 0 . $$
The last entry gives $\sum_i \alpha_i = 1$, so this is @eq:lpsx-minkowski-weyl. There is at least one $v_i$, since $Q$ is not empty.

Conversely, let $Q$ be given by @eq:lpsx-minkowski-weyl. The set
$$ Q^\circ = \{ (a, \beta) \in \mathbb{R}^{n+1} : \langle a, v_i \rangle - \beta \le 0 \ \text{for all } i , \ \langle a, d_j \rangle \le 0 \ \text{for all } j \} $$
is a cone of the form of @lem:lpsx-cone-generated, so it is generated by finitely many pairs $(a_1, \beta_1), \dots, (a_r, \beta_r)$. We show that $Q = \{ x : \langle a_k, x \rangle \le \beta_k , \ k = 1, \dots, r \}$, a polyhedron. If $x = \sum_i \alpha_i v_i + \sum_j \mu_j d_j$ is in $Q$, then $\langle a_k, x \rangle \le \sum_i \alpha_i \beta_k + 0 = \beta_k$ for each $k$. Now let $x \notin Q$. Then the system
$$ \sum_i \alpha_i (v_i, 1) + \sum_j \mu_j (d_j, 0) = (x, 1) , \qquad \alpha, \mu \ge 0 , $$
has no solution. By Farkas's lemma (@thm:cvxs-farkas), some $(a', \beta') \in \mathbb{R}^{n+1}$ has $\langle a', v_i \rangle + \beta' \ge 0$ for all $i$, $\langle a', d_j \rangle \ge 0$ for all $j$, and $\langle a', x \rangle + \beta' < 0$. Put $a = -a'$ and $\beta = \beta'$. Then $(a, \beta) \in Q^\circ$ and $\langle a, x \rangle > \beta$. Write $(a, \beta) = \sum_k \gamma_k (a_k, \beta_k)$ with $\gamma \ge 0$. If $x$ satisfied all the inequalities $\langle a_k, x \rangle \le \beta_k$, then also $\langle a, x \rangle \le \beta$. So $x$ fails one of them.
:::

For the diet region one can take the four corners for the $v_i$ and the two directions $d_1 = (1, 0)$ and $d_2 = (0, 1)$: the region is the quadrilateral of the corners plus the quadrant. For a polytope there are no $d_j$, and the theorem is @prop:cvxs-minkowski-weyl-bounded again.

## Some corner is optimal

::: theorem thm:lpsx-fundamental (Fundamental theorem of linear programming) {lean="none: Mathlib has no fundamental theorem of linear programming"}
Consider the problem @eq:lpsx-standard with $A$ of rank $m$.

1. If $P$ is not empty, then $P$ has a basic feasible solution.
2. If the optimal value $p^*$ is finite, then it is attained, and some basic feasible solution is optimal.
:::

::: proof
1. The set $P$ contains no line: if $x + td \in P$ for all real $t$, then $x_j + t d_j \ge 0$ for all $t$ and all $j$, so $d = 0$. By @prop:cvxs-pointed, $P$ has an extreme point, and by @prop:lpsx-bfs-extreme it is a basic feasible solution.

2. Write $P$ as in @eq:lpsx-minkowski-weyl. If $\langle c, d_j \rangle < 0$ for some $j$, then $v_1 + t d_j \in P$ for all $t \ge 0$, and the cost tends to $-\infty$. So $\langle c, d_j \rangle \ge 0$ for all $j$. For $x = \sum_i \alpha_i v_i + \sum_j \mu_j d_j$ in $P$,
$$ \langle c, x \rangle \ge \sum_i \alpha_i \langle c, v_i \rangle \ge \min_i \langle c, v_i \rangle . $$
So the minimum over $P$ is attained at a point $v_i$. The set $F = \{ x \in P : \langle c, x \rangle = p^* \}$ of optimal points is a nonempty polyhedron that contains no line, so it has an extreme point $x^*$ by @prop:cvxs-pointed. This point is also extreme in $P$. Indeed, let $x^* = (1 - t) y + t z$ with $y, z \in P$ and $0 < t < 1$. Then $\langle c, y \rangle \ge p^*$, $\langle c, z \rangle \ge p^*$, and their mean with the weights $1 - t$ and $t$ is $p^*$, so both are $p^*$. Hence $y, z \in F$, and $y = z = x^*$. By @prop:lpsx-bfs-extreme, $x^*$ is a basic feasible solution.
:::

So a linear program in standard form can be solved, in principle, by a finite search. Compute the basic solution of each of the at most $\binom{n}{m}$ bases, keep the feasible ones, and take the cheapest. This is @alg:cvxs-vertices of Chapter 1 in the language of bases. The search shows whether $P$ is empty, but it does not show whether $p^*$ is finite. The simplex method answers both questions and looks at far fewer bases.

::: check chk:lpsx-geometry
For the diet problem, compute the basic solution of the basis $x_2, s_1, s_2$. Is it feasible? Which point of the plane is it?
:::
