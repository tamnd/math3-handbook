---
title: Arithmetic functions
---

How many divisors does a number have? The prime 97 has two, 96 has twelve, and 60 has twelve as well. @fig:arf-opening shows the count $\tau(n)$ for $n \leq 100$. The bars jump with no visible rule. Yet the count is easy to compute from the factorization of $n$, and its average over $n \leq x$ grows like $\log x$.

::: figure fig:arf-opening {fig=t1-arf-opening width=0.9}
The number of divisors $\tau(n)$ for $n \leq 100$. The primes have $\tau(n) = 2$. The orange bars are the records, the $n$ with more divisors than every smaller number: $1, 2, 4, 6, 12, 24, 36, 48, 60$.
:::

Functions such as $\tau(n)$, the sum of the divisors $\sigma(n)$ and Euler's $\varphi(n)$ are arithmetic functions. Most of the useful ones are multiplicative: the values at prime powers fix them. This chapter studies these functions with one tool, the Dirichlet convolution. It turns sums over divisors into a product of functions, and its inverse is the Möbius function $\mu$. With it we prove the formula of Euclid and Euler for the even perfect numbers, count the irreducible polynomials of each degree modulo $p$, and estimate the sums of $\tau(n)$ and of $\varphi(n)$ for $n \leq x$.

## Goals

After this chapter you can:

- compute $\tau$, $\sigma$, $\varphi$, $\mu$, $\omega$, $\Omega$, $\lambda$ and $\Lambda$ from the factorization of $n$;
- tell whether a function is multiplicative or completely multiplicative, and use the values at prime powers;
- prove that the even perfect numbers are exactly the numbers $2^{p-1}(2^p - 1)$ with $2^p - 1$ prime;
- compute Dirichlet products and inverses, and invert a sum over divisors with the Möbius function;
- count the necklaces with no rotational symmetry, and the irreducible polynomials of degree $n$ modulo $p$;
- bound the sums of $\tau(n)$ and of $\varphi(n)$ for $n \leq x$ with explicit constants, and explain why two random integers are coprime with probability $6/\pi^2$.

## Prerequisites

From F1 you need [[divides|divisibility]], [[prime|primes]], the [[fundamental-theorem-of-arithmetic|fundamental theorem of arithmetic]] with the divisors of @prop:pc-divisors, [[coprime|coprime]] numbers and [[euler-phi|Euler's phi function]] with @prop:pc-phi-multiplicative. From Chapter 2 you need the sum $\sum_{d \mid n} \varphi(d) = n$ (@thm:ord-sum-phi). @sec:arf-averages uses the integral of $1/t$, the series $\sum 1/n^2 = \pi^2/6$, and products of absolutely convergent series. These are school and N1 facts; we state each one where we use it.
