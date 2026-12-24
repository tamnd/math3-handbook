---
title: Summary
---

- A multiplicative function is fixed by its values at the prime powers. If $f$ is multiplicative, so is $\sum_{d \mid n} f(d)$ (@thm:arf-multiplicative-sum), which gives the formulas for $\tau$ and $\sigma$ (@prop:arf-tau-sigma-formulas).
- The even perfect numbers are exactly $2^{p-1}(2^p - 1)$ with $2^p - 1$ a Mersenne prime (@thm:arf-euclid-euler), and $2^p - 1$ can be prime only for prime $p$ (@prop:arf-mersenne-prime-exponent). No odd perfect number is known.
- Under the Dirichlet convolution $f * g$, a function has an inverse exactly when $f(1) \neq 0$ (@thm:arf-convolution-group), and the multiplicative functions form a subgroup (@prop:arf-convolution-multiplicative).
- The inverse of $\mathbf{1}$ is $\mu$. So $g = f * \mathbf{1}$ exactly when $f = g * \mu$ (@thm:arf-mobius-inversion). Examples are $\varphi = \mu * \mathrm{id}$ (@prop:arf-phi-mobius) and the count of primitive necklaces and irreducible polynomials (@prop:arf-irreducible-count).
- $\sum_{n \leq x} \tau(n)$ is $x \log x$ with an error at most $x$ (@thm:arf-divisor-sum), and the hyperbola method improves the error to $O(\sqrt{x})$ (@prop:arf-hyperbola). $\sum_{n \leq x} \varphi(n)$ is $3x^2/\pi^2$ with an error at most $x(2 + \log x)$ (@prop:arf-phi-sum), so two integers are coprime with probability close to $6/\pi^2$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\tau(n)$ | the number of the positive divisors of $n$ | @sec:arf-functions |
| $\sigma(n)$ | the sum of the positive divisors of $n$ | @sec:arf-functions |
| $\sigma_k(n)$ | the sum of the $k$-th powers of the positive divisors of $n$ | @sec:arf-functions |
| $\omega(n)$ | the number of the distinct prime factors of $n$ | @sec:arf-functions |
| $\Omega(n)$ | the number of the prime factors of $n$, counted with their multiplicity | @sec:arf-functions |
| $\mu(n)$ | the Möbius function, 0 when a square greater than 1 divides $n$ and $(-1)^k$ when $n$ is a product of $k$ distinct primes | @sec:arf-functions |
| $\lambda(n)$ | the Liouville function $(-1)^{\Omega(n)}$ | @sec:arf-functions |
| $\Lambda(n)$ | the von Mangoldt function, $\log p$ when $n$ is a power of a prime $p$ and 0 otherwise | @sec:arf-functions |
| $f * g$ | the Dirichlet convolution of two arithmetic functions, the sum of $f(d) g(n/d)$ over the divisors $d$ of $n$ | @sec:arf-convolution |
