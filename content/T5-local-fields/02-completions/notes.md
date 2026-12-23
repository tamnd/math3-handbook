---
title: Notes
---

## History

Hensel wrote numbers as series in powers of a prime in 1897, and the model was the expansion of a function at a point [@hensel1897]. His book of 1908 works with such series throughout [@hensel1908]. There the series come first, and a size is read from them. Kürschák turned this around [@kurschak1913]. He defined an absolute value on an arbitrary field and completed the field with it, as Cantor had done for the real numbers. The proof of @lem:padl-completion follows this path.

In 1907 Hahn studied ordered groups in which the axiom of Archimedes fails, and wrote their elements as sums over well-ordered sets [@hahn1907]. The fields of @exr:lcmp-rational-exponents grew from this idea.

Why do number fields and finite extensions of $\mathbb{F}_q(t)$ share a name? Artin and Whaples showed that the product formula, with one condition on a place, characterizes them together with function fields over other fields of constants [@artinwhaples1945]. Among these fields the global fields are the ones whose nonarchimedean completions have finite residue fields.

## Where it goes

Chapter 3 lifts factorizations from the residue field to $\mathcal{O}_K$, by the step from $n$ to $n + 1$ digits that opened this chapter. Chapter 4 studies the groups $U_K^{(n)}$ and proves that each local field is a finite extension of $\mathbb{Q}_p$ or a field $\mathbb{F}_q((t))$. T6 takes all completions $F_v$ of a global field at once.

In Mathlib [@mathlib2026] the completion of a field is `UniformSpace.Completion`, and formal Laurent series are `LaurentSeries`. @thm:lcmp-locally-compact is close to the lemma `Valued.integer.properSpace_iff_completeSpace_and_isDiscreteValuationRing_integer_and_finite_residueField`, which speaks of the ring of integers. The class `IsNonarchimedeanLocalField` is the definition of a local field.

## Other books

[@cassels1986, Chapters 2 and 4] treats completions and series in a similar order, with many exercises. [@serre1979, Chapters I and II] starts from discrete valuation rings and is short and complete. [@neukirch1999, Chapter II] has completions in Section 4 and local fields in Section 5.
