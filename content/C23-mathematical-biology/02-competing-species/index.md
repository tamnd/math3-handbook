---
title: Competition and predation
---

In 1934 Gause grew two species of Paramecium in small tubes, first each species by itself and then both together. By itself each species settled at a steady size. Together, one of them died out. This chapter asks when two or more species can live together, and when one of them must lose.

The chapter couples the sizes of several species, so the phase line of Chapter 1 becomes a phase plane, and later a space of three or more dimensions. Each model has a few numbers that decide its fate. For two competitors they are the two numbers $a$ and $b$ that measure how much each species harms the other, compared with the harm that it does to itself. For species on shared food it is the number of kinds of food. For a predator that can be full it is the place of its break-even prey size $\hat x$ relative to the carrying capacity $K$ and to $(K - 1)/2$. For three competitors in a circle it is the sum $\alpha + \beta$. @fig:lvco-four-cases shows the four outcomes for two competitors.

::: figure fig:lvco-four-cases {fig=c23-lvco-four-cases panels=4 width=1.0}
The four cases of @ex:lvco-four-cases with $\rho = 1$. The two lines are the sets where $x' = 0$ and $y' = 0$, and the curves are solutions. (a) $a = 0.5$, $b = 1.5$: the first species wins. (b) $a = 1.5$, $b = 0.5$: the second species wins. (c) $a = b = 0.5$: both live on at $E$. (d) $a = b = 1.5$: the diagonal through the saddle $E$ divides the starts.
:::

## Goals

After this chapter you can:

- find the four outcomes of competition between two species from the numbers $a$ and $b$, and prove which outcome occurs for each positive start;
- prove that every solution of a planar competitive or cooperative system is monotone in the end, and use this to exclude periodic orbits;
- prove that $n$ species that share fewer than $n$ resources in a linear way cannot all persist if they stay bounded, for almost every choice of the death rates, and find the winner on one resource from its break-even level;
- prove that a system of Lotka-Volterra type without an inner equilibrium has no positive limit point, and that solutions that stay between two positive bounds have time averages that tend to the inner equilibrium when the matrix $A$ of the system is invertible;
- build the Lyapunov function $\sum w_i (x_i - x_i^* - x_i^* \ln(x_i/x_i^*))$ and use it for competitors and for a predator with its prey;
- give the full picture of the predator model of Rosenzweig and MacArthur, with the Dulac function for the stable case and the Poincaré-Bendixson theorem for the cycle, and explain the paradox of enrichment;
- follow three competitors in a circle to the inner equilibrium, to a closed orbit, or to a heteroclinic cycle with longer and longer waits.

## Prerequisites

From N4 you need the [[omega-limit-set|limit sets]] of a solution, [[lyapunov-function|Lyapunov functions]] with LaSalle's principle, the linearization at an [[equilibrium-point|equilibrium]] and the [[stable-manifold|stable curve]] of a saddle, the [[dulac-function|Dulac functions]] of the phase plane, and the Poincaré-Bendixson theorem. The [[lotka-volterra-system|Lotka-Volterra system]] of a predator and its prey from N4 is the first example. From N7 you need the separation form of the [[hahn-banach-separation|Hahn-Banach theorem]], and only in $\mathbb{R}^n$. From N2 you need Green's theorem in flux form. Chapter 1 gives the [[logistic-equation|logistic equation]] and the [[carrying-capacity|carrying capacity]].
