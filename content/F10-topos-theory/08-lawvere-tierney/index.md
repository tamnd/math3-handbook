---
title: Lawvere-Tierney topologies
---

The open interval without its middle point and the full interval differ in one point, and for many questions that point does not matter. In the sheaves on the line, "not not" fills in such a point. It keeps the true value, it does nothing the second time, and it commutes with "and". This chapter shows that each operator on the truth values with these three rules gives a new topos, the sheaves for the operator. @fig:lawt-opening shows the first example.

::: figure fig:lawt-opening {fig=f10-lawt-opening width=0.9}
Top: the open set $U = (0, \tfrac12) \cup (\tfrac12, 1)$ of the line. Middle: $\neg U$, the interior of its complement. Bottom: $\neg\neg U = (0, 1)$, with the middle point filled in. The program computes $\neg U$ and $\neg\neg U$ on a grid as interiors of complements, and it checks that $\neg\neg U$ contains $\tfrac12$ and that $\neg\neg\neg U = \neg U$.
:::

Section 8.1 computes "not not" on the line. Section 8.2 defines operators and proves that an operator, a universal closure and a subobject of dense truth values are the same data. Section 8.3 shows that for presheaves the operators are the Grothendieck topologies. Sections 8.4 to 8.6 define sheaves for an operator, build the associated sheaf, and prove that the sheaves form a topos and that the subtoposes are the operators. Section 8.7 factors each geometric morphism as a surjection followed by an embedding. Section 8.8 treats "not not", and Section 8.9 treats open and closed subtoposes and a subtopos with no point.

## Goals

After this chapter you can:

- define an operator on $\Omega$, and pass between an operator, its universal closure and its dense truth values;
- match the operators on a presheaf topos with the Grothendieck topologies, and compute all of them for a finite category;
- test an object for the sheaf condition of an operator, and build its associated sheaf;
- prove that the sheaves for an operator form a topos, and that the subtoposes of a topos are its operators;
- factor a geometric morphism as a surjection followed by an embedding, and compute the operator of a map of spaces;
- prove that the sheaves for "not not" form the smallest dense subtopos, and that it is Boolean;
- list the subtoposes of a finite presheaf topos, and tell which are open and which are closed.

## Prerequisites

From Chapter 1 you need sieves, the classifier of presheaves and Heyting algebras (@def:pshf-sieve, @thm:pshf-classifier, @def:pshf-heyting-algebra). From Chapter 2 you need topologies, sheaves and the topologies on a finite poset (@def:gtop-topology, @prop:gtop-saturation, @def:gtop-sheaf, @prop:gtop-matching-map, @thm:gtop-finite-poset), the dense topology (@def:gtop-dense) and regular elements (@prop:gtop-regular-elements). From Chapter 3 you need closed sieves and the classifier of sheaves (@lem:shfs-closure, @thm:shfs-classifier), the plus construction (@lem:shfs-plus-presheaf, @thm:shfs-sheafification), Grothendieck toposes (@def:shfs-grothendieck-topos) and the comparison lemma (@thm:shfs-comparison, @ex:shfs-poset-dense). From Chapter 5 you need the classifier, images and balance (@def:etop-classifier, @thm:etop-image, @prop:etop-balanced), and the characterization of a topos (@thm:etop-ccc). You also need epis and exactness (@lem:etop-epi-stable, @prop:etop-exactness), power objects and finite colimits (@lem:etop-power-exponential, @cor:etop-finite-colimits), the Heyting structure of $\Omega$ (@prop:etop-internal-heyting) and Boolean toposes (@thm:etop-boolean-forms). From Chapter 7 you need geometric morphisms, the points of a space and enough points (@def:gmor-geometric-morphism, @thm:gmor-points-space, @def:gmor-enough-points, @prop:gmor-no-points). One exercise uses the sums of Chapter 4 (@prop:gira-sums). From F6 you need adjunctions (@thm:adj-reflective, @thm:adj-unique, @prop:adj-compose).
