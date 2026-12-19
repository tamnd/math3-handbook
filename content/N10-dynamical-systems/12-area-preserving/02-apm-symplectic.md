---
title: Symplectic matrices
---

The derivative of the map $T_K$ of @eq:apm-standard is
$$ DT_K(\theta, r) = \begin{pmatrix} 1 + K\cos\theta & 1 \\ K\cos\theta & 1 \end{pmatrix} , \qquad \det DT_K = 1 , \qquad \operatorname{tr} DT_K = 2 + K\cos\theta . $$ {#eq:apm-jacobian}
The determinant is fixed, but the trace varies from point to point. At a fixed point the trace decides how the orbits move nearby.

::: proposition prop:apm-standard-fixed (Fixed points of the standard map)
Let $0 < K < 2\pi$. On the torus $\mathbb{S} \times \mathbb{S}$ the map $T_K$ has exactly two fixed points, $(0, 0)$ and $(\pi, 0)$. The traces of $DT_K$ there are $2 + K$ and $2 - K$.
:::

::: proof
A fixed point needs $r + K\sin\theta \equiv r$ and $\theta + r + K\sin\theta \equiv \theta$ modulo $2\pi$. The second condition, with the first, gives $r \equiv 0$, and then $K\sin\theta$ is a multiple of $2\pi$. Since $|K\sin\theta| < 2\pi$, this means $\sin\theta = 0$. The traces come from @eq:apm-jacobian with $\cos 0 = 1$ and $\cos\pi = -1$.
:::

@fig:apm-trace shows the orbits of three linear maps of determinant $1$ that occur as these derivatives.

::: figure fig:apm-trace {fig=n10-apm-trace panels=3 width=1.0}
Orbits of $M = \begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix}$, $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$: the derivatives of $T_K$ at $(\pi, 0)$ for $K = 1$, at any point for $K = 0$, and at $(0, 0)$ for $K = 1$. (a)~The orbits hop round the ellipses $x^2 - xy + y^2 = c$, six steps to a turn. (b)~They move along the lines $y = c$. (c)~They run along the hyperbolas $x^2 - xy - y^2 = c$, in along one eigenvector and out along the other.
:::

::: definition def:apm-symplectic-matrix (Symplectic matrix)
A real $2m \times 2m$ matrix $M$ is a **symplectic matrix** if $M^{\mathsf T} J M = J$, that is, if $\omega(M\mathbf{u}, M\mathbf{w}) = \omega(\mathbf{u}, \mathbf{w})$ for all $\mathbf{u}$ and $\mathbf{w}$.
:::

The symplectic matrices form the [symplectic group]{.idx} of A2: if $M$ and $N$ keep $\omega$, so do $MN$ and $M^{-1}$. By @thm:form-symplectic-basis, every nondegenerate alternating form has a basis in which its matrix is $J$, so the condition does not depend on the choice of $\omega$ up to a change of basis. @lem:apm-flow-omega says that the derivatives of a Hamiltonian flow are symplectic.

In the plane the condition is the determinant. For a $2 \times 2$ matrix $M$ the matrix $M^{\mathsf T} J M$ is skew-symmetric, and its entry in row $1$ and column $2$ is $\omega(M\mathbf{e}_1, M\mathbf{e}_2) = \det M$. So $M^{\mathsf T} J M = (\det M) J$, and $M$ is symplectic exactly when $\det M = 1$. A map of the plane keeps area exactly when its derivative is symplectic at every point. In dimension $2m \ge 4$ the condition is stronger than $\det M = 1$: it says that the sum of the $m$ signed areas in @eq:apm-omega is kept.

::: theorem thm:apm-eigenvalues (Eigenvalues of symplectic matrices)
Let $M$ be a symplectic $2m \times 2m$ matrix.

1. $\det M = \pm 1$ and $M^{-1} = J^{-1} M^{\mathsf T} J$, so $M^{-1}$ is similar to $M^{\mathsf T}$.
2. If $\lambda$ is an eigenvalue of $M$, so are $1/\lambda$, $\bar\lambda$ and $1/\bar\lambda$, with the same multiplicity.
3. For $m = 1$ the eigenvalues are the roots of $\lambda^2 - t\lambda + 1$, with $t = \operatorname{tr} M$, and their product is $1$.
:::

::: proof
For $m = 1$: the characteristic polynomial of a $2 \times 2$ matrix is $\lambda^2 - t\lambda + \det M$, and $\det M = 1$. Its roots $\lambda_1, \lambda_2$ have $\lambda_1 \lambda_2 = 1$, and since the coefficients are real they are either real or a conjugate pair. The case $m \ge 2$ is @exr:apm-eigenvalues-proof.
:::

The value of $\det M$ is in fact $1$ for every $m$ [@arnold1989]; we do not need it.

::: definition def:apm-elliptic (Elliptic, parabolic and hyperbolic fixed points)
Let $\mathbf{p}$ be a fixed point of an area-preserving map $f$, and let $t = \operatorname{tr} Df(\mathbf{p})$. The point $\mathbf{p}$ is an **elliptic fixed point** if $|t| < 2$, a parabolic fixed point if $|t| = 2$, and a hyperbolic fixed point if $|t| > 2$. A periodic point of period $n$ has the type of the fixed point of $f^n$.
:::

The names come from the invariant curves of the linear map $M = Df(\mathbf{p})$, which @fig:apm-trace shows.

::: proposition prop:apm-trace (The trace decides the type)
Let $M$ be a real $2 \times 2$ matrix with $\det M = 1$ and $t = \operatorname{tr} M$. The quadratic form $Q(\mathbf{x}) = \omega(\mathbf{x}, M\mathbf{x})$ satisfies $Q(M\mathbf{x}) = Q(\mathbf{x})$, and its discriminant is $t^2 - 4$.

1. If $|t| < 2$, the eigenvalues are $e^{\pm i\beta}$ with $\cos\beta = t/2$ and $0 < \beta < \pi$. $Q$ is definite, and the orbits lie on the ellipses $Q = c$.
2. If $|t| = 2$, the only eigenvalue is $t/2 = \pm 1$, and $Q$ is the square of a linear form, up to sign, or $0$.
3. If $|t| > 2$, the eigenvalues are real, $\lambda$ and $1/\lambda$ with $|\lambda| > 1$. $Q$ is indefinite, and the orbits lie on the hyperbolas $Q = c$.
:::

::: proof
For $2 \times 2$ matrices, $\omega(M\mathbf{u}, M\mathbf{w}) = \det M \, \omega(\mathbf{u}, \mathbf{w}) = \omega(\mathbf{u}, \mathbf{w})$. So $Q(M\mathbf{x}) = \omega(M\mathbf{x}, M(M\mathbf{x})) = \omega(\mathbf{x}, M\mathbf{x}) = Q(\mathbf{x})$. With $M = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, $Q(x, y) = c x^2 + (d - a) xy - b y^2$, whose discriminant is $(d - a)^2 + 4bc = (a + d)^2 - 4(ad - bc) = t^2 - 4$. A form with negative discriminant is definite, one with positive discriminant is a product of two independent linear forms, and one with discriminant $0$ is $\pm$ a square or $0$. The eigenvalues come from part 3 of @thm:apm-eigenvalues.
:::

For the three matrices of @fig:apm-trace, $Q$ is $-(x^2 - xy + y^2)$, $-y^2$ and $x^2 - xy - y^2$. The first has $t = 1$ and $\beta = \pi/3$, so six steps make a turn. The third has the eigenvalues $(3 \pm \sqrt5)/2$. A hyperbolic fixed point of an area-preserving map is always a saddle in the sense of @def:hgr-hyperbolic-fixed-point, never a sink or a source. When $t < -2$ the eigenvalues are negative and orbits near the point flip from side to side.

::: pitfall pit:apm-linear-type
The type is a statement about the derivative. A hyperbolic point stays a saddle for $f$, by @thm:hgr-hartman-grobman. An elliptic point is a centre for $Df(\mathbf{p})$, but the terms of higher order may make the orbits of $f$ wander away. @sec:apm-recurrence returns to this.
:::

::: check chk:apm-symplectic
1. Is $\begin{pmatrix} 3 & 2 \\ 4 & 3 \end{pmatrix}$ symplectic? What is its type?
2. Show that a symplectic $2 \times 2$ matrix with $t = 0$ satisfies $M^4 = I$.
3. Show that $J$ itself is symplectic, and find its eigenvalues for $m = 1$.
:::
