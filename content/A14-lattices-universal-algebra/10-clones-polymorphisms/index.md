---
title: "Clones, polymorphisms and Taylor's theorem"
---

A few operations on a set define many more by composition. On $\{0, 1\}$, conjunction and negation define every operation, while conjunction and disjunction define only monotone ones. The operations that a set defines form a clone. Each algebra has a clone, the set of its term operations, and this clone holds the free algebras of the variety that the algebra generates. Clones have a second description, by the relations that their members preserve. Maps between clones compare varieties and carry Mal'cev conditions from one variety to another. With these tools the chapter proves Taylor's theorem. An idempotent algebra has a Taylor term exactly when no map of a weak kind goes from its clone to the projection clone on $\{0, 1\}$. The chapter ends with the maximal and minimal clones on finite sets. @fig:cln-opening shows the clones of the first paragraph in three variables.

::: figure fig:cln-opening {fig=a14-cln-opening width=0.6}
The ternary operations on $\{0, 1\}$ that three sets of operations define. Conjunction by itself defines $7$ of them, conjunction and disjunction define $18$, and conjunction and negation define all $256$.
:::

## Goals

After this chapter you can:

- decide whether a set of operations is a clone, and compute the clone that a set generates, one arity at a time;
- read the free algebras of a variety $\mathsf{V}(A)$ off the clone of term operations of $A$, and test two algebras for term equivalence;
- pass from operations to relations with $\operatorname{Inv}$, and from relations to operations with $\operatorname{Pol}$;
- decide with clone homomorphisms whether one algebra lies in the variety of another, and carry strong Mal'cev conditions along them;
- prove Taylor's theorem for idempotent algebras, by star composition and by compactness;
- prove that each clone on a finite set other than the clone of all operations lies in a maximal clone, and read Rosenberg's list of the maximal clones.

## Prerequisites

From F2 you need [[boolean-function|Boolean functions]] and [[functionally-complete-set|functionally complete sets]] (@thm:bool-functional-completeness), Boolean rings (@prop:bool-ring), and [[first-order-interpretation|interpretations]] (@def:dfn-interpretation). From F3 you need [[set-ultrafilter|ultrafilters]] and the ultrafilter lemma (@thm:club-ultrafilter-exists). From G1 you need Tychonoff's theorem (@thm:tych-tychonoff) and compactness by the [[finite-intersection-property|finite intersection property]] (@thm:tcpt-fip). From Chapter 1 you need [[closure-operator|closure operators]], [[algebraic-closure-operator|algebraic closure operators]] and [[algebraic-lattice|algebraic lattices]] (@thm:ltc-algebraic-lattice), and [[polarity|polarities]] (@thm:ltc-polarity). From Chapter 6 you need algebras, subuniverses and the isomorphism theorems (@def:alc-subalgebra, @thm:alc-isomorphism). From Chapter 7 you need [[term-operation|term operations]], [[variety-of-algebras|varieties]], [[relatively-free-algebra|free algebras]] and Birkhoff's theorem (@def:hsp-term-operation, @thm:hsp-birkhoff). From Chapter 8 you need [[malcev-condition|strong Mal'cev conditions]] (@def:mlc-condition), [[malcev-term|Mal'cev terms]] and [[day-terms|Day terms]] (@thm:mlc-day). From Chapter 9 you need [[majority-term|majority terms]], [[near-unanimity-term|near-unanimity terms]] and the theorem of Baker and Pixley (@thm:jns-baker-pixley).
