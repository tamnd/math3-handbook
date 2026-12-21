---
title: Notes
---

## History

Brouwer's intuitionism asked that a proof of an existence statement give a way to find the object. Heyting wrote down the rules of intuitionistic logic in 1930, and Kolmogorov read the formulas as problems and their proofs as solutions [@kolmogorov1932]; the clauses of @def:cuho-bhk combine the two readings. Gentzen introduced natural deduction in 1935, with the intuitionistic system NJ and the classical system NK [@gentzen1935]. He saw that the rules for each connective come in pairs, introductions and eliminations, and that an elimination after an introduction can be removed. However, he published the normal form theorem only for his sequent calculus. Prawitz proved normalization for natural deduction in 1965, with the commuting conversions for $\vee$ and $\exists$ and the subformula property [@prawitz1965].

Curry saw in 1934 that the types of the combinators are the axioms of implicational logic [@curry1934]. Curry and Feys set out the match between the theory of functionality and implicational logic in their book of 1958 [@curry1958]. Howard's note of 1969, published in 1980, extended it to natural deduction with all the connectives and matched normalization of proofs with the reduction of terms. It also treated the quantifiers of arithmetic with terms whose types depend on terms [@howard1980]. Kripke gave his models of intuitionistic logic in 1965 [@kripke1965], and Statman proved in 1979 that intuitionistic propositional logic is PSPACE-complete [@statman1979]. Griffin found in 1990 that the control operators of programming languages have the types of classical laws [@griffin1990]. Lambek showed that the typed λ-calculus with products is the internal language of cartesian closed categories, and his book with Scott gives the details [@lambek1986].

## Where it goes

Chapter 4 proves the cut elimination theorem for a sequent calculus of intuitionistic logic. It gives the subformula property in another way, and a decision method that searches for proofs from the conclusion upwards. Chapter 5 adds quantifiers over types. Under the correspondence its System F is second-order propositional logic, in which $\wedge$, $\vee$ and $\bot$ can be defined from $\to$ and $\forall$, and Chapter 6 proves its normalization. Chapter 7 adds the dependent types $\Pi$ and $\Sigma$, which extend the correspondence to the quantifiers of first-order logic, as @exr:cuho-howard1980 begins to do. Chapter 8 adds inductive types, whose eliminators are proofs by induction. Chapter 12 returns to Lean, whose kernel checks proof terms of this kind with the classical axioms of @sec:cuho-classical as constants.

## Other books

[@sorensen2006] covers this chapter and more, including the correspondence for System F and dependent types. [@girard1989, Chapter 3] gives the correspondence in a few pages, Chapter 4 proves normalization by degrees, and Chapter 10 treats the sums and the commuting conversions. [@vandalen2013] is a textbook of logic with chapters on intuitionistic logic, its Kripke semantics and their completeness, and the normalization of natural deduction. [@lambek1986] develops the categorical side, of which the last section of this chapter gives a glimpse.
