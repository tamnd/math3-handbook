---
title: How to use this book
---

Take a smooth surface in the complex projective space $\mathbb{C}P^3$ that is given by one polynomial of degree $d$. It is a closed manifold $M$ of real dimension 4. We attach two numbers to it.

The first number comes from counting. Two closed oriented surfaces in $M$ meet in finitely many points after a small push, and each point has a sign. These counts give a symmetric matrix of integers, the intersection form of $M$. The number of its positive eigenvalues minus the number of its negative ones is the signature $\sigma(M)$.

The second number comes from measuring. Choose a Riemannian metric on $M$, and let $\Omega$ be the curvature matrix of its connection. Then integrate:
$$ p(M) = -\frac{1}{8\pi^2} \int_M \operatorname{tr}(\Omega \wedge \Omega) . $$
Nothing in this formula says that the result is an integer, or that a different metric gives the same result. Here are both numbers for the first degrees.

| $d$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $\sigma(M)$ | 1 | 0 | $-5$ | $-16$ | $-35$ |
| $p(M)$ | 3 | 0 | $-15$ | $-48$ | $-105$ |

In each column the second number is three times the first. This holds for each closed oriented manifold of dimension 4, with each metric. So an integral of curvature is an integer that 3 divides, and it knows the signs in a matrix of intersections.

Why is this true? The proof goes in three steps. First, $p(M)$ depends on the tangent bundle of $M$ and not on the metric. It is the value of a characteristic class. Second, both numbers are 0 when $M$ is the boundary of a compact oriented manifold of dimension 5. Third, for each $M$ there is a number $m \ge 1$ such that $m$ copies of $M$ and some copies of $\mathbb{C}P^2$, with one of its two orientations, together form such a boundary. So it is enough to know both numbers for $\mathbb{C}P^2$, and there they are 1 and 3.

This is the first case of the signature theorem of Hirzebruch, which holds in all dimensions $4k$. The theorem is the milestone of the book. @fig:g11-chapter-graph shows the way to it and what follows.

::: figure fig:g11-chapter-graph {fig=g11-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded chapters have sections on the shortest path to the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

A vector bundle puts a vector space at each point of a space. The tangent planes of a sphere are one example, and the lines through 0 in a plane are another. Each small piece of a bundle is a product, so nothing can be seen there. The bundle can still turn as a whole, as the Möbius band does. A characteristic class measures this turning by a class in cohomology.

The method is always the same. A bundle of rank $k$ is a map to a Grassmannian, the space of all $k$-planes. So each class in the cohomology of the Grassmannian gives a class for each bundle. To compute with it you go to a space where the bundle is a sum of lines, you compute with polynomials there, and you come back without a loss.

The classes answer questions that seem to have nothing to do with bundles. Each smooth cubic surface in $\mathbb{C}P^3$ has exactly 27 lines. The projective space $\mathbb{R}P^4$ has no immersion in $\mathbb{R}^6$. Of the spheres of positive dimension only $S^1$, $S^3$ and $S^7$ have a basis of tangent vectors at each point that depends continuously on the point. There are closed manifolds that are homotopy equivalent but not diffeomorphic.

When you finish the book, you can:

- describe a vector bundle over a compact space by a map to a Grassmannian, and count the bundles over a sphere;
- compute the classes of Stiefel and Whitney, Chern, Pontryagin and Euler for projective spaces, Grassmannians and hypersurfaces;
- show that a projective space is not parallelizable, or has no immersion in a given $\mathbb{R}^m$;
- count the zeros of a section, for example the lines on a cubic surface;
- go from the curvature of a connection to a class, and prove the theorem of Gauss, Bonnet and Chern;
- decide from finitely many numbers whether some multiple of a closed oriented manifold is a boundary;
- find the homotopy groups of spheres up to torsion;
- compute K-groups of spheres and projective spaces, and use them to find the parallelizable spheres;
- compute a signature from Pontryagin numbers, and use that the result is an integer;
- read the index theorem, and find the Euler characteristic, the signature and the Todd genus in it.

## Who this book is for

The book is for graduate students, and for adults who learn on their own. You know cohomology rings and Poincaré duality, smooth manifolds and differential forms, connections and curvature. You have met transverse maps and cobordism. You have seen the tangent bundle, the Möbius band and the tautological bundle. You have not yet seen a class that belongs to a bundle.

You need these parts of earlier books.

- From G4 Manifolds: Sections 6.1 to 6.7 on vector bundles. Section 1.5 has the Grassmannians as manifolds, and Section 3.4 has embedded submanifolds. Sections 2.6 and 3.1 have the double cover of the projective plane and immersions. Sections 4.2 and 4.5 have partitions of unity and embeddings, and Sections 9.1 and 9.3 have orientations. Sections 10.1 to 10.7 are on de Rham cohomology.
- From G5 Algebraic Topology: Sections 1.1, 1.2 and 1.6 on homotopies and their extensions, and Sections 5.2, 5.3 and 8.6 on CW complexes. Sections 2.3 and 2.5 have the fundamental group and the circle, and Sections 4.2, 4.3 and 4.5 have covering spaces. Section 4.7 has the rotation group, and Section 5.1 has the cells of the projective spaces. Sections 7.2 to 7.5, 8.2 and 8.3 are on homology. Sections 9.4 to 9.7 and 10.2 to 10.5 have cohomology and its products, and Section 10.7 has the Hopf invariant. Sections 11.2 to 11.6 are on fundamental classes and duality.
- From G8 Riemannian Geometry: Sections 2.2 and 2.4 to 2.6 on connections of vector bundles and their curvature. Only Chapter 7 uses them.
- From G9 Differential Topology: Sections 2.3 and 2.4 on transverse maps, 4.2 to 4.7 on oriented intersections, and 5.2 to 5.5 and 5.8 on tubes and collars. The solutions of Chapter 2 use Section 1.6 on regular values. Sections 6.3 and 6.5 are on Morse functions, and Sections 8.2 and 8.4 to 8.6 are on cobordism. Section 1.7 puts each manifold in a Euclidean space as a closed set.
- From A2 Advanced Linear Algebra: Sections 11.2, 11.3, 12.2 and 12.3 on tensor products and exterior powers, and Sections 9.1 and 9.3 on normal forms of matrices.
- From G1 Topology: Sections 6.3, 7.3 and 10.4 on normal spaces and partitions of unity. Sections 2.5, 3.3, 5.2 and 5.5 have final topologies, quotients and compact sets. Sections 12.3 and 12.4 have the compact-open topology and the exponential law.

You do not need homotopy theory, spectral sequences, Lie groups, complex analysis or partial differential equations. The book defines homotopy groups and fibrations in Section 1.7 and proves what it needs. Take the test @sec:g11-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question that the chapter answers, on a line bundle or a sphere with small numbers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples. You see each new class first on a bundle over a circle, a sphere or a projective space. A long proof starts with its plan. A box with the name "Pitfall" names an error that is easy to make.
5. Programs. They compute the numbers of the text, such as the cells of a Grassmannian or a table of Pontryagin numbers. They are written in the language Go, in the folder `examples/G11` of the source of the book, with tests that check the numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has vector bundles, symmetric polynomials and power series. In the version of December 2026 we found no characteristic class in it. So most theorems of this book still wait for a proof in Mathlib. Each chapter has one exercise in Lean. A box with the name "In Lean" gives a statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

The book states some theorems without proof, because their proofs need tools that it does not have. The largest one is the index theorem of Atiyah and Singer in Chapter 12. The book proves how the topological side is computed, and N28 Index Theory will have the rest of the proof. Two others are the structure of the unoriented cobordism ring and the periodicity of real K-theory. The text marks each of them with the word "stated", names its source, and says that there is no proof here. When a result follows from a stated theorem, the text says so at that place.

When the text says that a question is open, it gives a date. A preprint that no referee has read is named with its date, and no proof of the book uses it.

## How to read

Take a pencil and a line bundle. Most theorems of this book are true because they are true for the tautological line bundle over a projective space. Ask three questions at each theorem.

1. What does it say over $\mathbb{C}P^1$, which is a sphere? There each class is a number, and you can find it by counting zeros.
2. What are the coefficients? Classes with values in $\mathbb{Z}/2$, in $\mathbb{Z}$ and in $\mathbb{Q}$ see different things. The bundle $TS^2 \oplus \varepsilon^1$ is trivial, and its classes are all 0, but $TS^2$ has the Euler number 2.
3. Which orientation is used? A complex bundle has one by itself, a real bundle can have none, and a change of the orientation can change a sign. The signs of this book are at the end of the next part.

Some bundles and manifolds come back in many chapters. Test each new theorem on them.

- The Möbius band, a line bundle over the circle.
- The tangent bundles of the spheres.
- The tautological bundles over $\mathbb{R}P^n$, $\mathbb{C}P^n$ and $\mathbb{H}P^n$.
- The Grassmannians of planes, with their cells.
- The bundles of rank 4 over $S^4$, which come from the quaternions.
- The smooth hypersurfaces in $\mathbb{C}P^n$.
- The plane $\mathbb{C}P^2$ and its connected sums, with both orientations.

## Notation

The letters $B$, $X$ and $Y$ are spaces, and $M$, $N$ and $W$ are manifolds. $E$, $F$ and $V$ are vector bundles, and $E_b$ is the fibre at the point $b$. The trivial bundle of rank $k$ is $\varepsilon^k$. The word "base" has a fixed meaning, which Section 1.2 gives. All manifolds and all CW complexes are bases, so you can think of these.

$\operatorname{Gr}_k(\mathbb{R}^N)$ is the space of the $k$-planes in $\mathbb{R}^N$, and $\operatorname{Gr}_k$ is the union of these spaces over all $N$. The planes with an orientation form $\widetilde{\operatorname{Gr}}_k$. The tautological bundle is $\gamma_k$, or $\gamma$ for lines.

$D(E)$ and $S(E)$ are the bundles of unit discs and of unit spheres, and $\operatorname{Th}(E)$ is the Thom space. $P(E)$ is the bundle of the lines in $E$. The Thom class is $u_E$.

The classes are $w_i$, $c_i$, $p_i$ and $e$. The letters $w$, $c$ and $p$ without an index are total classes, for example $c = 1 + c_1 + c_2 + \cdots$. The value of a class of top degree on the fundamental class is $\langle x, [M] \rangle$.

$\Omega_n$ is the group of oriented cobordism classes in dimension $n$, and $\mathfrak{N}_n$ is the group without orientations. $\Omega$ without an index is a curvature matrix. $\sigma(M)$ is the signature, and $\chi(M)$ is the Euler characteristic. $K(X)$ is the K-group of complex bundles, and $KO(X)$ is the one of real bundles.

These choices fix the signs of the book.

- A complex vector space with the basis $v_1, \ldots, v_k$ has the orientation of $v_1, iv_1, \ldots, v_k, iv_k$.
- The generator $h$ of $H^2(\mathbb{C}P^n)$ is $c_1(\gamma^*)$. So $\langle h, [\mathbb{C}P^1] \rangle = 1$ and $c_1(\gamma) = -h$.
- $p_i(E) = (-1)^i c_{2i}(E \otimes \mathbb{C})$.
- The total Chern class is given by $\det\left(1 + \frac{i}{2\pi} \Omega\right)$.
- The total space of an oriented bundle over an oriented manifold has the orientation of the fibre first and then that of the base.

A reference such as "G5, Section 7.4" points to a section of G5.

## The four parts

Part I, Chapters 1 to 4, turns bundles into maps and gives them their first classes. Chapter 1 classifies bundles by maps to Grassmannians. Chapter 2 constructs the classes of Stiefel and Whitney with values in $\mathbb{Z}/2$, and it uses them on projective spaces. Chapter 3 proves the theorem of Thom, and it finds the Euler class, which counts the zeros of a section. Chapter 4 shows when a section without zeros exists, and what the class says modulo 2.

Part II, Chapters 5 to 7, has the classes with values in $\mathbb{Z}$, $\mathbb{Q}$ and $\mathbb{R}$. Chapter 5 constructs the Chern classes of complex bundles and counts the 27 lines. Chapter 6 goes from complex to real bundles, and it gives numbers to oriented manifolds. Chapter 7 computes the same classes from curvature.

Part III, Chapters 8 to 10, has two theories that are built from all bundles or all manifolds at once. Chapter 8 finds the oriented cobordism ring up to torsion. Chapter 9 makes a ring from the bundles over a space. Chapter 10 proves Bott periodicity, and it finds the spheres that are parallelizable.

Part IV, Chapters 11 and 12, compares numbers from different sources. Chapter 11 proves the signature theorem and uses it. Chapter 12 states the theorem of Atiyah and Singer, and it shows that the theorems of Chapters 7 and 11 are two of its cases.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions and proofs of its sections use, and the program of @fig:g11-chapter-graph checks this section by section. The first section of each chapter is its opening question, and it is short, so read it as well.

- The milestone: Sections 1.2 to 1.9, 2.2 to 2.5, 2.8, 3.2 to 3.6 and 4.2. Then read Sections 5.2, 5.3, 5.5, 5.6, 6.2, 6.3, 6.5, 6.6, 8.2 to 8.6 and 11.2 to 11.4.
- Projective spaces that are not parallelizable, have no immersion or are not a boundary: Sections 1.2 to 1.5, 1.9, 2.2 to 2.5 and 2.8.
- The 27 lines: Sections 1.2 to 1.7, 1.9, 2.2 to 2.6, 3.2 to 3.4, 3.6, 4.2 and 5.2 to 5.7.
- The theorem of Gauss, Bonnet and Chern: Sections 1.2 to 1.9, 2.2 to 2.6, 3.2 to 3.6 and 4.2. Then read Sections 5.2 to 5.6, 6.2, 6.5 and 7.2 to 7.6.
- The oriented cobordism ring: Sections 1.2 to 1.9, 2.2 to 2.5, 2.8, 3.2 to 3.6 and 4.2. Then read Sections 5.2, 5.3, 5.5, 5.6, 6.2, 6.3, 6.5, 6.6 and 8.2 to 8.6.
- K-theory and the parallelizable spheres: Sections 1.2 to 1.7, 1.9, 2.2 to 2.5, 3.2 to 3.4, 3.6 and 4.2. Then read Sections 5.2, 5.3, 5.6, 9.2 to 9.6 and 10.2 to 10.7.
- Manifolds that are homotopy equivalent and not diffeomorphic: Sections 1.2 to 1.9, 2.2 to 2.5, 2.8, 3.2 to 3.6 and 4.2. Then read Sections 5.2, 5.3, 5.5, 5.6, 5.8, 6.2 to 6.6, 8.2 to 8.6, 11.2 to 11.4 and 11.6.
- The index theorem and its four cases: Sections 1.2 to 1.9, 2.2 to 2.5, 2.8, 3.2 to 3.6 and 4.2. Then read Sections 5.2, 5.3, 5.5, 5.6, 5.8, 6.2 to 6.6, 8.2 to 8.6, 9.2 to 9.7 and 10.2 to 10.6. After them come Sections 10.8, 11.2 to 11.4, 11.7, 12.2 and 12.4 to 12.6.
- A course of one semester: Sections 1.2 to 1.9, 2.2 to 2.6, 2.8, 3.2 to 3.6, 4.2 and 4.3. Then read Sections 5.2 to 5.7, 6.2, 6.3, 6.5, 6.7 and 7.2 to 7.6.
