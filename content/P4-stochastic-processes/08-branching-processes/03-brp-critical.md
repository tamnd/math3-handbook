---
title: How fast a critical line dies
---

A critical line dies out almost surely, but its mean size stays 1. So the few lines that are alive at time $n$ must be large. This section finds how few and how large.

::: example ex:brp-geometric (Geometric offspring)
Let $p_k = 2^{-k-1}$ for $k \ge 0$: count the heads before the first tail of a fair coin. Then $f(s) = \frac{1}{2 - s}$, $m = 1$ and $\sigma^2 = 2$. Induction gives the iterates
$$ f_n(s) = \frac{n - (n - 1) s}{n + 1 - n s} , \qquad \mathbb{P}(Z_n > 0) = 1 - f_n(0) = \frac{1}{n + 1} . $$
Since $\mathbb{E}[Z_n] = 1$, the mean size of a line that is alive at time $n$ is $n + 1$.
:::

The example becomes simple when we look at $1/(1 - f_n(0)) = n + 1$. It grows by 1 in each step. For a general critical law, $1/(1 - f_n(s))$ grows by about $\sigma^2/2$ in each step.

::: lemma lem:brp-iterates (Iterates of a critical law) {lean="none: the proof needs a Taylor estimate of the iterates of the generating function near 1, a long estimate that is not in Lean yet"}
Let $m = 1$ and $0 < \sigma^2 < \infty$. Then, uniformly in $s \in [0, 1)$,
$$ \frac1n \Big( \frac{1}{1 - f_n(s)} - \frac{1}{1 - s} \Big) \to \frac{\sigma^2}{2} \qquad (n \to \infty) . $$
:::

::: proof
*One step.* For $s < 1$ put
$$ g(s) = \frac{1}{1 - f(s)} - \frac{1}{1 - s} = \frac{f(s) - s}{(1 - s)(1 - f(s))} . $$
As $s \uparrow 1$, $f'(s) \uparrow \mathbb{E}[\xi] = 1$ and $f''(s) \uparrow \mathbb{E}[\xi(\xi - 1)] = \sigma^2$, by monotone convergence. Put $f(s) = s + \frac{\sigma^2}{2} (1 - s)^2$ for $s > 1$. Then $f$ has two continuous derivatives on $(0, \infty)$, and Taylor's theorem at the point 1 (@thm:taylor-lagrange) gives, for $0 < s < 1$, $f(s) = s + \frac12 f''(\theta) (1 - s)^2$ with $s < \theta < 1$. Then
$$ g(s) = \tfrac12 f''(\theta) \, \frac{1 - s}{1 - f(s)} \to \tfrac12 \sigma^2 \qquad (s \uparrow 1) , $$
because $\frac{1 - f(s)}{1 - s} \to f'(1) = 1$. The function $g$ is continuous on $[0, 1)$ and has a finite limit at 1, so it is bounded.

*Many steps.* The sum of $g(f_j(s)) = \frac{1}{1 - f_{j+1}(s)} - \frac{1}{1 - f_j(s)}$ over $j = 0, \ldots, n - 1$ telescopes:
$$ \frac{1}{1 - f_n(s)} - \frac{1}{1 - s} = \sum_{j=0}^{n-1} g(f_j(s)) . $$
Let $\varepsilon > 0$. Since $f_j(s) \ge f_j(0) \to q = 1$, there is a $J$ with $\lvert g(f_j(s)) - \frac{\sigma^2}{2} \rvert < \varepsilon$ for all $j \ge J$ and all $s \in [0, 1)$. So the mean of the $n$ terms differs from $\frac{\sigma^2}{2}$ by at most $\varepsilon + \frac{J}{n} \sup \lvert g - \frac{\sigma^2}{2} \rvert$, and this is below $2 \varepsilon$ for all large $n$ and all $s$.
:::

For $s = 0$ the lemma is a theorem of Kolmogorov.

::: theorem thm:brp-kolmogorov-critical (Survival of a critical line) {lean="none: the proof rests on the estimate for the iterates of a critical law, which is not in Lean yet"}
Let $m = 1$ and $0 < \sigma^2 < \infty$. Then
$$ n \, \mathbb{P}(Z_n > 0) \to \frac{2}{\sigma^2} , \qquad \text{and so} \qquad \frac1n \, \mathbb{E}[Z_n \mid Z_n > 0] \to \frac{\sigma^2}{2} . $$
:::

::: proof
By @lem:brp-iterates with $s = 0$, $\frac{1}{n \, \mathbb{P}(Z_n > 0)} = \frac{1}{n (1 - f_n(0))} \to \frac{\sigma^2}{2}$. For the second limit, $1 = \mathbb{E}[Z_n] = \mathbb{E}[Z_n \mid Z_n > 0] \, \mathbb{P}(Z_n > 0)$.
:::

The condition $m = 1$ with a finite variance is what the proof uses, and no third moment is needed. @fig:brp-critical shows two laws. For $p_0 = p_2 = \frac12$, with $\sigma^2 = 1$, the product $n \, \mathbb{P}(Z_n > 0)$ is $1.879$ at $n = 100$ and $1.983$ at $n = 1000$, on its way to 2.

::: figure fig:brp-critical {fig=p4-brp-critical width=1.0 panels=2}
(a) The product $n \, \mathbb{P}(Z_n > 0)$ for two critical laws. It tends to $2/\sigma^2$, which is 1 for the geometric law and 2 for the law $p_0 = p_2 = \frac12$. (b) The law $p_0 = p_2 = \frac12$ in 20 000 simulated lines: the values $Z_{100}/50$ of the lines that are alive at $n = 100$, with the density $e^{-x}$. Six values between 5 and 7 lie outside the picture.
:::

In panel (b) $407$ of the 20 000 simulated lines are alive at $n = 100$. The exact probability $0.01879$ predicts $376$, with a standard deviation of $19$. Their mean size is $58.7$, and the exact mean is $1/0.01879 = 53.2$. So the whole population at $n = 100$ descends from about two percent of the founders.

The lemma holds for all $s$, not only for $s = 0$, so it gives more than the mean. It gives the limit law of the size.

::: proposition prop:brp-yaglom (Yaglom's law) {lean="none: the proof rests on the estimate for the iterates of a critical law, which is not in Lean yet"}
Let $m = 1$ and $0 < \sigma^2 < \infty$. Then for each $x \ge 0$
$$ \mathbb{P}\Big( \frac{Z_n}{n} > x \;\Big|\; Z_n > 0 \Big) \to e^{-2x/\sigma^2} : $$
given survival to the time $n$, the scaled size $Z_n/n$ has in the limit the exponential law with the mean $\frac{\sigma^2}{2}$.
:::

::: proof
Let $a = \frac{\sigma^2}{2}$ and $u > 0$, and put $s_n = e^{-u/n}$. Then $n (1 - s_n) \to u$, and the lemma, with its uniformity in $s$, gives $\frac{1}{n (1 - f_n(s_n))} \to \frac1u + a$. So
$$ \mathbb{E}\big[ e^{-u Z_n/n} \,\big|\, Z_n > 0 \big] = \frac{f_n(s_n) - f_n(0)}{1 - f_n(0)} = 1 - \frac{1 - f_n(s_n)}{1 - f_n(0)} \to 1 - \frac{a}{1/u + a} = \frac{1}{1 + a u} . $$
This is $\mathbb{E}[e^{-uY}]$ for an exponential variable $Y$ with the mean $a$.

It remains to pass from these means to probabilities. Let $Y_n$ have the law of $Z_n/n$ given $Z_n > 0$. We know $\mathbb{E}[h(e^{-Y_n})] \to \mathbb{E}[h(e^{-Y})]$ for $h(y) = y^k$, $k = 0, 1, 2, \ldots$, so for each polynomial $h$. Each continuous $h$ on $[0, 1]$ is a uniform limit of polynomials (@thm:sw-weierstrass), so the convergence holds for it too. For $x > 0$ and $0 < \delta < x$ take a continuous $h$ with values in $[0, 1]$ that is 1 on $[0, e^{-x}]$ and $0$ on $[e^{-(x - \delta)}, 1]$. Then
$$ \limsup_n \mathbb{P}(Y_n > x) \le \lim_n \mathbb{E}[h(e^{-Y_n})] = \mathbb{E}[h(e^{-Y})] \le \mathbb{P}(Y \ge x - \delta) . $$
In the same way $\liminf_n \mathbb{P}(Y_n > x) \ge \mathbb{P}(Y > x + \delta)$. Let $\delta \to 0$: the law of $Y$ has no atoms. For $x = 0$ both sides are 1.
:::

If the variance is infinite, the lines die faster: $n \, \mathbb{P}(Z_n > 0) \to 0$ (@exr:brp-infinite-variance).

::: check chk:brp-critical
1. A critical law has $\sigma^2 = 0.5$. About how likely is it that a line is alive after 200 generations, and how large is it then on average?
2. For the geometric law, what is the exact law of $Z_n$ given $Z_n > 0$?
3. The line is critical and starts with $n$ individuals instead of one. What is the limit of the probability that it is alive at time $n$?
:::
