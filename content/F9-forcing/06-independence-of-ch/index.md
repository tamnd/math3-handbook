---
title: "Cohen: the independence of CH"
---

How many real numbers are there? Cantor proved that there are more than $\aleph_0$, and he believed that the next cardinal, $\aleph_1$, is the answer. This is the continuum hypothesis, CH. Gödel's model $\mathbf{L}$ in Chapter 3 shows that ZFC cannot refute it. Can ZFC prove it? In 1963 Paul Cohen showed that it cannot. This chapter gives his proof. The plan is to add $\aleph_2$ new reals to a model. Why is this not enough by itself, and what makes it work?

::: figure fig:cnch-opening {fig=f9-cnch-opening width=0.95}
A table with $\omega_2$ rows and $\omega$ columns. A condition decides finitely many entries, here nine. The generic filter fills the table, and each row becomes a new real. The two marked entries show that the condition makes two of the rows different.
:::

@fig:cnch-opening shows the object that we add. It is a table of zeros and ones, and no part of the plan is difficult to say. The difficulty is in the word "$\aleph_2$". The larger model could have a new map that makes the $\aleph_2$ of the old model small. Then the many new reals would prove nothing.

Section 6.1 fills the table and names the danger. Section 6.2 proves a theorem on finite sets, the Δ-system lemma. It gives a property of the poset, the countable chain condition. Section 6.3 shows that such a poset leaves all cardinals as they are. Section 6.4 puts the parts together: ZFC proves neither CH nor its negation. This is the milestone of the volume. Section 6.5 computes the continuum of the new model exactly. Section 6.6 goes the other way and forces CH, with countable conditions. Section 6.7 studies the extension by one new real, and what it does to the old reals. Section 6.8 builds a model of ZF in which the axiom of choice is false. Section 6.9 lets a program check the finite parts.

## Goals

After this chapter you can:

- add any number of reals to a countable transitive model, and prove that they are different and new;
- find Δ-systems, and prove the countable chain condition for finite partial functions;
- prove that a poset with the countable chain condition preserves cardinals and cofinalities;
- prove that CH is independent of ZFC, and say exactly what this means and what it does not mean;
- compute $2^{\aleph_0}$ in an extension by counting nice names;
- force CH without adding a real;
- decide if a property of a real excludes Cohen reals, and prove that the old reals become a set of measure zero;
- use automorphisms of a poset to build a model of ZF without the axiom of choice.

## Prerequisites

From Chapter 4 you need the posets $\operatorname{Fn}(I, J)$ and $\operatorname{Fn}(I, J, \kappa)$ (@def:fpos-fn), dense sets, and the function of a generic filter (@prop:fpos-generic-function). From Chapter 5 you need names, the forcing theorem (@thm:fnam-truth, @thm:fnam-definability), the axioms in $M[G]$ (@thm:fnam-zfc) and the step from models to consistency (@thm:fnam-consistency). Section 6.5 and Section 6.6 also use Section 5.7. From Chapter 3 you need only the result @thm:gchl-consistency. Section 6.7 uses the space $2^\omega$ of Section 4.5, and Section 6.8 the automorphisms of Section 4.8. From F3 you need cardinals and cofinality: the union bound (@thm:crd-union-bound), König's theorem (@thm:cof-konig) and Hausdorff's formula (@thm:cof-hausdorff).
