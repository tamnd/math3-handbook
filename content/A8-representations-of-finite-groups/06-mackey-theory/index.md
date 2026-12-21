---
title: Mackey theory
---

Chapter 5 induced the character $\varepsilon$ of $H = \{1, (1\ 2)\}$ to $S_3$ and found $\operatorname{Ind}\varepsilon = \operatorname{sgn} + \chi$, which is reducible. It also induced a character of $C_3$ and found the irreducible $\chi$. What decides between the two cases? Sort the six elements of $S_3$ by the sets $HgH$. The set $H$ has $2$ elements, and the set $H(1\ 3)H$ holds the other $4$ (@fig:mck-opening). Each such set gives one term in the norm of an induced character, and the set $H$ always gives $\langle \psi, \psi \rangle$. The norm is $1$ only when the other terms are $0$.

::: figure fig:mck-opening {fig=a8-mck-opening width=0.95}
The six elements of $S_3$ in a grid, with one row for each left coset $gH$ and one column for each right coset $Hg$ of $H = \{1, (1\ 2)\}$. The double coset $H$ is the tinted cell of size $2$, and the double coset $H(1\ 3)H$ holds the other $4$ elements. Unlike cosets, the two double cosets have different sizes.
:::

This chapter computes the restriction of an induced representation to a second subgroup. The answer of Mackey is a sum over the double cosets $KsH$, and it gives a test for an induced representation to be irreducible. When the subgroup is normal, the theorem of Clifford describes the restriction of an irreducible representation, and the inertia group of a character reduces the study of $G$ to a smaller group. For a semidirect product with an abelian normal subgroup, this gives every irreducible character: the little group method. The last sections find all the irreducible characters of $\mathrm{GL}_2$ over a finite field and their degrees, as A4, Section 10.8, promised. A Go package finds double cosets and the degrees for small primes.

## Goals

After this chapter you can:

- find the double cosets of two subgroups and count their elements;
- state and prove the Mackey formula for characters and for modules;
- test whether an induced representation is irreducible with Mackey's criterion;
- use Clifford's theorem and the inertia group to restrict a representation to a normal subgroup;
- list the irreducible characters of a semidirect product with an abelian normal subgroup;
- find the irreducible characters of $\mathrm{GL}_2$ over a finite field and their degrees.

## Prerequisites

From Chapter 3 you need characters and their inner product (@def:chor-character, @def:chor-inner-product), and the orthogonality relations (@thm:chor-orthogonality). You also need the test $\langle \chi, \chi \rangle = 1$ (@thm:chor-irreducibility), the number of irreducible characters (@thm:chor-basis), and the sum of the squares of the degrees (@cor:chor-sum-squares). From Chapter 4 you need lifts from a quotient (@prop:ctab-lift) and kernels (@def:ctab-kernel). From Chapter 5 you need induced characters (@thm:indr-induced-character), Frobenius reciprocity (@thm:indr-frobenius-reciprocity), the product formula (@prop:indr-push-pull) and doubly transitive actions (@thm:indr-doubly-transitive). From A3 you need [[coset|cosets]], the orbit-stabilizer theorem (@thm:act-orbit-stabilizer) and [[semidirect-product|semidirect products]] (@def:sdp-semidirect). From A4 you need the classes of $\mathrm{GL}_2$ over a finite field (@prop:canf-classes-gl2), and from A6 the [[induced-module|induced module]] (@def:hadj-induced-module).
