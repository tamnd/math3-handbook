---
title: Measurable cardinals and Scott's theorem
---

Can we measure all subsets of a set? The Lebesgue measure does not measure all sets of real numbers. But perhaps some other set $S$ is so large that each of its subsets gets a measure, with the usual rule for countable unions. This question of measure theory leads to a new kind of cardinal, and then to the end of the axiom $\mathbf{V} = \mathbf{L}$.

The step from one to the other is a construction from model theory. We take an ultrapower, but not of a group or of a field. We take the ultrapower of the whole universe of sets. The result is a transitive class $M$ and a map $j$ from $\mathbf{V}$ into $M$ that keeps every true statement true, and that still moves an ordinal.

@fig:msbl-opening shows the kind of measure from which all this comes.

::: figure fig:msbl-opening {fig=f9-msbl-opening width=0.95}
A measure with the values $0$ and $1$. However we cut the set $\kappa$ into fewer than $\kappa$ parts, exactly one part has measure $1$. Left: a cut into a few parts. Right: we cut the large part again, and again one part is large.
:::

Section 10.1 states Ulam's question and shows why $\omega$ is too small. Section 10.2 defines measurable cardinals and proves that they are inaccessible. Section 10.3 improves the ultrafilter: a normal one makes each coloring of finite sets constant on a large set. Section 10.4 builds the ultrapower of the universe. Section 10.5 turns ultrafilters into embeddings $j : \mathbf{V} \to M$, and embeddings into ultrafilters. Section 10.6 uses such an embedding to prove Scott's theorem. Section 10.7 shows how small $\mathbf{L}$ is next to $\mathbf{V}$ if there is a measurable cardinal. Section 10.8 asks what measurable cardinals say about CH, and looks at the cardinals above them. In Section 10.9 a program finds sets of one color in finite sets.

## Goals

After this chapter you can:

- say what a measurable cardinal is, and prove that it is inaccessible;
- replace a $\kappa$-complete ultrafilter by a normal one, and use it to find homogeneous sets;
- form the ultrapower of $\mathbf{V}$ as a class, and prove Łoś's theorem for it;
- work with an elementary embedding $j : \mathbf{V} \to M$ and find ordinals that it moves;
- prove that $\mathbf{V} \ne \mathbf{L}$ if there is a measurable cardinal;
- prove that then only countably many real numbers are in $\mathbf{L}$;
- explain why measurable cardinals do not decide CH.

## Prerequisites

From F3 you need ultrafilters (@def:club-ultrafilter), diagonal intersections (@def:club-diagonal-intersection), clubs and inaccessible cardinals (@def:cum-inaccessible). From F2 you need Łoś's theorem for sets (@thm:lsk-los) and the Tarski-Vaught test (@thm:lsk-tarski-vaught). From this book you need inner models (@def:absm-inner-model), the class $\mathbf{L}$ (@thm:cstr-minimal) and the condensation lemma (@thm:gchl-condensation). Section 10.8 also needs forcing, mainly Chapter 5 and the two posets of Chapter 6 (@thm:cnch-not-ch, @thm:cnch-force-ch). In the whole chapter the base theory is ZFC.
