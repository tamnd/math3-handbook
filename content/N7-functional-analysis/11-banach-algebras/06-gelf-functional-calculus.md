---
title: The continuous functional calculus
---

A normal matrix $T$ is $\sum_j \lambda_j P_j$, with its distinct eigenvalues $\lambda_j$ and the orthogonal projections $P_j$ onto its eigenspaces (@thm:spec-complex). For each function $f$ on the eigenvalues, A2 then puts $f(T) = \sum_j f(\lambda_j) P_j$. This section defines $f(T)$ for a normal operator $T$ on a Hilbert space $H \ne \{0\}$ and each continuous function $f$ on $\sigma(T)$. In this section $\sigma(T)$ is the spectrum in $B(H)$, and $u(z) = z$ is the identity function.

## The spectrum in a subalgebra

The spectrum of $T$ in $C^*(T)$ could be larger than its spectrum in $B(H)$, as for $e_1$ in $\ell^1(\mathbb{N})$ and in $\ell^1(\mathbb{Z})$. For C*-algebras this does not happen.

::: lemma lem:gelf-permanence (The spectrum in a C*-subalgebra)
Let $B$ be a closed subalgebra of $B(H)$ that contains $I$ and contains $T^*$ with each $T \in B$. If $b \in B$ has an inverse in $B(H)$, then $b^{-1} \in B$. So the spectrum of $b$ in $B$ is $\sigma(b)$.
:::

::: proof
Let first $b$ be self-adjoint. $B$ is a C*-algebra, so the spectrum of $b$ in $B$ is real, by @prop:gelf-self-adjoint-real. So the points $z_n = i / n$ have inverses $(z_n - b)^{-1}$ in $B$. As $n \to \infty$, these tend to $(-b)^{-1}$ in $B(H)$, by part 3 of @prop:gelf-units-open. $B$ is closed, so $(-b)^{-1} \in B$, and $b^{-1} \in B$. For a general $b$, the operator $b^* b$ is self-adjoint and has an inverse in $B(H)$, so $(b^* b)^{-1} \in B$. Then $b^{-1} = (b^* b)^{-1} b^* \in B$.
:::

::: lean lem:gelf-permanence
:::

## The theorem

::: theorem thm:gelf-functional-calculus (Continuous functional calculus)
Let $T \in B(H)$ be normal. There is exactly one map $f \mapsto f(T)$ from $C(\sigma(T))$ to $B(H)$ that is linear and multiplicative and satisfies
$$ \overline{f}(T) = f(T)^* , \qquad \lVert f(T) \rVert = \max_{z \in \sigma(T)} |f(z)| , \qquad 1(T) = I , \qquad u(T) = T . $$
Its range is $C^*(T)$. For a polynomial $p(z) = \sum_{j, k} c_{j k} z^j \overline{z}^k$, $p(T) = \sum_{j, k} c_{j k} T^j (T^*)^k$.
:::

::: proof
Let $B = C^*(T)$. It is a commutative C*-algebra, and by @thm:gelf-naimark its Gelfand transform $\Gamma$ is a bijection of $B$ onto $C(\Delta(B))$ that keeps norms, products and the involution. Let $\Phi(\varphi) = \varphi(T)$ for $\varphi \in \Delta(B)$. This is the transform of $T$, so $\Phi$ is continuous, and its range is the spectrum of $T$ in $B$ (@thm:gelf-transform). By @lem:gelf-permanence this range is $\sigma(T)$. If $\varphi(T) = \psi(T)$, then $\varphi(T^*) = \psi(T^*)$ by @thm:gelf-naimark. So $\varphi$ and $\psi$ agree on the polynomials in $T$ and $T^*$, which are dense in $B$, and $\varphi = \psi$. By @thm:tcpt-homeomorphism, $\Phi$ is a homeomorphism of $\Delta(B)$ onto $\sigma(T)$.

Put $f(T) = \Gamma^{-1}(f \circ \Phi)$. The map $f \mapsto f \circ \Phi$ is a bijection of $C(\sigma(T))$ onto $C(\Delta(B))$ that keeps norms, products and conjugation. So $f \mapsto f(T)$ has all the stated properties, with the range $B$. Since $u \circ \Phi = \Gamma(T)$, $u(T) = T$, and $\overline{u}(T) = T^*$ gives the formula for $p(T)$.

Two maps with these properties agree on each polynomial $p$ in $z$ and $\overline{z}$. These polynomials form a self-adjoint subalgebra of $C(\sigma(T))$ that contains the constants and separates points, since it contains $u$. By @lem:gelf-complex-sw they are dense. Both maps keep norms, so they agree on $C(\sigma(T))$.
:::

::: lean thm:gelf-functional-calculus
:::

The map $f \mapsto f(T)$ is the **continuous functional calculus** of $T$. For a polynomial $p$ in $z$ only, $p(T)$ is the operator of @prop:sptr-polynomial-mapping. For a compact self-adjoint $T$, Chapter 10 defined $f(T)$ by @eq:cst-function. That map is linear and multiplicative, since $f(T) g(T)$ and $(f g)(T)$ agree on each $e_n$ and on $\ker T$. It sends $1$ to $I$ and $u$ to $T$, and satisfies $\lVert f(T) \rVert \le \max |f|$. So it agrees with ours on the polynomials, and then on $C(\sigma(T))$ by @lem:gelf-complex-sw.

::: proposition prop:gelf-spectral-mapping (Spectral mapping)
Let $T \in B(H)$ be normal, and let $f \in C(\sigma(T))$.

1. $f(T)$ is normal, and $\sigma(f(T)) = f(\sigma(T))$.
2. For each $g \in C(f(\sigma(T)))$, $(g \circ f)(T) = g(f(T))$.
:::

::: proof
For part 1, $f(T)$ commutes with $f(T)^* = \overline{f}(T)$, since $f \overline{f} = \overline{f} f$. By @lem:gelf-permanence the spectrum of $f(T)$ is its spectrum in $C^*(T)$. The map of @thm:gelf-functional-calculus is an isomorphism of algebras from $C(\sigma(T))$ onto $C^*(T)$, so $z - f(T)$ is invertible in $C^*(T)$ exactly when $z - f$ is invertible in $C(\sigma(T))$. This holds exactly when $z - f$ has no zero, that is, when $z \notin f(\sigma(T))$.

For part 2, the right side is the functional calculus of the normal operator $f(T)$, whose spectrum is $f(\sigma(T))$ by part 1. The left side, as a map of $g$, is linear and multiplicative, sends $\overline{g}$ to the adjoint, $1$ to $I$ and $u$ to $f(T)$, and has the norm $\max_{\sigma(T)} |g \circ f| = \max_{f(\sigma(T))} |g|$. By the uniqueness in @thm:gelf-functional-calculus, the two maps agree.
:::

::: lean prop:gelf-spectral-mapping
:::

## Square roots

A self-adjoint $T \in B(H)$ is [[positive-operator|positive]] if $\langle x, T x \rangle \ge 0$ for each $x \in H$. By @thm:sptr-self-adjoint, its spectrum then lies in $[0, \infty)$, since the infimum of $\langle x, T x \rangle$ over the unit vectors is its smallest point. Conversely, a self-adjoint operator with its spectrum in $[0, \infty)$ is positive, by the same theorem. For matrices, @thm:spec-square-root gave a unique positive square root. The functional calculus gives it for each positive operator.

::: proposition prop:gelf-square-root (Square roots and polar decomposition)
1. Let $T \in B(H)$ be positive. There is exactly one positive $R \in B(H)$ with $R^2 = T$, namely $R = f(T)$ for $f(t) = \sqrt{t}$. We write $R = \sqrt{T}$.
2. Let $T \in B(H)$, and let $|T| = \sqrt{T^* T}$. Then $\lVert |T| x \rVert = \lVert T x \rVert$ for each $x$, and $T = U |T|$ for an operator $U$ that keeps the norm on the closure of the range of $|T|$ and is $0$ on its orthogonal complement.
3. If $T$ in part 2 has an inverse in $B(H)$, then $U = T |T|^{-1}$ is unitary.
:::

::: proof
For part 1, $f$ is real and continuous on $\sigma(T) \subseteq [0, \infty)$, so $R = f(T)$ is self-adjoint and $R^2 = (f^2)(T) = u(T) = T$. By @prop:gelf-spectral-mapping, $\sigma(R) = f(\sigma(T)) \subseteq [0, \infty)$, so $R$ is positive. Let $Q$ be positive with $Q^2 = T$. Then $T = g(Q)$ for $g(s) = s^2$, and $f \circ g$ is the identity on $\sigma(Q) \subseteq [0, \infty)$. Part 2 of @prop:gelf-spectral-mapping gives $\sqrt{T} = f(g(Q)) = (f \circ g)(Q) = Q$.

For part 2, $T^* T$ is self-adjoint and positive, since $\langle x, T^* T x \rangle = \lVert T x \rVert^2$. Then
$$ \lVert |T| x \rVert^2 = \langle |T| x, |T| x \rangle = \langle x, |T|^2 x \rangle = \langle x, T^* T x \rangle = \lVert T x \rVert^2 . $$
So $U(|T| x) = T x$ is well defined on the range of $|T|$ and keeps the norm there. It extends by continuity to the closure $L$ of the range. Put $U = 0$ on $L^\perp$. Then $U |T| = T$.

For part 3, $T^* T$ has an inverse, so $0 \notin \sigma(T^* T)$ and $0 \notin \sigma(|T|) = f(\sigma(T^* T))$. So $|T|$ has an inverse, $L = H$, and $U = T |T|^{-1}$ keeps the norm on $H$. Thus $U^* U = I$. Since $U$ has an inverse, $U^* = U^{-1}$, and $U$ is unitary.
:::

::: lean prop:gelf-square-root
:::

This is the polar decomposition $T = U |T|$ of @thm:spec-polar, now for operators. If $T$ has no inverse, then $U$ need not be unitary: for the right shift $S$ on $\ell^2$ (indexed from 1 as in Chapter 3), $S^* S = I$ by @prop:bop-shift-isometry, so $|S| = I$ and $U = S$.

::: example ex:gelf-matrix-root (A square root by the functional calculus)
Let $T$ be the real symmetric matrix with the rows $(5, 2)$ and $(2, 2)$. Its eigenvalues are $6$ and $1$, with the unit eigenvectors $\frac{1}{\sqrt5}(2, 1)$ and $\frac{1}{\sqrt5}(1, -2)$. So $\sigma(T) = \{1, 6\}$, and $f(T) = f(6) P_1 + f(1) P_2$ with the projections $P_1 = \frac15 \begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix}$ and $P_2 = \frac15 \begin{pmatrix} 1 & -2 \\ -2 & 4 \end{pmatrix}$. For $f(t) = \sqrt{t}$,
$$ \sqrt{T} = \frac15 \begin{pmatrix} 4 \sqrt6 + 1 & 2 \sqrt6 - 2 \\ 2 \sqrt6 - 2 & \sqrt6 + 4 \end{pmatrix} \approx \begin{pmatrix} 2.1596 & 0.5798 \\ 0.5798 & 1.2899 \end{pmatrix} . $$
:::

@fig:gelf-functional-calculus shows the example. The matrices $T$ and $\sqrt{T}$ have the same eigenvectors, and the eigenvalues of $\sqrt{T}$ are the values of $\sqrt{t}$ on $\sigma(T)$.

::: figure fig:gelf-functional-calculus {fig=n7-gelf-functional-calculus width=0.95}
Left: the graph of $\sqrt{t}$, with the spectrum $\{1, 6\}$ of the matrix $T$ of @ex:gelf-matrix-root on the axis and the values $1$ and $\sqrt6$ above it. Right: the unit circle and its images under $T$ and under $\sqrt{T}$, two ellipses with the same axes along the eigenvectors of $T$.
:::

For a positive symmetric $2 \times 2$ matrix the recipe of @ex:gelf-matrix-root is an algorithm.

::: algorithm alg:gelf-sqrt (The square root of a positive $2 \times 2$ matrix)
1. given a real symmetric matrix $T$ with the rows $(p, b)$ and $(b, q)$
2. compute the eigenvalues $\lambda_{1, 2} = \frac{p + q}{2} \pm \sqrt{(p - q)^2/4 + b^2}$; if $\lambda_2 < 0$, report that $T$ is not positive
3. compute a unit eigenvector $v = (\cos \theta, \sin \theta)$ for $\lambda_1$, with $\theta = \frac12 \operatorname{atan2}(2 b, p - q)$
4. return $\sqrt{\lambda_1} \, v v^{T} + \sqrt{\lambda_2} \, (I - v v^{T})$
:::

```go file=examples/N7/gelfand/gelfand.go region=sqrt
p, q, b := t[0][0], t[1][1], t[0][1]
m, d := (p+q)/2, math.Hypot((p-q)/2, b)
l1, l2 := m+d, m-d
if l2 < 0 {
    return Mat2{}, ErrNotPositive
}
// a unit eigenvector (c, s) for l1
theta := 0.5 * math.Atan2(2*b, p-q)
c, s := math.Cos(theta), math.Sin(theta)
f1, f2 := math.Sqrt(l1), math.Sqrt(l2)
// f(T) = f(l1) P1 + f(l2) P2 with P1 = v v^T and P2 = I - P1
return Mat2{
    {f1*c*c + f2*s*s, (f1 - f2) * c * s},
    {(f1 - f2) * c * s, f1*s*s + f2*c*c},
}, nil
```

The package also computes $\sqrt{T}$ by the iteration $X \mapsto \frac12 (X + X^{-1} T)$ from $X = I$. After $8$ steps, for the matrix of @ex:gelf-matrix-root, the two answers agree with the exact entries to within $10^{-14}$.

## The spectral theorem

For a matrix, $f(T) = \sum_j f(\lambda_j) P_j$ uses only the values of $f$ on the spectrum and the projections $P_j$. For an operator such as the multiplication $M$ on $L^2[0, 1]$, the spectrum $[0, 1]$ has no eigenvalues, and the sum becomes an integral. The spectral theorem writes a bounded self-adjoint operator as $T = \int_{\sigma(T)} \lambda \, dE(\lambda)$, with a measure $E$ on the Borel sets of $\sigma(T)$ whose values are orthogonal projections. It extends $f(T)$ to the bounded Borel functions $f$. N12 proves it, and then the theorem for unbounded self-adjoint operators.

::: check chk:gelf-functional-calculus
1. For the matrix $T$ of @ex:gelf-matrix-root, find $f(T)$ for $f(t) = 1/t$, and check that it is $T^{-1}$.
2. Let $T$ be normal with $\sigma(T) \subseteq \mathbb{R}$. Use @thm:gelf-functional-calculus to show that $T$ is self-adjoint.
3. Find $|T|$ and $U$ in part 2 of @prop:gelf-square-root for the left shift $S^*$ on $\ell^2$.
:::
