---
title: The SIR model
---

An infection comes to a town where nobody is immune. Each case infects two others at first, and the number of cases grows. A first guess says that the epidemic ends when half of the town is immune. The SIR model says that about four in five people are infected in the end. This chapter explains the difference, and it follows one number, $R_0$, through models that grow more realistic.

The epidemic stops growing when the fraction $1 - 1/R_0$ is immune, but the infected people of that moment still infect others. So the final size $z$ passes this level, and for equal people it solves $1 - z = e^{-R_0 z}$. The same equation holds for any law of the infectious time, so the final size knows $R_0$ and not the timing. The growth rate at the start knows the timing as well, and two laws with the same growth give two values of $R_0$. With births, the infection can stay for good, at a level that the model reaches by damped swings. With several types of infected people, $R_0$ is the spectral radius of the next-generation matrix, and the threshold $1$ follows from the theorem of Perron and Frobenius. Unequal people change the answer once more: the epidemic infects the most active people first, and it stops at a lower level. @fig:sirm-overview shows the final size for three towns with the same $R_0$.

::: figure fig:sirm-overview {fig=c23-sirm-overview width=0.7}
The final size against $R_0$ for three towns. Equal people follow $1 - z = e^{-R_0 z}$. Two halves with the activities $2$ and $1$ follow @ex:sirm-two-groups. With a gamma law of susceptibility of variance $1$, the final size is $1 - 1/R_0$ (dashed).
:::

## Goals

After this chapter you can:

- prove that the SIR model has a peak exactly when $R_0 s_0 > 1$, and find the peak and the final size from its first integral;
- explain the overshoot of an epidemic over the level $1 - 1/R_0$, and why a measure that ends too early gains little;
- prove that the model of Kermack and McKendrick with any law of the infectious time has the same final size relation;
- find $R_0$ from the growth rate and the law of the generation interval, and prove that $1 < R_0 < e^{r T_g}$;
- prove that an endemic equilibrium attracts all solutions with infection, by a Lyapunov function, and find the period of the swings near it;
- compute $R_0$ as the spectral radius of a next-generation matrix, and prove that $R_0 = 1$ is the threshold for the growth;
- prove that the final size in groups is the unique solution of a system of equations, and compute it;
- compute the herd immunity threshold of a vaccine, and prove that unequal susceptibility lowers the level where an epidemic stops and its final size.

## Prerequisites

From N4 you need the [[sir-model|SIR model]] with its first integral, the [[linearization|linearization]] at an equilibrium, and [[lyapunov-function|Lyapunov functions]] with the invariance principle of LaSalle. From A2 you need the [[spectral-radius|spectral radius]] with Gelfand's formula and the theorem of Perron and Frobenius for [[irreducible-matrix|irreducible]] matrices. From P4 you need the [[renewal-equation|renewal equation]] and the [[key-renewal-theorem|key renewal theorem]], and the [[basic-reproduction-number|basic reproduction number]] of a branching process. From N6 you need [[dominated-convergence-theorem|dominated convergence]] and [[jensen-inequality-measure|Jensen's inequality]], and from P1 the [[gamma-distribution|gamma law]]. Section 3.4 gives the comparison of spectral radii and the next generation matrix of a population.
