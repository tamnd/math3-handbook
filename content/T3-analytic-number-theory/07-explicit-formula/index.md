---
title: The explicit formula
---

The prime number theorem says that $\frac{\psi(x)}{x} \to 1$. In @fig:anxf-opening we look at the difference $\psi(x) - x$ for $x \le 100$. It jumps up at each prime power and falls with the slope $-1$ between them. It looks like noise.

::: figure fig:anxf-opening {fig=t3-anxf-opening width=0.95}
The difference $\psi(x) - x$ for $2 \le x \le 100$ (thin black line with jumps). The orange dashed curve is made from the first 10 pairs of zeros of $\zeta(s)$, and the blue solid curve from the first 50 pairs. No prime was used for the two curves.
:::

The two smooth curves in the figure follow the noise closely. They come from a list of numbers that does not mention primes: the heights $14.1347$, $21.0220$, $25.0109, \dots$ of the zeros of $\zeta(s)$ in the critical strip. Each pair of zeros gives one wave, and the curves are sums of 10 and of 50 waves. How can the zeros of a function know the primes?

Riemann wrote the answer down in 1859 as a formula, and von Mangoldt proved it in 1895. In this chapter we prove it, with an error term for a sum over finitely many zeros. Then questions about primes become questions about the place of the zeros. A region without zeros gives an error term in the prime number theorem, and the Riemann hypothesis is the same as the best error that this method can give.

## Goals

After this chapter you can:

- write a sum of coefficients as an integral of its Dirichlet series, with an error;
- count the zeros of $\zeta(s)$ and of $L(s, \chi)$ up to a height;
- prove the explicit formula, with a sum over all zeros or over the zeros up to a height $T$;
- smooth the formula so that its sum converges absolutely;
- turn a zero-free region into an error term for $\psi(x)$ and $\pi(x)$;
- write $\psi(x, \chi)$ with the zeros of $L(s, \chi)$, with constants that do not depend on the modulus;
- say what the Riemann hypothesis means for the primes, and prove that no better exponent is possible;
- compute $\psi(x)$ from zeros, and say which part of the result is proved.

## Prerequisites

Chapter 2 gives the product over the zeros and the formula for $\frac{\zeta'}{\zeta}$ (@cor:anzf-log-derivative), the functional equation and Stirling's formula (@thm:anzf-stirling). Chapter 4 gives the same facts for $L(s, \chi)$. Chapter 6 gives the zero-free region (@thm:anzr-zeta). From N5 we use the residue theorem (@thm:res-residue-theorem), the argument principle (@thm:argp-argument-principle) and Jensen's formula (@thm:ent-jensen).

A nontrivial zero is written $\rho = \beta_\rho + i\gamma_\rho$, and $\gamma_\rho$ is its *height*. Without an index $\gamma$ is Euler's constant. A sum over $\rho$ runs over the nontrivial zeros, each one repeated as often as its order says. A *pair* of zeros is $\rho$ and $\bar\rho$.
