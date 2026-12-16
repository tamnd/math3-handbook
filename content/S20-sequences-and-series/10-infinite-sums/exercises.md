---
title: Exercises
---

::: exercise exr:inf-first-sums {level=1}
Write the partial sums $S_1, S_2, S_3, S_4$ of each series. Say which ones seem to settle near a number. (a) $\frac1{10} + \frac1{100} + \frac1{1000} + \dots$ (b) $1 + 2 + 3 + 4 + \dots$ (c) $1 - 2 + 3 - 4 + \dots$
:::

::: exercise exr:inf-tolerance {level=1}
For the series $\frac12 + \frac14 + \frac18 + \dots$, find the smallest $N$ that works in @def:inf-sum for the tolerances $\varepsilon = 0.1$, $\varepsilon = 0.01$ and $\varepsilon = 0.0001$.
:::

::: exercise exr:inf-decimals {level=1}
Write $0.555\dots$ and $0.1212\dots$ as series. Use @thm:gsm-sum for the partial sums, and write each decimal as a fraction.
:::

::: exercise exr:inf-use-rules {level=1}
Find the sum of each series with @prop:inf-rules. (a) $\sum_{k=1}^{\infty} \frac7{2^k}$ (b) $\sum_{k=1}^{\infty} \frac4{k(k + 1)}$ (c) $\sum_{k=1}^{\infty} \left(\frac1{2^k} - \frac1{k(k + 1)}\right)$
:::

::: exercise exr:inf-which-test {level=1}
For each series, say what @thm:inf-term-test tells you. (a) $\sum_{k=1}^{\infty} \frac{k + 1}{k}$ (b) $\sum_{k=1}^{\infty} (-1)^k \cdot 3$ (c) $\sum_{k=1}^{\infty} \frac1{k + 5}$
:::

::: exercise exr:inf-down {level=1}
Show that the partial sums of $10 + 7 + 4 + 1 - 2 - \dots$ go below every number. Is the series divergent?
:::

::: exercise exr:inf-hare {level=2}
A hare runs at $8$ m/s and a tortoise at $0.8$ m/s. The tortoise starts $72$ m ahead. Write the times of the first three stages of Zeno's chase, find the total time as the sum of a series, and check it with an equation.
:::

::: exercise exr:inf-odd-pairs {level=2}
Chapter 8 proved in @ex:dmn-guess that $\sum_{k=1}^{n} \frac1{(2k - 1)(2k + 1)} = \frac{n}{2n + 1}$. Find the sum of the infinite series, and find the smallest $N$ for the tolerance $\varepsilon = 0.01$.
:::

::: exercise exr:inf-gap-two {level=2}
Show that $\frac2{k(k + 2)} = \frac1k - \frac1{k + 2}$. Find the partial sums of $\sum_{k=1}^{\infty} \frac2{k(k + 2)}$ and the sum of the series.
:::

::: exercise exr:inf-three-factors {level=2}
Show that $\frac1{k(k + 1)(k + 2)} = \frac12\left(\frac1{k(k + 1)} - \frac1{(k + 1)(k + 2)}\right)$, and find the sum of $\sum_{k=1}^{\infty} \frac1{k(k + 1)(k + 2)}$.
:::

::: exercise exr:inf-upper {level=2}
Group $\frac12 + \frac13$, then $\frac14 + \dots + \frac17$, and so on. Prove by induction that $H_{2^{m+1} - 1} \le m + 1$ for every $m \ge 0$, and conclude that $H_{2^m} \le 1 + m$.
:::

::: exercise exr:inf-doubling {level=2}
Tom writes: "Let $S = 1 + 2 + 4 + 8 + \dots$. Then $S = 1 + 2(1 + 2 + 4 + \dots) = 1 + 2S$, so $S = -1$." Find the error, and decide if the series has a sum.
:::

::: exercise exr:inf-odd-harmonic {level=2}
Show that $1 + \frac13 + \frac15 + \frac17 + \dots$ is divergent. Compare its terms with $\frac1{2k}$, and use @prop:inf-rules.
:::

::: exercise exr:inf-decide {level=2}
Decide whether each series has a sum, and give a reason. (a) $\sum_{k=1}^{\infty} \frac1{k \cdot 2^k}$ (b) $\sum_{k=1}^{\infty} \frac1{2k + 1}$ (c) $\sum_{k=1}^{\infty} \frac{k}{k^2 + 1}$ (d) $\sum_{k=1}^{\infty} \frac{k}{k + 1000}$
:::

::: exercise exr:inf-root-sum {level=3}
Show that $\frac1{\sqrt1} + \frac1{\sqrt2} + \dots + \frac1{\sqrt n} \ge \sqrt n$ for every $n \ge 1$. Use this to prove again that $\sum \frac1{\sqrt k}$ is divergent, without the harmonic series.
:::

::: exercise exr:inf-five-thirds {level=3}
Show that $\frac1{k^2} < \frac1{k - \frac12} - \frac1{k + \frac12}$ for $k \ge 2$. Prove that every partial sum of $\sum \frac1{k^2}$ is less than $\frac53$, and compare with $\frac{\pi^2}{6}$.
:::

::: exercise exr:inf-squares-of-terms {level=3}
Let $a_k \ge 0$ for every $k$, and let $\sum a_k$ have a sum. Prove that $\sum a_k^2$ also has a sum.
:::

## Talk about it

1. Zeno said that a runner must complete infinitely many tasks. Does the sum $\frac12 + \frac14 + \dots = 1$ answer him? What part of his question is about numbers, and what part is about time and motion?
2. Some students feel that $0.999\dots$ must be less than 1. Explain to them, with partial sums, why the two are equal.
