---
title: Two categories of linear algebra
---

Let $K$ be a field. Linear algebra of finite dimension can be done in two categories. The first is $\mathrm{Mat}_K$ of Chapter 1 (@def:cat-matrices). Its objects are the numbers $n \ge 0$, and a morphism from $n$ to $m$ is an $m \times n$ matrix, composed by the product of matrices. The second is $\mathsf{FinVect}_K$, the full subcategory of $\mathsf{Vect}_K$ whose objects are the spaces of finite dimension. Its morphisms are all linear maps.

## The functor between them

Chapter 2 gave a functor $M \colon \mathrm{Mat}_K \to \mathsf{FinVect}_K$. It sends $n$ to $K^n$ and a matrix $A$ to the map $x \mapsto Ax$, and it is fully faithful (@prop:fnt-mat-vect). So on morphisms nothing is lost and nothing is missed: the matrices of size $m \times n$ are the linear maps $K^n \to K^m$, one for one.

On objects the two categories look different. $\mathrm{Mat}_K$ has one object of each dimension. $\mathsf{FinVect}_K$ has many: the plane $K^2$, the polynomials of degree less than $2$, each plane through $0$ in $K^3$, and the space of the functions from a set with two elements to $K$. These spaces are all different, and they are all isomorphic, since two spaces of the same dimension are isomorphic (A1, @thm:isomorphic-iff-dimension). The objects of $\mathsf{FinVect}_K$ even form a proper class.

So no functor $G \colon \mathsf{FinVect}_K \to \mathrm{Mat}_K$ can be an inverse of $M$ in the sense of $\mathsf{Cat}$. If $M \circ G$ were the identity functor, then every space of finite dimension would be some $K^n$. But each space $V$ is isomorphic to exactly one $K^n$, namely the one with $n = \dim V$. A choice of a basis of $V$ gives such an isomorphism, and with it a matrix for every linear map. That is how A1 moved between maps and matrices.

## Three more cases

The same thing happens away from linear algebra.

1. *Sets.* The category $\mathsf{FinSet}$ has many sets with three elements. The full subcategory on the sets $\{0, 1, \dots, n - 1\}$ has one set of each size. A set with $n$ elements is isomorphic to $\{0, \dots, n - 1\}$, by a numbering of its elements.
2. *Groups.* The groups of order $2$, with the isomorphisms between them, form a groupoid. Its objects are the group $\{\pm 1\}$, the group $\mathbb{Z}/2$, the group of the rotations of the plane by $0$ and $\pi$, and many more. All are isomorphic, and each has exactly one automorphism, so each hom-set has exactly one element. The category with one object and one morphism describes the same structure.
3. *Orders.* A preorder can have $x \le y$ and $y \le x$ with $x \ne y$, for example the integers ordered by $x \le y$ when $|x| \le |y|$. There $-1$ and $1$ are isomorphic objects. The poset of the absolute values $0 < 1 < 2 < \dots$ keeps the same order with one object in each class.

In each case a category with many isomorphic objects is compared to a smaller category with fewer objects. A functor goes one way, and the other way needs a choice in each class: a basis, a numbering, an isomorphism or a representative. The composites are not identity functors, but they are naturally isomorphic to them. The next sections make this precise.

::: check chk:eqv-opening
1. How many morphisms from $2$ to $3$ does $\mathrm{Mat}_K$ have when $K$ has $q$ elements? How many linear maps $K^2 \to K^3$ are there?
2. Name three different objects of $\mathsf{FinVect}_{\mathbb{R}}$ of dimension $3$.
3. In the preorder of the integers with $x \le y$ when $|x| \le |y|$, which objects are isomorphic to $3$?
:::
