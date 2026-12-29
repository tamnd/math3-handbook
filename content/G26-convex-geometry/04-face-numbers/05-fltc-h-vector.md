---
title: The h-vector
---

## Edges that go down

Let $P$ be the prism over the pentagon of @fig:fltc-line, with the bottom at height $x_3 = 0$ and the top at $x_3 = 1$. It is a simple polytope with $f = (10, 15, 7)$. Take the linear function $\ell(x) = x_1 + 2 x_2 + 50 x_3$, and at each vertex count the edges along which $\ell$ goes down. @fig:fltc-sweep shows the counts. The numbers $0, 1, 2, 3$ occur $1, 4, 4, 1$ times. The cube with $\ell(x) = x_1 + 2x_2 + 5x_3$ gives the counts $1, 3, 3, 1$. Our program finds the same counts for other linear functions, and in each case the list reads the same from both ends. This section explains both facts.

::: figure fig:fltc-sweep {fig=g26-fltc-sweep width=0.75}
The prism over a pentagon, drawn with the function $\ell(x) = x_1 + 2 x_2 + 50 x_3$ growing upward. The number at each vertex is the number of its edges that go down. The numbers $0$, $1$, $2$ and $3$ occur $1$, $4$, $4$ and $1$ times, so $h = (1, 4, 4, 1)$.
:::

In this section $P \subseteq \mathbb{R}^d$ is a simple polytope of dimension $d \ge 1$ with one row $\langle a_i, x \rangle \le b_i$ for each facet $F_i$ (@thm:pltp-facets, part 1). A vertex $v$ lies in $F_i$ exactly if row $i$ is active at $v$.

::: lemma lem:fltc-simple-vertex (The cone at a simple vertex) {lean="none: Mathlib has no faces of polytopes"}
Let $v$ be a vertex of $P$. Since $P$ is simple, $v$ lies in exactly $d$ facets, and we number the rows so that $I(v) = \{1, \dots, d\}$. The vectors $a_1, \dots, a_d$ are a basis of $\mathbb{R}^d$. Let $w_1, \dots, w_d$ satisfy $\langle a_i, w_k \rangle = -1$ for $i = k$ and $0$ for $i \ne k$.

1. Each $x \in \mathbb{R}^d$ is $x = v + \sum_k c_k w_k$ with $c_k = b_k - \langle a_k, x \rangle$. So $P \subseteq v + \operatorname{pos}\{ w_1, \dots, w_d \}$.
2. For each $J \subseteq \{1, \dots, d\}$ the set $P_J$ is a face of dimension $d - |J|$ with $I(P_J) = J$. Each face that contains $v$ is one of these sets.
3. The edges at $v$ are $E_k = P_{\{1, \dots, d\} \setminus \{k\}} = v + [0, s_k] w_k$ with $s_k > 0$, for $k = 1, \dots, d$.
4. The face $P_J$ contains $E_k$ if and only if $k \notin J$. If $\ell$ is linear and $\ell(w_k) > 0$ for each $k \notin J$, then $v$ is the only point of $P_J$ where $\ell$ is least.
:::

::: proof
The rows in $I(v)$ span $\mathbb{R}^d$ by the rank test of @prop:pltp-faces, part 4, and there are $d$ of them, so they are a basis. Then the $w_k$ exist and are a basis too.

1. The coefficients $c_k$ of $x - v$ in the basis $w_k$ satisfy $\langle a_k, x - v \rangle = -c_k$, and $\langle a_k, v \rangle = b_k$. If $x \in P$, then all $c_k \ge 0$.
2. Each row outside $I(v)$ is inactive at $v \in P_J$, so $J \subseteq I(P_J) \subseteq I(v)$. Let $k \le d$ with $k \notin J$. For a small $t > 0$ the point $v + t w_k$ satisfies the rows outside $I(v)$, it has $\langle a_i, v + t w_k \rangle = b_i$ for $i \le d$, $i \ne k$, and row $k$ is inactive. So it lies in $P_J$, and $k \notin I(P_J)$. Hence $I(P_J) = J$, and @prop:pltp-faces, part 2, gives $\dim P_J = d - |J|$. A face $G \ni v$ is $P_{I(G)}$ by the same part, and $I(G) \subseteq I(v)$.
3. By part 2, $E_k$ is an edge at $v$, and each edge at $v$ is one of them. A point $x \in E_k$ has $c_i = 0$ for $i \ne k$, so $E_k \subseteq v + [0, \infty) w_k$. It contains $v + t w_k$ for a small $t > 0$, as in part 2, and it is bounded. So it is a segment $v + [0, s_k] w_k$.
4. By part 2, $P_K \subseteq P_J$ holds if and only if $J \subseteq K$. With $K = \{1, \dots, d\} \setminus \{k\}$ this is the first claim. For $x \in P_J$ we have $c_k = 0$ for $k \in J$, so $\ell(x) - \ell(v) = \sum_{k \notin J} c_k \ell(w_k) \ge 0$, with equality only if all $c_k = 0$, that is, $x = v$.
:::

So a simple vertex looks like the corner of an orthant. The $d$ edges at $v$ go in the directions $w_k$. Each set $S$ of these edges lies in exactly one face of dimension $|S|$ at $v$, namely $P_J$ for the complement $J$ of $S$, and each face at $v$ arises in this way. So each face at $v$ is given by the set of its edges at $v$.

## The h-vector

A linear function $\ell(x) = \langle g, x \rangle$ is *general* for $P$ if $\ell(v) \ne \ell(w)$ for the two vertices $v, w$ of each edge. The vectors $v - w$ are not $0$, so @lem:fltc-general-point with $A = U = \mathbb{R}^d$ gives such a $g$. At a vertex $v$, the edge $E_k$ goes *down* if $\ell(w_k) < 0$ and *up* if $\ell(w_k) > 0$, since $\ell(v + s_k w_k) - \ell(v) = s_k \ell(w_k)$. Let $\delta(v)$ be the number of edges at $v$ that go down, and let $h_i(P, \ell)$ be the number of vertices $v$ with $\delta(v) = i$.

Sections 4.8 and 4.9 need a general function that puts a given face at the bottom. This holds for each polytope.

::: lemma lem:fltc-low-face (A face at the bottom) {lean="none: Mathlib has no faces of polytopes"}
Let $R \subseteq \mathbb{R}^d$ be a polytope and $F$ a nonempty face of $R$. There is a linear function $\ell$ that takes different values at any two vertices of $R$ and is smaller at each vertex of $F$ than at each vertex outside $F$.
:::

::: proof
Let $F = F(R, u)$. Then $\langle u, v \rangle = h_R(u)$ for the vertices $v$ of $F$ and $\langle u, w \rangle < h_R(u)$ for the other vertices $w$. By @lem:fltc-general-point with $A = U = \mathbb{R}^d$ there is a $g$ with $\langle g, v - w \rangle \ne 0$ for any two vertices $v \ne w$. Let $\ell(x) = -\langle u, x \rangle + \eta \langle g, x \rangle$. For a small $\eta > 0$ the difference $\ell(v) - \ell(w)$ has the sign of $\langle u, w - v \rangle$ where this is not $0$, and it is $\eta \langle g, v - w \rangle \ne 0$ where it is $0$.
:::

::: theorem thm:fltc-h-vector (Face numbers from edges that go down) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a simple polytope of dimension $d \ge 1$ and $\ell$ a general linear function. Then for $0 \le k \le d$,
$$ f_k(P) = \sum_{i=0}^{d} \binom{d - i}{k} h_i(P, \ell). $$
These equations determine the numbers $h_i(P, \ell)$ from the f-vector. So $h_i(P, \ell)$ does not depend on $\ell$.
:::

::: proof
Let $G$ be a nonempty face. The least value of $\ell$ on $G$ is taken on a face $F(G, -g)$ of $G$. If it had dimension $1$ or more, it would contain an edge (@thm:fltc-lattice, part 3), and this edge of $P$ (@lem:fltc-faces-of-face) would have equal values of $\ell$ at both ends. So $\ell$ takes its least value on $G$ at exactly one vertex, the *lowest vertex* of $G$.

Fix a vertex $v$ and a face $G = P_J$ at $v$. If $v$ is the lowest vertex of $G$, then each edge of $G$ at $v$ goes up, since its other end lies in $G$. Conversely, if each edge of $G$ at $v$ goes up, then $\ell(w_k) > 0$ for all $k \notin J$, and $v$ is the lowest vertex of $G$ by @lem:fltc-simple-vertex, part 4. By parts 2 and 4 of the lemma, the faces of dimension $k$ with the lowest vertex $v$ correspond to the sets of $k$ edges among the $d - \delta(v)$ edges that go up at $v$. Each nonempty face has one lowest vertex, so
$$ f_k = \sum_{v} \binom{d - \delta(v)}{k} = \sum_{i} \binom{d - i}{k} h_i. $$
In the equation for $k = d - j$ the coefficient of $h_i$ is $0$ for $i > j$ and $1$ for $i = j$. So the equations for $k = d, d - 1, \dots, 0$ give $h_0, h_1, \dots, h_d$ one after another.
:::

::: definition def:fltc-h-vector (h-vector of a simple polytope) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a simple polytope of dimension $d \ge 1$. Its **h-vector** is $h(P) = (h_0, \dots, h_d)$ with $h_i = h_i(P, \ell)$ for a general linear function $\ell$.
:::

By @thm:binomial-theorem the equations of @thm:fltc-h-vector say $\sum_k f_k y^k = \sum_i h_i (1 + y)^{d - i}$. For the prism over a pentagon, $h = (1, 4, 4, 1)$ gives $f_0 = 10$, $f_1 = 3 + 8 + 4 = 15$ and $f_2 = 3 + 4 = 7$, as it must.

::: theorem thm:fltc-dehn-sommerville (Dehn-Sommerville relations) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a simple polytope of dimension $d \ge 1$. Then $h_i(P) \ge 0$, $h_0(P) = h_d(P) = 1$, and the **Dehn-Sommerville relations** $h_i(P) = h_{d-i}(P)$ hold for $0 \le i \le d$.
:::

::: proof
The $h_i$ count vertices, so they are not negative. If $\ell$ is general, so is $-\ell$, and an edge goes down for $-\ell$ exactly if it goes up for $\ell$. So $\delta_{-\ell}(v) = d - \delta_{\ell}(v)$ and $h_i(P, -\ell) = h_{d-i}(P, \ell)$. By @thm:fltc-h-vector both sides are $h_i(P)$ and $h_{d-i}(P)$. Finally $h_0$ counts the vertices with no edge down. Such a vertex is the lowest vertex of $P = P_\varnothing$ by @lem:fltc-simple-vertex, part 4, so $h_0 = 1$ and $h_d = h_0$.
:::

For $d = 3$ the relation $h_1 = h_2$ is Euler's relation for simple polytopes. In general the relations are $\lfloor (d + 1)/2 \rfloor$ linear equations for the f-vector of a simple polytope, and an exercise shows that there are no others.

## Simplicial polytopes

Polarity carries all of this to simplicial polytopes. Let $Q \subseteq \mathbb{R}^d$ be a simplicial polytope of dimension $d$ with $0 \in \operatorname{int} Q$. By @prop:pltp-simple-simplicial its polar $Q^\circ$ is simple, and by @prop:pltp-polar-faces $f_{j-1}(Q) = f_{d-j}(Q^\circ)$. Put $h(Q) = h(Q^\circ)$. @thm:fltc-h-vector with $k = d - j$ becomes
$$ f_{j-1}(Q) = \sum_{i=0}^{j} \binom{d - i}{j - i} h_i(Q), \qquad 0 \le j \le d. $$
Its matrix depends only on $d$ and is triangular with entries $1$ on the diagonal, so $f(Q)$ determines $h(Q)$. In particular $h(Q)$ does not depend on which interior point of $Q$ is the origin. For any simplicial polytope $Q$ of dimension $d$, take an affine bijection of $\operatorname{aff} Q$ onto $\mathbb{R}^d$ that sends a point of $\operatorname{relint} Q$ to $0$. It keeps the faces, and we let $h(Q)$ be the h-vector of the image. Multiply the equations by $(x - 1)^{d-j}$, sum over $j$, and use @thm:binomial-theorem on $\sum_m \binom{d - i}{m} (x - 1)^{d - i - m} = x^{d-i}$. This gives
$$ \sum_{j=0}^{d} f_{j-1}(Q) (x - 1)^{d - j} = \sum_{i=0}^{d} h_i(Q) x^{d - i}, $$
and the coefficient of $x^{d-i}$ on the left gives
$$ h_i(Q) = \sum_{j=0}^{i} (-1)^{i - j} \binom{d - j}{i - j} f_{j-1}(Q). $$
For $d = 3$ this is $h_1 = f_0 - 3$, $h_2 = f_1 - 2 f_0 + 3$ and $h_3 = f_2 - f_1 + f_0 - 1$. The tetrahedron has $h = (1, 1, 1, 1)$ and the octahedron $h = (1, 3, 3, 1)$, the h-vector of its polar, the cube. The bipyramid over a hexagon has $f = (8, 18, 12)$ and $h = (1, 5, 5, 1)$. Each simplicial $3$-polytope with $8$ vertices has this h-vector, since $h_1 = f_0 - 3$ and the other entries follow by symmetry.

::: check chk:fltc-h-vector

1. Find $h$ of the prism over a triangle, with $f = (6, 9, 5)$, from the equations of @thm:fltc-h-vector.
2. For the cube $[0, 1]^3$ and $\ell(x) = x_1 + 2 x_2 + 4 x_3$, which vertex has three edges down?
3. A simplicial polytope of dimension $4$ has $h = (1, 2, 3, 2, 1)$. Find $f_0$ and $f_3$.
:::
