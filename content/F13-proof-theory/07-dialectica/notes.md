---
title: Notes
---

## History

K. Gödel and G. Gentzen found the negative translation in 1933, each without knowing of the other. Gentzen withdrew his paper when he heard of Gödel's. A. Kolmogorov had a similar translation already in 1925, but few people knew it. The axioms of A. Heyting for intuitionistic logic and arithmetic are from 1930.

S. C. Kleene published realizability in 1945 [@kleene1945]. He wanted to make precise that an intuitionistic existence claim is an incomplete message, which a witness completes. The theorem that all theorems of $\mathsf{HA}$ are realized is by his student D. Nelson. The same paper of Kleene has a variant that asks for proofs in some clauses, close to the one in @exr:dial-disjunction-property. The form with truth that is common today was first given by R. J. Grayson. It is a variant of the q-realizability of Kleene and Troelstra.

Gödel had his interpretation long before he published it. He spoke about it in a lecture at Yale in 1941, and the paper came out in 1958, in an issue of *Dialectica* for the 70th birthday of P. Bernays [@godel1958]. S. Feferman has written about its place in Gödel's work [@feferman1998]. G. Kreisel asked in the 1950s what more we know when we have proved a theorem by limited means and not only know that it is true. His interpretation without counterexamples is from 1951 [@kreisel1951]. Modified realizability has its origin in his paper of 1959 [@kreisel1959]. C. Spector extended the interpretation of Gödel to analysis. He died in 1961, and the paper came out in 1962 [@spector1962]. W. W. Tait proved in 1967 that the terms of System T have normal forms [@tait1967].

H. Friedman published his translation in 1978 [@friedman1978]. A. Dragalin found the same idea independently. Since the 1990s U. Kohlenbach and others have used the interpretations to find new bounds in analysis, under the name *proof mining* [@kohlenbach2008].

We could not open the original papers of Kleene, Kreisel, Spector, Friedman and Gödel, nor the appendix of Howard in the book of Troelstra. We have also not read the books [@troelstra1973; @kohlenbach2008] and the survey [@avigadfeferman1998] themselves. The bibliographic data were checked on 27 December 2026. What we say about the content of all these works follows later papers that cite them. For the history of realizability we used surveys by J. van Oosten and by J. R. Moschovakis. The proofs in this chapter are written out in full and do not depend on these works. The two results that we only report, @thm:dial-spector and the bound of Howard in @rem:dial-extensionality, are used in no proof. We checked the wording of the first one in the thesis of T. Powell, and the second one in papers of Kohlenbach on majorizable functionals.

## Other conventions

Many books define $\mathsf{HA}^\omega$ with combinators in the place of $\lambda$, and they add equations between terms of higher types as formulas. A theory that decides such equations is *intensional*, and one with a weak rule of extensionality is *weakly extensional*. We have equations between numbers only and identify convertible terms.

The negative translation has several forms. The one of Kuroda puts one double negation in front of the formula and one behind each $\forall$. The one of J. R. Shoenfield combines the translation with the interpretation of Gödel into one step, with only two lists of quantifiers for each formula.

If two challenges are to be joined, one can also keep both and bound the challenge by a finite set. This is the variant of J. Diller and W. Nahm. It needs no decision about $A_D$. The *monotone* interpretation of Kohlenbach asks only for a bound of the witness and is the main tool of proof mining.

V. de Paiva described the interpretation as a construction of categories. Mathlib has it as `CategoryTheory.Dial` in the file `CategoryTheory/Dialectica/Basic.lean`. It gives no proof of a theorem of this chapter.

## Where it goes

The same questions return for theories of other strength. In Chapter 8 the induction is restricted to $\Sigma_1$ formulas, and the interpretation then needs only the recursor $R_{\mathbb{N}}$, which computes the primitive recursive functions. Chapter 9 looks at theories whose programs run in polynomial time. The planned volume F22, Proof Mining, applies the method to theorems of analysis and of ergodic theory.

## Other books

The survey of J. Avigad and S. Feferman [@avigadfeferman1998] is the standard introduction to the Dialectica interpretation, and it goes up to analysis. The book of Kohlenbach [@kohlenbach2008] treats all interpretations of this chapter with many applications. Its Chapter 14 is about the translation of Friedman. The volume of Troelstra [@troelstra1973] has the theories and models in full detail. The lectures of M. H. Sørensen and P. Urzyczyn [@sorensen2006] connect the subject with typed terms, as in F7.
