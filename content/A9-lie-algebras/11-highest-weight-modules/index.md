---
title: Highest weight modules
---

Chapter 2 found one irreducible module of $\mathfrak{sl}_2$ for each dimension, and its weights form a chain. For a larger algebra the weights are points in a space of higher dimension. The picture @fig:hwm-opening shows the weights of two modules of $\mathfrak{sl}_3$.

::: figure fig:hwm-opening {fig=a9-hwm-opening width=0.95}
The weights of $\mathbb{C}^3$ on the left, and those of its dual on the right, for $\mathfrak{sl}_3$. Each set is the set of corners of a triangle, and the triangles are opposite. The ring marks the weight at which the vector is killed by $E_{12}$, $E_{23}$ and $E_{13}$.
:::

Each module has one weight that is the highest for a suitable order. This chapter shows that the highest weight determines an irreducible module, and that every linear function on the Cartan subalgebra is the highest weight of one. The modules with a highest weight are quotients of modules that we build from the enveloping algebra. Most of these have infinite dimension.

## Goals

After this chapter you can:

- find the highest weight vectors of a module and the submodules that they generate;
- describe the weights of a highest weight module, and prove that it has one irreducible quotient;
- construct the Verma module of a weight and give a basis of it;
- compute the dimensions of its weight spaces with the partition function;
- find all submodules of the Verma modules of $\mathfrak{sl}_2$;
- state which maps exist between the Verma modules of a semisimple algebra.

## Prerequisites

From Chapter 2 you need the irreducible modules $V(m)$ of $\mathfrak{sl}_2$, [[primitive-vector|primitive vectors]] and the formulas @eq:sltw-action. From Chapter 5 you need Weyl's theorem (@thm:ssla-weyl). Chapter 6 gives the [[cartan-subalgebra|Cartan subalgebra]] $H$, the [[weight-space|weight spaces]], the [[root-space-decomposition|root space decomposition]] and the [[coroot|coroots]]. Chapter 7 gives the simple roots and the positive roots. From Chapter 10 you need the [[universal-enveloping-algebra|universal enveloping algebra]] and the [[pbw-theorem|PBW theorem]]. A6 supplies [[tensor-product|tensor products]] over a ring that need not be commutative.

## Conventions

All vector spaces are over $\mathbb{C}$. The letter $\mathfrak{g}$ is a [[semisimple-lie-algebra|semisimple Lie algebra]] of finite dimension, and $\mathfrak{g} \neq 0$. We write $\mathfrak{g}$ and not $L$, because $L(\lambda)$ will be a module. We fix a Cartan subalgebra $H$ with the roots $\Phi \subseteq H^*$ and the root spaces $L_\alpha$. The coroot of a root $\alpha$ is $h_\alpha \in H$. We fix a base $\Delta = \{\alpha_1, \dots, \alpha_\ell\}$ of $\Phi$ (@def:rsys-base), with the set $\Phi^+$ of the positive roots (@def:rsys-positive). For $\mathfrak{sl}_n$, $H$ is the set of the diagonal matrices of trace $0$, and $\varepsilon_i$ gives the $i$-th diagonal entry. There $\alpha_i = \varepsilon_i - \varepsilon_{i+1}$, and the positive roots are the $\varepsilon_i - \varepsilon_j$ with $i < j$.

Modules may have infinite dimension. For a $\mathfrak{g}$-module $V$ and $\mu \in H^*$ we put $V_\mu = \{v \in V : hv = \mu(h)v \text{ for all } h \in H\}$. We call $\mu$ a weight of $V$ if $V_\mu \neq 0$, and $\dim V_\mu$ is its multiplicity. When $\dim V$ is finite, this agrees with @def:rtsp-weight and @def:rtsp-weight-space.
