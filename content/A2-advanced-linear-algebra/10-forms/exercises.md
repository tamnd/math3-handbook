---
title: Exercises
---

::: exercise exr:form-matrix-change {level=1}
Let $B(x, y) = x_1y_1 + 3x_1y_2 + x_2y_1 + 2x_2y_2$ on $\mathbb{R}^2$. Find the matrix $A$ of $B$ in the standard basis, and in the basis $w_1 = (1, 1)$, $w_2 = (1, -1)$. Is $B$ nondegenerate? Write $B$ as the sum of a symmetric form and an alternating form.
:::

::: exercise exr:form-diagonalize {level=1}
Use symmetric elimination to find an orthogonal basis and the diagonal matrix for each quadratic form on $\mathbb{Q}^3$. Give the signature of each as a real form.

1. $Q(x) = x_1^2 + 2x_1x_2 + 2x_2^2 + 4x_2x_3 + 5x_3^2$
2. $Q(x) = x_1x_2 + x_2x_3 + x_1x_3$
:::

::: exercise exr:form-classify {level=1}
Name each curve or surface.

1. $x^2 - 4xy + 4y^2 = 1$ in $\mathbb{R}^2$
2. $x^2 + 4xy + y^2 = 1$ in $\mathbb{R}^2$
3. $x^2 + 2xy + y^2 + z^2 = 1$ in $\mathbb{R}^3$
4. $xy + yz + zx = 1$ in $\mathbb{R}^3$
:::

::: exercise exr:form-mixed-hessian {level=1}
Classify the critical point at the origin of $f(x, y) = x^2 + 3xy + y^2$ and of $g(x, y) = x^2 - xy + y^2$. Both have positive coefficients of $x^2$ and $y^2$. Why is this not enough to decide?
:::

::: exercise exr:form-hermitian-2 {level=1}
Find the signatures of the Hermitian forms on $\mathbb{C}^2$ with the matrices $\begin{pmatrix} 2 & 1 + i \\ 1 - i & 1 \end{pmatrix}$ and $\begin{pmatrix} 0 & i \\ -i & 0 \end{pmatrix}$. Which of them is degenerate?
:::

::: exercise exr:form-perp-dim {level=2 lean=true}
Let $B$ be a nondegenerate symmetric or alternating form on a space $V$ of finite dimension, and let $W$ be a subspace. Prove that $\dim W + \dim W^\perp = \dim V$ and that $(W^\perp)^\perp = W$. Show that $V = W \oplus W^\perp$ exactly when $B$ restricted to $W$ is nondegenerate.
:::

::: lean exr:form-perp-dim
:::

::: exercise exr:form-quadratic-polynomial {level=2}
Prove that a map $Q : F^n \to F$ is a quadratic form in the sense of @def:form-quadratic-field exactly when $Q(x) = \sum_{i \le j} c_{ij}x_ix_j$ for some numbers $c_{ij}$ in $F$. Your proof should work in characteristic 2 too. Express $c_{ij}$ through $Q$ and $B_Q$.
:::

::: exercise exr:form-two-squares {level=2}
Let $p$ be an odd prime. Show that the set of squares $a^2$ in $\mathbb{F}_p$ has $(p + 1)/2$ elements. Deduce that for every $c$ in $\mathbb{F}_p$ there are $a$ and $b$ with $a^2 + b^2 = c$. Is the same true in $\mathbb{F}_2$?
:::

::: exercise exr:form-jacobi-minors {level=2}
Let $A$ be a real symmetric $n \times n$ matrix whose leading principal minors $D_1, \dots, D_n$ are all nonzero, and put $D_0 = 1$. Show that @alg:form-inertia needs no repair and that its pivots are $d_k = D_k/D_{k-1}$. Deduce that $n_-$ is the number of sign changes in $D_0, D_1, \dots, D_n$. Use this to find the signature of $\begin{pmatrix} 2 & 1 & 0 \\ 1 & -1 & 1 \\ 0 & 1 & 3 \end{pmatrix}$.
:::

::: exercise exr:form-parabola {level=2}
Consider the conic $x^2 - 2xy + y^2 - 2x - 2y = 0$. Show that it has no center, that is, $Ax_0 = -b$ has no solution. Then use the coordinates $u = (x - y)/\sqrt2$ and $v = (x + y)/\sqrt2$ to show that it is a parabola. More generally, show that a conic with a matrix $A$ of signature $(1, 0)$ and no center is a parabola.
:::

::: exercise exr:form-symplectic-4 {level=2 compute=true}
Let $B$ be the alternating form on $F^4$ with the matrix $A = \begin{pmatrix} 0 & 1 & 0 & 1 \\ -1 & 0 & 1 & 0 \\ 0 & -1 & 0 & 1 \\ -1 & 0 & -1 & 0 \end{pmatrix}$. Find a symplectic basis by @alg:form-symplectic-basis for $F = \mathbb{Q}$ and for $F = \mathbb{F}_2$, and check both with `SymplecticBasis`. Compute the Pfaffian, and explain why the rank is 4 over $\mathbb{Q}$ but 2 over $\mathbb{F}_2$.
:::

::: exercise exr:form-count-conic {level=2 compute=true}
Write a program that counts the solutions of $x^2 + y^2 = 1$ and of $x^2 + y^2 = 0$ in $\mathbb{F}_p^2$ for the odd primes $p < 100$. Compare the first count with $p - (-1)^{(p-1)/2}$, and explain the second count with the isotropic lines of @fig:form-finite-conic.
:::

::: exercise exr:form-signature-stable {level=3}
Let $A$ be a real symmetric $n \times n$ matrix with $\det A \neq 0$. Prove that there is an $\varepsilon > 0$ such that every real symmetric $A'$ with $\lVert A' - A \rVert < \varepsilon$ has the same signature as $A$. Show by an example that this fails when $\det A = 0$.
:::

::: exercise exr:form-odd-skew {level=3 lean=true}
Let $F$ be a field with $1 + 1 \neq 0$, and let $A$ be an $n \times n$ matrix over $F$ with $A^{\mathsf T} = -A$ and $n$ odd. Prove that $\det A = 0$ without @thm:form-symplectic-basis. Show that the claim fails over $\mathbb{F}_2$, and explain why @thm:form-symplectic-basis still gives $\det A = 0$ there for alternating $A$.
:::

::: lean exr:form-odd-skew
:::

::: exercise exr:form-trace-signature {level=3}
On the real $n \times n$ matrices, let $B(X, Y) = \operatorname{tr}(XY)$. Show that $B$ is symmetric and nondegenerate, and that its signature is $(n(n + 1)/2, n(n - 1)/2)$. Compare with the form $\operatorname{tr}(X^{\mathsf T}Y)$.
:::

::: exercise exr:form-hermitian-real-part {level=3}
Let $H$ be a Hermitian form of signature $(n_+, n_-)$ on a complex space $V$ of dimension $n$, and let $S = \operatorname{Re}H$ and $\omega = \operatorname{Im}H$ be the forms on $V$ as a real space. Prove that $S$ has the signature $(2n_+, 2n_-)$, that $\omega$ is alternating, and that $\omega$ is nondegenerate exactly when $H$ is.
:::

::: exercise exr:form-witt-cancellation {level=4 source=witt1937}
Let $F$ be a field with $1 + 1 \neq 0$. For a nondegenerate quadratic form $Q$ on $V$ and a vector $v$ with $Q(v) \neq 0$, the reflection is $s_v(x) = x - \frac{2B(v, x)}{Q(v)}v$. Show that $s_v$ keeps $Q$. Then prove Witt's cancellation theorem: if $Q_1 \perp Q$ is equivalent to $Q_2 \perp Q$, and the three forms $Q_1$, $Q_2$ and $Q$ are nondegenerate, then $Q_1$ is equivalent to $Q_2$. Here $\perp$ is the sum of forms on a direct sum of spaces, with the two parts orthogonal.
:::

::: exercise exr:form-finite-field {level=4 source=serre1973}
Let $q$ be odd and let $F$ be the field with $q$ elements. Prove that two nondegenerate quadratic forms on $F^n$ are equivalent exactly when their determinants differ by a nonzero square factor. So for each $n \ge 1$ there are exactly two classes.
:::
