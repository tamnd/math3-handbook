---
title: Ultraproducts and Łoś's theorem
---

Take one residue modulo each prime: a number modulo 2, a number modulo 3, a number modulo 5, and so on. Add and multiply two such lists prime by prime. The list $1, 1, 1, \dots$ plus itself is the double of 1 in each row of @fig:ulpr-opening. In each row but the first, it has an inverse. The row of 2 spoils the rule, because $1 + 1 = 0$ there.

::: figure fig:ulpr-opening {fig=f8-ulpr-opening width=0.95}
The fields with $p$ elements for the first eight primes, one field in each row. Each column is a list with one residue for each prime. The list $h$ has $h \cdot (1 + 1) = 1$ in all rows but the first. The list $s$ has $s^2 = -1$ in the shaded rows, and it is 0 in the other rows, where $-1$ is no square. The picture shows eight rows of infinitely many, and nothing in it decides if the set of the shaded rows is large.
:::

So let us agree which sets of rows are *large*, and count two lists as equal when they agree in a large set of rows. If large sets are the members of an ultrafilter, the classes of lists form a field. This is the ultraproduct of F2, and the theorem of Łoś says which sentences are true in it: those that are true in a large set of rows. If all finite sets of rows are small, the row of 2 does not count, and $1 + 1$ has an inverse. For the same reason no prime is zero in the new field, although each prime is zero in one of the rows.

This chapter uses the construction as a tool. Sections 3.1 and 3.2 treat the field of the picture, recall the theorem, and add definable sets to it. Sections 3.3 and 3.4 show that an ultraproduct is large, and that it has a solution for each countable list of conditions that can be solved part by part. Section 3.5 says which classes of structures have axioms, and Section 3.6 compares two structures through their ultrapowers. The last three sections go to algebra, number theory and analysis: infinite structures that look finite, a theorem on the $p$-adic numbers, and a calculus with infinitely small numbers.

## Goals

After this chapter you can:

- decide with the theorem of Łoś if a sentence is true in an ultraproduct;
- see when the answer depends on the ultrafilter, and prove that both answers occur;
- carry definable sets and functions over to an ultraproduct;
- find the number of elements of an ultraproduct of countable structures;
- solve countably many conditions at the same time in an ultraproduct;
- show that a class of structures has no first-order axioms;
- build an isomorphism between two ultrapowers, if the continuum hypothesis holds;
- prove that a structure is pseudofinite, or that it is not;
- say what the theorem of Ax and Kochen says about forms over the $p$-adic numbers, and what it does not say;
- work with infinitely small numbers and the standard part, and prove a theorem of analysis with them.

## Prerequisites

From F2 you need the [[ultraproduct|ultraproduct]] (@def:lsk-ultraproduct), [[los-theorem|the theorem of Łoś]] (@thm:lsk-los) and [[compactness-theorem|compactness]] (@thm:lsk-compactness). From F3 you need [[ultrafilter|ultrafilters]] on a set (@def:club-ultrafilter) and the arithmetic of infinite cardinals (@thm:crd-hessenberg). From Chapter 1 you need names for elements (@def:mstr-expansion) and [[partial-elementary-map|partial elementary maps]] (@def:mstr-partial-elementary). The examples use finite fields (@prop:ffld-generators, @thm:ffld-uniqueness), the primitive element (@thm:sepn-primitive-element) and [[algebraically-closed-field|algebraically closed fields]] (@prop:mstr-spectra). The last section uses least upper bounds and continuity from N1 (@def:reals-complete-field, @def:continuous-at).
