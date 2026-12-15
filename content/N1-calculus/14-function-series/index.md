---
title: Sequences and series of functions
---

Chapter 4 added infinitely many numbers. This chapter adds infinitely many functions. The first example is the geometric series: for each $x$ with $|x| < 1$,
$$ 1 + x + x^2 + x^3 + \cdots = \frac{1}{1 - x} , $$
so a sum of polynomials gives a new function. Chapter 15 builds power series from this idea, and Chapter 16 defines $\exp$, $\sin$ and $\cos$ as such sums. Before that we must know which properties of the terms pass to the sum. The answer is not "all of them". @fig:fs-xn-pointwise shows the powers $x^n$ on $[0, 1]$. Each of them is continuous, and at each point they have a limit, but the limit function jumps at $x = 1$.

::: figure fig:fs-xn-pointwise {fig=n1-xn-pointwise width=0.8}
The graphs of $x^n$ on $[0, 1]$ for $n = 1, 2, 4, 8, 32$. At each $x < 1$ the values tend to 0; at $x = 1$ all of them are 1. The limit function is 0 on $[0, 1)$ and 1 at 1 (the thick grey line and the full dot). The larger $n$ is, the longer the graph stays near 0 before it rises to 1.
:::

The chapter first makes "a sequence of functions converges" precise in two ways. Pointwise convergence looks at one point at a time, and it loses continuity, integrals and derivatives. Uniform convergence asks for one $N$ that works at all points at once, and it keeps continuity and integrals. Derivatives need uniform convergence of the derivatives. The Weierstrass M-test gives uniform convergence of a series of functions from a series of numbers. With it we build a continuous function that has no derivative at any point. The last section proves that each continuous function on $[a, b]$ is a uniform limit of polynomials, with Bernstein polynomials and an algorithm that computes them.

## Goals

After this chapter you can:

- find the pointwise limit of a sequence of functions, and decide with the uniform norm $\lVert f_n - f \rVert_D$ whether the convergence is uniform: by a bound, or by points that stay away from the limit;
- prove that a uniform limit of continuous functions is continuous, and use Dini's theorem to get uniform convergence from monotone convergence;
- exchange a limit with an integral, and a limit with a derivative, under the conditions of the theorems, and give counterexamples when the conditions fail;
- prove the uniform convergence of a series of functions with the Weierstrass M-test, with a bound for the error of a partial sum;
- explain why Takagi's function is continuous and has no derivative at any point;
- compute Bernstein polynomials with de Casteljau's algorithm, and prove the Weierstrass approximation theorem with them.

## Prerequisites

You need limits of sequences (@def:sequence-limit), the fact that limits keep non-strict inequalities (@prop:limit-preserves-le), Cauchy sequences and the Cauchy criterion (@thm:cauchy-criterion), and the Bolzano-Weierstrass theorem (@thm:bolzano-weierstrass), all from Chapters 2 and 3. From Chapter 4 you need series of numbers (@def:series-converges), the geometric series (@prop:ser-geometric), the comparison test (@thm:comparison-test) and the Cauchy criterion for series (@prop:ser-cauchy). From Chapters 5 and 6 you need continuity (@def:continuous-at, @cor:cont-sequential), the extreme value theorem (@thm:extreme-value) and uniform continuity (@def:uniformly-continuous, @thm:heine-cantor). @sec:fs-integrals-derivatives uses the derivative (@def:derivative) of Chapter 7, the Riemann integral (@def:riemann-integral) of Chapter 10 and the fundamental theorem of calculus (@thm:ftc-first, @thm:ftc-second) of Chapter 11. The functions $\sin$ and $\cos$ appear only in examples; Chapter 16 defines them.
