---
title: Convex sets and convex combinations
---

Recall from N2 that a set $C \subseteq \mathbb{R}^n$ is a [[convex-set|convex set]] when it contains the segment between each two of its points (@sec:top-connected). For $x, y \in \mathbb{R}^n$ the segment is
$$ [x, y] = \{ (1 - t) x + t y : 0 \le t \le 1 \} . $$
So $C$ is convex when $x, y \in C$ and $0 \le t \le 1$ give $(1 - t) x + t y \in C$. The empty set and a single point are convex. In this volume vectors are not bold, and $\langle x, y \rangle = x^{\mathsf T} y$ is the inner product of $\mathbb{R}^n$.

@fig:cvxs-convex-nonconvex shows two convex sets and two sets that are not convex. To show that a set is not convex, one segment is enough: two points of the set whose segment leaves it.

::: figure fig:cvxs-convex-nonconvex {fig=c4-cvxs-convex-nonconvex width=0.95}
Two convex sets and two sets that are not convex. (a) An ellipse and (b) a pentagon are convex: the segment between two of their points stays in the set. (c) An arch and (d) an L-shaped set are not convex: the accent segment has both ends in the set, but its midpoint is outside.
:::

## Convex combinations

A mix of two diets is a point $(1 - t) x + t y$ of a segment. A mix of more diets is a sum with more weights.

::: definition def:cvxs-convex-combination (Convex combination)
Let $x_1, \dots, x_k \in \mathbb{R}^n$. A **convex combination** of $x_1, \dots, x_k$ is a point
$$ \lambda_1 x_1 + \dots + \lambda_k x_k \qquad \text{with } \lambda_i \ge 0 \text{ and } \lambda_1 + \dots + \lambda_k = 1 . $$ {#eq:cvxs-convex-combination}
:::

The weights $\lambda_i$ are the proportions of a mix. For $k = 2$ the convex combinations of $x_1$ and $x_2$ are the points of the segment $[x_1, x_2]$. For $k = 3$ and three points of the plane that are not on one line, they are the points of the triangle with the corners $x_1, x_2, x_3$. The weights are then the barycentric coordinates of the point. Example: $(1, 1) = \frac12 (0, 0) + \frac14 (4, 0) + \frac14 (0, 4)$, and the point lies inside the triangle with these corners.

::: lemma lem:cvxs-combinations (Convex sets contain their convex combinations)
A set $C$ is convex if and only if it contains every convex combination of finitely many of its points.
:::

::: proof
If $C$ contains all convex combinations, it contains those of two points, so it is convex. For the converse we use induction on the number $k$ of points. For $k = 1$ the combination is $x_1 \in C$. Let $k \ge 2$, and let $x = \sum_{i=1}^k \lambda_i x_i$ be a convex combination of points of $C$. If $\lambda_k = 1$, then $x = x_k \in C$. Otherwise put $s = 1 - \lambda_k > 0$. Then
$$ x = s \sum_{i=1}^{k-1} \frac{\lambda_i}{s} x_i + \lambda_k x_k . $$
The weights $\lambda_i / s$ for $i < k$ are nonnegative and add up to 1, so the point $z = \sum_{i < k} (\lambda_i/s) x_i$ is in $C$ by induction. Then $x = s z + (1 - s) x_k$ is on the segment $[z, x_k]$, so $x \in C$.
:::

## Operations that keep convexity

To prove that a set is convex, it is often easier to build it from simple convex sets than to check the definition. For sets $A, B \subseteq \mathbb{R}^n$ and a number $c$ write $A + B = \{ a + b : a \in A, \ b \in B \}$ for the Minkowski sum and $cA = \{ ca : a \in A \}$. A map $F \colon \mathbb{R}^n \to \mathbb{R}^m$ is affine when $F(x) = Mx + v$ for a matrix $M$ and a vector $v$.

::: proposition prop:cvxs-operations (Operations that keep convexity)
1. The intersection of any family of convex sets is convex.
2. If $C \subseteq \mathbb{R}^n$ is convex and $F \colon \mathbb{R}^n \to \mathbb{R}^m$ is affine, then the image $F(C)$ is convex. If $D \subseteq \mathbb{R}^m$ is convex, then the preimage $F^{-1}(D)$ is convex.
3. If $A, B \subseteq \mathbb{R}^n$ are convex and $c \in \mathbb{R}$, then $A + B$ and $cA$ are convex.
4. If $A \subseteq \mathbb{R}^n$ and $B \subseteq \mathbb{R}^m$ are convex, then $A \times B \subseteq \mathbb{R}^{n+m}$ is convex.
:::

::: proof
Fix $0 \le t \le 1$. (1) If $x$ and $y$ lie in each set of the family, then so does $(1 - t) x + t y$. (2) An affine map keeps convex combinations: $F((1 - t) x + t y) = (1 - t) F(x) + t F(y)$, since $(1 - t) v + t v = v$. If $F(x), F(y) \in F(C)$ with $x, y \in C$, then $(1 - t) F(x) + t F(y) = F((1 - t) x + t y) \in F(C)$. If $F(x), F(y) \in D$, then $F((1 - t) x + t y) = (1 - t) F(x) + t F(y) \in D$. (4) Each coordinate block of $(1 - t)(a, b) + t (a', b')$ is a point of a segment of $A$ or of $B$. (3) $A + B$ is the image of $A \times B$ under the linear map $(a, b) \mapsto a + b$, and $cA$ is the image of $A$ under $x \mapsto cx$. Apply (4) and (2).
:::

The union of two convex sets need not be convex: two disjoint discs are an example. The complement of a convex set need not be convex either: the complement of a disc is an example.

## A catalogue of convex sets

The following sets come back in every chapter of this volume.

1. Hyperplanes and half-spaces. Let $a \ne 0$ and $\beta \in \mathbb{R}$. The [[hyperplane|hyperplane]] $\{ x : \langle a, x \rangle = \beta \}$ and the closed half-space $\{ x : \langle a, x \rangle \le \beta \}$ are convex: if $\langle a, x \rangle \le \beta$ and $\langle a, y \rangle \le \beta$, then $\langle a, (1 - t) x + t y \rangle \le (1 - t) \beta + t \beta = \beta$. The open half-space with $<$ is convex in the same way. By @prop:cvxs-operations the set $\{ x : Ax \le b \}$ of all solutions of finitely many linear inequalities is convex. Here and below an inequality between vectors holds entry by entry. The diet region of @eq:cvxs-diet is such a set, the intersection of five half-planes. It is unbounded, so it is not a polygon, but its part below a line $x + y = s$ with $s \ge 6$ is a [[convex-polygon|convex polygon]].
2. Norm balls. Let $\lVert \cdot \rVert$ be any [[norm|norm]] on $\mathbb{R}^n$ (@def:rn-norm). The ball $\{ x : \lVert x - c \rVert \le r \}$ is convex: if $\lVert x - c \rVert \le r$ and $\lVert y - c \rVert \le r$, the triangle inequality gives
$$ \lVert (1 - t) x + t y - c \rVert \le (1 - t) \lVert x - c \rVert + t \lVert y - c \rVert \le r . $$
For the 1-norm the unit ball is the diamond, for the max norm it is the square, and for the Euclidean norm it is the disc.
3. The standard simplex. The set
$$ \Delta_n = \{ x \in \mathbb{R}^n : x \ge 0 , \ x_1 + \dots + x_n = 1 \} $$ {#eq:cvxs-simplex}
is the intersection of $n$ half-spaces and one hyperplane. Its points are the probability vectors on $n$ outcomes, and also the weights of the convex combinations of $n$ points. Each $x \in \Delta_n$ is the convex combination $\sum_i x_i e_i$ of the unit vectors.
4. Ellipsoids. Let $A$ be an invertible $n \times n$ matrix and $c \in \mathbb{R}^n$. The set $E = \{ c + Au : \lVert u \rVert \le 1 \}$ is the image of the Euclidean unit ball under an affine map, so it is convex. With $P = A A^{\mathsf T}$, which is positive definite, $E = \{ x : (x - c)^{\mathsf T} P^{-1} (x - c) \le 1 \}$, since $u = A^{-1}(x - c)$ and $\lVert u \rVert^2 = (x - c)^{\mathsf T} (A A^{\mathsf T})^{-1} (x - c)$.
5. The second-order cone. The set
$$ \mathcal{Q}_n = \{ (x, t) \in \mathbb{R}^{n} \times \mathbb{R} : \lVert x \rVert \le t \} $$ {#eq:cvxs-soc}
is convex: if $\lVert x \rVert \le t$ and $\lVert y \rVert \le s$, then $\lVert (1 - \lambda) x + \lambda y \rVert \le (1 - \lambda) t + \lambda s$. For $n = 2$ it is the solid cone of ice cream over the disc, drawn in @fig:cvxs-cones. Its name comes from the constraint $\lVert x \rVert \le t$, which is the same as $x^{\mathsf T} x \le t^2$ with $t \ge 0$, a constraint of the second order.
6. The positive semidefinite cone. Let $\mathbb{S}^n$ be the space of symmetric $n \times n$ matrices, and $\mathbb{S}^n_+$ the set of its [[positive-semidefinite|positive semidefinite]] matrices, those with $v^{\mathsf T} X v \ge 0$ for all $v$ (@def:positive-semidefinite). For each $v$ the condition $v^{\mathsf T} X v \ge 0$ is a linear inequality in the entries of $X$, so $\mathbb{S}^n_+$ is an intersection of half-spaces of $\mathbb{S}^n$, one for each $v$, and it is convex by @prop:cvxs-operations. For $n = 2$ the matrix with the rows $(a, b)$ and $(b, c)$ is positive semidefinite exactly when $a \ge 0$, $c \ge 0$ and $ac \ge b^2$.

The last two sets are cones in the sense of @sec:cvxs-cones, and the last one is cut out by infinitely many half-spaces. @exr:cvxs-psd-not-polyhedral shows that finitely many half-spaces cannot cut it out.

## Interior and closure

A convex set can be open, closed or neither. Its [[interior|interior]] and its [[closure|closure]] are again convex, and the reason is a lemma on segments that the later sections use.

::: lemma lem:cvxs-segment (The segment principle)
Let $C \subseteq \mathbb{R}^n$ be convex, let $x$ be an interior point of $C$, and let $y \in \overline{C}$. Then every point $(1 - t) x + t y$ with $0 \le t < 1$ is an interior point of $C$.
:::

::: proof
Let $B(x, r) \subseteq C$ be an open ball, and let $z = (1 - t) x + t y$ with $0 \le t < 1$. If $t = 0$, then $z = x$. Let $t > 0$. Since $y$ is in the closure, there is $y' \in C$ with $\lVert y - y' \rVert < (1 - t) r / (2t)$. We show that the ball $B(z, (1 - t) r/2)$ lies in $C$. Let $w$ be in it, and put $x' = (w - t y')/(1 - t)$, so that $w = (1 - t) x' + t y'$. Then
$$ \lVert x' - x \rVert = \frac{\lVert w - z + t (y - y') \rVert}{1 - t} \le \frac{\lVert w - z \rVert + t \lVert y - y' \rVert}{1 - t} < \frac{(1 - t) r/2 + (1 - t) r/2}{1 - t} = r . $$
So $x' \in B(x, r) \subseteq C$, and $w$ is on the segment $[x', y']$ between two points of $C$. Hence $w \in C$.
:::

If $x, y \in \operatorname{int} C$, the lemma puts the whole segment $[x, y]$ in $\operatorname{int} C$, so the interior is convex. If $x_k \to x$ and $y_k \to y$ with $x_k, y_k \in C$, then $(1 - t) x_k + t y_k \in C$ tends to $(1 - t) x + t y$, so the closure is convex. The lemma also shows that a convex set with a nonempty interior has the same closure as its interior: each $y \in \overline{C}$ is the limit of the points $(1 - t) x + t y$ of $\operatorname{int} C$ as $t \to 1$.

::: check chk:cvxs-sets
1. Write $(2, 1)$ as a convex combination of $(0, 0)$, $(4, 0)$ and $(0, 4)$.
2. Is the set $\{ (x, y) : y \ge x^2 \}$ convex? Is $\{ (x, y) : y \le x^2 \}$?
3. Let $C = \{ x \in \mathbb{R}^2 : \lVert x \rVert \le 1 \}$ and $F(x) = (2x_1, x_2)$. Describe $F(C)$ and $F^{-1}(C)$, and check that both are convex.
:::
