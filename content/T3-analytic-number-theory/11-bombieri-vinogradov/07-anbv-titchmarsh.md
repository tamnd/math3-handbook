---
title: The divisors of p - 1
---

How many divisors has $p - 1$ on average? This was Titchmarsh's question in 1930, and he needed the generalized Riemann hypothesis for the answer [@titchmarsh1930].

## A small case and a table

For $x = 20$ the primes are $2, 3, 5, 7, 11, 13, 17, 19$, and
$$ \sum_{p \le 20} \tau(p - 1) = \tau(1) + \tau(2) + \tau(4) + \tau(6) + \tau(10) + \tau(12) + \tau(16) + \tau(18) = 1 + 2 + 3 + 4 + 4 + 6 + 5 + 6 = 31 . $$
There are 8 primes and $\log 20$ is 3.0. The mean of $\tau(n)$ for $n \le 20$ is 3.3, and for the numbers $p - 1$ it is 3.9.

| $x$ | $\sum_{p \le x} \tau(p - 1)$ | Divided by $x$ |
| --- | --- | --- |
| $10^4$ | 19069 | 1.9069 |
| $10^5$ | 191593 | 1.9159 |
| $10^6$ | 1926814 | 1.9268 |

The number of primes is about $\frac{x}{\log x}$, so the mean of $\tau(p - 1)$ is about $1.9 \log x$. For all integers it is about $\log x$. A number $p - 1$ is always even for $p > 2$, and it is divisible by 3 for half of the primes. In general $d$ divides $p - 1$ with the probability $\frac{1}{\varphi(d)}$ and not $\frac1d$. The sums $\sum_{d \le y} \frac{1}{\varphi(d)}$ and $\sum_{d \le y} \frac1d$ have the quotient $C = 1.9436$ in the limit.

::: theorem thm:anbv-titchmarsh (The divisor problem of Titchmarsh)
For $x \ge 10$
$$ \sum_{p \le x} \tau(p - 1) = \frac{\zeta(2) \zeta(3)}{\zeta(6)} \, x + O\Big( \frac{x \log\log x}{\log x} \Big) . $$ {#eq:anbv-titchmarsh}
:::

To find this sum is the [[titchmarsh-divisor-problem|**Titchmarsh divisor problem**]].

## The hyperbola

The sum counts the pairs $(d, m)$ of positive integers for which $dm + 1$ is a prime $p \le x$. They lie under the hyperbola $dm = x - 1$ in @fig:anbv-hyperbola. The figure is symmetric, so we count the pairs with $d < m$ twice and the pairs with $d = m$ once. Then $d < \sqrt x$, and this is nearly the range of the Bombieri-Vinogradov theorem.

::: figure fig:anbv-hyperbola {fig=t3-anbv-hyperbola width=0.75}
The pairs $(d, m)$ with $dm = p - 1$ for the primes $p \le 200$, both coordinates up to 60. The line $d = m$ is dashed. The shaded strip is a part with $d$ near $\sqrt x$, where the Bombieri-Vinogradov theorem does not reach.
:::

::: proof
Let $L = \log x$. For bounded $x$ there is nothing to prove, so $x$ may be as large as we need.

*Step 1: symmetry.* For a prime $p \le x$ the divisors of $p - 1$ are the $d$ with $d^2 < p - 1$, the numbers $\frac{p - 1}{d}$ for these $d$, and $\sqrt{p - 1}$ if $p - 1$ is a square. The condition $d^2 < p - 1$ means $p > d^2 + 1$. So
$$ \sum_{p \le x} \tau(p - 1) = 2 \sum_{d < \sqrt x} \big( \pi(x; d, 1) - \pi(\min(x, d^2 + 1); d, 1) \big) + O(\sqrt x) . $$ {#eq:anbv-symmetry}

*Step 2: the corner.* We bound the sum of $\pi(d^2 + 1; d, 1)$. For $d \le x^{1/4}$ there are at most $d$ integers $1 + jd \le d^2 + 1$ with $j \ge 1$, and these $d$ give at most $\sqrt x$. For $x^{1/4} < d < \sqrt x$ we use @thm:anls-brun-titchmarsh for the interval $(0, d^2 + 1]$. Since $\log \frac{d^2 + 1}{d} \ge \frac L4$, the count is $O\big( \frac{d^2}{\varphi(d) L} \big)$. The sum over $d$ is at most
$$ O\Big( \frac{\sqrt x}{L} \Big) \sum_{d < \sqrt x} \frac{d}{\varphi(d)} = O\Big( \frac xL \Big) $$
by the first part of @lem:anbv-phi-sum. So the corner does not matter, and we need $2 \sum_{d < \sqrt x} \pi(x; d, 1)$.

*Step 3: the moduli in reach.* Let $D_0 = \sqrt x \, L^{-6}$. By @cor:anbv-pi-form with $A = 1$ and the class $a = 1$
$$ \sum_{d \le D_0} \pi(x; d, 1) = \operatorname{li}(x) \sum_{d \le D_0} \frac{1}{\varphi(d)} + O\Big( \frac xL \Big) = \operatorname{li}(x) \big( C \log D_0 + O(1) \big) + O\Big( \frac xL \Big) . $$
Here $\log D_0 = \frac L2 - 6 \log L$. One partial integration gives $\operatorname{li}(x) = \frac xL + O\big( \frac{x}{L^2} \big)$, when we split the integral of $\frac{1}{\log^2 t}$ at $\sqrt x$. So the sum is $\frac C2 x + O\big( \frac{x \log L}{L} \big)$.

*Step 4: the gap.* For $D_0 < d < \sqrt x$ we have $\log \frac xd \ge \frac L2$, and @thm:anls-brun-titchmarsh gives $\pi(x; d, 1) = O\big( \frac{x}{\varphi(d) L} \big)$. By the second part of @lem:anbv-phi-sum
$$ \sum_{D_0 < d < \sqrt x} \frac{1}{\varphi(d)} = C \log \frac{\sqrt x}{D_0} + O(1) = O(\log L) . $$ {#eq:anbv-gap}
So the gap contributes $O\big( \frac{x \log L}{L} \big)$. We add the parts and multiply by 2.
:::

The proof used three facts about $\pi(x; d, 1)$, one for each range of $d$. In the gap an upper bound of the right size is enough, because the gap is short on the scale of $\log d$.

::: figure fig:anbv-titchmarsh {fig=t3-anbv-titchmarsh width=0.85}
Solid: $\frac1x \sum_{p \le x} \tau(p - 1)$ for $x$ from $10^2$ to $10^6$, on a logarithmic axis. Dashed: the limit $1.9436$.
:::

@fig:anbv-titchmarsh shows a slow approach, as the error term lets us expect: $\frac{\log\log x}{\log x}$ is still 0.19 for $x = 10^6$. The proof needs only the class $a = 1$. For one fixed class one can go beyond $\sqrt x$, and then the error becomes much smaller (@sec:anbv-level).

::: check chk:anbv-titchmarsh
1. Write the pairs $(d, m)$ for $p = 13$. Which of them does @eq:anbv-symmetry count before the factor 2?
2. Why is $\frac xd$ not a good enough bound for $\pi(x; d, 1)$ in the gap?
3. What does the proof give for $\sum_{p \le x} \tau(p + 1)$?
:::
