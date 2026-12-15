---
title: "The shape of the distribution"
---

The bars of @fig:bdi-opening rise from $k = 0$ to $k = 7$ and fall after. For a fair coin the bars are symmetric. In this section we find where the bars rise and fall, and we find the most likely number of successes. @fig:bdi-shapes shows three examples.

::: figure fig:bdi-shapes {fig=s21-bdi-shapes width=0.95}
The distributions $\operatorname{Bin}(10, p)$ for $p = 0.2$, $p = 0.5$ and $p = 0.8$. For $p = 0.5$ the chart is symmetric about 5. The charts for $p = 0.2$ and $p = 0.8$ are mirror images of each other.
:::

## From one bar to the next

::: proposition prop:bdi-ratio (The ratio of two neighbouring bars)
Let $X$ have the distribution $\operatorname{Bin}(n, p)$ with $0 < p < 1$. For $0 \le k \le n - 1$,
$$ \frac{P(X = k + 1)}{P(X = k)} = \frac{n - k}{k + 1} \cdot \frac{p}{q}. $$
:::

::: proof
By @prop:bnt-rise, $\binom{n}{k+1} = \binom{n}{k} \frac{n - k}{k + 1}$. So
$$ \frac{P(X = k + 1)}{P(X = k)} = \frac{\binom{n}{k+1} p^{k+1} q^{n-k-1}}{\binom{n}{k} p^k q^{n-k}} = \frac{n - k}{k + 1} \cdot \frac{p}{q}. $$
:::

The bar at $k + 1$ is taller than the bar at $k$ when the ratio is more than 1, that is, when $(n - k)p > (k + 1)q$. Multiply out and use $p + q = 1$: this is $np - kp > kq + q$, or $k + 1 < (n + 1)p$. So the bars rise while $k + 1 < (n + 1)p$ and fall when $k + 1 > (n + 1)p$.

::: proposition prop:bdi-mode (The most likely number of successes)
Let $X$ have the distribution $\operatorname{Bin}(n, p)$ with $0 < p < 1$, and let $m = (n + 1)p$.

(a) If $m$ is not a whole number, the most likely value of $X$ is the whole number $\lfloor m \rfloor$, the largest whole number below $m$.

(b) If $m$ is a whole number, the values $m - 1$ and $m$ are equally likely, and both are the most likely values of $X$.
:::

::: proof
By the argument above, $P(X = k + 1) > P(X = k)$ when $k + 1 < m$, and $P(X = k + 1) < P(X = k)$ when $k + 1 > m$. In (a), the bars rise up to the bar at $\lfloor m \rfloor$ and fall after it. In (b), the ratio for $k + 1 = m$ is exactly 1, so the bars at $m - 1$ and $m$ are equal, and the other bars are lower.
:::

::: example ex:bdi-mode (The free throws)
For $n = 10$ and $p = 0.7$, $m = 11 \cdot 0.7 = 7.7$. So the most likely number of baskets is 7, as @fig:bdi-opening shows. For $p = 0.75$, $m = 8.25$, and the most likely number is 8.
:::

::: example ex:bdi-two-modes (Two most likely values)
Roll a die 11 times. Here $m = 12 \cdot \frac{1}{6} = 2$, a whole number. So 1 six and 2 sixes are equally likely:
$$ P(X = 1) = 11 \cdot \frac{5^{10}}{6^{11}}, \qquad P(X = 2) = 55 \cdot \frac{5^9}{6^{11}} = 11 \cdot \frac{5^{10}}{6^{11}}. $$
Each is about 0.296. The mean number of sixes is $\frac{11}{6} \approx 1.83$, between the two.
:::

## Symmetry

If $X$ counts the successes, then $n - X$ counts the failures. A failure has the probability $q$, so $n - X$ has the distribution $\operatorname{Bin}(n, q)$. Thus the chart of $\operatorname{Bin}(n, q)$ is the chart of $\operatorname{Bin}(n, p)$ seen in a mirror, as for $p = 0.2$ and $p = 0.8$ in @fig:bdi-shapes. For $p = q = \frac{1}{2}$, the chart is its own mirror image, because $\binom{n}{k} = \binom{n}{n-k}$ by @thm:cmb-symmetry. For $p < \frac{1}{2}$ the tall bars are on the left, and the long tail of short bars is on the right.

::: pitfall pit:bdi-likely (The most likely value is not likely)
The most likely number of successes can have a small probability. In 100 tosses of a fair coin, the most likely number of heads is 50, but $P(X = 50) = \binom{100}{50} \frac{1}{2^{100}} \approx 0.080$. So in 12 of 13 such series, the number of heads is not 50. The values near the most likely value together are likely. For example, $P(45 \le X \le 55) \approx 0.73$.
:::

::: check chk:bdi-shape
1. Find the most likely number of successes for $\operatorname{Bin}(15, 0.3)$ and for $\operatorname{Bin}(19, 0.25)$.
2. For $\operatorname{Bin}(10, 0.7)$, compute $\frac{P(X = 8)}{P(X = 7)}$ with @prop:bdi-ratio. Which of the two bars is taller?
3. Use the symmetry to find $P(X = 7)$ for $\operatorname{Bin}(10, 0.3)$ from @ex:bdi-free-throws.
4. For which $p$ is $X = 0$ the most likely value of $\operatorname{Bin}(4, p)$?
:::
