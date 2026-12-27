---
title: How to use this book
---

Take a triangle drawn on paper and move it to another place on the page with the same size and shape. You can do this with at most three folds of the paper, each fold a reflection in a line. Take a triangle drawn on a ball and move it in the same way: again three reflections in great circles are enough. In the hyperbolic plane, where the angles of a triangle add up to less than $\pi$, the same statement holds. Felix Klein proposed in 1872 that a geometry is a set together with a group of motions, and that the theorems of the geometry are the properties that the motions keep. This book follows his plan. It studies the Euclidean plane and space with their groups of isometries, affine and projective geometry with their larger groups, and the sphere and the hyperbolic plane with groups of $3 \times 3$ matrices. It ends with the theorem that every isometry of the Euclidean plane, the sphere and the hyperbolic plane is a product of at most three reflections, proved once for all three. @fig:g2-chapter-graph shows the twelve chapters and how they depend on each other.

::: figure fig:g2-chapter-graph {fig=g2-front-chapter-graph width=0.95}
The twelve chapters of this book with short titles, colored by part. An arrow from one chapter to another says that the second chapter uses the first directly. The upper row runs from the axioms of the plane to the hyperboloid model. The middle row holds the groups of patterns and the affine chapters, and the lower row runs through projective geometry to the Erlangen program.
:::

## Why read it

Geometry is the oldest part of mathematics that is still taught in the form of its first books. Euclid's Elements were the model of a proof for two thousand years. In the nineteenth century the model broke: geometers found planes in which the parallel postulate fails, planes with points at infinity, and planes with a finite number of points. This book tells what came out of that break. The tools are those of A2 and A3: matrices, quadratic forms and groups.

These tools have uses outside mathematics. A crystal has one of 230 groups of symmetries, and the 17 groups of Chapter 4 are their plane form. A camera takes the plane of a page to the plane of a photograph by a projective map, and Chapter 9 computes the map that removes the perspective. Navigation on the Earth uses spherical trigonometry (Chapter 7). Special relativity uses the Lorentz group, which is the group of motions of the hyperbolic plane of Chapter 10. In mathematics this book leads to G25 Incidence Geometry and Buildings, to G3 Curves and Surfaces, where the hyperbolic plane comes back as a surface of constant curvature $-1$, and to G8 Riemannian Geometry.

When you finish the book, you can:

- read Euclid's postulates and Hilbert's axioms, prove theorems of neutral geometry from them, and build finite models of the incidence axioms;
- classify the isometries of the plane and of space, and write them as products of reflections;
- find the finite groups of rotations of space and the symmetry groups of the five Platonic solids;
- recognize the seven frieze groups and the seventeen wallpaper groups in a pattern;
- work in affine space with barycentric coordinates, and prove the theorems of Ceva, Menelaus, Carathéodory, Radon and Helly;
- classify conics and quadrics up to isometry and up to affine maps, with the signature of a form;
- solve spherical triangles, and find the area of a spherical triangle from its angles;
- work in the projective plane over any field, with the theorems of Desargues and Pappus and the finite planes;
- use projective maps, the fundamental theorem and the cross ratio, and prove Pascal's theorem;
- compute in the hyperboloid model of the hyperbolic plane, and solve hyperbolic triangles;
- move between the hyperboloid, the Poincaré disc, the half-plane and the Klein model, with inversion as the tool;
- state Klein's Erlangen program, and prove the three reflections theorem for the Euclidean plane, the sphere and the hyperbolic plane.

## Who this book is for

The book is for students in the second year of university who have finished A2 Advanced Linear Algebra and A3 Groups. It is also for adults who learn on their own and want to see the geometry of school again with the tools of linear algebra and group theory. You can read it with a group of friends: the figures of each section can be drawn by hand, and the results can be checked with a ruler, a compass or a short program.

From A1 Linear Algebra you need vectors, the dot product and the cross product (Chapter 1), and homogeneous coordinates (Section 6.7). You also need determinants (Chapter 7), eigenvalues (Chapter 8), orthogonal matrices (Chapter 10) and the spectral theorem with principal axes (Chapter 12). From A2 you need fields (Chapter 1) and bilinear and quadratic forms with their signature (Chapter 10). From A3 you need groups and the dihedral groups (Chapter 1), subgroups and cosets (Chapter 2), and homomorphisms and quotients (Chapter 3). You also need group actions with orbits and stabilizers (Chapter 4), the alternating groups (Chapter 6) and semidirect products (Chapter 7). You also need the geometry of school: congruent and similar triangles, the angle sum of a triangle, and the law of cosines, as S12, S16 and S19 teach them. This book does not teach these topics again. Each chapter starts with a short paragraph that recalls the results that it uses, with a reference, and then goes on.

Take the test @sec:g2-are-you-ready first. It takes about 60 minutes. Each answer names the section of A1, A2, A3 or the school book that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a figure, and then gives definitions, theorems with full proofs, and more examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. The last section of each chapter gives algorithms, with programs in the language Go. The programs are in the folder `examples/G2` of the source of the book, with tests that check them. They check the axioms of a finite plane, write an isometry as a product of reflections, list the rotations of the icosahedron and identify the group of a wallpaper pattern. Others find the conic through five points, solve spherical and hyperbolic triangles, compute in finite projective planes, remove the perspective from a photograph and draw tilings of the hyperbolic plane.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Some results of the book are also proved in Lean, a computer program that checks every step of a proof, in the Lean library of the series. F1 teaches how to read Lean, from Section 1.6 on. The Lean library Mathlib has inversion, reflections, affine spaces, projective spaces and the upper half-plane. It does not yet have the cross ratio, the wallpaper groups or the hyperboloid model, so some theorems of this book have no formal proof yet.

## How to read

Draw the figure. Before you read a proof, draw the configuration of the statement with a ruler and a compass, or let a computer draw it from coordinates. Then put coordinates on it and check the statement on one example with numbers. Most proofs of this book can be done in two ways, by a synthetic argument with lines and circles and by a computation with matrices. When the text gives one, try the other.

In Chapters 7 to 12 the same object has many models. The hyperbolic plane is a sheet of a hyperboloid, a disc and a half-plane, and a line of it is a section by a plane, an arc of a circle or a chord. Keep one example, such as the triangle with vertices at three given points, and follow it through each model.

## Notation

A point is $P$, $Q$ or $R$, a line is $\ell$, $m$ or $n$, and a plane in space is $\Pi$. The distance of two points is $|PQ|$ and the angle at $Q$ is $\angle PQR$. $\mathrm{E}^2$ and $\mathrm{E}^3$ are the Euclidean plane and space, $S^2$ is the unit sphere in $\mathbb{R}^3$, and $\mathbf{H}^2$ is the hyperbolic plane. The disc is $\mathbb{D}$ and the upper half-plane is $U$. The projective plane over a field $F$ is $\mathbf{P}^2(F)$, and a point of it in homogeneous coordinates is $[x : y : z]$, as in A1, Section 6.7.

The groups are those of A1 and A3: $\mathrm{GL}_n$, $\mathrm{SL}_n$ and $\mathrm{O}(n)$. The new groups are $\mathrm{SO}(n)$, the group $\mathrm{E}(n)$ of isometries of $\mathrm{E}^n$, the affine group $\mathrm{AGL}_n(F)$, the projective group $\mathrm{PGL}_{n+1}(F)$, and the Lorentz group $\mathrm{O}(2,1)$ with its subgroup $\mathrm{O}^+(2,1)$. $\operatorname{Isom}(X)$ is the group of isometries of a geometry $X$. The reflection in a line $\ell$ is $\sigma_\ell$, the rotation about $P$ by the angle $\theta$ is $\rho_{P,\theta}$, and the translation by $\mathbf{v}$ is $\tau_{\mathbf{v}}$. The cross ratio of four points is $(A, B; C, D)$ (Chapter 9), and inversion in the circle with centre $O$ and radius $r$ is $\iota_{O,r}$ (Chapter 11). In Chapters 10 to 12, $\langle \mathbf{x}, \mathbf{y} \rangle$ is the Lorentz form $x_1 y_1 + x_2 y_2 - x_3 y_3$, not the dot product. A reference such as "A3, Section 4.3" points to a section of A3.

## The four parts

Part I, Chapters 1 to 4, studies the Euclidean plane and space. Chapter 1 builds the plane from Hilbert's axioms and asks what the parallel postulate adds. Chapter 2 classifies the isometries of the plane and proves the three reflections theorem for it. Chapter 3 does the same for space and finds the finite groups of rotations, with the Platonic solids. Chapter 4 finds the groups of the patterns on a strip and on a wall. Part II, Chapters 5 and 6, forgets distance and keeps lines and ratios: affine geometry, and the conics and quadrics of a quadratic form. Part III, Chapters 7 to 9, studies the sphere and the projective plane, where any two lines meet. Part IV, Chapters 10 to 12, builds the hyperbolic plane from a form of signature $(2, 1)$ and draws it in the disc and the half-plane with inversion. Its last chapter puts all the geometries of the book into Klein's program.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core path, for one semester: Chapters 1, 2, 5 and 7 to 10, and Chapter 12.
- The short path to the milestone: Chapters 2, 7 and 10, with Sections 12.1, 12.3 and 12.5.
- The symmetry path, toward crystallography and G25: Chapters 2 to 4.
- The projective path, toward G7 Algebraic Varieties and G25: Chapters 5, 6, 8 and 9.
- The hyperbolic path, toward N5 Complex Analysis, G3 and G8: Chapters 7 and 10 to 12.
- The computing path: the last section of each chapter, read after the sections before it in its chapter.
