---
title: Definable sets, theories and interpretations
---

Chapter 8 showed that first-order sentences cannot pin down an infinite structure up to isomorphism. This chapter asks what they can do. It looks at three questions. Which sets can a formula define inside one structure? When does a set of axioms decide each sentence, so that the axioms say all that can be said? And how can one structure be built inside another by formulas, so that facts about the second become facts about the first?

The rational numbers with their order give the first example. Any two countable orders that are dense and have no least or greatest element are isomorphic. The proof builds the isomorphism one pair of points at a time. At even steps it takes the next point on the left and finds a partner on the right, and at odd steps it does the same from the right. @fig:dfn-opening shows the first steps. From this fact we get that the axioms of dense orders without endpoints decide each sentence about the order.

::: figure fig:dfn-opening {fig=f2-dfn-opening width=0.95}
The back-and-forth construction between two countable dense orders $A$ and $B$. Each step adds one pair of matched points, numbered in the order in which they are added. Steps 1 and 3 take a new point of $A$ and find a point of $B$ in the same position relative to the points matched before. Steps 2 and 4 go the other way. The lines of the matching never cross, so the map keeps the order.
:::

@sec:dfn-definable defines the sets that a formula defines, and shows that an automorphism keeps them fixed. @sec:dfn-theories introduces deductively closed theories and complete theories. @sec:dfn-categoricity proves Cantor's theorem by back and forth, and Vaught's test, which turns uniqueness of models of one size into completeness. @sec:dfn-ef-games compares two structures by a game, and proves that no sentence says that a finite order has an even number of elements. @sec:dfn-quantifier-elimination removes the quantifiers from each formula about a dense order, by an algorithm. @sec:dfn-interpretations builds the integers in the natural numbers and the complex numbers in the real numbers by formulas. @sec:dfn-ax-grothendieck uses compactness and completeness to prove a theorem about polynomial maps of complex numbers.

## Goals

After this chapter you can:

- find formulas that define sets in a structure, and use automorphisms to show that a set is not definable;
- decide whether a theory is complete, with Vaught's test or with quantifier elimination;
- prove Cantor's theorem on countable dense orders by back and forth;
- play the Ehrenfeucht-Fraïssé game, and use it to show that a property is not first-order;
- remove quantifiers from formulas about dense orders, by hand and with a program;
- read the constructions of the integers and the rationals as interpretations;
- prove the Ax-Grothendieck theorem from facts about finite fields.

## Prerequisites

You need Chapter 8: elementary equivalence (@def:lsk-elementary-equivalence), compactness (@thm:lsk-compactness, @cor:lsk-compactness-consequence), the fields of characteristic $p$ (@prop:lsk-char-p) and models of each infinite size (@cor:lsk-no-fixed-size). From Chapter 5 you need formulas, quantifier depth, satisfaction and isomorphisms (@def:fol-formula, @def:fol-satisfaction, @thm:fol-isomorphism-invariance, @prop:fol-renaming). From Chapter 2 you need the normal forms (@thm:bool-normal-form). From F1 you need [[countable-set|countable sets]], the integers and rationals as classes of pairs (@def:int-pair, @def:rat-pair) and the uncountable set $\mathcal{P}(\mathbb{N})$ (@cor:card-power-nat-uncountable).
