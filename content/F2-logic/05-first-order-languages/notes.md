---
title: Notes
---

## History

G. Frege's *Begriffsschrift* of 1879 gave the first formal language for logic with quantifiers, together with implication and negation and rules of proof [@frege1879]. Its notation is two-dimensional, and its quantifier over all objects is the $\forall$ of this chapter.

C. S. Peirce, in a paper of 1885 on the algebra of logic, introduced the word "quantifier" [@peirce1885]. He wrote the two quantifiers as a sum and a product over all objects: $\exists x \, \varphi$ as a long "or" of the instances of $\varphi$, and $\forall x \, \varphi$ as a long "and". On a finite universe this is exactly what @alg:fol-eval computes.

A. Tarski's paper on the concept of truth in formalized languages defines the satisfaction of a formula by recursion on the formula, and the truth of a sentence from it [@tarski1971]. @def:fol-satisfaction is a form of this definition, and @exr:fol-tarski-sequences compares it with the definition by sequences.

## Where it goes

Chapter 6 adds rules of natural deduction for $\forall$, $\exists$ and $=$ to the rules of Chapter 3. The rules for $\forall$ elimination and $\exists$ introduction are @cor:fol-instance read as rules, and their side conditions are the substitutability of @def:fol-substitutable. Soundness is proved by induction on derivations with @thm:fol-substitution and @thm:fol-coincidence. Chapter 7 proves that the rules derive each consequence $\Gamma \models \varphi$, with the plan of Chapter 4 and new constant symbols as witnesses. Chapter 8 proves compactness and the theorems of Löwenheim and Skolem on the sizes of models; with compactness, no set of sentences has exactly the finite structures as its models. Chapter 9 proves that $(\mathbb{Q}, <)$ and $(\mathbb{R}, <)$ satisfy the same sentences, and studies the sets that formulas define. The volume F8, Model Theory, starts from these chapters.

## Other books

H. Enderton, *A Mathematical Introduction to Logic* [@enderton2001], defines terms and atomic formulas in Polish form, as this chapter does, proves unique readability by counting, and treats substitution with the same notion of a substitutable term. H.-D. Ebbinghaus, J. Flum and W. Thomas, *Mathematical Logic* [@ebbinghaus2021], define satisfaction with assignments, and they prove the coincidence, substitution and isomorphism lemmas. D. van Dalen, *Logic and Structure* [@vandalen2013], introduces structures before the syntax of terms and formulas, and it also treats prenex forms.
