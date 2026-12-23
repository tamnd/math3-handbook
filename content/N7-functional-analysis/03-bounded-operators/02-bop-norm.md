---
title: The operator norm
---

The norm of $T \in B(X, Y)$ is $\lVert T \rVert = \sup \{ \lVert T x \rVert : \lVert x \rVert \le 1 \}$ (@def:nsp-operator-norm). It is the least $C$ with $\lVert T x \rVert \le C \lVert x \rVert$ for all $x$, and $\lVert T_1 T_2 \rVert \le \lVert T_1 \rVert \, \lVert T_2 \rVert$ (@thm:nsp-bounded-continuous). To find a norm we need two bounds. An inequality gives $\lVert T x \rVert \le C \lVert x \rVert$ for all $x$, and a test vector, or a sequence of them, shows that no smaller $C$ works.

## Matrices

For a matrix $A$ from $\mathbb{R}^n$ to $\mathbb{R}^m$ with the Euclidean norms, the norm is the largest singular value $\sigma_1$, by A1 (@thm:norm-sigma). So $\lVert A \rVert^2$ is the largest eigenvalue of $A^{\mathsf{T}} A$. Geometrically, $A$ maps the unit sphere onto an ellipsoid, and $\lVert A \rVert$ is its longest half-axis.

::: example ex:bop-matrix-norm (The norm of a shear)
Let $A$ have the rows $(1, 1)$ and $(0, 1)$. Then $A^{\mathsf{T}} A$ has the rows $(1, 1)$ and $(1, 2)$, with the eigenvalues $(3 \pm \sqrt5)/2$. Their square roots are $(1 + \sqrt5)/2 \approx 1.618$ and $(\sqrt5 - 1)/2 \approx 0.618$. So $\lVert A \rVert = (1 + \sqrt5)/2$, while the entries of $A$ and its eigenvalues are at most $1$. @fig:bop-matrix-norm shows the unit circle and its image.
:::

::: figure fig:bop-matrix-norm {fig=n7-bop-matrix-norm width=0.6}
The unit circle and its image under the shear with the rows $(1, 1)$ and $(0, 1)$. The image is an ellipse with the half-axes $(1 + \sqrt5)/2 \approx 1.618$ and $(\sqrt5 - 1)/2 \approx 0.618$. The longer half-axis, drawn as an arrow, is the norm of the shear.
:::

## Completeness of $B(X, Y)$

N3 proved that $B(X, Y)$ is a Banach space when $Y$ is one. The converse also holds, once $X$ has a bounded linear functional that is not $0$.

::: theorem thm:bop-complete (When $B(X, Y)$ is complete)
Let $X$ and $Y$ be normed spaces.

1. If $Y$ is a Banach space, then $B(X, Y)$ is a Banach space.
2. Suppose that there is a bounded linear functional $\varphi$ on $X$, real or complex as the scalars of $X$, with $\varphi \ne 0$. If $B(X, Y)$ is a Banach space, then $Y$ is a Banach space.
:::

::: proof
Part 1 is part 3 of @thm:nsp-bounded-continuous. For part 2, choose $x_0 \in X$ with $\varphi(x_0) = 1$. For $y \in Y$ let $T_y x = \varphi(x) \, y$. Then $T_y \in B(X, Y)$ and $\lVert T_y \rVert = \lVert \varphi \rVert \, \lVert y \rVert$. Let $(y_n)$ be a Cauchy sequence in $Y$. Then $\lVert T_{y_n} - T_{y_m} \rVert = \lVert \varphi \rVert \, \lVert y_n - y_m \rVert$, so $(T_{y_n})$ is a Cauchy sequence in $B(X, Y)$. It converges to some $T$. Then $y_n = T_{y_n} x_0 \to T x_0$, since $\lVert T_{y_n} x_0 - T x_0 \rVert \le \lVert T_{y_n} - T \rVert \, \lVert x_0 \rVert$.
:::

::: lean thm:bop-complete
:::

In all the spaces of this book we can write down a functional $\varphi \ne 0$, such as $x \mapsto x_1$ on $\ell^p$ or $f \mapsto \int_0^1 f$ on $L^2[0, 1]$. Chapter 4 proves that each normed space $X \ne \{0\}$ has one, by the Hahn-Banach theorem. So $B(X, Y)$ is complete exactly when $Y$ is complete.

## Shifts and multiplications

The right shift keeps every norm, so $\lVert S \rVert = 1$ on each $\ell^p$. The left shift has $\lVert S^* x \rVert_p \le \lVert x \rVert_p$ and $S^* e_2 = e_1$, where $e_k$ is the sequence with $1$ in place $k$ and $0$ elsewhere. So $\lVert S^* \rVert = 1$ too. A multiplication operator has the norm of its function.

::: proposition prop:bop-mult-norm (The norm of a multiplication operator)
For $g \in L^\infty[0, 1]$, $\lVert M_g \rVert = \lVert g \rVert_\infty$.
:::

::: proof
Section 3.1 gave $\lVert M_g \rVert \le \lVert g \rVert_\infty$. Let $0 < c < \lVert g \rVert_\infty$. By @def:lsp-ess-sup the set $A = \{ x : |g(x)| > c \}$ has measure $m(A) > 0$. Let $f = \mathbb{1}_A$. Then $\lVert M_g f \rVert^2 = \int_A g^2 \ge c^2 m(A) = c^2 \lVert f \rVert^2$. So $\lVert M_g \rVert \ge c$ for each such $c$.
:::

::: lean prop:bop-mult-norm
:::

For $M$ the norm is $1$, but no $f \ne 0$ has $\lVert M f \rVert = \lVert f \rVert$. Indeed $x^2 f(x)^2 < f(x)^2$ wherever $0 < x < 1$ and $f(x) \ne 0$, so $\lVert M f \rVert < \lVert f \rVert$. The functions $f_n = \sqrt{n} \, \mathbb{1}_{[1 - 1/n, 1]}$ have $\lVert f_n \rVert = 1$ and $\lVert M f_n \rVert \ge 1 - 1/n$. They put their mass near $x = 1$, where $x$ is largest.

## The Volterra operator

Section 3.1 gave $|V f(x)| \le \sqrt{x} \, \lVert f \rVert$. Squaring and integrating gives $\lVert V f \rVert^2 \le \frac12 \lVert f \rVert^2$, so $\lVert V \rVert \le 1/\sqrt2 \approx 0.707$. For a lower bound, try $f(x) = \cos(\pi x/2)$. Then $V f(x) = (2/\pi) \sin(\pi x/2)$. Since $\int_0^1 \cos^2(\pi x/2) \, dx = \int_0^1 \sin^2(\pi x/2) \, dx = \frac12$, $\lVert V f \rVert = (2/\pi) \lVert f \rVert$. So $0.637 \approx 2/\pi \le \lVert V \rVert \le 0.707$. The Schur test below closes the gap.

The bound by Cauchy-Schwarz works for each kernel that is square integrable on the square. It is the analogue for $L^2$ of the bound $\max_x \int_a^b |k(x, y)| \, dy$ on $C[a, b]$, which is the exact norm there (@exr:nsp-integral-operator-norm).

::: proposition prop:bop-kernel-bound (The bound by the norm of the kernel)
Let $k \in L^2([0, 1]^2)$. Then $k$ is the kernel of an integral operator $T_k$ on $L^2[0, 1]$, and
$$ \lVert T_k \rVert \le \lVert k \rVert_{L^2} = \Big( \int_0^1 \!\! \int_0^1 k(x, y)^2 \, dy \, dx \Big)^{1/2} . $$
:::

::: proof
Let $f \in L^2[0, 1]$. By the Cauchy-Schwarz inequality on the square, $\iint |k(x, y) f(y)| \, dy \, dx \le \lVert k \rVert_{L^2} \lVert f \rVert$. So $k(x, y) f(y)$ is integrable on the square, and by Fubini's theorem $T_k f(x)$ is defined for almost every $x$ and is measurable in $x$. By Tonelli's theorem, $\int_0^1 k(x, y)^2 \, dy$ is finite for almost every $x$. For such $x$ the Cauchy-Schwarz inequality gives $|T_k f(x)|^2 \le \int_0^1 k(x, y)^2 \, dy \, \lVert f \rVert^2$. Integrate over $x$.
:::

::: lean prop:bop-kernel-bound
:::

For $V$ the bound is $1/\sqrt2$ again. For $K$ it is better: $\lVert k \rVert_{L^2}^2 = \frac1{90}$, so $\lVert K \rVert \le 1/\sqrt{90} \approx 0.1054$. This is close to the true value $1/\pi^2 \approx 0.1013$.

## The Schur test

A sharper bound uses two positive weight functions, one for each variable.

::: proposition prop:bop-schur (The Schur test)
Let $(A, \mu)$ and $(B, \nu)$ be $\sigma$-finite measure spaces, and let $k \ge 0$ be measurable on $A \times B$. Suppose that there are measurable functions $p$ on $A$ and $q$ on $B$ that are positive almost everywhere, and numbers $\alpha, \beta > 0$, with
$$ \int_B k(x, y) \, q(y) \, d\nu(y) \le \alpha \, p(x) , \qquad \int_A k(x, y) \, p(x) \, d\mu(x) \le \beta \, q(y) $$
for almost every $x \in A$ and almost every $y \in B$. Then $(T f)(x) = \int_B k(x, y) f(y) \, d\nu(y)$ defines a bounded operator $T \colon L^2(\nu) \to L^2(\mu)$ with $\lVert T \rVert \le \sqrt{\alpha \beta}$.
:::

::: proof
Let $f \in L^2(\nu)$. Write $k |f| = (k q)^{1/2} \cdot (k/q)^{1/2} |f|$ and apply the Cauchy-Schwarz inequality in $y$:
$$ \Big( \int_B k(x, y) |f(y)| \, d\nu(y) \Big)^2 \le \alpha \, p(x) \int_B k(x, y) \frac{f(y)^2}{q(y)} \, d\nu(y) . $$
Integrate over $x$. By Tonelli's theorem we may integrate over $x$ first on the right:
$$ \int_A \Big( \int_B k |f| \, d\nu \Big)^2 d\mu \le \alpha \int_B \frac{f(y)^2}{q(y)} \Big( \int_A k(x, y) \, p(x) \, d\mu(x) \Big) d\nu(y) \le \alpha \beta \lVert f \rVert^2 . $$
So the integral that defines $T f(x)$ converges absolutely for almost every $x$, and $\lVert T f \rVert^2 \le \alpha \beta \lVert f \rVert^2$.
:::

::: lean prop:bop-schur
:::

The weights should be close to the functions where $T$ stretches most. For $V$, the computation above suggests $p(x) = \sin(\pi x/2)$ and $q(y) = \cos(\pi y/2)$. Both are positive on $(0, 1)$.

::: example ex:bop-volterra-norm (The norm of $V$)
With the kernel $\mathbb{1}_{y < x}$ of $V$,
$$ \int_0^x \cos \frac{\pi y}{2} \, dy = \frac2\pi \sin \frac{\pi x}{2} , \qquad \int_y^1 \sin \frac{\pi x}{2} \, dx = \frac2\pi \cos \frac{\pi y}{2} . $$
So the Schur test applies with $\alpha = \beta = 2/\pi$, and $\lVert V \rVert \le 2/\pi$. With the test function $\cos(\pi x/2)$ above, $\lVert V \rVert = 2/\pi$.
:::

In the same way the weight $\sin(\pi x)$ gives $\lVert K \rVert = 1/\pi^2$ (@exr:bop-k-norm). Chapter 10 explains why these weights work. The function $\sin(\pi x)$ is an eigenfunction of $K$, and $\cos(\pi x/2)$ is an eigenfunction of the operator $V^* V$ of Chapter 8, where $(V^* g)(x)$ is the integral of $g$ from $x$ to $1$.

## Hilbert's inequality

The Schur test also works for sums, with counting measure on $\mathbb{N} = \{1, 2, \ldots\}$. The next inequality carries Hilbert's name. Schur found the best constant $\pi$ in 1911 [@schur1911], and the proof below uses his test.

::: theorem thm:bop-hilbert-inequality (Hilbert's inequality)
The Hilbert matrix $H$ with the entries $h_{ij} = 1/(i + j - 1)$ for $i, j \ge 1$ defines a bounded operator on $\ell^2$ with $\lVert H \rVert \le \pi$. So for all $a, b \in \ell^2$,
$$ \Big| \sum_{i, j \ge 1} \frac{a_i b_j}{i + j - 1} \Big| \le \pi \, \lVert a \rVert_2 \lVert b \rVert_2 . $$
:::

::: proof
We use the Schur test with $p_i = q_i = (i - \frac12)^{-1/2}$. The matrix is symmetric, so we need only one of the two bounds. Fix $i$ and let $c = i - \frac12$. Then $i + j - 1 = c + (j - \frac12)$, and
$$ \sum_{j \ge 1} h_{ij} \, q_j = \sum_{j \ge 1} u\big(j - \tfrac12\big) , \qquad u(y) = \frac{y^{-1/2}}{y + c} . $$
The functions $y^{-1/2}$ and $1/(y + c)$ are positive, decreasing and convex on $(0, \infty)$. So their product $u$ is convex, since $(v w)'' = v'' w + 2 v' w' + v w'' \ge 0$. For a convex $u$ the tangent at the midpoint of $[j - 1, j]$ lies below the graph. Integrating the tangent over the interval gives $u(j - \frac12) \le \int_{j-1}^j u$. Sum over $j$ and put $y = c t^2$:
$$ \sum_{j \ge 1} u\big(j - \tfrac12\big) \le \int_0^\infty \frac{y^{-1/2}}{y + c} \, dy = \frac{2}{\sqrt{c}} \int_0^\infty \frac{dt}{1 + t^2} = \frac{\pi}{\sqrt{c}} = \pi \, p_i . $$
So $\alpha = \beta = \pi$, and $\lVert H \rVert \le \pi$. The bound for the double sum follows from $|\langle H a, b \rangle| \le \lVert H a \rVert_2 \lVert b \rVert_2$.
:::

::: lean thm:bop-hilbert-inequality
:::

The constant $\pi$ is the best one (@exr:bop-schur-1911). The norms of the $n$ by $n$ sections of $H$ rise toward $\pi$ slowly, and at $n = 1000$ the norm is still below $2.45$ (@exr:bop-compute).

## Computing a norm

The norm of a matrix is the square root of the largest eigenvalue of $A^{\mathsf{T}} A$, and the power method finds it. Each step applies $A$ and then $A^{\mathsf{T}}$, so it never forms $A^{\mathsf{T}} A$.

::: algorithm alg:bop-power (The norm of a matrix by the power method)
1. given an $m$ by $n$ matrix $A$ and a tolerance $\tau$
2. let $v = (1, \dots, 1)/\sqrt{n}$ and $s = 0$
3. repeat: let $w = A v$, $s' = \lVert w \rVert$ and $u = A^{\mathsf{T}} w$
4. let $v = u/\lVert u \rVert$; if $|s' - s| \le \tau s'$, return $s'$; else let $s = s'$
:::

If $v$ has a component along the top singular vector, the estimates $s'$ increase to $\sigma_1$. The error falls by about the factor $(\sigma_2/\sigma_1)^4$ at each step, where $\sigma_2$ is the second singular value.

```go file=examples/N7/opnorm/opnorm.go region=power
v := make([]float64, n)
for j := range v {
    v[j] = 1 / math.Sqrt(float64(n))
}
sigma := 0.0
for it := 0; it < maxIter; it++ {
    w := MatVec(a, v)
    next := norm2(w)
    u := MatTVec(a, w)
    nu := norm2(u)
    if nu == 0 {
        return next
    }
    for j := range v {
        v[j] = u[j] / nu
    }
    if math.Abs(next-sigma) <= tol*next {
        return next
    }
    sigma = next
}
return sigma
```

To compute the norm of an integral operator, replace it by a matrix. Split $[0, 1]$ into $n$ cells of width $h = 1/n$, with the midpoints $x_i = (i - \frac12) h$.

::: algorithm alg:bop-discretize (The matrix of an integral operator)
1. given a kernel $k$ on $[0, 1]^2$ and $n \ge 1$
2. let $h = 1/n$ and $x_i = (i - \frac12) h$ for $i = 1, \dots, n$
3. return the $n$ by $n$ matrix $A$ with $a_{ij} = h \, k(x_i, x_j)$
:::

```go file=examples/N7/opnorm/opnorm.go region=discretize
h := 1 / float64(n)
a := make([][]float64, n)
for i := range a {
    a[i] = make([]float64, n)
    x := (float64(i) + 0.5) * h
    for j := range a[i] {
        y := (float64(j) + 0.5) * h
        a[i][j] = h * k(x, y)
    }
}
return a
```

For $V$ give the kernel the value $\frac12$ on the diagonal. Then $A$ has $h$ below the diagonal and $\frac{h}{2}$ on it. This is the exact matrix of $P V P$, where $P$ maps $f$ to its mean on each cell, in the orthonormal basis $\sqrt{n} \, \mathbb{1}_{\text{cell}}$. So $\lVert A \rVert \le \lVert V \rVert$. The computed norms are $0.6353102$ for $n = 10$, $0.6366067$ for $n = 100$ and $0.6366196$ for $n = 1000$, against $2/\pi = 0.6366198$. They agree with $\frac{1}{2n} \cot \frac{\pi}{4n}$ to twelve digits.

::: check chk:bop-norm
1. Find the norm of the diagonal matrix with the entries $3$ and $-4$, and of the row $(1, 2, 2)$ as a map from $\mathbb{R}^3$ to $\mathbb{R}$.
2. Show that $\lVert M_g \rVert = 2$ for $g(x) = 2 - x$, and that the norm is not attained.
3. In the proof of @thm:bop-complete, why is $\lVert T_y \rVert = \lVert \varphi \rVert \, \lVert y \rVert$?
:::
