---
title: Where to go next
---

You can now pass between equations, ideals, points and functions. You can find the dimension and the singular points of a variety, count the common points of two plane curves, and find the functions on a curve with given poles. You can blow up a point, and treat the lines of space as the points of a variety. You have proved that a smooth cubic surface has exactly 27 lines. These skills open several roads, and each of the books below needs other books as well.

## G13 Schemes

Chapter 12 described a variety as a space with functions, glued from affine pieces, and its last section named what this description leaves out. A scheme has a point for each prime ideal, and it can carry nilpotent functions, which remember that a point counts twice. It can also live over $\mathbb{Z}$, so that the ring of integers and a plane curve become spaces of the same kind. G13 builds this language from the affine pieces of Section 12.3 and the gluing of Section 12.4. Section 3.5 proved that projective varieties are complete. The milestone of G13 is the same theorem for schemes: projective morphisms are proper. It needs F6 Category Theory as well.

## A11 Algebraic Groups

The groups $\mathrm{GL}_n$ and $\mathrm{SL}_n$ of Section 1.7 are varieties whose multiplication is a morphism. A11 studies the affine varieties with such a multiplication. The flag varieties of Section 10.4 and the cells of Section 10.6 come back as quotients of a group and as its Bruhat cells. Its milestone is the classification of the split reductive groups by their root data. It needs A9 Lie Algebras and A10 Homological Algebra as well.

## G29 Singularities and G23 Stacks and Moduli

Section 6.5 sorted the double points of plane curves into the types $A_1$, $A_2$, $A_3$ and so on, and Section 9.4 resolved them by blowing up. G29 continues the list, and it treats the resolution of singularities in higher dimension, in characteristic 0 and in outline. Its milestone is Arnold's theorem that the simple singularities of functions are $A_k$, $D_k$, $E_6$, $E_7$ and $E_8$, where the letters are those of the root systems of A9. It needs G9 Differential Topology and N15 Several Complex Variables. The Grassmannian of Chapter 10 is a variety whose points are the lines of space. G23 studies such spaces for curves and other objects. It needs G14 Cohomology of Schemes and A11.

## G6 Riemann Surfaces and T4 Elliptic Curves

Over $\mathbb{C}$ the smooth projective curves of Chapter 8 are the compact Riemann surfaces. G6 proves the Riemann-Roch theorem again with harmonic forms, and shows that the genus counts the handles of the surface. T4 takes the cubics of Section 6.7 over the rational numbers. The group law on a cubic uses the theorem on nine points of Section 7.6. Both books are outside the closure of this one, and you can read them before or after it. T10 Abelian Varieties continues T4 in higher dimension, and needs G14 as well.

## A28 Tensor Rank

The Segre and Veronese embeddings of Chapter 3 and the matrices of bounded rank of Section 4.6 are the first examples of A28. It asks how many simple terms a tensor needs, and the theorem on the dimension of fibres gives a lower bound for a general tensor. Its milestone is the theorem of Alexander and Hirschowitz on sums of powers of linear forms. It needs A9 and D14 Computational Complexity.

## A30 Cluster Algebras

The Plücker coordinates of Section 10.2 satisfy relations with three terms, such as $p_{02}p_{13} = p_{01}p_{23} + p_{03}p_{12}$. A cluster algebra is built from exchanges of this shape. The milestone of A30 is the classification of the cluster algebras with finitely many clusters by the Dynkin diagrams. It needs A19 Quiver Representations.

## C32 Semidefinite Programming and Sums of Squares

This book worked over algebraically closed fields, where a polynomial that is never zero is constant. Over $\mathbb{R}$ this is false, and the question which polynomials are never negative has its own theory. C32 asks which of these polynomials are sums of squares, and finds the sums by optimization. Its milestone is Putinar's theorem with the convergence of the Lasserre hierarchy. It needs C7 Combinatorial Optimization and C17 Convex Analysis.

## F18 O-Minimality and Diophantine Geometry

F18 counts the rational points of sets that are defined with real functions such as the exponential function. It shows that such a set has few rational points outside its algebraic pieces. Its milestone is the counting theorem of Pila and Wilkie, with its use for products of modular curves. It uses the varieties and the dimension theory of Chapters 1 to 4. It needs F8 Model Theory and T7 Modular Forms.

## Other books

Five books cover much of the ground of this one, each with its own order and taste.

- I. R. Shafarevich, *Basic Algebraic Geometry 1*, is the closest to this book. It treats varieties of every dimension over an algebraically closed field, with many examples.
- J. Harris, *Algebraic Geometry: A First Course*, teaches through examples. Its lectures on Grassmannians, determinantal varieties and dimension go far beyond Chapters 4 and 10.
- M. Reid, *Undergraduate Algebraic Geometry*, is short. It goes from conics and cubics to the 27 lines, and uses little algebra.
- W. Fulton, *Algebraic Curves*, proves Bézout's theorem, Noether's theorem and the Riemann-Roch theorem for curves with full details.
- R. Hartshorne, *Algebraic Geometry*, starts with one chapter on varieties and then uses schemes and their cohomology. Read it with G13 and G14.

Reread your own notes with one question in mind. For each theorem, where did the proof use that $k$ is algebraically closed, and where did it use projective space? Over $\mathbb{R}$ a line can miss a parabola, and a line parallel to the axis meets it in one point of the plane and in one point at infinity. So the counts of this book need both conditions.
