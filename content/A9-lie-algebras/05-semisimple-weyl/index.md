---
title: Semisimple algebras and Weyl's complete reducibility theorem
---

On each module $V(m)$ of $\mathfrak{sl}_2$ from Chapter 2, the element $h$ acts by a diagonal matrix and $e$ by a nilpotent one (@fig:ssla-opening). The matrices depend on the module, but the two types do not. Also, every module of $\mathfrak{sl}_2$ of finite dimension over $\mathbb{C}$ splits into modules $V(m)$ (@prop:sltw-complete-reducibility).

::: figure fig:ssla-opening {fig=a9-ssla-opening width=0.8}
The matrices of $h$ and $e$ on $V(3)$ in the basis $v_0, v_1, v_2, v_3$. The matrix of $h$ is diagonal. The matrix of $e$ has its three nonzero entries above the diagonal, so $e^4 = 0$ there.
:::

This chapter shows that both facts hold for every semisimple Lie algebra over $\mathbb{C}$. Each element is the sum of a semisimple part and a nilpotent part, and every module of finite dimension respects this sum. Every such module is a direct sum of irreducible ones. This second fact is Weyl's theorem, and its proof uses one operator, the Casimir element.

## Goals

After this chapter you can:

- find the abstract Jordan decomposition of an element of a semisimple Lie algebra;
- compute the dual basis of a basis under a trace form, and the Casimir element of a module;
- prove that the Casimir element commutes with the action, and find the number by which it acts on an irreducible module;
- prove Weyl's theorem, first for a submodule of codimension $1$ and then for every submodule;
- show that a representation carries semisimple parts to semisimple parts and nilpotent parts to nilpotent parts;
- prove Whitehead's first lemma, and split a module of $\mathfrak{sl}_2$ into its isotypic components;
- give modules without a complement when one hypothesis of the theorem is missing.

## Prerequisites

From Chapter 1 you need [[lie-module|modules]], [[irreducible-lie-module|irreducible modules]] and [[lie-derivation|derivations]]. From Chapter 2 you need the modules $V(m)$ of $\mathfrak{sl}_2$, which we recall below. From Chapter 3 you need [[semisimple-lie-algebra|semisimple Lie algebras]]. From Chapter 4 you need the [[trace-form|trace form]], the [[killing-form|Killing form]], both criteria of Cartan, and the theorem that all derivations of a semisimple algebra are inner. From A2 you need dual bases (Chapter 3) and the [[jordan-chevalley-decomposition|Jordan-Chevalley decomposition]] (Chapter 5). From A6 you need [[semisimple-module|semisimple modules]] and [[schur-lemma|Schur's lemma]] (Chapter 10).

## Conventions

Every Lie algebra and every module has finite dimension, unless we say otherwise. The field is $\mathbb{C}$ in the main results, and each statement names its field. A module is called trivial when $L$ acts on it as $0$. A complement of a submodule $W$ of $V$ is always a submodule $U$ with $V = W \oplus U$.

For $m \ge 0$, the module $V(m)$ of $\mathfrak{sl}_2$ has the basis $v_0, \dots, v_m$ with $v_i = f^iv_0/i!$ and
$$ hv_i = (m - 2i)v_i, \qquad ev_i = (m - i + 1)v_{i-1}, \qquad fv_i = (i + 1)v_{i+1}, $$ {#eq:ssla-vm}
where $v_{-1} = v_{m+1} = 0$. By @thm:sltw-classification these modules are irreducible, and over $\mathbb{C}$ every irreducible $\mathfrak{sl}_2$-module of finite dimension is isomorphic to exactly one of them. $V(0)$ is the trivial module $\mathbb{C}$, $V(1)$ is $\mathbb{C}^2$, and $V(2)$ is the adjoint module.
