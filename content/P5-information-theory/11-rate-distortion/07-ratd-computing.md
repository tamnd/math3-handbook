---
title: Computing the function
---

A table of distortions need not lead to a short formula for $R(D)$. But it is the smallest value of a convex function under one linear condition, so a computer can find it. We first remove the condition. We put a price $s > 0$, in bits, on each unit of distortion and look for the smallest value of $I(p, W) + s \, d(p, W)$.

@fig:ratd-slope shows the meaning. All points $(d(p, W), I(p, W))$ lie on or above the curve $R$. The test channels with $I + s \, d = c$ lie on a line with the slope $-s$. The smallest $c$ belongs to the lowest line that still touches the curve.

::: figure fig:ratd-slope {fig=p5-ratd-slope width=0.8}
The curve $R$ of the coin with $p = 0.2$ and its tangent with the slope $-\log 9 = -3.17$. The line touches the curve at $D = 0.1$ and meets the vertical axis at $A(s) = 0.570$. No test channel lies below the line.
:::

## A minimum over laws

For a law $r$ on the answers and a slope $s > 0$ let
$$ Z_r(x) = \sum_{\hat x} r(\hat x) \, 2^{-s \, d(x, \hat x)} , \qquad F(r) = - \sum_x p(x) \log Z_r(x) . $$ {#eq:ratd-free}
Since $d$ is finite, $0 < Z_r(x) \le 1$. The law $r$ also gives a test channel
$$ W^r(\hat x \mid x) = \frac{r(\hat x) \, 2^{-s \, d(x, \hat x)}}{Z_r(x)} . $$ {#eq:ratd-tilted}
It prefers the answers with a small distortion, and the more so the larger $s$ is.

::: theorem thm:ratd-slope (One slope) {lean="none: not in Mathlib"}
Let $p$ be a law on $\mathcal{X}$, $d$ a distortion function and $s > 0$.

1. The smallest values in the next line exist, and they are equal:
$$ A(s) := \min_W \big( I(p, W) + s \, d(p, W) \big) = \min_r F(r) . $$ {#eq:ratd-slope}
If $r$ is a best law, then $W^r$ is a best matrix, and $r$ is the law of its output.
2. Put $A(0) = 0$. For each $D > D_{\min}$, $R(D) = \max_{s \ge 0} \big( A(s) - s D \big)$.
:::

::: proof
*Part 1.* For a matrix $W$ and a law $r$ let $G(W, r) = \sum_x p(x) D(W_x \,\Vert\, r) + s \, d(p, W)$, where the value $\infty$ is allowed. Let $q$ be the output law of $W$. By @lem:cpty-compensation
$$ G(W, r) = I(p, W) + s \, d(p, W) + D(q \,\Vert\, r) . $$ {#eq:ratd-g-one}
So for a fixed $W$ the best $r$ is $q$, and the smallest value is $I(p, W) + s \, d(p, W)$. Now fix $r$. We insert $s \, d(x, \hat x) = -\log 2^{-s d(x, \hat x)}$ and get
$$ G(W, r) = \sum_x p(x) \sum_{\hat x} W(\hat x \mid x) \log \frac{W(\hat x \mid x)}{r(\hat x) \, 2^{-s d(x, \hat x)}} = F(r) + \sum_x p(x) \, D(W_x \,\Vert\, W^r_x) . $$ {#eq:ratd-g-two}
So for a fixed $r$ the best $W$ is $W^r$, and the smallest value is $F(r)$.

The laws $r$ form a compact set, and $F$ is continuous on it, so a best $r$ exists. The test channels form a compact set also, so a best $W$ exists. Both sides of @eq:ratd-slope are the smallest value of $G$ over all pairs $(W, r)$, so they are equal. If $r$ is best, then $W^r$ satisfies $I(p, W^r) + s \, d(p, W^r) + D(q \,\Vert\, r) = F(r) = A(s)$. The first two terms are at least $A(s)$. So $D(q \,\Vert\, r) = 0$, which means $q = r$, and $W^r$ is best.

*Part 2.* Let $W$ be a best matrix for $D$. For $s > 0$, $A(s) \le I(p, W) + s \, d(p, W) \le R(D) + sD$, and for $s = 0$ this is clear. So $R(D) \ge A(s) - sD$ for all $s \ge 0$.

For the equality we need a line through $(D, R(D))$ that stays below the curve. For $D_1 < D < D_2$ the convexity says that the slope from $D_1$ to $D$ is at most the slope from $D$ to $D_2$. Let $-s$ be the supremum of the first slopes. Then $R(D') \ge R(D) - s(D' - D)$ for all $D' \ge D_{\min}$. Since $R$ does not increase, $s \ge 0$. For each matrix $W$ with the distortion $D'$ we get $I(p, W) + s D' \ge R(D') + s D' \ge R(D) + sD$. So $A(s) \ge R(D) + sD$.
:::

How do we see that a law $r$ is the best one? For capacity we had the test of @thm:cpty-kkt. Here it is similar. For each answer let
$$ c_r(\hat x) = \sum_x p(x) \, \frac{2^{-s \, d(x, \hat x)}}{Z_r(x)} . $$ {#eq:ratd-factor}
Then $\sum_{\hat x} r(\hat x) c_r(\hat x) = \sum_x p(x) \frac{Z_r(x)}{Z_r(x)} = 1$.

::: theorem thm:ratd-kkt (Test for the best law) {lean="none: not in Mathlib"}
A law $r$ is best in @eq:ratd-slope if and only if $c_r(\hat x) \le 1$ for all answers $\hat x$. Then $c_r(\hat x) = 1$ for each answer with $r(\hat x) > 0$. For every law $r$
$$ F(r) - A(s) \le \log \max_{\hat x} c_r(\hat x) . $$ {#eq:ratd-stop}
:::

::: proof
Let $r$ and $r'$ be laws. By Jensen's inequality (@prop:jensen-finite) for the logarithm
$$ F(r) - F(r') = \sum_x p(x) \log \frac{Z_{r'}(x)}{Z_r(x)} \le \log \sum_x p(x) \frac{Z_{r'}(x)}{Z_r(x)} = \log \sum_{\hat x} r'(\hat x) \, c_r(\hat x) . $$
The last sum is at most the maximum of $c_r$. For a best $r'$ this is @eq:ratd-stop. So $c_r \le 1$ everywhere implies $F(r) \le A(s)$.

Conversely let $r$ be best. Move a part $\lambda$ of the weight to one answer $\hat x$, that is, take $r_\lambda = (1 - \lambda) r + \lambda \delta_{\hat x}$. Then $Z_{r_\lambda}(x) = Z_r(x) + \lambda (2^{-s d(x, \hat x)} - Z_r(x))$, and the derivative of $F(r_\lambda)$ at $\lambda = 0$ is
$$ - \log e \, \sum_x p(x) \, \frac{2^{-s d(x, \hat x)} - Z_r(x)}{Z_r(x)} = - \log e \, \big( c_r(\hat x) - 1 \big) . $$
It cannot be negative, so $c_r(\hat x) \le 1$. The mean of $c_r$ under $r$ is 1, so $c_r = 1$ wherever $r > 0$.
:::

::: example ex:ratd-unknown (The answer "unknown")
A fair bit may be answered by 0, 1 or "?". A right answer costs 0, the sign "?" costs 1, and a wrong bit costs 3. When should we say "?"?

Write $z = 2^{-s}$. By symmetry let $r$ give each bit the weight $u$ and the sign "?" the weight $1 - 2u$. Then $Z_r(x) = u(1 + z^3) + (1 - 2u) z$ for both $x$. The factor of a bit is $\frac{1 + z^3}{2 Z_r}$ and the factor of "?" is $\frac z{Z_r}$. So we compare $1 + z^3$ with $2z$. They are equal if $(z - 1)(z^2 + z - 1) = 0$, which for $s > 0$ means $z = \frac{\sqrt 5 - 1}2 = 0.618$ and $s = 0.694$.

For a larger $s$ the best law has $u = \frac12$, and "?" does not occur. For a smaller $s$ the best law always says "?". At $s = 0.694$ every $u$ in $[0, \frac12]$ passes the test. So the curve $R$ has a straight piece with this slope. It goes from the point $(0.573, 0.296)$ on the curve $1 - h(\frac D3)$ to the point $(1, 0)$. On this piece a mixture of both kinds of answers is best.
:::

## The iteration

The two minima in the proof show how to compute. Take any law $r$, go to the best $W$ for it, and then to the best $r$ for this $W$. Richard Blahut found this method in 1972, together with the one for capacity [@blahut1972]. The new law is $\sum_x p(x) W^r(\hat x \mid x) = r(\hat x) \, c_r(\hat x)$. So one step multiplies each weight by its factor.

```go file=examples/P5/distortion/distortion.go region=step
// Step returns the law after r in the iteration for the source p, the table d
// and the slope -s. It also returns F(r) and a lower bound for the least
// value of F.
func Step(p []float64, d [][]float64, s float64, r []float64) (next []float64, value, low float64) {
    c := make([]float64, len(r)) // the factors
    for x, row := range d {
        z := 0.0
        for a, w := range r {
            z += w * math.Exp2(-s*row[a])
        }
        value -= p[x] * math.Log2(z)
        for a := range r {
            c[a] += p[x] * math.Exp2(-s*row[a]) / z
        }
    }
    next = make([]float64, len(r))
    most := 0.0
    for a, w := range r {
        next[a] = w * c[a]
        most = max(most, c[a])
    }
    return next, value, value - math.Log2(most)
}
```

::: theorem thm:ratd-blahut (Blahut's iteration) {lean="none: not in Mathlib"}
Let $s > 0$, let $r_1$ be the uniform law on $\hat{\mathcal{X}}$, and let $r_{t+1}(\hat x) = r_t(\hat x) \, c_{r_t}(\hat x)$. All weights stay positive, $F(r_{t+1}) \le F(r_t)$, and for each $t \ge 1$
$$ 0 \le F(r_t) - A(s) \le \frac{\log \lvert \hat{\mathcal{X}} \rvert}t . $$ {#eq:ratd-blahut}
:::

::: proof
*No step goes up.* Each factor $c_r(\hat x)$ is positive, so the weights stay positive. Let $W_t = W^{r_t}$. Its output law is $r_{t+1}$. By @eq:ratd-g-two and @eq:ratd-g-one
$$ F(r_{t+1}) \le G(W_t, r_{t+1}) \le G(W_t, r_t) = F(r_t) . $$

*The gain of a step.* Let $r^*$ be a best law and $Z^* = Z_{r^*}$. For an answer with $r^*(\hat x) > 0$ the numbers $\pi(x \mid \hat x) = p(x) \, 2^{-s d(x, \hat x)} / Z^*(x)$ have the sum $c_{r^*}(\hat x) = 1$. So they form a law on $\mathcal{X}$, and $\sum_{\hat x} r^*(\hat x) \, \pi(x \mid \hat x) = p(x)$. With $Z_t = Z_{r_t}$ and Jensen's inequality for each law $\pi(\cdot \mid \hat x)$
$$ F(r_t) - A(s) = \sum_{\hat x} r^*(\hat x) \sum_x \pi(x \mid \hat x) \log \frac{Z^*(x)}{Z_t(x)} \le \sum_{\hat x} r^*(\hat x) \log \sum_x \frac{p(x) \, 2^{-s d(x, \hat x)}}{Z_t(x)} . $$
The last sum over $x$ is $c_{r_t}(\hat x) = \frac{r_{t+1}(\hat x)}{r_t(\hat x)}$.

*The sum over the steps.* Add this for $t = 1, \ldots, T$. The logarithms telescope:
$$ \sum_{t=1}^T \big( F(r_t) - A(s) \big) \le \sum_{\hat x} r^*(\hat x) \log \frac{r_{T+1}(\hat x)}{r_1(\hat x)} \le \log \lvert \hat{\mathcal{X}} \rvert , $$
because $r_{T+1}(\hat x) \le 1$ and $r_1(\hat x) = \frac1{\lvert \hat{\mathcal{X}} \rvert}$. The gaps do not increase, so the last one is at most their mean.
:::

The theorem is about the value $F(r_t)$. It makes no claim about the laws $r_t$. The bound @eq:ratd-stop tells us when to stop, as in @sec:cpty-blahut: after each step we know an interval that contains $A(s)$.

::: example ex:ratd-iteration (The coin once more)
Let $p = 0.2$ and $s = \log 9$. The fair start $r_1 = (0.5, 0.5)$ has $Z_{r_1}(x) = \frac12 (1 + \frac19) = \frac59$ for both $x$. The factors are $\frac95 (0.8 + \frac{0.2}9) = 1.48$ and $\frac95 (\frac{0.8}9 + 0.2) = 0.52$, so $r_2 = (0.74, 0.26)$.

| $t$ | 1 | 2 | 3 | 5 | 10 | 20 |
| --- | --- | --- | --- | --- | --- | --- |
| $r_t(1)$ | 0.5 | 0.26 | 0.1820 | 0.1394 | 0.1257 | 0.1250 |
| $F(r_t)$ | 0.84800 | 0.61272 | 0.57840 | 0.57051 | 0.56993 | 0.56993 |
| lower bound | 0.28240 | 0.46816 | 0.52760 | 0.55942 | 0.56939 | 0.56992 |

The limit is $A(s) = 0.56993$. With $D = 0.1$ this gives $R(0.1) = A(s) - 0.1 \, s = 0.56993 - 0.31699 = 0.2529$, the value of @ex:ratd-coin.
:::

To draw the whole curve, run the iteration for many slopes $s$. Each run gives a law $r$, and $W^r$ gives a point close to the curve.

::: check chk:ratd-computing
1. For the coin with $p = 0.2$ and $s = \log 9$, check with @thm:ratd-kkt that $r = (0.875, 0.125)$ is best.
2. A run ends with $F(r) = 0.8132$ and $\max c_r = 1.0007$. Between which numbers is $A(s)$?
3. How many steps does @eq:ratd-blahut ask for if there are 256 answers and the gap must be at most 0.01?
4. In @ex:ratd-unknown a wrong bit costs 2 in place of 3. When is "?" used?
:::
