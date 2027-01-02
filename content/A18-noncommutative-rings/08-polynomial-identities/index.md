---
title: Polynomial identities and Kaplansky's theorem
---

Every commutative ring satisfies the equation $xy - yx = 0$. Many rings that do not commute still satisfy an equation of this kind, with a noncommutative polynomial in place of $xy - yx$. For $2 \times 2$ matrices the square of $xy - yx$ commutes with every matrix. An algebra with such an equation is a PI-algebra. We show that the $n \times n$ matrices satisfy the standard identity of degree $2n$ and no identity of smaller degree. Kaplansky's theorem then says that a left primitive PI-algebra is a matrix ring over a division ring of finite dimension over its center. Shirshov's theorem on words gives the answer to Kurosh's question for PI-algebras: a finitely generated algebraic PI-algebra has finite dimension. @fig:plyi-opening shows the first example.

::: figure fig:plyi-opening {fig=a18-plyi-opening width=0.9}
For $a = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ and $b = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ the commutator $c = ab - ba$ has trace $0$ and determinant $8$, and $c^2 = -8 I$. For all $2 \times 2$ matrices $a, b$ over a commutative ring, $(ab - ba)^2$ is a scalar matrix (@sec:plyi-opening).
:::

## Goals

After this chapter you can:

- decide whether a polynomial is an identity of an algebra, and pass from an identity to a multilinear identity of no larger degree;
- show that an algebra of dimension less than $m$ satisfies the standard polynomial $s_m$, and that the free algebra and the Weyl algebra $A_1$ in characteristic $0$ satisfy no identity;
- prove that $M_n(k)$ satisfies $s_{2n}$ and no identity of degree less than $2n$;
- prove Kaplansky's theorem on left primitive PI-algebras;
- use uniformly recurrent words to prove Shirshov's theorem, and solve Kurosh's problem for PI-algebras;
- show that a nil one-sided ideal of a semiprime PI-algebra is zero.

## Prerequisites

You need the [[free-algebra]] $k\langle X \rangle$ (A6, @def:talg-free-algebra), the [[exterior-algebra]] and its basis (A6, @def:talg-exterior-algebra, @thm:talg-exterior-basis), the tensor product of algebras (A6, @thm:tnsm-algebra, @prop:tnsm-direct-sums) and the theorem of Cayley and Hamilton with its proof (A6, @thm:talg-cayley-hamilton). You need determinants and the [[adjugate]] (A1, @eq:det-formula, @def:adjugate). You need the [[jacobson-radical|Jacobson radical]] and [[nil-ideal|nil]] and [[nilpotent-ideal|nilpotent ideals]] (A6, @def:jrad-nil-ideal, @prop:jrad-nil-in-radical, @thm:jrad-artinian-nilpotent), and [[zorns-lemma|Zorn's lemma]] (A2, @thm:fld-zorn). From this volume you need the [[weyl-algebra|Weyl algebra]] (@prop:weya-basis, @prop:weya-operators), Jategaonkar's dichotomy (@thm:oreq-jategaonkar), [[semiprime-ring|semiprime rings]] (@def:prsr-semiprime, @prop:prsr-semiprime) and the structure of [[primitive-ring|left primitive rings]] (@thm:prmt-structure).
