---
title: "Link: prime numbers"
---

This section compares the proofs of this chapter with the methods of T3 for the prime numbers.

## The prime number theorem by contour integrals {#sec:taub-link-contour link=T3}

T3 proves the prime number theorem with the Tauberian theorem of Newman (@thm:anpt-newman) [@newman1980]. It is about a bounded function $f$ on $[0, \infty)$ that is Riemann integrable on each bounded interval. If its Laplace transform $\int_0^\infty f(t) e^{-zt} \, dt$ extends to a holomorphic function near each point of the line $\operatorname{Re} z = 0$, then $\int_0^\infty f(t) \, dt$ converges. The proof is a contour integral. For $a_n \ge 0$ this gives the mean value of $a_n$ (@thm:anpt-tauberian).

The hypotheses are different in two points.

| | T3, by Newman's method | this chapter |
| --- | --- | --- |
| size of $\sum_{n \le x} a_n$ | the bound $O(x)$ is a hypothesis | it follows from the other hypotheses |
| on the line $\operatorname{Re} s = 1$ | $F(s) - \frac{c}{s - 1}$ is holomorphic near the line | $F(s) - \frac{c}{s - 1}$ is continuous up to the line |

T3 states the theorem in the second form as a fact (@thm:anpt-wiener-ikehara). It proves the case in which $F(s) - \frac{c}{s - 1}$ and its derivative are continuous up to the line (@prop:anpt-ikehara-smooth). Our @cor:taub-ikehara-dirichlet is a full proof of the fact.

For primes both methods work, because $\zeta$ is holomorphic near the line and @lem:taub-chebyshev has the bound. The condition on the zeros cannot be avoided. If $\psi(x) \sim x$, then $\zeta(1 + i\tau) \ne 0$ for all real $\tau \ne 0$ (@prop:anpt-converse). So the prime number theorem and the statement that $\zeta$ has no zero on the line $\operatorname{Re} s = 1$ are equivalent. T3 has also the equivalence of the forms for $\pi$, $\psi$ and the $n$th prime (@prop:anpt-equivalents), and an equation of Selberg that leads to a proof without complex numbers (@thm:anpt-selberg).

For an error term one integrates $-\frac{\zeta'(s)}{\zeta(s)} \frac{x^s}{s}$ along a line and moves the line to the left. The pole at 1 gives the main term $x$, and the zeros of $\zeta$ limit how far the line can go. This is the subject of the chapter on regions without zeros in T3, with the bounds @eq:anzr-kadiri and @eq:anzr-vinogradov-korobov. The method needs bounds for $\frac{\zeta'}{\zeta}$ near the line, and not only its continuity. In return it gives a rate.

::: check chk:taub-link-prime-numbers
1. In Newman's theorem take $f(t) = e^{-t} \psi(e^t) - 1$. Which statement about $\psi$ says that $\int_0^\infty f(t) \, dt$ converges?
2. Suppose that $\zeta$ had a zero at $1 + i\tau$. Which step of the proof of @lem:taub-kernel-transform would fail?
:::
