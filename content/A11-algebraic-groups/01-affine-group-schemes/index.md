---
title: Affine group schemes and Hopf algebras
---

Let $k$ have characteristic $p > 0$. In every field that contains $k$ the equation $x^p = 1$ has only the solution $1$, since $x^p - 1 = (x - 1)^p$. Over $k[\varepsilon]$ with $\varepsilon^2 = 0$ each $1 + c\varepsilon$ is a solution, since $(1 + c\varepsilon)^p = 1 + pc\varepsilon = 1$ (@fig:agsc-opening).

::: figure fig:agsc-opening {fig=a11-agsc-opening width=0.62}
The group $\mu_p$ in characteristic $p$: the one point $1$ over every field, and the points $1 + c\varepsilon$ over $k[\varepsilon]$, drawn as a thick arrow.
:::

The algebra $\mathcal{O}(\mu_p) = k[x]/(x^p - 1)$ sees this direction: $x - 1 \neq 0$, but $(x - 1)^p = 0$. Here a group is a functor on commutative $k$-algebras, with a Hopf algebra of functions. Over an algebraically closed field the points fix the group exactly when it is smooth, and in characteristic $0$ every group of finite type is smooth.

## Goals

After this chapter you can:

- write the Hopf algebras of the classical groups;
- find the Hopf algebra of a kernel and of a Frobenius kernel;
- describe a closed subgroup scheme as the stabilizer of a subspace;
- compute $\operatorname{Lie}(G)$ with its bracket, and decide whether $G$ is smooth;
- pass from a smooth group scheme over $\overline{k}$ to its group of points, and back;
- tell $\mu_p$, $\alpha_p$ and $\mathbb{Z}/p$ apart, and compute Cartier duals.

## Prerequisites

From F14 you need [[affine-group-scheme|affine group schemes]] and [[hopf-algebra|Hopf algebras]] (@sec:tnag-group-schemes), [[comodule|comodules]] (@sec:tnag-representations), and [[grouplike-element|grouplike elements]], [[primitive-element-of-a-coalgebra|primitive elements]] and dual Hopf algebras (F14, Chapter 4). From A7 you need the [[hilbert-nullstellensatz|Nullstellensatz]], Noether normalization, the [[hilbert-samuel-polynomial|Hilbert-Samuel polynomial]] and [[regular-local-ring|regular local rings]]. From G7 you need affine varieties, [[product-of-varieties|products]] and [[smooth-point-variety|smooth points]]. From A9 you need the classical Lie algebras (@sec:lalg-classical).

## Conventions

Here $k$ is any field, $\overline{k}$ is an algebraic closure, and $p$ is the characteristic exponent of $k$. The letter $R$ is a commutative $k$-algebra, and tensor products are over $k$. The group $G$ has the algebra $A = \mathcal{O}(G)$, and $f(g) \in R$ is the value of $f \in A$ at $g \in G(R)$. The counit $\varepsilon$ is the point $e$, so $\varepsilon(f) = f(e)$; from Section 1.5 on we write $f(e)$, and $\varepsilon$ is the element of $k[\varepsilon]$. The right translation by $g$ is $\rho_g = (\mathrm{id} \otimes g) \circ \Delta$, so $(\rho_g f)(x) = f(xg)$. A finitely generated algebra has a countable basis, so each subspace has a complement, and tensor products keep injective maps. No proof uses Zorn's lemma.
