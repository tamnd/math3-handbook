---
title: "Forcing as sheaves: Cohen's topos"
---

A condition is a finite list of facts about a new subset of $\mathbb{N}$, such as "7 is in it and 8 is not". The conditions form a poset, and the sheaves on it for the topology of "not not" form a Boolean topos. In this topos the new subset exists. So many of them exist that the continuum hypothesis fails. @fig:cotp-opening shows how the conditions decide a statement.

::: figure fig:cotp-opening {fig=f10-cotp-opening width=0.9}
A tree of conditions, each a finite partial function from $\mathbb{N}$ to $\{0, 1\}$, with the empty condition at the top. A filled node sends 7 to 1 and forces "7 is in the new set". A hollow node sends 7 to 0 and forces the negation. A grey node decides nothing. The program checks that each edge goes to an extension and that an extension keeps a decided status. It also checks that each grey node has a decided node below it.
:::

Section 9.1 shows conditions at work. Section 9.2 states the continuum hypothesis inside a topos and checks the statement in $\mathsf{Set}$. Section 9.3 builds the Cohen topos and computes its truth values and its constant sheaves. Section 9.4 builds the generic subobject, a family of new subsets of $\mathbb{N}$. Section 9.5 counts antichains of conditions and proves that the topos keeps the sizes of sets apart. Section 9.6 proves that the continuum hypothesis fails in the Cohen topos and that choice holds there. Section 9.7 builds a second topos in which the hypothesis holds. Section 9.8 turns a topos into a well-pointed one with a filterquotient. Section 9.9 combines the parts into the independence of the continuum hypothesis from ETCS.

## Goals

After this chapter you can:

- state the continuum hypothesis in the internal language of a topos, and check that in $\mathsf{Set}$ it is the usual statement;
- compute truth values and constant sheaves in the sheaves for "not not" on a poset of conditions;
- build the generic subobject of the Cohen topos, and prove with density arguments that its members are new and distinct;
- prove that the Cohen topos keeps cardinals apart, and that the continuum hypothesis fails in it;
- build a filterquotient of a topos and prove that, for an ultrafilter, it is a model of ETCS;
- explain why the continuum hypothesis does not follow from ETCS, and what this result does not say about ZFC.

## Prerequisites

From Chapter 2 you need the dense topology and sheaves (@def:gtop-dense, @def:gtop-matching, @def:gtop-sheaf). From Chapter 3 you need the plus construction and sheafification (@thm:shfs-plus, @thm:shfs-sheafification). You also need closed sieves and the classifier (@lem:shfs-closure, @thm:shfs-classifier), subsheaves (@prop:shfs-subsheaves) and epis of sheaves (@thm:shfs-epi, @cor:shfs-balanced). From Chapter 5 you need power objects and logical functors (@def:etop-topos, @def:etop-logical), images (@lem:etop-epi-stable, @thm:etop-image), numbers (@prop:etop-recursion, @prop:etop-nno-grothendieck) and ETCS (@def:etop-etcs, @prop:etop-well-pointed). From Chapter 6 you need forcing on a site (@cor:intl-site-forcing), soundness (@thm:intl-soundness) and excluded middle (@prop:intl-excluded-middle). You also need comprehension (@prop:intl-comprehension), monos and epis by formulas (@prop:intl-mono-epi) and choice (@def:intl-choice). From Chapter 8 you need the double negation topology (@thm:lawt-double-negation, @ex:lawt-poset-not-not). From F3 you need the continuum hypothesis and cardinal arithmetic (@def:cof-ch, @thm:crd-hessenberg, @thm:crd-union-bound, @def:crd-beth). From F2 you need filters, ultrafilters and soundness (@def:bool-filter, @def:bool-ultrafilter, @thm:bool-ultrafilter-lemma, @thm:fnd-soundness). From F6 you need filtered colimits (@thm:lim-filtered-commute).
