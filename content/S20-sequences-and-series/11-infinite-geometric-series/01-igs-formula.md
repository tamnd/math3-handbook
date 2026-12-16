---
title: "The sum of an infinite geometric series"
---

In Chapter 5 we added the first $n$ terms of a geometric sequence. Now we add all the terms, with the meaning of @def:inf-sum. The number $S$ is the [[sum-of-infinite-series|sum]] of a series if for every $\varepsilon > 0$ there is an $N$ such that $|S_n - S| < \varepsilon$ for every $n \ge N$, where $S_n$ are the [[series-partial-sum|partial sums]].

::: definition def:igs-series (Infinite geometric series)
An **infinite geometric series** is an [[infinite-series|infinite series]] $a + ar + ar^2 + \dots$ whose terms are the terms of a geometric sequence with the first term $a$ and the ratio $r$. Its partial sums are $S_n = a + ar + \dots + ar^{n-1}$.
:::

Zeno's series $\frac12 + \frac14 + \frac18 + \dots$ of @thm:inf-halves has $a = \frac12$ and $r = \frac12$, and its sum is 1. Its gap $1 - S_n = \frac{1}{2^n}$ halves at each step. The same idea works for every ratio between $-1$ and 1.

## The formula

::: theorem thm:igs-sum (The sum of an infinite geometric series)
Let $|r| < 1$. Then the series $a + ar + ar^2 + \dots$ has a sum, and
$$ a + ar + ar^2 + \dots = \frac{a}{1 - r}. $$
:::

::: proof
Let $S = \frac{a}{1 - r}$. Since $r \ne 1$, @thm:gsm-sum gives
$$ S_n = \frac{a(1 - r^n)}{1 - r} = S - \frac{a}{1 - r}\,r^n, \quad\text{so}\quad S - S_n = \frac{a}{1 - r}\,r^n. $$
If $a = 0$, then every $S_n$ is 0 and so is $S$. Let $a \ne 0$. The gaps $b_n = \frac{ar}{1 - r}\,r^{n-1}$ form a geometric sequence with the ratio $r$. Since $|r| < 1$, part 2 of @thm:gsq-size gives, for every $\varepsilon > 0$, an $N$ such that $|b_n| < \varepsilon$ for every $n \ge N$. So $|S_n - S| < \varepsilon$ for every $n \ge N$, and $S$ is the sum of the series.
:::

In words: the sum is the first term divided by 1 minus the ratio. The proof gives more than the sum. It gives the exact gap after $n$ terms:
$$ S - S_n = \frac{ar^n}{1 - r}. $$
This is the first term that we left out, $ar^n$, divided by $1 - r$. If $0 < r < 1$ and $a > 0$, every gap is positive, so the partial sums climb up to $S$ and never pass it. If $r < 0$, the sign of the gap changes at each step, so the partial sums jump over $S$ and back. @fig:igs-partial shows both cases.

::: figure fig:igs-partial {fig=s20-igs-partial width=1}
The partial sums $S_1$ to $S_8$ as dots, with the first term 1. (a) For $r = \frac12$ they climb to the dashed line at 2. (b) For $r = -\frac12$ they jump above and below the dashed line at $\frac23$, and the jumps get smaller. (c) For $r = -1$ they are $1, 0, 1, 0, \dots$ and do not settle.
:::

::: example ex:igs-alternate (Signs that change)
For $1 - \frac12 + \frac14 - \frac18 + \dots$ we have $a = 1$ and $r = -\frac12$. The sum is $\frac{1}{1 + \frac12} = \frac23$. The partial sums are $1$, $0.5$, $0.75$, $0.625$, $0.6875$, ..., and each gap to $\frac23$ is half of the gap before, with the other sign.
:::

## How many terms are enough?

The proof of @thm:gsq-size gives an $N$ with no calculator. Write $\frac{1}{|r|} = 1 + h$. The inequality of Bernoulli (@prop:dbl-bernoulli) gives $(1 + h)^n \ge 1 + nh$, so $|r|^n \le \frac{1}{1 + nh}$.

::: example ex:igs-how-many (The ratio 0.9)
For $1 + 0.9 + 0.81 + \dots$ the sum is $\frac{1}{0.1} = 10$, and the gap after $n$ terms is $\frac{0.9^n}{0.1} = 10 \cdot 0.9^n$. When is the gap less than $0.01$? Here $\frac{1}{0.9} = 1 + \frac19$, so $h = \frac19$ and
$$ 10 \cdot 0.9^n \le \frac{10}{1 + \frac{n}{9}} = \frac{90}{9 + n}. $$
This is less than $0.01$ when $9 + n > 9000$, so $n = 8992$ terms are enough. A calculator shows that $0.9^{65} \approx 0.00106$ and $0.9^{66} \approx 0.00096$, so 66 terms are already enough. The bound is rough, but it proves that an $N$ exists.
:::

## When there is no sum

::: proposition prop:igs-no-sum (No sum for a large ratio)
Let $a \ne 0$ and $|r| \ge 1$. Then the series $a + ar + ar^2 + \dots$ is [[divergent-infinite-series|divergent]].
:::

::: proof
Each term has $|ar^{n-1}| = |a| \cdot |r|^{n-1} \ge |a|$. So with $\varepsilon = |a| > 0$, no term from any place on is less than $\varepsilon$, and the terms do not settle near 0. By @thm:inf-term-test the series has no sum.
:::

For $r = 1$ the partial sums $na$ grow without end. For $r = -1$ they are $a, 0, a, 0, \dots$, as in @prop:inf-jump and @fig:igs-partial (c), and they jump for ever.

::: pitfall pit:igs-minus-one (Is $1 + 2 + 4 + 8 + \dots$ equal to $-1$?)
Tom puts $a = 1$ and $r = 2$ in the formula and gets $\frac{1}{1 - 2} = -1$. A sum of positive numbers cannot be negative. The partial sums are $2^n - 1$, and they grow without end. By @prop:igs-no-sum the series has no sum, and the formula of @thm:igs-sum is not true for $r = 2$.
:::

A quick trick gives the formula. If $S = a + ar + ar^2 + \dots$, then $S = a + r(a + ar + \dots) = a + rS$, so $S = \frac{a}{1 - r}$. For $r = 2$ the same trick gives $S = 1 + 2S$ and $S = -1$. The error is in the first step: the trick treats $S$ as a number, but for $r = 2$ there is no such number. So first prove that the sum exists, with @thm:igs-sum. Then the trick is a good way to remember the formula.

::: check chk:igs-formula
1. Find $6 + 2 + \frac23 + \dots$.
2. Find $5 - \frac54 + \frac{5}{16} - \dots$.
3. Does $1 - 1.1 + 1.21 - \dots$ have a sum?
4. For $1 + \frac13 + \frac19 + \dots$, find the gap $S - S_n$ and the first $n$ for which it is less than $0.001$.
:::
