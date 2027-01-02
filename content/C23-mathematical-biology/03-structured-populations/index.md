---
title: Structured populations
---

A female beetle in its third year and a newborn beetle are not the same for the future of a population. The old one has six daughters next year. The young one has a chance of one in six to live that long. Chapters 1 and 2 describe a species by one number, its size. This chapter splits the population into classes of age or stage and follows a vector of sizes.

In discrete time the vector moves by a matrix with entries $\ge 0$, and the theorem of Perron and Frobenius from A2 decides its fate. The largest eigenvalue $\lambda$ is the growth factor, its right vector gives the stable distribution of the classes, and its left vector gives the value of each class for the future. In continuous time the births solve a renewal equation, and the key renewal theorem from P4 gives the same picture with the rate $r$. A random environment changes the answer: the typical growth is the mean of $\ln \lambda$ and not $\ln$ of the mean. @fig:popm-beetle shows the beetle of @sec:popm-opening, whose age distribution never settles, and the same beetle after one small change.

::: figure fig:popm-beetle {fig=c23-popm-beetle panels=2 width=1.0}
The share of each age class of the beetle of @eq:popm-beetle, from equal numbers in the three classes at $t = 0$. (a) The matrix $L$: the shares repeat every three years. (b) The matrix $\tilde L$ of @eq:popm-beetle-two, with one daughter in the second year: the shares tend to the stable distribution, shown by the dashed lines.
:::

## Goals

After this chapter you can:

- build the projection matrix of a population with age classes or stages, and find its growth factor from the equation of Euler and Lotka;
- decide when a Leslie matrix is irreducible and when it is primitive, from the ages with births;
- prove that $A^t n_0 / \lambda^t \to (v^{\mathsf T} n_0) w$ for a primitive matrix, and find the stable distribution $w$ and the reproductive values $v$ of a Leslie matrix in closed form;
- prove that the growth factor $\lambda$ and the number $R_0$ of daughters per newborn lie on the same side of $1$, in discrete and in continuous time;
- compute the sensitivity and the elasticity of $\lambda$ to each entry, and prove that the elasticity of survival does not increase with age;
- prove that the births of a population with continuous age grow like $c \, e^{rt}$, with the constant from the key renewal theorem, and that the age density tends to the stable age distribution;
- show that a population forgets its start by the decrease of a general relative entropy;
- compute the typical growth of a population in random years, and the best fraction of seeds that germinate each year.

## Prerequisites

From A2 you need the [[spectral-radius|spectral radius]] with Gelfand's formula, and the theorem of Perron and Frobenius for [[irreducible-matrix|irreducible]] and [[primitive-matrix|primitive]] matrices, with the [[perron-root|Perron root]]. From P4 you need the [[renewal-equation|renewal equation]], [[directly-riemann-integrable|direct Riemann integrability]] and the [[key-renewal-theorem|key renewal theorem]]. From N6 you need dominated convergence and the continuity of translations in $L^1$. From P3 you need the [[kolmogorov-strong-law|strong law of large numbers]]. Section 2.6 of N9 gives the equation of McKendrick for a density in age, and Chapter 1 gives the [[per-capita-growth-rate|growth rate per head]].
