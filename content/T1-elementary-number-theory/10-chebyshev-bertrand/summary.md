---
title: Summary
---

- The prime-counting function $\pi(x)$ counts the primes up to $x$ (@def:cheb-prime-counting). Chebyshev's functions $\theta(x)$ and $\psi(x)$ weight each prime, or prime power, by $\log p$ (@def:cheb-theta-psi). Gauss and Legendre guessed that $\pi(x)$ is close to $x/\log x$.
- The exponent of a prime in $n!$ is $\sum_k \lfloor n/p^k \rfloor = (n - s_p(n))/(p - 1)$ (@def:cheb-valuation, @thm:cheb-legendre-formula). The exponent in $\binom{m + n}{m}$ is the number of carries in $m + n$ in base $p$ (@prop:cheb-kummer).
- $\binom{2n}{n}$ lies between $4^n/(2n)$ and $4^n$ (@prop:cheb-central-bounds). Its prime powers are at most $2n$, it contains each prime in $(n, 2n]$ once and no prime in $(2n/3, n]$ (@prop:cheb-central-primes).
- The product of the primes up to $n$ is less than $4^n$ (@prop:cheb-primorial). With the central coefficient this gives $\frac12 \log 2 \cdot n/\log n \leq \pi(n) < 4n/\log n$ (@thm:cheb-bounds). The prime number theorem, $\pi(x) \log x/x \to 1$, was proved in 1896 (@rem:cheb-pnt).
- For every $n \geq 1$ there is a prime in $(n, 2n]$ (@thm:cheb-bertrand), so $p_{k + 1} < 2p_k$ (@prop:cheb-gaps).
- $\sum_{p \leq x} 1/p > \log \log x - 1$, so the sum of $1/p$ diverges (@prop:cheb-reciprocals).
- A prime $q \nmid n$ that divides $\Phi_n(a)$ is $\equiv 1 \pmod n$ (@def:cheb-cyclotomic, @prop:cheb-cyclotomic-divisors), so there are infinitely many primes $\equiv 1 \pmod n$ (@thm:cheb-primes-one-mod-n). Dirichlet's theorem gives infinitely many primes in each class $a$ with $\gcd(a, n) = 1$ (@thm:cheb-dirichlet).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\pi(x)$ | the number of primes $p$ with $p$ at most $x$ | @sec:cheb-counting |
| $\theta(x)$ | Chebyshev's function, the sum of $\log p$ over the primes $p$ at most $x$ | @sec:cheb-counting |
| $\psi(x)$ | Chebyshev's function, the sum of $\Lambda(n)$ over $n$ at most $x$ | @sec:cheb-counting |
| $v_p(n)$ | the $p$-adic valuation of a nonzero integer $n$, the largest $k$ with $p^k$ dividing $n$ | @sec:cheb-legendre-formula |
| $s_p(n)$ | the sum of the digits of $n$ in base $p$ | @sec:cheb-legendre-formula |
| $n\#$ | the primorial, the product of the primes $p$ at most $n$ | @sec:cheb-bounds |
| $\Phi_n(x)$ | the $n$-th cyclotomic polynomial, the product of $x - \zeta$ over the primitive $n$-th roots of unity $\zeta$ | @sec:cheb-progressions |
| $\operatorname{li}(x)$ | the logarithmic integral, the integral of $1/\log t$ from 2 to $x$ | @sec:cheb-bounds |
