---
title: Exercises
---

::: exercise exr:ord-by-hand {level=1}
Find the orders of 2, 3 and 5 modulo 17, and the orders of 3 and 7 modulo 20. Use @prop:ord-divides to compute only the powers whose exponents divide $\varphi(n)$.
:::

::: exercise exr:ord-find-roots {level=1}
Find all primitive roots modulo 13, modulo 17 and modulo 25. For each modulus, check that their number is $\varphi(\varphi(n))$.
:::

::: exercise exr:ord-small-periods {level=1}
Find the decimal periods of $1/7$, $1/13$ and $1/17$. Write the decimals of $2/7, 3/7, \dots, 6/7$, and explain why they use the same six digits in the same cyclic order.
:::

::: exercise exr:ord-index-solve {level=1}
Use the indices to the base 2 modulo 13 in @fig:ord-index-table to solve $x^2 \equiv 10 \pmod{13}$ and $5^x \equiv 8 \pmod{13}$.
:::

::: exercise exr:ord-product-roots {level=2}
Let $p > 3$ be a prime. Show that the product of all primitive roots modulo $p$ among $1, \dots, p - 1$ is $\equiv 1 \pmod p$. What happens for $p = 3$?
:::

::: exercise exr:ord-inverse-order {level=2}
Let $n \geq 3$ and $\gcd(a, n) = 1$. Show that $\operatorname{ord}_n(n - 1) = 2$ and $\operatorname{ord}_n(a^{-1}) = \operatorname{ord}_n(a)$. If $\operatorname{ord}_n(a)$ is odd, what is $\operatorname{ord}_n(-a)$?
:::

::: exercise exr:ord-fifth-powers {level=2}
Use @thm:ord-power-residue to show that $x^5 \equiv 3 \pmod{11}$ has no solution, and that $x^3 \equiv 3 \pmod{11}$ has exactly one. Find it. How many classes modulo 11 are fifth powers of units?
:::

::: exercise exr:ord-fermat-primes {level=2}
Let $p = 2^{2^m} + 1$ be a prime, with $m \geq 1$. Show that a unit modulo $p$ is a primitive root if and only if it is not a square modulo $p$, and find the number of primitive roots. Check that 3 is a primitive root modulo 17. (Chapter 4 shows that 3 is one modulo every such prime.)
:::

::: exercise exr:ord-order-crt {level=2}
Let $\gcd(m, n) = 1$ and $\gcd(a, mn) = 1$. Show that $\operatorname{ord}_{mn}(a) = \operatorname{lcm}(\operatorname{ord}_m(a), \operatorname{ord}_n(a))$. Find $\operatorname{ord}_{91}(2)$ and $\operatorname{ord}_{143}(3)$.
:::

::: exercise exr:ord-safe-prime {level=3}
Let $p$ and $q = 2p + 1$ be odd primes. Show that each $a$ with $1 < a < q - 1$ has order $p$ or $2p$ modulo $q$, and that exactly one of $a$ and $-a$ is a primitive root modulo $q$. Check this for $q = 23$ and $a = 5$.
:::

::: exercise exr:ord-power-sums {level=3}
Let $p$ be a prime and $k \geq 1$. Show that
$$
1^k + 2^k + \dots + (p - 1)^k \equiv \begin{cases} -1 \pmod p & \text{if } (p - 1) \mid k, \\ 0 \pmod p & \text{otherwise.} \end{cases}
$$
:::

::: exercise exr:ord-universal-exponent {level=3}
1. Show that $\lambda_C(n) \mid \varphi(n)$ for every $n \geq 2$, and that $\lambda_C(n)$ is even for $n \geq 3$.
2. Show that $\lambda_C(n) = 2$ exactly when $n$ is 3, 4, 6, 8, 12 or 24. So, for $n \geq 2$, $a^2 \equiv 1 \pmod n$ for every unit $a$ exactly when $n \mid 24$.
:::

::: exercise exr:ord-midy {level=3}
1. Let $\gcd(n, 10) = 1$ and $\gcd(a, n) = 1$. Show that the decimal period of $a/n$ is $\operatorname{ord}_n(10)$. Find the periods of $1/49$ and $1/77$.
2. Let $p$ be a prime whose decimal period $2k$ is even. Show that $10^k \equiv -1 \pmod p$. Deduce that the two halves of the block of $1/p$ add up to $10^k - 1$, as $142 + 857 = 999$ for $p = 7$.
:::

::: exercise exr:ord-hooley {level=4 source=hooley1967}
Hooley proved that, under the generalized Riemann hypothesis, the number of primes $p \leq x$ with 2 as a primitive root is about $A \cdot x/\log x$, with $A = \prod_q \bigl(1 - \frac{1}{q(q - 1)}\bigr)$ over all primes $q$. Compute $A$ from the primes below 1000, and compare with the proportion 37.6% of primes below $10^5$ that have 2 as a primitive root. Explain the factor for $q$: 2 fails to be a primitive root modulo $p$ for the reason $q$ when $q \mid p - 1$ and 2 is a $q$-th power residue.
:::

::: exercise exr:ord-heath-brown {level=4 source=heathbrown1986}
Heath-Brown proved that at most two primes fail Artin's conjecture.

1. Deduce that at least one of 2, 3 and 5 is a primitive root modulo infinitely many primes.
2. Let $p$ be an odd prime and $a$, $b$ units modulo $p$ that are not squares. Show with indices that $ab$ is a square. So at most two of $a$, $b$ and $ab$ are primitive roots modulo $p$.
:::

::: exercise exr:ord-diffie-hellman-paper {level=4 source=diffie1976}
Diffie and Hellman proposed their exchange in 1976. Explain why a listener who can compute indices modulo $p$ can find the key. Nobody knows whether a listener who can find $g^{ab}$ from $p$, $g$, $g^a$ and $g^b$ can also compute indices. Then do the exchange with $p = 101$ and $g = 2$, with the secrets $a = 37$ and $b = 58$.
:::

::: exercise exr:ord-least-roots-compute {level=2 compute=true}
With the function `PrimitiveRoot` of `modarith`, compute the least primitive root of each prime below $10^5$. Which prime has the largest one? For which fraction of the primes is it 2, and how does that compare with the constant $0.3739558$ of @sec:ord-decimals? Then compute the fraction of primes below $10^5$ for which 10 is a primitive root.
:::
