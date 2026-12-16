---
title: Notes
---

## History

Georg Cantor introduced the transfinite numbers in 1883, in the fifth part of his series on sets of points [@cantor1883]. He reached them by two principles of generation: add a unit to a number already formed, and take the limit of a sequence of numbers already formed. In the same work he defined well-ordered sets and treated his new numbers as the numbers of such sets. Cantor's last account of the theory is the second part of his *Beiträge* of 1897 [@cantor1897]. There he proved the comparison theorem, Theorem N on page 215: two well-ordered sets are similar, or one is similar to a segment of the other. That paper also contains the arithmetic of ordinals and the normal form of Chapter 5.

Cesare Burali-Forti published his paper on transfinite numbers in 1897 [@buraliforti1897]. He worked with what he called perfectly ordered classes, and he took them to be Cantor's well-ordered sets, though they are not the same. From his argument he concluded that the order types of such classes are not all comparable, which would contradict Cantor's theorem. He did not present it as a paradox. Moore and Garciadiego [@moore1981] trace how later authors read the argument as a contradiction in set theory, and how it came to carry his name. Cantor gave an argument of the same kind in a letter to Dedekind in 1899. In it he called the totality of all ordinals an inconsistent multiplicity, one that cannot be taken as a single object. Both texts are translated in van Heijenoort's source book [@vanheijenoort1967].

The definition of the ordinals as sets is due to John von Neumann, in a paper of 1923 that he wrote at the age of 19 [@vonneumann1923]. His principle was that each ordinal is the set of the ordinals before it. He showed that each well-ordered set is similar to exactly one ordinal, and his work made clear how much the theory of ordinals depends on the axiom of replacement. The form of the definition in @def:wo-ordinal, a transitive set well-ordered by $\in$, is the one of later textbooks.

## Where it goes

Chapter 4 proves things about all ordinals by transfinite induction, and defines functions on them by transfinite recursion, with the three cases of @prop:wo-three-kinds. Chapter 5 uses recursion to define the sum, product and power of ordinals, and turns the names $\omega + 1$, $\omega \cdot 2$, $\omega^2$, $\omega^\omega$ and $\varepsilon_0$ of this chapter into true equations. Chapter 6 builds $\omega_1$ and the other initial ordinals in general, by Hartogs' theorem, and uses them as cardinals. Chapter 7 proves Zermelo's theorem that each set can be well-ordered, with the axiom of choice. Chapter 10 builds the cumulative hierarchy $V_\alpha$, one stage for each ordinal, and shows that the stage $V_{\omega + \omega}$ satisfies the axioms other than replacement.

In F4 and in Lean, the ordinals of Mathlib are well-orders up to isomorphism, as in @sec:wo-lean, and induction on them is a tool of everyday proofs.

## Other books

H. Enderton's *Elements of Set Theory* [@enderton1977] covers well-orders, the comparison theorem and the von Neumann ordinals at the level of this chapter, with many exercises. K. Hrbacek and T. Jech's *Introduction to Set Theory* [@hrbacek1999] takes the same route, from well-ordered sets to ordinals, and adds more on countable order types. K. Kunen's *Set Theory* [@kunen2011] is shorter and goes faster, and starts from the definition of an ordinal. T. Jech's *Set Theory* [@jech2003, Chapter 2] is the standard reference, and states the facts of this chapter in a few pages.
