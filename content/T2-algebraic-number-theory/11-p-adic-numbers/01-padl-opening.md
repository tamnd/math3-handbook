---
title: A square root of 2
---

## One digit at a time

The congruence $x^2 \equiv 2 \pmod 7$ has the solutions $3$ and $4$. We take $3$ and look for a solution modulo $49$ of the form $3 + 7t$. Since
$$ (3 + 7t)^2 - 2 = 7 + 42t + 49t^2 \equiv 7(1 + 6t) \pmod{49} , $$
we need $1 + 6t \equiv 0 \pmod 7$. So $t = 1$, and $x = 10$. The next step works in the same way. In each step the new digit is the solution of a linear congruence with the coefficient $2 \cdot 3$, which is prime to $7$. So there is always exactly one digit:

| Modulo | Solution | In base $7$ |
| --- | --- | --- |
| $7$ | $3$ | $3$ |
| $7^2$ | $10$ | $3 + 1 \cdot 7$ |
| $7^3$ | $108$ | $3 + 1 \cdot 7 + 2 \cdot 7^2$ |
| $7^4$ | $2166$ | $3 + 1 \cdot 7 + 2 \cdot 7^2 + 6 \cdot 7^3$ |
| $7^5$ | $4567$ | $3 + 1 \cdot 7 + 2 \cdot 7^2 + 6 \cdot 7^3 + 1 \cdot 7^4$ |

Volume T1 did this for polynomials modulo prime powers (T1, @thm:zn-hensel). There every power $7^k$ had its own solution. Now we want one number that solves all the congruences.

Compare this with the decimals $1$, $1.4$, $1.41$, $1.414$ of the real number $\sqrt2$. Their squares come close to $2$, and they come close to each other. The real numbers were built so that such a sequence has a limit. The numbers $x_1 = 3$, $x_2 = 10$, $x_3 = 108, \dots$ have the same two properties, if "close" means "congruent modulo a high power of $7$". The number $x_k^2 - 2$ is divisible by $7^k$, and so is $x_{k + 1} - x_k$.

## A sum of powers of 2

Another old puzzle has the same answer. The sum $s$ of the series $1 + 2 + 4 + 8 + \cdots$ seems to be $-1$, since $s = 1 + 2s$. For real numbers this is nonsense, because the partial sums $2^n - 1$ grow without bound. But $2^n - 1$ differs from $-1$ by $2^n$. If numbers with a high power of $2$ are small, then the partial sums converge to $-1$ (N3, @ex:ms-2-adic-series).

So for each prime $p$ we want a distance in which $p^k$ is small for large $k$. N3 defined it with the [[p-adic-absolute-value|$p$-adic absolute value]]. It completed $\mathbb{Q}$ to the space $\mathbb{Q}_p$ of the [[p-adic-number|$p$-adic numbers]]. In $\mathbb{Q}_7$ the sequence $3, 10, 108, 2166, \dots$ has a limit $\xi$ with $\xi^2 = 2$.

## The questions of the chapter

1. Are there other distances of this kind on $\mathbb{Q}$ (@sec:padl-absolute-values)?
2. What do the elements of $\mathbb{Q}_p$ look like, and when does an equation have a root there (@sec:padl-field and @sec:padl-hensel)?
3. What do solutions in $\mathbb{Q}_p$ say about solutions in $\mathbb{Z}$ or $\mathbb{Q}$ (@sec:padl-series and @sec:padl-local-global)?
4. What takes the place of the primes $p$ for a number field (@sec:padl-places)?

::: check chk:padl-opening
1. Start with the other solution $4$ modulo $7$. Find the solutions modulo $49$ and $343$ that continue it.
2. Why is there no sequence of this kind for $x^2 = 2$ and the prime $5$?
3. Which rational number is the sum $1 + 3 + 9 + 27 + \cdots$ in the $3$-adic distance?
:::
