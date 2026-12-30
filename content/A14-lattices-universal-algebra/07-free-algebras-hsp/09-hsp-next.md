---
title: Where identities go
---

This section states results and links without proofs.

A *quasi-identity* is an implication $s_1 \approx t_1 \wedge \dots \wedge s_n \approx t_n \to s \approx t$. The torsion-free groups are the groups that satisfy the quasi-identities $x^n \approx 1 \to x \approx 1$ for $n \geq 1$, where $x^n$ is the product of $n$ copies of $x$. A *quasivariety* is a class closed under isomorphic copies, subalgebras and reduced products that contains the one-element algebras. A class is the class of the models of a set of quasi-identities exactly when it is a quasivariety [@burrissankappanavar1981, Chapter V, Definition 2.24 and Theorem 2.25, pp. 219-220]. Volume F8 treats reduced products and ultraproducts.

In this paragraph all languages are finite. A class has a *finite basis* when a finite set of identities has the same models as its equational theory. Let $A$ be an algebra, and let $X$ be a finite set of variables. A finite basis of the identities of $A$ over $X$ is a finite set $\Sigma$ of these identities such that $\operatorname{Mod} \Sigma$ satisfies all identities of $A$ over $X$. Birkhoff proved that a finite algebra has such a basis for each finite $X$ [@burrissankappanavar1981, Chapter V, Theorem 4.2, pp. 227-228]. Lyndon showed in 1951 that each two-element algebra has a finite basis. In 1954 he gave an algebra with seven elements that has none [@lyndon1954b; @burrissankappanavar1981, Chapter V, Section 4, p. 227; @drensky2026, p. 11]. Oates and Powell proved in 1964 that each finite group has a finite basis [@oatespowell1964], as Drensky reports [@drensky2026, p. 16]. Tarski asked for an algorithm that decides whether a finite algebra has a finite basis. McKenzie proved that no such algorithm exists [@mckenzie1996], as Drensky reports [@drensky2026, p. 6].

Chapter 8 asks which identities of a variety make the congruences of its algebras behave well, for example permute. The free algebras of this chapter are its main tool.

Mathlib has, at commit fc4f59e577f, the terms of a first-order language with their values, the models of a theory, and free groups and free abelian groups with their universal properties. The `lean=` notes of this chapter give the names. This book found no varieties of algebras, no HSP theorem and no equational logic in Mathlib on 2026-12-29 [@mathlib2026].

::: check chk:hsp-next

1. Is the class of the torsion-free groups closed under products? Under subgroups?
2. Give a finite basis for the identities of the group $\mathbb{Z}/2$, using @ex:hsp-exponent-two.
:::
