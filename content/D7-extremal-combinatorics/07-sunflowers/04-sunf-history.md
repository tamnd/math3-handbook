---
title: Which bound, and when?
---

## Exact comparison

For $r$ petals and sets with $w$ points we have two bounds:
$$ w! \, (r - 1)^w \quad \text{and} \quad \Big( 32 \, r \, \big( \lfloor \log_2 w \rfloor + 1 \big) \Big)^w . $$
We compare their $w$-th roots
$$ a_r(w) = (r - 1) \, (w!)^{1/w} \quad \text{and} \quad b_r(w) = 32 \, r \, \big( \lfloor \log_2 w \rfloor + 1 \big) . $$ {#eq:sunf-roots}
The first one grows about like $(r-1) \frac{w}{e}$ by Stirling's formula. The second one is constant while $w$ runs from $2^j$ to $2^{j+1} - 1$, and then it jumps by $32r$. So the second bound is better for all large $w$. The constant 32 makes "large" quite large.

::: example ex:sunf-crossing (From which $w$ on)
For $r = 3$ the values, rounded to two decimals, are:

| $w$ | 10 | 100 | 1000 | 1430 | 1431 | 2048 | 10000 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $a_3(w)$ | 9.06 | 75.99 | 738.98 | 1055.49 | 1056.23 | 1510.32 | 7361.65 |
| $b_3(w)$ | 384 | 672 | 960 | 1056 | 1056 | 1152 | 1344 |

The new bound is better for the first time at $w = 1431$, and it stays better for all larger $w$, as we show below.

For $r = 10$ the first time is $w = 963$, with $a_{10}(963) = 3202.86$ and $b_{10} = 3200$. But at $w = 1024$ the right side jumps to 3520, and $a_{10}(1024) = 3404.93$ is smaller. So for $w$ from 1024 to 1058 the old bound is better again. From $w = 1059$ on the new one is better, with $a_{10}(1059) = 3520.86$. @fig:sunf-bounds shows both cases.
:::

::: figure fig:sunf-bounds {fig=d7-sunf-bounds width=1}
The logarithms of the roots @eq:sunf-roots to the base 2. (a) $r = 3$. The curve is $a_3(w)$ and the steps are $b_3(w)$. They cross between $w = 1430$ and $w = 1431$. (b) $r = 10$, for $w$ from 940 to 1080. The curve is above the step from $w = 963$ to $w = 1023$, below it up to $w = 1058$, and above it from $w = 1059$ on.
:::

The places in the example come from a program that compares the two integers $w! (r-1)^w$ and $b_r(w)^w$ exactly (@sec:sunf-computing). No rounding is involved. The program checks all $w$ up to 4096. For larger $w$ we need an argument.

::: proposition prop:sunf-crossing (The new bound stays better)
For $r = 3$ the new bound is smaller than the bound of Erdős and Rado if and only if $w \ge 1431$. For $r = 10$ this holds if and only if $963 \le w \le 1023$ or $w \ge 1059$.
:::

::: proof
For $w \le 4096$ the program compares the integers. Let $w \ge 2^{12}$ and choose $j \ge 12$ with $2^j \le w < 2^{j+1}$. From $e^w = \sum_i \frac{w^i}{i!} > \frac{w^w}{w!}$ we get $(w!)^{1/w} > \frac we \ge \frac{2^j}{e}$. So
$$ \frac{a_r(w)}{b_r(w)} > \frac{r-1}{32 \, r \, e} \cdot \frac{2^j}{j + 1} . $$
If $j$ grows by 1, the factor $\frac{2^j}{j+1}$ is multiplied by $\frac{2(j+1)}{j+2} > 1$. So it is enough to look at $j = 12$, where $\frac{2^{12}}{13} > 315$. For $r = 3$ the right side is more than $\frac{2 \cdot 315}{96 \cdot 2.72} > 2.4$. For $r = 10$ it is more than $\frac{9 \cdot 315}{320 \cdot 2.72} > 3.2$.
:::

## Sixty years of bounds

Before 2019 all known bounds had the form $w^{(1 + o(1)) w}$ for fixed $r$, like $w!$ itself. In 2019 R. Alweiss, S. Lovett, K. Wu and J. Zhang proved that $(C r^3 \log w \log \log w)^w$ sets are enough for $w \ge 3$, with a constant $C$ [@alweiss2021]. They used the step from a family to a spread link, and showed that a random part contains a member of a spread family with probability close to 1. The proof of @cor:kkc-fknp by Frankston, Kahn, Narayanan and Park grew out of this work [@frankston2021].

A. Rao simplified the argument with ideas from coding theory and got $(C r \log(rw))^w$ [@rao2020]. T. Bell, S. Chueluecha and L. Warnke saw that a part needs to be good only with probability $\frac 12$, if there are twice as many parts [@bellchueluecha2021]. This is the trick with $2r$ parts in our proof. It gives $(C r \log w)^w$ for $w \ge 2$, and the explicit constant in @thm:sunf-log-bound comes from the explicit constant 16 in D4.

::: pitfall pit:sunf-spread-limit (Spread families cannot remove the logarithm)
One could hope to prove the sunflower conjecture with a better version of @eq:sunf-fknp, without the logarithm. This is not possible. In the block family with $w$ blocks of $m$ points the spread parameter is $\frac 1m$. A random set with a density $p$ meets all $w$ blocks with the probability $(1 - (1-p)^m)^w$, and this is small unless $pm$ is at least about $\log w$. So the logarithm in the theorem for spread families is needed. A proof of the conjecture needs another way to find disjoint members of a spread family.
:::

What is known about the conjecture itself? A preprint of OpenAI, dated November 24, 2026, claims a proof, with a formal proof in Lean for the statement about sets of size exactly $w$ [@openai2026b]. It is not refereed at the time of writing, and this chapter does not use it.

::: check chk:sunf-history
1. For $r = 3$ compute $b_3(w)$ for $w = 2047$ and $w = 2048$. By what factor does the bound @eq:sunf-log-bound itself change?
2. Why is $a_r(w)$ increasing in $w$?
3. Does @thm:sunf-log-bound give a sunflower with three petals in a family of $2^{700}$ sets with 100 points each? Does the bound of Erdős and Rado?
:::
