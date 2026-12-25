---
title: Forcing in a proof assistant
---

A proof of Cohen's theorem has many places where a reader must trust the writer. Is the formula absolute for this model? Is the name in $M$? Does this instance of replacement hold there? A *proof assistant* is a program that does not trust anybody. You write each definition and each proof in its language, and it checks every step.

Jesse Han and Floris van Doorn gave the independence of the continuum hypothesis to such a program, Lean 3, and published the proof in 2020. Emmanuel Gunther, Miguel Pagano, Pedro Sánchez Terraf and Matías Steinberg did the work with countable transitive models in another program, Isabelle/ZF. This chapter explains both projects. You need no experience with a proof assistant. The mathematics stands in words and formulas, and the pieces of Lean 4 are short examples beside it.

The work has three layers, as @fig:fpax-opening shows. The lowest layer is the logic of the program itself, a *type theory*. In it we build models: collections of trees that behave like sets. In it we also build the theory ZFC as an object, with formulas and proofs as data. A theorem on soundness joins the two upper layers.

::: figure fig:fpax-opening {fig=f9-fpax-opening width=0.95}
Three layers. The type theory at the bottom is the language of the checker. The models and the proofs in ZFC are both built in it. Soundness leads from a proof in ZFC to a statement about the models.
:::

One change of method makes the work shorter. The models of Lean's proof have no filter $G$ and no countable $M$. Each sentence gets a *value* in a complete Boolean algebra, and the value of CH is $0$. So this chapter is also a second proof of Cohen's theorem, and you can read it without any interest in computers.

Section 12.1 says what the program must be told. Section 12.2 builds sets as trees, and Section 12.3 builds formulas and proofs as data. In Section 12.4 the trees get values in a Boolean algebra, and Section 12.5 proves that each axiom of ZFC has the value $1$. Section 12.6 gives CH the value $0$ and shows how the project in Lean 3 is made. Section 12.7 is about the work in Isabelle with countable models. Section 12.8 is a small library in Lean 4 for you to change. Section 12.9 lists which theorems of this volume a machine has checked, and which not.

## Goals

After this chapter you can:

- say what the sentence "CH is independent of ZFC" means for a program that knows only types and terms;
- draw a set as a tree, and decide whether two trees are the same set;
- write a formula and a derivation as data, and state the independence of CH in Lean;
- compute the Boolean values of $\sigma = \tau$ and $\sigma \in \tau$ for finite names;
- prove that the axioms of ZFC have the value $1$, with the name that each axiom needs;
- prove that CH has the value $0$ for the regular open algebra of $2^{\omega_2 \times \omega}$;
- compare the road with Boolean values and the road with countable transitive models;
- read and extend a short proof about posets, names and Δ-systems in Lean 4.

## Prerequisites

- The regular open algebra and the completion of a poset (@def:fpos-regular-open, @prop:fpos-regular-open-algebra, @thm:fpos-completion).
- Names, the relation $\Vdash^*$ and Boolean values (@def:fnam-name, @def:fnam-star, @def:fnam-boolean-value).
- The countable chain condition and Cohen's theorem (@prop:cnch-ccc, @thm:cnch-not-ch, @thm:cnch-independence).
- From F2: derivations and soundness (@def:fnd-derivable, @thm:fnd-soundness). From F3: the axioms of ZFC (@def:zfc-zfc) and pre-sets (@def:stl-pre-set).
