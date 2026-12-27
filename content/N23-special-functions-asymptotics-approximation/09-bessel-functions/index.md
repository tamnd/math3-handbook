---
title: "Bessel functions"
---

Think of heat in a cylinder, light behind a round hole, the sound of a drum, or a wave that a ball scatters. In each of these problems the distance $r$ to a point or to an axis is the natural variable, and the same functions of $r$ come up. They are the Bessel functions $J_\nu$ and their relatives, and they have for circles the place that the sine and the cosine have for a string. @fig:bsfn-drum shows them at work.

::: figure fig:bsfn-drum {fig=n23-bsfn-drum width=0.9}
The first six modes of a round drum, from the lowest frequency to higher ones. The membrane is at rest on the dashed lines, and at each moment the two shades mark the parts that move in opposite directions. Under each mode is $(n, k)$ and the frequency divided by the lowest one.
:::

The first volume on differential equations met $J_\nu$ as a power series. A power series at 0 does not show what the function does far away. For large $x$ the series of $J_0(x)$ is a sum of huge numbers that cancel, and nothing in its terms shows that $J_0$ has infinitely many zeros at distances close to $\pi$.

This chapter gives $J_\nu(z)$ in other forms: as integrals over a segment, over a circle and over a path to infinity, and as an infinite product over the zeros. Each form shows one side of the function. The integrals give the expansion for large $z$, with a bound of the error that is as simple as one can hope for. The expansion gives the zeros, first roughly and then with an asymptotic series. The zeros give the product, and the sums $\sum j_{\nu,k}^{-2}$ without the value of a single zero. With the zeros we can expand a function on a disc into the modes of the drum. Two families come from $J_\nu$ by a change of the argument or the order. The modified functions $I_\nu$ and $K_\nu$ grow and decay instead of oscillating, and the spherical functions $j_n$ are for waves in space.

## Goals

After this chapter you can:

- work with $J_\nu$ and $Y_\nu$ for complex order and argument, and compute their Wronskian;
- write $J_\nu$ as an integral in three ways, and choose the one that a problem needs;
- find the Fourier transform of a radial function in $\mathbb{R}^d$;
- give Hankel's expansion of $J_\nu(z)$ for large $z$, and bound its error for real $\nu$ and $x > 0$;
- prove that the zeros of $J_\nu$ are real and simple for $\nu > -1$, count them, and approximate them;
- compute sums over the zeros from the product;
- use $I_\nu$ and $K_\nu$, and write the Airy function with $K_{1/3}$;
- expand a function in a Fourier-Bessel series;
- expand a plane wave in spherical waves;
- choose a good method for the computation of $J_n(x)$ for given $n$ and $x$.

## Prerequisites

From N1 you need Newton's method (@alg:newton), and from N2 the implicit function theorem (@thm:implicit-function-two-variables). From N3 you need the theorem that the moments determine a continuous function (@prop:sw-moments). From N4 you need the series and the recurrences of $J_\nu$ (@def:frob-bessel, @prop:frob-bessel-recurrence), the Legendre polynomials (@def:frob-legendre-poly) and the Airy functions (@eq:frob-ai-bi). One exercise uses the comparison theorem of Sturm (@thm:strm-comparison).

From N5 you need Cauchy's theorem (@thm:cint-simply-connected), the [[identity-theorem]] (@thm:cif-identity), the theorems of Weierstrass and Liouville (@thm:cif-weierstrass, @thm:cif-liouville), and the theorem of Hurwitz (@thm:argp-hurwitz). You also need the reflection formula and the Beta integral (@thm:gz-reflection, @prop:gz-beta-gamma), and the factorization theorem of Hadamard (@thm:ent-hadamard). From N6 you need dominated convergence (@thm:mct-dominated), Fubini's theorem (@thm:fub-fubini), the fundamental theorem for the Lebesgue integral (@thm:ldiff-ftc) and polar coordinates in $\mathbb{R}^d$ (@thm:cvar-polar). From N7 you need orthonormal families (@thm:hilb-parseval), and from N8 the Fourier transform. Two exercises use Plancherel's theorem (@thm:plch-plancherel) and the absolute convergence of Fourier series (@thm:fser-absolute-convergence).

From Chapter 1 of this volume you need the [[digamma-function]] at the positive integers, holomorphic integrals over a half-line (@lem:gmfn-parameter) and Hankel's integral (@thm:gmfn-hankel). From Chapter 5 you need the notion of an [[asymptotic-expansion]]. No proof uses Chapters 2, 3, 4, 6, 7 or 8.

For $x > 0$, $\ln x$ is the natural logarithm. For complex $z \ne 0$, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ is the principal logarithm with $-\pi < \operatorname{Arg} z \le \pi$, and $z^s = e^{s \operatorname{Log} z}$. The *slit plane* is $\mathbb{C} \setminus (-\infty, 0]$, and $\sqrt z = z^{1/2}$. The number $j_{\nu,k}$ is the positive zero number $k$ of $J_\nu$, and $H_m = 1 + \frac12 + \dots + \frac1m$ is a harmonic number. The function $j_n$ with one index is a spherical Bessel function (@def:bsfn-spherical).
