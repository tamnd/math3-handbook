---
title: Notes
---

## History

Georg Cantor created the theory of sets between 1874 and 1897. He came to it from a question about the convergence of trigonometric series, which led him to study sets of points of the line and to compare infinite sets. His last account of the theory opens with a description of a set: a collection of definite and separate objects of our intuition or our thought into a whole [@cantor1895]. Our @def:set is close to it. Chapter 10 tells how Cantor compared infinite sets.

The laws of @sec:set-algebra are older than the theory of sets. George Boole wrote the laws of "and", "or" and "not" in 1847 and 1854 as an algebra of classes, and Augustus De Morgan stated the laws that carry his name in the same years. John Venn drew the classes of such an algebra as overlapping closed curves in 1880 [@venn1880]. He also showed how to draw four and more classes with curves that are not circles.

Gottlob Frege built arithmetic on logic in his "Basic Laws of Arithmetic", whose first volume appeared in 1893. His system allowed a set for every property. In June 1902, as the second volume was in print, Bertrand Russell wrote to him with the contradiction of @thm:russell. Frege answered within days that the letter had shaken the ground on which he meant to build arithmetic. Both letters are translated in van Heijenoort's source book [@vanheijenoort1967, pages 124 to 128]. Ernst Zermelo found the same contradiction on his own, a little before Russell. In 1908 he gave the first list of axioms for sets, with the axiom of separation of @sec:russell-paradox [@zermelo1908]. The axioms that most mathematicians use today, the Zermelo-Fraenkel axioms, extend his list.

In the same year 1908 Russell published his theory of types, the other answer of @sec:russell-paradox. Through the work of Alonzo Church in 1940 and many later authors, it led to the type theories of modern proof assistants such as Lean.

## Where it goes

Every later chapter of this volume uses sets. Chapter 5 defines a function from $A$ to $B$ as a subset of $A \times B$ with one pair for each element of $A$. Chapter 6 defines a relation as any subset of $A \times B$, and an equivalence relation cuts a set into disjoint classes whose union is the whole set. Chapter 7 proves @prop:sets-power-set-size by induction. Chapter 10 compares the sizes of infinite sets and proves Cantor's theorem, $\mathcal{P}(A)$ is larger than $A$, with the diagonal of @fig:russell-table. In the volume on linear algebra, a subspace is a subset closed under sums and multiples, and the solution set of a linear system is an intersection of hyperplanes. In analysis the open and closed sets of the line are built from intervals, with the unions and intersections of families of @sec:indexed-families. Probability treats events as subsets of a set of outcomes, and the laws of this chapter become the rules for "or", "and" and "not" of events. The axioms of Zermelo and the theory of types return in the volume on logic and foundations.

## Other books

[@halmos1960] is a short and friendly course on sets from Zermelo's axioms, and its first chapters cover this chapter in more depth. [@velleman2019, Chapter 1] connects the operations on sets to the logic of the connectives in the same way as @sec:set-algebra. [@hammack2018, Chapters 1 and 8] gives many examples of sets and many proofs by element chasing, and it is free to read.
