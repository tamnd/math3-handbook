---
title: Faces and strict complementarity
---

Minimize $c^{\mathsf T} x$ over the square $[0, 1]^2$. For $c = (1, 1)$ the minimizer is the vertex $0$. For $c = (1, 0)$ the minimizers form the edge $x_1 = 0$, and for $c = 0$ they form the whole square. In each case the set of minimizers is cut out by turning some of the inequalities into equations. This section proves that this always holds, and that a linear program has an optimal pair that shows the optimal face on both sides.

## Faces and tight rows

Let $P = \{ x : A x \le b \}$. For $x \in P$, the set $I(x) = \{ i : a_i^{\mathsf T} x = b_i \}$ holds the tight rows at $x$. For a nonempty $F \subseteq P$, the set $I(F)$ holds the rows that are tight at every point of $F$. For $I \subseteq [m]$ put $F_I = \{ x \in P : A_I x = b_I \}$. The dimension of a convex set is the dimension of its affine hull, and $\dim \emptyset = -1$.

::: definition def:lpcx-face (Faces of a polyhedron) {lean="none: faces of a polyhedron given by inequalities are not in Mathlib in this form"}
A face of $P$ is the empty set, or a set $\{ x \in P : c^{\mathsf T} x = \min_{y \in P} c^{\mathsf T} y \}$ for a vector $c$ for which the minimum is attained. A vertex is a face with one point, an edge is a face of dimension $1$, and a facet is a face of dimension $\dim P - 1$. Two vertices $u \ne w$ are adjacent when the segment $[u, w]$ is an edge.
:::

The zero vector $c = 0$ gives the face $P$ itself if $P \ne \emptyset$. The faces other than $P$ are proper. If $P = \emptyset$, then its only face is $\emptyset$. The half plane $\{ x \in \mathbb{R}^2 : x_2 \ge 0 \}$ has three faces, itself, the line $x_2 = 0$ and $\emptyset$, and no vertex. Since $\min c^{\mathsf T} y$ may fail to exist, we demand that it is attained: for this half plane and $c = (1, 0)$ there is no minimum and no face.

::: proposition prop:lpcx-faces (Faces and tight rows) {lean="none: faces of a polyhedron given by inequalities are not in Mathlib in this form"}
Let $P = \{ x : A x \le b \}$ be nonempty.

1. For each $I \subseteq [m]$, the set $F_I$ is a face of $P$.
2. Each nonempty face $F$ contains a point $\bar x$ with $I(\bar x) = I(F)$, and $F = F_{I(F)}$. So $P$ has finitely many faces.
3. For each nonempty face $F$, $\dim F = n - \operatorname{rank} A_{I(F)}$, where the rank of a matrix with no rows is $0$.
4. A face of a face of $P$ is a face of $P$. A face of $P$ that lies in a face $F$ is a face of $F$.
5. A point $v \in P$ is a vertex if and only if $\operatorname{rank} A_{I(v)} = n$. Two vertices $u \ne w$ are adjacent if and only if $\operatorname{rank} A_{I(u) \cap I(w)} = n - 1$.
:::

::: proof
(1) Put $c = -\sum_{i \in I} a_i$. For $x \in P$, $c^{\mathsf T} x = \sum_{i \in I} (-a_i^{\mathsf T} x) \ge -\sum_{i \in I} b_i$, with equality exactly when $A_I x = b_I$. So if $F_I \ne \emptyset$, then $F_I$ is the set of minimizers of $c^{\mathsf T} x$.

(2) A face is convex. For each $i \notin I(F)$ choose $x^i \in F$ with $a_i^{\mathsf T} x^i < b_i$, and let $\bar x$ be the mean of these points, or any point of $F$ if there are none. Then $\bar x \in F$, and $a_i^{\mathsf T} \bar x < b_i$ for each $i \notin I(F)$. So $I(\bar x) = I(F)$. By the definition of $I(F)$, $F \subseteq F_{I(F)}$. Let $F$ be the set of minimizers of $c^{\mathsf T} x$ with the value $\mu$, and let $y \in F_{I(F)}$. Put $z_t = \bar x + t (\bar x - y)$. The rows in $I(F)$ hold with equality at $z_t$, and the other rows are strict at $\bar x$, so $z_t \in P$ for small $t > 0$. Then $\mu \le c^{\mathsf T} z_t = (1 + t) \mu - t c^{\mathsf T} y$, so $c^{\mathsf T} y \le \mu$ and $y \in F$.

(3) $F$ lies in $M = \{ x : A_{I(F)} x = b_{I(F)} \}$, which has the dimension $n - \operatorname{rank} A_{I(F)}$. The other rows are strict at $\bar x$, so a small ball about $\bar x$ in $M$ lies in $F_{I(F)} = F$. So $\dim F = \dim M$.

(4) Let $F = F_{I(F)}$ be a face of $P$ and $G$ a nonempty face of $F$. The polyhedron $F$ is given by the rows of $A$ and the rows $-a_i^{\mathsf T} x \le -b_i$ for $i \in I(F)$. By (2) for this system, $G = \{ x \in F : A_{I(G)} x = b_{I(G)} \} = F_{I(G)}$, which is a face of $P$ by (1). Conversely, let $G \subseteq F$ be the set of minimizers of $c^{\mathsf T} x$ over $P$. The minimum over $F$ is the same value, so $G$ is also the set of minimizers over $F$.

(5) By (3), $\{ v \}$ is a face exactly when $\operatorname{rank} A_{I(v)} = n$, since then $F_{I(v)} = \{ v \}$ is a face by (1). Let $u \ne w$ be vertices and $J = I(u) \cap I(w)$. If $[u, w]$ is a face, then $I([u, w]) = J$, and (3) gives $\operatorname{rank} A_J = n - 1$. Conversely, if $\operatorname{rank} A_J = n - 1$, then $F_J$ is a face that lies on the line $\{ A_J x = b_J \}$ through $u$ and $w$. The vertices $u$ and $w$ of $P$ are [[extreme-point|extreme points]] of the closed convex set $F_J$ on this line, so they are its two ends, and $F_J = [u, w]$.
:::

By (5), the vertices are the extreme points of @prop:cvxs-extreme-active. A row of $A$ is redundant when deleting it does not change $P$, and a system with no redundant row is irredundant. Each system becomes irredundant if we delete redundant rows one at a time.

::: proposition prop:lpcx-facets (Facets and rows) {lean="none: faces of a polyhedron given by inequalities are not in Mathlib in this form"}
Let $P = \{ x \in \mathbb{R}^n : A x \le b \}$ have dimension $n$.

1. If the system is irredundant, then each $a_i$ is nonzero, each $F_{\{ i \}}$ is a facet, each facet is $F_{\{ i \}}$ for exactly one $i$, and some $x \in P$ has $I(x) = \{ i \}$. So $P$ has exactly $m$ facets, and each system for $P$ has at least as many rows as $P$ has facets.
2. If each $a_i$ is nonzero and for each $i$ some $x \in P$ has $I(x) = \{ i \}$, then the system is irredundant.
:::

::: proof
(1) A zero row with $b_i \ge 0$ is redundant, and one with $b_i < 0$ makes $P$ empty. So $a_i \ne 0$. Since row $i$ is not redundant, some $y$ satisfies the rows $j \ne i$ and has $a_i^{\mathsf T} y > b_i$. Since $\dim P = n$, part (3) of @prop:lpcx-faces gives a point $z \in P$ with $A z < b$. On the segment from $z$ to $y$, the point $x$ with $a_i^{\mathsf T} x = b_i$ has $a_j^{\mathsf T} x < b_j$ for $j \ne i$. So $I(x) = \{ i \}$, and by (2) and (3) of @prop:lpcx-faces, $I(F_{\{ i \}}) = \{ i \}$ and $\dim F_{\{ i \}} = n - 1$. Let $F$ be a facet. Then $\operatorname{rank} A_{I(F)} = 1$, so $I(F)$ holds some $i$, and $F \subseteq F_{\{ i \}}$. If $j \in I(F)$ with $j \ne i$, then $a_j = \lambda a_i$ with $\lambda \ne 0$ and $b_j = \lambda b_i$. For $\lambda > 0$ row $j$ is redundant, and for $\lambda < 0$ the set $P$ lies in a hyperplane. So $I(F) = \{ i \}$ and $F = F_{\{ i \}}$. The point $x$ with $I(x) = \{ i \}$ lies in $F_{\{ i \}}$ and in no $F_{\{ j \}}$ with $j \ne i$, so the facets $F_{\{ i \}}$ are distinct. Each system for $P$ becomes irredundant by deleting rows, and then it has exactly as many rows as $P$ has facets.

(2) Let $I(x) = \{ i \}$. For small $t > 0$ the point $x + t a_i$ satisfies the rows $j \ne i$ and violates row $i$, since $a_i^{\mathsf T} a_i > 0$. So deleting row $i$ changes $P$.
:::

We write $F_i$ for $F_{\{ i \}}$. A facet $F_i$ is itself a polyhedron of dimension $n - 1$ in the hyperplane $a_i^{\mathsf T} x = b_i$, given by the other $m - 1$ rows. So by (1) it has at most $m - 1$ facets.

## The affine lemma of Farkas

::: theorem thm:lpcx-affine-farkas (Affine lemma of Farkas) {lean="none: Mathlib states Farkas for cones; this affine form with a feasibility hypothesis is not in Mathlib"}
Let $A x \le b$ have a solution, and let $c \in \mathbb{R}^n$ and $\delta \in \mathbb{R}$. Then $c^{\mathsf T} x \le \delta$ holds for all $x$ with $A x \le b$ if and only if there is $y \ge 0$ with $A^{\mathsf T} y = c$ and $b^{\mathsf T} y \le \delta$.
:::

::: proof
If $y$ exists, then $c^{\mathsf T} x = y^{\mathsf T} A x \le y^{\mathsf T} b \le \delta$ for $A x \le b$. Conversely, let no such $y$ exist. Then the system
$$ A^{\mathsf T} y = c , \qquad b^{\mathsf T} y + \lambda = \delta , \qquad y \ge 0 , \quad \lambda \ge 0 $$
has no solution. By @thm:cvxs-farkas there are $w \in \mathbb{R}^n$ and $\mu \in \mathbb{R}$ with $A w + \mu b \ge 0$, $\mu \ge 0$ and $c^{\mathsf T} w + \delta \mu < 0$. If $\mu > 0$, then $x = -w/\mu$ satisfies $A x \le b$ and $c^{\mathsf T} x > \delta$. If $\mu = 0$, then $A w \ge 0$ and $c^{\mathsf T} w < 0$. Take $x_0$ with $A x_0 \le b$; here we use the hypothesis. Then $x_0 - t w$ satisfies the system for all $t \ge 0$, and $c^{\mathsf T}(x_0 - t w) > \delta$ for large $t$. In both cases $c^{\mathsf T} x \le \delta$ fails somewhere on $P$.
:::

The hypothesis is necessary. The system $0 \cdot x \le -1$ in $\mathbb{R}$ has no solution, so each inequality, for example $x \le 0$, holds on its solutions. But $A^{\mathsf T} y = 0 \cdot y = 0 \ne 1$ for each $y$.

## Strict complementarity

Take the program $\min c^{\mathsf T} x$ with $A x = b$, $x \ge 0$ of @def:lpsx-standard-form, and its dual $\max b^{\mathsf T} y$ with $A^{\mathsf T} y \le c$. Write $s = c - A^{\mathsf T} y$ for the dual slack. For optimal $x$ and $y$, [[complementary-slackness|complementary slackness]] gives $x_j s_j = 0$ for each $j$ (@prop:lpsx-complementary-slackness).

::: definition def:lpcx-strict-complementarity (Strict complementarity) {lean="none: linear programs in standard form are not in Mathlib"}
An optimal $x$ and an optimal $y$ with the slack $s$ have **strict complementarity** when $x + s > 0$, that is, $x_j > 0$ or $s_j > 0$ for each $j$.
:::

::: theorem thm:lpcx-goldman-tucker (Theorem of Goldman and Tucker) {lean="none: linear programs in standard form are not in Mathlib"}
Let the program $\min c^{\mathsf T} x$, $A x = b$, $x \ge 0$ and its dual both have feasible points. Then there is a strictly complementary pair of optimal solutions. The sets $B = \{ j : x_j > 0$ for some optimal $x \}$ and $N = \{ j : s_j > 0$ for some optimal $y \}$ partition $[n]$.
:::

::: proof
We may delete dependent equations of $A x = b$. This changes neither the feasible points nor the slacks and values of the dual, so it is no loss. By @thm:lpsx-duality both programs have optimal solutions with a common value $\mu$. The optimal set is $X = \{ x : A x = b, \ x \ge 0, \ c^{\mathsf T} x \le \mu \}$, since $c^{\mathsf T} x \ge \mu$ for every feasible $x$. Fix $j$, and assume that $x_j \le 0$ for all $x \in X$. Write $X$ with the rows $A x \le b$, $-A x \le -b$, $-x \le 0$ and $c^{\mathsf T} x \le \mu$. By @thm:lpcx-affine-farkas there are $u, v, w \ge 0$ and $\tau \ge 0$ with $A^{\mathsf T}(u - v) - w + \tau c = e_j$ and $b^{\mathsf T}(u - v) + \tau \mu \le 0$. Put $z = v - u$. Then
$$ \tau c - A^{\mathsf T} z = e_j + w \ge e_j , \qquad b^{\mathsf T} z \ge \tau \mu . $$
If $\tau > 0$, then $y = z/\tau$ has the slack $c - A^{\mathsf T} y \ge e_j/\tau$ and $b^{\mathsf T} y \ge \mu$. If $\tau = 0$, take an optimal $y^*$ and put $y = y^* + z$. Its slack is $s^* - A^{\mathsf T} z \ge e_j$, and $b^{\mathsf T} y \ge \mu$. In both cases $y$ is feasible with value at least $\mu$, so it is optimal by @prop:lpsx-weak-duality, and $s_j > 0$.

So for each $j$, some optimal $x$ has $x_j > 0$, or some optimal $y$ has $s_j > 0$. Take one such solution for each $j$, and let $\bar x$ and $\bar y$ be the means of the chosen primal and dual solutions (any optimal one if none is chosen). The optimal sets are convex, so $\bar x$ and $\bar y$ are optimal, and the slack of $\bar y$ is the mean of the chosen slacks. All terms are $\ge 0$ and one is positive, so $\bar x_j + \bar s_j > 0$ for each $j$. So $B \cup N = [n]$. If $j \in B \cap N$, then an optimal pair has $x_j s_j > 0$, against complementary slackness.
:::

The pair $(B, N)$ is the optimal partition. The face of optimal solutions is $\{ x \ge 0 : A x = b, \ x_N = 0 \}$, by @prop:lpsx-complementary-slackness and a strictly complementary $y$.

::: example ex:lpcx-volume-program (The program of the volume)
Maximize $3 x_1 + 2 x_2$ with $x_1 + x_2 \le 4$, $x_1 + 3 x_2 \le 6$, $x_1 \le 3$ and $x \ge 0$. With slacks $w \ge 0$ this is the standard program $\min -3 x_1 - 2 x_2$ in the variables $(x_1, x_2, w_1, w_2, w_3)$. Put $p = -y$. The dual asks for $p \ge 0$ with $p_1 + p_2 + p_3 \ge 3$ and $p_1 + 3 p_2 \ge 2$ that minimizes $4 p_1 + 6 p_2 + 3 p_3$. The point $(3, 1)$ makes all three rows tight and has the value $11$. The prices $p = (2 - 3t, \ t, \ 1 + 2t)$ with $0 \le t \le \frac23$ make both dual rows tight and have the value $11$, so they are optimal. For $t = \frac13$ we get $p = (1, \frac13, \frac53) > 0$. So every optimal $x$ has $w = 0$, and $(3, 1)$ is the only optimal point. The optimal partition is $B = \{ x_1, x_2 \}$ and $N = \{ w_1, w_2, w_3 \}$. The pair with $p = (2, 0, 1)$ is optimal but not strictly complementary, since $w_2 = 0$ and $p_2 = 0$.
:::

::: example ex:lpcx-tie (A tie)
Maximize $x_1 + 3 x_2$ over the same set. The vertices $(0, 0)$, $(3, 0)$, $(3, 1)$, $(0, 2)$ give $0, 3, 6, 6$, so the optimal face is the segment from $(0, 2)$ to $(3, 1)$ on the second row. Its midpoint $x = (1.5, 1.5)$ has $w = (1, 0, 1.5)$. Complementary slackness with $x_1, x_2, w_1, w_3 > 0$ forces $p_1 = p_3 = 0$ and $p_2 = 1$, so $p = (0, 1, 0)$ is the only optimal price. Here $B = \{ x_1, x_2, w_1, w_3 \}$ and $N = \{ w_2 \}$, and the midpoint with $p$ is a strictly complementary pair. A vertex such as $(3, 1)$ has $w_3 = 0$ and $p_3 = 0$, so it is optimal but not strictly complementary.
:::

The theorem needs a linear objective. The convex program $\min x^2$ with $x \ge 0$ has the only solution $x = 0$, and its only multiplier is $s = 2x = 0$. So $x + s = 0$, and no strictly complementary pair exists.

::: check chk:lpcx-faces
1. Write $[0, 1]^2$ with the rows $-x_1 \le 0$, $-x_2 \le 0$, $x_1 \le 1$, $x_2 \le 1$. Give $I(F)$ for each of its nine nonempty faces.
2. Let $P = \{ x \in \mathbb{R}^2 : x_1 \ge 0 \}$. Which faces does it have, and which $c$ give them?
3. In @ex:lpcx-volume-program, which value of $t$ gives the price vector $(2, 0, 1)$, and which gives $(0, \frac23, \frac73)$?
:::
