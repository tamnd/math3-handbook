---
title: How to use this book
---

Two particles move on a line. Their forces come from a potential energy, which may change with time. The state of the system is a point $(q_1, p_1, q_2, p_2)$ of $\mathbb{R}^4$, with two positions and two momenta. You do not know the state exactly. You only know that it lies in a ball of radius 1. This ball has the volume $\frac{\pi^2}{2} \approx 4.93$, and its shadow on the plane of $(q_1, p_1)$ is a disc of area $\pi \approx 3.14$.

You may choose this energy. Can it bring all these states to a place where the first particle is known better, so that $(q_1, p_1)$ lies in a disc of radius .9? The area of this disc is only about 2.54. The second particle does not matter, and its state may be anywhere. Liouville's theorem says that the motion keeps the volume in $\mathbb{R}^4$. That is no obstacle. Multiply $q_1$ and $p_1$ by .9, and divide $q_2$ and $p_2$ by .9. This map keeps the volume, and it puts the ball where you want it.

In 1985 Mikhail Gromov proved that no motion of mechanics can do this. The states of the ball never fit into the set of all points with $(q_1, p_1)$ in a disc of a smaller radius. It does not help to make the ball long and thin on the way. You can know $q_1$ as well as you like, if you accept a large error in $p_1$. You cannot have a small disc for the pair.

This is the non-squeezing theorem, and it is the milestone of the book. It says that the maps of mechanics keep something finer than volume. They keep the form $\omega = dq_1 \wedge dp_1 + dq_2 \wedge dp_2$, which adds up the areas of two shadows with their signs. Symplectic geometry is the study of the spaces that carry such a form. Near a point all of them look the same, so there is no curvature to measure. The differences appear only in the large. @fig:g16-chapter-graph shows the way through the book.

::: figure fig:g16-chapter-graph {fig=g16-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1, 2, 3 and 10 lead to the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. Often only a few sections of the earlier chapter are needed. For example, the milestone needs one section of Chapter 3. The arrow from 9 to 10 is there for Gromov's own proof, and Chapter 10 also has a complete proof that does not use Chapter 9.
:::

## Why read it

Symplectic geometry began as the language of mechanics. A program that follows the planets for millions of years often uses a method whose every step is a symplectic map. With many other methods the energy drifts. A symmetry of a mechanical system makes the system smaller, and the book turns this into a construction of new spaces.

The subject is also a meeting place inside mathematics. The diagonals of the Hermitian matrices with eigenvalues 3, 2 and 1 fill a hexagon in a plane, and the reason is a theorem on moment maps. The shapes of a closed chain of four rods in space form a sphere with an area form, for most lengths of the rods. Closed orbits, fixed points, knots tangent to a field of planes and curves in complex space all have a place here.

When you finish the book, you can:

- find the normal form of an ellipsoid under linear symplectic maps, and read its width from it;
- prove Darboux's theorem, Moser's theorem and Weinstein's neighborhood theorem with one method;
- decide if the cohomology of a closed manifold leaves room for a symplectic form;
- decide if a field that keeps the form comes from a function, and compute the flux if it does not;
- compute the moment map of a rotation, of a linear action and of the conjugation of matrices;
- reduce a phase space by a symmetry, and build projective spaces, Grassmannians and polygon spaces in this way;
- prove the convexity theorem, and read the volume and the fixed points of a toric manifold from its polytope;
- find the closed Reeb orbits of an ellipsoid, and prove that nearby contact structures are the same;
- say what a $J$-holomorphic curve is, why its area is least, and how a bubble forms;
- prove that no symplectic map squeezes a ball into a thinner cylinder;
- prove that a smooth uniform limit of symplectic maps is symplectic, and bound the energy that moves a ball;
- count the fixed points of a Hamiltonian map of a torus from below.

## Who this book is for

The book is for students in the first years of a graduate program who have finished G5 Algebraic Topology and C8 Classical Mechanics. It is also for adults who learn on their own. Three later volumes use it directly, one on Floer theory, one on celestial mechanics and one on mirror symmetry.

You do not need Riemannian geometry, partial differential equations or the theory of compact Lie groups. You need these parts of earlier books.

- From G4 Manifolds: Chapters 1 to 3 on manifolds and level sets, Sections 4.2 and 4.4 on partitions of unity and Sard's theorem, and Chapter 5 on flows. Then Section 6.5 on tubes, and Sections 7.3, 7.5 and 7.6 on metrics and Lie derivatives.
- Also from G4: Chapters 8 to 10 on forms, Stokes's theorem and de Rham groups. Chapter 11 on plane fields is needed for Chapters 6 and 8, and Chapter 12 on Lie groups is needed from Chapter 5 on.
- From G5: Sections 4.2 to 4.5 on coverings, and Section 5.6 on closed surfaces. Also Section 8.2 on degree, Section 8.5 on the Euler characteristic, and Chapters 9 to 11 on the cup product and duality.
- From C8: Sections 7.3 to 7.6 on phase space, and Sections 8.1 to 8.4 on canonical maps and Poisson brackets. Sections 5.4, 9.1 and 10.5 help with the examples.
- From A2 Advanced Linear Algebra: Sections 9.3, 9.6 and 9.7 on Hermitian matrices, and Section 10.6 on alternating forms.
- From N2, N3 and N4: the inverse function theorem, compact sets and uniform limits, and the dependence of a flow on its start.

Take the test @sec:g16-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure on an example with numbers, and in most chapters a question. Some of these questions get only a part of the answer, and the text says so.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems, most of them with full proofs, and worked examples with numbers. Some long proofs start with a plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter has programs in the language Go. Examples are the normal form of an ellipsoid, the polytope of a toric manifold, and a periodic orbit found as a critical point. The programs are in the folder `examples/G16` of the source of the book, with tests that check the numbers of the text.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has the group of symplectic matrices, convex hulls and the exterior derivative of a form on a normed space. We found no symplectic manifold in it, no moment map, no contact form and no capacity. So most theorems of this book still wait for a proof in Mathlib. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section except Section 7.9: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea. Four stars (★★★★) are harder problems, and each of them comes from a paper, a book or lecture notes that it names. Not every chapter has one. Every exercise has a solution at the end of its chapter.

Some theorems are stated without proof, because their proofs need tools that this book does not have. Two of them are the compactness theorem for holomorphic curves and the theorem that a holomorphic sphere passes through each point of certain manifolds. For nearly all of them the text names the source, and in most cases it says that the theorem is only stated. A few results rest on a stated theorem, for example Gromov's own proof in Section 10.3 and the corollary on surfaces in $\mathbb{R}^4$ in Section 4.6. The proof does not always say so. Some proofs also use a theorem that an earlier book states without proof, for example the Künneth formula in Section 7.8.

When the text says that a question is open, it often gives a date. In 2026 several preprints claimed answers to questions of this field. A preprint of 2026 is named with its date, and no proof of the book uses it.

Two sections show where a chapter meets another volume. They have the word "Link" in their heading, and they are at the ends of Chapters 7 and 12. No later section uses them.

## How to read

Much of this book is about spaces of dimension 4 and more, which nobody can see. Three questions help.

1. What does it say in the plane? In dimension 2 a symplectic form is an area form, and a symplectic map is a map that keeps area and orientation. Read each statement there first.
2. What are the shadows? Draw the planes of $(q_1, p_1)$ and $(q_2, p_2)$, and ask what happens in each. For a torus action draw the image of the moment map, which has half the dimension.
3. Is the statement local or global? If it is local, look for the method of Moser, which joins two forms by a path. If it is global, look for a closed orbit, a fixed point or an area that cannot shrink.

Some objects come back in many chapters. Test each new definition on them.

- The unit sphere in $\mathbb{R}^3$ with its area form. Rotation about the vertical axis belongs to the height function.
- The space $\mathbb{C}^n$ with the circle action that multiplies each coordinate by the same number. It leads to projective space.
- The torus $T^2$. A translation keeps the area, and it does not come from a function on the torus.
- The ellipsoid $E(1, 2)$ in $\mathbb{R}^4$, with the closed orbits on its boundary.
- The Hermitian matrices with a fixed list of eigenvalues.
- The contact form $dz - p \, dq$ on $\mathbb{R}^3$, whose planes no surface can follow.

## Notation

The signs are those of G4 and C8, and they are the same in all chapters. Other books have other signs, so compare before you copy a formula.

The coordinates of $\mathbb{R}^{2n}$ are $q_1, \ldots, q_n, p_1, \ldots, p_n$. The standard form is $\omega_0 = \sum dq_i \wedge dp_i = -d\lambda$ with $\lambda = \sum p_i \, dq_i$. The Hamiltonian field $X_H$ of a function $H$ is given by $\omega(X_H, \cdot) = dH$. This gives Hamilton's equations $q' = \frac{\partial H}{\partial p}$ and $p' = -\frac{\partial H}{\partial q}$. The Poisson bracket is $\{f, g\} = \omega(X_f, X_g)$.

We write $z_j = q_j + i p_j$, and $J_0$ is the multiplication by $i$. So $J_0(q, p) = (-p, q)$ and $\omega_0(v, w) = \langle J_0 v, w \rangle$. The matrix that C8 calls $J$ is $-J_0$. The flow of the function $\pi \lvert z \rvert^2$ turns the plane clockwise, once in each unit of time.

All actions and capacities are areas. The open ball of radius $r$ is $B^{2n}(r)$, and the cylinder $Z(R)$ is the set of all points of $\mathbb{R}^{2n}$ with $q_1^2 + p_1^2 < R^2$. The ellipsoid $E(a_1, \ldots, a_n)$ is the set with $\sum \frac{\pi \lvert z_j \rvert^2}{a_j} < 1$. Its section by the plane of $z_j$ is a disc of area $a_j$. So $B^{2n}(r)$ is the ellipsoid with all $a_j = \pi r^2$.

A moment map $\mu$ satisfies $d\langle \mu, \xi \rangle = \omega(\xi_M, \cdot)$, where $\xi_M$ is the field of the element $\xi$ of the Lie algebra. The torus $T^n$ is $\mathbb{R}^n/\mathbb{Z}^n$, and its moment map on $\mathbb{C}^n$ is $\mu(z) = (\pi \lvert z_1 \rvert^2, \ldots, \pi \lvert z_n \rvert^2)$. Manifolds and maps are smooth unless the text says otherwise. A reference such as "G4, Section 8.5" points to a section of G4.

## The four parts

Part I, Chapters 1 to 4, is the local theory. Chapter 1 is linear algebra, and it already has a linear form of the milestone. Chapter 2 proves that all symplectic manifolds of one dimension look the same near a point. Chapter 3 studies the flows that keep the form, and it separates those that come from a function from the others. Chapter 4 looks at submanifolds of half the dimension on which the form vanishes, such as the level tori of C8.

Part II, Chapters 5 to 7, is on symmetry. A group that acts gives a moment map, and momentum and angular momentum are examples of it. In Chapter 6 the moment map makes a manifold smaller, and many known spaces appear in this way. In Chapter 7 the group is a torus, and the image of the moment map is a convex polytope. If the torus is as large as possible, the polytope determines the manifold.

Part III, Chapters 8 and 9, has two tools that reach further. Chapter 8 treats contact forms, the partners of symplectic forms in odd dimensions, with their closed orbits. Chapter 9 treats maps from surfaces that are holomorphic for an almost complex structure, and it proves that their area cannot be small.

Part IV, Chapters 10 to 12, is on rigidity. Chapter 10 proves the milestone twice, once with a theorem on spheres that is only stated, and once with every step. Chapter 11 turns the milestone into a way to measure sets and maps. In Chapter 12 a Hamiltonian map of a torus of dimension $2n$ has at least $2n + 1$ fixed points. The last chapter ends at the door of Floer theory.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions and proofs of its sections use, and the program of @fig:g16-chapter-graph checks this section by section. Some sections also state a result from outside the path, or name one to compare. The statement is enough there. The first section of each chapter is its opening question, and it is short, so read it as well.

- The milestone: Sections 1.2 to 1.4, 1.7, 1.8, 2.2, 2.4, 2.5, 2.8 and 3.2. Then read Sections 10.2 and 10.4 to 10.8.
- Gromov's own proof: Sections 1.2 to 1.5, 1.7, 1.8, 2.2, 9.2, 9.4 to 9.8, 10.2 and 10.3.
- Symmetry: Sections 1.2 to 1.4, 2.2, 2.4, 2.5, 2.7, 3.2, 3.5, 3.7, 4.2 and 4.3. Then read Sections 5.2 to 5.8, 6.2 and 6.4 to 6.8.
- Toric manifolds: Sections 1.2 to 1.4, 2.2, 2.4, 2.5, 2.7, 3.2, 3.3, 3.5 and 3.7. Then read Sections 5.2 to 5.5, 5.8, 6.2, 6.4, 6.8 and 7.2 to 7.8.
- Contact geometry: Sections 1.2 to 1.4, 2.2, 2.4, 2.5, 2.7, 3.2, 3.6 and 4.2 to 4.4. Then read Sections 6.2 and 8.2 to 8.8.
- Mechanics: Sections 1.2 to 1.5, 2.2, 2.4, 2.5, 2.7, 3.2, 3.3, 3.5 to 3.8 and 4.2 to 4.4. Then read Sections 5.2 to 5.5, 5.8, 6.2, 6.4, 6.5, 8.2, 8.3, 8.5 and 8.8.
- Fixed points: Sections 1.2 to 1.4, 2.2, 2.4, 2.5, 2.7, 3.2 to 3.4 and 4.2 to 4.5. Then read Sections 12.2 to 12.8.
- Capacities: Sections 1.2 to 1.4, 1.7 to 1.9, 2.2, 2.4, 2.5, 2.8, 3.2, 3.3 and 3.6. Then read Sections 6.2, 8.2, 8.3, 10.2, 10.4 to 10.8 and 11.2 to 11.9.
- A course of one semester: Sections 1.2 to 1.4, 1.7, 1.8, 2.2 to 2.8 and 3.2 to 3.7. Then read Sections 4.2 to 4.4, 5.2 to 5.5, 5.8, 6.2, 6.4 and 6.5. Last come Sections 7.2 to 7.5, 8.2 to 8.5, 10.2, 10.4 to 10.8 and 11.2.
- The path to Floer theory: Sections 1.2 to 1.8, 2.2, 2.4, 2.5, 2.7, 2.8, 3.2 to 3.4 and 3.6. Then read Sections 4.2 to 4.5, 4.7, 4.8, 6.2, 8.2, 8.3, 9.2, 9.4 and 9.6 to 9.8. Last come Sections 10.2, 10.4 to 10.8, 11.2, 11.6, 11.7, 12.2 to 12.5, 12.7 and 12.8.
- The path to complex geometry: Sections 1.2 to 1.5, 2.2 to 2.5, 2.7, 3.2, 3.3, 3.5 and 3.7. Then read Sections 4.2, 4.3, 5.2 to 5.5, 5.8, 6.2, 6.4, 6.5 and 6.8. Last come Sections 7.2 to 7.4, 7.6 to 7.8, 9.2 to 9.4 and 9.6.
