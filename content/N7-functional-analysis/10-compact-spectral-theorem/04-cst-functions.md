---
title: Functions of a compact self-adjoint operator
---

A function $f$ acts on a diagonal matrix entry by entry. The expansion @eq:cst-expansion lets it act in the same way on a compact self-adjoint operator.

## Functions by the expansion

Let $T \in B(H)$ be compact and self-adjoint, with $\mu_n$ and $e_n$ as in @thm:cst-spectral, and let $P_0$ be the orthogonal projection onto $\ker T$. Let $f$ be a bounded function on the set of the $\mu_n$ and $0$. Define
$$ f(T) x = \sum_n f(\mu_n) \langle e_n, x \rangle \, e_n + f(0) P_0 x . $$ {#eq:cst-function}
By part 3 of @thm:cst-spectral and @thm:hilb-parseval, $\lVert f(T) x \rVert^2 = \sum_n |f(\mu_n)|^2 |\langle e_n, x \rangle|^2 + |f(0)|^2 \lVert P_0 x \rVert^2$. So $f(T)$ is bounded, with $\lVert f(T) \rVert \le \sup |f|$. For $f(\mu) = \mu^k$ with $k \ge 1$ it gives $T^k$, since $T^k e_n = \mu_n^k e_n$ and $T^k P_0 = 0$, and $f(\mu) = 1$ gives $I$. If $f$ is real, then $f(T)$ is self-adjoint.

Suppose that $f(0) = 0$ and $f(\mu_n) \to 0$. Let $f_N(T)$ keep the first $N$ terms of @eq:cst-function. It has finite rank, and $\lVert f(T) - f_N(T) \rVert \le \sup_{n > N} |f(\mu_n)| \to 0$. The compact operators form a closed subspace of $B(H)$ (@prop:fred-ideal), so $f(T)$ is compact.

## Square roots

A self-adjoint $T$ is [[positive-operator|positive]] if $\langle x, T x \rangle \ge 0$ for each $x$. Then each $\mu_n = \langle e_n, T e_n \rangle$ is positive.

::: proposition prop:cst-square-root (The square root of a positive compact operator)
Let $T \in B(H)$ be compact, self-adjoint and positive. Then the operator
$$ R x = \sum_n \sqrt{\mu_n} \, \langle e_n, x \rangle \, e_n $$
is compact, self-adjoint and positive, and $R^2 = T$. It is the only positive operator in $B(H)$ whose square is $T$.
:::

::: proof
$R$ is @eq:cst-function for $f(\mu) = \sqrt{\mu}$, with $f(0) = 0$ and $\sqrt{\mu_n} \to 0$. So $R$ is compact and self-adjoint, $\langle x, R x \rangle = \sum_n \sqrt{\mu_n} |\langle e_n, x \rangle|^2 \ge 0$, and $R^2 = T$ since $R^2 e_n = \mu_n e_n$ and $R^2 P_0 = 0$.

Let $S \in B(H)$ be positive with $S^2 = T$. Then $S T = S^3 = T S$. So $S$ maps each eigenspace $\ker(\mu - T)$ into itself: if $T x = \mu x$, then $T S x = S T x = \mu S x$. For $\mu \ne 0$ this eigenspace is finite-dimensional, and the restriction of $S$ to it is a positive operator with square $\mu I$. By @thm:spec-square-root it equals $\sqrt{\mu} \, I$. For $x \in \ker T$, $\lVert S x \rVert^2 = \langle x, S^2 x \rangle = \langle x, T x \rangle = 0$. So $S$ and $R$ agree on each $e_n$ and on $\ker T$. Both are continuous, so $S = R$ by part 3 of @thm:cst-spectral.
:::

::: lean prop:cst-square-root
:::

The operator $R$ is the [[operator-square-root|square root]] $\sqrt{T}$, as in A2. @exr:cst-sqrt-k finds $\sqrt{K}$.

## Singular values

Now let $H_1$ and $H_2$ be Hilbert spaces, and let $T \colon H_1 \to H_2$ be compact. Then $T^* T$ is compact (@prop:fred-ideal), self-adjoint, and positive, since $\langle x, T^* T x \rangle = \lVert T x \rVert^2$. Also $\ker T^* T = \ker T$ by the same identity.

::: definition def:cst-singular-values (Singular values of a compact operator)
Let $T \colon H_1 \to H_2$ be a compact operator between Hilbert spaces. The [[singular-value|singular values]] of $T$ are the numbers $s_1(T) \ge s_2(T) \ge \cdots > 0$ whose squares are the nonzero eigenvalues of $T^* T$, each listed as often as the dimension of its eigenspace.
:::

::: lean def:cst-singular-values
:::

So for $T \ne 0$, $s_1(T)^2 = \lVert T^* T \rVert = \lVert T \rVert^2$ by @prop:cst-norm-eigenvalue and @thm:sptr-adjoint, and $s_1(T) = \lVert T \rVert$. For a matrix these are the singular values of A1. If $T$ is self-adjoint, then $T^* T = T^2$ has the eigenvalues $\mu_n^2$, and $s_n(T) = |\mu_n|$ after the $\mu_n$ are sorted by modulus.

::: theorem thm:cst-schmidt (Schmidt expansion)
Let $T \colon H_1 \to H_2$ be a compact operator between Hilbert spaces, with the singular values $s_n = s_n(T)$. Let $(e_n)$ be orthonormal eigenvectors of $T^* T$ with $T^* T e_n = s_n^2 e_n$, as in @thm:cst-spectral, and let $\tilde e_n = T e_n / s_n$. Then $(\tilde e_n)$ is orthonormal in $H_2$, and for each $x \in H_1$
$$ T x = \sum_n s_n \langle e_n, x \rangle \, \tilde e_n . $$ {#eq:cst-schmidt}
If there are infinitely many $s_n$, then the sum of the first $N$ terms differs from $T$ by an operator of norm $s_{N+1}$.
:::

::: proof
First, $\langle \tilde e_m, \tilde e_n \rangle = \langle T e_m, T e_n \rangle / (s_m s_n) = \langle e_m, T^* T e_n \rangle / (s_m s_n) = (s_n / s_m) \langle e_m, e_n \rangle$, which is $1$ for $m = n$ and $0$ otherwise. By part 3 of @thm:cst-spectral for $T^* T$, each $x \in H_1$ is $x = \sum_n \langle e_n, x \rangle e_n + x_0$ with $x_0 \in \ker T^* T = \ker T$. Apply the continuous $T$. Since $T e_n = s_n \tilde e_n$, this gives @eq:cst-schmidt. The rest of the series is $\sum_{n > N} s_n \langle e_n, x \rangle \tilde e_n$. Its norm is at most $s_{N+1} \lVert x \rVert$ by Bessel's inequality, with equality for $x = e_{N+1}$.
:::

::: lean thm:cst-schmidt
:::

So the Schmidt expansion gives a second proof of @prop:fred-finite-rank-limit. @exr:cst-schmidt-best shows that no operator of rank $N$ comes closer to $T$ than $s_{N+1}$.

## The singular values of $V$

The Volterra operator $V f(x) = \int_0^x f$ has no eigenvalues (@ex:sptr-volterra-no-eigenvalue), but its singular values are explicit. By @ex:sptr-volterra-adjoint, $V^* g(x) = \int_x^1 g$.

::: proposition prop:cst-volterra-norm (The singular values of $V$) {lean="none: Mathlib does not have the complete system of cosines with half-integer frequencies on an interval"}
The operator $V^* V$ is the integral operator on $L^2[0, 1]$ with the kernel $1 - \max(x, y)$. Its eigenvalues are $1/((n - \frac12)^2 \pi^2)$, $n \ge 1$, with the eigenfunctions $\sqrt2 \cos((n - \frac12) \pi x)$, and these form a complete orthonormal system of $L^2[0, 1]$. So
$$ s_n(V) = \frac{1}{(n - \frac12) \pi} , \qquad \lVert V \rVert = s_1(V) = \frac{2}{\pi} . $$
:::

::: proof
For $g \in L^2[0, 1]$, by Fubini's theorem (@thm:fub-fubini),
$$ V^* V g(x) = \int_x^1 \! \int_0^t g(y) \, dy \, dt = \int_0^1 g(y) \big( 1 - \max(x, y) \big) \, dy , $$
since for fixed $y$ the variable $t$ runs over $[\max(x, y), 1]$. Let $w = V^* V u$ for a continuous $u$. Then $w'(x) = -\int_0^x u$ and $w'' = -u$, with $w'(0) = 0$ and $w(1) = 0$.

Now let $V^* V u = \mu u$ with $u \ne 0$. Then $\mu > 0$, since $\mu \lVert u \rVert^2 = \lVert V u \rVert^2$ and $V$ is one to one (@prop:bop-volterra-range). So $u = V^* V u / \mu$ is continuous, then twice continuously differentiable, and $-u'' = u/\mu$ with $u'(0) = 0$ and $u(1) = 0$. With $\omega = 1/\sqrt{\mu}$ this gives $u = c \cos(\omega x)$ with $\cos \omega = 0$, so $\omega = (n - \frac12) \pi$. Conversely, for $u = \cos(\omega x)$, $d = u - \omega^2 V^* V u$ is linear with $d'(0) = d(1) = 0$, so $d = 0$. The kernel of $V^* V$ is $\ker V = \{0\}$, and @cor:cst-eigenbasis gives the complete system.
:::

This is a second proof of $\lVert V \rVert = 2/\pi$ (@ex:bop-volterra-norm). It also explains the weights of the Schur test in Chapter 3. The pair $\cos(\pi x/2)$, $\sin(\pi x/2)$ is the first Schmidt pair of $V$, with $V e_1 = s_1 \tilde e_1$ and $V^* \tilde e_1 = s_1 e_1$, so the Schur test with these weights is exact. In the same way $\sin(\pi x)$ is an eigenvector of $K$ for $\lVert K \rVert$. @fig:cst-volterra shows the first four eigenfunctions.

::: figure fig:cst-volterra {fig=n7-cst-volterra width=0.6}
The eigenfunctions $\cos((n - \frac12) \pi x)$ of $V^* V$ on $[0, 1]$ for $n = 1, 2, 3, 4$.
:::

A discretization gives the same numbers. The trapezoid rule with the nodes $x_i = i/n$ and the weights $w_i$ turns the eigenvalue problem into $\sum_j w_j k(x_i, x_j) u_j = \mu u_i$, which is symmetric for the unknowns $\sqrt{w_i} u_i$.

::: algorithm alg:cst-kernel (The eigenvalues of a discretized kernel)
Let $k$ be a continuous symmetric kernel on $[0, 1]^2$. Form the matrix $a_{ij} = \sqrt{w_i} \, k(x_i, x_j) \sqrt{w_j}$, find its eigenvalues and unit eigenvectors by @alg:cst-jacobi, and divide the entries of each eigenvector by $\sqrt{w_i}$. This gives approximate eigenvalues of the integral operator and its eigenfunctions at the nodes.

```go file=examples/N7/compactspec/compactspec.go region=kernel
a := make([][]float64, n+1)
for i := range n + 1 {
    a[i] = make([]float64, n+1)
    for j := range n + 1 {
        a[i][j] = math.Sqrt(w[i]) * k(x[i], x[j]) * math.Sqrt(w[j])
    }
}
vals, vecs := Jacobi(a)
for _, u := range vecs {
    for i := range u {
        u[i] /= math.Sqrt(w[i])
    }
}
```
:::

For the kernel $1 - \max(x, y)$ with $n = 200$ the two largest eigenvalues are $0.405287$ and $0.045034$, against $4/\pi^2 = 0.405285$ and $4/(9 \pi^2) = 0.045032$.

::: check chk:cst-functions
1. For $K$, write $K^2$ in the form @eq:cst-function, and give its eigenvalues.
2. Let $T$ be compact and self-adjoint with the eigenvalues $1/n$ for odd $n$ and $-1/n$ for even $n$, each simple. Find $s_1(T)$, $s_2(T)$ and $s_3(T)$.
3. Is $V V^*$ compact, and what is its norm?
:::
