---
title: How to use this book
---

The surface of the Earth is round, but each page of an atlas is a flat map. Where two pages overlap, a rule turns the coordinates of one page into the coordinates of the other. A manifold is a space with such an atlas. Near each point it looks like an open set of $\mathbb{R}^n$, and calculus works in each chart. N2 Multivariable Calculus did calculus on open sets of $\mathbb{R}^n$, and G1 Topology studied spaces without coordinates. This book joins the two. It defines tangent vectors, vector fields, flows and differential forms on a manifold, and it shows that they do not depend on the chart. It ends with Stokes's theorem on a manifold, de Rham cohomology, the Frobenius theorem and the first facts on Lie groups. Four spaces come back in every chapter: the sphere $S^2$, the torus $T^2$, the real projective plane $\mathbb{R}P^2$ and the rotation group $SO(3)$. @fig:g4-chapter-graph shows the twelve chapters and how they depend on each other.

::: figure fig:g4-chapter-graph {fig=g4-front-chapter-graph width=0.95}
The twelve chapters of this book with short titles, colored by part. An arrow from one chapter to another says that the second chapter uses the first directly. The upper row goes from charts to tangent spaces and to the rank theorem, and the middle row adds Sard's theorem, bundles and tensors. The lower row runs from forms to Stokes's theorem, de Rham cohomology and the Frobenius theorem.
:::

## Why read it

Most spaces of modern mathematics and physics are manifolds. The positions of a rigid body form the group $SO(3)$, and the positions of a double pendulum form a torus. The states of a mechanical system form the cotangent bundle of its space of positions. Space and time in general relativity form a manifold of dimension 4, and the gauge theories of particle physics are built on Lie groups and bundles. In robotics the poses of an arm form a manifold, and a path planner works in its charts. In statistics and machine learning, data often lies near a manifold of small dimension in a space of large dimension. In mathematics this book is the base of G8 Riemannian Geometry, G9 Differential Topology, G12 Lie Groups and the volumes on mechanics and physics.

N2 proved Stokes's theorem for chains of cubes and for surfaces in space, and stated the Poincaré lemma. G1 defined topological manifolds and partitions of unity. This book proves Stokes's theorem for every compact oriented manifold with boundary (Chapter 9), and it proves the Poincaré lemma with a homotopy operator (Chapter 10). It also proves the theorems of Sard and Whitney (Chapter 4) and of Frobenius (Chapter 11). It computes the de Rham cohomology of spheres and tori, and shows that it does not change under a diffeomorphism (Chapter 10).

When you finish the book, you can:

- build a smooth manifold from an atlas, and show that $S^n$, $T^n$, $\mathbb{R}P^n$, the Grassmannians, $SO(3)$ and the closed ball are manifolds, with or without boundary;
- compute tangent spaces and differentials in charts, and move between velocities of curves, derivations and coordinates;
- use the rank theorem and regular values to show that a level set such as $O(n)$ or $SO(3)$ is a submanifold, and tell an embedding from an injective immersion;
- glue local objects with partitions of unity, prove Sard's theorem and embed a compact manifold of dimension $n$ in $\mathbb{R}^{2n+1}$;
- find the flow of a vector field, compute Lie brackets and Lie derivatives, and use them to test whether two flows commute;
- work with vector bundles, the tangent and the normal bundles, and Riemannian metrics;
- compute with differential forms on manifolds: the wedge product, the pullback, the exterior derivative, the interior product and Cartan's formula;
- decide whether a manifold is orientable, integrate a form over an oriented manifold, and prove and use Stokes's theorem;
- compute the de Rham cohomology of spheres, tori and $\mathbb{R}P^n$, and use the degree of a map;
- decide with the Frobenius theorem whether a field of planes has integral manifolds;
- compute the Lie algebra and the exponential map of a group of matrices, and prove that $SU(2)$ is a double cover of $SO(3)$.

## Who this book is for

The book is for students in the third year of university who have finished G1 Topology, A2 Advanced Linear Algebra and N2 Multivariable Calculus. It is also for adults who learn on their own and want the language of modern geometry and physics. You can read it with a group of friends: the pictures and the computations of each section are good to share and to check together.

From G1 you need Chapters 1 to 7 on spaces, maps, quotients, connectedness, compactness, countability and partitions of unity. You also need Sections 10.1, 10.2 and 10.4 on metrization and paracompact spaces, and Section 12.4 on the exponential law. From A2 you need quotients and duality (Chapters 2 and 3), bilinear forms (Chapter 10), tensor products (Chapter 11) and the exterior algebra (Chapter 12). From N2 you need the total derivative (Chapter 4), the inverse and implicit function theorems (Chapter 8), and change of variables (Chapter 11). You also need line integrals and Green's theorem (Chapters 12 and 13), the theorems of Stokes and Gauss (Chapter 15) and the first look at forms (Chapter 16). This book does not teach these topics again. Each chapter starts with a short paragraph that recalls the results that it uses, with a reference, and then goes on.

G3 Curves and Surfaces is not needed. If you have read it, the sections with the name "Link" at the end of some chapters are for you. They show how its surfaces, its first fundamental form and its Gauss-Bonnet theorem fit into this book. You can skip these sections.

Take the test @sec:g4-are-you-ready first. It takes about 60 minutes. Each answer names the section of G1, A2 or N2 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each new idea starts with an example on one of the four test spaces, with a picture, and only then comes the definition. Then come the theorems with full proofs, and more examples. A long proof starts with a plan in numbered steps. A box with the name "Pitfall" names an error that is easy to make.
5. Examples that fail. Each theorem comes with an example that shows why each hypothesis is needed. Among them are the line with two origins, the figure eight, the dense line on the torus, the Möbius band and the angle form on the punctured plane.
6. Algorithms. Each chapter has a section with a program in the language Go. The programs are in the folder `examples/G4` of the source of the book, with tests that check them. They check the transition maps of an atlas, find the rank of a map, follow the flow of a vector field and compute Lie brackets. They also compute wedge products and exterior derivatives, integrate forms over $S^2$ and $T^2$, find Betti numbers and compute the exponential of a matrix.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes, a summary and exercises. The notes give the history of the ideas, where they go in later mathematics, and other books.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems. Every exercise has a solution or a hint at the end of its chapter.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. The Lean library Mathlib has smooth manifolds, tangent spaces, Lie groups and the exterior derivative on open sets of a vector space, so many definitions of this book have a formal version. Each chapter has one exercise in Lean, a computer program that checks every step of a proof. F1 teaches how to read Lean, from Section 1.6 on.

## How to read

Draw the picture. A manifold has no picture of its own, but each of the four test spaces has one. $S^2$ is the sphere in space, $T^2$ is a square with its opposite sides glued, and $\mathbb{R}P^2$ is a disk with opposite points of its edge glued. $SO(3)$ is a ball of radius $\pi$ with opposite points of its edge glued. When a definition is abstract, test it on these four spaces first. Then compute the quantity of the theorem in two charts, and check that the two answers agree.

Many computations of this book are in coordinates, and an error of sign or of index is easy to make. Check each result on the sphere, where the two stereographic charts give every formula twice. The Go programs of the book can check the algebra, but do the first examples by hand.

## Notation

A manifold is $M$ or $N$, of dimension $n$, and a chart is $(U, \varphi)$ with the coordinates $(x^1, \dots, x^n)$. The indices of coordinates are upper and the indices of covectors are lower. The first five chapters do not use the summation convention. The closed upper half-space is $\mathbb{H}^n$.

The new symbols are these. Chapter 2 writes $C^\infty(M)$ for the smooth functions on $M$, $T_pM$ for the tangent space at $p$, $dF_p$ for the differential of a map $F$ at $p$, and $\partial/\partial x^i|_p$ for the coordinate tangent vectors. It also writes $TM$ for the tangent bundle, $T^*_pM$ and $T^*M$ for the cotangent space and the cotangent bundle, and $dx^i|_p$ for the coordinate covectors. Chapter 5 writes $\mathfrak{X}(M)$ for the vector fields, $\theta_t$ for a flow and $[X, Y]$ for the Lie bracket. Chapter 7 writes $g$ for a Riemannian metric and $\mathcal{L}_X$ for the Lie derivative. Chapter 8 writes $\Omega^k(M)$ for the $k$-forms, $F^*$ for the pullback and $\iota_X$ for the interior product. Chapter 9 writes $dV_g$ for the volume form of a metric, and $dA$ on a surface. Chapter 10 writes $H^k_{\mathrm{dR}}(M)$ for the de Rham cohomology, $b_k(M)$ for the Betti numbers and $\deg F$ for the degree of a map. Chapter 12 writes $G$ for a Lie group with the identity $e$, $\mathfrak{g}$ for its Lie algebra and $\exp$ for its exponential map. G3 uses $\exp_p$ and $N$ with other meanings, and the context keeps them apart. A reference such as "N2, Section 8.3" points to a section of N2.

## The four parts

Part I, Chapters 1 to 4, builds the objects. Chapter 1 defines smooth manifolds by their atlases, and Chapter 2 defines smooth maps, tangent vectors and differentials. Chapter 3 proves the rank theorem and studies submersions, immersions, embeddings and submanifolds. Chapter 4 builds bump functions and partitions of unity, and proves the theorems of Sard and Whitney. Part II, Chapters 5 to 7, puts fields on a manifold. Chapter 5 studies vector fields, their flows and the Lie bracket. Chapter 6 studies vector bundles, and Chapter 7 studies tensor fields, Riemannian metrics and the Lie derivative. Part III, Chapters 8 to 10, integrates. Chapter 8 defines differential forms on a manifold and the exterior derivative. Chapter 9 defines orientation, integrates forms and proves Stokes's theorem. Chapter 10 builds de Rham cohomology and computes it for spheres, tori and projective spaces. Part IV, Chapters 11 and 12, studies two kinds of structure. Chapter 11 proves the Frobenius theorem on fields of planes, and Chapter 12 is a first look at Lie groups.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core path, for one semester: Chapters 1 to 5 and 7 to 9, and Sections 10.1 to 10.4.
- The short path to the milestone: Chapters 1 and 2, Sections 3.1 to 3.5, 4.1 to 4.3, 7.1 and 7.2, and Chapters 8 to 10.
- The Lie group path, toward G12 Lie Groups and the volumes on physics: Chapters 1 to 3, 5 and 12, and Section 7.3.
- The path toward G8 Riemannian Geometry: Chapters 1 to 10, Sections 11.1 to 11.4, and Chapter 12.
- The computing path: the sections of each chapter that carry Go programs, each after the sections before it in its chapter, with the Compute exercises.
