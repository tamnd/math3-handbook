---
title: Latin hypercube sampling
---

One point per cube needs $k^d$ points, too many when $d$ is large. Latin hypercube sampling keeps a part of the gain with any $n$. It stratifies each coordinate on its own: in each coordinate, the $n$ points fall one in each of the $n$ intervals of length $1/n$.

::: definition def:vred-latin-hypercube (Latin hypercube sample) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Let $n \ge 1$. Let $\tau_1, \dots, \tau_d$ be independent uniform random bijections from $\{1, \dots, n\}$ onto $\{0, \dots, n - 1\}$, and let the $V_{ij}$, $1 \le i \le n$, $1 \le j \le d$, be independent and uniform on $[0, 1)$ and independent of the $\tau_j$. The points

$$ X_i = (X_{i1}, \dots, X_{id}) , \qquad X_{ij} = \frac{\tau_j(i) + V_{ij}}{n} , $$

form a Latin hypercube sample. The estimator $\hat{\theta}_{\mathrm{LHS}} = \frac{1}{n} \sum_{i=1}^{n} f(X_i)$ is **Latin hypercube sampling**.
:::

For a fixed $i$, the number $\tau_j(i)$ is uniform on $\{0, \dots, n - 1\}$ and independent of $V_{ij}$, so $X_{ij}$ is uniform on $[0, 1)$. The coordinates of $X_i$ use different $\tau_j$ and different $V_{ij}$, so they are independent. So each $X_i$ is uniform on the cube, and $\hat{\theta}_{\mathrm{LHS}}$ is unbiased. The points are not independent of each other. In the square, the sample looks like $n$ rooks on an $n \times n$ board that do not attack each other, as in @fig:vred-latin.

::: figure fig:vred-latin {fig=c13-vred-latin width=0.42}
A Latin hypercube sample with $n = 8$ points in the square, from NumPy's generator with the seed 3700. Each of the 8 columns and each of the 8 rows holds exactly one point. The column and the row of the lowest point are shaded.
:::

```go file=examples/C13/varred/varred.go region=latin
x := make([][]float64, n)
for i := range x {
    x[i] = make([]float64, d)
}
for j := 0; j < d; j++ {
    perm := r.Perm(n)
    for i := range n {
        x[i][j] = (float64(perm[i]) + r.Float64()) / float64(n)
    }
}
return x
```

## Additive functions

::: proposition prop:vred-latin-additive (Latin hypercubes for additive functions) {lean="none: not in Mathlib"}
Let $f(x) = \sum_{j=1}^{d} f_j(x_j)$ with $f_j \in L^2[0, 1]$. Let $T_j = \frac{1}{n} \sum_{m=0}^{n-1} f_j((m + W_m)/n)$ with independent uniform $W_m$, the estimator of $\int_0^1 f_j$ with one point in each interval $[m/n, (m + 1)/n)$. Then

$$ \operatorname{Var} \hat{\theta}_{\mathrm{LHS}} = \sum_{j=1}^{d} \operatorname{Var} T_j . $$

If each $f_j$ has the Lipschitz constant $L_j$, then $\operatorname{Var} \hat{\theta}_{\mathrm{LHS}} \le \sum_j L_j^2/(12 n^3)$.
:::

::: proof
Fix $j$, and let $W_{mj} = V_{\tau_j^{-1}(m), j}$ for $m = 0, \dots, n - 1$. Since $i \mapsto \tau_j(i)$ is a bijection,

$$ \sum_{i=1}^{n} f_j(X_{ij}) = \sum_{m=0}^{n-1} f_j\Big( \frac{m + W_{mj}}{n} \Big) . $$

*The $W_{mj}$ are independent and uniform.* Let $B_0, \dots, B_{n-1}$ be Borel sets and $s$ a bijection. On the event $\{\tau_j = s\}$ we have $W_{mj} = V_{s^{-1}(m), j}$, and the $V$ are independent of $\tau_j$. So

$$ \mathbb{P}(W_{mj} \in B_m \text{ for all } m, \ \tau_j = s) = \prod_{m} \lambda(B_m) \, \mathbb{P}(\tau_j = s) . $$

Sum over $s$. The $W_{mj}$, $m < n$, are independent and uniform, so the sum above divided by $n$ has the law of $T_j$.

*Different coordinates are independent.* The $j$-th sum is a function of $\tau_j$ and $V_{1j}, \dots, V_{nj}$. For different $j$ these families are disjoint and independent, so the $d$ sums are independent. Now $\hat{\theta}_{\mathrm{LHS}}$ is the sum over $j$ of these terms divided by $n$, and @thm:variance-of-sum gives the formula.

*Lipschitz parts.* $T_j$ is the estimator of @thm:vred-stratified-lipschitz in dimension 1 with $k = n$. So $\operatorname{Var} T_j \le L_j^2 n^{-3}/12$.
:::

Compare with crude sampling, where the variance is $\sum_j \operatorname{Var} f_j(U_j)/n$. For an additive Lipschitz $f$, Latin hypercube sampling turns the order $n^{-1}$ into $n^{-3}$ in any dimension. Most functions are not additive, but many are close to an additive function.

## The additive part of a function

Let $f \in L^2[0, 1]^d$ and $U$ uniform on the cube. For each $j$ let $g_j(t) = \mathbb{E}[f(U) \mid U_j = t] - \theta$. By Fubini's theorem (@thm:fub-fubini), $g_j(t)$ is the integral of $f$ over the other $d - 1$ coordinates with $x_j = t$, minus $\theta$, for almost every $t$. The *additive part* of $f$ is $f_{\mathrm{add}}(x) = \theta + \sum_j g_j(x_j)$, and the *rest* is $r = f - f_{\mathrm{add}}$. Then

$$ \operatorname{Var} f(U) = \sum_{j=1}^{d} \operatorname{Var} g_j(U_j) + \operatorname{Var} r(U) . $$ {#eq:vred-anova}

To prove this, note that the $g_j(U_j)$ are independent with the mean 0, so they are uncorrelated. For $\varphi \in L^2[0, 1]$, Fubini's theorem gives $\mathbb{E}[f(U)\varphi(U_j)] = \mathbb{E}[(\theta + g_j(U_j))\varphi(U_j)]$. The same holds for $f_{\mathrm{add}}$, since $\mathbb{E}[g_l(U_l)\varphi(U_j)] = 0$ for $l \ne j$. So $r(U)$ is uncorrelated with each $g_j(U_j)$, and @prop:jd-covariance-rules gives @eq:vred-anova.

For the product $f$ of @eq:mcin-exp-product in $d = 5$, each $g_j(t) = e^t/(e - 1) - 1$ has the variance $0.081977$. So the additive part has the variance $0.4099$, which is 84.9% of $\sigma^2 = 0.4828$, and the rest has $0.0729$. The program ran $20\,000$ Latin hypercube estimates for each $n$, with the seeds $(11, n)$.

| $n$ | 16 | 64 | 256 | 1024 |
| --- | --- | --- | --- | --- |
| $n \operatorname{Var} \hat{\theta}_{\mathrm{LHS}}$ | $0.0791 \pm 0.0009$ | $0.0742 \pm 0.0008$ | $0.0732 \pm 0.0007$ | $0.0733 \pm 0.0007$ |

The values tend to about $0.073$, close to the variance $0.0729$ of the rest. So in this example Latin hypercube sampling removes the additive part and leaves the rest, with a gain of about 6.6 over crude sampling. We have not proved this limit, and we do not use it.

## A bound for all functions

Can Latin hypercube sampling be much worse than crude sampling? Owen proved that it cannot.

::: theorem thm:vred-latin-owen (Owen's bound) {lean="none: not in Mathlib"}
Let $n \ge 2$ and $f \in L^2[0, 1]^d$ with $\sigma^2 = \operatorname{Var} f(U)$. Then

$$ \operatorname{Var} \hat{\theta}_{\mathrm{LHS}} \le \frac{\sigma^2}{n - 1} . $$
:::

We state this theorem from [@owen1997], where Latin hypercube sampling appears as a special case of scrambled net quadrature. So with $n$ points, Latin hypercube sampling is never worse than crude sampling with $n - 1$ points. @exr:vred-latin-owen-bound proves the bound by our own route, which writes the covariance of two points as a sum over the subsets of the coordinates. @exr:vred-latin-product computes the exact variance for $f(x) = x_1 x_2$.

::: check chk:vred-latin

1. In a Latin hypercube sample with $n = 5$ in $d = 3$, how many points have their first coordinate in $[0.2, 0.4)$?
2. For $f(x) = x_1 + 2x_2$ on the square, bound the variance of $\hat{\theta}_{\mathrm{LHS}}$ with $n = 10$.
3. Two points $X_1$ and $X_2$ of a Latin hypercube sample with $n = 2$: what is $X_{11} + X_{21}$ in law? Are $X_1$ and $X_2$ independent?
:::
