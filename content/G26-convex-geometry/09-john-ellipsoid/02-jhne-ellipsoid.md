---
title: The ellipsoid of largest volume
---

## Ellipsoids

Let $\mathcal{E} = MB + b$ be an ellipsoid with an invertible matrix $M$. The matrix $MM^T$ is positive definite, so the spectral theorem (@thm:spectral-real) gives a positive definite square root $A = (MM^T)^{1/2}$. The matrix $Q = A^{-1}M$ has $QQ^T = A^{-1} M M^T A^{-1} = I$, so $Q$ is orthogonal and $QB = B$. Hence $MB = AQB = AB$. So we may always write
$$ \mathcal{E} = AB + b = \{ x : |A^{-1}(x - b)| \le 1 \} , \qquad A \text{ positive definite}, $$
and then $\operatorname{vol}(\mathcal{E}) = \kappa_n \det A$ (@thm:det-volume). For $y \in B$ and a vector $u$ we have $\langle Ay + b, u \rangle = \langle y, Au \rangle + \langle b, u \rangle \le |Au| + \langle b, u \rangle$, with equality for $y = Au/|Au|$ when $Au \ne 0$. So
$$ h_{\mathcal{E}}(u) = |Au| + \langle b, u \rangle . $$ {#eq:jhne-support}
The same formula holds when $A$ is only positive semidefinite, and then $AB + b$ is a flat convex body. By @prop:cbod-support-rules, $AB + b \subseteq K$ holds if and only if $|Au| + \langle b, u \rangle \le h_K(u)$ for all $u \in S^{n-1}$.

## The determinant

The proof of uniqueness rests on a property of the determinant.

::: lemma lem:jhne-det-concave (Minkowski's inequality for determinants) {lean="none: Mathlib has Matrix.det and Matrix.PosSemidef, and no inequality for the determinant of a sum"}
Let $A$ and $C$ be positive semidefinite $n \times n$ matrices. Then
$$ \det(A + C)^{1/n} \ge (\det A)^{1/n} + (\det C)^{1/n} . $$
If $A$ is positive definite, equality holds only if $C = tA$ for some $t \ge 0$.
:::

::: proof
If $\det A = \det C = 0$, the right side is $0$ and $\det(A + C) \ge 0$. Otherwise we may exchange $A$ and $C$ and assume that $A$ is positive definite. Let $S = A^{1/2}$, positive definite. The matrix $S^{-1} C S^{-1}$ is positive semidefinite, so it has eigenvalues $\lambda_1, \dots, \lambda_n \ge 0$ (@thm:spectral-real). Since $A + C = S(I + S^{-1}CS^{-1})S$, the product rule (@thm:det-product) gives
$$ \det(A + C) = \det A \prod_{i=1}^n (1 + \lambda_i) , \qquad \det C = \det A \prod_{i=1}^n \lambda_i . $$
Divide the claim by $(\det A)^{1/n} \prod_i (1 + \lambda_i)^{1/n}$. It becomes
$$ \prod_{i=1}^n \Big( \frac{1}{1 + \lambda_i} \Big)^{1/n} + \prod_{i=1}^n \Big( \frac{\lambda_i}{1 + \lambda_i} \Big)^{1/n} \le \frac{1}{n} \sum_{i=1}^n \frac{1}{1 + \lambda_i} + \frac{1}{n} \sum_{i=1}^n \frac{\lambda_i}{1 + \lambda_i} = 1 , $$
where the inequality is the inequality of the means (@prop:lag-am-gm) for each product. For equality, if some $\lambda_i = 0$, then the second product is $0$, and the first one equals $1$ only if all $\lambda_i = 0$, so $C = 0$. If all $\lambda_i > 0$, equality in the means forces $\lambda_1 = \dots = \lambda_n = t$. Then $S^{-1} C S^{-1} = tI$ and $C = tA$.
:::

## Existence and uniqueness

::: theorem thm:jhne-ellipsoid (The largest ellipsoid) {lean="none: Mathlib has no ellipsoids of largest volume"}
Let $K \subseteq \mathbb{R}^n$ be a convex body with interior points. There is exactly one ellipsoid of largest volume in $K$. It is the **John ellipsoid** $\mathcal{E}_K$ of $K$.
:::

The plan of the proof:

1. The pairs $(A, b)$ with $A$ positive semidefinite and $AB + b \subseteq K$ form a convex compact set, and $\det A$ has a positive largest value on it.
2. Two largest ellipsoids have the same matrix $A$, by @lem:jhne-det-concave.
3. If their centers differ, the hull of the two contains a larger ellipsoid.

::: proof
*Step 1.* Let $\mathcal{P}$ be the set of pairs $(A, b)$ of a symmetric positive semidefinite matrix $A$ and a vector $b$ with $|Au| + \langle b, u \rangle \le h_K(u)$ for all $u \in S^{n-1}$. By @eq:jhne-support these are the pairs with $AB + b \subseteq K$. The set $\mathcal{P}$ is convex, since the norm is convex and the positive semidefinite matrices form a convex cone. It is closed, since each condition is continuous in $(A, b)$ and $x^T A x \ge 0$ is a closed condition for each $x$. Let $K \subseteq RB$. For $(A, b) \in \mathcal{P}$ the point $b$ lies in $K$, so $|b| \le R$, and $|Au| \le h_K(u) - \langle b, u \rangle \le 2R$ for each unit vector $u$. So $\mathcal{P}$ is bounded, and it is compact (@thm:heine-borel). The function $\det$ is continuous, so it has a largest value $D$ on $\mathcal{P}$ (@thm:extreme-value-rn). Since $K$ has an interior point $z$, some ball $z + rB$ lies in $K$, and $(rI, z) \in \mathcal{P}$ gives $D \ge r^n > 0$. A pair with $\det A = D$ has $A$ positive definite, so it gives an ellipsoid. Each ellipsoid in $K$ is $AB + b$ with $(A, b) \in \mathcal{P}$, and its volume is $\kappa_n \det A \le \kappa_n D$. So a largest ellipsoid exists.

*Step 2.* Let $(A_1, b_1)$ and $(A_2, b_2)$ in $\mathcal{P}$ both have the determinant $D$. Their midpoint $(A, b)$ lies in $\mathcal{P}$, and @lem:jhne-det-concave gives
$$ (\det A)^{1/n} \ge \det(A_1/2)^{1/n} + \det(A_2/2)^{1/n} = D^{1/n} . $$
Since $D$ is the largest value, equality holds, so $A_2 = tA_1$ for some $t \ge 0$. Equal determinants give $t = 1$.

*Step 3.* So $A_1 = A_2 = A$. Suppose that $b_1 \ne b_2$. The set $K$ is convex, so it contains the hull $H$ of $AB + b_1$ and $AB + b_2$. Let $m = (b_1 + b_2)/2$ and $w = A^{-1}(b_2 - b_1)/2 \ne 0$. The map $L(x) = A^{-1}(x - m)$ carries $H$ to the hull of $B - w$ and $B + w$, and this hull contains $B + [-w, w]$, since $y + tw = \frac{1 - t}{2}(y - w) + \frac{1 + t}{2}(y + w)$ for $|t| \le 1$. Let $s = |w|$, $e = w/s$ and $F = I + s e e^T$, a positive definite matrix with $\det F = 1 + s$. For a unit vector $u$ let $a = |\langle u, e \rangle| \le 1$. Then
$$ h_{FB}(u)^2 = |Fu|^2 = (1 + s)^2 a^2 + 1 - a^2 \le (1 + sa)^2 = h_{B + [-w, w]}(u)^2 , $$
since the difference of the two sides is $2s(a - a^2) \ge 0$. So $FB \subseteq B + [-w, w]$ (@prop:cbod-support-rules), and $L^{-1}(FB) = AFB + m$ is an ellipsoid in $K$ with volume $\kappa_n (1 + s) \det A > \kappa_n D$. This is impossible, so $b_1 = b_2$.
:::

Step 3 is needed: the matrices agree, and still two positions can look possible. In the plane let $A = I$ and $b_{1,2} = (\mp 1/2, 0)$. The hull of the two discs is a stadium, and it contains the ellipse $x^2/(3/2)^2 + y^2 \le 1$ of the step with $s = 1/2$. Its area $3\pi/2$ is larger than the area $\pi$ of each disc, as @fig:jhne-two shows.

::: figure fig:jhne-two {fig=g26-jhne-two width=0.85}
Two unit discs with the centers $(\pm 1/2, 0)$, their hull, and the ellipse with the semi-axes $3/2$ and $1$ in the hull. The ellipse has the larger area $3\pi/2$.
:::

The theorem has two quick consequences. Let $T$ be an invertible affine map. It carries the ellipsoids in $K$ onto the ellipsoids in $TK$ and multiplies each volume by $|\det T|$, so
$$ \mathcal{E}_{TK} = T \mathcal{E}_K . $$ {#eq:jhne-affine}
So there is an affine image of $K$ with $\mathcal{E}_K = B$: take $T(x) = A^{-1}(x - b)$ for $\mathcal{E}_K = AB + b$. If $K = -K$, then $-\mathcal{E}_K$ is an ellipsoid in $K$ with the same volume, so $-\mathcal{E}_K = \mathcal{E}_K$, and the center of $\mathcal{E}_K$ is $0$.

## The least ellipsoid

Here an ellipsoid is $\{ x : |Ax - b| \le 1 \}$ with $A$ positive definite. It is $A^{-1}(B + b)$, with volume $\kappa_n / \det A$. Each ellipsoid has this form. Indeed, write $MB + c$ with $M = PQ$, $P$ positive definite and $Q$ orthogonal, as above. Then $|M^{-1}(x - c)| = |P^{-1}(x - c)|$, so $A = P^{-1}$ and $b = P^{-1}c$.

::: corollary cor:jhne-lowner (The least ellipsoid) {lean="none: Mathlib has no ellipsoids of least volume"}
Let $K \subseteq \mathbb{R}^n$ be a convex body with interior points. There is exactly one ellipsoid of least volume that contains $K$. It is the **Löwner ellipsoid** of $K$.
:::

::: proof
Let $\mathcal{Q}$ be the set of pairs $(A, b)$, $A$ positive semidefinite, with $|Ax - b| \le 1$ for all $x \in K$. It is convex, since $(A, b) \mapsto |Ax - b|$ is convex for each $x$, and it is closed. Let $z + rB \subseteq K$. For a unit vector $u$, the points $z \pm ru$ give $|2rAu| \le |A(z + ru) - b| + |A(z - ru) - b| \le 2$, so $|Au| \le 1/r$, and $|b| \le |Az| + 1 \le |z|/r + 1$. So $\mathcal{Q}$ is compact, and $\det$ has a largest value $D$ on it. If $K \subseteq RB$, then $(I/R, 0) \in \mathcal{Q}$, so $D > 0$. The ellipsoids around $K$ are the sets of the pairs in $\mathcal{Q}$ with $A$ positive definite, and the least volume belongs to the largest $\det A$. So a least ellipsoid exists.

Let $(A_1, b_1)$ and $(A_2, b_2)$ both have $\det = D$. As in step 2 above, the midpoint and @lem:jhne-det-concave give $A_1 = A_2 = A$. Suppose that $b_1 \ne b_2$ and let $b = (b_1 + b_2)/2$. For $x \in K$ the vectors $p = Ax - b_1$ and $q = Ax - b_2$ are different with $|p|, |q| \le 1$. Then $|p + q|^2 = 2|p|^2 + 2|q|^2 - |p - q|^2 < 4$, so $|Ax - b| = |p + q|/2 < 1$. The continuous function $x \mapsto |Ax - b|$ has a largest value $\rho < 1$ on the compact set $K$, and $\rho > 0$. Then $(A/\rho, b/\rho) \in \mathcal{Q}$ with $\det = D/\rho^n > D$. This is impossible, so $b_1 = b_2$.
:::

The corollary is not the theorem for the polar body. Polarity needs a center, and for a body that is not symmetric no point serves both ellipsoids in general. For $K = -K$ both ellipsoids have the center $0$, and then they are polar to each other in a precise sense (@exr:jhne-polar-ellipsoids).

::: check chk:jhne-ellipsoid

1. Write the ellipse $\{ (x, y) : x^2 + xy + y^2 \le 1 \}$ as $AB$ with $A$ positive definite, and find its area.
2. Check @lem:jhne-det-concave for $A = \operatorname{diag}(1, 4)$ and $C = \operatorname{diag}(4, 1)$.
3. Why is the John ellipsoid of the square $[-1, 1]^2$ centered at $0$?
:::
