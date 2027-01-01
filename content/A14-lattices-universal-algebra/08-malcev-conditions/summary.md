---
title: Summary
---

- Two equivalence relations permute exactly when their product is their join (@prop:mlc-join). Permuting relations form a modular lattice, so congruence permutable algebras have modular congruence lattices (@thm:mlc-permutable-modular, @cor:mlc-cp-modular).
- Mal'cev's theorem: a variety is congruence permutable exactly when its free algebra on three generators is. This holds exactly when it has a term $p$ with $p(x, x, y) \approx y$ and $p(x, y, y) \approx x$ (@thm:mlc-malcev).
- Groups have the Mal'cev term $xy^{-1}z$, and rings and modules have $x - y + z$ (@ex:mlc-groups-rings). Boolean algebras have a lattice term with complements (@ex:mlc-boolean), and quasigroups have a term in the divisions (@prop:mlc-quasigroup, @ex:mlc-latin).
- Hagemann and Mitschke: a variety is $n$-permutable exactly when it has terms $p_0 = x, p_1, \dots, p_n = z$ with $p_i(x, x, y) \approx p_{i+1}(x, y, y)$ (@thm:mlc-hagemann-mitschke). Implication algebras are $3$-permutable and not congruence permutable (@ex:mlc-implication).
- A Mal'cev condition is a sequence of weaker and weaker sets of identities for new symbols (@def:mlc-condition). A variety satisfies a strong condition exactly when the identities hold in its free algebra for some choice of terms. For $\mathsf{V}(A)$ with $A$ finite this is a finite test (@prop:mlc-condition-satisfied, @ex:mlc-test).
- Day terms characterize the congruence modular varieties (@def:mlc-day-terms, @thm:mlc-day). The proof uses the shifting lemma (@prop:mlc-shifting).
- An algebra is abelian when it satisfies the term condition. A group is abelian in this sense exactly when it is commutative. Each affine algebra is abelian, and Herrmann's theorem gives the converse in congruence modular varieties (@thm:mlc-herrmann).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\theta \circ \varphi$ | the relational product: $a \mathrel{\theta} b \mathrel{\varphi} c$ for some $b$ | @sec:mlc-permuting |
| $x \backslash y$ | the left division of a quasigroup, the unique $z$ with $xz = y$ | @sec:mlc-malcev |
| $x / y$ | the right division of a quasigroup, the unique $w$ with $wy = x$ | @sec:mlc-malcev |
| $\theta \circ_n \varphi$ | the product of $n$ factors that alternate between $\theta$ and $\varphi$, starting with $\theta$ | @sec:mlc-n-permutable |
| $\mathbf{2}_\to$ | the implication algebra $(\{0, 1\}, \to)$ | @sec:mlc-n-permutable |
| $a \to b$ | the implication $a' \vee b$ on $\{0, 1\}$ | @sec:mlc-n-permutable |
| $s^{*}$ | the term that we get from $s$ when we put the term $t_j$ in place of each symbol $f_j$ | @sec:mlc-conditions |
