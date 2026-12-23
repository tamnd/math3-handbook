---
title: Computing spectra
---

A computer sees only matrices, and a matrix has no essential spectrum. Put $H = -\frac{d^2}{dx^2} + V$ into the box $(-L, L)$ with the Dirichlet condition and replace $-u''$ by the difference quotient $(2u_j - u_{j+1} - u_{j-1})/h^2$ at the points $x_j = -L + jh$, $j = 1, \ldots, N$, with $(N + 1) h = 2L$ and $u_0 = u_{N+1} = 0$. This gives the symmetric tridiagonal matrix $T$ with the diagonal $2/h^2 + V(x_j)$ and the entries $-1/h^2$ next to it. For $V = 0$ its eigenvalues are $\frac{4}{h^2} \sin^2 \frac{k\pi h}{4L}$, close to $(\frac{k\pi}{2L})^2$ for $k \ll L/h$: they fill $[0, \infty)$ more densely as $L$ grows.

Gaussian elimination without pivoting writes $T - x = L_0 D L_0^{T}$ with $L_0$ unit lower triangular and $D$ diagonal, with the pivots $d_1 = a_1 - x$ and $d_j = a_j - x - b^2/d_{j-1}$, where $a_j$ are the diagonal entries and $b = -1/h^2$. The number of negative eigenvalues of a symmetric matrix $S$ is the largest dimension of a subspace on which $\langle y, S y \rangle < 0$ for $y \ne 0$, and $y \mapsto L_0^{T} y$ maps such subspaces for $T - x$ onto such subspaces for $D$. So the number of negative pivots is the number of eigenvalues of $T$ below $x$, and bisection on $x$ finds each eigenvalue. If a pivot is $0$, the code replaces it by $-10^{-300}$. This gives the count for $x$ moved up by a tiny amount, which differs from the count for $x$ only if $x$ is an eigenvalue, and bisection does not need exact ties.

::: algorithm alg:essp-box-eigenvalues (Box eigenvalues by Sturm bisection)
1. input: $V$, the box $L$, the step $h$ and the index $k \ge 0$
2. let $a_j = 2/h^2 + V(x_j)$ for $j = 1, \ldots, N$ and $b = -1/h^2$
3. let $[\ell, r]$ contain $\sigma(T)$, for example $\ell = \min_j a_j - 2|b|$ and $r = \max_j a_j + 2|b|$
4. repeat until $r - \ell$ is small: let $x = (\ell + r)/2$, count the negative pivots $d_j$ of $T - x$, and put $r = x$ if the count is more than $k$, else $\ell = x$
5. return $(\ell + r)/2$, the eigenvalue number $k$ counted from $0$
:::

```go file=examples/N12/essential/essential.go region=sturm
d := 1.0
for j, a := range t.Diag {
    if j == 0 {
        d = a - x
    } else {
        d = a - x - b2/d
    }
    if d == 0 {
        d = -1e-300
    }
    if d < 0 {
        count++
    }
}
```

For the well $-2 \operatorname{sech}^2 x$ of @sec:essp-opening, with $h = 10^{-3}$:

| $L$ | $E_0$ | $E_1$ | $E_2$ |
| --- | --- | --- | --- |
| $2.5$ | $-0.94360371$ | $0.86647710$ | $2.79453016$ |
| $5$ | $-0.99963658$ | $0.15072171$ | $0.57464654$ |
| $10$ | $-1.00000002$ | $0.03039448$ | $0.12083551$ |
| $20$ | $-1.00000004$ | $0.00683327$ | $0.02731386$ |

The eigenvalue below $0$ settles at $-1$. The eigenfunction $\operatorname{sech} x$ is of size $e^{-L}$ at the walls, and the error is of the order of $e^{-2L}$ until the error $O(h^2)$ of the difference quotient, here $4 \cdot 10^{-8}$, takes over. The eigenvalues above $0$ fall to $0$ like $L^{-2}$ and come closer together, as the box eigenvalues of $V = 0$ do. In the limit they fill $[0, \infty) = \sigma_{ess}$, and none of them is an eigenvalue of $H$ (@fig:essp-box). A computed eigenvalue that does not move as $L$ grows is a candidate for $\sigma_d$; one that moves like $L^{-2}$ belongs to the continuum.

::: figure fig:essp-box {fig=n12-essp-box width=0.95}
(a) The lowest eigenvalues of $-\frac{d^2}{dx^2} - 6 \operatorname{sech}^2 x$ on $(-L, L)$ against $L \in [0.5, 12]$. Two settle at $-4$ and $-1$ (dashed); the others decrease to $0$. (b) The distances of the two lowest ones from their values at $L = 20$, on a log scale, against $L$, with the slopes $e^{-4L}$ and $e^{-2L}$ (dotted).
:::

For a periodic Jacobi matrix, @eq:essp-discriminant turns the bands into a problem in one variable. The monodromy is a product of $p$ matrices of size $2$, so $\Delta(E)$ costs $O(p)$ operations.

::: algorithm alg:essp-bands (Bands from the discriminant)
1. input: the period $v(0), \ldots, v(p - 1)$ and a grid size $m$
2. for $E$ in a grid of $m + 1$ points of $[\min v - 3, \max v + 3]$, compute $\Delta(E)$ as the trace of $M_{p-1} \cdots M_0$
3. for each grid step where $g(E) = |\Delta(E)| - 2$ changes sign, find the zero of $g$ by bisection
4. return the intervals between consecutive zeros on which $g \le 0$
:::

```go file=examples/N12/essential/essential.go region=discriminant
a, b, c, d := 1.0, 0.0, 0.0, 1.0
for _, vn := range v {
    a, b, c, d = (e-vn)*a-c, (e-vn)*b-d, a, b
}
```

```go file=examples/N12/essential/essential.go region=bands
var bands [][2]float64
step := (hi - lo) / float64(grid)
start, inside := lo, g(lo) <= 0
prev := lo
for i := 1; i <= grid; i++ {
    t := lo + float64(i)*step
    switch {
    case !inside && g(t) <= 0:
        start, inside = edge(prev, t), true
    case inside && g(t) > 0:
        bands = append(bands, [2]float64{start, edge(t, prev)})
        inside = false
    }
    prev = t
}
if inside {
    bands = append(bands, [2]float64{start, hi})
}
```

Here $\sigma(H) \subset [\min v - 2, \max v + 2]$, since $\lVert H - M_v \rVert \le 2$. The grid can miss a band or a gap shorter than its step. @thm:essp-floquet-bloch gives a check: there are at most $p$ bands, and their ends are the eigenvalues of $H(0)$ and $H(\pi)$, where $\Delta = \pm 2$. For $v = (a, -a)$ the algorithm returns $[-\sqrt{a^2 + 4}, -|a|]$ and $[|a|, \sqrt{a^2 + 4}]$ to $10^{-12}$. For $v = (1, -\frac12, 2)$ it returns the three bands
$$ [-1.52101, -1.08378] , \qquad [0.44029, 1.35772] , \qquad [2.66329, 3.14350] . $$
The same search in the variable $k$, with $\Delta = 2 \cos k + \frac{\alpha}{k} \sin k$, gives the Kronig-Penney bands. For $\alpha = 5$ they are $[1.86151, \pi]$, $[4.21275, 2\pi]$, $[6.97179, 3\pi]$ and $[9.91860, 4\pi]$ in $k$, and the gaps above $\pi$, $2\pi$, $3\pi$ and $4\pi$ have the widths $1.071$, $0.689$, $0.494$ and $0.381$.

::: check chk:essp-computing
1. Why does the box matrix have the eigenvalue $-1$ only approximately, while $-1 \in \sigma_d(H)$ exactly?
2. Why is the number of bands that @alg:essp-bands returns at most $p$?
:::
