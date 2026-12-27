---
title: Asymptotic expansions and Watson's lemma
---

The series $1 - x + 2x^2 - 6x^3 + 24x^4 - \cdots$ with the terms $(-1)^n n! \, x^n$ converges for no $x \ne 0$. Still it computes a function. At $x = 0.1$ its first nine terms have the sum $0.91582$, and the integral
$$ S(x) = \int_0^\infty \frac{e^{-t}}{1 + xt} \, dt $$
has the value $0.91563$ there. @fig:asxp-euler shows the function $S$ and four partial sums. Each partial sum is good near 0, and it is bad further away. A larger number of terms is better only on a shorter interval.

::: figure fig:asxp-euler {fig=n23-asxp-euler width=0.85}
The function $S(x)$ on $[0, 0.5]$ (thick), and the sums of the first 2, 3, 6 and 9 terms of its series $1 - x + 2x^2 - 6x^3 + \cdots$. A dashed vertical line marks $x = 0.1$. The sums with 6 and 9 terms leave the picture at $x = 0.41$ and $x = 0.32$.
:::

A series of this kind is an asymptotic expansion. It says how a function behaves near a point, or near infinity, and it does not claim that its terms have a sum. This chapter gives the notion its exact meaning, and says which operations of algebra and calculus are allowed. Every sequence of numbers is the sequence of coefficients of such an expansion, no matter how fast it grows.

Most expansions come from integrals and from differential equations. Watson's lemma turns a series at $t = 0$ into an expansion of $\int_0^\infty e^{-zt} f(t) \, dt$ as $z \to \infty$, in one line for each term. A second theorem finds the solutions of $w'' = q w$ at infinity from the first coefficients of $q$. Then we return to $S(x)$. We say where the series must stop, how small the error is there, and what happens when $x$ turns around 0 in the complex plane. The last section solves equations such as $x \tan x = 1$ and $W e^W = y$ for large solutions.

## Goals

After this chapter you can:

- say what an asymptotic expansion claims, and what it does not claim;
- multiply, divide and integrate expansions, and say when you may differentiate one;
- construct a holomorphic function with a given expansion;
- use Watson's lemma for real and complex arguments, with an error bound;
- expand a loop integral, and find the large solutions of $w'' = q(x) w$;
- stop a divergent series at the best place, and estimate the error;
- explain the phenomenon of Stokes with the function $S$;
- find large roots of an equation by iteration.

## Prerequisites

From N1 you need Taylor's formula and integration by parts. From N4 you need the global existence of solutions of linear equations (@thm:lvar-global), the dimension of the space of solutions (@thm:lvar-dimension) and Abel's formula for the [[wronskian]] (@thm:lvar-abel).

From N5 you need Cauchy's theorem (@thm:cint-simply-connected), [[cauchy-estimates]] (@thm:cif-estimates), the [[identity-theorem]] (@thm:cif-identity), Weierstrass's theorem on limits (@thm:cif-weierstrass), Riemann's theorem on a [[removable-singularity]] (@thm:laur-riemann-removable) and the [[residue-theorem]] (@thm:res-residue-theorem). From N6 you need dominated convergence (@thm:mct-dominated).

From Chapter 1 of this volume you need the [[gamma-function]], holomorphic integrals over a half-line (@lem:gmfn-parameter) and Hankel's integral (@thm:gmfn-hankel). No proof uses Chapters 2, 3 or 4.

For $x > 0$, $\ln x$ is the natural logarithm. For complex $z \ne 0$, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ is the principal logarithm with $-\pi < \operatorname{Arg} z \le \pi$, and $z^s = e^{s \operatorname{Log} z}$. We write $\arg z$ if the argument can leave this interval, and then we say which value we take. The *slit plane* is $\mathbb{C} \setminus (-\infty, 0]$.
