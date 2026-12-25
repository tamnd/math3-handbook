---
title: Chain conditions and the preservation of cardinals
---

Forcing can destroy cardinals. In an extension $M[G]$ there can be a new function from $\omega$ onto $\omega_1^M$, and then the old $\omega_1$ is a countable ordinal. In Chapter 6 the countable chain condition prevented this. It works for Cohen's poset, but many other posets do not have it. This chapter finds out which cardinals survive in general.

There are two methods. The first one counts antichains. If all antichains have size less than $\theta$, then the cardinals from $\theta$ on are safe. The second one takes lower bounds of decreasing sequences. If all sequences shorter than $\kappa$ have lower bounds, then the cardinals up to $\kappa$ are safe. Between $\kappa$ and $\theta$ there can be a gap, and sometimes we want one.

@fig:pcar-opening shows a poset that destroys $\omega_1$, and one that keeps it.

::: figure fig:pcar-opening {fig=f9-pcar-opening width=0.95}
Two posets and the ordinal $\omega_1^M$. Left: finite conditions from $\omega$ to $\omega_1$ give a function whose values are cofinal in $\omega_1^M$, so $\omega_1^M$ becomes countable. Right: countable conditions from $\omega_1$ to $2$ fill the line below $\omega_1^M$ with zeros and ones, and $\omega_1^M$ remains a cardinal.
:::

Section 7.1 compares two posets that treat $\omega_1$ in different ways. Section 7.2 has the $\theta$-chain condition, and Section 7.3 proves it for posets of partial functions with a general Δ-system lemma. Section 7.4 has closed and distributive posets, and it adds many subsets to one cardinal. Section 7.5 forces with two posets at the same time. Section 7.6 shows with a Suslin tree that a product can lose the countable chain condition. Section 7.7 removes cardinals on purpose, with the Lévy collapse as the main example. Section 7.8 gives one reason why $\omega_1$ survives in all these cases: the poset is proper. In Section 7.9 a program finds Δ-systems and makes a table of lost cardinals.

## Goals

After this chapter you can:

- find an upper bound for the antichains of a poset, and say which cardinals this protects;
- prove the Δ-system lemma for sets of size less than $\kappa$, and check its hypotheses with and without GCH;
- decide if a poset is $\kappa$-closed, and say which new functions it cannot add;
- give a model in which $2^{\aleph_0} = \aleph_1$ and $2^{\aleph_1} = \aleph_3$;
- split a generic filter on a product into two steps;
- find the cardinals of $M[G]$ for a collapse, and turn an inaccessible cardinal into $\omega_2$;
- use a countable elementary submodel and a master condition to show that $\omega_1$ and its stationary sets survive.

## Prerequisites

You need Chapters 4 to 6: posets and generic filters (@def:fpos-generic), the theorems on the forcing relation (@thm:fnam-truth, @thm:fnam-definability), nice names (@def:fnam-nice-name) and the ccc (@def:cnch-ccc). From Chapter 3 you need Suslin trees (@thm:gchl-suslin-tree), and from Chapter 1 countable elementary submodels (@prop:absm-submodels). From F3 you need cofinality (@def:cof-regular), the powers of cardinals under GCH (@prop:cof-gch-powers), stationary sets (@def:club-stationary) and Fodor's lemma (@thm:club-fodor).
