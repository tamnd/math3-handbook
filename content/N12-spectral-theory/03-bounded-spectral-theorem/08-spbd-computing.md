---
title: Computing spectral measures
---

The spectral measure of a vector is determined by its moments $m_k = \langle x, A^k x \rangle = \int \lambda^k \, d\mu_x$, since the polynomials are dense in $C(\sigma(A))$. The moments need only products $A v$. For $-\Delta$ and $\delta_0$ they are integers.

::: algorithm alg:spbd-moments (Moments of a spectral measure)
1. input: a way to compute $A v$, a vector $x$ and the number $k$
2. set $v = x$
3. for $j = 0, \dots, k$: set $m_j = \langle x, v \rangle$ and $v = A v$
4. return $m_0, \dots, m_k$
:::

```go file=examples/N12/spectralmeasure/spectralmeasure.go region=moments
for j := 0; j <= k; j++ {
    m[j] = u[l] // <delta_0, A^j delta_0>
    for i := 1; i < 2*l; i++ {
        v[i] = 2*u[i] - u[i-1] - u[i+1] // (A u)(n) = 2u(n) - u(n-1) - u(n+1)
    }
    u, v = v, u
}
```

The vector $A^j \delta_0$ is supported in $[-j, j]$, so a window of $2k + 3$ entries is exact, and its entries are at most $4^j$, so 64-bit integers are exact for $k \le 30$. The output is $1, 2, 6, 20, 70, 252, \dots$, the central binomial numbers $\binom{2k}{k}$. To see why, write $A = 2 - S - S^{-1} = -S^{-1} (1 - S)^2$ with the shift $S$. Then $A^k = (-1)^k S^{-k} (1 - S)^{2k}$, and the coefficient of $S^0$ is $(-1)^k$ times the coefficient $(-1)^k \binom{2k}{k}$ of $S^k$ in $(1 - S)^{2k}$. So
$$ \int_0^4 \lambda^k \, \frac{d\lambda}{\pi \sqrt{\lambda (4 - \lambda)}} = \binom{2k}{k} . $$ {#eq:spbd-central-binomial}
The tests check this for $k \le 30$. Moments are a poor way to recover a measure, though: the map from a measure to its moments is badly conditioned, and the Hankel matrices $(m_{i+j})$ have condition numbers that grow exponentially. The Lanczos process works with orthonormal vectors instead.

## The Lanczos process

Gram-Schmidt applied to $x, A x, A^2 x, \dots$ gives orthonormal vectors $q_1, q_2, \dots$ whose first $j$ span the Krylov subspace $\operatorname{span} \{x, \dots, A^{j-1} x\}$. Since $A$ is self-adjoint, $\langle q_i, A q_j \rangle = \langle A q_i, q_j \rangle = 0$ for $i + 1 < j$, as $A q_i$ lies in the span of $q_1, \dots, q_{i+1}$. So $A q_j$ is a combination of $q_{j-1}, q_j, q_{j+1}$ only:
$$ A q_j = \beta_{j-1} q_{j-1} + \alpha_j q_j + \beta_j q_{j+1} , $$ {#eq:spbd-three-term}
with $\alpha_j = \langle q_j, A q_j \rangle$ real and $\beta_j > 0$. With $Q_N = (q_1, \dots, q_N)$ and the Jacobi matrix $J_N$, tridiagonal with $\alpha_1, \dots, \alpha_N$ on the diagonal and $\beta_1, \dots, \beta_{N-1}$ beside it, this reads
$$ A Q_N = Q_N J_N + \beta_N q_{N+1} e_N^T . $$ {#eq:spbd-lanczos-matrix}
The $q_j$ are an orthonormal basis of the cyclic subspace $\mathcal{H}_x$ of @sec:spbd-multiplication, and in this basis $A$ restricted to $\mathcal{H}_x$ is the infinite Jacobi matrix.

::: algorithm alg:spbd-lanczos (Lanczos process with full reorthogonalization)
1. input: a way to compute $A v$, a vector $x \ne 0$ and the number $N$ of steps
2. set $q_1 = x / \lVert x \rVert$
3. for $j = 1, \dots, N$: set $w = A q_j$ and $\alpha_j = \langle q_j, w \rangle$; subtract from $w$ its components along $q_1, \dots, q_j$, twice; if $j < N$, set $\beta_j = \lVert w \rVert$, stop with a breakdown if $\beta_j = 0$, and set $q_{j+1} = w / \beta_j$
4. return $\alpha_1, \dots, \alpha_N$ and $\beta_1, \dots, \beta_{N-1}$
:::

```go file=examples/N12/spectralmeasure/spectralmeasure.go region=lanczos
for j := 0; j < n; j++ {
    q = append(q, append([]float64(nil), v...))
    a(v, w) // w = A q_j
    alpha = append(alpha, dot(v, w))
    // subtract from w its components along q_1, ..., q_j, twice (full Gram-Schmidt);
    // in exact arithmetic this leaves A q_j - alpha_j q_j - beta_{j-1} q_{j-1}
    for pass := 0; pass < 2; pass++ {
        for _, p := range q {
            c := dot(p, w)
            for i := range w {
                w[i] -= c * p[i]
            }
        }
    }
    if j == n-1 {
        break
    }
    b := norm(w)
    if b < 1e-13*math.Max(1, math.Abs(alpha[j])) {
        return alpha, beta, ErrBreakdown
    }
    beta = append(beta, b)
    for i := range v {
        v[i] = w[i] / b
    }
}
```

In exact arithmetic only $q_{j-1}$ and $q_j$ need to be subtracted. In floating point the $q_j$ then lose their orthogonality, and copies of eigenvalues that have already converged appear in $J_N$. Subtracting all earlier vectors twice costs $O(N^2)$ inner products and keeps them orthonormal to rounding error. A breakdown means that $\mathcal{H}_x$ has dimension $j$, so $\mu_x$ has $j$ atoms.

::: proposition prop:spbd-gauss-quadrature (The Lanczos process gives the Gauss rule)
Let $\lVert x \rVert = 1$, and let $N$ steps run without breakdown. Then
$$ \langle x, p(A) x \rangle = \langle e_1, p(J_N) e_1 \rangle = \sum_{k=1}^{N} w_k \, p(\theta_k) $$ {#eq:spbd-gauss}
for every polynomial $p$ of degree at most $2N - 1$. Here $\theta_k$ are the eigenvalues of $J_N$ and $w_k = |v_k(1)|^2$ the squares of the first components of its unit eigenvectors $v_k$.
:::

::: proof
Let $r_N = A q_N - \alpha_N q_N - \beta_{N-1} q_{N-1}$. Then $A Q_N = Q_N J_N + r_N e_N^T$, and $r_N$ is orthogonal to $q_1, \dots, q_N$. If $r_N \ne 0$ it is $\beta_N q_{N+1}$. If $r_N = 0$, the Krylov subspace is invariant under $A$, and the argument below holds as it stands. First, $A^j x = Q_N J_N^j e_1$ for $j \le N - 1$. This holds for $j = 0$, since $x = q_1$. If it holds for $j \le N - 2$, then $A^{j+1} x = Q_N J_N^{j+1} e_1 + r_N e_N^T J_N^j e_1$, and $e_N^T J_N^j e_1 = 0$, since $J_N^j$ has no entries more than $j$ places from the diagonal. The same computation with $j = N - 1$ gives $A^N x = Q_N J_N^N e_1 + c \, r_N$ for a number $c$. Now let $a \le N - 1$ and $b \le N$. Since $Q_N^* Q_N = I$ and $r_N$ is orthogonal to the range of $Q_N$,
$$ \langle x, A^{a+b} x \rangle = \langle A^a x, A^b x \rangle = \langle Q_N J_N^a e_1, Q_N J_N^b e_1 \rangle = \langle e_1, J_N^{a+b} e_1 \rangle . $$
Every degree up to $2N - 1$ is such an $a + b$. The second equality of @eq:spbd-gauss is $J_N = \sum_k \theta_k v_k v_k^T$.
:::

So the nodes $\theta_k$ and weights $w_k$ are the Gauss rule of $\mu_x$, computed from $J_N$ as Golub and Welsch proposed [@golub1969]. The rule is a discrete measure of $N$ atoms with the same first $2N$ moments as $\mu_x$, a finite version of the spectral measure.

::: example ex:spbd-lanczos-laplacian
For $-\Delta$ and $\delta_0$, $q_1 = \delta_0$ and $A q_1 = 2 \delta_0 - (\delta_1 + \delta_{-1})$, so $\alpha_1 = 2$, $\beta_1 = \sqrt 2$ and $q_2 = -(\delta_1 + \delta_{-1}) / \sqrt 2$. Continuing, $q_j = (-1)^{j-1} (\delta_{j-1} + \delta_{1-j}) / \sqrt 2$, $\alpha_j = 2$ and $\beta_j = 1$ for $j \ge 2$. The eigenvalues of $J_N$ are the nodes $2 - 2 \cos \frac{(2k - 1)\pi}{2N}$ with the weights $\frac1N$, the Gauss-Chebyshev rule for the arcsine law (@fig:spbd-quadrature). The tests check these nodes and weights to $10^{-12}$ for $N = 5, 10, 20$, and that the rule gives $\binom{2k}{k}$ to a relative error of $10^{-12}$ for $k < 2N$.
:::

::: figure fig:spbd-quadrature {fig=n12-spbd-quadrature width=0.95}
The Gauss nodes of the Lanczos process for $-\Delta$ and $\delta_0$ after $N = 5$, $10$ and $20$ steps, in three rows below the arcsine density. Each node carries the weight $\frac1N$, and the nodes crowd toward $0$ and $4$ as the density does.
:::

::: pitfall
The weights $w_k$ are not the masses that $\mu_x$ gives to any sets. The rule matches the moments of $\mu_x$ up to degree $2N - 1$, not the values of its distribution function. For the arcsine law the function $\lambda \mapsto \mu_x((-\infty, \lambda])$ of the rule is a staircase whose steps have height $\frac1N$, close to the true function only up to $O(\frac1N)$.
:::

::: check chk:spbd-computing
1. Find $\alpha_1$ and $\beta_1$ for $A = \operatorname{diag}(1, 2, 3)$ and $x = (1, 1, 1) / \sqrt 3$.
2. After how many steps does the Lanczos process break down for $A = \operatorname{diag}(1, 1, 2)$ and $x = (1, 1, 1)$?
:::
