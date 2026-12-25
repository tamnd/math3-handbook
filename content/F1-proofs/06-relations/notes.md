---
title: Notes
---

## History

Relations entered logic in the nineteenth century. The old logic of Aristotle treated statements such as "all men are mortal", with one subject and one property. Augustus De Morgan argued in 1860 that this logic cannot handle statements such as "$a$ is the brother of $b$", and he started a logic of relations. Charles Sanders Peirce and Ernst Schröder developed it further. They treated a relation as a whole object, with an inverse and a composite, in the same way as this chapter does.

Equivalence relations were in use long before the name. Carl Friedrich Gauss introduced congruences and the notation $a \equiv b \pmod{n}$ in his book on number theory of 1801, and he computed with the classes as with numbers. Later in the century, Richard Dedekind built new number systems as sets of objects, and Gottlob Frege defined the number of a collection by the equivalence relation "can be put in one-to-one correspondence". The construction of the integers from pairs of natural numbers and of the rationals from pairs of integers became standard in the early twentieth century. Halmos presents relations, equivalence relations and partitions as sets in a few pages [@halmos1960, Section 7].

Ordered sets became a subject of their own with Felix Hausdorff's book on set theory of 1914, which studied partial and total orders in general. The diagrams of @sec:orders-hasse carry the name of Helmut Hasse, who used them in algebra, although similar drawings appeared before him. Edward Szpilrajn proved in 1930 that each partial order extends to a total order [@szpilrajn1930], the result of @exr:rel-szpilrajn. For infinite sets his proof uses the axiom of choice. The least upper bound is older than the general theory: Dedekind's construction of the real numbers in 1872 rests on the property that each nonempty set of reals that is bounded above has a least upper bound.

## Where it goes

Equivalence relations and quotients return in each later part of the series. Chapter 9 studies congruences and computes in $\mathbb{Z}_n$. Chapter 10 uses the relation "there is a bijection" to compare the sizes of sets, and Chapter 11 completes the construction of $\mathbb{Z}$ and $\mathbb{Q}$ from @sec:quotient-sets. In linear algebra, the quotient of a vector space by a subspace and the row equivalence of matrices are equivalence relations. In algebra, quotient groups and quotient rings generalize $\mathbb{Z}_n$. The volume on calculus starts from the least upper bound: it describes $\mathbb{R}$ as a complete ordered field, in which each nonempty set that is bounded above has a supremum.

## Other books

Velleman's "How to Prove It" has a long chapter on relations, with ordering relations, closures and equivalence relations, and many exercises [@velleman2019]. Hammack's free "Book of Proof" treats relations, equivalence classes and partitions in its Chapter 11, in short sections with many drawings [@hammack2018]. Halmos's "Naive Set Theory" defines relations, partitions and orders from the axioms of sets [@halmos1960]. In Lean, Mathlib has `Equivalence`, `Setoid` and `Quotient` for equivalence relations and quotient sets, `PartialOrder` and `LinearOrder` for orders, and `upperBounds`, `IsLUB` and `IsLUB.unique` for the ideas of @sec:upper-bounds [@mathlib2026].
