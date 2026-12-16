---
title: Notes
---

## History

Georg Cantor defined the sum and the product of his transfinite numbers in 1883, in the same paper that introduced them [@cantor1883]. In that paper he wrote the multiplier on the left. His later accounts reversed this. The first part of his *Beiträge* of 1895 defines the sum and the product of order types, with the multiplicand on the left and the multiplier on the right, as in this chapter [@cantor1895]. The second part, of 1897, applies them to the ordinal numbers of well-ordered sets [@cantor1897]. Its sections on the second number class, the countable ordinals, treat the powers $\gamma^\alpha$, the normal form in base $\omega$ of @thm:oar-cantor-normal-form, and the epsilon numbers. There Cantor singles out $\varepsilon_0$ as the least epsilon number.

Gerhard Gentzen proved in 1936 that the arithmetic of the natural numbers is consistent [@gentzen1936]. His proof uses transfinite induction up to $\varepsilon_0$. This gave the ordinals below $\varepsilon_0$ a place in logic. Reuben Goodstein's paper of 1944 grew out of Gentzen's work, and its first title was "A note on Gentzen's theorem" [@rathjen2015]. Paul Bernays refereed it, and it appeared as "On the restricted ordinal theorem" [@goodstein1944]. The restricted ordinal theorem says that each strictly descending sequence of ordinals below $\varepsilon_0$ is finite. Goodstein proved it equivalent to a statement about the natural numbers, which is now read as @thm:oar-goodstein.

Laurie Kirby and Jeff Paris proved in 1982 that Peano arithmetic cannot prove Goodstein's theorem [@kirby1982]. Their proof uses nonstandard models of arithmetic, and the same paper introduces the hydra game, a second statement of this kind. Rathjen gives the history and a newer proof [@rathjen2015]. For the sequence of 4, the first term equal to $0$ is the term with index $3 \cdot 2^{402653211} - 3$ [@oeisa056193].

## Where it goes

Chapter 6 defines the sum, product and power of cardinals. They differ from the operations of this chapter: as cardinals $1 + \aleph_0 = \aleph_0 + 1$, while as ordinals $1 + \omega \ne \omega + 1$. Chapter 8 computes the cofinality of the ordinals below $\varepsilon_0$ from their normal forms, with the package `examples/F3/cnf`. Chapter 10 gives each set a rank, an ordinal, and uses the arithmetic of this chapter to place sets at their stages.

F2 treats Peano arithmetic as a first-order theory, and its models. Goodstein's theorem is a statement about natural numbers that is true, by the proof of this chapter, and that Peano arithmetic cannot prove.

## Other books

T. Jech's *Set Theory* [@jech2003, Chapter 2] treats ordinal arithmetic and the normal form in a few pages. K. Kunen's *Set Theory* [@kunen2011] and H. Enderton's *Elements of Set Theory* [@enderton1977] also treat ordinal arithmetic.
