---
title: Chain complexes and homology
---

Take the derivative as a linear map on the polynomials in one variable. Over the rational numbers every polynomial is a derivative, and only the constants have the derivative $0$. Over the field $\mathbb{F}_3$ with three elements the derivative of $x^3$ is $3x^2 = 0$, and no polynomial has the derivative $x^2$. @fig:chcx-derivative shows both cases. What does a map between two spaces remember, once we forget the names of the elements?

::: figure fig:chcx-derivative {fig=a10-chcx-derivative width=0.95}
The derivative $x^n \mapsto n x^{n-1}\,dx$ on the monomials. Left: over $\mathbb{Q}$ only the constant $1$ goes to $0$, and every monomial on the right is reached. Right: over $\mathbb{F}_3$ the monomials $1, x^3, x^6, \dots$ go to $0$, and $x^2\,dx$, $x^5\,dx$, $x^8\,dx$ and so on are not reached. The colored dots are the cohomology.
:::

A complex is a sequence of maps in which two steps in a row give $0$. This chapter builds the category of complexes in any abelian category, and the two ways to say that a morphism of complexes loses nothing. One is a homotopy, which every additive functor keeps. The other is an isomorphism on cohomology, which many functors destroy. The gap between the two is the subject of the book: derived functors exist because of it. The chapter also fixes the signs of the book, and it ends with a table of them.

## Goals

After this chapter you can:

- compute the cohomology of a complex, by hand and with the Smith normal form;
- prove a diagram lemma in any abelian category by a chase with covers;
- find a homotopy, and use one to show that a complex is contractible;
- tell a homotopy equivalence from a quasi-isomorphism, and say which functors keep which;
- shift and truncate a complex, and write the differentials of the Hom complex, of the tensor product and of the total complex with the right signs;
- show that a total complex is acyclic from its rows.

## Prerequisites

From F6, Chapter 9 you need [[additive-category|additive]] and [[abelian-category|abelian categories]] (@def:abc-abelian), and exactness in them. From A6, Chapter 2 you need the [[chain-complex|chain complexes]] of modules and their [[homology-of-complex|homology]] (@def:exsq-chain-complex), and from A6, Chapters 5 and 6 the tensor product of modules and the [[tensor-hom-adjunction|tensor-Hom adjunction]] (@thm:hadj-adjunction). A4, Chapter 9 has the Smith normal form (@thm:snf-smith).
