---
title: Proving primality with curves
---

A probable prime test such as Miller-Rabin says that $N$ is prime with high confidence, but it gives no proof. Pocklington's test (@thm:prt-pocklington) gives a proof when $N - 1$ has a large factored part: it needs $N - 1 = FR$ with $F \geq \sqrt{N}$ and the primes of $F$ known. For most large $N$, nobody can factor $N - 1$ that far. The group $(\mathbb{Z}/N\mathbb{Z})^\times$ has the one order $N - 1$, and curves again offer many orders.

## The criterion

The curve analogue replaces $N - 1$ by a multiple $m$ of the order of a point. It uses the arithmetic modulo $N$ of @sec:eccr-ecm.

::: theorem thm:eccr-ecpp (Goldwasser-Kilian criterion)
Let $N > 1$ with $\gcd(N, 6) = 1$. Let $E : y^2 = x^3 + ax + b$ with $\gcd(4a^3 + 27b^2, N) = 1$, and let $P$ be a point of $E$ modulo $N$. Let $m \geq 1$, and let $q$ be a prime factor of $m$ with $q > (N^{1/4} + 1)^2$. Suppose that the computation of $P' = (m/q)P$ modulo $N$ gives an affine point, that the computation of $qP'$ gives $O$, and that every inverse in both exists. Then $N$ is prime.
:::

::: proof
Suppose $N$ is composite, and let $p$ be its least prime factor, so $p \leq \sqrt{N}$. Then $p > 3$ and $p \nmid 4a^3 + 27b^2$, so $E$ modulo $p$ is an elliptic curve. Every inverse exists, so by @sec:eccr-ecm the computations reduce modulo $p$ to the group law of $E(\mathbb{F}_p)$.

The point $P'$ is affine, so $P' \bmod p \neq O$, while $q(P' \bmod p) = O$. As $q$ is prime, $P' \bmod p$ has order $q$, and $q \leq \#E(\mathbb{F}_p)$. Hasse's bound (@thm:ecff-hasse) gives $\#E(\mathbb{F}_p) \leq p + 1 + 2\sqrt{p} = (\sqrt{p} + 1)^2$. With $\sqrt{p} \leq N^{1/4}$ this gives $q \leq (N^{1/4} + 1)^2$, a contradiction.
:::

The theorem has the shape of Pocklington's test. The prime $q$ plays the part of the factored part $F$, and the bound $(N^{1/4} + 1)^2$, about $\sqrt{N}$, is the same size. But $q$ must itself be proved prime. It is smaller than $N$, so the proof can recurse.

## Certificates

Goldwasser and Kilian turned the theorem into an algorithm [@goldwasser1999]. Start with a probable prime $N$.

1. Choose a random curve and count $\#E(\mathbb{F}_N)$ by Schoof's algorithm, which runs in time polynomial in $\log N$.
2. Repeat until $\#E(\mathbb{F}_N) = kq$ with $k$ small and $q$ a probable prime above $(N^{1/4} + 1)^2$.
3. Find a point $P$ with $kP \neq O$; then $q(kP) = O$. If a computation fails, $N$ is composite.
4. Prove $q$ prime in the same way.

Each step roughly divides the number by $k$, so the chain has about $\log N$ links. It ends at a prime small enough for trial division. The list of the links, with the curves and the points, is an **elliptic curve primality proving** certificate. Anyone can check it with a few multiples per link, much faster than it was found.

::: example ex:eccr-ecpp-chain (A chain from $10^9 + 7$)
Let $N = 1000000007$, the curve $y^2 = x^3 + 3x + 1$ and $P = (0, 1)$. A search with baby steps and giant steps in the Hasse interval (@alg:ecff-order) gives $m = 1000037829$ with $mP = O$. Here $m = 21 \cdot 47620849$, and $q = 47620849$ is above $(N^{1/4} + 1)^2 \approx 31979$. The point $21P$ is affine, and $q \cdot 21P = O$. So $N$ is prime once $q$ is.

The chain continues with the curves $y^2 = x^3 + ax + 1$ and $P = (0, 1)$ for other values of $a$, down to 37 (@fig:eccr-ecpp).
:::

::: figure fig:eccr-ecpp {fig=t4-eccr-ecpp width=0.95}
A certificate for $10^9 + 7$ by @thm:eccr-ecpp. Each arrow from $N$ to $q$ carries the curve $y^2 = x^3 + ax + 1$ with $P = (0, 1)$, given by $a$, and the factor $k = m/q$. The seven primes are $1000000007$, $47620849$, $2380373$, $1189703$, $10631$, $197$ and $37$, and the last is prime by trial division.
:::

Goldwasser and Kilian proved that their method runs in expected polynomial time for all but a vanishing fraction of primes. The costly step is the count of points. Atkin and Morain avoid it [@atkin1993]. They write $4N = t^2 + |D|s^2$ for a small discriminant $D < 0$, and then build a curve with exactly $N + 1 - t$ points over $\mathbb{F}_N$. The curve has complex multiplication by an order of discriminant $D$, and its construction uses the class polynomials of Chapter 10.

::: check chk:eccr-ecpp
1. Check the bound of @thm:eccr-ecpp for the last link of @fig:eccr-ecpp, from 197 to 37.
2. Why must $q$ be prime in @thm:eccr-ecpp? Give the step of the proof that fails otherwise.
3. In @ex:eccr-ecpp-chain, $m$ was found with $N$ assumed prime. Why does that not weaken the proof?
:::
