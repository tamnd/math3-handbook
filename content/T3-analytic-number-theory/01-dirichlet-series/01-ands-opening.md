---
title: From a sequence to a function
---

Start with ten values. The numbers $\tau(1), \dots, \tau(10)$ are
$$ 1,\ 2,\ 2,\ 3,\ 2,\ 4,\ 2,\ 4,\ 3,\ 4 , $$
and their sum is 27, so the average is $2.7$. We write $D(x) = \sum_{n \le x} \tau(n)$ and compare $D(x)/x$ with $\log x$.

| $x$ | $D(x)$ | $D(x)/x$ | $\log x$ | difference |
| --- | --- | --- | --- | --- |
| $10$ | 27 | 2.7000 | 2.3026 | 0.3974 |
| $10^2$ | 482 | 4.8200 | 4.6052 | 0.2148 |
| $10^3$ | 7 069 | 7.0690 | 6.9078 | 0.1612 |
| $10^4$ | 93 668 | 9.3668 | 9.2103 | 0.1565 |
| $10^5$ | 1 166 750 | 11.6675 | 11.5129 | 0.1546 |
| $10^6$ | 13 970 034 | 13.9700 | 13.8155 | 0.1545 |

By @thm:arf-divisor-sum the difference lies between $-1$ and $1$. The table says much more: it seems to have a limit near $0.1544$. In @sec:ands-mean-values we prove that the limit is $2\gamma - 1$, with an error of the size $\frac{1}{\sqrt x}$. The mean near $x$ is a little larger than the mean from 1 to $x$. It is the derivative of $x \log x + (2\gamma - 1)x$, which is $\log x + 2\gamma$, the dashed curve in @fig:ands-opening.

## The series of the sequence

Dirichlet's method replaces the sequence by one function. For real $s > 1$ the series $\zeta(s) = \sum_{n \ge 1} n^{-s}$ converges absolutely. Multiply it by itself. The terms $a^{-s}$ and $b^{-s}$ give $(ab)^{-s}$. So the pairs $(1, 6)$, $(2, 3)$, $(3, 2)$ and $(6, 1)$ all give $6^{-s}$, and $6^{-s}$ appears $\tau(6) = 4$ times. In general
$$ \zeta(s)^2 = \sum_{a = 1}^{\infty} \sum_{b = 1}^{\infty} \frac{1}{(ab)^s} = \sum_{n = 1}^{\infty} \frac{\tau(n)}{n^s} . $$ {#eq:ands-tau-series}
The values of $\tau$ jump, but the function on the left is smooth. At $s = 2$ it is $\frac{\pi^4}{36} = 2.7058$, by @prop:res-basel.

How can such a function know an average? Look at $s$ near 1. By @thm:gz-zeta-continuation $\zeta(s)$ is close to $\frac{1}{s - 1}$ there, so $\zeta(s)^2$ is close to $\frac{1}{(s - 1)^2}$. The sequence $\log n$ has the series $\sum n^{-s} \log n = -\zeta'(s)$, and this is close to $\frac{1}{(s - 1)^2}$ too. The two sequences have the same average in the first order, and their functions have the same size near $s = 1$. The next term has a meaning too. By @eq:gz-zeta-minus-pole $\zeta(s) = \frac{1}{s - 1} + \gamma + \cdots$, so $\zeta(s)^2 = \frac{1}{(s - 1)^2} + \frac{2\gamma}{s - 1} + \cdots$. The number $2\gamma$ is the one in the dashed curve.

This is not a proof. Let $a_n = n \log 2$ when $n$ is a power of 2, and $a_n = 0$ otherwise. Its series is geometric, with the sum $\frac{\log 2}{1 - 2^{1 - s}}$. Near $s = 1$ this is close to $\frac{1}{s - 1}$, as $\zeta(s)$ is. But the average of $a_1, \dots, a_n$ has no limit: at $n = 2^k$ it is almost $2 \log 2$, and one step before $n = 2^{k + 1}$ it is only about $\log 2$. So the size near one point is not enough, and we ask three questions.

1. For which complex $s$ does $\sum a_n n^{-s}$ converge, and is the sum a holomorphic function?
2. Which operations on sequences belong to the product, the quotient and the derivative of functions?
3. What does the function know about the sums $\sum_{n \le x} a_n$?

Sections 1.3 to 1.5 answer the first two, and @sec:ands-landau has a first answer to the third. The full answer needs a contour integral and comes in Chapter 3. But Sections 1.7 and 1.8 find much with real numbers only. All of it rests on one tool, partial summation.

We write $s = \sigma + it$ with real $\sigma$ and $t$. Then $n^{-s} = e^{-s \log n}$, and $\lvert n^{-s} \rvert = n^{-\sigma}$. So the size of a term depends only on $\sigma$, and the regions of this chapter are half-planes $\sigma > \sigma_0$.

::: check chk:ands-opening
1. Find the coefficient of $12^{-s}$ in $\zeta(s)^2$ and in $\zeta(s)^3$.
2. The sum $D(200)$ is 1098. Which value do you expect for $D(210)$? The true value is 1166.
3. Which sequence has the function $\zeta(s)\, \zeta(s - 1)$, for $s > 2$?
:::
