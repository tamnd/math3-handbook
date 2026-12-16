---
title: "Asymptotics of coefficients: poles, saddle points and a first look at singularity analysis"
---

The ordered set partitions of $[n]$ have the exponential generating function $1/(2 - e^x)$ by Chapter 8, and their numbers are $1, 1, 3, 13, 75, 541, 4683$. The formula $n!/\bigl(2 (\log 2)^{n+1}\bigr)$ gives $540.9985$ for $n = 5$ and $102{,}247{,}563.005$ for $n = 10$, where the true value is $102{,}247{,}563$. The formula comes from one point: the point $x = \log 2$, where the denominator $2 - e^x$ is zero. @fig:acf-opening shows the size of $1/(2 - e^z)$ over the complex plane, with a spike at each zero of the denominator.

::: figure fig:acf-opening {fig=d2-acf-opening width=1.0}
The size $\lvert 1/(2 - e^z) \rvert$ over a part of the complex plane, cut off at the height 3, as a relief. The spikes are the poles $\log 2 + 2 \pi i k$. The one at $\log 2$ on the real axis is coloured: it is the nearest to 0 and gives the growth of the coefficients. The next ones are about $6.32$ away from 0, and they give the small error.
:::

This chapter finds the growth of the coefficients of a generating function from the function itself. Two principles guide it. The location of the singularities nearest to 0 gives the exponential growth, as $(1/\log 2)^n$ above. The nature of these singularities gives the factor that grows more slowly, as the $n^{-3/2}$ in the Catalan numbers $C_n \sim 4^n / (\sqrt{\pi} \, n^{3/2})$. When the function has no singularity at all, as $e^x$ or $e^{e^x - 1}$, a saddle point takes the place of the singularity.

The chapter is a first look at analytic combinatorics. Its elementary parts need only series with positive terms, and they prove sharp upper bounds such as $p(n) \le e^{\pi \sqrt{2n/3}}$. Three Link sections use the calculus of N1 to state the full theorems: the radius of convergence, the saddle point method and the transfer theorem for square roots.

## Goals

After this chapter you can:

- find the exponential growth rate of a sequence from its generating function, and compare the ratios $a_{n+1}/a_n$ with it;
- find the asymptotic form of the coefficients of a rational function and of a function with a simple pole nearest to 0;
- bound a coefficient by $A(r)/r^n$ and choose the best $r$, the saddle point;
- estimate a coefficient by the saddle point method, and get Stirling's formula and the growth of the Bell numbers and the involutions;
- read the growth of the Catalan, Motzkin and Schröder numbers off a square root singularity;
- prove that $\log p(n) \le \pi \sqrt{2n/3}$, and compare the exact $p(n)$ with the formula of Hardy and Ramanujan.

## Prerequisites

From D1 you need [[formal-power-series|formal power series]], the [[catalan-number|Catalan numbers]] (Chapter 7), the [[bell-number|Bell numbers]] (Chapter 8) and the [[big-o-notation|big O notation]] of Chapter 16. From this book you need the partition numbers of Chapter 5 and the growth rates of rational functions of Chapter 6. You also need the [[motzkin-number|Motzkin]] and [[schroeder-number|Schröder numbers]] and the [[unlabelled-rooted-tree|rooted trees]] of Chapter 7, and the exponential generating functions of Chapter 8. The elementary sections use the real exponential and logarithm of the school shelf and complex numbers. The Link sections use limits, power series and integrals from N1.
