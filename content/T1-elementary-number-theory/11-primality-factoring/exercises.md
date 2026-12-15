---
title: Exercises
---

::: exercise exr:prt-fermat-91 {level=1}
Run the Fermat test on $n = 91$ with the bases 2 and 3, computing modulo 7 and 13. Which base proves that 91 is composite? Is 91 a pseudoprime to the other base?
:::

::: exercise exr:prt-fermat-6077 {level=1}
Factor $6077$ by Fermat's method. List the values of $x$ that @alg:prt-fermat-factor tries.
:::

::: exercise exr:prt-561-direct {level=1}
Without Korselt's criterion, show that $a^{560} \equiv 1 \pmod{561}$ for every $a$ coprime to 561, by working modulo 3, 11 and 17.
:::

::: exercise exr:prt-carmichael-small {level=2}
Show that $1105$ and $1729$ are Carmichael numbers. For 1729, find the least base $a \geq 2$ for which the Miller-Rabin test exposes it.
:::

::: exercise exr:prt-carmichael-shape {level=2}
Use @thm:prt-korselt to show that a Carmichael number is odd and has at least three prime factors. For the second part, suppose that $n = pq$ with $p < q$, and look at $n - 1$ modulo $q - 1$.
:::

::: exercise exr:prt-chain-2047 {level=2}
Compute the chain of @alg:prt-miller-rabin for $n = 2047$ and $a = 3$. Is 2047 a pseudoprime to the base 3? A strong one?
:::

::: exercise exr:prt-pepin-small {level=2}
Prove by hand that $F_3 = 257$ is prime with @prop:prt-pepin, listing $3^{2^k} \bmod 257$ for $k = 0, \dots, 7$. Then do the same for $F_4 = 65537$ with a computer.
:::

::: exercise exr:prt-chain-prime {level=2}
Let $n$ be an odd prime, $n - 1 = 2^s d$ with $d$ odd, and $1 \leq a \leq n - 1$. Show that $a^d \equiv 1$, or that $a^{2^r d} \equiv -1$ for some $r < s$. Deduce that a prime is never a strong pseudoprime.
:::

::: exercise exr:prt-chernick {level=3}
Let $k \geq 1$ be such that $6k + 1$, $12k + 1$ and $18k + 1$ are all prime. Show that their product is a Carmichael number. Find the first two such $k$.
:::

::: exercise exr:prt-ll-converse {level=3}
Prove the other half of @thm:prt-lucas-lehmer: if $M = M_p$ is prime, then $M \mid s_{p-2}$. Use the ring $X$ of its proof with $q = M$, and show in turn that $\left(\frac{3}{M}\right) = -1$, that $(a + b\sqrt 3)^M = a - b\sqrt 3$ in $X$, that $\omega = (1 + \sqrt 3)^2/2$, and that $\omega^{(M+1)/2} = -1$.
:::

::: exercise exr:prt-order-factor {level=3}
Let $n = pq$ with odd primes $p \neq q$, and let $k$ be a multiple of $\lambda_C(n)$, such as $ed - 1$ for an RSA key. Write $k = 2^s t$ with $t$ odd. Show that for a unit $a$ the chain $a^t, a^{2t}, \dots, a^{2^s t}$ ends in 1. Show also that for at least half of the units the term before the first 1 is a square root of 1 other than $\pm 1$. Conclude that the secret $d$ reveals the factors of $n$, and try it for the key of @ex:pc-rsa-small.
:::

::: exercise exr:prt-miller-source {level=4 source=miller1976}
Read Miller's paper. Which test does it give, and how does the generalized Riemann hypothesis bound the least base that exposes a composite number?
:::

::: exercise exr:prt-rabin-source {level=4 source=rabin1980}
Read Rabin's paper. How does he bound the share of liars, and what does he say about the use of random choices in algorithms?
:::

::: exercise exr:prt-aks-source {level=4 source=agrawal2004}
Read the paper of Agrawal, Kayal and Saxena. State the identity that their test checks, and explain why it holds for prime $n$ and fails for composite $n$.
:::

::: exercise exr:prt-carmichael-source {level=4 source=alford1994}
Read the paper of Alford, Granville and Pomerance. How do they build many Carmichael numbers from primes $p$ with $p - 1$ dividing a fixed number $L$?
:::

::: exercise exr:prt-rsa250-source {level=4 source=boudot2020}
Read the report on RSA-240 and RSA-250. Which steps of the number field sieve took the most time, and how much computer time did each factorization need?
:::

::: exercise exr:prt-compute-test {level=2 compute=true}
With the Go package `primality`, test the numbers $10^{100} + 1, \dots, 10^{100} + 1000$ with `ProbablyPrime` and compare the results with `big.ProbablyPrime` of the standard library. How many primes are there, and how many did the prime number theorem predict?
:::

::: exercise exr:prt-compute-rho {level=2 compute=true}
Factor $2^{59} - 1$ with `Rho` of the package `factor`. Then rewrite `Rho` with `math/big` and factor $2^{67} - 1$. How many steps does each factorization take, and how does this compare with the square root of the smaller factor?
:::
