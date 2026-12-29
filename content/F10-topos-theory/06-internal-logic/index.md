---
title: Internal logic and Kripke-Joyal semantics
---

Chapter 5 built a topos from arrows and diagrams. This chapter writes formulas with variables about the objects of a topos and reads each formula as a subobject. The function $x$ on a line, in @fig:intl-opening, is the first example. It is zero at one point and invertible elsewhere, and the formula "$x = 0$ or $x$ is invertible" is true on no open set around $0$.

::: figure fig:intl-opening {fig=f10-intl-opening width=0.9}
The function $x$ on the line $\mathbb{R}$. On an open set that misses $0$ it has an inverse. Only at the point $0$ is it zero, and no open set is a single point. On each open interval around $0$ it is neither zero nor invertible. The program draws the graph and checks that $x$ has a zero in each interval around $0$ and is not zero on any of them.
:::

Section 6.1 computes this example by hand. Section 6.2 defines the language of a topos and its interpretation, and Section 6.3 gives the rules of Kripke and Joyal for truth at a stage. Section 6.4 states the rules of deduction, with contexts so that a type can be empty. Section 6.5 proves that the rules are sound and that excluded middle holds exactly in a Boolean topos. Section 6.6 proves facts of Chapter 5 again with elements. Sections 6.7 and 6.8 build the real numbers of a topos and test three theorems of analysis. Section 6.9 proves the theorem of Diaconescu on choice.

## Goals

After this chapter you can:

- interpret a formula in context as a subobject, and prove that substitution is inverse image;
- compute the truth of a formula at a stage, in a topos, on a site and for presheaves;
- derive sequents by intuitionistic rules with contexts, and use soundness to prove facts about a topos with elements;
- compute the object of Dedekind real numbers for sheaves on a space and for presheaves;
- decide which theorems of analysis hold for sheaves on a space, with a counterexample when one fails;
- prove that choice, external or internal, makes a topos Boolean.

## Prerequisites

From Chapter 1 you need sieves and implication by stages (@def:pshf-sieve, @prop:pshf-implication) and Boolean presheaf toposes (@thm:pshf-boolean). From Chapter 3 you need epis of sheaves (@thm:shfs-epi), closed sieves and the operations on subsheaves (@thm:shfs-classifier, @prop:shfs-subsheaves, @prop:shfs-quantifiers). From Chapter 5 you need power objects (@def:etop-topos), images (@thm:etop-image), stable epis and images (@lem:etop-epi-stable), the Heyting algebra $\Omega$ (@prop:etop-internal-heyting, @thm:etop-boolean-forms), exactness (@prop:etop-exactness) and the functors $\Sigma_f \dashv f^* \dashv \Pi_f$ (@thm:etop-pullback-functor). From F2 you need intuitionistic natural deduction (@def:pnd-intuitionistic, @def:fnd-forall-rules, @def:fnd-exists-rules) and from F6 sheaves on a space and constant sheaves (@def:shv-sheaf, @prop:shv-constant). The real numbers as cuts are in N1 (@def:reals-dedekind-cut).
