---
title: Techniques and improper integrals
---

Chapter 11 reduced the computation of an integral to the search for an antiderivative, and gave two tools for the search: integration by parts and substitution. This chapter puts the tools to work and then extends the integral in two directions. First we collect a table of antiderivatives and prove each entry. We show that each rational function has an antiderivative built from rational functions, the logarithm and the arctangent. Then we integrate powers of the sine and the cosine. These functions come from Chapter 16, and each example that uses them says so.

The second half leaves the bounded functions on closed intervals. The region under $1/x^2$ from 1 to infinity has no right end, yet it has a finite area. @fig:tech-improper-tail shows why: the area up to $b$ is $1 - 1/b$, and this tends to 1. The region under $1/x$ has no finite area, since the area up to $b$ is $\ln b$. We define such improper integrals as limits, and we compare them with series. The comparison gives the integral test, and with it Euler's constant $\gamma = \lim (H_n - \ln n)$, where $H_n$ is the $n$-th harmonic sum.

::: figure fig:tech-improper-tail {fig=n1-improper-tail width=1}
The graphs of $1/x^2$ (dark) and $1/x$ (light) on $[1, 8]$. The shaded region under $1/x^2$ from 1 to $b = 6$ has the area $1 - 1/6 \approx 0.833$, and the area up to $b$ stays below 1 for all $b$. The region under $1/x$ from 1 to $b$ has the area $\ln b$, which is $\ln 6 \approx 1.792$ here and grows without a bound.
:::

The chapter ends with three classical results. The Gaussian integral $\int_{-\infty}^{\infty} e^{-x^2} \, dx$ equals $\sqrt \pi$, and we prove this with one variable only. The gamma function extends the factorial from the integers to the positive reals. Wallis's product $\frac21 \cdot \frac23 \cdot \frac43 \cdot \frac45 \cdots = \frac\pi2$ and Stirling's formula $n! \approx \sqrt{2\pi n} \, (n/e)^n$ come from the integrals of powers of the sine.

## Goals

After this chapter you can:

- compute integrals with a table of antiderivatives, by parts and by substitution, and prove each entry of the table;
- split a rational function into partial fractions and integrate it;
- integrate powers of the sine and the cosine, and use the substitution $x = \sin \theta$;
- decide whether an improper integral converges, with the definition and with the comparison test;
- use the integral test, and estimate $H_n$ by $\ln n + \gamma$;
- prove that $\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt \pi$, that $\Gamma(n + 1) = n!$, and Wallis's product and Stirling's formula.

## Prerequisites

You need the second form of the fundamental theorem (@thm:ftc-second), integration by parts (@thm:integration-by-parts) and substitution (@thm:substitution) from Chapter 11, and the linear substitution @cor:ftc-linear-substitution. From Chapter 10 you need the properties of the integral (@thm:integral-properties) and the integrability of monotone functions (@thm:monotone-integrable). From Chapter 8 you need the mean value theorem (@thm:mean-value), its consequence @prop:mvt-lipschitz, and convex functions (@def:convex-function, @prop:convex-second-derivative). From Chapter 5 you need limits at infinity (@def:limit-at-infinity). From Chapter 16 we use the exponential function (@def:exp), the natural logarithm (@def:log), the sine and the cosine (@def:sin, @def:cos), the number $\pi$ (@def:pi) and the derivatives of these functions. The examples that need them say so.
