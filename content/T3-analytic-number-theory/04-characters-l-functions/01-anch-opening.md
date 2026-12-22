---
title: Two classes modulo 4
---

Count the primes in the two classes.

| $x$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
|---|---|---|---|---|---|
| primes $4k + 1$ up to $x$ | 11 | 80 | 609 | 4 783 | 39 175 |
| primes $4k + 3$ up to $x$ | 13 | 87 | 619 | 4 808 | 39 322 |

The difference is small against the two numbers. To compare the classes, define
$$ \chi(n) = \begin{cases} 1 & \text{if } n = 4k + 1 , \\ -1 & \text{if } n = 4k + 3 , \\ 0 & \text{if } n \text{ is even.} \end{cases} $$ {#eq:anch-chi-four}
Then $\sum_{p \le x} \chi(p)$ is the first number of the table minus the second one.

## Why this function is good

The function has two properties. It has the period $4$. It is also completely multiplicative: $\chi(mn) = \chi(m) \chi(n)$ for all integers $m$ and $n$. For example, a product of two numbers $4k + 3$ has the form $4k + 1$, and $(-1)(-1) = 1$. So @thm:ands-euler-product applies, and for $s > 1$
$$ L(s) = 1 - \frac{1}{3^s} + \frac{1}{5^s} - \frac{1}{7^s} + \cdots = \prod_{p = 4k + 1} \frac{1}{1 - p^{-s}} \prod_{p = 4k + 3} \frac{1}{1 + p^{-s}} . $$ {#eq:anch-l-four}
The primes of the two classes are in the product with different signs. The logarithm turns the product into sums. For $|z| \le \frac12$ we have $|\log(1 - z) + z| \le |z|^2$, so
$$ \log L(s) = \sum_{p = 4k + 1} \frac{1}{p^s} - \sum_{p = 4k + 3} \frac{1}{p^s} + r(s) , \qquad |r(s)| \le \sum_p \frac{1}{p^2} < 1 . $$ {#eq:anch-log-l-four}

::: example ex:anch-two-classes (Both classes are infinite)
Let $s$ decrease to $1$. The series in @eq:anch-l-four has alternating signs and decreasing terms, so $\frac23 = 1 - \frac13 < L(s) < 1$ for all $s > 1$. Hence $\log L(s)$ is bounded, and the difference of the two sums in @eq:anch-log-l-four is bounded too. But the sum of the two sums is $\sum_{p > 2} p^{-s}$, and it tends to infinity, because $\sum_p \frac1p$ diverges. So both sums tend to infinity. Each class contains infinitely many primes, and $\sum \frac1p$ diverges in each class.
:::

This is Dirichlet's proof for $q = 4$. It uses only one fact about the function $L$: near $s = 1$ it is not near $0$.

## The same for another modulus

Let $q = 5$. We look for functions $\chi$ with $\chi(mn) = \chi(m) \chi(n)$ and the period $5$ that are not $0$ at $1, 2, 3, 4$. Choose $\chi(2) = z$. Then $\chi(4) = z^2$. Since $8 = 5 + 3$, $\chi(3) = z^3$, and $16 = 15 + 1$ gives $\chi(1) = z^4$. But $\chi(1) = \chi(1)^2$, so $\chi(1) = 1$ and $z^4 = 1$. There are four choices, $z = 1, i, -1, -i$:

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|
| $z = 1$ | $1$ | $1$ | $1$ | $1$ | $0$ |
| $z = i$ | $1$ | $i$ | $-i$ | $-1$ | $0$ |
| $z = -1$ | $1$ | $-1$ | $-1$ | $1$ | $0$ |
| $z = -i$ | $1$ | $-i$ | $i$ | $-1$ | $0$ |

Four classes and four functions. To pick out the class of $2$, take the mean of the four rows with the weights $1, -i, -1, i$, the conjugates of the numbers $z$. At $n = 2$ the result is $\frac14(1 + 1 + 1 + 1) = 1$. At $n = 1$ it is $\frac14(1 - i - 1 + i) = 0$, and it is $0$ at $3$, $4$ and $5$ too. So a class is a mean of multiplicative functions, and complex values are necessary for this. We ask four questions:

1. How many such functions are there modulo $q$, and is each class a mean of them?
2. The function modulo $4$ also has the period $8$. When does a function belong to $q$ and not to a smaller modulus?
3. How large are the sums of $\chi(n)$ over an interval?
4. Does $\sum \chi(n) n^{-s}$ have a continuation and a functional equation, as $\zeta(s)$ does?

::: check chk:anch-opening
1. Find all functions of this kind modulo $3$.
2. Which weights pick out the class of $4$ modulo $5$?
3. The primes $4k + 1$ up to $x$ are fewer than the primes $4k + 3$ in the whole table. Which sign does $\sum_{p \le x} \chi(p)$ have for these $x$?
:::
