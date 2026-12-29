---
title: Which method when
---

We now run all the methods on two integrands with the same budget of $n = 1024$ values of $f$. Then we prove a bias bound for the control estimator with an estimated coefficient, which @sec:vred-control left open.

## Two integrands

The first integrand is the product $f$ of @eq:mcin-exp-product in $d = 5$. The control is $h(x) = \sum_j x_j$ with the known mean $\frac{5}{2}$, and the cube method uses $k = 4$, so $n = 4^5 = 1024$. The second integrand is the call of @sec:vred-control, as a function of one uniform $u$, with the control $h = e^{-rT} S_T$. For the call, the stratified method uses the 1024 intervals $[m/1024, (m + 1)/1024)$ with one point in each.

The program ran $4000$ estimates of each method, with the seeds $(17, i)$ for the product and $(19, i)$ for the call, where $i$ counts the rows from 0. The table gives $n \operatorname{Var}$, the work-normalized variance with the cost counted in values of $f$. The exact values come from the formulas of @sec:vred-antithetic and @sec:vred-control, and the control uses the best $\beta^*$ there.

| integrand | method | $n \operatorname{Var}$, simulated | exact | gain |
| --- | --- | --- | --- | --- |
| product, $d = 5$ | crude | $0.4998 \pm 0.011$ | $0.4828$ | $1$ |
| product, $d = 5$ | antithetic | $0.1498 \pm 0.0035$ | $0.1443$ | $3.2$ |
| product, $d = 5$ | control $\sum_j x_j$ | $0.0814 \pm 0.0018$ | $0.0796$ | $5.9$ |
| product, $d = 5$ | one point per cube | $0.0384 \pm 0.0009$ | | $12.6$ |
| product, $d = 5$ | Latin hypercube | $0.0713 \pm 0.0015$ | | $6.8$ |
| call | crude | $216.4 \pm 4.8$ | $216.661$ | $1$ |
| call | antithetic | $111.2 \pm 2.6$ | $108.114$ | $1.9$ |
| call | control $e^{-rT} S_T$ | $31.97 \pm 0.73$ | $31.479$ | $6.8$ |
| call | 1024 strata | $0.115 \pm 0.005$ | | $1887$ |

The gains are the ratios of the exact crude value to the simulated value of each row. All simulated values agree with the exact ones within two standard errors. @fig:vred-compare shows how three of the gains for the product change with $d$.

::: figure fig:vred-compare {fig=c13-vred-compare width=0.95}
The work-normalized variance $n \operatorname{Var}$ for the product @eq:mcin-exp-product against the dimension $d$, on a log scale. The three curves are exact: crude sampling $\sigma_d^2$, antithetic pairs $\sigma_d^2 + 0.920674^d - 1$, and the best control $\sum_j x_j$, which leaves $\sigma_d^2 - 12 d \cdot 0.081977^2$. The hollow points are Latin hypercube sampling with $n = 1024$, each from 400 estimates with NumPy's generator and the seed $3800 + d$. At $d = 1$ the Latin hypercube is one point per interval. The program gives $n\operatorname{Var} = 8.6 \cdot 10^{-8}$ there, from 2000 estimates with the seed $(29, 1)$, and the point is not shown.
:::

The table and the figure show a pattern.

1. In one variable, stratification wins by far. The call has a gain of almost 1900, since the error of one point per interval falls like $n^{-3/2}$ for smooth parts of $f$.
2. In five variables, one point per cube still wins, but it needs $n = k^5$ points. The number of points must be a fifth power, such as 243 or 1024.
3. Latin hypercube sampling works for any $n$. It removes the additive part, so its gain depends on how close $f$ is to an additive function. For the product the gain is close to that of the control.
4. Antithetic pairs need no knowledge beyond monotonicity, and they never hurt a monotone $f$. Their gain falls fastest with $d$.
5. A control needs a function with a known mean that follows $f$. When one is at hand, it is cheap, and it combines with the other methods.

To combine stratification with a control, apply the stratified estimator to $f - \beta(h - \mu_h)$ with a fixed $\beta$. By @eq:vred-stratified-variance its variance is $\sum_k p_k^2 \operatorname{Var}_k(f - \beta h)/n_k$, where $\operatorname{Var}_k$ is the variance under $\pi_k$. So the control now removes only the variation of $f$ inside the strata, and the best $\beta$ is a weighted mean of the slopes inside the strata. In the same way, a control or conditioning can be used with antithetic pairs or with a Latin hypercube.

## The regression estimator

The estimator $\hat{\theta}_{\hat{\beta}}$ of @sec:vred-control divides by $S_{hh}$, which can be close to 0. A floor on $S_{hh}$ keeps the coefficient bounded, and then the bias is of order $1/n$.

::: proposition prop:vred-regression-estimator (The bias of the regression estimator) {lean="none: not in Mathlib"}
Let $X_1, \dots, X_n$ be independent with the law $\pi$, with $n \ge 2$. Let $\lvert f \rvert \le M$ and $\lvert h - \mu_h \rvert \le B$, let $v = \operatorname{Var} h > 0$, and fix $\tau \in (0, v)$. Let $\hat{\beta} = S_{fh}/S_{hh}$ if $S_{hh} \ge \tau$ and $\hat{\beta} = 0$ otherwise, with $S_{fh}$ and $S_{hh}$ as in @sec:vred-control. Then the **regression estimator** $\hat{\theta}_{\mathrm{reg}} = \bar{f} - \hat{\beta}(\bar{h} - \mu_h)$ satisfies

$$ \lvert \mathbb{E} \hat{\theta}_{\mathrm{reg}} - \theta \rvert \le \frac{C}{n} , $$

where $C$ depends only on $M$, $B$, $\tau$ and $v$. One choice is $C = \sqrt{D v}$, with $D$ as in @eq:vred-regression-constant below.
:::

::: proof
Let $a_i = f(X_i) - \theta$ and $b_i = h(X_i) - \mu_h$, with means $\bar{a}$ and $\bar{b}$, and let $\beta^* = \operatorname{Cov}(f, h)/v$. Then $\lvert a_i \rvert \le 2M$, and $\lvert \beta^* \rvert \le \sqrt{\operatorname{Var} f}/\sqrt{v} \le M/\sqrt{v}$ by the Cauchy-Schwarz inequality.

*The bias.* Since $\mathbb{E}\bar{a} = 0$ and $\mathbb{E}\bar{b} = 0$,

$$ \mathbb{E}\hat{\theta}_{\mathrm{reg}} - \theta = -\mathbb{E}[\hat{\beta}\bar{b}] = -\mathbb{E}[(\hat{\beta} - \beta^*)\bar{b}] . $$

By the Cauchy-Schwarz inequality and $\mathbb{E}\bar{b}^2 = v/n$, the bias is at most $(\mathbb{E}(\hat{\beta} - \beta^*)^2)^{1/2} \sqrt{v/n}$. So it is enough to show $\mathbb{E}(\hat{\beta} - \beta^*)^2 \le D/n$.

*On the event $S_{hh} \ge \tau$.* Let $e_i = a_i - \beta^* b_i$. Then $\mathbb{E}[e_1 b_1] = \operatorname{Cov}(f, h) - \beta^* v = 0$, and $\lvert e_i \rvert \le E_\infty = 2M + MB/\sqrt{v}$. Expand the sums:

$$ S_{fh} - \beta^* S_{hh} = \frac{1}{n}\sum_{i=1}^{n} (e_i - \bar{e})(b_i - \bar{b}) = \frac{1}{n}\sum_{i=1}^{n} e_i b_i - \bar{e}\bar{b} . $$

So on this event $\lvert \hat{\beta} - \beta^* \rvert \le \lvert \frac{1}{n}\sum_i e_i b_i - \bar{e}\bar{b} \rvert/\tau$. The terms $e_i b_i$ are independent with the mean 0, so $\mathbb{E}(\frac{1}{n}\sum_i e_i b_i)^2 \le E_\infty^2 B^2/n$. Also $\mathbb{E}(\bar{e}\bar{b})^2 \le E_\infty^2 \mathbb{E}\bar{b}^2 = E_\infty^2 v/n$. With $(x - y)^2 \le 2x^2 + 2y^2$,

$$ \mathbb{E}\big[(\hat{\beta} - \beta^*)^2 \mathbf{1}\{S_{hh} \ge \tau\}\big] \le \frac{2E_\infty^2 (B^2 + v)}{\tau^2 n} . $$

*On the event $S_{hh} < \tau$.* Here $\hat{\beta} = 0$, so $(\hat{\beta} - \beta^*)^2 = \beta^{*2}$. Since $S_{hh} = \frac{1}{n}\sum_i b_i^2 - \bar{b}^2$, the event implies $\frac{1}{n}\sum_i b_i^2 - v \le -\frac{v - \tau}{2}$ or $\bar{b}^2 \ge \frac{v - \tau}{2}$. The variables $b_i^2$ have the mean $v$ and a variance at most $B^4$. Chebyshev's inequality (@thm:chebyshev-inequality) for the first event, and Markov's inequality for the second, give

$$ \mathbb{P}(S_{hh} < \tau) \le \frac{4B^4}{n(v - \tau)^2} + \frac{2v}{n(v - \tau)} = \frac{K}{n} . $$

*Together.* $\mathbb{E}(\hat{\beta} - \beta^*)^2 \le D/n$ with

$$ D = \frac{2E_\infty^2(B^2 + v)}{\tau^2} + \frac{M^2 K}{v} , \qquad E_\infty = 2M + \frac{MB}{\sqrt{v}} , \qquad K = \frac{4B^4}{(v - \tau)^2} + \frac{2v}{v - \tau} . $$ {#eq:vred-regression-constant}

So the bias is at most $\sqrt{D/n}\sqrt{v/n} = \sqrt{Dv}/n$.
:::

The constant is crude, but the order is the point. The proof needs the floor in one place: on $\{S_{hh} \ge \tau\}$ it divides by $\tau$. Without the floor, $\hat{\beta}$ can be huge when $S_{hh}$ is close to 0, and its mean need not exist.

*An example.* Let $n = 2$, $\pi$ uniform on $[0, 1]$, $f(u) = u$ and $h(u) = (u - \frac{1}{2})^3$. With $a = U_1 - \frac{1}{2}$ and $b = U_2 - \frac{1}{2}$, we get $S_{hh} = \frac{1}{4}(a^3 - b^3)^2$ and $S_{fh} = \frac{1}{4}(a - b)(a^3 - b^3)$. So, without the floor, $\hat{\beta} = (a - b)/(a^3 - b^3) = 1/(a^2 + ab + b^2)$ when $a \ne b$. Since $ab \le \frac{1}{2}(a^2 + b^2)$, we have $\hat{\beta} \ge \frac{2}{3}(a^2 + b^2)^{-1}$. On the set $A_m = \{2^{-m-1} < \max(\lvert a \rvert, \lvert b \rvert) \le 2^{-m}\}$, of area $3 \cdot 2^{-2m}$, we have $a^2 + b^2 \le 2 \cdot 2^{-2m}$. So $\mathbb{E}[\hat{\beta}\,\mathbf{1}_{A_m}] \ge \frac{2}{3} \cdot \frac{3}{2} = 1$ for each $m \ge 1$, and $\mathbb{E}\hat{\beta} = \infty$. If $h$ has an atom, then $S_{hh} = 0$ with positive probability, and $\hat{\beta}$ without a convention is not even defined.

*Numbers.* For $f = e^x$, $h = x$, $v = \frac{1}{12}$ and $\tau = \frac{1}{24}$, the program ran $4 \cdot 10^6$ estimates for each $n$, with the seeds $(23, n)$.

| $n$ | 2 | 4 | 8 | 16 | 32 |
| --- | --- | --- | --- | --- | --- |
| bias $\times 10^3$ | $-8.63 \pm 0.16$ | $-8.11 \pm 0.09$ | $-6.10 \pm 0.04$ | $-3.76 \pm 0.016$ | $-1.87 \pm 0.006$ |
| $n \times$ bias | $-0.017$ | $-0.032$ | $-0.049$ | $-0.060$ | $-0.060$ |

For small $n$ the floor is often active. On that event $\hat{\beta}\bar{b} = 0$, so it adds nothing to the bias $-\mathbb{E}[\hat{\beta}\bar{b}]$. From $n = 16$ on, $n \times$ bias is steady near $-0.06$, which fits the order $1/n$ of the proposition.

::: check chk:vred-compare

1. You need $\int_{[0,1]^{20}} f$ for a smooth $f$, with $n = 10^4$ values. Which methods of this chapter can you use, and which not?
2. In the proof, where does $\lvert h - \mu_h \rvert \le B$ enter?
3. Does the proposition apply to the call of @sec:vred-control? What does @thm:vred-control-estimated still give there?
:::
