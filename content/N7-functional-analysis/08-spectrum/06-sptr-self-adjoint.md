---
title: Self-adjoint and normal operators
---

In A2 a self-adjoint matrix has real eigenvalues (@thm:cip-self-adjoint-real), and a normal matrix is diagonal in an orthonormal basis. On a Hilbert space the first fact holds for the spectrum, and two consequences of the second hold for normal operators. In this section $H \ne \{0\}$ is a complex Hilbert space and $T \in B(H)$. As in A2, $T$ is [[self-adjoint-operator|self-adjoint]] if $T^* = T$, and [[normal-operator|normal]] if $T^* T = T T^*$.

## The numerical range

The values of $\langle x, T x \rangle$ on unit vectors locate the spectrum, as they locate the eigenvalues of a matrix in A2.

::: definition def:sptr-numerical-range (Numerical range)
The **numerical range of the operator** $T$ is the set
$$ W(T) = \{ \langle x, T x \rangle : x \in H, \ \lVert x \rVert = 1 \} . $$
:::

::: lean def:sptr-numerical-range
:::

By the Cauchy-Schwarz inequality, $W(T)$ lies in the closed disc of radius $\lVert T \rVert$. Each eigenvalue $z$ lies in $W(T)$: for a unit eigenvector $x$, $\langle x, T x \rangle = z$. If $T$ is self-adjoint, then $\langle x, T x \rangle = \langle T x, x \rangle$, which is the conjugate of $\langle x, T x \rangle$. So $W(T)$ is real.

Toeplitz and Hausdorff proved that $W(T)$ is convex. For matrices this is @exr:cip-numerical-range, and @exr:sptr-toeplitz-hausdorff extends it to bounded operators. For a $2 \times 2$ matrix, $W(A)$ is a filled ellipse with the eigenvalues as foci (@exr:spec-numerical-range-normal). @fig:sptr-numerical-range shows it for
$$ A = \begin{pmatrix} i & 2 \\ 0 & 1 \end{pmatrix} , $$
with the foci $i$ and $1$. The entry $2$ above the diagonal is the length of the minor axis. For a normal $2 \times 2$ matrix the ellipse is flat, and $W(A)$ is the segment between the eigenvalues. For any normal matrix, $W(A)$ is the convex hull of the eigenvalues, since $\langle x, A x \rangle = \sum_j \lambda_j |y_j|^2$ for the coordinates $y_j$ of $x$ in an orthonormal basis of eigenvectors.

::: figure fig:sptr-numerical-range {fig=n7-sptr-numerical-range width=0.55}
The numerical range of the upper triangular matrix $A$ with the diagonal $i$, $1$ and the entry $2$ above it: a filled ellipse with the foci $i$ and $1$ (dots) and the minor axis $2$. The boundary points (small circles) come from @alg:sptr-numerical-range with $24$ angles.
:::

The boundary of $W(A)$ comes from Hermitian matrices. For an angle $t$, let $G_t = \frac12 (e^{-it} A + e^{it} A^*)$, which is self-adjoint. Then $\operatorname{Re} (e^{-it} \langle x, A x \rangle) = \langle x, G_t x \rangle$. By the [[rayleigh-quotient|Rayleigh quotient]] of A1, the largest value of $\langle x, G_t x \rangle$ on unit vectors is the largest eigenvalue $\mu_t$ of $G_t$, attained at an eigenvector $x_t$. So $W(A)$ lies in the half-plane $\operatorname{Re} (e^{-it} w) \le \mu_t$, and the point $\langle x_t, A x_t \rangle$ lies on its edge.

::: algorithm alg:sptr-numerical-range (The boundary of the numerical range)
1. given a complex $n \times n$ matrix $A$ and a number $m$ of angles
2. for $k = 0, \dots, m - 1$: set $t = 2 \pi k/m$ and $G_t = \frac12 (e^{-it} A + e^{it} A^*)$
3. find a unit eigenvector $x$ of the largest eigenvalue of $G_t$, by the power method on $G_t + c I$, where $c$ is the Frobenius norm of $G_t$
4. return $p_k = \langle x, A x \rangle$
:::

```go file=examples/N7/spectrum/spectrum.go region=numerical-range
p := make([]complex128, m)
for k := 0; k < m; k++ {
    t := 2 * math.Pi * float64(k) / float64(m)
    h := rotatedHermitian(a, t)
    x := topVector(h, frobenius(h))
    p[k] = inner(x, apply(a, x))
}
```

The shift $c I$ makes all eigenvalues of $G_t + c I$ at least $0$, so the power method finds the largest one. For the Jordan block with the rows $(0, 1)$ and $(0, 0)$, the points $p_k$ have the modulus $\frac12$ up to rounding.

## Self-adjoint operators

::: theorem thm:sptr-self-adjoint (The spectrum of a self-adjoint operator)
Let $T \in B(H)$ be self-adjoint, and let
$$ a = \inf \{ \langle x, T x \rangle : \lVert x \rVert = 1 \} , \qquad b = \sup \{ \langle x, T x \rangle : \lVert x \rVert = 1 \} . $$
Then $\sigma(T) \subseteq [a, b]$, and both $a$ and $b$ lie in $\sigma(T)$. In particular, $\sigma(T)$ is real.
:::

::: lean thm:sptr-self-adjoint
:::

@exr:sptr-self-adjoint gives the proof, with the lower bound $\lVert (z - T) x \rVert \ge \operatorname{dist}(z, [a, b]) \, \lVert x \rVert$.

For a symmetric $2 \times 2$ matrix the numbers $a$ and $b$ are the two eigenvalues. @fig:sptr-self-adjoint shows the matrix with the rows $(2, 1)$ and $(1, 0)$. On the unit vector $x = (\cos\theta, \sin\theta)$,
$$ \langle x, T x \rangle = 2 \cos^2\theta + 2 \sin\theta \cos\theta = 1 + \cos 2\theta + \sin 2\theta = 1 + \sqrt2 \, \sin \Big( 2\theta + \frac{\pi}{4} \Big) . $$
So $a = 1 - \sqrt2$ and $b = 1 + \sqrt2$, the roots of $\lambda^2 - 2\lambda - 1 = 0$.

::: figure fig:sptr-self-adjoint {fig=n7-sptr-self-adjoint width=0.8}
The values $\langle x, T x \rangle$ of the symmetric matrix with the rows $(2, 1)$ and $(1, 0)$ on the unit vectors $x = (\cos\theta, \sin\theta)$, for $0 \le \theta \le \pi$. The dashed lines are the least value $a$ and the greatest value $b$, and the dots mark the angles where they are attained.
:::

The multiplication $M$ is self-adjoint, and $\langle f, M f \rangle = \int_0^1 x |f(x)|^2 \, dx$ lies in $[0, 1]$ for $\lVert f \rVert = 1$. So $\sigma(M) \subseteq [0, 1]$ by @thm:sptr-self-adjoint. The approximate eigenvectors of @fig:sptr-approximate, moved to any $z \in [0, 1]$, give the other inclusion. So $\sigma(M) = [0, 1]$ again, now with no inverse computed.

::: proposition prop:sptr-numerical-norm (The norm from the numerical range)
Let $T \in B(H)$ be self-adjoint. Then $\lVert T \rVert = \sup \{ |\langle x, T x \rangle| : \lVert x \rVert = 1 \}$.
:::

::: proof
Let $c$ be the supremum. Then $c \le \lVert T \rVert$ by the Cauchy-Schwarz inequality, and $|\langle u, T u \rangle| \le c \lVert u \rVert^2$ for all $u$. Let $x$ and $y$ be unit vectors. Since $\langle x, T y \rangle = \langle T x, y \rangle$ is the conjugate of $\langle y, T x \rangle$,
$$ \langle x + y, T (x + y) \rangle - \langle x - y, T (x - y) \rangle = 2 \langle y, T x \rangle + 2 \langle x, T y \rangle = 4 \operatorname{Re} \langle y, T x \rangle . $$
By the parallelogram law the left side has the modulus at most $c (\lVert x + y \rVert^2 + \lVert x - y \rVert^2) = 4 c$. If $T x \ne 0$, take $y = T x/\lVert T x \rVert$. Then $\operatorname{Re} \langle y, T x \rangle = \lVert T x \rVert \le c$. So $\lVert T \rVert \le c$.
:::

::: lean prop:sptr-numerical-norm
:::

## Normal operators

A self-adjoint operator is normal, and so is a unitary operator, with $U^* U = U U^* = I$. A normal operator shares two facts with a normal matrix.

::: theorem thm:sptr-normal-radius (Normal operators)
Let $T \in B(H)$ be normal.

1. $\lVert T x \rVert = \lVert T^* x \rVert$ for each $x \in H$, and $\ker (z - T) = \ker (\overline{z} - T^*)$ for each $z \in \mathbb{C}$.
2. $T$ has no residual spectrum.
3. $\lVert T^2 \rVert = \lVert T \rVert^2$, and $r(T) = \lVert T \rVert$.
:::

::: proof
For part 1, $\lVert T x \rVert^2 = \langle T x, T x \rangle = \langle x, T^* T x \rangle = \langle x, T T^* x \rangle = \lVert T^* x \rVert^2$. The operator $z - T$ has the adjoint $\overline{z} - T^*$, and it is normal, since both products of $z - T$ and $\overline{z} - T^*$ equal $|z|^2 - \overline{z} T - z T^* + T^* T$. So $\lVert (z - T) x \rVert = \lVert (\overline{z} - T^*) x \rVert$, and the two kernels agree.

For part 2, let $z - T$ be one to one. By part 1, $\overline{z} - T^*$ is one to one, so the range of $z - T$ is dense by @prop:sptr-kernel-range. So $z \notin \sigma_r(T)$.

For part 3, apply part 1 to the vector $T x$: $\lVert T^2 x \rVert = \lVert T^* T x \rVert$. So $\lVert T^2 \rVert = \lVert T^* T \rVert = \lVert T \rVert^2$ by @thm:sptr-adjoint. Each power of $T$ is normal, so by induction $\lVert T^{2^k} \rVert = \lVert T \rVert^{2^k}$. Along the powers $n = 2^k$, Gelfand's formula (@thm:sptr-gelfand) gives $r(T) = \lVert T \rVert$.
:::

::: lean thm:sptr-normal-radius
:::

For the self-adjoint operator $M$, this gives $r(M) = \lVert M \rVert = 1$. For $V$ it gives a test: $r(V) = 0 < 2/\pi = \lVert V \rVert$, so $V$ is not normal. The right shift is not normal either, since $S^* S = I$ and $S S^* \ne I$, and indeed it has a residual spectrum.

::: check chk:sptr-self-adjoint
1. Find $W(T)$ for the diagonal matrix with the entries $1$ and $i$.
2. Let $T = S + S^*$ on $\ell^2$. Show that $T$ is self-adjoint, and that $\sigma(T) \subseteq [-2, 2]$.
3. Find $a$ and $b$ of @thm:sptr-self-adjoint for $T = M^2$.
:::
