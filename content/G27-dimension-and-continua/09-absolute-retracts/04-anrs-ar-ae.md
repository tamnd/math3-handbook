---
title: Retracts and extensors are the same
---

Each metric space sits as a closed set in a convex set of a normed space. With Dugundji's theorem, this embedding turns retractions into extensions.

For a set $T$, let $\ell^\infty(T)$ be the vector space of the bounded functions $u \colon T \to \mathbb{R}$, with the norm $\lVert u \rVert = \sup_{t \in T} |u(t)|$. Let $(Y, d)$ be a nonempty metric space and fix a point $x_0 \in Y$. For $x \in Y$ let $j(x) \colon Y \to \mathbb{R}$ be the function
$$ j(x)(z) = d(x, z) - d(x_0, z) \qquad (z \in Y) . $$
By the triangle inequality $|j(x)(z)| \le d(x, x_0)$, so $j(x) \in \ell^\infty(Y)$. The map $j \colon Y \to \ell^\infty(Y)$ is the **Kuratowski-Wojdysławski embedding**. Kuratowski used the distance functions to embed metric spaces isometrically [@kuratowski1935], and Wojdysławski added the convex set [@wojdyslawski1939].

::: theorem thm:anrs-ar-ae (Retracts and extensors) {lean="none: Mathlib has no absolute retracts or extensors; the tie waits for Math3/G27/Ch09Retracts.lean"}
Let $(Y, d)$ be a metric space.

1. If $Y$ is nonempty, then $j$ is an isometric embedding of $Y$ into $\ell^\infty(Y)$, and $j(Y)$ is closed in the convex set $\operatorname{conv} j(Y)$.
2. $Y$ is an AR exactly when it is an AE.
3. $Y$ is an ANR exactly when it is an ANE.
:::

::: proof
*Part 1.* Let $x, y \in Y$. For each $z$, $|j(x)(z) - j(y)(z)| = |d(x, z) - d(y, z)| \le d(x, y)$, and at $z = y$ the value is $d(x, y)$. So $\lVert j(x) - j(y) \rVert = d(x, y)$, and $j$ is an isometry onto its image. In particular $j$ is a homeomorphism onto $j(Y)$.

Let $u \in \operatorname{conv} j(Y)$ be a limit of points $j(x_n)$. Write $u = \sum_{i=1}^k \lambda_i j(y_i)$ with $\lambda_i > 0$ and $\sum_i \lambda_i = 1$. At the point $z = x_n$ we have $j(x_n)(x_n) = -d(x_0, x_n)$ and $u(x_n) = \sum_i \lambda_i d(y_i, x_n) - d(x_0, x_n)$. So
$$ \sum_{i=1}^k \lambda_i \, d(y_i, x_n) = | u(x_n) - j(x_n)(x_n) | \le \lVert u - j(x_n) \rVert \to 0 . $$
Each $\lambda_i$ is positive, so $x_n \to y_i$ for each $i$. A sequence has at most one limit, so all the $y_i$ are one point $y$, and $u = j(y) \in j(Y)$. So $j(Y)$ is closed in $\operatorname{conv} j(Y)$.

*Part 2.* Let $Y$ be an AE. Let $Y' \subseteq X$ be closed and let $h \colon Y' \to Y$ be a homeomorphism. Then $h$ extends to $H \colon X \to Y$, and $h^{-1} \circ H \colon X \to Y'$ is a retraction. So $Y$ is an AR.

Conversely let $Y$ be an AR. Then $Y$ is not empty (@sec:anrs-definitions). Let $C = \operatorname{conv} j(Y)$. This is a metric space, and by part 1 the set $j(Y)$ is a closed copy of $Y$ in $C$. So there is a retraction $r \colon C \to j(Y)$. Now let $A \subseteq X$ be closed and let $f \colon A \to Y$ be a map. If $A = \emptyset$, a constant map extends $f$. Otherwise @thm:anrs-dugundji gives a map $G \colon X \to \ell^\infty(Y)$ with $G = j \circ f$ on $A$ and $G(X) \subseteq \operatorname{conv} j(f(A)) \subseteq C$. Then $F = j^{-1} \circ r \circ G$ is a map $X \to Y$, and for $a \in A$ we get $F(a) = j^{-1}(r(j(f(a)))) = f(a)$.

*Part 3.* Let $Y$ be an ANE, and let $Y'$ and $h$ be as in part 2. Then $h$ extends to $H \colon U \to Y$ on an open set $U \supseteq Y'$, and $h^{-1} \circ H$ retracts $U$ onto $Y'$.

Conversely let $Y$ be an ANR, and let $A \subseteq X$ be closed and $f \colon A \to Y$ a map. If $A$ is empty, take $U = \emptyset$. Otherwise $Y$ is not empty, and with $C$ as in part 2 there is an open set $W$ of $C$ with $j(Y) \subseteq W$ and a retraction $r \colon W \to j(Y)$. Take $G \colon X \to C$ as in part 2. The set $U = G^{-1}(W)$ is open in $X$, and it contains $A$, since $G(A) = j(f(A)) \subseteq W$. On $U$ the map $F = j^{-1} \circ r \circ G$ extends $f$.
:::

::: example ex:anrs-two-points (Two points)
Let $Y = \{ p, q \}$ with $d(p, q) = 1$, and take $x_0 = p$. A function on $Y$ is the pair $(u(p), u(q))$, so $\ell^\infty(Y)$ is the plane $\mathbb{R}^2$ with the norm $\max(|u_1|, |u_2|)$. The formula gives
$$ j(p) = (0, 0) , \qquad j(q) = (d(q, p) - d(p, p), \, d(q, q) - d(p, q)) = (1, -1) . $$
The distance between them is $\max(1, 1) = 1 = d(p, q)$. The hull $\operatorname{conv} j(Y)$ is the segment from $(0, 0)$ to $(1, -1)$, and $j(Y)$ is its two end points. The segment is connected, so no retraction of it onto its end points exists, and $Y$ is not an AR. It is an ANR: the two half-open halves of the segment form an open set, and each half retracts onto its end point.
:::

The set $j(Y)$ need not be closed in the whole space $\ell^\infty(Y)$. The space $\ell^\infty(Y)$ is complete, so a closed set of it is complete. For $Y = (0, 1)$ the image $j(Y)$ is an isometric copy of a space that is not complete. This is why the theorem works in $\operatorname{conv} j(Y)$.

The proof of part 3 shows more. Each ANR $Y$ is homeomorphic to a retract of an open set of a convex set of a normed space, namely $j(Y) \subseteq W \subseteq C$. @sec:anrs-examples proves the converse, and later proofs use the open set $W$ many times. From now on we use the two descriptions of each class freely.

::: check chk:anrs-ar-ae
1. In @ex:anrs-two-points take $x_0 = q$ in place of $p$. What are $j(p)$ and $j(q)$?
2. Is the compact set $K = \{ 0 \} \cup \{ 1/n : n \ge 1 \}$ of $\mathbb{R}$ an AE?
3. In the proof of part 3, why is $U$ allowed to be empty when $A$ is empty?
:::
