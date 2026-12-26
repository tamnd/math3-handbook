---
title: Arithmetic functions
---

How many divisors has $n$, what is their sum, how many numbers up to $n$ are coprime to $n$? Each question gives a function of $n$.

::: definition def:arf-arithmetic-function (Arithmetic function)
An **arithmetic function** is a function $f$ from the positive integers to the complex numbers.
:::

::: lean def:arf-arithmetic-function
:::

Most of our functions take integer values. In this chapter $d \mid n$ under a sum or a product means that $d$ runs over the positive divisors of $n$, and $p$ always stands for a prime.

## The divisor functions

The first examples count and add the divisors of $n$. The **divisor function** $\tau(n)$ is the number of the positive divisors of $n$, and the **sum-of-divisors function** $\sigma(n)$ is their sum:
$$
\tau(n) = \sum_{d \mid n} 1, \qquad \sigma(n) = \sum_{d \mid n} d, \qquad \sigma_k(n) = \sum_{d \mid n} d^k .
$$
The third function adds the $k$-th powers, so $\tau = \sigma_0$ and $\sigma = \sigma_1$. For example the divisors of 12 are $1, 2, 3, 4, 6, 12$, so $\tau(12) = 6$, $\sigma(12) = 28$ and $\sigma_2(12) = 1 + 4 + 9 + 16 + 36 + 144 = 210$. Some books write $d(n)$ for $\tau(n)$.

By @prop:pc-divisors, the divisors of $n = p_1^{a_1} \cdots p_r^{a_r}$ are the products $p_1^{b_1} \cdots p_r^{b_r}$ with $0 \leq b_i \leq a_i$. So $\tau(n) = (a_1 + 1) \cdots (a_r + 1)$, as F1 asked you to prove in @exr:pc-divisor-count. @sec:arf-multiplicative proves this formula and the formula for $\sigma$ in a way that works for many functions at once.

## Counting prime factors

Two functions count the prime factors of $n$. Let $\omega(n)$ be the number of distinct primes that divide $n$, and $\Omega(n)$ the number of prime factors counted with their multiplicity. For $n = p_1^{a_1} \cdots p_r^{a_r}$,
$$
\omega(n) = r, \qquad \Omega(n) = a_1 + \dots + a_r .
$$
So $\omega(12) = 2$ and $\Omega(12) = 3$, since $12 = 2 \cdot 2 \cdot 3$. Always $\omega(n) \leq \Omega(n)$, with equality exactly when no square greater than 1 divides $n$. Such an $n$ is called squarefree. The numbers $1, 2, 3, 5, 6, 7, 10, 11$ are squarefree, and $4, 8, 9, 12$ are not.

## The Möbius, Liouville and von Mangoldt functions

The next three functions look strange at first. Their use becomes clear in @sec:arf-mobius and in Chapter 10.

::: definition def:arf-mobius (The Möbius function)
For a positive integer $n$ put
$$
\mu(n) = \begin{cases} 1 & \text{if } n = 1, \\ (-1)^r & \text{if } n = p_1 p_2 \cdots p_r \text{ with distinct primes } p_i, \\ 0 & \text{if } p^2 \mid n \text{ for some prime } p. \end{cases}
$$
:::

::: lean def:arf-mobius
:::

This $\mu$ is the **Möbius function**. It is 0 on the numbers that are not squarefree, and on a squarefree $n$ it is $(-1)^{\omega(n)}$. So $\mu(2) = \mu(3) = -1$, $\mu(6) = 1$, $\mu(4) = 0$ and $\mu(30) = -1$. @fig:arf-mobius in @sec:arf-mobius shows its values up to 100.

The **Liouville function** is $\lambda(n) = (-1)^{\Omega(n)}$. It agrees with $\mu$ on the squarefree numbers, but it is never 0: $\lambda(4) = 1$ and $\lambda(12) = -1$. The **von Mangoldt function** is
$$
\Lambda(n) = \begin{cases} \log p & \text{if } n = p^k \text{ for a prime } p \text{ and some } k \geq 1, \\ 0 & \text{otherwise.} \end{cases}
$$
Here $\log$ is the natural logarithm. So $\Lambda(8) = \log 2$, $\Lambda(9) = \log 3$ and $\Lambda(12) = 0$. The sum of $\Lambda(n)$ over $n \leq x$ measures the primes up to $x$, and Chapter 10 uses it to prove Chebyshev's bounds.

The table lists the functions of this section for $n \leq 12$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\tau(n)$ | 1 | 2 | 2 | 3 | 2 | 4 | 2 | 4 | 3 | 4 | 2 | 6 |
| $\sigma(n)$ | 1 | 3 | 4 | 7 | 6 | 12 | 8 | 15 | 13 | 18 | 12 | 28 |
| $\varphi(n)$ | 1 | 1 | 2 | 2 | 4 | 2 | 6 | 4 | 6 | 4 | 10 | 4 |
| $\omega(n)$ | 0 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 2 | 1 | 2 |
| $\Omega(n)$ | 0 | 1 | 1 | 2 | 1 | 2 | 1 | 3 | 2 | 2 | 1 | 3 |
| $\mu(n)$ | 1 | $-1$ | $-1$ | 0 | $-1$ | 1 | $-1$ | 0 | 0 | 1 | $-1$ | 0 |
| $\lambda(n)$ | 1 | $-1$ | $-1$ | 1 | $-1$ | 1 | $-1$ | $-1$ | 1 | 1 | $-1$ | $-1$ |
| $\Lambda(n)$ | 0 | $\log 2$ | $\log 3$ | $\log 2$ | $\log 5$ | 0 | $\log 7$ | $\log 2$ | $\log 3$ | 0 | $\log 11$ | 0 |

Three more functions are simple but useful in @sec:arf-convolution. Write $\mathbf{1}$ for the constant function $\mathbf{1}(n) = 1$, $\mathrm{id}$ for the identity $\mathrm{id}(n) = n$, and $\varepsilon$ for the function with $\varepsilon(1) = 1$ and $\varepsilon(n) = 0$ for $n > 1$.

::: example ex:arf-360 (All the functions at 360)
Take $n = 360 = 2^3 \cdot 3^2 \cdot 5$. The divisors are $2^a 3^b 5^c$ with $a \leq 3$, $b \leq 2$, $c \leq 1$, so $\tau(360) = 4 \cdot 3 \cdot 2 = 24$. Expanding the product $(1 + 2 + 4 + 8)(1 + 3 + 9)(1 + 5)$ gives each divisor once, so $\sigma(360) = 15 \cdot 13 \cdot 6 = 1170$. Further $\varphi(360) = 360 \cdot \frac12 \cdot \frac23 \cdot \frac45 = 96$, $\omega(360) = 3$, $\Omega(360) = 6$, $\mu(360) = 0$ since $4 \mid 360$, $\lambda(360) = 1$, and $\Lambda(360) = 0$ since 360 is not a prime power.
:::

To tabulate these functions up to $N$, @alg:arf-sieve in the next section avoids factoring each $n$.

::: check chk:arf-functions
1. Compute $\tau$, $\sigma$, $\mu$ and $\lambda$ at 30, 32 and 45.
2. Show that $\mu(n) = \lambda(n)$ when $n$ is squarefree, and that $\mu(n)^2 = 1$ exactly then.
3. For which $n$ is $\Lambda(n) = \log n$?
:::
