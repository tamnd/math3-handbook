---
title: Three kinds of mapping classes
---

What happens if we apply a mapping class again and again? On the torus the trace gives the answer (@fig:mcgs-classes).

::: proposition prop:mcgs-torus-classes (Classes of the torus) {lean="none: not in Mathlib"}
Let $M \in \mathrm{SL}(2, \mathbb{Z})$ have the trace $t$, and let $M \neq \pm 1$.

1. If $|t| < 2$, then $M$ has the order $3$, $4$ or $6$ for $t = -1, 0, 1$.
2. If $|t| = 2$, then $\pm M$ is conjugate to $T_a^k$ with $k \neq 0$. So $M$ has infinite order and keeps one slope.
3. If $|t| > 2$, then $M$ has the eigenvalues $\pm\lambda, \pm\frac1\lambda$ with the sign of $t$, where $\lambda = \frac12(|t| + \sqrt{t^2 - 4}) > 1$ is irrational. No power $M^k$, $k \neq 0$, keeps a slope.
:::

::: proof
By the theorem of Cayley and Hamilton $M^2 = tM - 1$.

1. For $t = 0$ we get $M^2 = -1$. For $t = \mp 1$ we get $M^2 \pm M + 1 = 0$, so $M^3 = \pm 1$.
2. One of the matrices $\pm M$ has the eigenvalue $1$, with an eigenvector $v \in \mathbb{Z}^2$ whose entries have no common divisor. Some $N \in \mathrm{SL}(2, \mathbb{Z})$ sends $v$ to $\binom10$, and $N(\pm M)N^{-1}$ is a matrix of determinant $1$ that fixes $\binom10$.
3. The formula solves $x^2 - |t|x + 1 = 0$. Since $(|t| - 1)^2 < t^2 - 4 < t^2$, the root is irrational. If $M^k$ keeps a slope, it has an eigenvector in $\mathbb{Z}^2$ with the eigenvalue $\pm1$. But its eigenvalues are $\pm\lambda^k$ and $\pm\lambda^{-k}$.
:::

::: figure fig:mcgs-classes {fig=g17-mcgs-classes width=1.0}
The unit square and its image under three matrices. Left: $T_aT_b$ with trace $1$ and order $6$. Middle: $T_a$ with trace $2$, which keeps the slope $\frac10$. Right: $T_aT_b^{-1}$ with trace $3$. It stretches one direction by $2.618$ and shrinks the direction at right angles by the same factor.
:::

In the third case the map is $(x, y) \mapsto \pm(\lambda x, \lambda^{-1}y)$ in coordinates along the eigenvectors. On other surfaces we must allow a few exceptional points.

::: definition def:mcgs-pseudo-anosov (Pseudo-Anosov mapping class)
Let $S$ be closed. A flat structure on $S$ consists of a finite set $Q \subset S$ and of charts from $S \setminus Q$ to $\mathbb{R}^2$ whose changes have the form $v \mapsto \pm v + w$. Around a point of $Q$ the angle is $k\pi$ with $k \geq 3$, and at marked points also $k = 1$ or $k = 2$ is allowed. A **pseudo-Anosov mapping class** contains a homeomorphism that keeps $Q$ and has in the charts of one flat structure the form $(x, y) \mapsto \pm(\lambda x, \lambda^{-1}y) + w$ with $\lambda > 1$. The number $\lambda$ is its *stretch factor*.
:::

So the matrices with $|t| > 2$ are pseudo-Anosov classes of the torus, with the $\lambda$ of the proposition as stretch factor. For $T_aT_b^{-1}$ it is $\frac{3 + \sqrt5}2 = 2.618$.

::: example ex:mcgs-four-points (The sphere with four marked points)
The map $x \mapsto -x$ of $\mathbb{T}$ fixes the four points with $2x = 0$. The quotient is a sphere with four marked points, and $\mathbb{T}$ covers it twice outside these points. Let $\bar a$ and $\bar b$ be the images of the lines $v = \frac14$ and $u = \frac14$. They cross twice, and $i(\bar a, \bar b) = 2$. The preimage of $\bar a$ consists of the lines $v = \frac14$ and $v = \frac34$. So the twist $T_{\bar a}$ lifts to two twists about parallel curves. This lift has the form $(u, v) \mapsto (u + \varphi(v), v)$, where $\varphi$ is odd and $\varphi(v + 1) = \varphi(v) + 2$. Move $\varphi(v)$ on a segment to $2v$. All maps on the way commute with $x \mapsto -x$ and fix the four points, because $\varphi(0) = 0$ and $\varphi(\frac12) = 1$. So $T_{\bar a}$ is induced by $T_a^2$, and in the same way $T_{\bar b}$ by $T_b^2$. Hence $T_{\bar a}T_{\bar b}^{-1}$ is induced by $T_a^2T_b^{-2} = \begin{pmatrix} 5 & 2 \\ 2 & 1 \end{pmatrix}$. The charts of the torus give a flat structure on the sphere, with the angle $\pi$ at each of the four points. So this product is pseudo-Anosov, and its stretch factor is $3 + 2\sqrt2 = 5.828$.
:::

A mapping class $f$ is *periodic* if $f^k = 1$ for some $k \geq 1$. It is *reducible* if there is a nonempty finite set of disjoint, essential, pairwise not isotopic curves that $f$ permutes up to isotopy.

::: theorem thm:mcgs-nielsen-thurston (Nielsen, Thurston; stated) {lean="none: not in Mathlib"}
Let $S$ be closed and $\chi(S \setminus P) < 0$. Each class in $\operatorname{Mod}(S)$ is periodic, reducible or pseudo-Anosov. A pseudo-Anosov class is neither periodic nor reducible.
:::

Thurston announced this theorem with a geometric proof [@thurston1988]. The proofs use tools that we do not have, such as the space of hyperbolic structures on $S$ [@farbmargalit2012].

::: check chk:mcgs-classification
1. Which kind of class is $\begin{pmatrix} 3 & 2 \\ 4 & 3 \end{pmatrix}$? Compute its stretch factor.
2. Let $a, b$ be disjoint essential curves on $S_2$. Of which kind is $T_aT_b$?
:::
