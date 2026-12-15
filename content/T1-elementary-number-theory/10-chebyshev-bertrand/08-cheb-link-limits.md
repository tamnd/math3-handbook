---
title: "Link: the language of limits"
---

This section restates the results of the chapter as limits, for the readers of N1. The later chapters do not depend on it.

## Asymptotic statements {#sec:cheb-limits link=N1}

Two positive functions $f$ and $g$ are asymptotic, written $f(x) \sim g(x)$, when $f(x)/g(x)$ tends to 1 as $x \to \infty$, in the sense of a [[limit-of-sequence|limit]]. The prime number theorem reads $\pi(x) \sim x/\log x$. Chebyshev's bounds say less: the ratio $\pi(x)/(x/\log x)$ stays between two positive constants, but it might oscillate. In the notation of N1 and D1, $\pi(x) = O(x/\log x)$ and $x/\log x = O(\pi(x))$.

A better approximation than $x/\log x$ is the logarithmic integral of @rem:cheb-pnt, a [[riemann-integral|Riemann integral]] of Gauss's density:
$$
\operatorname{li}(x) = \int_2^x \frac{dt}{\log t} .
$$
Integration by parts gives $\operatorname{li}(x) = x/\log x + \int_2^x dt/\log^2 t - 2/\log 2$, and the last integral is small compared with $x/\log x$. So $\operatorname{li}(x) \sim x/\log x$, and the prime number theorem can be written $\pi(x) \sim \operatorname{li}(x)$. At $x = 10^9$, $x/\log x$ is about $4.8 \cdot 10^7$, while $\pi(x) = 50847534$ and $\operatorname{li}(x)$ is about $5.0849 \cdot 10^7$, within 0.004 percent.

The proof of @prop:cheb-reciprocals compares a sum with the [[harmonic-series|harmonic series]], whose partial sums grow like $\log x$. The sum $\sum 1/p$ diverges like $\log \log x$, and Mertens's theorem says that $\sum_{p \leq x} 1/p - \log \log x$ tends to the limit $M$, so it is a [[convergent-sequence|convergent sequence]] along $x = 1, 2, 3, \dots$. In the same language, Legendre's formula gives $v_p(n!) / n \to 1/(p - 1)$, and @prop:cheb-gaps gives $\limsup p_{k + 1}/p_k \leq 2$. The prime number theorem improves this to $p_{k + 1}/p_k \to 1$.
