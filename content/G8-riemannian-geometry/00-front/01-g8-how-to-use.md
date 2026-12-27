---
title: How to use this book
---

You live in a space of three dimensions with no edge and no missing points, and light runs along its shortest paths. You cannot leave this space, and you cannot see it from outside. What can you find out about its shape as a whole?

You make one kind of measurement. From a point you send a thin cone of light, and you measure the area of its cross-section at a small distance $t$. In ordinary space this area is a constant times $t^2$. Here it is always smaller, at each point and in each direction. It is the ordinary area times a factor $1 - ct^2 + \cdots$, where $c$ depends on the point and the direction. In all your measurements $c$ is at least $1/3$.

There is a space with $c = 1/3$ everywhere, the sphere $S^3$ of radius 1 in $\mathbb{R}^4$. The factor there is $(\sin t/t)^2$, which is 0.9967 at $t = 0.1$. Your space can have another shape than a sphere, and you have measured only near each point. Can it go on forever?

It cannot. No two points of the space have a distance greater than $\pi$. The space is compact. And there is a number $N$ such that each closed path, run through $N$ times, can be drawn together to a point. This is the Bonnet-Myers theorem, the milestone of this book. The sphere $S^3$ shows that $\pi$ is the best number. The theorem also needs one bound $c \ge 1/3$ for all points. There are complete spaces that go on forever and still have $c > 0$ everywhere, with $c$ close to 0 far away. @fig:g8-chapter-graph shows the twelve chapters of the book in four parts and how they depend on each other.

::: figure fig:g8-chapter-graph {fig=g8-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1 to 7 hold the proof of the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses chapters from which a path of arrows reaches it, so each of Chapters 8 to 12 needs Chapter 7 and the chapters before it. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

A Riemannian metric gives each tangent space of a manifold an inner product, and so it measures lengths and angles. Everything else in this book comes from it: straight lines, distance, volume and curvature. General relativity uses the same ideas for space and time. A robot arm, a set of images or a family of probability distributions is often a curved space too, and a mean or a shortest path in it needs the tools of this book.

The main question of the book goes from small to large. Curvature is a number that you can compute near one point. What does it say about the whole space? Positive curvature closes a space up. Curvature that is never positive unrolls it, so that its universal cover is a copy of $\mathbb{R}^n$. Curvature between two bounds makes its triangles thinner or fatter than those of a known space. Constant curvature leaves only a list of quotients of three models.

When you finish the book, you can:

- build metrics by products, quotients, submersions and warped products, and on Lie groups;
- differentiate sections of a vector bundle, transport vectors along curves, and compute the Levi-Civita connection;
- find geodesics from their equation, from symmetry and from submersions;
- compute the sectional, Ricci and scalar curvature by hand and with a program;
- use Jacobi fields to find conjugate points and to compare volumes;
- decide whether a manifold is complete, and find shortest geodesics;
- prove the theorems of Bonnet and Myers and of Synge;
- describe a manifold of nonpositive curvature by its universal cover and its fundamental group;
- compare triangles with those of a model space, by the theorems of Rauch and Toponogov;
- list the spaces of constant curvature as quotients of three models;
- compute the curvature and the maximal flats of a symmetric space;
- turn a bound on the curvature into a bound on harmonic forms, Killing fields and eigenvalues.

## Who this book is for

The book is for students in the first year of a graduate program who know manifolds, surfaces and the fundamental group. It is also for adults who learn on their own. G11 Characteristic Classes, C15 General Relativity, and the research volumes G20, G30, G44, N21 and N34 start from it.

You do not need connections, functional analysis or partial differential equations. You need these parts of earlier books.

- From G4 Manifolds: Chapters 1 to 10, Sections 11.1 to 11.4 and Chapter 12. Tensor fields, the Lie derivative and Killing fields in Chapter 7 and Lie groups in Chapter 12 are used most.
- From G3 Curves and Surfaces: its path toward this book, Chapters 3 to 10 and 12. G3 has geodesics, curvature and the theorem of Gauss and Bonnet for surfaces. This book starts each of these subjects with the case of surfaces, and it does not teach that case again.
- From G5 Algebraic Topology: Chapters 1 to 5. They give the fundamental group, covering spaces, the universal cover and the list of the compact surfaces. Section 9.7 has one more fact, which describes the first cohomology group by homomorphisms.
- From N3 Real Analysis: the theorems of Chapter 8 on differential equations, and the implicit function theorem in Chapter 11.
- From G1 Topology: proper maps, and Ascoli's theorem in Section 12.5.
- From A2 Advanced Linear Algebra: the signature of a form, tensor contraction and the Hodge star.

The closure of this book also holds A1, A3, A4, F1, F3, N1 and N2, and school volumes. Take the test @sec:g8-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves. Often the problem is the case of a surface that you know from G3, with a question that a surface cannot answer.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. An idea is first seen on the sphere, the flat plane and the hyperbolic plane. Then come the definitions, the theorems with full proofs, and examples in which the curvature is not constant. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the curvature of a metric that is given by a function, the conjugate points of an ellipsoid, a curve that shortens until it is a geodesic, and the mean of positive definite matrices. The programs are in the folder `examples/G8` of the source of the book, with tests that check their numbers against exact values.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has Riemannian metrics, the length of paths, covariant derivatives and their torsion, and covering maps. It has no curvature tensor and no geodesic of a Riemannian manifold, so most theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

A few theorems are stated without proof, because their proofs need other tools. The theorem of Hodge on harmonic forms is one of them, and the theorem that the isometries of a manifold form a Lie group is another. The text marks each of them and says where to find its proof. Six chapters end with a section whose title starts with "Link". It shows where the chapter meets a book outside the closure. These books are G11 Characteristic Classes, C8 Classical Mechanics, G17 Geometric Group Theory, G41 Comparison Geometry, G31 Hyperbolic 3-Manifolds and G12 Lie Groups. No later section of this book uses a Link section.

## How to read

Read with a pencil, and compute in two ways. A formula with indices tells you how to compute, and a formula without them tells you what the object is. When the text gives one, write the other for the unit sphere of dimension 2. Most errors with the curvature tensor are errors of sign, and the sphere finds them, since its curvature must come out as $+1$.

For each theorem that has a hypothesis on the curvature, ask three questions.

First, which curvature is it? A bound on the sectional curvature speaks of each plane, and it controls triangles. A bound on the Ricci curvature speaks of a mean over the planes that hold one direction. It controls volumes, diameters and closed 1-forms. A bound on the scalar curvature says much less.

Second, where is completeness used? The open upper half of a sphere has the same curvature as the sphere and is not compact. Almost every theorem from Chapter 7 on fails for it.

Third, for which space is the statement sharp? There you see each inequality of the proof become an equality.

A few spaces come back in many chapters. Test each new theorem on them.

- The sphere $S^n$, the flat torus $T^n$ and hyperbolic space $\mathbb{H}^n$, with the curvatures 1, 0 and $-1$.
- The product $S^1 \times S^2$. Its Ricci curvature is at least 0 and its fundamental group is infinite, so it lies at the border of the milestone.
- The paraboloid $z = x^2 + y^2$, which is complete with positive curvature and not compact.
- The complex projective space $\mathbb{C}P^n$ with $n \ge 2$, whose sectional curvatures fill the interval from 1 to 4.
- The group $SU(2)$ and the space of positive definite matrices, where geometry becomes algebra.

## Notation

$(M, g)$ is a connected Riemannian manifold of dimension $n$ without boundary, and each statement says whether it is complete or compact. $\langle X, Y \rangle$ is $g(X, Y)$ and $|X|$ is the length of $X$. $\mathfrak{X}(M)$ is the space of vector fields and $\Gamma(E)$ the space of sections of a bundle $E$. $\nabla_X Y$ is a covariant derivative, and $D_t$ is the covariant derivative along a curve. From Section 2.7 on, $\nabla$ is the Levi-Civita connection. $\nabla f$ is the gradient of a function, which G4 writes $\operatorname{grad} f$. A sum over an index that stands once above and once below is written without a sign for the sum.

Books differ in the sign of the curvature tensor. Here
$$ R(X, Y)Z = \nabla_X\nabla_Y Z - \nabla_Y\nabla_X Z - \nabla_{[X, Y]}Z , \qquad K(u, v) = \frac{\langle R(u, v)v, u \rangle}{|u|^2|v|^2 - \langle u, v \rangle^2} , $$
and the unit sphere has $K = 1$. do Carmo's book has the other sign for $R$ and the same $K$. $\mathrm{Ric}(Y, Z)$ is the trace of the map $X \mapsto R(X, Y)Z$, and $\mathrm{scal}$ is the trace of $\mathrm{Ric}$, so the unit sphere has $\mathrm{Ric} = (n - 1)g$ and $\mathrm{scal} = n(n - 1)$.

$\exp_p$ is the exponential map at $p$, and $d(p, q)$ is the Riemannian distance. $J$ is a Jacobi field along a geodesic $\gamma$. The function $\mathrm{sn}_k$ solves $f'' + kf = 0$ with $f(0) = 0$ and $f'(0) = 1$. It is $\sin t$ for $k = 1$, $t$ for $k = 0$ and $\sinh t$ for $k = -1$. $M_k^n$ is the model space of dimension $n$ and curvature $k$.

As in G4, $\Delta f$ is the divergence of $\nabla f$, so $\Delta = \sum_i \partial_i^2$ on $\mathbb{R}^n$. The Laplacian of Hodge on forms is $\Delta_H = d\delta + \delta d$. It has the other sign on functions, $\Delta_H f = -\Delta f$. A reference such as "G4, Section 7.7" points to a section of G4.

## The four parts

Part I, Chapters 1 to 3, builds the tools. Chapter 1 gives many metrics, most of them on manifolds that no picture in $\mathbb{R}^3$ shows. Chapter 2 finds the one good way to differentiate a vector field on a Riemannian manifold. Chapter 3 studies geodesics: the flow that they form, the exponential map, and the proof that short geodesics are shortest curves.

Part II, Chapters 4 to 6, is about curvature and completeness. Chapter 4 defines the curvature tensor and its traces, computes them for the examples of Chapter 1, and proves the theorem of Gauss and Bonnet for each metric on a compact surface. Chapter 5 measures how fast geodesics spread, by Jacobi's equation. Chapter 6 proves the theorem of Hopf and Rinow: in a complete manifold a shortest geodesic joins any two points.

Part III, Chapters 7 to 9, goes from curvature to topology. Chapter 7 proves the milestone by the second variation of length. Chapter 8 proves the theorem of Cartan and Hadamard for curvature that is never positive, and finds what it says about the fundamental group. Chapter 9 compares triangles with those of a model space, and it proves a sphere theorem.

Part IV, Chapters 10 to 12, has three subjects. Chapter 10 lists the spaces of constant curvature. Chapter 11 studies spaces with a symmetry at each point. It uses Chapter 8 as well. Chapter 12 counts harmonic forms and Killing fields by Bochner's method, and it uses the flat manifolds of Chapter 10. You can read Chapters 11 and 12 in either order.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:g8-chapter-graph checks this section by section.

- The milestone: Sections 1.1 to 1.3, 1.5, 1.6, 2.1 to 2.5, 2.7 and 3.1 to 3.5. Then read Sections 4.1 to 4.4, 4.6, 5.1 to 5.4, 6.1 to 6.3, 6.6, 7.1, 7.2 and 7.6.
- The path to G11 Characteristic Classes: Chapters 1 and 2, and Sections 3.1 to 3.5, 4.1 to 4.4 and 4.6 to 4.9.
- The path to G20 Geometric Flows and G41 Comparison Geometry: Chapters 1 to 10 and 12.
- The path to N21 Optimal Transport: Chapters 1 to 7. For N34 Minimal Surfaces and Min-Max Theory and for G44 Minimal Surfaces and Scalar Curvature, read Sections 12.1 to 12.3 and 12.6 to 12.8 too.
- The path to G30 Lattices and Rigidity and G31 Hyperbolic 3-Manifolds: Chapters 1 to 8, 10 and 11.
- The path to C15 General Relativity: Chapters 1 to 5, and Sections 6.1 to 6.3 and 7.1 to 7.3.
- A course of one semester: Sections 1.1 to 1.8, 2.1 to 2.5, 2.7, 2.8 and 3.1 to 3.7 for the tools. Then come Sections 4.1 to 4.6, 4.8, 5.1 to 5.7, 6.1 to 6.4, 6.6 and 6.7. Last come Sections 7.1 to 7.3, 7.6 to 7.8 and 8.1 to 8.3.
