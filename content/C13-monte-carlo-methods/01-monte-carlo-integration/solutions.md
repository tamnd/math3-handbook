---
title: Solutions
---

## Check yourself

::: answer chk:mcin-opening

1. The root mean square error is $4\sigma/\sqrt{n} = 4\sqrt{0.168548}/100 = 0.0164$. For $10^{-4}$ we need $n = 16 \cdot 0.168548/10^{-8} = 2.70 \cdot 10^8$ points.
2. $k^6 \le 10^6$ gives $k = 10$ points on each axis.
3. The function is a product of functions of degree 1 in one variable each. The midpoint rule in one variable is exact on degree 1, and both the integral and the product rule split into a product of one-variable factors.
:::

::: answer chk:mcin-crude

1. With $\pi$ uniform on $[0, 2]$, $\pi(f) = \frac{1}{2}\int_0^2 f(x) \, dx$. So $f(x) = 2\sin^2(x^3)$.
2. It converges almost surely for $a < 1$, where $\pi(f) < \infty$. The variance is finite for $a < 1/2$.
3. $\sigma^2/n = 10^{-4}$ gives $n = 4/10^{-4} = 40\,000$.
:::

::: answer chk:mcin-clt

1. $2.31 \pm 1.96 \cdot 1.2/20 = 2.31 \pm 0.1176$, so $[2.1924, 2.4276]$.
2. The event "$\theta$ lies in the interval" equals $\{(G_n, R_n) \in C\}$ also when $s_n = 0$. The variable $T_n$ divides by $s_n$, so a proof with $T_n$ must treat $s_n = 0$ apart, where the convention $T_n = 0$ does not match the event.
3. We need $9.6881/\sqrt{n} \le 0.01$, so $n \ge 938\,601$.
:::

::: answer chk:mcin-nonasymptotic

1. $n \ge 16 \ln(200)/(2 \cdot 0.01) = 4238.7$, so $n = 4239$.
2. $B_j$ is a function of the samples of group $j$ only. The groups are disjoint sets of independent samples, so functions of different groups are independent.
3. $k = \lceil 8\ln(10^6) \rceil = \lceil 110.5 \rceil = 111$.
:::

::: answer chk:mcin-cost

1. The work-normalized variances are $4 \cdot 1 = 4$ and $1 \cdot 3 = 3$. Choose method 2.
2. $n = (1 - 10^{-3})/(10^{-3} \cdot 10^{-2}) = 99\,900$.
3. With no hits, $\hat{\theta}_n = 0$ and $s_n = 0$, so the interval is the point 0. The theorem is a limit statement, and it says nothing when $np$ is small.
:::

::: answer chk:mcin-dimension

1. A node lies in the interior of at most one cube, so at most $n$ cubes hold a node. Since $k^d \ge 2n$, at least $k^d - n \ge k^d/2$ cubes are empty.
2. $5^3 = 125 < 200 \le 216 = 6^3$, so $k = 6$. Then $\lvert J \rvert \ge 116$ and the bound is $116/(8 \cdot 6^4) = 116/10368 = 0.011188$.
3. Yes. The proof uses only $Q(f) = 0$, which holds for all weights.
:::

::: answer chk:mcin-sequential

1. $s_2 = 0$ exactly when $Y_1 = Y_2$, which has the probability $p^2 + (1 - p)^2$. Then $z s_2 = 0 \le \varepsilon\sqrt{2}$, and the rule stops at $n = 2$.
2. The rule stops only when $z^2(s_n^2 + 1/n) \le n\varepsilon^2$. Since $s_n^2 \ge 0$, this gives $z^2/n \le n\varepsilon^2$, so $n \ge z/\varepsilon$.
3. About $C = 1.96^2 \cdot 4/10^{-4} = 153\,664$ samples.
:::

::: answer chk:mcin-randomized

1. A constant $c$ has $\int c^2 = c^2 < \infty$ and $\operatorname{Var} c = c^2 - c^2 = 0 \le 1$.
2. The error at $c$ is $c - nc/(n + 1) = c/(n + 1)$. Since $c$ is arbitrary, the error on $G_d$ is infinite. This agrees with part 2 of @prop:mcin-randomized-error, since $\sum_i W_i \ne 1$.
3. The last step of the Cauchy-Schwarz chain. It needs $m \le n \le N$, because $g$ decreases only on $[1, N]$.
:::

::: answer chk:mcin-next

1. The independence of the samples.
2. The work-normalized variance, by @prop:mcin-efficiency.
:::

## Exercises

::: solution exr:mcin-exp-interval
The standard error is $0.4776/10 = 0.04776$, and $1.96 \cdot 0.04776 = 0.0936$. The interval is $[1.6318, 1.8190]$. It contains $e - 1 = 1.718282$.
:::

::: solution exr:mcin-quarter-variance
$Y^2 = Y$, so $\operatorname{Var} Y = p - p^2 = p(1 - p)$. By @prop:mcin-consistency, $\operatorname{Var}\bar{Y}_n = p(1 - p)/n$, and the factor 4 multiplies the variance by 16. The root mean square error is $10^{-4}$ when $n = 16 \cdot 0.168548/10^{-8} = 2.70 \cdot 10^8$.
:::

::: solution exr:mcin-halve
The half width is about $z\sigma/\sqrt{n}$. Half the width needs $4n$ samples. One more digit divides the width by 10 and needs $100n$ samples.
:::

::: solution exr:mcin-chebyshev-n
$n \ge \sigma^2/(\delta\varepsilon^2) = 1/(0.05 \cdot 10^{-4}) = 200\,000$. The central limit theorem suggests $1.959964^2/10^{-4} = 38\,415$, about 5 times fewer, but without a guarantee.
:::

::: solution exr:mcin-hoeffding-clt
With $b_2 - b_1 = 1$, @eq:mcin-hoeffding asks for $n_H = \ln(2/\delta)/(2\varepsilon^2)$. The central limit theorem asks for $n_C = z^2/(4\varepsilon^2)$. The ratio is $n_H/n_C = 2\ln(2/\delta)/z^2$. The program gives these values.

| $\delta$ | $z$ | $n_H$ | $n_C$ | ratio |
| --- | --- | --- | --- | --- |
| $0.05$ | $1.9600$ | $18\,445$ | $9604$ | $1.92$ |
| $10^{-6}$ | $4.8916$ | $72\,544$ | $59\,821$ | $1.21$ |

By the definition of $z$, $\delta/2 = 1 - \Phi(z) \le \frac{1}{2}e^{-z^2/2}$. So $z^2 \le 2\ln(1/\delta) < 2\ln(2/\delta)$, and the ratio is greater than 1.
:::

::: solution exr:mcin-sample-variance
By the identity in the proof of @thm:mcin-clt-interval, $(n - 1)s_n^2 = \sum_i Y_i^2 - n\hat{\theta}_n^2$. Here $\mathbb{E} Y_i^2 = \sigma^2 + \theta^2$ and $\mathbb{E}\hat{\theta}_n^2 = \operatorname{Var}\hat{\theta}_n + \theta^2 = \sigma^2/n + \theta^2$. So $\mathbb{E}(n - 1)s_n^2 = n\sigma^2 + n\theta^2 - \sigma^2 - n\theta^2 = (n - 1)\sigma^2$. The estimator $\frac{n-1}{n}s_n^2$ has the mean $\sigma^2 - \sigma^2/n$, so its bias is $-\sigma^2/n$.
:::

::: solution exr:mcin-power-singularity
$\int_0^1 x^{-a} \, dx = 1/(1 - a)$ for $a < 1$, and $\int_0^1 x^{-2a} \, dx = \infty$ for $2a \ge 1$. For $t \ge 1$, $f(X) > t$ means $X < t^{-1/a}$, with the probability $t^{-1/a}$. So $\mathbb{P}(f(X) > n^a) = 1/n$, and by independence

$$ \mathbb{P}\big(\max_{i \le n} f(X_i) > n^a\big) = 1 - (1 - 1/n)^n \to 1 - e^{-1} . $$

So with a probability near $0.63$ one value exceeds $n^a$, and this one value moves the mean by more than $n^{a-1}$. For $a = 3/4$ this is $n^{-1/4}$, the rate of the table in @sec:mcin-crude.
:::

::: solution exr:mcin-mom-levels
@prop:mcin-median-of-means gives the probability at most $e^{-k/8} \le e^{-\ln(1/\delta)} = \delta$. The radius is $2\sigma/\sqrt{m} = 2\sigma\sqrt{k/n}$, and $k < 8\ln(1/\delta) + 1$. For $n = 1000$ and $\delta = 10^{-3}$, $k = \lceil 55.26 \rceil = 56$ and $m = 17$, so the median of means uses $952$ samples and has the radius $2/\sqrt{17} = 0.4851$.
:::

::: solution exr:mcin-hit-or-miss
The hit-or-miss value is $Y = 1\{U_1^2 + U_2^2 \le 1\}$ with $\mathbb{E} Y = p$. The mean value is $V = \sqrt{1 - U^2}$ with $\mathbb{E} V = \int_0^1 \sqrt{1 - x^2} \, dx = p$, the area under the arc. Then $\operatorname{Var} Y = p(1 - p) = 0.168548$, and $\operatorname{Var} V = \int_0^1 (1 - x^2) \, dx - p^2 = 2/3 - p^2 = 0.049816$. With the work counted in uniforms, the work-normalized variances are $2 \cdot 0.168548 = 0.337096$ and $0.049816$. The mean value estimator wins by the factor $6.77$: for the same error it needs $6.77$ times fewer uniforms.
:::

::: solution exr:mcin-relative-error
By @prop:mcin-consistency, $\mathbb{E}(\hat{\theta}_n - p)^2 = p(1 - p)/n$. Take the square root and divide by $p$. For the second part, Bernoulli's inequality gives $(1 - p)^n \ge 1 - np$, and $np \le 1/10$ gives at least $0.9$. For $p = 10^{-6}$ and $n = 10^5$, the program gives $(1 - p)^n = 0.904837$.
:::

::: solution exr:mcin-one-dimension
1. In $d = 1$, the least $k$ with $k \ge 2n$ is $k = 2n$. At least $k - n = n$ cells are empty, and each tent has the integral $1/(4k^2)$. So $\int f \ge n/(4 \cdot 4n^2) = 1/(16n)$.
2. A distance to a set has the Lipschitz constant 1, so $g \in F_1$, and $g = 0$ at the nodes. Sort the nodes, and cut $[0, 1]$ at the nodes and at the midpoints between neighbours. This gives $2n$ pieces of lengths $\ell_1, \dots, \ell_{2n}$ with the sum 1, some of them 0. On each piece $g$ is the distance to one end, so the piece adds $\ell_j^2/2$. By Cauchy-Schwarz, $\sum_j \ell_j^2 \ge 1/(2n)$, so $\int g \ge 1/(4n)$. The rule gives $Q(g) = 0$, so its error at $g$ is at least $1/(4n)$.
3. On the cell $[(i - 1)/n, i/n]$ with the centre $c_i$, $\lvert \int f - f(c_i)/n \rvert \le \int \lvert x - c_i \rvert \, dx = 1/(4n^2)$. The sum over $n$ cells is at most $1/(4n)$.
:::

::: solution exr:mcin-t3-coverage
With the seeds $(91, r)$ the program found the coverages $0.9297$ at $n = 10$ and $0.9500$ at $n = 100$, from $10^5$ runs each, and $0.9496$ at $n = 1000$ from $2 \cdot 10^4$ runs. The law $t_3$ has the variance 3, so @thm:mcin-clt-interval applies. Its third absolute moment is infinite, so @prop:mcin-berry-esseen does not. The numbers show that the coverage can still be close to $0.95$ from $n = 100$ on: the bound of @prop:mcin-berry-esseen is sufficient, not necessary.
:::

::: solution exr:mcin-midpoint-lipschitz
Let $D$ be a small cube of side $1/k$ with the centre $c$. For $f \in F_d$, $\lvert \int_D f - k^{-d} f(c) \rvert \le \int_D \lVert x - c \rVert_\infty \, dx \le k^{-d}/(2k)$. The sum over $k^d$ cubes gives $1/(2k)$. For the class $F_d'$, $\int_D \sum_j \lvert x_j - c_j \rvert \, dx = d \cdot k^{-d} \cdot \frac{1}{4k}$, since the mean of $\lvert t - c_j \rvert$ over an interval of length $1/k$ centred at $c_j$ is $1/(4k)$. The sum gives $d/(4k)$.
:::

::: solution exr:mcin-stratified-one
The weights $1/n$ sum to 1, so $Q$ is exact on constants. $\mathbb{E} f(X_i) = n\int_{(i-1)/n}^{i/n} f$, so $\mathbb{E} Q(f) = \int_0^1 f$. The $X_i$ are independent, so $\operatorname{Var} Q(f) = n^{-2}\sum_i \operatorname{Var} f(X_i)$. Let $c_i$ be the centre of cell $i$. Then $\operatorname{Var} f(X_i) \le \mathbb{E}(f(X_i) - f(c_i))^2 \le \mathbb{E}(X_i - c_i)^2 = 1/(12n^2)$. So $\operatorname{Var} Q(f) \le n \cdot 1/(12n^2)/n^2 = 1/(12n^3)$, and the root mean square error is at most $n^{-3/2}/\sqrt{12}$.
:::

::: solution exr:mcin-randomized-lower
*Plan.* We average the error over random sign patterns of tents. Every pattern lies in $F_d$, and the empty cubes give a lower bound for each outcome of the rule.

Let $k$ be the least integer with $k^d \ge 2n$, and let $b_c$ be the tent of @thm:mcin-bakhvalov-lower on each of the $k^d$ cubes, with the integral $I = 1/(2(d + 1)k^{d+1})$. For signs $\epsilon_c$ let $f_\epsilon = \sum_c \epsilon_c b_c$.

*$f_\epsilon \in F_d$.* Let $x \in D$ and $y \in D'$. If $D = D'$, the bound holds because $\pm b_c$ is 1-Lipschitz. Otherwise the segment from $x$ to $y$ leaves $D$ at a point $u$ and enters $D'$ at a point $v$, in the order $x, u, v, y$. The tents vanish on the boundaries, so $\lvert f_\epsilon(x) - f_\epsilon(y) \rvert \le b_D(x) + b_{D'}(y) \le \lVert x - u \rVert_\infty + \lVert v - y \rVert_\infty \le \lVert x - y \rVert_\infty$.

*The average.* The error at $f_\epsilon$ is $\sum_c \epsilon_c (I - Q(b_c))$. Average over independent uniform signs, as in @prop:mcin-randomized-error:

$$ e_{\mathrm{ran}}(Q, F_d)^2 \ge \mathbb{E} \sum_c (I - Q(b_c))^2 \ge \mathbb{E} \sum_{c \text{ empty}} I^2 \ge n I^2 , $$

since $Q(b_c) = 0$ on each empty cube, and at least $k^d - n \ge n$ cubes are empty for every outcome.

*Bound $k$.* As in @thm:mcin-bakhvalov-lower, $k < 2(2n)^{1/d}$. So $k^{2d+2} < 2^{2d+2}(2n)^{2 + 2/d}$, and

$$ n I^2 = \frac{n}{4(d + 1)^2 k^{2d+2}} > \frac{n^{-1-2/d}}{(d + 1)^2 \, 2^{2d + 6 + 2/d}} . $$

Take the square root.
:::

::: solution exr:mcin-lean-variance
Pull the factor out with `variance_const_mul`, write the function as a sum of functions, and apply `IndepFun.variance_sum`. The code was compiled with Lean 4 and Mathlib.

```lean
import Mathlib

open MeasureTheory ProbabilityTheory in
example {Ω : Type*} [MeasureSpace Ω] [IsProbabilityMeasure (volume : Measure Ω)]
    (n : ℕ) (hn : 0 < n) (Y : ℕ → Ω → ℝ) (s : ℝ) (hL : ∀ i, MemLp (Y i) 2)
    (hind : Pairwise fun i j => IndepFun (Y i) (Y j)) (hvar : ∀ i, variance (Y i) volume = s) :
    variance (fun ω => (1 / (n : ℝ)) * ∑ i ∈ Finset.range n, Y i ω) volume = s / n := by
  rw [variance_const_mul]
  have h : (fun ω => ∑ i ∈ Finset.range n, Y i ω) = ∑ i ∈ Finset.range n, Y i := by
    funext ω
    simp [Finset.sum_apply]
  rw [h, IndepFun.variance_sum (fun i _ => hL i) (fun i _ j _ hij => hind hij)]
  simp only [hvar, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  have hn' : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hn.ne'
  field_simp
```
:::
