---
title: Notes
---

## History

G. Frege's *Begriffsschrift* of 1879 gave the first formal language for logic with implication, negation and quantifiers, with axioms and rules of proof [@frege1879]. Its propositional part has the six axioms of @exr:pnd-frege and modus ponens. The Hilbert system of @sec:pnd-hilbert is of this form. Such systems have few rules, which makes theorems about them short to prove, but their derivations are long and do not follow the way a mathematician argues.

G. Gentzen published natural deduction in 1935 [@gentzen1935]. His aim was a calculus close to actual reasoning, with assumptions that are made and later discharged. He gave each connective rules to introduce it and to use it, and he wrote the derivations as trees with labelled assumptions, as in @sec:pnd-trees. His intuitionistic calculus NJ and his classical calculus NK are the two systems of @sec:pnd-classical, up to the treatment of negation (@exr:pnd-gentzen). In the same paper he gave the calculus of sequents of @sec:pnd-hilbert, in an intuitionistic form LJ and a classical form LK [@gentzen1935].

W. A. Howard wrote in 1969 a manuscript that matched the derivations of natural deduction with the terms of typed lambda calculus, and it was printed in 1980 [@howard1980]. The match is the reason why Lean can check proofs as terms, as in @sec:pnd-lean.

## Where it goes

Chapter 4 proves that $\Gamma \vdash \varphi$ holds exactly when $\Gamma \models \varphi$, and it uses @prop:pnd-finite-assumptions to prove compactness. It also gives the table of three truth values that shows $\nvdash_{\mathrm{i}} p \vee \neg p$. Chapter 6 adds rules for the quantifiers to the system of this chapter, and extends the package examples/F2/nd. F4 uses the rules of this chapter as Lean terms and tactics, and F7 develops the match of derivations and terms in type theory. F13 studies the derivations without detours and the calculus of sequents.

## Other books

D. van Dalen, *Logic and Structure* [@vandalen2013], uses natural deduction in tree form throughout, and it has a chapter on intuitionistic logic with Kripke models and Glivenko's theorem. H. Enderton, *A Mathematical Introduction to Logic* [@enderton2001], uses a Hilbert system for first-order logic with modus ponens as the only rule, and proves the deduction theorem for it.
