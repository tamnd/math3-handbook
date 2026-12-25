---
title: Wiener's series
---

Fix the end point first. For a Brownian motion $B$ on $[0, 1]$ the variable $\xi_0 = B_1$ is normal, and $B_t - t B_1$ starts and ends at $0$. Such a path is a string with fixed ends, and we expand it in the sines $\sin(k \pi t)$. We now go the other way. We start from independent normal coefficients and show that the sum is a Brownian motion.

::: theorem thm:bmc-wiener-series (Wiener's series) {lean="none: uniform convergence of the random series needs a chaining bound, which is not in Lean yet"}
Let $\xi_0, \xi_1, \xi_2, \ldots$ be independent $N(0, 1)$ variables. Almost surely the series
$$ B_t = \xi_0 t + \sqrt2 \sum_{k=1}^{\infty} \xi_k \, \frac{\sin(k \pi t)}{k \pi} $$ {#eq:bmc-wiener-series}
converges uniformly in $t \in [0, 1]$. Its sum, with $B_t = 0$ for all $t$ where the convergence fails, is a Brownian motion on $[0, 1]$ with every path continuous.
:::

The sum @eq:bmc-wiener-series is the **Wiener series**. Its coefficients have the size $1/k$, and $\sum 1/k = \infty$. So the M-test does not apply, and the proof must use that the terms are random and cancel.

::: lemma lem:bmc-sine-complete (Sines see every continuous function) {lean="none: the proof needs that the sine system is complete, by odd extension from the Fourier basis on AddCircle, which is not in Lean yet"}
Let $f$ be continuous on $[0, 1]$ with $f(0) = f(1) = 0$. If $\int_0^1 f(t) \sin(k \pi t) \, dt = 0$ for all $k \ge 1$, then $f = 0$.
:::

::: proof
Extend $f$ to an odd function on $[-1, 1]$ and then to $\mathbb{R}$ with the period $2$. The result is continuous, since $f(0) = f(1) = 0$. It is orthogonal on $[-1, 1]$ to each $\sin(k \pi t)$ by assumption, and to the constant and each $\cos(k \pi t)$ since it is odd. So $\int_{-1}^1 f p \, dt = 0$ for each trigonometric polynomial $p$ of period $2$. By @cor:sw-trigonometric with $\theta = \pi t$ there are such real $p_n$ with $p_n \to f$ uniformly. Hence $\int_{-1}^1 f^2 \, dt = \lim_n \int_{-1}^1 f p_n \, dt = 0$, and $f = 0$.
:::

::: lemma lem:bmc-sine-covariance (The covariance as a sine series)
For $s, t \in [0, 1]$,
$$ st + 2 \sum_{k=1}^\infty \frac{\sin(k \pi s) \sin(k \pi t)}{k^2 \pi^2} = \min(s, t) . $$ {#eq:bmc-sine-covariance}
:::

::: proof
Fix $s$ and let $g(t) = \min(s, t) - st$. It is continuous with $g(0) = g(1) = 0$, with the slope $1 - s$ on $[0, s]$ and the slope $-s$ on $[s, 1]$. Integrate by parts on both parts. The terms at $s$ from $g$ cancel, and
$$ \int_0^1 g(t) \sin(k \pi t) \, dt = \frac{1}{k \pi} \int_0^1 g'(t) \cos(k \pi t) \, dt = \frac{(1 - s) \sin(k \pi s) + s \sin(k \pi s)}{k^2 \pi^2} = \frac{\sin(k \pi s)}{k^2 \pi^2} . $$
The series $h(t) = 2 \sum_k \sin(k \pi s) \sin(k \pi t) / (k \pi)^2$ converges uniformly by the M-test, so $h$ is continuous, with $h(0) = h(1) = 0$. We may integrate it term by term. Since $\int_0^1 \sin(j \pi t) \sin(k \pi t) \, dt$ is $\frac12$ for $j = k$ and $0$ otherwise, $h$ has the same integrals against the sines as $g$. By @lem:bmc-sine-complete $g = h$.
:::

::: lean lem:bmc-sine-covariance
:::

::: proof (Proof of @thm:bmc-wiener-series)
*Step 1: blocks.* For $m$ with $2^n \le m < 2^{n+1}$ let
$$ P_{n,m}(t) = \sqrt2 \sum_{k = 2^n}^{m} \xi_k \, \frac{\sin(k \pi t)}{k \pi} , \qquad \lVert P_{n,m} \rVert = \sup_{0 \le t \le 1} \lvert P_{n,m}(t) \rvert . $$
Each partial sum of the series in @eq:bmc-wiener-series is a sum of full blocks $P_{n, 2^{n+1} - 1}$ and of one $P_{n,m}$. So it is enough to show that almost surely
$$ \sum_{n=0}^\infty \; \max_{2^n \le m < 2^{n+1}} \lVert P_{n,m} \rVert < \infty . $$ {#eq:bmc-blocks}
Then the partial sums form a uniform Cauchy sequence, and the limit is continuous.

*Step 2: a maximum over a grid.* Let $G_n = \{j 4^{-n} : 0 \le j \le 4^n\}$. The variable $P_{n,m}(t)$ is normal with the mean $0$ and the variance
$$ 2 \sum_{k=2^n}^m \frac{\sin^2(k \pi t)}{k^2 \pi^2} \le 2 \cdot 2^n \cdot \frac{1}{4^n \pi^2} \le \frac{2^{-n}}{4} . $$
So $P_{n,m}(t) = \sigma Z$ with a standard normal $Z$ and $\sigma \le 2^{-n/2}/2$. For $x \ge 1$ the Gaussian tail bound (@prop:brown-gaussian-tail) gives $\mathbb{P}(\lvert Z \rvert \ge x) \le e^{-x^2/2}$. With the level $2^{-n/4}$ we have $x \ge 2 \cdot 2^{n/4}$, so $\mathbb{P}(\lvert P_{n,m}(t) \rvert \ge 2^{-n/4}) \le e^{-2 \cdot 2^{n/2}}$. There are $2^n$ values of $m$ and $4^n + 1$ grid points, so
$$ \mathbb{P}\Big( \max_m \max_{t \in G_n} \lvert P_{n,m}(t) \rvert \ge 2^{-n/4} \Big) \le 2^n (4^n + 1) \, e^{-2 \cdot 2^{n/2}} . $$ {#eq:bmc-block-tail}
These numbers have a finite sum. By the first Borel-Cantelli lemma (@thm:borel-cantelli-first), almost surely the maximum in @eq:bmc-block-tail is below $2^{-n/4}$ for all large $n$.

*Step 3: between the grid points.* The derivative of $P_{n,m}$ is $\sqrt2 \sum_k \xi_k \cos(k \pi t)$. So $\lvert P_{n,m}' \rvert \le R_n = \sqrt2 \sum_{k = 2^n}^{2^{n+1} - 1} \lvert \xi_k \rvert$ for all $m$ and $t$. Each $t$ has a grid point within $4^{-n}$, hence
$$ \max_m \lVert P_{n,m} \rVert \le \max_m \max_{t \in G_n} \lvert P_{n,m}(t) \rvert + 4^{-n} R_n . $$
Since $\mathbb{E} \lvert \xi_k \rvert \le 1$, $\mathbb{E}[4^{-n} R_n] \le \sqrt2 \cdot 2^{-n}$. So $\sum_n 4^{-n} R_n$ has a finite mean, and it is finite almost surely. With Step 2 this proves @eq:bmc-blocks.

*Step 4: the law.* The set where the partial sums $S_n$ of the series converge uniformly is an event, since the supremum over $t$ of a continuous function is a supremum over the rational $t$. So $B_t$ is a random variable. Let $t_1, \ldots, t_l \in [0, 1]$ and $a_1, \ldots, a_l \in \mathbb{R}$. The variable $\sum_i a_i S_n(t_i)$ is normal or constant with the mean $0$, and its variance tends to $v = \sum_{i,j} a_i a_j \min(t_i, t_j)$ by @lem:bmc-sine-covariance. So its characteristic function at $u$ tends to $e^{-v u^2/2}$. The variable itself converges almost surely to $\sum_i a_i B_{t_i}$, which therefore has the law $N(0, v)$. By @prop:lind-gaussian-linear the vector $(B_{t_1}, \ldots, B_{t_l})$ is Gaussian, and its covariance is $\min(t_i, t_j)$.
:::

The proof used no theorem on the existence of Brownian motion. So this is a third construction, on $[0, 1]$. Independent copies, set one after the other, give the motion on $[0, \infty)$, as in P3.

Step 2 is a maximal inequality for the blocks. The variance of a block is of the order $2^{-n}$, and the Gaussian tail is small enough to pay for all the grid points and all the partial sums at once. @fig:bmc-wiener-series shows three partial sums.

::: figure fig:bmc-wiener-series {fig=p4-bmc-wiener-series width=1.0 panels=3}
Partial sums of Wiener's series for one simulated sequence $\xi_0, \xi_1, \ldots$, from numpy seed $6$, with the sines up to (a) $k = 4$, (b) $k = 16$ and (c) $k = 256$. The grey path in (a) and (b) is the sum of (c). The first terms fix the large shape, and the later ones add detail.
:::

::: algorithm alg:bmc-wiener (Partial sums by a fast sine transform) {lean="none: this library has not stated the discrete Fourier transform of the algorithm yet"}
The sums at the times $j/m$ are the imaginary parts of one discrete Fourier transform of length $2m$, since $\sin(k \pi j / m) = \operatorname{Im} e^{2 \pi i j k / (2m)}$. For a term with $k \ge 2m$ use $k - 2m$, since the two sines agree at all these times. So $n$ terms at $m$ times take of the order of $n + m \log m$ operations and not $n m$. The function `fourier` of the package is the usual recursive transform.

```go file=examples/P4/brownian/brownian.go region=wiener
// WienerPath returns the partial sum of Wiener's series with the coefficients
// xi[0], ..., xi[n] at the times t = j/m, where n = len(xi)-1 and m is a power
// of 2. At these times the sines of k and k + 2m agree, so one Fourier
// transform of length 2m gives all the sums.
func WienerPath(xi []float64, m int) []float64 {
    a := make([]complex128, 2*m)
    for k := 1; k < len(xi); k++ {
        a[k%(2*m)] += complex(math.Sqrt2*xi[k]/(float64(k)*math.Pi), 0)
    }
    a = fourier(a)
    b := make([]float64, m+1)
    for j := range b {
        b[j] = xi[0]*float64(j)/float64(m) + imag(a[j])
    }
    return b
}
```
:::

::: example ex:bmc-half-variance (The variance that is still missing)
The partial sum with $n$ sines has the variance $t^2 + 2 \sum_{k \le n} \sin^2(k \pi t)/(k \pi)^2$ at the time $t$. At $t = \frac12$ only odd $k$ count, and the variance is $\frac14 + 2 \sum_{k \le n, \, k \text{ odd}} \frac{1}{k^2 \pi^2}$. The limit is $\operatorname{Var} B_{1/2} = \frac12$. For $n = 1$, $4$, $16$ and $256$ the values are $0.4526$, $0.4752$, $0.4937$ and $0.4996$. For large $n$ the missing part is about $1 / (n \pi^2)$. Over $10^5$ paths with $16$ sines, from seed $3$, the program finds $0.4961$.
:::

The coefficients can be read off the path. If $B$ is given, then $\xi_0 = B_1$ and $\xi_k = \sqrt2 \, k \pi \int_0^1 (B_t - t B_1) \sin(k \pi t) \, dt$, and @exr:bmc-coefficients shows that these are independent $N(0, 1)$ variables. So almost surely each Brownian motion on $[0, 1]$ is the sum of its own Wiener series. Chapter 9 of this volume finds the sines as the eigenfunctions of the covariance $\min(s, t) - st$ of the Brownian bridge.

@fig:bmc-three-constructions compares the three constructions. In each one a finite stage is a random curve with finitely many normal variables.

::: figure fig:bmc-three-constructions {fig=p4-bmc-three-constructions width=1.0 panels=3}
Three constructions, each at a coarse and at a fine stage, from the numpy seeds $11$, $12$ and $13$. (a) Lévy's midpoints at the levels $3$ and $12$. (b) The values of a path at the dyadic times of the levels $3$ and $12$, which Section 10.4 extends to all times. (c) Wiener's series with $8$ and with $4096$ sines.
:::

The program tests the three constructions on $10^5$ paths each, from seed $1$. The mean squared step over the time $\frac1{16}$, divided by $\frac1{16}$, is $0.9998$ for the grid walk, $1.0002$ for Lévy's midpoints and $0.9963$ for the series with $1023$ sines. The last value is a little low, since the sines after $k = 1023$ are missing.

::: check chk:bmc-wiener-series
1. Why does the M-test not prove the uniform convergence in @thm:bmc-wiener-series?
2. Write the variance of the partial sum with $n$ sines at $t = 1$. Which term gives it?
3. Put $s = t = \frac12$ in @eq:bmc-sine-covariance. Which sum over the odd numbers do you get?
:::
