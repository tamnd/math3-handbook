---
title: Computing with energies
---

## The energy of a harmonic function in the disc

Let $B$ be the unit disc, and let $g \in L^2(\partial B)$ have the Fourier series
$$ g(\theta) = \frac{a_0}{2} + \sum_{k=1}^\infty (a_k \cos k\theta + b_k \sin k\theta) . $$
Its harmonic extension is $u(r, \theta) = \frac{a_0}{2} + \sum_{k=1}^\infty r^k (a_k \cos k\theta + b_k \sin k\theta)$. We can decide from the coefficients if $g$ is a trace.

::: proposition prop:esb-disc-energy (Traces on the circle)
There is a function $v \in H^1(B)$ with $Tv = g$ if and only if
$$ E(g) = \pi \sum_{k=1}^\infty k \, (a_k^2 + b_k^2) < \infty . $$ {#eq:esb-disc-energy}
In this case the harmonic extension $u$ is in $H^1(B)$ with $Tu = g$ and $\int_B |\nabla u|^2 \, dx = E(g)$, and $\int_B |\nabla v|^2 \, dx \ge E(g)$ for all $v \in H^1(B)$ with $Tv = g$.
:::

::: proof
*Sufficient.* Let $u_N$ be the sum of the terms with $k \le N$. The terms are orthogonal in $L^2(B)$, and so are their gradients. By @ex:pne-disc the energy of $u_N - u_M$ is $\pi \sum_{M < k \le N} k (a_k^2 + b_k^2)$, and its square integral is at most the same number. So if $E(g) < \infty$, the $u_N$ form a Cauchy sequence in $H^1(B)$. The limit is $u$, with the energy $E(g)$. The traces of the $u_N$ are the partial sums of $g$, so $Tu = g$.

*Necessary, and the minimum.* Let $v \in H^1(B)$ with $Tv = g$. First let $v$ be of class $C^1$ on $\bar B$. The proof of @eq:pne-fourier-bound uses Bessel's inequality for the sines. With the cosines too it gives
$$ \int_B |\nabla v|^2 \, dx \ge \pi \sum_{k=1}^M k \, (a_k^2 + b_k^2) $$
for each $M$. For general $v$ take $v_j \to v$ in $H^1(B)$ with $v_j$ of class $C^1$ on $\bar B$. By @thm:esb-trace the traces converge in $L^2(\partial B)$, so the coefficients converge, and the inequality holds for $v$. Let $M \to \infty$.
:::

In the language of N8 the condition says that $g \in H^{1/2}(\mathbb{T})$ (@def:ltwo-sobolev). This is Dirichlet's principle of N9 with the right class of functions: it needs no smooth boundary data, and it says exactly which data are allowed.

::: example ex:esb-three-data (Three boundary functions)
1. *A corner.* Let $g(\theta) = |\theta|$ for $|\theta| \le \pi$. Then $a_k = -\frac{4}{\pi k^2}$ for odd $k$, and the other coefficients with $k \ge 1$ are $0$. So $E(g) = \frac{16}{\pi} \sum_{k \text{ odd}} k^{-3} = \frac{14 \, \zeta(3)}{\pi} = 5.357$.
2. *A jump.* Let $g = 1$ for $0 < \theta < \pi$ and $g = -1$ for $-\pi < \theta < 0$. Then $b_k = \frac{4}{\pi k}$ for odd $k$, and $E(g) = \frac{16}{\pi} \sum_{k \text{ odd}} \frac1k = \infty$. No function in $H^1(B)$ has this trace. The temperature of a disc with a hot and a cold half of the boundary has infinite energy.
3. *Hadamard's function.* For $g = \sum_n n^{-2} \sin(n! \, \theta)$ of @prop:pne-hadamard $E(g) = \pi \sum_n n! \, n^{-4} = \infty$, although $g$ is continuous.
:::

So a trace can be discontinuous only in a subtle way. A jump is too much, but $\log \log \frac{e}{|\theta|}$ is allowed near $\theta = 0$, as @ex:esb-loglog on a half-disc shows. @fig:esb-trace compares the first and the second function.

::: figure fig:esb-trace {fig=n11-esb-trace width=0.95}
Level lines of the harmonic extension in the disc for two boundary functions. (a) $g = |\theta|$. The energy is $5.357$. (b) The jump from $-1$ to $1$ at two points. All level lines run into these points. Near them $|\nabla u|$ grows like the inverse of the distance, and the energy is infinite.
:::

::: algorithm alg:esb-disc-energy (Energy of a harmonic function in the disc)
Input: the coefficients $a_k, b_k$ for $1 \le k \le K$, and numbers $N$, $M$ of steps in $r$ and in $\theta$. Output: the energy by @eq:esb-disc-energy, and the energy by differences of $u$ on the grid $r_i = \frac iN$, $\theta_j = \frac{2\pi j}{M}$. For each cell add the squares of the quotients of differences in $r$ and in $\theta$, times the area of the cell.
:::

```go file=examples/N11/sobolev/sobolev.go region=series
// SeriesEnergy returns pi times the sum of k(a_k^2 + b_k^2). The slices hold
// the coefficients from k = 1 on, and they have the same length.
func SeriesEnergy(a, b []float64) float64 {
    sum := 0.0
    for i := range a {
        sum += float64(i+1) * (a[i]*a[i] + b[i]*b[i])
    }
    return math.Pi * sum
}
```

```go file=examples/N11/sobolev/sobolev.go region=grid
// GridEnergy adds the squares of the quotients of differences of u over the
// cells of a polar grid with n steps in r and m steps in theta.
func GridEnergy(u func(r, theta float64) float64, n, m int) float64 {
    h, k := 1/float64(n), 2*math.Pi/float64(m)
    sum := 0.0
    old := make([]float64, m+1) // the row for the radius r - h
    for j := range old {
        old[j] = u(0, float64(j)*k)
    }
    for i := 1; i <= n; i++ {
        r := float64(i) * h
        weight := 1.0
        if i == n {
            weight = 0.5 // the trapezoidal rule at r = 1
        }
        now := make([]float64, m+1)
        for j := range now {
            now[j] = u(r, float64(j)*k)
        }
        for j := 0; j < m; j++ {
            ur := (now[j] - old[j]) / h
            ut := (now[j+1] - now[j]) / k
            sum += (ur*ur*(r-h/2) + weight*ut*ut/r) * h * k
        }
        old = now
    }
    return sum
}
```

For ten random choices of $a_k, b_k$ with $k \le 6$ and $N = 400$, $M = 800$ the two energies agree to three digits. For the corner and the jump of @ex:esb-three-data the grid gives, with $M = 4N$:

| $N$ | corner | jump |
| --- | --- | --- |
| $25$ | $5.362$ | $14.56$ |
| $50$ | $5.357$ | $16.34$ |
| $100$ | $5.357$ | $18.12$ |

The first column is ready at once. The second grows by about $1.77$ in each row and never stops. Near a jump from $-1$ to $1$ the gradient has the length $\frac{2}{\pi\rho}$ at the distance $\rho$, so each halving of the smallest distance adds $\frac{4}{\pi^2} \cdot \pi \log 2$ for each of the two jumps, in total $\frac{8 \log 2}{\pi} = 1.765$.

## Finite or infinite

A program that adds up energies on a grid always returns a finite number, also for a function that is not in $H^1$. The number to look at is the change under refinement. For $u = |x|^{-a}$ in the unit ball of $\mathbb{R}^3$ let $E_\varepsilon$ be the energy outside $B_\varepsilon$. By the computation of @eq:esb-power-energy
$$ E_\varepsilon = 4\pi a^2 \int_\varepsilon^1 r^{-2a} \, dr , \qquad \frac{E_{\varepsilon/4} - E_{\varepsilon/2}}{E_{\varepsilon/2} - E_\varepsilon} = 2^{2a - 1} . $$ {#eq:esb-ratio}
The energy is finite exactly if this ratio is less than $1$. Then the increments form a convergent geometric series, and its sum tells how much is still missing.

::: algorithm alg:esb-power-energy (Energy of a power outside a small ball)
Input: $a > 0$, a radius $\varepsilon < 1$ and an even number $N$. Output: $E_\varepsilon$ for $n = 3$. Substitute $r = e^{-s}$, so that $E_\varepsilon = 4\pi a^2 \int_0^{\log(1/\varepsilon)} e^{(2a - 1)s} \, ds$, and use Simpson's rule with $N$ steps.
:::

```go file=examples/N11/sobolev/sobolev.go region=power
// PowerEnergy returns the energy of |x|^(-a) in the unit ball of space outside
// the ball of radius eps, by Simpson's rule with n steps in s = log(1/r).
func PowerEnergy(a, eps float64, n int) float64 {
    h := math.Log(1/eps) / float64(n)
    sum := 0.0
    for i := 0; i <= n; i++ {
        weight := 2.0
        if i == 0 || i == n {
            weight = 1
        } else if i%2 == 1 {
            weight = 4
        }
        sum += weight * math.Exp((2*a-1)*float64(i)*h)
    }
    return 4 * math.Pi * a * a * sum * h / 3
}
```

With $\varepsilon = 10^{-3}$ the ratio @eq:esb-ratio is $0.871$ for $a = 0.4$, it is $1.000$ for $a = 0.5$, and it is $1.149$ for $a = 0.6$. @exr:esb-compute-powers asks for the energies.

::: pitfall pit:esb-grid-energy (A finite number is no proof)
On one grid nothing separates $a = 0.45$ from $a = 0.55$. At $\varepsilon = 10^{-3}$ the energies are $12.69$ and $37.83$, both finite. In the first case half of the energy $25.45$ is still missing. Always compute the energy on three grids and look at the ratio @eq:esb-ratio.
:::

::: check chk:esb-computing
1. Find the energy of the harmonic function in the disc with the boundary values $\cos^2 \theta$.
2. The boundary function $g$ has $a_k = \frac{1}{k}$ and $b_k = 0$. Is it a trace of a function in $H^1(B)$? And for $a_k = \frac{1}{k \log(k + 1)}$?
3. On three grids the energy of a function is $3.00$, $3.40$ and $3.60$, with $\varepsilon$, $\frac\varepsilon2$ and $\frac\varepsilon4$. Estimate the limit.
:::
