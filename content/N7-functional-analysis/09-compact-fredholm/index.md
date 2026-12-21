---
title: "Compact operators and the Fredholm alternative"
---

N3 solved the integral equation
$$ f(x) - \lambda \int_0^1 x y \, f(y) \, dy = 1 \qquad (0 \le x \le 1) $$
in @ex:cmap-fredholm. For each $\lambda \ne 3$ it has exactly one continuous solution, $f(x) = 1 + 3 \lambda x / (2 (3 - \lambda))$. The Neumann series finds it only for $|\lambda| < 3$. @fig:fred-opening shows the value $f(1)$ against $\lambda$. It has a pole at $\lambda = 3$ and is finite at all other points. At $\lambda = 3$ the equation has no solution.

::: figure fig:fred-opening {fig=n7-fred-opening width=0.95}
The value $f(1) = 1 + 3 \lambda / (2 (3 - \lambda))$ of the solution against $\lambda$. The shaded band is the interval $|\lambda| < 3$, where the Neumann series converges. The solution exists on both sides of it, and only the point $\lambda = 3$ is excluded.
:::

A square system of linear equations behaves in the same way. Either it has exactly one solution for each right side, or the homogeneous system has a nonzero solution. Fredholm showed in 1903 that integral equations with a continuous kernel follow this rule. Riesz found the reason in 1918: the integral operator is compact. This chapter proves the rule for each compact operator on a Banach space, describes the spectrum of a compact operator, and counts the defect of an equation by the index of a Fredholm operator. Compactness also gives fixed points of nonlinear maps, by the theorem of Schauder.

## Goals

After this chapter you can:

- solve integral equations with a kernel of finite rank, and decide for which $\lambda$ they have a solution;
- decide whether an operator is compact, with finite rank approximations, sequences or weak convergence;
- prove that a compact operator has a compact Banach space adjoint;
- prove the Riesz theory of $z - T$ for a compact $T$ and $z \ne 0$, and the Fredholm alternative;
- find the spectrum of a compact operator, and compute it numerically for an integral operator;
- compute the index of a Fredholm operator, and use its stability under compact perturbations;
- prove Schauder's fixed point theorem, and solve nonlinear integral and differential equations with it.

## Prerequisites

From N3 you need compact operators (@def:asc-compact-operator, @thm:asc-integral-operator, @prop:asc-compact-limit) and the Arzelà-Ascoli theorem (@thm:asc-arzela-ascoli). You also need Riesz's lemma (@thm:nsp-riesz-lemma, @cor:nsp-compact-ball) and Brouwer's fixed point theorem (@thm:cmap-brouwer). From this book you need the operators $V$, $K$, $S$, $S^*$ and $M$ of Chapter 3, and annihilators and complements from Chapters 4 and 5 (@prop:hahn-distance, @prop:hahn-finite-complemented, @thm:omap-bounded-inverse). You also need weak convergence from Chapter 7, and the adjoints and the spectrum of Chapter 8 (@def:sptr-banach-adjoint, @def:sptr-spectrum).

The scalar field $\mathbb{K}$ is $\mathbb{R}$ or $\mathbb{C}$. Section 9.6 takes complex scalars, as Chapter 8 does for the spectrum. For complex scalars, the results of Chapter 4 that we use hold by @thm:hahn-complex. In this chapter $X$ and $Y$ are Banach spaces, $T$ is a compact operator, and $T'$ is its Banach space adjoint. The letter $A$ is the operator with the kernel $x y$, and $K$ is the operator of the string, with the kernel $\min(x, y) - x y$.
