---
title: The spectrum of a compact operator
---

In this section the scalars are complex, and $X$ is a complex Banach space. Chapter 8 defined the spectrum $\sigma(T)$ (@def:sptr-spectrum) and its point spectrum $\sigma_p(T)$, the set of the eigenvalues (@def:sptr-parts). For a matrix, $\sigma(T)$ is a finite set of eigenvalues. For a compact operator, the Fredholm alternative gives almost the same picture.

::: theorem thm:fred-spectrum (Spectrum of a compact operator)
Let $X$ be a complex Banach space, and let $T \in B(X)$ be compact.

1. Each $z \ne 0$ in $\sigma(T)$ is an eigenvalue of $T$, and its eigenspace $\ker(z - T)$ has finite dimension.
2. For each $\varepsilon > 0$, $T$ has only finitely many eigenvalues $z$ with $|z| \ge \varepsilon$. So $\sigma(T)$ is countable, and $0$ is its only possible limit point.
3. If $X$ has infinite dimension, then $0 \in \sigma(T)$.
:::

::: proof
1. If $z - T$ is injective, then it is onto with a bounded inverse by @thm:fred-alternative, and $z \notin \sigma(T)$. The eigenspace has finite dimension by @thm:fred-riesz.
2. Suppose that there are distinct eigenvalues $z_1, z_2, \ldots$ with $|z_n| \ge \varepsilon$, and eigenvectors $x_n$ with $T x_n = z_n x_n$. The $x_n$ are linearly independent. If not, take the least $n$ with $x_n = \sum_{i<n} a_i x_i$. Apply $T - z_n$: then $0 = \sum_{i<n} a_i (z_i - z_n) x_i$, so each $a_i = 0$, and $x_n = 0$, which is false. Put $E_n = \operatorname{span}(x_1, \dots, x_n)$. Each $E_n$ is closed, since it has finite dimension, and $E_{n-1} \ne E_n$. Also $(z_n - T) E_n \subseteq E_{n-1}$, since $(z_n - T) x_n = 0$. By @thm:nsp-riesz-lemma there are $u_n \in E_n$ with $\lVert u_n \rVert = 1$ and $\operatorname{dist}(u_n, E_{n-1}) \ge \frac12$. For $m < n$,
$$ T u_n - T u_m = z_n \Big( u_n - \frac{1}{z_n} \big( (z_n - T) u_n + T u_m \big) \Big) , $$
and the vector in the inner brackets lies in $E_{n-1}$. So $\lVert T u_n - T u_m \rVert \ge |z_n| / 2 \ge \varepsilon / 2$. Then $(T u_n)$ has no convergent subsequence, against the compactness of $T$. The nonzero part of $\sigma(T)$ is the union over $k \ge 1$ of the finite sets of eigenvalues with $|z| \ge 1/k$, so it is countable.
3. If $0 \notin \sigma(T)$, then $I = T^{-1} T$ is compact by @prop:fred-ideal. So the closed unit ball of $X$ is compact, and $X$ has finite dimension by @cor:nsp-compact-ball.
:::

::: lean thm:fred-spectrum
:::

So $\sigma(T)$ is either a finite set, or a sequence $z_n \to 0$ together with $0$. @fig:fred-spectrum shows both kinds of pictures. The point $0$ can be an eigenvalue with an eigenspace of infinite dimension, as for an operator of finite rank, or not an eigenvalue at all.

::: figure fig:fred-spectrum {fig=n7-fred-spectrum width=0.95}
The spectra of two compact operators in the complex plane. Left: the eigenvalues $1/(n^2 \pi^2)$ of the operator $K$ of the string, on the positive real axis. Right: the eigenvalues $d_n = 0.85^n e^{i n \pi / 4}$ of the diagonal operator with the entries $d_n$ on $\ell^2$, on a spiral. In both cases the eigenvalues accumulate only at $0$.
:::

## Three integral operators

::: proposition prop:fred-kernel-xy (The spectrum of the kernel $x y$)
On $L^2[0, 1]$, the operator $A$ with the kernel $x y$ has $\sigma(A) = \{ 0, \frac13 \}$. The eigenspace of $\frac13$ is spanned by $x$, and the eigenspace of $0$ is the set of the $f$ with $\int_0^1 y f(y) \, dy = 0$.
:::

::: proof
For $f \in L^2[0, 1]$, $A f = c x$ with $c = \int_0^1 y f(y) \, dy$. Let $A f = z f$ with $z \ne 0$ and $f \ne 0$. Then $f = (c/z) x$ with $c \ne 0$, and $A x = \frac13 x$ gives $z = \frac13$. By @thm:fred-spectrum, $\sigma(A) \setminus \{0\} = \{\frac13\}$, and $0 \in \sigma(A)$. The eigenspace of $0$ is the set of the $f$ with $c = 0$.
:::

::: lean prop:fred-kernel-xy
:::

The exceptional value $\lambda = 3$ of Section 9.1 is $1/z$ for the eigenvalue $z = \frac13$. In general, the equation $f - \lambda T f = g$ is $(z - T) f = z g$ with $z = 1/\lambda$. So it has exactly one solution for each $g$ unless $1/\lambda$ is an eigenvalue of $T$. By @thm:fred-spectrum these exceptional values of $\lambda$ have no finite limit point.

For the Volterra operator $V$ on $L^2[0, 1]$, let $V f = z f$ with $z \ne 0$. Then $f = V f / z$ is continuous, so $f$ is continuously differentiable, with $f' = f / z$ and $f(0) = 0$. So $f = f(0) e^{x/z} = 0$, and $V$ has no eigenvalue $z \ne 0$. By @thm:fred-spectrum, $\sigma(V) = \{0\}$. Chapter 8 found the same spectrum from the spectral radius formula (@prop:sptr-volterra).

For the operator $K$ of the string, let $K f = z f$ with $z \ne 0$ and $f \ne 0$. The kernel of $K$ is continuous, so $K f$ is continuous for each $f \in L^2[0, 1]$, and so is $f = K f / z$. By Chapter 3 (@sec:bop-examples), $u = K f$ solves $-u'' = f$ with $u(0) = u(1) = 0$. So $f = u / z$ is twice differentiable, $-z f'' = f$, and $f(0) = f(1) = 0$. Let $w$ be a complex number with $w^2 = -1/z$. Then $f = a e^{w x} + b e^{-w x}$. The condition $f(0) = 0$ gives $b = -a$, and $f(1) = 0$ gives $e^{2 w} = 1$, so $w = i n \pi$ with an integer $n \ne 0$. Thus the eigenvalues of $K$ are $1/(n^2 \pi^2)$ for $n \ge 1$, each with the eigenspace spanned by $\sin(n \pi x)$, and
$$ \sigma(K) = \Big\{ 0 \Big\} \cup \Big\{ \frac{1}{n^2 \pi^2} : n \ge 1 \Big\} . $$
The equation of the string, $f - \lambda K f = g$, has exactly one solution for each $g$ unless $\lambda = n^2 \pi^2$.

## Numerical eigenvalues

The eigenvalues of an integral operator with a continuous symmetric kernel $k$ can be computed with the quadrature rules of Section 9.5. The Nyström matrix $k(x_i, x_j) w_j$ has the same eigenvalues as the symmetric matrix with the entries $\sqrt{w_i} \, k(x_i, x_j) \sqrt{w_j}$, since the two are similar by the diagonal matrix of the $\sqrt{w_i}$. Jacobi's method finds the eigenvalues of a symmetric matrix by rotations in coordinate planes. Each rotation sets one entry off the diagonal to $0$.

::: algorithm alg:fred-eigen (Eigenvalues of a discretized integral operator)
1. given a continuous symmetric kernel $k$ and a quadrature rule with nodes $x_i$ and positive weights $w_i$
2. form the symmetric matrix $a_{ij} = \sqrt{w_i} \, k(x_i, x_j) \sqrt{w_j}$
3. repeat Jacobi rotations over all pairs $p < q$ until the entries off the diagonal are $0$ to machine precision
4. return the diagonal entries in decreasing order
:::

```go file=examples/N7/fredholm/fredholm.go region=eigen
n := len(r.X)
a := make([][]float64, n)
for i := range n {
    a[i] = make([]float64, n)
    for j := range n {
        a[i][j] = math.Sqrt(r.W[i]) * k(r.X[i], r.X[j]) * math.Sqrt(r.W[j])
    }
}
for sweep := 0; sweep < 100; sweep++ {
    off := 0.0
    for p := range n {
        for q := p + 1; q < n; q++ {
            off += a[p][q] * a[p][q]
        }
    }
    if off < 1e-30 {
        break
    }
    for p := range n {
        for q := p + 1; q < n; q++ {
            if a[p][q] == 0 {
                continue
            }
            theta := (a[q][q] - a[p][p]) / (2 * a[p][q])
            t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1))
            if theta < 0 {
                t = -t
            }
            c := 1 / math.Sqrt(t*t+1)
            s := t * c
            for i := range n {
                aip, aiq := a[i][p], a[i][q]
                a[i][p], a[i][q] = c*aip-s*aiq, s*aip+c*aiq
            }
            for j := range n {
                apj, aqj := a[p][j], a[q][j]
                a[p][j], a[q][j] = c*apj-s*aqj, s*apj+c*aqj
            }
        }
    }
}
ev := make([]float64, n)
for i := range n {
    ev[i] = a[i][i]
}
slices.Sort(ev)
slices.Reverse(ev)
```

With the trapezoid rule on $n$ nodes, the matrix for the kernel $x y$ has rank $1$, and its nonzero eigenvalue is $\sum_j w_j x_j^2 = \frac13 + \frac{h^2}{6}$. The program gives $0.33539095$, $0.33335034$ and $0.33333350$ for $n = 10$, $100$ and $1000$. For the kernel of $K$ on $101$ nodes, the four largest eigenvalues are $0.101330$, $0.025339$, $0.011266$ and $0.006341$. The exact values $1/(n^2 \pi^2)$ are $0.101321$, $0.025330$, $0.011258$ and $0.006333$.

::: check chk:fred-spectrum
1. Can the spectrum of a compact operator be $\{0\} \cup \{1/n : n \ge 1\}$? Can it be the interval $[0, 1]$?
2. Let $T$ be compact with $T^2 = T$. What can $\sigma(T)$ be, and what is the dimension of the range of $T$?
3. For which $\lambda$ does the equation $f - \lambda K f = \sin(\pi x)$ have no solution?
:::
