---
title: Intervals from the central limit theorem
---

An estimate without an error bar is of little use. The central limit theorem gives the error bar, but it contains the unknown $\sigma$. We replace $\sigma$ by its estimate and prove that the coverage still tends to the nominal value. Then we bound the error of the coverage for a finite $n$.

Throughout, $Y_i = f(X_i)$, the sample variance is $s_n^2 = \frac{1}{n-1} \sum_{i \le n} (Y_i - \hat{\theta}_n)^2$ for $n \ge 2$, and $\Phi$ is the distribution function of a standard normal variable $Z$. For $0 < a < 1$ let $z = \Phi^{-1}(1 - a/2)$, so that $\mathbb{P}(\lvert Z \rvert \le z) = 1 - a$. For $a = 0.05$, $z = 1.959964$.

## The quarter disc with an error bar

Take the run of @sec:mcin-opening with $n = 10^4$. It gave $\hat{\theta}_n = 0.786000$ and $s_n = 0.410147$, so the standard error is $s_n/\sqrt{n} = 0.004101$. The interval

$$ \hat{\theta}_n \pm 1.96 \, \frac{s_n}{\sqrt{n}} = [0.777961, \ 0.794039] $$

contains the true area $p = 0.785398$. The next theorem says in what sense this interval has the [[confidence-interval|coverage]] $0.95$.

::: theorem thm:mcin-clt-interval (The interval from the central limit theorem) {lean="none: Mathlib has the central limit theorem as ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum, but not this interval"}
Let $\pi(f^2) < \infty$ and $\sigma^2 = \operatorname{Var}_\pi f > 0$. Then, as $n \to \infty$:

1. $s_n^2 \to \sigma^2$ almost surely;
2. $T_n = \sqrt{n} (\hat{\theta}_n - \theta)/s_n$, with $T_n = 0$ when $s_n = 0$, [[convergence-in-distribution|converges in law]] to $Z$;
3. for each $a \in (0, 1)$, $\mathbb{P}\big( \theta \in [\hat{\theta}_n - z s_n/\sqrt{n}, \ \hat{\theta}_n + z s_n/\sqrt{n}] \big) \to 1 - a$.
:::

::: proof
1. Expand the square: $\sum_{i \le n} (Y_i - \hat{\theta}_n)^2 = \sum_{i \le n} Y_i^2 - n \hat{\theta}_n^2$. So

   $$ s_n^2 = \frac{n}{n-1} \Big( \frac{1}{n} \sum_{i \le n} Y_i^2 - \hat{\theta}_n^2 \Big) . $$

   The $Y_i^2$ are independent, have one law, and $\mathbb{E} Y_1^2 = \pi(f^2) < \infty$. By the strong law (@prop:slaw-iid-truncation), $\frac{1}{n} \sum Y_i^2 \to \pi(f^2)$ almost surely. By @prop:mcin-consistency, $\hat{\theta}_n \to \theta$ almost surely. Also $n/(n-1) \to 1$. So $s_n^2 \to \pi(f^2) - \theta^2 = \sigma^2$ [[almost-sure-convergence|almost surely]].
2. Let $G_n = \sqrt{n}(\hat{\theta}_n - \theta)/\sigma$ and $R_n = s_n/\sigma$. By the central limit theorem (@thm:chf-clt), $G_n \Rightarrow Z$. By part 1, $R_n \to 1$ almost surely, so also in probability. Slutsky's lemma (@thm:wconv-slutsky) gives $(G_n, R_n) \Rightarrow (Z, 1)$ in $\mathbb{R}^2$. Fix $x \in \mathbb{R}$ and let $B_x = \{(g, r) : r > 0, \ g \le x r\}$. Its boundary lies in $\{r = 0\} \cup \{g = x r\}$, and the law of $(Z, 1)$ gives this set the mass $\mathbb{P}(Z = x) = 0$. So $B_x$ is a continuity set, and the portmanteau theorem (@thm:wconv-portmanteau, form 5) gives $\mathbb{P}((G_n, R_n) \in B_x) \to \mathbb{P}(Z \le x)$. Now $(G_n, R_n) \in B_x$ means $s_n > 0$ and $T_n \le x$. Since $\mathbb{P}(s_n = 0) \to 0$ by part 1, $\mathbb{P}(T_n \le x) \to \Phi(x)$ for each $x$.
3. The interval contains $\theta$ exactly when $\lvert \sqrt{n}(\hat{\theta}_n - \theta) \rvert \le z s_n$, that is, when $(G_n, R_n)$ lies in the closed set $C = \{(g, r) : \lvert g \rvert \le z r\}$. The boundary of $C$ lies in $\{\lvert g \rvert = z r\}$, which has the mass $\mathbb{P}(\lvert Z \rvert = z) = 0$ under the law of $(Z, 1)$. By the portmanteau theorem, $\mathbb{P}((G_n, R_n) \in C) \to \mathbb{P}(\lvert Z \rvert \le z) = 1 - a$.
:::

Part 3 does not divide by $s_n$, so the event $s_n = 0$ needs no care there. For the quarter disc, $s_n = 0$ happens when all points hit or all miss. This has the probability $p^n + (1 - p)^n$, which tends to 0.

## How fast the coverage settles

The theorem is a limit. It says nothing about $n = 100$. The theorem of Berry and Esseen gives a bound for each $n$, but for the interval with the true $\sigma$.

::: proposition prop:mcin-berry-esseen (The coverage error for a known variance) {lean="none: the Berry-Esseen theorem is not in Mathlib"}
Let $\sigma > 0$ and $\rho = \pi(\lvert f - \theta \rvert^3) < \infty$. Then for every $z > 0$ and $n \ge 1$,

$$ \Big\lvert \mathbb{P}\Big( \lvert \hat{\theta}_n - \theta \rvert \le z \frac{\sigma}{\sqrt{n}} \Big) - (2\Phi(z) - 1) \Big\rvert \le \frac{6 \rho}{\sigma^3 \sqrt{n}} . $$ {#eq:mcin-berry-esseen}
:::

::: proof
The $Y_i$ are independent with one law, the mean $\theta$, the variance $\sigma^2 > 0$, and $\mathbb{E} \lvert Y_1 - \theta \rvert^3 = \rho < \infty$. Let $F_n$ be the distribution function of $G_n = \sqrt{n}(\hat{\theta}_n - \theta)/\sigma$, and let $\delta_n = 3\rho/(\sigma^3 \sqrt{n})$. The Berry-Esseen theorem (@thm:lind-berry-esseen) gives $\lvert F_n(x) - \Phi(x) \rvert \le \delta_n$ for all $x$.

The event in @eq:mcin-berry-esseen is $\{-z \le G_n \le z\}$, so its probability is $F_n(z) - \mathbb{P}(G_n < -z)$. For the left tail, $\mathbb{P}(G_n < -z) = \lim_{x \uparrow -z} F_n(x)$. Each $F_n(x)$ lies within $\delta_n$ of $\Phi(x)$, and $\Phi$ is continuous, so $\lvert \mathbb{P}(G_n < -z) - \Phi(-z) \rvert \le \delta_n$. The two tails together give

$$ \big\lvert \mathbb{P}(\lvert G_n \rvert \le z) - (\Phi(z) - \Phi(-z)) \big\rvert \le 2 \delta_n . $$

Finally $\Phi(z) - \Phi(-z) = 2\Phi(z) - 1$, and $2\delta_n = 6\rho/(\sigma^3 \sqrt{n})$.
:::

For $f(u) = e^u$ on $[0, 1]$ the program finds $\sigma^2 = 0.242036$ and $\rho = 0.158480$, so $6\rho/\sigma^3 = 7.99$. The bound is $0.080$ at $n = 10^4$, and it reaches $0.01$ only at $n = 637\,696$. For the quarter disc, $\rho = p(1 - p)^3 + (1 - p)p^3 = 0.111731$ and $6\rho/\sigma^3 = 9.69$. These bounds are safe but pessimistic. P1 states the theorem with the constant $0.4748$ in place of 3 (@prop:berry-esseen), and that shrinks the bound by a factor of more than 6.

The true coverage of the interval with $s_n$ is closer to $0.95$ than the bound suggests, when $f$ has light tails. The program ran 10000 intervals for each $n$, with the seeds $(77, r)$. Each coverage below has a standard error of about $\sqrt{0.95 \cdot 0.05/10^4} = 0.0022$.

| $f(U)$ | $n = 10$ | $n = 10^2$ | $n = 10^3$ | $n = 10^4$ |
| --- | --- | --- | --- | --- |
| $e^U$ | $0.910$ | $0.945$ | $0.952$ | $0.952$ |
| $U^{-0.45}$ | $0.735$ | $0.861$ | $0.915$ | $0.939$ |

The second integrand has $\pi(f^2) = \int_0^1 u^{-0.9} \, du = 10$, so @thm:mcin-clt-interval applies. But $\pi(f^3) = \int_0^1 u^{-1.35} \, du = \infty$, so @prop:mcin-berry-esseen does not, and the coverage settles slowly. @fig:mcin-clt-coverage draws the same comparison.

::: figure fig:mcin-clt-coverage {fig=c13-mcin-clt-coverage width=0.85}
The coverage of the interval $\hat{\theta}_n \pm 1.96 s_n/\sqrt{n}$ against $n$, on a log scale for $n$, estimated from 4000 seeded runs for each point. The integrand $e^U$ has light tails, and its coverage is near $0.95$ from $n = 30$ on. The integrand $U^{-0.45}$ has a finite variance but an infinite third moment, and its coverage is still below $0.95$ at $n = 10^4$. The dashed line is $0.95$.
:::

::: pitfall pit:mcin-coverage-one-run (Coverage is a property of the method)
"The interval has the coverage $0.95$" is a statement about many runs. After one run, the interval $[0.777961, 0.794039]$ either contains $p$ or not. The number $0.95$ is the fraction of runs in which the method succeeds.
:::

::: check chk:mcin-clt

1. A run with $n = 400$ gives $\hat{\theta}_n = 2.31$ and $s_n = 1.2$. Give the 95% interval.
2. Why does the proof of part 3 use the set $C$ and not the variable $T_n$?
3. For the quarter disc, what $n$ makes the bound of @prop:mcin-berry-esseen at most $0.01$?
:::
