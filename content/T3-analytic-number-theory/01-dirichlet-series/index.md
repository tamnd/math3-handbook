---
title: Arithmetic functions and Dirichlet series
---

The number 180 has 18 divisors, and its neighbor 181 has two. The number of divisors $\tau(n)$ jumps like this for ever, and no simple curve follows it. But add the values from $\tau(1)$ to $\tau(200)$ and divide by 200. You get $5.49$, and $\log 200$ is $5.30$. For the first million integers the average is $13.970$, and the logarithm is $13.816$. The dots of @fig:ands-opening are wild, and their mean is calm.

::: figure fig:ands-opening {fig=t3-ands-opening width=1}
The number of divisors $\tau(n)$ for $n \le 200$, as dots. The solid line at $n$ is the mean of the 41 values from $\tau(n - 20)$ to $\tau(n + 20)$. The dashed curve is $\log x + 2\gamma$, where $\gamma = 0.5772\ldots$ is Euler's constant.
:::

Where does the logarithm come from, and what is the difference $0.154$? For $\tau$ you can find the answer by counting points under a hyperbola. This chapter also has a method that works for many functions. We put the values of an arithmetic function into a series $\sum a_n n^{-s}$, a function of the variable $s$. A product of such functions is a sum over divisors, and a product over the primes says that every integer has one factorization. The place where the series stops to converge tells how fast the sums of its coefficients grow.

The first half of the chapter builds this dictionary, and the second half finds averages with an error term for each. The last results are the theorems of Mertens on the primes up to $x$, the best that one can prove before the prime number theorem.

## Goals

After this chapter you can:

- change a sum over integers into an integral by partial summation, and bound the error;
- find where a Dirichlet series converges, and say where it converges uniformly;
- multiply two Dirichlet series, and write the series of a multiplicative function with $\zeta(s)$;
- prove that a series with coefficients $\ge 0$ has a singularity on the real axis;
- find mean values by the hyperbola method, with an error of the size $\sqrt x$;
- prove the theorems of Mertens, with the constant $e^{-\gamma}$, and use them for the size of $\varphi(n)$;
- compute $\mu$, $\Lambda$ and $\tau$ in blocks, and the constant of Mertens to ten digits.

## Prerequisites

From T1 you need the functions of Chapter 5 with the Dirichlet convolution (@def:arf-convolution), the bounds of Chebyshev (@thm:cheb-bounds) and the count of the sums of two squares (@prop:sqs-r2). From N5 come limits of holomorphic functions (@thm:cif-weierstrass), the identity theorem (@thm:cif-identity) and the first facts on $\zeta(s)$ (@thm:gz-euler-product, @thm:gz-zeta-continuation). The letter $p$ is always a prime.
