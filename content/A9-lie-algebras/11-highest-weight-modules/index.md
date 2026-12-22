---
title: Highest weight modules
---

Chapter 2 found one irreducible module of $\mathfrak{sl}_2$ for each dimension, and its weights form a chain. For a larger algebra the weights are points in a space of higher dimension. The picture @fig:hwm-opening shows the weights of two modules of $\mathfrak{sl}_3$.

::: figure fig:hwm-opening {fig=a9-hwm-opening width=0.95}
The weights of $\mathbb{C}^3$ on the left, and those of its dual on the right, for $\mathfrak{sl}_3$. Each set is the set of corners of a triangle, and the triangles are opposite. The ring marks the weight at which the vector is killed by $E_{12}$, $E_{23}$ and $E_{13}$.
:::

Each module has one weight that is the highest for a suitable order. This chapter shows that the highest weight determines an irreducible module, and that every linear function on the Cartan subalgebra is the highest weight of one. The dimension is finite exactly when the highest weight has integer values $\geq 0$ on the simple coroots. We build all these modules as quotients of modules from the enveloping algebra. The modules from the enveloping algebra all have infinite dimension.

## Goals

After this chapter you can:

- compute with the weight lattice, the fundamental weights and the orbits of the Weyl group;
- find the highest weight vectors of a module and the submodules that they generate;
- describe the weights of a highest weight module, and prove that it has one irreducible quotient;
- construct the Verma module of a weight and find a basis and the multiplicities;
- prove that the irreducible modules of finite dimension belong to the dominant weights;
- find the weights of $L(\lambda)$ and its dual, for $\mathfrak{sl}_n$ and in rank two;
- find all submodules of the Verma modules of $\mathfrak{sl}_2$, and state which maps exist between Verma modules.

## Prerequisites

From Chapter 2 you need the irreducible modules $V(m)$ of $\mathfrak{sl}_2$, [[primitive-vector|primitive vectors]] and the formulas @eq:sltw-action. From Chapter 5 you need Weyl's theorem (@thm:ssla-weyl). Chapter 6 gives the [[cartan-subalgebra|Cartan subalgebra]] $H$, the [[weight-space|weight spaces]], the [[root-space-decomposition|root space decomposition]] and the [[coroot|coroots]]. Chapter 7 gives the simple roots, the positive roots and the root lattice $Q$, and Chapter 8 gives the [[weyl-group|Weyl group]] $W$ and its orbits. From Chapter 10 you need the [[universal-enveloping-algebra|universal enveloping algebra]] and the [[pbw-theorem|PBW theorem]]. A6 supplies [[tensor-product|tensor products]] over a ring that need not be commutative, and A2 supplies the exterior powers.

## Conventions

All vector spaces are over $\mathbb{C}$. The letter $\mathfrak{g}$ is a [[semisimple-lie-algebra|semisimple Lie algebra]] of finite dimension, and $\mathfrak{g} \neq 0$. We fix a Cartan subalgebra $H$ with the roots $\Phi \subseteq H^*$ and the root spaces $L_\alpha$. The coroot of a root $\alpha$ is $h_\alpha \in H$. We fix a base $\Delta = \{\alpha_1, \dots, \alpha_\ell\}$ of $\Phi$ (@def:rsys-base), with the set $\Phi^+$ of the positive roots (@def:rsys-positive). For $\mathfrak{sl}_n$, $H$ is the set of the diagonal matrices of trace $0$, and $\varepsilon_i$ gives the $i$-th diagonal entry. There $\alpha_i = \varepsilon_i - \varepsilon_{i+1}$, and the positive roots are the $\varepsilon_i - \varepsilon_j$ with $i < j$.

Modules may have infinite dimension. For a $\mathfrak{g}$-module $V$ and $\mu \in H^*$ we put $V_\mu = \{v \in V : hv = \mu(h)v \text{ for all } h \in H\}$. We call $\mu$ a weight of $V$ if $V_\mu \neq 0$, and $\dim V_\mu$ is its multiplicity.
