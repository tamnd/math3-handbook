---
title: The prime number theorem
---

There are 46 primes up to 200. The staircase in @fig:anpt-opening climbs one step at each of them. Near the steps you see no rule: 113 is followed by a gap of 14, and then come 127 and 131. But step back, and the staircase looks like a smooth curve that bends a little. The dashed curve has the slope $\frac{1}{\log x}$ at each point $x$. It ends at $49.1$, only three steps too high. For the first million the curve is wrong by 129, and the number of primes is 78 498.

::: figure fig:anpt-opening {fig=t3-anpt-opening width=0.95}
The number $\pi(x)$ of primes up to $x$, for $x \le 200$, as a staircase. The dashed curve is $\operatorname{li}(x) = \int_2^x \frac{dt}{\log t}$, and the dotted curve is $\frac{x}{\log x}$.
:::

The prime number theorem says that $\pi(x) \sim \frac{x}{\log x}$. In words, near a large number $x$ about one number in $\log x$ is a prime. T1 and N5 state it, and this chapter proves it. The proof has three parts, and each one has its own character. The function $-\frac{\zeta'(s)}{\zeta(s)}$ has the prime powers as its coefficients. The zeta function has no zero on the line $\sigma = 1$, so $-\frac{\zeta'(s)}{\zeta(s)}$ has only the pole at $s = 1$ there. A contour integral then moves this knowledge from the function back to the sums of the coefficients.

The third part is a general theorem on sequences $a_n \ge 0$. We use it again for the sum of the Möbius function and for a problem on products. The chapter also shows the formula of Selberg, from which one can prove the theorem without complex numbers. At the end you count the primes up to $10^{10}$ in a second, without a list of them.

## Goals

After this chapter you can:

- pass between the statements on $\pi(x)$, $\theta(x)$, $\psi(x)$ and the $n$th prime, also with an error term;
- expand $\operatorname{li}(x)$ in powers of $\frac{1}{\log x}$ and say where to stop;
- explain why a zero of $\zeta(s)$ on the line $\sigma = 1$ and the prime number theorem exclude each other;
- prove Newman's theorem and deduce the prime number theorem from it;
- use the theorem of Wiener and Ikehara, and give an example that shows why it needs $a_n \ge 0$;
- prove that the sum of $\mu(n)$ up to $x$ is $o(x)$, and find $\sum \frac{\mu(n)}{n}$;
- prove Selberg's formula, and say how the elementary proof uses it;
- compute $\pi(x)$ in about $x^{3/4}$ steps.

## Prerequisites

From Chapter 1 you need partial summation (@thm:ands-partial-summation), the integral formula (@prop:ands-integral-formula), the series of $\mu$ and $\Lambda$ (@prop:ands-first-series), the hyperbola method and the theorems of Mertens. T1 gives the functions $\theta$ and $\psi$ (@def:cheb-theta-psi) and the bounds of Chebyshev (@thm:cheb-bounds). N5 gives the residue theorem (@thm:res-residue-theorem), the continuation of $\zeta(s)$ to $\sigma > 0$ (@thm:gz-zeta-continuation) and the theorem that $\zeta(1 + it) \ne 0$ (@thm:gz-no-zeros-line). The letter $p$ is always a prime.
