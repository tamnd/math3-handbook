---
title: What is left when d² = 0
---

## The derivative

Let $k$ be a field, and write $k[x]\,dx$ for a second copy of the space $k[x]$, whose elements we write as $g\,dx$. The derivative is the linear map
$$ d\colon k[x] \to k[x]\,dx, \qquad d(x^n) = n\,x^{n-1}\,dx . $$ {#eq:chcx-derivative}
Two spaces measure how far $d$ is from an isomorphism: the kernel $H^0$, and the cokernel $H^1$. The map $d$ sends each monomial to a multiple of one monomial, and different monomials go to multiples of different ones. So $H^0$ has the basis of the $x^n$ with $n = 0$ in $k$, and $H^1$ has the basis of the classes of the $x^{n-1}\,dx$ with $n \geq 1$ and $n = 0$ in $k$.

Over $\mathbb{Q}$ only $n = 0$ is $0$. So $H^0 = \mathbb{Q}$ and $H^1 = 0$: of two infinite spaces, one line is left. Over $\mathbb{F}_3$ the space $H^0$ has the basis $1, x^3, x^6, \dots$ and $H^1$ has the basis $x^2\,dx, x^5\,dx, x^8\,dx, \dots$. The elements of $H^1$ are the forms $g\,dx$ that have no integral. The two answers belong to the same formula, so the cohomology sees the characteristic of the field.

## A triangle and a table of zeros

A6 computes a second example (@prop:exsq-circle-homology). The filled triangle has three vertices, three edges and one face, and its complex $0 \to \mathbb{Z} \to \mathbb{Z}^3 \to \mathbb{Z}^3 \to 0$ has a basis of seven elements. Its homology is $\mathbb{Z}$ in degree $0$ and $0$ in the degrees $1$ and $2$. This is the homology of a single point.

The third example has nothing left at all. In the endless sequence
$$ \cdots \to \mathbb{Z}/4 \xrightarrow{\ 2\ } \mathbb{Z}/4 \xrightarrow{\ 2\ } \mathbb{Z}/4 \to \cdots $$ {#eq:chcx-periodic}
the kernel of each map is $\{0, 2\}$, and the image of each map is $\{0, 2\}$. So every quotient of a kernel by an image is $0$, as it is for the sequence of zero groups. Now apply the functor $- \otimes \mathbb{Z}/2$. Each group becomes $\mathbb{Z}/2$ and each map becomes multiplication by $2$ on $\mathbb{Z}/2$, which is $0$. The quotient is now $\mathbb{Z}/2$ in every degree. The functor has seen something that the first computation did not show.

## Two questions

These examples lead the chapter.

1. When do two complexes have the same cohomology for a reason that every additive functor keeps? @sec:chcx-homotopy answers this with homotopies. The derivative over $\mathbb{Q}$ and the triangle are of this kind.
2. What do we call a morphism that is an isomorphism on cohomology, with no more information? @sec:chcx-quasi-isomorphisms answers this. The morphism from @eq:chcx-periodic to zero is of this kind, and it is not of the first kind.

Later chapters replace a module by a complex with better terms, and then apply a functor. The first notion shows that the answer does not depend on the choice. The second is the reason that the answer carries information.

::: check chk:chcx-opening
1. Let $k = \mathbb{F}_2$. Write bases of $H^0$ and $H^1$ for the derivative.
2. Replace $\mathbb{Z}/4$ and the map $2$ in @eq:chcx-periodic by $\mathbb{Z}/8$ and the map $4$. What is the kernel of a map modulo the image of the map before?
:::
