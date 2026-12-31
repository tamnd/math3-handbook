---
title: Summary
---

- Two equivalence relations permute exactly when their product is their join (@prop:mlc-join). Permuting relations form a modular lattice, so congruence permutable algebras have modular congruence lattices (@thm:mlc-permutable-modular, @cor:mlc-cp-modular).
- Mal'cev's theorem: a variety is congruence permutable exactly when its free algebra on three generators is, and exactly when it has a term $p$ with $p(x, x, y) \approx y$ and $p(x, y, y) \approx x$ (@thm:mlc-malcev).
- Groups and rings have the Mal'cev term $x - y + z$ (@ex:mlc-groups-rings), Boolean algebras have a lattice term with complements (@ex:mlc-boolean), and quasigroups have a term in the divisions (@prop:mlc-quasigroup, @ex:mlc-latin).
- Hagemann and Mitschke: a variety is $n$-permutable exactly when it has terms $p_0 = x, p_1, \dots, p_n = z$ with $p_i(x, x, y) \approx p_{i+1}(x, y, y)$ (@thm:mlc-hagemann-mitschke). Implication algebras are $3$-permutable and not congruence permutable (@ex:mlc-implication).
- A Mal'cev condition is a sequence of weaker and weaker sets of identities for new symbols (@def:mlc-condition). A variety satisfies a strong condition exactly when its free algebra does, and for $\mathsf{V}(A)$ with $A$ finite this is a finite test (@prop:mlc-condition-satisfied, @ex:mlc-test).
- Day's terms characterize the congruence modular varieties, in two stated directions (@thm:mlc-day).
- An algebra is abelian when it satisfies the term condition. A group is abelian in this sense exactly when it is commutative. Each affine algebra is abelian, and Herrmann's theorem gives the converse in congruence modular varieties (@thm:mlc-herrmann).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\theta \circ \varphi$ | the relational product: $a \mathrel{\theta} b \mathrel{\varphi} c$ for some $b$ | @sec:mlc-permuting |
| $x \backslash y$ | the left division of a quasigroup, the unique $z$ with $xz = y$ | @sec:mlc-malcev |
| $\theta \circ_n \varphi$ | the product of $n$ factors that alternate between $\theta$ and $\varphi$, starting with $\theta$ | @sec:mlc-n-permutable |
| $\mathbf{2}_\to$ | the implication algebra $(\{0, 1\}, \to)$ | @sec:mlc-n-permutable |
| $a \to b$ | the implication $a' \vee b$ on $\{0, 1\}$ | @sec:mlc-n-permutable |
| $s^{*}$ | the term $s$ with each symbol $f_j$ replaced by the term $t_j$ | @sec:mlc-conditions |
