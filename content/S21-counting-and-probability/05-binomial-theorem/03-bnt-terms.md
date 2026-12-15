---
title: "One term of an expansion"
---

The expansion of $(2x - 3)^8$ has 9 terms. Often we need only one of them, such as the term with $x^5$. We do not have to write the other eight.

## The general term

::: definition def:bnt-general (The general term)
In the expansion $(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k$, the term
$$ \binom{n}{k} a^{n-k} b^k, \qquad 0 \le k \le n, $$
is the **general term**. With $k = 0, 1, 2, \dots, n$ it gives all the terms of the expansion, from left to right.
:::

To find one term, write the general term for the binomial of the question, collect the powers of $x$, and find the $k$ that gives the power you want.

::: example ex:bnt-coefficient (The coefficient of $x^5$ in $(2x - 3)^8$)
Put $a = 2x$ and $b = -3$. The general term is
$$ \binom{8}{k} (2x)^{8-k} (-3)^k = \binom{8}{k} 2^{8-k} (-3)^k x^{8-k}. $$
The power of $x$ is 5 when $8 - k = 5$, so $k = 3$. The term is $\binom{8}{3} \cdot 2^5 \cdot (-3)^3 x^5 = 56 \cdot 32 \cdot (-27) x^5 = -48\,384 x^5$. The coefficient is $-48\,384$.
:::

::: example ex:bnt-constant (The term with no $x$)
Find the term of $\left(x^2 - \frac{1}{x}\right)^9$ that does not contain $x$. Put $a = x^2$ and $b = -\frac{1}{x} = -x^{-1}$. The general term is
$$ \binom{9}{k} (x^2)^{9-k} (-x^{-1})^k = (-1)^k \binom{9}{k} x^{18 - 2k - k} = (-1)^k \binom{9}{k} x^{18 - 3k}. $$
There is no $x$ when $18 - 3k = 0$, so $k = 6$. The term is $(-1)^6 \binom{9}{6} = 84$. The same method shows that the expansion has no term with $x^1$: the equation $18 - 3k = 1$ has no whole number solution $k$.
:::

::: pitfall pit:bnt-off-by-one (The fourth term has $k = 3$)
The terms start with $k = 0$. So the first term has $k = 0$, and the fourth term has $k = 3$. For example, the fourth term of $(x + 2)^7$ is $\binom{7}{3} x^4 \cdot 2^3 = 280x^4$, not $\binom{7}{4} x^3 \cdot 2^4 = 560x^3$. Here the second answer is the fifth term.
:::

## Estimates with the first terms

When $b$ is small, the powers $b^k$ get small fast, and the first terms of the expansion give a good estimate.

::: example ex:bnt-estimate (Estimate $1.02^{10}$)
Write $1.02 = 1 + 0.02$ and use @cor:bnt-special:
$$ 1.02^{10} = 1 + \binom{10}{1} 0.02 + \binom{10}{2} 0.02^2 + \binom{10}{3} 0.02^3 + \dots = 1 + 0.2 + 0.018 + 0.00096 + \dots $$
The first four terms give $1.21896$. The next term is $\binom{10}{4} 0.02^4 = 210 \cdot 0.00000016 \approx 0.00003$, and the terms after it are smaller still. So $1.02^{10} \approx 1.2190$ to four decimal places. A calculator gives $1.218994\dots$. This is the growth of an amount at 2% interest for 10 years, from S18: it grows by about 22%, not by 20%.
:::

## Where the coefficients are largest

@fig:bnt-row-ten draws row 10 of Pascal's triangle. The coefficients rise to the middle and then fall, as a mirror image. A short computation explains this, and it also gives a fast way to write a row.

::: figure fig:bnt-row-ten {fig=s21-bnt-row-ten width=0.85}
The coefficients $\binom{10}{k}$ of $(a + b)^{10}$ as bars. They rise from 1 to $\binom{10}{5} = 252$ at the middle and fall again. The two halves are mirror images, because $\binom{10}{k} = \binom{10}{10 - k}$.
:::

::: proposition prop:bnt-rise (From one coefficient to the next)
For $0 \le k \le n - 1$,
$$ \binom{n}{k+1} = \binom{n}{k} \cdot \frac{n - k}{k + 1}. $$
So the numbers of row $n$ increase while $k < \frac{n - 1}{2}$ and decrease after. If $n$ is even, the largest number of row $n$ is $\binom{n}{n/2}$. If $n$ is odd, the two middle numbers $\binom{n}{(n-1)/2}$ and $\binom{n}{(n+1)/2}$ are equal and largest.
:::

::: proof
By the formula of Chapter 3,
$$ \binom{n}{k+1} = \frac{n!}{(k + 1)!\,(n - k - 1)!} = \frac{n!}{k!\,(n - k)!} \cdot \frac{n - k}{k + 1} = \binom{n}{k} \cdot \frac{n - k}{k + 1}, $$
since $(k + 1)! = k! \,(k + 1)$ and $(n - k)! = (n - k - 1)! \,(n - k)$. The factor $\frac{n - k}{k + 1}$ is greater than 1 when $n - k > k + 1$, that is when $k < \frac{n - 1}{2}$. It is equal to 1 when $k = \frac{n - 1}{2}$, which happens only for an odd $n$, and it is less than 1 when $k > \frac{n - 1}{2}$.
:::

With the proposition we can write row 10 from the left with one multiplication and one division at each step:
$$ 1, \quad 1 \cdot \tfrac{10}{1} = 10, \quad 10 \cdot \tfrac{9}{2} = 45, \quad 45 \cdot \tfrac{8}{3} = 120, \quad 120 \cdot \tfrac{7}{4} = 210, \quad 210 \cdot \tfrac{6}{5} = 252, $$
and the rest by symmetry.

::: check chk:bnt-terms
1. Find the coefficient of $x^3$ in $(x + 3)^6$ and the coefficient of $x^2$ in $(1 - 2x)^7$.
2. Find the fifth term of $(a - b)^9$.
3. Find the term with no $x$ in $\left(x + \frac{2}{x}\right)^6$.
4. Estimate $1.01^{6}$ to four decimal places with the first three terms.
5. Write row 8 of Pascal's triangle with @prop:bnt-rise, starting from 1.
:::
