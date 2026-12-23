---
title: The elementary renewal theorem
---

Almost sure convergence of $N_t / t$ does not by itself give the limit of the means $U(t)/t$. Wald's identity does.

::: theorem thm:renw-elementary (Elementary renewal theorem) {lean="none: the proof joins the strong law with Wald's identity and the case of infinite mean, a long argument that is not in Lean yet"}
For each renewal process, $\dfrac{U(t)}{t} \to \dfrac1\mu$ as $t \to \infty$. This is the **elementary renewal theorem**, and it holds for $\mu = \infty$ too.
:::

::: proof
*Lower bound.* Let $\mu < \infty$. Since $S_{N_t + 1} > t$, @eq:renw-wald gives $\mu (U(t) + 1) > t$. So $U(t)/t > 1/\mu - 1/t$, and $\liminf U(t)/t \ge 1/\mu$. For $\mu = \infty$ this bound is trivial.

*Upper bound.* The gap across $t$ may be long, so we cut the gaps. Let $c > 0$, and let $X_n^c = \min(X_n, c)$ with the mean $\mu_c \in (0, c]$. These are the gaps of a renewal process $(S_n^c)$ with counts $N_t^c$ and the renewal function $U^c$. Shorter gaps give more renewals, so $N_t \le N_t^c$. The renewal after $t$ comes at most $c$ after $t$, since $S^c_{N^c_t} \le t$. By @eq:renw-wald for the cut gaps, $\mu_c \, (U^c(t) + 1) = \mathbb{E}[S^c_{N^c_t + 1}] \le t + c$. So $U(t) \le U^c(t) \le (t + c)/\mu_c$ and $\limsup U(t)/t \le 1/\mu_c$ for each $c$. As $c \to \infty$, $\mu_c \to \mu$ by monotone convergence.
:::

In @fig:renw-function the difference $U(t) - t/\mu$ has a limit. To see this we need an equation for $U$.

## The renewal equation

Look at the first gap. If $X_1 > t$, then $N_t = 0$. If $X_1 = x \le t$, then $N_t$ is $1$ plus the count up to $t - x$ of the process that starts at $X_1$, and this process has the same law. With the distribution function $F$ of $X$ we get
$$ U(t) = F(t) + \mathbb{E}\big[U(t - X) \, \mathbf{1}_{\{X \le t\}}\big] . $$ {#eq:renw-function-equation}
Many other means satisfy such an equation. A **renewal equation** for a given function $z : [0, \infty) \to \mathbb{R}$ is
$$ Z(t) = z(t) + \mathbb{E}\big[Z(t - X) \, \mathbf{1}_{\{X \le t\}}\big] \quad (t \ge 0) . $$ {#eq:renw-equation}
The unknown is the function $Z$. A function on $[0, \infty)$ is *locally bounded* if it is bounded on each interval $[0, t]$.

::: proposition prop:renw-equation (The renewal equation) {lean="none: uniqueness for the renewal equation needs the convolution powers of the gap law, which are not in Lean yet"}
Let $z$ be measurable and locally bounded. Then @eq:renw-equation has exactly one measurable, locally bounded solution, and it is
$$ Z(t) = \mathbb{E}\Big[\sum_{n=0}^{N_t} z(t - S_n)\Big] . $$ {#eq:renw-solution}
:::

::: proof
Fix $T > 0$ and let $B = \sup_{[0, T]} |z|$. For $t \le T$ the sum in @eq:renw-solution has $N_t + 1$ terms, each at most $B$ in size. So $|Z(t)| \le B (1 + U(T))$, and $Z$ is locally bounded.

*It is a solution.* The term with $n = 0$ is $z(t)$. The others occur only if $X_1 \le t$. Given $X_1 = x \le t$, the times $S_n - X_1$ for $n \ge 1$ form a renewal process of the same law, so the mean of the other terms is $Z(t - x)$. Integrate over the law of $X_1$.

*There is only one.* Let $D$ be the difference of two locally bounded solutions. It satisfies $D(t) = \mathbb{E}[D(t - X) \mathbf{1}_{\{X \le t\}}]$. We apply this $n$ times, with a new independent gap each time, and get $D(t) = \mathbb{E}[D(t - S_n) \mathbf{1}_{\{S_n \le t\}}]$. So $|D(t)| \le \sup_{[0, t]} |D| \cdot \mathbb{P}(S_n \le t)$, which tends to $0$ as $n \to \infty$. So $D = 0$.
:::

If $X$ has a density $f$, the equation reads $Z(t) = z(t) + \int_0^t Z(t - s) f(s) \, ds$. On a grid the value at $t = mh$ depends only on the values before it.

::: algorithm alg:renw-equation (Solve a renewal equation on a grid)
The integral is replaced by the trapezoidal rule. The unknown $Z(mh)$ occurs in the term with $s = 0$ and is moved to the left side. The cost is of the order $n^2$.

```go file=examples/P4/renewal/renewal.go region=equation
// Equation solves Z(t) = z(t) + (integral of Z(t-s) f(s) over 0 < s < t) at the times 0, h, ..., nh, where f is the
// density of the gaps.
func Equation(z, f func(float64) float64, h float64, n int) []float64 {
    Z, d := make([]float64, n+1), make([]float64, n+1)
    for j := range d {
        d[j] = f(float64(j) * h)
    }
    Z[0] = z(0)
    for m := 1; m <= n; m++ {
        sum := Z[0] * d[m] / 2
        for j := 1; j < m; j++ {
            sum += Z[m-j] * d[j]
        }
        Z[m] = (z(float64(m)*h) + h*sum) / (1 - h*d[0]/2)
    }
    return Z
}
```
:::

::: lean alg:renw-equation
:::

For exponential gaps of mean $1$ the solution is $U(t) = t$. With the step $h = 0.0025$ the program is right to within $4 \cdot 10^{-5}$ on $[0, 10]$. For the lamp the errors for $h = 0.1$, $0.05$ and $0.01$ are $0.0124$, $0.0031$ and $0.00012$, so they fall like $h^2$.

## Fluctuations of the count

The central limit theorem for $S_n$ gives one for $N_t$ by @eq:renw-inverse.

::: corollary cor:renw-clt-counts (Central limit theorem for renewal counts) {lean="none: the passage from the central limit theorem for the renewal times to the counts is long and is not in Lean yet"}
Let $0 < \sigma^2 = \operatorname{Var}(X) < \infty$. Then as $t \to \infty$,
$$ \frac{N_t - t/\mu}{\sqrt{\sigma^2 t / \mu^3}} \to N(0, 1) \quad \text{in law.} $$
:::

::: proof
Fix $u \in \mathbb{R}$, and let $n = n(t)$ be the least whole number with $n \ge t/\mu + u \sqrt{\sigma^2 t / \mu^3}$. For large $t$ it is positive. The ratio of the corollary is less than $u$ exactly if $N_t < n$, that is $S_n > t$, since $N_t$ is a whole number. Now $n = t/\mu + u \sqrt{\sigma^2 t/\mu^3} + O(1)$, so $n \sim t/\mu$ and
$$ \frac{t - n \mu}{\sigma \sqrt n} = \frac{- u \, \sigma \sqrt{t/\mu} + O(1)}{\sigma \sqrt n} \to -u . $$
By the central limit theorem (@thm:clt) the distribution functions of $(S_n - n \mu)/(\sigma \sqrt n)$ converge to that of $N(0, 1)$. They converge uniformly, since the limit $\Phi$ is continuous. So
$$ \mathbb{P}(S_n > t) = \mathbb{P}\Big( \frac{S_n - n \mu}{\sigma \sqrt n} > \frac{t - n \mu}{\sigma \sqrt n} \Big) \to 1 - \Phi(-u) = \Phi(u) . $$
This is convergence of $\mathbb{P}(\text{ratio} < u)$ for each $u$. Since $\Phi$ is continuous, convergence in law follows.
:::

For the lamp $\sigma^2 = 2$ and $\mu = 2$, so $N_t$ has a variance close to $t/4$. In ten years the lamp needs $43.6$ new bulbs with a standard deviation of $\sqrt{21.9} \approx 4.7$. A stock of $52$ bulbs is enough with a probability of about $0.97$ (@exr:renw-stock).

::: check chk:renw-elementary
1. Let $Z(t) = \mathbb{P}(N_t \text{ is even})$. Find an equation for $Z$ of the form @eq:renw-equation, with the gaps $X_1 + X_2$. Condition on the second renewal.
2. Where does the proof of the upper bound in @thm:renw-elementary fail if we do not cut the gaps?
3. The gaps are uniform on $[0, 1]$. For $t \le 1$ solve @eq:renw-function-equation. Hint: differentiate.
:::
