---
title: "A test for a proportion"
---

In the tea test we found the p-value by counting. With 100 tosses of a coin, counting is still possible but long. Chapter 8 gives a shorter way: the sample proportion is close to normal, so a p-value is an area under the normal curve.

## A simulation first

The coin of @ex:tst-coin-claim lands heads 61 times in 100 tosses. Is that more than chance? The p-value is the chance of 61 heads or more in 100 tosses of a fair coin. We can estimate it with a computer that tosses a fair coin 100 times, counts the heads, and repeats this 1000 times. @fig:tst-coins shows the result of one such simulation.

::: figure fig:tst-coins {fig=s22-tst-coins width=1}
1000 simulated runs of 100 tosses of a fair coin. Each bar shows the share of runs with that number of heads. The bars at 61 heads and more are in colour; they hold 18 of the 1000 runs.
:::

In 18 of the 1000 runs the fair coin gave 61 heads or more. So the p-value is about $\frac{18}{1000} = 0.018$. The exact binomial sum $\sum_{k = 61}^{100} \binom{100}{k} 2^{-100}$ is 0.0176. A fair coin gives 61 heads or more in fewer than 2 runs of 100.

## The z statistic

::: definition def:tst-z-proportion (The z statistic for a proportion)
To test $H_0\colon p = p_0$ with a random sample of size $n$, use
$$ z = \frac{\hat{p} - p_0}{\sqrt{p_0(1 - p_0)/n}} . $$
:::

The denominator is the standard error of $\hat{p}$ when $H_0$ is true, by @thm:sdi-proportion. Note that it uses $p_0$, not $\hat{p}$: the test asks what happens if $H_0$ is true, so it uses the value that $H_0$ names. The statistic $z$ says how many standard errors $\hat{p}$ is from $p_0$.

::: theorem thm:tst-z-normal (The z statistic under the null hypothesis)
Suppose that $H_0\colon p = p_0$ is true and that $n$ is large. Then the chance that $z \ge c$ is close to $1 - \Phi(c)$, and the chance that $z \le -c$ is close to $\Phi(-c)$, for every number $c$.
:::

::: proof
When $H_0$ is true, $\hat{p}$ is the mean of $n$ draws of zeros and ones with the mean $p_0$ and the SD $\sqrt{p_0(1 - p_0)}$. By the [[central-limit-theorem-school|central limit theorem]] (@rem:sdi-clt), the chance $P(z \le c)$ is close to $\Phi(c)$ for every $c$. So $P(z \ge c) = 1 - P(z < c)$ is close to $1 - \Phi(c)$; the chance of the single value $z = c$ goes to 0 as $n$ grows. The second statement is the first part with $-c$ in place of $c$.
:::

## One side or two sides

The coin test has $H_a\colon p > 0.5$, so only large values of $\hat{p}$ count against $H_0$. Other questions look for a difference in either direction.

::: definition def:tst-sides (One-sided and two-sided tests)
A **one-sided test** has an alternative of the form $H_a\colon p > p_0$ or $H_a\colon p < p_0$. Its p-value is the area beyond $z$ on one side. A **two-sided test** has the alternative $H_a\colon p \neq p_0$. Its p-value is the area beyond $|z|$ on both sides.
:::

::: proposition prop:tst-two-sided (The p-values from the normal curve)
For large $n$, with the observed value $z$ of the statistic:

1. for $H_a\colon p > p_0$ the p-value is close to $1 - \Phi(z)$;
2. for $H_a\colon p < p_0$ the p-value is close to $\Phi(z)$;
3. for $H_a\colon p \neq p_0$ the p-value is close to $2\bigl(1 - \Phi(|z|)\bigr)$.
:::

::: proof
Parts 1 and 2 are @thm:tst-z-normal with $c = z$ and $c = -z$. For part 3, the extreme results are those with $|Z| \ge |z|$, where $Z$ is the statistic of a new sample under $H_0$. These are the results with $Z \ge |z|$ or $Z \le -|z|$, and the two events do not overlap when $z \neq 0$. By @thm:tst-z-normal their chances are close to $1 - \Phi(|z|)$ and $\Phi(-|z|)$. By @prop:nor-rules, $\Phi(-|z|) = 1 - \Phi(|z|)$, so the sum is $2\bigl(1 - \Phi(|z|)\bigr)$.
:::

::: example ex:tst-coin (The coin by the normal curve)
For 61 heads in 100 tosses, $\hat{p} = 0.61$ and the standard error under $H_0$ is $\sqrt{0.5 \cdot 0.5/100} = 0.05$. So
$$ z = \frac{0.61 - 0.5}{0.05} = 2.2 . $$
For the one-sided alternative $p > 0.5$, the p-value is $1 - \Phi(2.2) \approx 0.014$. For the two-sided alternative $p \neq 0.5$, it is about $2 \cdot 0.014 = 0.028$. Both are below 0.05. With the continuity correction of Chapter 4, $z = \frac{60.5 - 50}{5} = 2.1$ and the one-sided p-value is 0.018, closer to the exact 0.0176.
:::

@fig:tst-tails shows the two p-values of @ex:tst-coin as areas under the standard normal curve.

::: figure fig:tst-tails {fig=s22-tst-tails width=1}
The p-value for $z = 2.2$. (a) One-sided: the area to the right of 2.2, about 0.014. (b) Two-sided: the areas beyond $-2.2$ and $2.2$, about 0.028 together.
:::

::: example ex:tst-school (The pass rate)
In @ex:tst-school-claim the reporter samples 200 pupils at random, and 148 of them pass. So $\hat{p} = 0.74$. Under $H_0\colon p = 0.8$ the standard error is $\sqrt{0.8 \cdot 0.2/200} \approx 0.0283$, and
$$ z = \frac{0.74 - 0.80}{0.0283} \approx -2.12 . $$
The alternative is $p < 0.8$, so the p-value is $\Phi(-2.12) \approx 0.017$. The result is significant at 5% but not at 1%. The sample has $200 \cdot 0.8 = 160$ expected passes and 40 expected failures, so the normal curve is a good guide.
:::

Use the normal curve when $np_0 \ge 10$ and $n(1 - p_0) \ge 10$, the rule of 10 successes and 10 failures of Chapter 8 with $p_0$ in place of $p$.

::: pitfall
Choose one side or two sides before you see the data. Suppose that a coin gives 39 heads and you then pick $H_a\colon p < 0.5$. You have halved the p-value after seeing the data. Use a one-sided test only when a result in the other direction would not interest you at all.
:::

::: check chk:tst-proportion
1. In 400 tosses a coin gives 224 heads. Compute $z$ for $H_0\colon p = 0.5$.
2. Find the one-sided p-value for $H_a\colon p > 0.5$ and the two-sided p-value.
3. Why does the standard error in the test use $p_0$ and not $\hat{p}$?
:::
