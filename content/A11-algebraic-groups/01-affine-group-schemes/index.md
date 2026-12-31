---
title: Affine group schemes and Hopf algebras
---

Let $k$ be a field of characteristic $p > 0$. The equation $x^p = 1$ has only the solution $x = 1$ in every field that contains $k$, since $x^p - 1 = (x - 1)^p$. Now solve it in the ring $k[\varepsilon]$ with $\varepsilon^2 = 0$. Every element $1 + c\varepsilon$ with $c \in k$ is a solution, because $(1 + c\varepsilon)^p = 1 + pc\varepsilon = 1$. So the group $\mu_p$ of the $p$-th roots of unity has one point over each field, and a whole line of points over $k[\varepsilon]$ that sit on top of this one point (@fig:agsc-opening).

::: figure fig:agsc-opening {fig=a11-agsc-opening width=0.62}
The group $\mu_p$ in characteristic $p$. Over every field it has the one point $1$. Over $k[\varepsilon]$ it has the points $1 + c\varepsilon$ for all $c \in k$, and they form the thick arrow: a tangent direction at a group with one point.
:::

The points over fields do not see this direction. The algebra $\mathcal{O}(\mu_p) = k[x]/(x^p - 1)$ sees it: the element $x - 1$ is not $0$, but its $p$-th power is $0$. In this chapter a group is a functor $R \mapsto G(R)$ on all commutative $k$-algebras, and its algebra of functions is a Hopf algebra. We write the Hopf algebras of the classical groups, and we compute the Lie algebra as the kernel of $G(k[\varepsilon]) \to G(k)$. We find when the points over an algebraically closed field determine the group. This happens exactly for the smooth groups, and by the theorem of Cartier every group of finite type in characteristic $0$ is smooth.

## Goals

After this chapter you can:

- write the Hopf algebras of $\mathbb{G}_a$, $\mathbb{G}_m$, $\mu_n$, $\alpha_p$, $\mathrm{GL}_n$, $\mathrm{SL}_n$, $\mathrm{Sp}_{2n}$ and the orthogonal groups, with $\Delta$, $\varepsilon$ and $S$ on the generators;
- find the Hopf algebra of a kernel and of a Frobenius kernel, and compute its dimension;
- embed a representation in the regular representation, and describe a closed subgroup scheme as the stabilizer of a subspace;
- compute $\operatorname{Lie}(G)$ as the kernel of $G(k[\varepsilon]) \to G(k)$, with its bracket;
- decide whether a group scheme is smooth by comparing $\dim \operatorname{Lie}(G)$ with the dimension of $\mathcal{O}(G)$, and prove the theorem of Cartier;
- pass from a smooth group scheme over an algebraically closed field to its group of points, and back;
- tell $\mu_p$, $\alpha_p$ and $\mathbb{Z}/p$ apart, and compute Cartier duals.

## Prerequisites

From F14 you need [[affine-group-scheme|affine group schemes]] as functors and as [[hopf-algebra|Hopf algebras]] (@sec:tnag-group-schemes), and representations as [[comodule|comodules]] (@sec:tnag-representations). You also need [[grouplike-element|grouplike elements]], [[primitive-element-of-a-coalgebra|primitive elements]] and the dual of a finite-dimensional Hopf algebra (F14, Chapter 4). From A7 you need the [[hilbert-nullstellensatz|Nullstellensatz]] and Noether normalization (Chapter 6), integral extensions (Chapter 5), the [[hilbert-samuel-polynomial|Hilbert-Samuel polynomial]] (Chapter 9) and [[regular-local-ring|regular local rings]] (Chapter 11). From G7 you need affine varieties, [[product-of-varieties|products]], tangent spaces and [[smooth-point-variety|smooth points]]. From A9 you need the classical Lie algebras (@sec:lalg-classical).

## Conventions

In this chapter $k$ is any field, $\overline{k}$ is an algebraic closure of $k$, and $p$ is the characteristic exponent of $k$. The letter $R$ is a commutative $k$-algebra, and tensor products are over $k$. An affine group scheme $G$ has the algebra $A = \mathcal{O}(G)$, and as in F14 we write $f(g) \in R$ for the value of $f \in A$ at a point $g \in G(R)$. The counit $\varepsilon$ of $A$ is the neutral element $e$ of $G(k)$, so $\varepsilon(f) = f(e)$. From Section 1.5 on we write $f(e)$, and the letter $\varepsilon$ is the element of $k[\varepsilon]$ with $\varepsilon^2 = 0$.

A point $g \in G(R)$ acts on functions by right translation, $(\rho_g f)(x) = f(xg)$, and by left translation, $(\lambda_g f)(x) = f(g^{-1}x)$. In terms of the Hopf algebra, $\rho_g = (\mathrm{id} \otimes g) \circ \Delta$. A finitely generated algebra has a countable spanning set of monomials, so each subspace of it has a complement. Hence tensoring with any vector space keeps the injective maps between such spaces. We use this without comment, and no proof in this chapter uses Zorn's lemma.
