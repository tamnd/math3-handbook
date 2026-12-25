---
title: The shape of Sp(2n)
---

A path of symplectic matrices comes with each solution of a Hamiltonian system: the derivative of the flow along the solution. If the path closes up, how can we count its turns? For $n = 1$ the matrix turns the plane and also shears it. This section removes the shear, so that a unitary matrix is left, and counts the turns of its determinant.

## The polar form

::: theorem thm:slin-polar (Polar form of a symplectic matrix) {lean="none: needs powers of positive matrices inside the symplectic group"}
Each $P \in \operatorname{Sp}(2n)$ is $P = US$ with $U \in U(n)$ and a matrix $S \in \operatorname{Sp}(2n)$ that is symmetric and positive definite. The factors are unique. The map
$$ (P, t) \mapsto P\,(P^{\mathsf T}P)^{-t/2} , \qquad 0 \le t \le 1 , $$ {#eq:slin-retraction}
is a deformation retraction of $\operatorname{Sp}(2n)$ onto $U(n)$ (@def:htpy-deformation-retraction).
:::

::: proof
The matrix $M = P^{\mathsf T}P$ is symmetric, positive and symplectic. By @eq:slin-matrix-tests $M^{-1} = J_0^{-1}MJ_0$. Take the power $t$ of both sides. The matrix $J_0$ is orthogonal, so $J_0^{-1}M^tJ_0$ is the power $t$ of the right side, and $J_0^{-1}M^tJ_0 = M^{-t}$. So $M^t$ is symplectic for each real $t$. Put $S = M^{1/2}$ and $U = PS^{-1}$. Then $U$ is symplectic, and $U^{\mathsf T}U = S^{-1}MS^{-1} = I$. By @prop:slin-unitary $U \in U(n)$. If $P = US$ in any such way, then $P^{\mathsf T}P = S^2$, so $S$ is the unique positive root and $U$ is unique.

The matrix @eq:slin-retraction is symplectic for each $t$. It is $P$ for $t = 0$ and $U$ for $t = 1$, and it is $P$ for all $t$ if $P \in U(n)$. It remains to see that $(M, t) \mapsto M^t = e^{t\log M}$ is continuous. The exponential map from the symmetric matrices to the positive ones is a continuous bijection. On a set of matrices $M$ whose eigenvalues lie in $[1/c, c]$ the logarithm has the norm $\log c$ at most. So if $M_k \to M$, the matrices $\log M_k$ are bounded, and each limit point $K$ has $e^K = M$. So $\log M_k \to \log M$.
:::

The theorem writes $\operatorname{Sp}(2n)$ as a product of $U(n)$ and the space of the logarithms $\log S$. These are the symmetric matrices of $\mathfrak{sp}(2n)$, a vector space of dimension $n(2n + 1) - n^2 = n(n + 1)$. For $n = 1$ this is a circle times a plane, an open solid torus (@fig:slin-polar).

::: figure fig:slin-polar {fig=g16-slin-polar width=0.95}
The group $\operatorname{Sp}(2)$. (a) An open solid torus: the angle around it belongs to $U$, and the place in the cross section belongs to $S$. The colored core is the circle $U(1)$, and the arrow is the path @eq:slin-retraction of one matrix. (b) The shear $(q, p) \mapsto (q + p, p)$. It sends the unit circle to the ellipse. The arrows are the images of the two basis vectors under $U$ and under $P$.
:::

::: example ex:slin-shear-polar (The polar form of a shear)
Let $P = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$. Then
$$ P^{\mathsf T}P = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix} , \qquad S = \frac{1}{\sqrt5}\begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix} , \qquad U = \frac{1}{\sqrt5}\begin{pmatrix} 2 & 1 \\ -1 & 2 \end{pmatrix} . $$
So $U$ is the clockwise rotation by $\arctan\frac12 = 26.57$ degrees. The eigenvalues of $S$ are $1.618$ and $.618$, with the product $1$.
:::

## Loops of unitary matrices

A deformation retraction induces an isomorphism of fundamental groups (@lem:htpy-deformation-equivalence, @thm:fgrp-homotopy-invariance). So we need the group $\pi_1(U(n))$. Let $\det \colon U(n) \to S^1$ be the complex determinant.

::: theorem thm:slin-pi1 (Loops in the unitary group) {lean="none: Mathlib does not have the fundamental group of the unitary group"}
Let $n \ge 1$. The group $U(n)$ is connected, and the determinant induces an isomorphism $\pi_1(U(n), I) \to \pi_1(S^1, 1) \cong \mathbb{Z}$. So $\operatorname{Sp}(2n)$ is connected, and $\pi_1(\operatorname{Sp}(2n), I) \cong \mathbb{Z}$.
:::

::: proof
By @thm:spec-complex a unitary matrix is $VDV^{-1}$ with $V$ unitary and $D = \operatorname{diag}(e^{i\theta_1}, \dots, e^{i\theta_n})$. The path with the angles $t\theta_j$ joins $I$ to it. The loop $\operatorname{diag}(e^{2\pi it}, 1, \dots, 1)$ has the determinant $e^{2\pi it}$, so the homomorphism is onto. For $n = 1$ it is the identity. Let $n \ge 2$, let the theorem hold for $n - 1$, and let $\gamma$ be a loop at $I$ such that $\det\gamma$ has the degree $0$. We show that $\gamma$ is homotopic to a constant loop.

*Step 1: a smooth loop.* By @cor:sw-trigonometric there is a matrix $\beta(t)$ of trigonometric polynomials with $\lVert \beta(t) - \gamma(t) \rVert < 1$ for all $t$. For $0 \le s \le 1$ the matrix $B = (1 - s)\gamma + s\beta$ is at a distance less than $1$ from a unitary matrix, so $Bx \ne 0$ for $x \ne 0$. Let $\gamma_s(t) = B(B^*B)^{-1/2}$ be its unitary part. Then $\gamma_s(0)^{-1}\gamma_s(t)$ is a homotopy of loops at $I$ from $\gamma$ to a loop that is smooth, because the square root is smooth (see the proof of @prop:slin-polar-structure). So we may assume that $\gamma$ is smooth.

*Step 2: a missed point.* The first column $c(t)$ of $\gamma(t)$ is a smooth loop at $e_1$ in the sphere $S^{2n-1}$, and $2n - 1 \ge 3$. Each value of $c$ is a critical value. By @thm:pou-sard there is a point $a$ of the sphere that $c$ misses.

*Step 3: a section.* For a unit vector $x \ne a$ in $\mathbb{C}^n$ let
$$ T_xy = y - \frac{\langle y, a - x \rangle}{\langle a, a - x \rangle}\,(a - x) , $$ {#eq:slin-section}
with the Hermitian product. The denominator $k = 1 - \langle a, x \rangle$ is not $0$, because $x \ne a$. We have $T_xa = x$. With $d = a - x$ and $|d|^2 = 2\operatorname{Re}k$ we get
$$ |T_xy|^2 = |y|^2 - |\langle y, d \rangle|^2\Bigl( \frac{2\operatorname{Re}k}{|k|^2} - \frac{|d|^2}{|k|^2} \Bigr) = |y|^2 . $$
So $T_x$ is unitary, and it depends continuously on $x$. Then $\sigma(x) = T_xT_{e_1}^{-1}$ is unitary with the first column $x$, and $\sigma(e_1) = I$.

*Step 4: the induction.* The matrix $\sigma(c(t))^{-1}\gamma(t)$ is unitary and fixes $e_1$. So it is a block matrix with the blocks $1$ and $\gamma'(t)$, where $\gamma'$ is a loop at $I$ in $U(n - 1)$. The sphere without $a$ is homeomorphic to $\mathbb{R}^{2n-1}$, so $c$ is homotopic to the constant loop at $e_1$ inside it. If $c_s$ is this homotopy, then $\sigma(c_s)$ times the block matrix is a homotopy from $\gamma$ to the block matrix. The determinant of $\gamma'$ has the degree $0$ too. By the induction $\gamma'$ is homotopic to a constant loop, and so is $\gamma$.

The statement on $\operatorname{Sp}(2n)$ follows from @thm:slin-polar.
:::

## The index of a loop

::: definition def:slin-maslov-loop (Maslov index of a loop of matrices)
Let $P \colon [0, 1] \to \operatorname{Sp}(2n)$ be a loop, and let $P(t) = U(t)S(t)$ be the polar form. The **Maslov index** $\mu(P)$ is the degree of the loop $t \mapsto \det U(t)$ in $S^1$.
:::

Two loops in $\operatorname{Sp}(2n)$ are homotopic through loops exactly if they have the same index. For loops at $I$ this is @thm:slin-pi1, and a path from $P(0)$ to $I$ in the connected group moves any loop to a loop at $I$. For the pointwise product of two loops,
$$ \mu(PQ) = \mu(P) + \mu(Q) . $$ {#eq:slin-index-product}
Indeed, @eq:slin-retraction for $P$ and for $Q$ gives a homotopy from $PQ$ to the product of the unitary parts, and the determinant is multiplicative.

The loop $e^{2\pi it}$ in $\operatorname{Sp}(2)$ has the index $1$. The flow of $\pi|z|^2$ for $0 \le t \le 1$ is the loop $e^{-2\pi it}I$, and its index is $-n$. The minus sign comes from the sense of rotation, which is clockwise.

::: check chk:slin-topology
1. Which matrix is $S$ if $P$ is unitary? Which is $U$ if $P$ is symmetric and positive?
2. Find the index of the loop $\operatorname{diag}(e^{4\pi it}, e^{-2\pi it})$ in $U(2) \subset \operatorname{Sp}(4)$.
3. Let $P$ be a loop and $A \in \operatorname{Sp}(2n)$. Compare the indices of $P$, $AP$ and $P^{-1}$.
4. Why does the proof of @thm:slin-pi1 need $n \ge 2$ in Step 2?
:::
