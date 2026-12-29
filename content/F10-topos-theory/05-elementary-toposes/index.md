---
title: Elementary toposes and the subobject classifier
---

Chapters 1 to 4 built toposes from sites. This chapter asks for less: finite limits and a power object for each object. These axioms of Lawvere and Tierney hold for finite sets, which are no Grothendieck topos, and for every Grothendieck topos. All other constructions follow from them, in the order of @fig:etop-opening.

::: figure fig:etop-opening {fig=f10-etop-opening width=0.95}
What a topos is made from. The two boxes at the top are the axioms: finite limits and power objects. An arrow goes from a construction to a construction that is made from it, and it names the section of the proof. The subobject classifier is the power object of $1$. Exponentials are parts of power objects. Colimits come from the power object functor by Paré's theorem, and images and the Heyting algebra $\Omega$ come after them. Slices and recursion on the natural numbers use exponentials. The program checks that the graph of the arrows has no cycle and that each box can be reached from the axioms.
:::

Section 5.2 states the axioms and checks three families of examples. Section 5.3 builds exponentials inside power objects. Section 5.4 is the hardest step: the power object functor is monadic, so colimits in a topos come from limits in its opposite. Section 5.5 proves that slices are toposes, and Section 5.6 proves the exactness conditions of Chapter 4. Section 5.7 makes $\Omega$ a Heyting algebra, Section 5.8 adds the natural numbers, and Section 5.9 states Lawvere's axioms for the category of sets.

## Goals

After this chapter you can:

- state the axioms of an elementary topos and check them for finite sets, finite graphs, finite $G$-sets and Grothendieck toposes;
- build exponentials and finite colimits from power objects;
- prove that each slice of a topos is a topos, and that pullback has adjoints on both sides;
- factor a map as an epi followed by a mono, and prove that a topos is a pretopos;
- compute the operations of $\Omega$, and test whether a topos is Boolean;
- use a natural numbers object for recursion with parameters;
- check the axioms of the elementary theory of the category of sets one at a time.

## Prerequisites

From Chapter 1 you need subobject classifiers (@def:pshf-classifier), power objects of presheaves (@prop:pshf-power), Heyting algebras (@def:pshf-heyting-algebra) and global sections (@prop:pshf-global). From Chapter 3 you need limits, exponentials, sheafification and the classifier of sheaves (@prop:shfs-limits-colimits, @prop:shfs-exponential, @thm:shfs-sheafification, @thm:shfs-classifier). From Chapter 4 you need disjoint sums, equivalence relations and pretoposes (@def:gira-disjoint, @def:gira-equivalence-relation, @def:gira-pretopos). From F6 you need subobjects (@def:aft-subobject), pullbacks (@prop:lim-pasting), cartesian closed categories (@def:mcc-cartesian-closed) and monads with Beck's theorem (@def:mnd-eilenberg-moore, @thm:mnd-beck). From F3 you need strong limit cardinals (@def:cof-strong-limit) and the beth numbers (@def:crd-beth).
