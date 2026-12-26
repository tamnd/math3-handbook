---
title: Volterra equations and resolvent kernels
---

A lamp burns day and night, and each bulb is replaced at the moment when it fails. The life of a bulb is random. @fig:volt-lamps shows its density $f$ and the rate $h$ at which bulbs are replaced. At first few bulbs fail, since they are all new. Later the rate settles at one half. The mean life is 2 units of time, so this limit is easy to guess. It is harder to prove, and the proof is at the end of this chapter.

::: figure fig:volt-lamps {fig=n24-volt-lamps width=0.72}
The density $f(t) = t e^{-t}$ of the life of a bulb, with the mean 2, and the rate $h(t)$ of replacements at the time $t$. The dots are the values of the table in @sec:volt-opening. The dashed line has the height $\frac12$.
:::

The function $h$ solves an equation in which it occurs under an integral from 0 to $t$. So $h(t)$ depends on the values of $h$ before the time $t$, and on nothing later. Vito Volterra studied such equations, and they have his name. The first half of the chapter shows that a Volterra equation of the second kind always has exactly one solution. One new kernel, the resolvent kernel, gives the solution for every right side at once.

The second half asks what happens for large $t$. If the kernel depends only on the difference of the times, then the Laplace transform decides if the resolvent kernel has a finite integral. This is a theorem of R. Paley and N. Wiener. It gives the limit of $h$ for every density with a finite mean.

## Goals

After this chapter you can:

- write a linear differential equation with initial values as a Volterra equation of the second kind;
- find the resolvent kernel from the iterated kernels, and use it to solve the equation;
- solve an equation whose kernel has a weak singularity like $(t - s)^{\beta - 1}$, and compute the function of Mittag-Leffler;
- bound a function that satisfies an integral inequality, and say how the solution changes with the data;
- turn an equation of the first kind into one of the second kind, and say when this fails;
- decide from the zeros of $1 - \hat a$ if the resolvent of a convolution kernel has a finite integral;
- prove the renewal theorem for a life with a density and a finite mean.

## Prerequisites

From N3 you need the theorem on Volterra equations in $C[a, b]$ (@thm:cmap-volterra) and the Neumann series (@prop:cmap-neumann). From N6 you need the theorems of Tonelli and Fubini (@thm:fub-tonelli, @thm:fub-fubini), dominated convergence (@thm:mct-dominated) and convolutions (@prop:fub-convolution-l1, @prop:lsp-young-convolution). You also need the facts that step functions are dense in $L^1$ and that translation is continuous there (@thm:lsp-dense, @prop:lsp-translation). @sec:volt-first-kind uses absolutely continuous functions (@def:ldiff-absolutely-continuous, @thm:ldiff-ftc).

@sec:volt-weak uses the gamma and beta functions of N5 (@prop:gz-beta-gamma). @sec:volt-paley-wiener uses Banach algebras and their characters from N7 (@def:gelf-character, @lem:gelf-character-norm, @prop:gelf-maximal). @sec:volt-renewal needs one fact from N8: an integrable function is determined by its Fourier transform (@cor:ftr-injective).

Functions have complex values if the text does not say "real". The integrals are Lebesgue integrals, and functions in $L^1$ that are equal almost everywhere are the same. The theorems of N6 for real functions apply to the real and the imaginary part. In this chapter the factor $\lambda$ of the front matter belongs to the kernel: the equation $u - \lambda K u = g$ is $u = g + K' u$ with $K' = \lambda K$.
