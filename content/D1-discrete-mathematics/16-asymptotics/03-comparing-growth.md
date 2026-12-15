---
title: Comparing growth
---

The running times of algorithms are built from a few kinds of functions: logarithms, powers, exponentials and factorials. This section puts them in order. The table shows what the order means in practice, on a machine that does $10^9$ steps per second.

| steps | $n = 10$ | $n = 100$ | $n = 1000$ | $n = 10^6$ |
|:--|--:|--:|--:|--:|
| $\log_2 n$ | 3 ns | 7 ns | 10 ns | 20 ns |
| $n$ | 10 ns | 100 ns | 1 µs | 1 ms |
| $n \log_2 n$ | 33 ns | 664 ns | 10 µs | 20 ms |
| $n^2$ | 100 ns | 10 µs | 1 ms | 17 minutes |
| $n^3$ | 1 µs | 1 ms | 1 s | 32 years |
| $2^n$ | 1 µs | $4 \cdot 10^{13}$ years | $3 \cdot 10^{284}$ years | far longer |

Here ns is a nanosecond, $10^{-9}$ seconds, and µs is a microsecond, $10^{-6}$ seconds. A faster machine divides each entry by a constant. It does not change the picture: an algorithm with $2^n$ steps is useless for $n = 100$ on any machine.

## Slower and faster

To say that one function grows much faster than another, we use one notion of limit. A sequence $u(n)$ *tends to 0*, written $u(n) \to 0$, if for each real number $\delta > 0$ there is an $n_0$ with $|u(n)| < \delta$ for all $n \ge n_0$. N1 studies limits in general; here we need only this case. We say that $g$ grows faster than $f$ when $f(n)/g(n) \to 0$, with $g(n) \ne 0$ for large $n$.

If $g$ grows faster than $f$, then $f(n) = O(g(n))$: take $\delta = 1$, so $|f(n)| < |g(n)|$ for large $n$. But $g(n)$ is not $O(f(n))$. Indeed, if $|g(n)| \le C |f(n)|$ for $n \ge n_1$, then $|f(n)/g(n)| \ge 1/C$ for those $n$, and this contradicts $f(n)/g(n) \to 0$ with $\delta = 1/C$.

::: proposition prop:growth-hierarchy (The order of growth)
Let $k \ge 1$ be an integer and $c > 1$ a real number. Then

1. $n^k / c^n \to 0$: each exponential grows faster than each power;
2. $c^n / n! \to 0$ and $n! / n^n \to 0$;
3. $(\log_2 n)^k / n \to 0$: each power of the logarithm grows slower than $n$.

So in the list
$$ \log_2 n, \quad n, \quad n \log_2 n, \quad n^2, \quad n^3, \quad 2^n, \quad 3^n, \quad n!, \quad n^n $$
each function grows faster than the one before it.
:::

::: proof
1. Write $c = 1 + h$ with $h > 0$. By the binomial theorem (@prop:bin-expansion), all terms of $(1 + h)^n$ are nonnegative, so $c^n \ge \binom{n}{k+1} h^{k+1}$ for $n \ge k + 1$. For $n \ge 2k + 2$ each of the factors $n, n - 1, \dots, n - k$ of $\binom{n}{k+1} = \frac{n (n-1) \cdots (n-k)}{(k+1)!}$ is at least $n/2$. So
$$ \frac{n^k}{c^n} \le \frac{n^k \, (k+1)! \, 2^{k+1}}{n^{k+1} \, h^{k+1}} = \frac{D}{n} , \qquad D = \frac{(k+1)! \, 2^{k+1}}{h^{k+1}} . $$
Given $\delta > 0$, we have $D/n < \delta$ for $n > D/\delta$. So $n^k / c^n \to 0$.
2. Let $m$ be an integer with $m \ge 2c$. For $n > m$,
$$ \frac{c^n}{n!} = \frac{c^m}{m!} \cdot \frac{c}{m+1} \cdot \frac{c}{m+2} \cdots \frac{c}{n} \le \frac{c^m}{m!} \Bigl(\frac{1}{2}\Bigr)^{n-m} , $$
and the right side tends to 0. Next, $\frac{n!}{n^n} = \frac{1}{n} \cdot \frac{2}{n} \cdots \frac{n}{n} \le \frac{1}{n}$, since each factor after the first is at most 1.
3. Let $m = \lfloor \log_2 n \rfloor$, so that $2^m \le n$ and $\log_2 n < m + 1$. Then $(\log_2 n)^k / n < (m+1)^k / 2^m$. By part 1 with $c = 2$, and since $(m+1)^k \le 2^k m^k$ for $m \ge 1$, the right side tends to 0 as $m$ grows, and $m$ grows with $n$.

For the list: $\log_2 n / n \to 0$ is part 3 with $k = 1$. Next, $n / (n \log_2 n) = 1/\log_2 n \to 0$, since $\log_2 n > 1/\delta$ for $n > 2^{1/\delta}$. Then $n \log_2 n / n^2 = \log_2 n / n \to 0$ by part 3 again, and $n^2 / n^3 = 1/n \to 0$. Part 1 with $c = 2$ puts $n^3$ before $2^n$. Since $(2/3)^n \le n / (3/2)^n$, part 1 with $c = 3/2$ puts $2^n$ before $3^n$. Part 2 with $c = 3$ puts $3^n$ before $n!$, and $n!/n^n \to 0$ ends the list.
:::

The same method shows that $(\log_2 n)^k / n^{\varepsilon} \to 0$ for each real $\varepsilon > 0$: in part 3, use $c = 2^{\varepsilon}$ in part 1. This uses real powers, which N1 defines. So a logarithm grows slower than every positive power, however small. The curves of @fig:growth-curves show the list for small $n$. For small $n$ the order can be different, as $2^3 < 3^2$ shows, and the proposition only speaks about large $n$.

## Logarithms

Logarithms in different bases differ by a constant factor: $\log_a n = \log_b n / \log_b a$. So $\log_a n = \Theta(\log_b n)$ for all bases $a, b > 1$, and we write $O(\log n)$ with no base. Inside an exponent the base matters: $2^{\log_2 n} = n$, while $2^{\log_4 n} = \sqrt{n}$.

The natural logarithm $\ln$ is the logarithm to the base $e \approx 2.718$. We use two facts about it from calculus: $\ln$ is increasing, and
$$ 1 - \frac{1}{y} \le \ln y \le y - 1 \qquad \text{for all } y > 0 . $$ {#eq:asy-ln-bounds}

::: proposition prop:harmonic-log (Harmonic numbers)
For each $n \ge 1$, the harmonic number $H_n = 1 + \frac{1}{2} + \dots + \frac{1}{n}$ satisfies
$$ \ln(n + 1) \le H_n \le 1 + \ln n . $$
So $H_n = \Theta(\log n)$, and $H_n = \ln n + O(1)$.
:::

::: proof
Let $k \ge 1$ and $y = (k+1)/k$. Then $y - 1 = 1/k$ and $1 - 1/y = 1/(k+1)$, so @eq:asy-ln-bounds gives
$$ \frac{1}{k+1} \le \ln(k+1) - \ln k \le \frac{1}{k} . $$
Add the right inequalities for $k = 1, \dots, n$. The differences of logarithms telescope to $\ln(n+1) - \ln 1 = \ln(n+1)$, so $\ln(n+1) \le H_n$. Add the left inequalities for $k = 1, \dots, n - 1$. This gives $H_n - 1 \le \ln n$.
:::

For example, $H_{10^6}$ lies between $\ln(10^6 + 1) \approx 13.82$ and $1 + 13.82 = 14.82$; its value is about 14.39. Chapter 15 found that the coupon collector needs $n H_n$ boxes on average, so this number is $n \ln n + O(n)$. A sum like $\sum_{k=1}^n 1/k$ also appears when an algorithm does $n/k$ steps in its $k$-th round: the total is $n H_n = \Theta(n \log n)$.

## Factorials

How fast does $n!$ grow? Part 2 of @prop:growth-hierarchy places it between the exponentials and $n^n$. For algorithms, its logarithm matters more, since Section 7 shows that sorting needs about $\log_2 n!$ comparisons. An upper bound is easy: $n! \le n^n$, so $\log_2 n! \le n \log_2 n$. A lower bound of the same growth comes from the largest factors: the $\lceil n/2 \rceil$ factors $n, n-1, \dots, n - \lceil n/2 \rceil + 1$ of $n!$ are all at least $n/2$. So $n! \ge (n/2)^{n/2}$ for $n \ge 2$, and
$$ \tfrac{n}{2} \log_2 \tfrac{n}{2} \le \log_2 n! \le n \log_2 n . $$ {#eq:asy-log-factorial}
Since $\frac{n}{2} \log_2 \frac{n}{2} = \frac{n}{2} (\log_2 n - 1) \ge \frac{n}{4} \log_2 n$ for $n \ge 4$, this gives $\log_2 n! = \Theta(n \log n)$.

Calculus gives a much sharper result, Stirling's formula [@stirling1730]: $n! / \bigl( \sqrt{2 \pi n} \, (n/e)^n \bigr)$ tends to 1. So $\log_2 n! = n \log_2 n - n \log_2 e + O(\log n)$. Its proof needs calculus, and this chapter does not use it.

::: check chk:asy-growth
1. Put in order of growth: $n^2$, $\sqrt{n}$, $(1.01)^n$, $n^{100}$, $\log_2 n$, $n!$.
2. By the table, how large can $n$ be for an algorithm with $n^2$ steps to finish in one second? With $2^n$ steps?
3. Check @prop:harmonic-log for $n = 1, 2, 3$. Use $\ln 2 \approx 0.693$, $\ln 3 \approx 1.099$ and $\ln 4 \approx 1.386$.
:::
