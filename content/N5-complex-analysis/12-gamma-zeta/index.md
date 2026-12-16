---
title: Analytic continuation, the gamma function and the zeta function
---

A power series defines a holomorphic function on its disc of convergence, and the series often says nothing about the function outside the disc. The geometric series $\sum z^n$ converges only for $|z| < 1$, but its sum $\frac{1}{1 - z}$ is holomorphic on $\mathbb{C} \setminus \{1\}$. The identity theorem says that there is at most one such extension to a given region. This chapter makes the idea exact and applies it to two functions of number theory and analysis.

The first function is the [[gamma-function]] of N1. Euler's integral defines it only for $\operatorname{Re} z > 0$, and the rule $\Gamma(z + 1) = z \Gamma(z)$ carries it to the whole plane except the integers $0, -1, -2, \dots$. The second is the zeta function $\zeta(s) = \sum n^{-s}$, which converges only for $\operatorname{Re} s > 1$. Riemann continued it to $\mathbb{C} \setminus \{1\}$ and found a symmetry between $s$ and $1 - s$. The zeros of the continued function control the distribution of the primes. @fig:gz-opening shows $|\zeta|$ on the line $\operatorname{Re} s = \frac12$, where all the zeros found so far lie.

::: figure fig:gz-opening {fig=n5-gz-opening width=0.75}
The modulus $|\zeta(\frac12 + it)|$ for $0 \le t \le 40$. It is $1.4604$ at $t = 0$ and reaches about $2.94$ near $t = 35.4$. It vanishes at six points of the interval, $14.1347$, $21.0220$, $25.0109$, $30.4249$, $32.9351$ and $37.5862$. These are the first zeros of $\zeta$ in the upper half plane.
:::

The first three sections treat continuation along paths, the monodromy theorem and series that cannot be continued. Two sections treat the gamma function, and the last three treat the zeta function and the primes.

The programs of the chapter compute $\Gamma$ in the complex plane by the approximation of Lanczos, and $\zeta$ by an accelerated alternating series. With them they locate the zeros of @fig:gz-opening.

## Goals

After this chapter you can:

- define function elements, continuation along a path and the monodromy theorem, and continue $\sqrt z$ and $\log z$ along given paths;
- show that a series with large gaps cannot be continued past its circle of convergence;
- continue the gamma function to $\mathbb{C}$ minus the integers $n \le 0$, and find its poles and residues;
- prove the product formulas, the reflection formula and the duplication formula of $\Gamma$, and compute beta integrals;
- prove the Euler product of $\zeta$, continue $\zeta$ to $\mathbb{C} \setminus \{1\}$, state the functional equation, and compute $\zeta(-n)$;
- prove that $\zeta$ has no zeros on the line $\operatorname{Re} s = 1$, and state the prime number theorem and the Riemann hypothesis.

## Prerequisites

From N1 you need the gamma function and Euler's constant (@def:gamma-function, @prop:gamma-factorial, @cor:euler-constant), improper integrals (@def:improper-integral), the Gaussian integral (@thm:gaussian-integral) and Stirling's formula (@thm:stirling). From N3 you need the M-test (@prop:nsp-m-test). From Chapter 2 you need the [[disc-of-convergence]] and the branches of the logarithm (@thm:cps-cauchy-hadamard, @def:cps-branch-log, @def:cps-power). From Chapter 3 you need homotopy and simply connected regions (@def:cint-homotopy, @thm:cint-simply-connected). From Chapter 4 you need the [[identity-theorem]] (@thm:cif-identity), Weierstrass's theorem on limits (@thm:cif-weierstrass) and holomorphic integrals (@prop:cif-integral-holomorphic). From Chapters 5 and 6 you need poles, the Bernoulli numbers and the residue sums (@def:laur-pole, @prop:laur-bernoulli, @prop:res-keyhole, @prop:res-basel).
