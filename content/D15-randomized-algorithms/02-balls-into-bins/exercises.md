---
title: Exercises
---

::: exercise exr:bins-empty-twenty {level=1}
Throw $m = 20$ balls into $n = 20$ bins. Use @prop:bins-empty to find the expected number of empty bins, and compare it with $n/e$. Explain from @exr:bins-one-minus-x why the mean is below $n/e$. How many bins stayed empty in the run of @ex:bins-twenty with one choice?
:::

::: exercise exr:bins-pairs {level=1}
Throw $m$ balls into $n$ bins. Show that the expected number of pairs of balls in the same bin is $\binom{m}{2}/n$. Find the value for $m = n = 20$, and compare it with the run of @ex:bins-twenty. For $23$ people and $365$ days, find the expected number of pairs with a shared birthday. Why is it larger than the probability $0.5073$ of @sec:bins-opening?
:::

::: exercise exr:bins-thousand-coins {level=1}
Toss $N = 1000$ fair coins, and let $X$ be the number of heads. Bound $\mathbb{P}(X \ge 600)$ by @thm:bins-chernoff, by part 1 of @cor:bins-chernoff-forms and by Hoeffding's inequality (@thm:hoeffding). The exact value is $1.36423 \cdot 10^{-10}$. Which bound is the best, and why?
:::

::: exercise exr:bins-one-minus-x {level=1}
Prove that $1 - x \le e^{-x}$ for every real $x$. Deduce that $(1 - \frac{1}{n})^n \le e^{-1}$ and $(1 - \frac{1}{n})^m \le e^{-m/n}$ for all integers $n \ge 1$ and $m \ge 0$. Show also that $(1 - \frac{1}{n})^{n-1} \ge e^{-1}$ for $n \ge 2$.
:::

::: exercise exr:bins-median-good {level=1}
Let $z_1, \dots, z_{2k+1}$ be real numbers, and let more than $k$ of them lie in the interval $[\theta - \varepsilon, \theta + \varepsilon]$. Prove that their median lies in this interval. Give five numbers of which exactly two lie in $[-1, 1]$ and whose median does not.
:::

::: exercise exr:bins-chernoff-half {level=2}
Let $\varphi(\delta) = (1 + \delta)\ln(1 + \delta) - \delta$, as in @sec:bins-chernoff.

1. Prove that $\varphi(\delta) < \delta^2/2$ for every $\delta > 0$. So the bound of @thm:bins-chernoff is never as small as $e^{-\delta^2\mu/2}$.
2. Prove that $\varphi(\delta) \ge \delta^2/(2 + \delta)$ for every $\delta \ge 0$. Deduce that $\mathbb{P}(X \ge (1 + \delta)\mu) \le e^{-\delta^2\mu/(2 + \delta)}$ for all $\delta > 0$, and compare this with part 1 of @cor:bins-chernoff-forms.
:::

::: exercise exr:bins-two-to-minus-r {level=2}
Let $X$ and $\mu > 0$ be as in @thm:bins-chernoff, and let $R = c\mu$ with $c > 1$.

1. Show in one line from @thm:bins-chernoff that $\mathbb{P}(X \ge R) \le 2^{-R}$ already holds for $c \ge 2e$, a weaker condition than the one of part 2 of @cor:bins-chernoff-forms.
2. Show that the bound of @thm:bins-chernoff with $\mu_H = \mu$ is at most $2^{-R}$ exactly when $c\ln(c/2) - c + 1 \ge 0$. Find the least such $c$ to three decimal places.
:::

::: exercise exr:bins-bounded-chernoff {level=2}
Let $X_1, \dots, X_N$ be independent random variables with values in the interval $[0, 1]$, not only in $\{0, 1\}$. Let $X = X_1 + \dots + X_N$ and $\mu = \mathbb{E}X > 0$. Use the convexity of $x \mapsto e^{tx}$ to show that $\mathbb{E}[e^{tX_i}] \le 1 + \mathbb{E}[X_i](e^t - 1)$ for every real $t$. Deduce that @thm:bins-chernoff and all three parts of @cor:bins-chernoff-forms hold for $X$.
:::

::: exercise exr:bins-heavy {level=2}
Let $n \ge 3$, and let $m$ be an integer with $n\ln n \le m \le 2n\ln n$. Throw $m$ balls into $n$ bins as in @def:bins-model. Use part 2 of @cor:bins-chernoff-forms to show that the maximum load is less than $12\ln n$ with probability at least $1 - n^{-3}$. So with $m \ge n\ln n$ balls, the maximum load is at most a constant times the mean load $m/n$.
:::

::: exercise exr:bins-coupon-lower {level=2}
Let $T$ be the time of @prop:bins-coupon-tail for $n \ge 1$ bins. Write $T = T_1 + \dots + T_n$, where $T_i$ is the number of balls that are thrown while exactly $i - 1$ bins are nonempty. Show that the $T_i$ are independent, with $T_i$ geometric with parameter $(n - i + 1)/n$. Use @prop:dl-geometric-mean-variance and @thm:variance-of-sum to show $\operatorname{Var}T < \pi^2 n^2/6$. Then use @thm:chebyshev-inequality to show that for every $c > 0$
$$ \mathbb{P}(T \le n\ln n - cn) \le \frac{\pi^2}{6c^2} . $$
:::

::: exercise exr:bins-compute {level=2 compute=true}
Write a program that throws $n$ balls into $n$ bins with one choice and with two choices, with ties to the first chosen bin. For $n = 10^3$ make $10^4$ runs, and for $n = 10^6$ make $100$ runs, for each rule. So each rule throws at most $10^8$ balls. Record the share of runs with each maximum load, and give your generator and its seed. Compare the results with @prop:bins-max-load-upper, @cor:bins-max-load-lower and @ex:bins-million.
:::

::: exercise exr:bins-poisson-increasing {level=2}
Let $m \ge 1$ be an integer, and let $S$ have the law $\operatorname{Poisson}(m)$. Write $a_k = \mathbb{P}(S = k)$.

1. Show that $a_{m+j}/a_{m-1-j} = \prod_{i=1}^{j} m^2/(m^2 - i^2)$ for $0 \le j \le m - 1$.
2. Deduce that $\mathbb{P}(S \ge m) \ge \frac{1}{2}$.
3. Prove part 2 of @thm:bins-poisson when $g$ is nondecreasing.
:::

::: exercise exr:bins-two-n {level=2}
Throw $m = 2n$ balls into $n \ge 3$ bins with two choices and any tie rule. Adapt the proof of @thm:bins-two-choices to show that the maximum load is at most $\lceil \log_2\log_2 n \rceil + 23$ with probability at least $1 - 2600\ln^4 n/n^2$. Start the layers at $i = 22$ with $\beta_{22} = n/(4e)$, and use @eq:bins-step with $2n$ balls.
:::

::: exercise exr:bins-lower-constants {level=3}
This exercise proves the inequality $k! \le n/(2e\ln n)$ for large $n$, which gives the condition @eq:bins-lower-condition in the proof of @cor:bins-max-load-lower. Let $L = \ln n$, $\ell = \ln L$, $x = L/\ell$ and $k = \lceil x \rceil$, and assume $\ell \ge 3$, that is $n \ge e^{e^3}$.

1. Use the bound $m! \le e\sqrt{m}(m/e)^m$ from the proof of @thm:bins-poisson and $k \le x + 1$ to show $\ln k! \le (x + 1)\ln(x + 1) - x + \frac{1}{2}\ln(x + 1)$.
2. Show that $k! \le n/(2e\ln n)$ follows from $x(1 + \ln\ell) \ge 2.5\ell + 3.2$.
3. Prove this inequality for all $\ell \ge 3$.
4. The proof of @cor:bins-max-load-lower checks @eq:bins-lower-condition at the first $n$ of each interval of $n$ with a fixed $k$. Find with a program the first $n$ of the intervals for $k = 4, 5, 6, 7$, and find all $n \ge 3$ at which @eq:bins-lower-condition fails.
:::

::: exercise exr:bins-left {level=3}
Let $n \ge 4$ be even, and split the bins into a left half $\{1, \dots, n/2\}$ and a right half. Each ball chooses one bin uniformly from each half, all choices independent, and goes into the chosen bin with the smaller load. A tie goes to the left bin. Prove that @thm:bins-two-choices holds for this rule, with the same bound. Use the inequality $ab \le ((a + b)/2)^2$.
:::

::: exercise exr:bins-abku-lower {level=4}
This exercise proves the lower bound for two choices, after Azar, Broder, Karlin and Upfal [@azaretal1999]. Let $n \ge 2^{13}$ be a power of $2$. Throw $n$ balls into $n$ bins with two choices as in @def:bins-two-choices, with any tie rule. Prove that the maximum load is at least $\log_2\log_2 n - 4$ with probability at least $1 - \log_2\log_2 n/n^2$. Use these steps.

1. Let $t_i = n(1 - 2^{-i})$, so that the phase $i$ consists of the balls $t_i + 1, \dots, t_{i+1}$, which are $n/2^{i+1}$ balls. Let $\gamma_0 = n$ and $\gamma_{i+1} = \gamma_i^2/(2^{i+3}n)$. Show that $\gamma_i = n\,2^{-(4 \cdot 2^i - i - 4)}$ and $\gamma_{i+1} \le \gamma_i/8$.
2. Let $F_i$ be the event $\nu_i(t_i) \ge \gamma_i$. Show that a ball whose two choices both have load at least $i$, but not both at least $i + 1$, gets the height $i + 1$ under every tie rule. Deduce that on $F_i$, while $\nu_{i+1}(t-1) < \gamma_{i+1}$, ball $t$ of the phase $i$ gets the height $i + 1$ with probability at least $q_i = (\gamma_i/n)^2/2$, given the past.
3. Define indicators $Z_t$ for the balls of the phase $i$ such that $\mathbb{P}(Z_t = 1 \mid \text{past}) \ge q_i$ always, and such that $F_i$ and $\sum_t Z_t \ge \gamma_{i+1}$ imply $F_{i+1}$. Apply @lem:bins-domination to $1 - Z_t$.
4. Show that the binomial law of step 3 has the mean $2\gamma_{i+1}$, and use part 3 of @cor:bins-chernoff-forms to show $\mathbb{P}(F_i \setminus F_{i+1}) \le e^{-\gamma_{i+1}/4}$.
5. Let $i_1$ be the largest $i$ with $\gamma_i \ge 8\ln n$. Show $i_1 \ge \log_2\log_2 n - 4$, and finish the proof.
:::

::: exercise exr:bins-lean {level=2 lean=true}
Prove in Lean that $(1 - \frac{1}{n})^n \le e^{-1}$ for every natural number $n \ge 1$, the inequality of @exr:bins-one-minus-x. You may look for a lemma of Mathlib, or prove it from $x + 1 \le e^x$.

```lean
import Mathlib.Tactic

theorem one_sub_inv_pow_le (n : ℕ) (hn : 1 ≤ n) :
    (1 - 1 / (n : ℝ)) ^ n ≤ Real.exp (-1) := by
  sorry
```
:::

## Talk about it

- A friend says that the mean load $m/n$ is all that matters when you size a hash table. Use @prop:bins-max-load-upper, @cor:bins-max-load-lower and the runs of @ex:bins-million to explain what the mean does not tell.
- The proof of @thm:bins-two-choices gives the bound $11$ for $n = 10^6$, but the runs show $4$. Is the proof useless for practice? What does it tell that the runs cannot?
- *Teach it.* Explain the four steps of the plan of @thm:bins-two-choices at a blackboard in ten minutes. First show why a ball rises above level $i$ with probability $(\nu_i/n)^2$, and then why the squares make the number of layers so small.
- Project: run Always-Go-Left of @sec:bins-known with $d = 2, 3, 4$ and the uniform rule with the same $d$, for $n = 10^4$, $10^5$ and $10^6$, with seeds. Compare the maximum loads with $\ln\ln n/(d\ln\varphi_d)$ and $\ln\ln n/\ln d$, and say what the additive constants seem to be.
