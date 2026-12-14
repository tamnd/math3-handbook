---
title: Notes
---

## History

Logic from Aristotle to the middle of the nineteenth century knew sentences such as "all men are mortal" and "some men are Greeks". But it had no symbols for a quantifier in front of a predicate with letters. Gottlob Frege gave the first full system in 1879 [@frege1879]. His notation could say "for all $x$" in front of any formula, also inside another quantifier, and he wrote the rules to reason with it. His two-dimensional notation was hard to print, and few people read it at the time.

Charles S. Peirce reached the same idea in another notation in 1885 [@peirce1885]. He used the word "quantifier", and he wrote "for all" as a product $\Pi$ and "there exists" as a sum $\Sigma$ over all objects. This is the long "and" and the long "or" of @sec:for-all-there-exists. In the algebra of Boole, a product is true when each factor is true, and a sum is true when at least one term is true. The backwards E for "there exists" came into use in the following decades. Gerhard Gentzen added the upside-down A for "for all" in 1935, in a paper that gave the rules of proof for each quantifier [@gentzen1935]. The rules of @sec:for-all-there-exists are to take an arbitrary object for $\forall$ and to give a witness for $\exists$. They are his rules of natural deduction, and they are also the rules that Lean uses.

The definition of a limit with $\varepsilon$ and $N$ grew out of the work of the analysts of the nineteenth century. They found that statements with "for each" and "there is" in the wrong order gave wrong theorems. N1 tells this story with its sources.

## Where it goes

Chapter 3 proves statements with quantifiers by the methods of this chapter: an arbitrary object for "for all", a witness for "there exists", and a counterexample against "for all". Chapter 4 turns truth sets into sets, and its laws for unions and intersections of families come from the swap rule. Chapters 5 and 6 define injective and surjective functions, and relations, with two quantifiers each. N1 Chapter 2 defines limits with three quantifiers, and its proofs are winning rules in the game of @sec:nested-quantifiers. A course in logic studies formulas with quantifiers as objects of their own, as in [@enderton2001, Chapter 2].

## Other books

[@velleman2019, Chapter 2] treats quantifiers with many exercises on the translation of English sentences, and its Chapter 3 shows how a proof follows the quantifiers of its statement. [@hammack2018, Chapter 2] gives a short account with truth sets. [@macbeth2023] writes proofs with quantifiers in Lean from its first chapters.
