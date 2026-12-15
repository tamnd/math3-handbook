---
title: "An interval for a proportion"
---

Chapter 8 answered the question: if we know $p$, where does $\hat{p}$ fall? In practice we know $\hat{p}$ and want $p$. A simple fact about distances turns the first question into the second.

## Turning the rule around

::: proposition prop:cfi-turn (Distance both ways)
Let $x$, $p$ and $m \ge 0$ be numbers. Then $|x - p| \le m$ holds exactly when $x - m \le p \le x + m$.
:::

::: proof
$|x - p| \le m$ means $-m \le x - p \le m$. Add $p$ and subtract $m$ in the left inequality: $-m \le x - p$ is the same as $p \le x + m$. In the same way, $x - p \le m$ is the same as $x - m \le p$.
:::

In words: $x$ is within $m$ of $p$ exactly when $p$ is within $m$ of $x$. Distance is the same in both directions.

::: theorem thm:cfi-cover (The interval covers the parameter)
Let $\hat{p}$ have a normal sampling distribution with the centre $p$ and the standard error $\operatorname{SE}$. Then the chance that the interval from $\hat{p} - 1.96\operatorname{SE}$ to $\hat{p} + 1.96\operatorname{SE}$ contains $p$ is 0.95.
:::

::: proof
By @prop:cfi-turn with $x = \hat{p}$ and $m = 1.96\operatorname{SE}$, the interval contains $p$ exactly when $|\hat{p} - p| \le 1.96\operatorname{SE}$. So the two events are the same event, and they have the same chance. By @prop:sdi-95, this chance is 0.95.
:::

@fig:cfi-turn shows the proof for $p = 0.4$ and $n = 100$. A sample with $\hat{p}$ in the shaded band gives an interval that reaches $p$. A sample with $\hat{p}$ outside the band gives an interval that misses $p$.

::: figure fig:cfi-turn {fig=s22-cfi-turn width=1}
The sampling distribution of $\hat{p}$ for $p = 0.4$ and $n = 100$, with the middle 95% shaded, from 0.304 to 0.496. Three samples give $\hat{p} = 0.35$, 0.45 and 0.53, each with the interval $\hat{p} \pm 1.96\operatorname{SE}$. The first two cover $p$, and the third misses it.
:::

## The confidence interval

::: definition def:cfi-interval (Confidence interval)
A **confidence interval** for a parameter is an interval computed from a sample by a method that gives an interval containing the parameter in a known proportion $C$ of all samples. The proportion $C$ is the **confidence level** of the method.
:::

The standard error in @thm:cfi-cover contains the unknown $p$. As in Section 1, we use $\hat{p}$ in its place. This gives the interval that polls use.

::: definition def:cfi-proportion-interval (The interval for a proportion)
For a random sample of size $n$ with the sample proportion $\hat{p}$, the 95% confidence interval for $p$ is
$$ \hat{p} - 1.96\sqrt{\frac{\hat{p}(1 - \hat{p})}{n}} \quad \text{to} \quad \hat{p} + 1.96\sqrt{\frac{\hat{p}(1 - \hat{p})}{n}} . $$
:::

Is the level still 95% after this change? The interval now has a random length, so @thm:cfi-cover does not apply directly. We can check it exactly with the binomial distribution. For $p = 0.4$ and $n = 100$, add the chances of all $k$ from 0 to 100 for which the interval of $\hat{p} = \frac{k}{100}$ contains 0.4. The sum is about 0.948. For $p = 0.5$ and $n = 1000$ it is about 0.946. So the level is close to 95% when the sample has at least 10 successes and 10 failures, the rule of Chapter 8.

::: example ex:cfi-park (The park)
In the poll of 1000 voters with $\hat{p} = 0.52$, the margin of error is about 0.031. The 95% confidence interval for $p$ is from $0.52 - 0.031 = 0.489$ to $0.52 + 0.031 = 0.551$. So the support for the park can be below one half. The poll does not show that a majority supports the park.
:::

::: example ex:cfi-small-poll (Two polls)
In @fig:cfi-opening the poll of 400 voters has $\hat{p} = 0.55$ and the margin $1.96\sqrt{\frac{0.55 \cdot 0.45}{400}} \approx 0.049$. Its interval is from 0.501 to 0.599. The poll of 1500 voters has $\hat{p} = 0.51$ and the margin 0.025, so its interval is from 0.485 to 0.535. Both intervals contain the values from 0.501 to 0.535.
:::

::: pitfall
The rule of 10 successes and 10 failures matters. For $p = 0.05$ and $n = 20$, the interval of @def:cfi-proportion-interval contains $p$ in only about 64% of all samples. One reason: a sample with no success gives $\hat{p} = 0$ and the interval from 0 to 0, which misses every $p > 0$.
:::

::: check chk:cfi-proportion
1. A random sample of 500 students finds that 60% of them play an instrument. Find the 95% confidence interval for the proportion of all students.
2. A poll gives the interval from 0.42 to 0.48. What was $\hat{p}$, and what was the margin of error?
3. Is the interval of question 1 reliable by the rule of 10 successes and 10 failures?
:::
