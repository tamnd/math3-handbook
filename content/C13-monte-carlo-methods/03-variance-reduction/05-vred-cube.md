---
title: Stratifying the cube
---

Now take the finest stratification of the cube: $n = k^d$ small cubes and one point in each. For a smooth $f$, the variance inside a small cube is small, and the error falls faster than $n^{-1/2}$. This section proves the rate $n^{-1/2 - 1/d}$, which @sec:mcin-randomized promised.

Let $k \ge 1$ and $n = k^d$. For $c \in \{0, 1, \dots, k - 1\}^d$, let $C_c = \prod_j [c_j/k, (c_j + 1)/k)$ be the small cube with the corner $c/k$, and let $m_c$ be its centre. Let the $U_c$ be independent, with $U_c$ uniform on $C_c$. The estimator is

$$ \hat{\theta}_{\mathrm{cube}} = \frac{1}{n} \sum_{c} f(U_c) . $$

It is the stratified estimator of @def:vred-stratified-estimator with the $n$ cubes as strata, $p_c = 1/n$ and one point in each. The program draws the points cube by cube, and it counts through the cubes like an odometer in base $k$.

```go file=examples/C13/varred/varred.go region=cube
idx := make([]int, d)
x := make([]float64, d)
n := 1
for range d {
    n *= k
}
s := 0.0
for range n {
    for j := range x {
        x[j] = (float64(idx[j]) + r.Float64()) / float64(k)
    }
    s += f(x)
    for j := 0; j < d; j++ { // the next cube, as an odometer in base k
        idx[j]++
        if idx[j] < k {
            break
        }
        idx[j] = 0
    }
}
return s / float64(n)
```

::: theorem thm:vred-stratified-lipschitz (One point per cube for Lipschitz functions) {lean="none: not in Mathlib"}
Let $f : [0, 1]^d \to \mathbb{R}$ satisfy $\lvert f(x) - f(y) \rvert \le L \lvert x - y \rvert$ for the Euclidean norm, and let $n = k^d$. Then $\hat{\theta}_{\mathrm{cube}}$ is unbiased, and

$$ \Big( \mathbb{E} \big( \hat{\theta}_{\mathrm{cube}} - \theta \big)^2 \Big)^{1/2} \le \frac{L \sqrt{d}}{\sqrt{12}} \, n^{-1/2 - 1/d} \le \frac{L \sqrt{d}}{2} \, n^{-1/2 - 1/d} . $$
:::

::: proof
*Unbiased.* $U_c$ has the density $n$ on $C_c$, so $\mathbb{E} f(U_c) = n \int_{C_c} f$. The cubes cover $[0, 1)^d$, and the rest of the closed cube is a null set. So $\mathbb{E}\hat{\theta}_{\mathrm{cube}} = \sum_c \int_{C_c} f = \theta$.

*Variance.* The terms are independent, so by @thm:variance-of-sum,

$$ \operatorname{Var} \hat{\theta}_{\mathrm{cube}} = \frac{1}{n^2} \sum_c \operatorname{Var} f(U_c) . $$

The variance of a random variable is at most its mean square distance from any constant. With the constant $f(m_c)$ and the Lipschitz bound,

$$ \operatorname{Var} f(U_c) \le \mathbb{E}(f(U_c) - f(m_c))^2 \le L^2 \, \mathbb{E} \lvert U_c - m_c \rvert^2 = L^2 \sum_{j=1}^{d} \mathbb{E}(U_{c,j} - m_{c,j})^2 = \frac{L^2 d}{12 k^2} , $$

since each $U_{c,j} - m_{c,j}$ is uniform on $[-\frac{1}{2k}, \frac{1}{2k}]$, with the second moment $\frac{1}{12k^2}$. There are $n$ cubes, and $k^2 = n^{2/d}$. So

$$ \operatorname{Var} \hat{\theta}_{\mathrm{cube}} \le \frac{1}{n^2} \cdot n \cdot \frac{L^2 d}{12 \, n^{2/d}} = \frac{L^2 d}{12} \, n^{-1 - 2/d} . $$

Take the square root, and use $\sqrt{12} > 2$.
:::

The rate has two parts. The factor $n^{-1/2}$ comes from the $n$ independent terms, as in crude Monte Carlo. The extra factor $n^{-1/d} = 1/k$ comes from the size of the cubes. In one variable the rate is $n^{-3/2}$. In high dimension the extra factor is close to 1, and the method needs $n = k^d$ points, which grows fast with $d$. @fig:vred-strata compares a stratified sample with a crude one.

::: figure fig:vred-strata {fig=c13-vred-strata width=0.85}
(a) One uniform point in each square of an $8 \times 8$ grid, from NumPy's generator with the seed 3600. (b) Sixty-four independent uniform points with the seed 3601, on the same grid. In (b), 23 of the 64 squares are empty, and the fullest square holds four points. The mean number of empty squares for 64 crude points is $64(63/64)^{64} = 23.4$.
:::

## The link with Chapter 1

Chapter 1 defines the class $F_d$ of functions on $[0, 1]^d$ with the Lipschitz constant 1 for the sup norm, and the worst-case error $e_{\mathrm{ran}}$ of a randomized rule (@def:mcin-randomized-rule). The estimator $\hat{\theta}_{\mathrm{cube}}$ is such a rule: its nodes $U_c$ and its weights $1/n$ do not depend on $f$.

For $f \in F_d$ the proof above gives a sharper bound without the factor $\sqrt{d}$. Indeed $\lvert f(U_c) - f(m_c) \rvert \le \max_j \lvert U_{c,j} - m_{c,j} \rvert \le \frac{1}{2k}$, so $\operatorname{Var} f(U_c) \le \frac{1}{4k^2}$, and the same steps give

$$ e_{\mathrm{ran}}(\hat{\theta}_{\mathrm{cube}}, F_d) \le \frac{1}{2} \, n^{-1/2 - 1/d} . $$

This is the upper bound that @sec:mcin-randomized announced. For the lower bound, Chapter 1 does two different things. In @exr:mcin-randomized-lower it proves that every randomized rule of @def:mcin-randomized-rule has $e_{\mathrm{ran}}(Q, F_d) \ge n^{-1/2 - 1/d}/((d + 1) 2^{d + 3 + 1/d})$. These are the rules whose nodes do not depend on the values of $f$. For rules that choose their nodes after they see values of $f$, or that use the values in a nonlinear way, Chapter 1 only states the lower bound of the same order, with its source [@novak2016, Theorem 3]. So for the rules of @def:mcin-randomized-rule the order $n^{-1/2 - 1/d}$ is exact, with constants that differ by a factor that depends on $d$. The case $d = 1$ is @exr:mcin-stratified-one.

## A test of the bound

Take $d = 2$ and $f(x) = x_1 + x_2$. Its Euclidean Lipschitz constant is $L = \sqrt{2}$, so the theorem gives the bound $2 n^{-1}/\sqrt{12}$. The exact error is smaller. Each $f(U_c)$ has the variance $\frac{2}{12k^2}$, so the root mean square error is $1/(\sqrt{6} \, n)$. The crude error is $1/\sqrt{6n}$, since $\operatorname{Var} f = \frac{1}{6}$. The program ran $10^5$ estimates for each $k$, with the seeds $(9, k)$.

| $k$ | $n$ | exact error | simulated error | bound $L\sqrt{d}\,n^{-1/2-1/d}/\sqrt{12}$ | crude error |
| --- | --- | --- | --- | --- | --- |
| 2 | 4 | $1.021 \cdot 10^{-1}$ | $(1.024 \pm 0.002) \cdot 10^{-1}$ | $1.443 \cdot 10^{-1}$ | $2.041 \cdot 10^{-1}$ |
| 4 | 16 | $2.552 \cdot 10^{-2}$ | $(2.545 \pm 0.006) \cdot 10^{-2}$ | $3.608 \cdot 10^{-2}$ | $1.021 \cdot 10^{-1}$ |
| 8 | 64 | $6.379 \cdot 10^{-3}$ | $(6.389 \pm 0.014) \cdot 10^{-3}$ | $9.021 \cdot 10^{-3}$ | $5.103 \cdot 10^{-2}$ |
| 16 | 256 | $1.595 \cdot 10^{-3}$ | $(1.591 \pm 0.003) \cdot 10^{-3}$ | $2.255 \cdot 10^{-3}$ | $2.552 \cdot 10^{-2}$ |

The bound is too large by the factor $\sqrt{2}$, because the bound $\lvert x - m \rvert^2$ ignores that $f$ changes only along the diagonal. The order is right: the error falls by 4 when $k$ doubles, while the crude error falls by 2. @exr:vred-cube-sharp shows for $f(x) = x_1$ that the order $n^{-1/2 - 1/d}$ cannot be improved for this estimator.

::: check chk:vred-cube

1. For $d = 3$ and $L = 1$, which $k$ gives a bound of at most $10^{-4}$ in the theorem? How many points is this?
2. Why is the variance of a random variable at most its mean square distance from a constant?
3. Is $\hat{\theta}_{\mathrm{cube}}$ unbiased for an $f$ that is not Lipschitz but only integrable?
:::
