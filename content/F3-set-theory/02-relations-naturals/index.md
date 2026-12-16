---
title: Relations, functions and the natural numbers inside ZFC
---

Chapter 1 gave the axioms of ZFC, and every object of the theory is a set. But F1 used more than sets. It used ordered pairs, functions, relations and the natural numbers, and it took each of them as a new kind of object with its own rules. This chapter makes each of them a set. A pair becomes the set $\{\{a\}, \{a, b\}\}$, a function becomes a set of pairs, and the natural numbers become the sets of @fig:zrel-opening: $0 = \emptyset$, and each number is the set of the numbers below it.

::: figure fig:zrel-opening {fig=f3-zrel-opening width=0.85}
The natural number 4 as a set. Each box is a set, and the boxes inside it are its elements. The box 4 holds the boxes 0, 1, 2 and 3, the box 3 holds 0, 1 and 2, and so on down to the box 0, which is empty. So $4 = \{0, 1, 2, 3\}$, and each natural number is the set of the natural numbers below it.
:::

Why do this work? There are two reasons. First, it shows that the axioms are enough: each object of F1 exists in ZFC, so each theorem of F1 is a theorem of ZFC. Second, the constructions of this chapter are the pattern for the rest of the book. The natural numbers of Section 2.4 are the first ordinals of Chapter 3, and the recursion theorem of Section 2.5 grows into the transfinite recursion of Chapter 4.

The chapter goes from pairs to relations and functions, then to the natural numbers with induction, recursion and arithmetic. It ends with the integers, the rationals and the real numbers, each built as a set, and with the same objects in Lean.

## Goals

After this chapter you can:

- define the ordered pair as a set and prove its main property;
- build products, relations, functions and the set $B^A$ of all functions from $A$ to $B$ with the axioms of ZFC;
- tell transitive sets from sets that are not transitive;
- define $\omega$ and the von Neumann natural numbers, and prove statements about them by induction;
- prove the recursion theorem in ZF, and define addition and multiplication by recursion;
- prove that the order of the natural numbers is the relation $\in$;
- describe how $\mathbb{Z}$, $\mathbb{Q}$ and $\mathbb{R}$ are built as sets;
- read pairs, products, functions and natural numbers in Mathlib.

## Prerequisites

You need Chapter 1, in particular the axioms of Sections 1.3 to 1.6. From F1 you need ordered pairs and products (@def:sets-ordered-pair, @def:cartesian-product), functions and relations (F1, Chapters 5 and 6), and induction (F1, Chapter 7). You also need the Peano systems and the recursion theorem of F1, Chapter 11 (@def:peano-system, @thm:recursion-theorem). Section 2.8 uses the Lean of Section 1.8.
