---
title: "Two kinds of error"
---

A test ends with a decision: reject $H_0$, or do not reject it. The decision can be wrong in two ways. Jerzy Neyman and Egon Pearson gave these two errors their names in 1933.

## Type I and Type II

::: definition def:tst-errors (The two kinds of error)
A **Type I error** is to reject $H_0$ when $H_0$ is true. A **Type II error** is to keep $H_0$ when $H_0$ is false.
:::

The four cases fit in a table.

| | $H_0$ is true | $H_0$ is false |
|---|---|---|
| we reject $H_0$ | Type I error | correct |
| we keep $H_0$ | correct | Type II error |

In a court, $H_0$ is "the person on trial is innocent". A Type I error sends an innocent person to prison. A Type II error lets a guilty person go free. The court asks for proof beyond reasonable doubt because it fears the Type I error more.

::: proposition prop:tst-type-one (The chance of a Type I error)
Suppose that $H_0$ is true, that the test rejects $H_0$ when the p-value is below $\alpha$, and that the p-value comes from the normal curve, as in @prop:tst-two-sided. Then the chance of a Type I error is close to $\alpha$ for large $n$.
:::

::: proof
Take the one-sided test with $H_a\colon p > p_0$; the other cases are similar. Let $c$ be the number with $\Phi(c) = 1 - \alpha$. The p-value $1 - \Phi(z)$ is below $\alpha$ exactly when $\Phi(z) > \Phi(c)$, that is, when $z > c$, because $\Phi$ is increasing. By @thm:tst-z-normal the chance of $z > c$ under $H_0$ is close to $1 - \Phi(c) = \alpha$.
:::

So the level $\alpha$ is the chance of a Type I error, fixed in advance. For $\alpha = 0.05$ and the one-sided test, $c = 1.645$; for the two-sided test, the cut is $|z| > 1.96$.

## The power of a test

The chance of a Type II error is not fixed by $\alpha$. It depends on how false $H_0$ is: a coin with $p = 0.9$ is easy to catch, a coin with $p = 0.51$ is hard.

::: definition def:tst-power (Power)
The **power of a test** at a value of the parameter is the chance that the test rejects $H_0$ when the parameter has that value. For a value where $H_0$ is false, the power is 1 minus the chance of a Type II error.
:::

::: example ex:tst-power-coin (The power for a coin)
Test $H_0\colon p = 0.5$ against $H_a\colon p > 0.5$ with 100 tosses at $\alpha = 0.05$. The test rejects when $z > 1.645$, that is, when
$$ \hat{p} > 0.5 + 1.645 \cdot 0.05 \approx 0.582 . $$
Suppose that the coin has $p = 0.6$. Then $\hat{p}$ has the centre 0.6 and the standard error $\sqrt{0.6 \cdot 0.4/100} \approx 0.049$. The chance that $\hat{p} > 0.582$ is about
$$ 1 - \Phi\left(\frac{0.582 - 0.6}{0.049}\right) = 1 - \Phi(-0.36) \approx 0.64 . $$
So the power at $p = 0.6$ is about 0.64. The chance of a Type II error is about 0.36: in more than one try of three, the test misses a coin that lands heads 60% of the time.
:::

@fig:tst-power shows the two chances as areas. The cut 0.582 is fixed by $H_0$ and $\alpha$. The power is the area beyond the cut under the curve for $p = 0.6$.

::: figure fig:tst-power {fig=s22-tst-power width=1}
The sampling distributions of $\hat{p}$ for 100 tosses: for $p = 0.5$ (black) and for $p = 0.6$ (colour). The test rejects to the right of 0.582. Under $p = 0.5$ the grey area beyond the cut is 0.05, the chance of a Type I error. Under $p = 0.6$ the coloured area beyond the cut is 0.64, the power.
:::

## More data, more power

When $n$ grows, both curves in @fig:tst-power get narrower, by @thm:sdi-proportion. The cut moves closer to 0.5, and the curve for 0.6 moves away from the cut. So the power grows. For $n = 400$ the cut is $0.5 + 1.645 \cdot 0.025 \approx 0.541$, the standard error at $p = 0.6$ is $\sqrt{0.24/400} \approx 0.0245$, and the power is
$$ 1 - \Phi\left(\frac{0.541 - 0.6}{0.0245}\right) \approx 1 - \Phi(-2.40) \approx 0.99 . $$
@fig:tst-power-n shows the power as a function of $n$.

::: figure fig:tst-power-n {fig=s22-tst-power-n width=1}
The power of the one-sided test of $p = 0.5$ at the level 0.05, when the true chance of heads is 0.6, for $n$ from 10 to 400 tosses. The power is 0.64 for 100 tosses, 0.89 for 200 and 0.99 for 400.
:::

Before a study, a careful planner picks the smallest effect that matters and finds the $n$ that gives a high power for it, often 0.8 or 0.9. A study with low power often fails to find an effect that is there. Its "not significant" then says little.

::: pitfall
Do not lower $\alpha$ without thinking. A smaller $\alpha$ moves the cut further out, so it lowers the chance of a Type I error but raises the chance of a Type II error. For a fixed $n$, the two errors trade against each other. Only more data lowers both.
:::

::: check chk:tst-errors
1. A new medicine is tested with $H_0$: "the medicine has no effect". Describe a Type I error and a Type II error in words.
2. In @ex:tst-power-coin, find the power at $p = 0.65$.
3. Which change raises the power: a larger $n$, a smaller $\alpha$, or a true $p$ closer to 0.5?
:::
