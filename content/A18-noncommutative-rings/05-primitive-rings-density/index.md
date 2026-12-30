---
title: Primitive rings and Jacobson's density theorem
---

A ring acts on each of its simple modules. Jacobson's density theorem says that this action is as rich as it can be. The ring moves any finite list of vectors that are independent over the division ring of the module to any other list of the same length. A ring with a faithful simple module is left primitive. By the theorem, a left primitive ring is a matrix ring over a division ring $D$, or every matrix ring $M_n(D)$ is a quotient of one of its subrings. From this we get two theorems on rings in general. If every $x$ in a ring has $x^{n(x)} = x$ for some $n(x) > 1$, then the ring is commutative. If an algebra over a field $k$ has dimension less than $\lvert k \rvert$, then its radical is nil. @fig:prmt-opening shows the question that opens the chapter.

::: figure fig:prmt-opening {fig=a18-prmt-opening width=0.9}
The differential operator $a = x + (1 - x^2) \partial + (\tfrac12 x^3 - x) \partial^2$ of $A_1(\mathbb{Q})$ sends $1$ to $x$, $x$ to $1$ and $x^2$ to $0$. A triangular system of equations finds it in @sec:prmt-opening. The density theorem gives such an element for prescribed values on any independent vectors of any simple module.
:::

## Goals

After this chapter you can:

- decide whether a ring is left primitive, and find a faithful simple module and its division ring $D$;
- prove the density theorem, and use it to find ring elements with prescribed values;
- describe a left primitive ring as $M_n(D)$ or through the quotients $M_n(D)$ of its subrings, and show that a left Artinian left primitive ring is simple;
- write the Jacobson radical as the intersection of the primitive ideals, and put a semiprimitive ring inside a product of left primitive rings;
- prove Jacobson's theorem on rings with $x^{n(x)} = x$ and Amitsur's theorem on nil radicals.

## Prerequisites

You need [[simple-module|simple modules]] and [[schur-lemma|Schur's lemma]] from A6 (@def:ssm-simple-module, @prop:ssm-simple-cyclic, @thm:ssm-schur). You need the [[jacobson-radical|Jacobson radical]] (@def:jrad-jacobson-radical, @thm:jrad-characterizations, @prop:jrad-nil-in-radical, @thm:jrad-artinian-nilpotent), matrix rings over a [[division-ring]] (@thm:artw-matrix-simple, @thm:artw-artin-wedderburn), and [[wedderburn-little-theorem|Wedderburn's little theorem]] (@thm:csa-little-wedderburn). From A2 you need bases and dimension in infinite dimension (@thm:fld-basis-exists, @thm:fld-dimension-invariant) and [[zorns-lemma|Zorn's lemma]] (@thm:fld-zorn). From Chapter 1 you need the [[weyl-algebra|Weyl algebra]] and its simplicity (@thm:weya-simple), and from Chapter 3 you need [[prime-ring|prime rings]] and [[semiprime-ring|semiprime rings]] (@def:prsr-prime, @def:prsr-semiprime, @prop:prsr-artinian).
