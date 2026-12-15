---
title: Catching e
---

The amounts $a_n$ rise. Do they rise beyond every bound, like $2^n$, or do they stay below some number? To answer, we build a second row that comes down from above.

## A row from above

Let
$$ b_n = \left(1 + \frac1n\right)^{n+1} = a_n \cdot \left(1 + \frac1n\right). $$
So $b_n$ is one step more of the same growth, and $b_n > a_n$ for every $n$. The first values are $b_1 = 4$, $b_2 = 3.375$, $b_3 \approx 3.160$ and $b_5 = 1.2^6 \approx 2.986$.

::: proposition prop:enum-fall (The row from above falls)
For every whole number $n \ge 2$, $b_{n-1} > b_n$.
:::

::: proof
We show that $\frac{b_{n-1}}{b_n} > 1$. As in the proof of @prop:enum-rise,
$$ \frac{b_{n-1}}{b_n} = \frac{\left(\frac{n}{n-1}\right)^n}{\left(\frac{n+1}{n}\right)^{n+1}} = \left(\frac{n^2}{n^2 - 1}\right)^n \cdot \frac{n}{n+1} = \left(1 + \frac{1}{n^2 - 1}\right)^n \cdot \frac{n}{n+1}. $$
By the inequality of Bernoulli, $\left(1 + \frac{1}{n^2 - 1}\right)^n \ge 1 + \frac{n}{n^2 - 1}$. Since $n^2 - 1 < n^2$, we have $\frac{n}{n^2 - 1} > \frac{n}{n^2} = \frac1n$. So
$$ \frac{b_{n-1}}{b_n} > \left(1 + \frac1n\right) \cdot \frac{n}{n+1} = \frac{n+1}{n} \cdot \frac{n}{n+1} = 1. $$
:::

## Two rows that close in

Now we have a row that rises and a row that falls, and each $a_n$ is below the matching $b_n$. More is true: every $a$ is below every $b$.

::: proposition prop:enum-between (Every a below every b)
For all whole numbers $m, n \ge 1$, $a_m < b_n$. In particular $2 \le a_m < 3$ for every $m$.
:::

::: proof
Let $k$ be the larger of $m$ and $n$. The $a$ row rises and the $b$ row falls, so $a_m \le a_k < b_k \le b_n$. For the second claim, $a_1 = 2$ and the row rises, so $a_m \ge 2$. Take $n = 5$: $a_m < b_5 = 1.2^6 = 2.985\,984 < 3$.
:::

The gap between the rows becomes small. Since $b_n = a_n \left(1 + \frac1n\right)$,
$$ b_n - a_n = \frac{a_n}{n} < \frac3n. $$
For $n = 1000$ the gap is less than $0.003$, and for $n = 10^6$ it is less than $0.000\,003$.

So the intervals $[a_n, b_n]$ sit one inside the other: each one starts higher and ends lower than the one before. Their widths go down below every positive number (@fig:enum-nested). This is the situation of the squeeze in Chapter 3, and the completeness of the real numbers (@rem:rexp-complete) gives exactly one number in all the intervals.

::: figure fig:enum-nested {fig=s18-enum-nested width=0.9}
The intervals $[a_n, b_n]$ for $n = 1, 2, 3, 5, 10, 30$ and 100, each on its own number line, one under the other. Each interval lies inside the one above it, and the dashed line at $2.718\ldots$ passes through all of them.
:::

::: definition def:enum-e (The number e)
The **number e** is the one real number that lies in all the intervals $\left[\left(1 + \frac1n\right)^n, \left(1 + \frac1n\right)^{n+1}\right]$ for $n = 1, 2, 3, \dots$ To ten decimals,
$$ e = 2.718\,281\,828\,4\ldots $$
:::

The number $e$ is the amount that one coin approaches at 100 % a year when the interest is added more and more often. For each $n$, $a_n < e < b_n$, so $a_n$ and $b_n$ give $e$ to within $\frac3n$. @fig:enum-rows shows the two rows closing in on $e$.

::: figure fig:enum-rows {fig=s18-enum-rows width=0.85}
The points $(n, a_n)$ below and $(n, b_n)$ above, for $n = 1, \dots, 20$. The lower row rises and the upper row falls. Both come close to the dashed line $y = e$, and neither crosses it.
:::

::: example ex:enum-decimals (How large must n be?)
How large must $n$ be for $a_n$ to give the first two decimals of $e$?

We want $e - a_n < 0.005$. Since $e - a_n < b_n - a_n < \frac3n$, the choice $n = 600$ works, because $\frac{3}{600} = 0.005$. In fact $a_{600} \approx 2.7160$ and $b_{600} \approx 2.7205$, so $e$ lies between them and starts with $2.7$. The rows close in slowly: each new decimal needs about ten times as many parts. @sec:enum-series gives a much faster way.
:::

::: pitfall pit:enum-not-fraction
"$e$ is about $2.718$, so $e = \frac{2718}{1000}$." No fraction is equal to $e$. Like $\sqrt{2}$ and $\pi$, the number $e$ is irrational: its decimals never end and never repeat. Euler proved this in 1737. A decimal such as $2.718$ is only an approximation.
:::

::: check chk:enum-limit
1. Compute $b_4 = \left(\frac54\right)^5$ to three decimals. What does it tell you about $e$?
2. The values $a_{10} \approx 2.594$ and $b_{10} \approx 2.853$. Give an interval of width less than $0.3$ that contains $e$.
3. Why can $e$ not be equal to $2.7$? Use $a_n$ and $b_n$ for one value of $n$.
4. Use $b_n - a_n < \frac3n$ to find an $n$ for which $a_n$ and $b_n$ differ by less than $0.0001$.
:::
