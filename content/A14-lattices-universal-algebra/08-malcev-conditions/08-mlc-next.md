---
title: "Where Mal'cev conditions go"
---

This section states results and links without proofs.

A strong Mal'cev condition $(f_1, \dots, f_r; \Sigma)$ defines a variety $\mathcal{U}$ in the symbols $f_j$. A variety $\mathcal{V}$ satisfies the condition exactly when we can choose terms of $\mathcal{V}$ for the $f_j$ that make each member of $\mathcal{V}$ a member of $\mathcal{U}$. One then says that $\mathcal{U}$ is *interpretable* in $\mathcal{V}$. Lipparini explains Day's terms from Jónsson's terms in this way [@lipparini2024, p. 5]. Interpretability orders the varieties up to a natural equivalence, and the classes form the lattice of interpretability types of García and Taylor [@lipparini2024, p. 62; @garciataylor1984]. This book did not open their memoir.

Chapter 9 studies the varieties with distributive congruence lattices. Their Mal'cev condition uses the terms of Jónsson. A variety that is congruence distributive and congruence permutable is *arithmetical*, and Pixley found one term for it. Boolean algebras have such a term, and the identity $p(x, y, x) \approx x$ of @ex:mlc-boolean is part of it. Chapter 10 studies clones, the sets of all term operations of algebras, and the maps between them. These maps carry terms that satisfy a strong Mal'cev condition to terms that satisfy it.

The proof of @thm:mlc-herrmann uses the commutator of two congruences. In a group it is the commutator of two normal subgroups. Freese and McKenzie develop it for congruence modular varieties [@freesemckenzie1987], and Kearnes and Kiss study weaker conditions [@kearneskiss2013]. Lipparini studies how long the chains of terms must be, for example for Day's terms [@lipparini2024] and in Mitschke's theorem [@lipparini2022]. Volume A22, Constraint Satisfaction, takes up the algebra of Chapters 8 to 10.

Mathlib has, at commit fc4f59e577f, the product of relations `Relation.Comp`, normal subgroups `Subgroup.Normal`, and modular lattices `IsModularLattice`. It has instances for submodules and for the subgroups of a commutative group. This book found no Mal'cev term and no Mal'cev condition in Mathlib on 2026-12-31 [@mathlib2026].

::: check chk:mlc-next

1. Is the variety of Boolean algebras $n$-permutable for some $n$?
2. Name a variety that is congruence modular and not congruence permutable.
:::
