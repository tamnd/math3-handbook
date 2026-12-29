---
title: Antithetic variates
---

P1 met antithetic pairs in one variable (@prop:sim-antithetic). For $U$ uniform on $(0, 1)$ and a function $h$ with $\mathbb{E} h(U)^2 < \infty$, the pair mean $A = \frac{1}{2}(h(U) + h(1 - U))$ has $\operatorname{Var} A = \frac{1}{2}\sigma^2(1 + \rho)$, where $\rho$ is the correlation of $h(U)$ and $h(1 - U)$. P1 states that $\rho \le 0$ for a monotone $h$ and leaves the proof to @exr:sim-antithetic-monotone. In this section we prove the same fact in $d$ variables.

For $u \in [0, 1]^d$ write $1 - u = (1 - u_1, \dots, 1 - u_d)$. The **antithetic variates** estimator with $m$ pairs is

$$ \hat{\theta}_{\mathrm{anti}} = \frac{1}{m} \sum_{i=1}^{m} \frac{f(U_i) + f(1 - U_i)}{2} , $$

with $U_1, \dots, U_m$ independent and uniform on $[0, 1]^d$. It uses $2m$ values of $f$. The point $1 - U_i$ is uniform too, so the estimator is unbiased. The two values in a pair are not independent, and this is the purpose: we want them to be negatively correlated.

```go file=examples/C13/varred/varred.go region=antithetic
x := make([]float64, d)
y := make([]float64, d)
s := 0.0
for range pairs {
    fill(x, r)
    for j := range x {
        y[j] = 1 - x[j]
    }
    s += (f(x) + f(y)) / 2
}
return s / float64(pairs)
```

## Increasing functions are positively correlated

We say that $f : \mathbb{R}^d \to \mathbb{R}$ is *nondecreasing in each coordinate* if $f(x) \le f(y)$ whenever $x_j \le y_j$ for all $j$. The next lemma is known as Harris's inequality.

::: lemma lem:vred-monotone-correlation (Increasing functions of independent coordinates) {lean="none: Harris's inequality is not in Mathlib"}
Let $U = (U_1, \dots, U_d)$ have independent real coordinates, with any laws. Let $f, g : \mathbb{R}^d \to \mathbb{R}$ be bounded Borel functions that are nondecreasing in each coordinate. Then $\operatorname{Cov}(f(U), g(U)) \ge 0$.
:::

::: proof
*The case $d = 1$.* Let $U'$ be independent of $U = U_1$ with the same law. For all real $u$ and $u'$,

$$ (f(u) - f(u'))(g(u) - g(u')) \ge 0 , $$

since both factors are $\ge 0$ when $u \ge u'$, and both are $\le 0$ when $u < u'$. Take the mean. By @prop:indep-mean-product, $\mathbb{E}[f(U) g(U')] = \mathbb{E} f(U) \, \mathbb{E} g(U')$, and $U'$ has the law of $U$. So the mean of the product is $2\mathbb{E}[f(U) g(U)] - 2\mathbb{E} f(U) \, \mathbb{E} g(U) = 2\operatorname{Cov}(f(U), g(U)) \ge 0$.

*From $d - 1$ to $d$.* Let $d \ge 2$, and assume the lemma for $d - 1$ coordinates with any laws. Let $\mu'$ be the law of $U' = (U_1, \dots, U_{d-1})$ and $\nu$ the law of $U_d$. By @prop:indep-product-law, the law of $U$ is the product $\mu' \otimes \nu$ (@def:fub-product-measure). For $x' \in \mathbb{R}^{d-1}$ let

$$ F(x') = \int f(x', t) \, \nu(dt) , \quad G(x') = \int g(x', t) \, \nu(dt) , \quad H(x') = \int f(x', t) g(x', t) \, \nu(dt) . $$

Let $M$ bound $\lvert f \rvert$ and $\lvert g \rvert$. Tonelli's theorem (@thm:fub-tonelli), applied to $f + M \ge 0$, shows that $F + M$ is Borel, so $F$ is Borel. The same holds for $G$ and $H$. All three are bounded by $M$ or $M^2$.

Fix $x'$. The functions $t \mapsto f(x', t)$ and $t \mapsto g(x', t)$ are bounded, Borel and nondecreasing. The case $d = 1$ for a variable with the law $\nu$ gives $H(x') \ge F(x') G(x')$. Also, if $x'_j \le y'_j$ for all $j < d$, then $f(x', t) \le f(y', t)$ for every $t$, so $F(x') \le F(y')$. So $F$ and $G$ are bounded, Borel and nondecreasing in each coordinate. The lemma for $d - 1$ coordinates gives $\int F G \, d\mu' \ge \int F \, d\mu' \int G \, d\mu'$.

Fubini's theorem (@thm:fub-fubini) for the bounded functions $fg$, $f$ and $g$ on $\mu' \otimes \nu$ now gives

$$ \mathbb{E}[f(U) g(U)] = \int H \, d\mu' \ge \int F G \, d\mu' \ge \int F \, d\mu' \int G \, d\mu' = \mathbb{E} f(U) \, \mathbb{E} g(U) . $$
:::

The lemma also holds when, for each $j$, both $f$ and $g$ are nonincreasing in $x_j$: replace $U_j$ by $-U_j$, which keeps the coordinates independent. It fails when $f$ and $g$ go in opposite directions in some coordinate. It also fails for dependent coordinates, and @exr:vred-dependent-harris gives an example. The functions must be Borel so that $f(U)$ is a random variable. In one variable a monotone function is Borel. In the plane, the set $\{x_1 + x_2 > 0\}$ together with any part of the line $x_1 + x_2 = 0$ has a nondecreasing indicator, so we keep the condition.

## The antithetic theorem

::: theorem thm:vred-antithetic-monotone (Antithetic pairs for monotone functions) {lean="none: not in Mathlib"}
Let $U$ be uniform on $[0, 1]^d$, and let $f : [0, 1]^d \to \mathbb{R}$ be Borel, nondecreasing in each coordinate, with $\sigma^2 = \operatorname{Var} f(U) < \infty$. Then $\operatorname{Cov}(f(U), f(1 - U)) \le 0$, and

$$ \operatorname{Var} \frac{f(U) + f(1 - U)}{2} = \frac{\sigma^2 + \operatorname{Cov}(f(U), f(1 - U))}{2} \le \frac{\sigma^2}{2} . $$
:::

::: proof
The coordinates of $U$ are independent and uniform on $[0, 1]$ by @prop:indep-product-law, since Lebesgue measure on the cube is the product of its factors. The map $u \mapsto 1 - u$ keeps this law, so $f(1 - U)$ has the law of $f(U)$ and the variance $\sigma^2$.

*Bounded $f$.* Let $g(u) = -f(1 - u)$. If $u_j \le v_j$ for all $j$, then $1 - u_j \ge 1 - v_j$, so $f(1 - u) \ge f(1 - v)$ and $g(u) \le g(v)$. Extend $f$ and $g$ to $\mathbb{R}^d$ by their values at the nearest point of the cube, which keeps them bounded, Borel and nondecreasing. @lem:vred-monotone-correlation gives $\operatorname{Cov}(f(U), -f(1 - U)) \ge 0$.

*Square-integrable $f$.* Let $f_M = \max(-M, \min(f, M))$. It is bounded, Borel and nondecreasing in each coordinate, so $\operatorname{Cov}(f_M(U), f_M(1 - U)) \le 0$. As $M \to \infty$, $f_M(U) \to f(U)$ pointwise with $\lvert f_M(U) - f(U) \rvert^2 \le f(U)^2$. Dominated convergence gives $f_M(U) \to f(U)$ in $L^2$, and $f_M(1 - U) \to f(1 - U)$ in $L^2$ for the same reason. The covariance is continuous in $L^2$ by the Cauchy-Schwarz inequality, so $\operatorname{Cov}(f(U), f(1 - U)) \le 0$.

The formula for the variance follows from @prop:jd-covariance-rules: the variance of $\frac{1}{2}(X + Y)$ is $\frac{1}{4}(\operatorname{Var} X + 2\operatorname{Cov}(X, Y) + \operatorname{Var} Y)$, with $\operatorname{Var} X = \operatorname{Var} Y = \sigma^2$.
:::

The bound $\sigma^2/2$ is the variance of the mean of two independent values. So for a monotone $f$, an antithetic pair is never worse than two independent points, and $m$ pairs are never worse than $2m$ crude points. The same proof works when $f$ is nonincreasing in some coordinates and nondecreasing in the others. For an $f$ that is not monotone, the pair can be worse, and @exr:vred-antithetic-worse doubles the variance.

## The gain falls with the dimension

Take the product $f(x) = \prod_{j=1}^{d} e^{x_j}/(e - 1)$ of @eq:mcin-exp-product. It is increasing in each coordinate, so the theorem applies. Its variance is $\sigma_d^2 = 1.081977^d - 1$. Since $e^{u} e^{1 - u} = e$ and the factors are independent,

$$ \operatorname{Cov}(f(U), f(1 - U)) = \Big( \frac{e}{(e - 1)^2} \Big)^d - 1 = 0.920674^d - 1 . $$

A pair costs two values of $f$, so its work-normalized variance is $2 \operatorname{Var} A = \sigma_d^2 + \operatorname{Cov}$. The program gives this table from these formulas.

| $d$ | $\sigma_d^2$ | $\operatorname{Cov}(f(U), f(1 - U))$ | $\sigma_d^2 + \operatorname{Cov}$ | gain |
| --- | --- | --- | --- | --- |
| 1 | $0.0820$ | $-0.0793$ | $0.0027$ | $30.9$ |
| 2 | $0.1707$ | $-0.1524$ | $0.0183$ | $9.32$ |
| 5 | $0.4828$ | $-0.3385$ | $0.1443$ | $3.35$ |
| 10 | $1.1988$ | $-0.5624$ | $0.6363$ | $1.88$ |

The covariance can never fall below $-1$, but $\sigma_d^2$ grows without bound. So the correlation tends to 0, and the gain tends to 1 as $d$ grows. In one variable, $e^U$ and $e^{1 - U}$ are almost exact mirror images; in many variables, flipping all coordinates at once moves $f$ in a less predictable way. @fig:vred-antithetic shows the case $d = 1$.

::: figure fig:vred-antithetic {fig=c13-vred-antithetic width=0.5}
Five antithetic pairs for $e^x$ on $[0, 1]$, from NumPy's generator with the seed 3400. Each pair $(u, e^u)$ and $(1 - u, e^{1 - u})$ is joined by a chord. The pair mean is the height of the midpoint of the chord, on the line $x = \frac{1}{2}$. All five midpoints lie close to the dashed line at height $e - 1$, while the single values spread from 1 to $e$.
:::

::: check chk:vred-antithetic

1. Let $f(x) = x^2$ on $[0, 1]$. Is $\operatorname{Cov}(f(U), f(1 - U))$ negative? Compute it.
2. Where does the proof of the lemma use that $f$ and $g$ are bounded?
3. In the table, about how many antithetic pairs give the same variance in $d = 5$ as 1000 crude values of $f$?
:::
