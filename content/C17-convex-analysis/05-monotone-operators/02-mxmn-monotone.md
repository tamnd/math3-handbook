---
title: Monotone and maximally monotone operators
---

On $\mathbb{R}$, take the sign function $s(x) = x / \lvert x \rvert$ for $x \ne 0$, with no value at $0$. Its graph rises, and the equation $x + s(x) = y$ has no solution for $\lvert y \rvert \le 1$. Now add the vertical segment $\{ 0 \} \times [-1, 1]$ to the graph. The graph still rises, and the equation $x + s(x) \ni y$ has exactly one solution for each $y$. This section shows that the second graph has no room for a larger rising graph, and that this is the reason.

## Operators and their graphs

A set-valued operator $A \colon H \rightrightarrows H$ gives each $x \in H$ a set $A x \subseteq H$. We identify $A$ with its graph
$$ \operatorname{gra} A = \{ (x, u) \in H \times H : u \in A x \} . $$
The domain is $\operatorname{dom} A = \{ x : A x \ne \emptyset \}$, the range is $\operatorname{ran} A = \bigcup_x A x$, and the zeros form $\operatorname{zer} A = \{ x : 0 \in A x \}$. The inverse $A^{-1}$ has the graph $\{ (u, x) : (x, u) \in \operatorname{gra} A \}$, so it always exists. We put $(A + B) x = A x + B x = \{ u + v : u \in A x, \ v \in B x \}$ and $(\lambda A) x = \{ \lambda u : u \in A x \}$. A map $T \colon D \to H$ is the operator with $T x = \{ T(x) \}$ for $x \in D$ and $T x = \emptyset$ else. The product $H \times H$ is a Hilbert space with $\langle (x, u), (y, v) \rangle = \langle x, y \rangle + \langle u, v \rangle$.

::: definition def:mxmn-monotone (Monotone operator) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
An operator $A \colon H \rightrightarrows H$ is a **monotone operator** when
$$ \langle x - y, u - v \rangle \ge 0 \qquad \text{for all } (x, u), (y, v) \in \operatorname{gra} A . $$ {#eq:mxmn-monotone}
:::

The examples are many. A nondecreasing function on $\mathbb{R}$ is monotone. The rotation of @sec:mxmn-opening is monotone, with $0$ in @eq:mxmn-monotone. A matrix $M$ with $\langle M x, x \rangle \ge 0$ for all $x$ is monotone. For a convex $f$ the operator $\partial f$ is monotone: add the inequalities $f(y) \ge f(x) + \langle y - x, u \rangle$ and $f(x) \ge f(y) + \langle x - y, v \rangle$. If $A$ and $B$ are monotone, then so are $A^{-1}$, $A + B$ and $\lambda A$ for $\lambda \ge 0$.

::: definition def:mxmn-maximal (Maximally monotone operator) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
A monotone operator $A$ is a **maximally monotone operator** when no monotone operator has a graph that contains $\operatorname{gra} A$ strictly. Equivalently: if $(x, u) \in H \times H$ satisfies $\langle x - a, u - b \rangle \ge 0$ for all $(a, b) \in \operatorname{gra} A$, then $(x, u) \in \operatorname{gra} A$.
:::

The two forms agree. A pair $(x, u)$ with the property can be added to the graph, and the larger graph is still monotone. The empty operator, with $\operatorname{gra} A = \emptyset$, is monotone, and it is not maximal: $\{ (0, 0) \}$ is a larger monotone graph. So a maximally monotone operator has a nonempty domain. On $\mathbb{R}$ the sign function without the vertical segment is monotone and not maximal, because $(0, 0)$ can be added. With the segment it is $\partial \lvert \cdot \rvert$, and @thm:mxmn-subdifferential proves that it is maximal.

::: proposition prop:mxmn-closed-graph (Values and limits of a maximal operator) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A$ be maximally monotone.

1. For each $x$ the set $A x$ is closed and convex. So is $\operatorname{zer} A$.
2. Let $(x_n, u_n) \in \operatorname{gra} A$. If $x_n \to x$ and $u_n \rightharpoonup u$, or if $x_n \rightharpoonup x$ and $u_n \to u$, then $(x, u) \in \operatorname{gra} A$.
:::

::: proof
(1) By maximality $A x = \bigcap_{(a, b) \in \operatorname{gra} A} \{ u : \langle x - a, u - b \rangle \ge 0 \}$. Each set in the intersection is $H$ when $a = x$, and a closed half-space else. In the same way $\operatorname{zer} A = \bigcap_{(a, b)} \{ x : \langle x - a, -b \rangle \ge 0 \}$, an intersection of closed half-spaces and of copies of $H$.

(2) Let $x_n \to x$ and $u_n \rightharpoonup u$, and fix $(a, b) \in \operatorname{gra} A$. Then
$$ 0 \le \langle x_n - a, u_n - b \rangle = \langle x - a, u_n - b \rangle + \langle x_n - x, u_n - b \rangle . $$
The first term tends to $\langle x - a, u - b \rangle$. The sequence $(u_n)$ is bounded by @prop:wtop-bounded, so the second term is at most $\lVert x_n - x \rVert \sup_n \lVert u_n - b \rVert$, which tends to $0$. Hence $\langle x - a, u - b \rangle \ge 0$ for all $(a, b) \in \operatorname{gra} A$, and maximality gives $(x, u) \in \operatorname{gra} A$. The other case is the same with the roles of the two factors exchanged.
:::

In (2) you cannot let both sequences converge only weakly. @sec:mxmn-splitting needs a replacement for this case.

## The Fitzpatrick function

A monotone graph says that $\langle x - a, u - b \rangle \ge 0$ for pairs in the graph. The next function turns this fact into a convex function on $H \times H$.

::: definition def:mxmn-fitzpatrick (Fitzpatrick function) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
The **Fitzpatrick function** of an operator $A$ is the function $F_A \colon H \times H \to [-\infty, +\infty]$ with
$$ F_A(x, u) = \sup_{(a, b) \in \operatorname{gra} A} \bigl( \langle x, b \rangle + \langle a, u \rangle - \langle a, b \rangle \bigr) = \langle x, u \rangle - \inf_{(a, b) \in \operatorname{gra} A} \langle x - a, u - b \rangle . $$ {#eq:mxmn-fitzpatrick}
:::

The two forms agree because $\langle x - a, u - b \rangle = \langle x, u \rangle - \langle x, b \rangle - \langle a, u \rangle + \langle a, b \rangle$. For the empty operator, $F_A \equiv -\infty$.

::: proposition prop:mxmn-fitzpatrick (Fitzpatrick's inequality) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A$ be monotone with $\operatorname{gra} A \ne \emptyset$.

1. $F_A$ is convex and lower semicontinuous, and $F_A(x, u) = \langle x, u \rangle$ for $(x, u) \in \operatorname{gra} A$. So $F_A \in \Gamma_0(H \times H)$.
2. If $A$ is maximally monotone, then $F_A(x, u) \ge \langle x, u \rangle$ for all $(x, u) \in H \times H$, with equality exactly when $(x, u) \in \operatorname{gra} A$.
:::

::: proof
(1) For fixed $(a, b)$ the map $(x, u) \mapsto \langle x, b \rangle + \langle a, u \rangle - \langle a, b \rangle$ is affine and continuous. A supremum of such maps has an epigraph that is an intersection of closed half-spaces, so it is convex and lower semicontinuous. Since the graph is nonempty, $F_A > -\infty$ everywhere. For $(x, u) \in \operatorname{gra} A$, monotonicity gives $\langle x - a, u - b \rangle \ge 0$ for all $(a, b)$ in the graph, with $0$ at $(a, b) = (x, u)$. So the infimum in @eq:mxmn-fitzpatrick is $0$, and $F_A(x, u) = \langle x, u \rangle$ is finite.

(2) Let $(x, u) \notin \operatorname{gra} A$. By maximality some $(a, b) \in \operatorname{gra} A$ has $\langle x - a, u - b \rangle < 0$, so the infimum is negative and $F_A(x, u) > \langle x, u \rangle$. On the graph, (1) gives equality.
:::

Without maximality the inequality can fail. On $\mathbb{R}$ let $\operatorname{gra} A = \{ (0, 0) \}$. Then $F_A \equiv 0$, which lies below $x u$ at $(1, 1)$.

## Minty's theorem

For the sign function the equation $x + A x \ni y$ had a solution for each $y$ exactly when the graph was maximal. This is a general fact.

::: theorem thm:mxmn-minty (Minty's theorem) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A \colon H \rightrightarrows H$ be monotone. Then $A$ is maximally monotone if and only if $\operatorname{ran}(I + A) = H$.
:::

The plan of the proof. "If" is a short computation. For "only if" we may move the given point to $0$, so we need $(a, b) \in \operatorname{gra} A$ with $a + b = 0$. We apply the Fenchel-Rockafellar theorem to $F_A$ and a quadratic function on $H \times H$. The dual problem has a solution $(y, v)$, and @prop:mxmn-fitzpatrick forces $v = -y$ and $(-y, y) \in \operatorname{gra} A$.

::: proof
"If". Let $\operatorname{ran}(I + A) = H$, and let $(x, u)$ satisfy $\langle x - a, u - b \rangle \ge 0$ for all $(a, b) \in \operatorname{gra} A$. Choose $(a, b) \in \operatorname{gra} A$ with $a + b = x + u$. Then $u - b = a - x$, and $0 \le \langle x - a, a - x \rangle = -\lVert x - a \rVert^2$. So $x = a$ and $u = b$, and $(x, u) \in \operatorname{gra} A$.

"Only if". Let $A$ be maximally monotone, and let $w \in H$. The operator $B$ with $\operatorname{gra} B = \{ (a - w, b) : (a, b) \in \operatorname{gra} A \}$ is maximally monotone, since the shift does not change the differences $a - a'$. If $(a', b) \in \operatorname{gra} B$ has $a' + b = 0$, then $a = a' + w$ satisfies $a + b = w$ and $b \in A a$. So we may assume $w = 0$, and we need $(a, b) \in \operatorname{gra} A$ with $a + b = 0$.

We use @thm:frdl-fenchel-rockafellar on $X = Y = H \times H$ with the identity map. By @thm:hilb-riesz-frechet we identify $(H \times H)^*$ with $H \times H$ through the inner product, and we compute conjugates with it. Let $f = F_A$ and $g(x, u) = \frac12 \lVert x \rVert^2 + \frac12 \lVert u \rVert^2$. The graph of $A$ is nonempty, so $f$ is proper, convex and lower semicontinuous by @prop:mxmn-fitzpatrick. The function $g$ is convex and continuous everywhere, so it is continuous at a point of $\operatorname{dom} f$. Completing the square gives $g^*(y, v) = \frac12 \lVert y \rVert^2 + \frac12 \lVert v \rVert^2$. The theorem gives $(y, v) \in H \times H$ with
$$ \inf_{(x, u)} \bigl( F_A(x, u) + g(x, u) \bigr) = - F_A^*(y, v) - g^*(-y, -v) . $$
By @prop:mxmn-fitzpatrick, $F_A(x, u) + g(x, u) \ge \langle x, u \rangle + \frac12 \lVert x \rVert^2 + \frac12 \lVert u \rVert^2 = \frac12 \lVert x + u \rVert^2 \ge 0$. So the left side is at least $0$, and
$$ F_A^*(y, v) + \tfrac12 \lVert y \rVert^2 + \tfrac12 \lVert v \rVert^2 \le 0 . $$ {#eq:mxmn-minty-dual}
In the supremum that defines $F_A^*(y, v)$, keep only the points $(a, b) \in \operatorname{gra} A$, where $F_A(a, b) = \langle a, b \rangle$:
$$ F_A^*(y, v) \ge \sup_{(a, b) \in \operatorname{gra} A} \bigl( \langle a, y \rangle + \langle b, v \rangle - \langle a, b \rangle \bigr) = F_A(v, y) \ge \langle v, y \rangle . $$
The last step is @prop:mxmn-fitzpatrick again. With @eq:mxmn-minty-dual this gives $\frac12 \lVert y + v \rVert^2 \le 0$, so $v = -y$. Then the chain reads $-\lVert y \rVert^2 = \langle v, y \rangle \le F_A(v, y) \le F_A^*(y, v) \le -\lVert y \rVert^2$. So $F_A(v, y) = \langle v, y \rangle$, and @prop:mxmn-fitzpatrick gives $(v, y) = (-y, y) \in \operatorname{gra} A$. The pair $a = -y$, $b = y$ has $a + b = 0$.
:::

@ex:mxmn-derivative in the next section uses the theorem on a space of functions. Here is a case by hand.

::: example ex:mxmn-ramp (A ramp with a jump)
On $\mathbb{R}$ let $A x = \{ x - 1 \}$ for $x < 0$, $A 0 = [-1, 1]$ and $A x = \{ x + 1 \}$ for $x > 0$. The graph rises, so $A$ is monotone. For $y \in \mathbb{R}$, the equation $x + A x \ni y$ has the solution $x = (y + 1)/2$ for $y < -1$, $x = 0$ for $\lvert y \rvert \le 1$, and $x = (y - 1)/2$ for $y > 1$. So $\operatorname{ran}(I + A) = \mathbb{R}$, and $A$ is maximally monotone by @thm:mxmn-minty. If we shrink $A 0$ to $(-1, 1]$, the value $y = -1$ has no solution, and the smaller operator is not maximal.
:::

::: check chk:mxmn-monotone
1. Is the map $x \mapsto x^3$ on $\mathbb{R}$ monotone? Is $x \mapsto -x$?
2. Compute $F_A$ for $A = I$ on $H$. Where does $F_A(x, u) = \langle x, u \rangle$ hold?
3. Let $A$ be monotone on $\mathbb{R}$ with $\operatorname{dom} A = [0, 1]$ and $A x = \{ 0 \}$ there. Find a point $y$ outside $\operatorname{ran}(I + A)$, and a pair that you can add to the graph.
:::
