---
title: Bernoulli polynomials and the even zeta values
---

Parseval's identity gave $\zeta(2)$ in Section 3.1 and $\zeta(4)$ in @cor:ltwo-zeta-four. Each step needed a new function. One family of polynomials gives all the values $\zeta(2k)$ at once, through a pointwise Fourier series.

The Bernoulli polynomials are defined by $B_0(x) = 1$ and, for $k \ge 1$,
$$ B_k'(x) = k B_{k-1}(x) , \qquad \int_0^1 B_k(x) \, dx = 0 . $$ {#eq:ltwo-bernoulli-polynomials}
The derivative fixes $B_k$ up to a constant, and the integral fixes the constant. The first four are
$$ B_1(x) = x - \tfrac12 , \quad B_2(x) = x^2 - x + \tfrac16 , \quad B_3(x) = x^3 - \tfrac32 x^2 + \tfrac12 x , \quad B_4(x) = x^4 - 2x^3 + x^2 - \tfrac{1}{30} . $$
For $k \ge 2$, $B_k(1) - B_k(0) = k \int_0^1 B_{k-1} = 0$. The function $z e^{xz} / (e^z - 1)$ has the expansion $\sum_k B_k(x) z^k / k!$. Its derivative in $x$ is $z$ times itself, and its integral over $[0, 1]$ is $1$, so its coefficients satisfy @eq:ltwo-bernoulli-polynomials. At $x = 0$ it is the series of @prop:laur-bernoulli. So $B_k(0)$ is the Bernoulli number $B_k$.

::: proposition prop:ltwo-bernoulli (Fourier series of the Bernoulli polynomials)
Let $k \ge 1$, and let $g_k$ be the $2\pi$-periodic function with $g_k(\theta) = B_k(\theta / 2\pi)$ for $0 \le \theta < 2\pi$. Then $\hat g_k(0) = 0$ and
$$ \hat g_k(n) = -\frac{k!}{(2\pi i n)^k} \qquad (n \ne 0) . $$
For $k \ge 2$ and $0 \le x \le 1$, the series
$$ B_k(x) = -\frac{k!}{(2\pi i)^k} \sum_{n \ne 0} \frac{e^{2\pi i n x}}{n^k} $$ {#eq:ltwo-bernoulli-series}
converges absolutely and uniformly.
:::

::: proof
Substituting $\theta = 2\pi x$ gives $\hat g_k(n) = \int_0^1 B_k(x) e^{-2\pi i n x} \, dx$, and $\hat g_k(0) = 0$ by @eq:ltwo-bernoulli-polynomials. Let $n \ne 0$ and integrate by parts:
$$ \hat g_k(n) = \Big[ \frac{B_k(x) e^{-2\pi i n x}}{-2\pi i n} \Big]_0^1 + \frac{k}{2\pi i n} \, \hat g_{k-1}(n) . $$
For $k = 1$ the bracket is $\frac{-1}{2\pi i n}$ and $\hat g_0(n) = 0$, so $\hat g_1(n) = -\frac{1}{2\pi i n}$. For $k \ge 2$ the bracket vanishes since $B_k(1) = B_k(0)$, and $\hat g_k(n) = \frac{k}{2\pi i n} \hat g_{k-1}(n)$. Induction gives the formula. For $k \ge 2$, $g_k$ is continuous and $\sum_n |\hat g_k(n)| < \infty$, so @thm:fser-absolute-convergence gives @eq:ltwo-bernoulli-series.
:::

::: lean prop:ltwo-bernoulli
:::

Put $x = 0$ in @eq:ltwo-bernoulli-series. For odd $k \ge 3$ the terms $n$ and $-n$ cancel, so $B_k = 0$, as in part 3 of @prop:laur-bernoulli. For $k = 2m$, $(2\pi i n)^{2m} = (-1)^m (2\pi n)^{2m}$, and the terms $\pm n$ are equal. So
$$ B_{2m} = (-1)^{m+1} \frac{2 \, (2m)!}{(2\pi)^{2m}} \, \zeta(2m) , \qquad \zeta(2m) = (-1)^{m+1} \frac{2^{2m-1} \pi^{2m}}{(2m)!} \, B_{2m} . $$
This is @eq:gz-zeta-even, which N5 obtained from the partial fractions of $\pi \cot \pi z$. There @prop:gz-zeta-bernoulli also gives the values $\zeta(-n) = (-1)^n B_{n+1} / (n+1)$. Here the even values come from the Fourier series of a polynomial. @fig:ltwo-bernoulli shows the functions $g_k$. For $k \ge 2$ they are continuous and have small coefficients, and $g_1$ is a sawtooth with a jump.

::: figure fig:ltwo-bernoulli {fig=n8-ltwo-bernoulli width=0.8}
The $2\pi$-periodic Bernoulli functions $g_k$, equal to $B_k(\theta / 2\pi)$ on $[0, 2\pi)$, for $k = 1, 2, 3, 4$, on $[-2\pi, 2\pi]$. The function $g_1$ jumps by $1$ at multiples of $2\pi$. The others are continuous, and $g_2(0) = \frac16$ and $g_4(0) = -\frac{1}{30}$ are $\frac{\zeta(2)}{\pi^2}$ and $-\frac{3 \zeta(4)}{\pi^4}$.
:::

The formula turns into exact arithmetic with rationals, and a single multiplication by a power of $\pi$ at the end.

::: algorithm alg:ltwo-zeta (Even zeta values from Bernoulli numbers)
1. input: $k \ge 1$
2. compute $B_0, \dots, B_{2k}$ as exact fractions from $B_0 = 1$ and $\sum_{j=0}^{m} \binom{m+1}{j} B_j = 0$ for $m \ge 1$
3. return $(-1)^{k+1} 2^{2k-1} \pi^{2k} B_{2k} / (2k)!$
:::

```go file=examples/N8/parseval/parseval.go region=bernoulli
B := make([]*big.Rat, n+1)
B[0] = big.NewRat(1, 1)
for m := 1; m <= n; m++ {
    // binom(m+1, m) B_m = -sum_{j<m} binom(m+1, j) B_j, and binom(m+1, m) = m+1
    s := new(big.Rat)
    for j := 0; j < m; j++ {
        b := new(big.Rat).SetInt(new(big.Int).Binomial(int64(m+1), int64(j)))
        s.Add(s, b.Mul(b, B[j]))
    }
    B[m] = s.Quo(s.Neg(s), big.NewRat(int64(m+1), 1))
}
```

It returns $B_6 = \frac{1}{42}$ and $B_8 = -\frac{1}{30}$, then $\zeta(2) = 1.6449341$, $\zeta(4) = 1.0823232$, $\zeta(6) = \frac{\pi^6}{945} = 1.0173431$ and $\zeta(8) = \frac{\pi^8}{9450}$. The direct sums converge slowly. The tail $\frac{\pi^2}{6} - \sum_{n \le N} \frac{1}{n^2}$ lies between $\frac{1}{N+1}$ and $\frac{1}{N}$ by the integral test (@eq:tech-tail-bounds). At $N = 10$ it is $0.0952$, as in @fig:res-basel. N5 found $\zeta(2)$ by residues (@prop:res-basel), and also $\sum_n \frac{1}{1 + n^2} = \pi \coth \pi \approx 3.1533$ (@eq:res-sum-b with $b = 1$). Chapter 7 finds this sum again by the Poisson summation formula.

::: check chk:ltwo-sums
1. Compute $\zeta(6)$ from $B_6 = \frac{1}{42}$.
2. Why does the proof of @eq:ltwo-bernoulli-series need $k \ge 2$? What does the Fourier series of $g_1$ give at $x = 0$?
3. Put $x = \frac12$ and $k = 2$ in @eq:ltwo-bernoulli-series to find $\sum_{n \ge 1} \frac{(-1)^n}{n^2}$.
:::
