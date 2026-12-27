---
title: Types, saturation and homogeneous models
---

Where on the rational line is the number $\sqrt{2}$? It is not a rational number, but the rational numbers know where it should be. It lies above each rational $q$ with $q^2 < 2$ and below each positive rational $r$ with $r^2 > 2$. Each finite part of this description is true of some rational number, and no rational number satisfies all of it. @fig:mtyp-opening shows the description as a sequence of intervals that close in on the gap.

::: figure fig:mtyp-opening {fig=f8-mtyp-opening width=0.82}
The rational line near $\sqrt{2}$. Each bracket is a condition $q < x < r$ with rational ends, and each finite set of conditions has rational solutions. The conditions together leave only the gap at $\sqrt{2}$. The picture shows six brackets and leaves out the others.
:::

A set of formulas of this kind is a *type*. It describes an element that may be present in a structure or not. The real line fills this gap, and an elementary extension of the rational order fills it too. The real field leaves other gaps open, for example the place of an element that is larger than each integer.

This chapter studies the types of a structure and the structures that fill all their gaps of a given size. These are the *saturated* models. They are large enough to contain each small model of their theory, and they are symmetric enough that each small partial elementary map extends to an automorphism. Later chapters work inside one such model.

Section 7.1 looks at the gaps of the rational line and of the real field. Section 7.2 defines types and shows that each type has a realization in an elementary extension. Section 7.3 makes the set of types into a compact space, and Section 7.4 uses the space to separate types by formulas. Section 7.5 defines saturated models and builds them. Section 7.6 compares saturated, homogeneous and universal models. Section 7.7 builds the big model that later chapters use. Section 7.8 decides which algebraically closed fields and which real orders are saturated. Section 7.9 turns saturation into a test for quantifier elimination and applies it to the order of the integers.

## Goals

After this chapter you can:

1. describe all types over a set in a dense order, in an algebraically closed field and in the real field;
2. prove that a type has a realization in an elementary extension, and work with the space of types;
3. prove that a formula is equivalent to a formula of a given kind by separating types;
4. build saturated models under a hypothesis on cardinals, and prove that they are unique;
5. move between saturated, homogeneous and universal models;
6. work inside a big model, and compute closures by automorphisms;
7. prove quantifier elimination by a back and forth between saturated models.

## Prerequisites

From F2 you need the compactness theorem (@thm:lsk-compactness), [[quantifier-elimination|quantifier elimination]] for dense orders (@thm:dfn-dlo-qe) and Cantor's theorem on countable dense orders (@thm:dfn-cantor). Section 7.3 uses Stone's theorem (@thm:bool-stone). From F3 you need successor cardinals (@thm:cof-successor-regular), the laws of cardinal powers (@prop:crd-power-laws) and transfinite recursion (@thm:tfr-recursion). From Chapter 1 you need diagrams (@prop:mstr-diagram), [[partial-elementary-map|partial elementary maps]] and their extension (@thm:mstr-extend-map), [[elementary-chain|elementary chains]] (@thm:mstr-elementary-chain), small elementary substructures (@thm:mstr-downward) and the [[definable-closure|definable closure]] (@def:mstr-closure). Section 7.8 uses Chapter 5 (@thm:acfm-elimination) and Chapter 6 (@thm:rcfm-tarski, @cor:rcfm-line). Sections 7.4 and 7.9 use Chapter 4 (@thm:qelm-separation, @ex:qelm-empty).
