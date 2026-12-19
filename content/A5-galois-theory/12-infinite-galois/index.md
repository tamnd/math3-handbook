---
title: Infinite Galois theory
---

Chapter 5 found one field $\mathbb{F}_{p^n}$ for each $n$, with $\mathbb{F}_{p^m} \subseteq \mathbb{F}_{p^n}$ exactly when $m \mid n$. Put all of them together and the result is a field $\overline{\mathbb{F}}_p$ of infinite degree over $\mathbb{F}_p$. Each of its automorphisms restricts to a power $\operatorname{Fr}^{a_n}$ of the Frobenius on each $\mathbb{F}_{p^n}$. The exponents $a_n \in \mathbb{Z}/n$ must agree whenever one level lies inside another.

For $n \mid 24$ the fields form the lattice of @fig:igal-opening. The automorphism group is not $\mathbb{Z}$, the powers of the Frobenius. It is a larger group $\widehat{\mathbb{Z}}$ of compatible sequences, and it is uncountable. One of its elements is the identity on $\mathbb{F}_{p^{2^j}}$ for every $j$, and the Frobenius on $\mathbb{F}_{p^m}$ for every odd $m$.

::: figure fig:igal-opening {fig=a5-igal-opening width=0.95}
The subfields $\mathbb{F}_{p^n}$ of $\overline{\mathbb{F}}_p$ for the divisors $n$ of 24, joined when one field lies in the next with prime degree. The height of each field grows with $n$. Short dotted stubs leave the lattice toward $\mathbb{F}_{p^9}$, $\mathbb{F}_{p^{16}}$, $\mathbb{F}_{p^{18}}$, $\mathbb{F}_{p^{36}}$, $\mathbb{F}_{p^{48}}$, $\mathbb{F}_{p^{72}}$ and the rest of $\overline{\mathbb{F}}_p$. The degrees on the edges are 2 and 3.
:::

The chapter first builds $\overline{\mathbb{F}}_p$ and finds its automorphisms. Then it defines inverse limits and profinite groups, of which $\widehat{\mathbb{Z}}$ and the $p$-adic integers $\mathbb{Z}_p$ are the first examples. Every Galois extension, finite or not, has a profinite Galois group. The Krull topology on it decides which subgroups correspond to fields. Krull's fundamental theorem matches the closed subgroups with the intermediate fields.

Two families over $\mathbb{Q}$ show the theorem at work. The roots of unity of $p$-power order give the group $\mathbb{Z}_p^\times$, and all roots of unity give $\widehat{\mathbb{Z}}^\times$. The square roots of all primes give a product of countably many copies of $\mathbb{Z}/2$. It has uncountably many subgroups of index 2, but only countably many quadratic fields. The last section names the absolute Galois group $G_K$, which the books on number theory study.

## Goals

After this chapter you can:

- build $\overline{\mathbb{F}}_p$ as a union of finite fields, and count the irreducible polynomials of each degree over $\mathbb{F}_p$;
- compute with compatible sequences in $\widehat{\mathbb{Z}}$ and $\mathbb{Z}_p$, and find an element of $\widehat{\mathbb{Z}}$ that is not an integer;
- identify $\operatorname{Gal}(\overline{\mathbb{F}}_p/\mathbb{F}_p)$ with $\widehat{\mathbb{Z}}$, with the Frobenius as a topological generator;
- write an infinite Galois group as an inverse limit of finite ones, and decide whether a subgroup is open or closed in the Krull topology;
- state the fundamental theorem for infinite Galois extensions, and find the fixed field of a subgroup and the closure of a subgroup;
- describe $\operatorname{Gal}(\mathbb{Q}(\zeta_{p^\infty})/\mathbb{Q})$ as $\mathbb{Z}_p^\times$ and $\operatorname{Gal}(\mathbb{Q}^{\mathrm{ab}}/\mathbb{Q})$ as $\widehat{\mathbb{Z}}^\times$;
- explain why $\operatorname{Gal}(\mathbb{Q}(\sqrt 2, \sqrt 3, \sqrt 5, \dots)/\mathbb{Q})$ has subgroups of index 2 that fix only $\mathbb{Q}$.

## Prerequisites

From Chapter 5 you need the finite fields, their subfields (@thm:ffld-subfields) and the [[frobenius-automorphism|Frobenius automorphism]] (@thm:ffld-galois-cyclic). From Chapter 6 you need the [[galois-group|Galois group]], [[galois-extension|Galois extensions]] (@thm:ftgt-galois-equiv) and the [[galois-correspondence|fundamental theorem]] (@thm:ftgt-fundamental). From Chapter 7 you need the [[cyclotomic-field|cyclotomic fields]] (@thm:cycl-galois-group) and the [[kronecker-weber-theorem|Kronecker-Weber theorem]]. From Chapter 2 you need the extension of isomorphisms to splitting fields (@thm:splf-extension) and the uniqueness of splitting fields (@thm:splf-uniqueness). From Chapter 11 you need the [[algebraic-closure|algebraic closure]] (@thm:aclo-existence, @thm:aclo-uniqueness), though @sec:igal-closure-fp builds $\overline{\mathbb{F}}_p$ by hand. From A3 you need the structure of $(\mathbb{Z}/p^k)^\times$ (@prop:fab-units-structure), and from A4 the [[chinese-remainder-theorem|Chinese remainder theorem]] (@cor:rcrt-f1). From F1 you need [[countable-set|countable]] and [[uncountable-set|uncountable sets]] (@thm:cantor-diagonal). From A2 you need [[zorns-lemma|Zorn's lemma]] and the existence of a basis (@thm:fld-basis-exists), in a remark of @sec:igal-krull and in @sec:igal-square-roots.
