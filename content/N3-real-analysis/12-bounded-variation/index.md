---
title: Bounded variation and the Riemann-Stieltjes integral
---

How far does the graph of a function travel up and down? For the function in @fig:bv-opening the graph rises by $3.79$ in total and falls by $2.29$, so it travels $6.08$ in the vertical direction. This number is the total variation of the function. It is finite for monotone functions, for Lipschitz functions and for their differences, and it is infinite for some continuous functions such as $x \sin(1/x)$ near $0$.

::: figure fig:bv-opening {fig=n3-bv-opening width=0.85}
The function $f(x) = \sin(\pi x) + x/2$ on $[0, 3]$. It rises on two intervals, by $1.26$ and by $2.53$, and it falls on two intervals, by $1.53$ and by $0.76$. The bar on the right stacks the rises and the falls. Their sum, $6.08$, is the total variation of $f$. The rises minus the falls give $f(3) - f(0) = 1.5$.
:::

The functions with finite total variation are the functions of bounded variation. Camille Jordan found that they are exactly the differences of two increasing functions. So they share the properties of monotone functions: they have one-sided limits everywhere and at most countably many jumps. A monotone function can still be strange. The Cantor function increases from $0$ to $1$ and is continuous, but it is constant on intervals of total length $1$.

The second half of the chapter integrates against such functions. A Riemann-Stieltjes integral $\int f \, d\alpha$ weights each piece $[x_{i-1}, x_i]$ of a partition with the increase $\alpha(x_i) - \alpha(x_{i-1})$ instead of the length. A step function $\alpha$ turns the integral into a finite sum, and a smooth $\alpha$ turns it into $\int f \alpha' \, dx$. So sums and integrals become two cases of one notion. The integral exists for continuous $f$ and for $\alpha$ of bounded variation. It obeys an integration by parts formula, which contains Abel's summation by parts. The chapter ends with a theorem of Frigyes Riesz: every bounded linear functional on $C[a, b]$ is an integral against a function of bounded variation.

## Goals

After this chapter you can:

- compute the total variation of a function, and decide whether a function has bounded variation;
- write a function of bounded variation as the difference of two increasing functions, and split an increasing function into its jumps and a continuous part;
- describe the Cantor function, and explain why it is continuous and increasing but constant on most of $[0, 1]$;
- compute Riemann-Stieltjes integrals with step integrators and with smooth integrators, and prove that they exist for continuous functions and integrators of bounded variation;
- use integration by parts for Riemann-Stieltjes integrals to sum series and to prove the second mean value theorem;
- represent a positive linear functional on $C[a, b]$ as a Riemann-Stieltjes integral.

## Prerequisites

From N1 you need partitions, upper and lower sums, Riemann sums and the Riemann integral (@def:ri-partition, @def:lower-sum, @def:upper-sum, @def:riemann-sum, @def:mesh, @def:riemann-integrable, @thm:riemann-sums-converge, @thm:integral-properties), the one-sided limits of monotone functions (@prop:cont-monotone-one-sided, @prop:monotone-discontinuities-countable). You also need the mean value theorem (@thm:mean-value) and the fundamental theorem of calculus (@thm:ftc-second). From the earlier chapters you need uniform continuity on compact sets (@thm:mcont-heine-cantor), Lipschitz maps (@def:mcont-lipschitz) and the Cantor set (@def:cpt-cantor-set). You also need the space $C[a, b]$ with the max norm (@cor:cmpl-continuous-functions), bounded linear maps (@def:nsp-bounded-operator, @def:nsp-operator-norm) and the contraction principle (@thm:cmap-banach).
