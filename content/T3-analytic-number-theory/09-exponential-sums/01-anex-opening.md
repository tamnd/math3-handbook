---
title: How much do the terms cancel?
---

An **exponential sum** is a sum of the form
$$ S = \sum_{n \in I} a_n \, e(f(n)) $$ {#eq:anex-sum}
over the integers of an interval $I$, with complex coefficients $a_n$ and a real function $f$, its *phase*. Often all $a_n$ are 1. Then each term is a number of absolute value 1, and $|S|$ is at most the number of terms. This is the *trivial bound*.

## Three sizes

The table continues the three walks of @fig:anex-opening for $\alpha = \frac{\sqrt 5 - 1}{2}$. The last column has the primes $p \le N$ with the weights $\log p$. Its trivial bound is about $N$, by the prime number theorem.

| $N$ | $\sqrt N$ | $\big\lvert \sum_{n \le N} e(n\alpha) \big\rvert$ | $\big\lvert \sum_{n \le N} e(n^2\alpha) \big\rvert$ | $\big\lvert \sum_{p \le N} \log p \; e(p\alpha) \big\rvert$ |
| --- | --- | --- | --- | --- |
| $10^3$ | 31.6 | 0.11 | 32.83 | 64.4 |
| $10^4$ | 100.0 | 0.94 | 45.97 | 167.2 |
| $10^5$ | 316.2 | 1.02 | 62.19 | 882.4 |

The first sum stays bounded. For the second the quotient by $\sqrt N$ is 1.038, 0.460 and 0.197. The third is larger, but it is still small beside $N$. Now replace $\alpha$ by $\frac13$. The squares are 0 or 1 modulo 3, so the terms $e(\frac{n^2}{3})$ take only the values $1$ and $e(\frac13)$. One block of three terms gives $1 + 2e(\frac13) = i\sqrt3$. All blocks point in the same direction, and for $N = 10^4$ the sum has the size $5774 = 0.577 N$.

So a sum of $N$ numbers of absolute value 1 can have the size $N$, or $\sqrt N$, or 1. The arithmetic of $\alpha$ makes the difference. This is the theme of the chapter: a sum is large only if there is a reason, and the reason is a fraction with a small denominator.

## The usual size is the square root

For almost every $\alpha$ the sum of $e(n^2\alpha)$ is about as large as a sum with random directions. The mean over $\alpha$ shows this.

::: proposition prop:anex-mean-square (Mean square)
Let $m_1, \dots, m_N$ be different integers and $a_1, \dots, a_N$ complex numbers. Then
$$ \int_0^1 \Big| \sum_{n = 1}^N a_n \, e(m_n \alpha) \Big|^2 d\alpha = \sum_{n = 1}^N |a_n|^2 . $$ {#eq:anex-mean-square}
:::

::: proof
The square is $\sum_{n, k} a_n \overline{a_k} \, e\big( (m_n - m_k) \alpha \big)$. The integral of $e(m\alpha)$ over $[0, 1]$ is 1 for $m = 0$ and 0 for every other integer $m$. Only the terms with $n = k$ stay.
:::

With $m_n = n^2$ and $a_n = 1$ the mean of $|S|^2$ is $N$. For the primes with weights $\log p$ it is $\sum_{p \le N} \log^2 p$, which is about $N \log N$. So we cannot hope for a bound below $\sqrt N$ that holds for all $\alpha$. In most problems a bound near $\sqrt N$ is only a conjecture.

## A small saving is enough

A bound such as $|S| \le N^{0.99}$ looks weak beside $\sqrt N$. It already proves theorems, because in many problems the sum is an error and the main term has the size $N$. Here are three examples from this chapter.

- The numbers $x_1, x_2, \dots$ are spread evenly modulo 1 if $\frac1N \sum_{n \le N} e(h x_n) \to 0$ for each integer $h \neq 0$ (@lem:anex-weyl-criterion). Any bound $o(N)$ is enough.
- By @thm:ands-divisor the error in the sum of $\tau(n)$ for $n \le x$ is $O(\sqrt x)$. It is a sum of about $\sqrt x$ terms $\{\frac xn\} - \frac12$. Any saving over the trivial bound gives an exponent below $\frac12$, and we reach $\frac13$.
- On the line $\sigma = \frac12$ we write $\zeta(s)$ as a sum of $n^{-1/2 - it}$ for $n \le t$. Here $n^{-it} = e\big( {-\frac{t}{2\pi}} \log n \big)$. The trivial bound gives $O(t^{1/2})$, the bound of @thm:anzf-convexity gives about $t^{1/4}$, and we reach $t^{1/6} \log t$.

There are two kinds of tools. If $f$ is smooth and changes slowly, we can compare neighboring terms (Sections 9.2 to 9.5). If the sum runs over primes, or over the units modulo $p$, there is no smooth phase. Then we need an algebraic identity first (Sections 9.6 to 9.8).

::: check chk:anex-opening
1. Find $\sum_{n \le N} e(\frac n4)$ for $N = 100$ and for $N = 102$.
2. Give a sequence $x_n$ for which $|\sum_{n \le N} e(x_n)| = N$ for all $N$.
3. The mean of $|S|^2$ over $\alpha$ is $N$. Can $|S(\alpha)| \le 1$ hold for all $\alpha$ in $[0, 1]$ and $N \ge 2$?
:::
