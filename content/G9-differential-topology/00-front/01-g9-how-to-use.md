---
title: How to use this book
---

Draw two closed curves in the plane that cross only at a real angle, and count the crossings. The number is always even. On a torus it need not be even: a circle around the tube and a circle around the hole cross exactly once. You can push both circles, stretch them and bend them, and new crossings come and go in pairs. So one crossing always stays. This number belongs to the torus and not to the drawing.

Now let the torus stand on a table like a wheel, and let water rise around it. The part under water is first a disc, then an annulus, then a torus with a hole, and at last the whole torus. Its shape changes only four times, when the water passes the four points where the tangent plane is level. So a function on a manifold tells you how to build the manifold from simple pieces, one for each critical point.

This book joins the two ideas. It cuts a manifold into pieces with a function, and it counts how the pieces meet. When the counts allow it, two pieces cancel each other and both can go. The milestone is a theorem of Smale from about 1960. A closed smooth manifold of dimension 6 or more that has the homotopy type of a sphere is homeomorphic to the sphere. @fig:g9-chapter-graph shows the eleven chapters of the book and five ways to read them.

::: figure fig:g9-chapter-graph {fig=g9-front-chapter-graph width=0.95}
The eleven chapters of this book, with short titles, in bands for the four parts. In each column a row has one square for each section of the chapter, in order from left to right. A filled square is a section of the reading path that the column names, and an empty square is a section that the path leaves out. No section uses a later one, so read every path from top to bottom.
:::

## Why read it

G4 Manifolds gave you the objects of this subject, and G5 Algebraic Topology gave you groups that tell spaces apart. This book asks how much the groups know. If two manifolds have the same homology and the same fundamental group, are they diffeomorphic? In dimension 2 the answer is yes for closed surfaces. In high dimensions a careful version of the question has a good answer, and the proof is long but it needs only tools that you can see at work on surfaces.

The first tool is general position. Two curves in space almost never meet, and two curves in the plane almost never touch without a crossing. Sard's theorem turns the words "almost never" into a proof. The second tool is the count of intersections, modulo 2 or with signs. The third is a function with simple critical points, which Marston Morse studied from 1925 on.

The answer also has a surprise in it. In 1956 John Milnor found manifolds that are homeomorphic to the sphere of dimension 7 and not diffeomorphic to it. So the word "homeomorphic" in the milestone cannot become "diffeomorphic". The last chapter has another surprise: a sphere in space can be turned inside out without a crease, if it is allowed to pass through itself.

When you finish the book, you can:

- decide how smooth a map must be for Sard's theorem, and embed every manifold in a Euclidean space;
- move a map a little so that it is transverse to a submanifold;
- compute intersection numbers, linking numbers and degrees, modulo 2 and with signs;
- prove the theorem of Poincaré and Hopf on the zeros of vector fields in each dimension;
- carry an isotopy to the surrounding manifold, and glue manifolds with a result that does not depend on the choices;
- read the homotopy type of a manifold from a Morse function;
- cut a manifold into handles, slide and cancel the handles, and compute homology from them;
- decide whether two manifolds are cobordant in low dimensions, and turn a class of maps into a framed submanifold;
- follow each step of the proof of the h-cobordism theorem, and say where dimension 6 enters;
- construct spheres of dimension 7 with other smooth structures, and prove that they are different;
- prove that a sphere in space can be turned inside out.

## Who this book is for

The book is for graduate students who have finished G4 Manifolds and G5 Algebraic Topology. It is also for adults who learn on their own, with friends or in a study group. Four later books start from it directly: G18 Low-Dimensional Topology, G28 Surgery Theory, G29 Singularities and G36 Floer Theory.

You do not need characteristic classes, homotopy groups beyond the first, or the curvature of a Riemannian manifold. You need these parts of the two books.

- From G4: Chapters 1 to 6 for manifolds, maps, embeddings, partitions of unity, flows and vector bundles. Read also Sections 7.1 to 7.4 for metrics and gradients, and Section 12.7 for the groups SU(2) and SO(3). Chapters 8 to 10 are for differential forms, orientation, Stokes's theorem, de Rham cohomology and the degree.
- From G5: Chapters 1 to 11 for the fundamental group, covering spaces, CW complexes, homology, cohomology, the cup product and Poincaré duality. Read also Sections 12.1 to 12.4 on the Lefschetz number, for Chapter 4.

You can leave out the Link sections of both books, Chapter 11 of G4 on foliations, and Sections 8.7 and 8.8 of G4. From the Link section 4.8 of G4 read only the statement on triangulations. The closure of this book also holds A1 to A4, F1, F3, G1, N1 to N3, and the school volumes except S22. Take the test @sec:g9-are-you-ready first. It takes about an hour. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question. Most often it is about curves in the plane or on a surface.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. A new idea is first seen in dimension 1 or 2, where a picture is a proof. Then come the definitions, the theorems and a case in a dimension that has no picture. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. A section near the end of each chapter gives algorithms with programs in the language Go. Examples are linking numbers from a drawing, the homology of a handle decomposition and the critical points of a function on a torus. The programs are in the folder `examples/G9` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has little differential topology so far. The notes of each chapter say what Mathlib has on its topic and what it does not have. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers and books. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need a whole book of other tools. The signature theorem, which Chapters 8 and 10 use, is one of them. The classification of Kervaire and Milnor in Chapter 10 is another. The text marks each of them and says where to find its proof. Theorem titles say in which dimensions the theorem holds.

Five chapters (2, 6, 7, 9 and 10) end with a short section that shows where the chapter meets a later book. No other section uses it, and @fig:g9-chapter-graph leaves it out.

## How to read

Proofs are the main content of this book. Read each proof with a pencil, and draw the case of a curve in a surface beside it. Many proofs here move something. For each of them, write down three things: what moves, which family of motions is used, and what stays fixed. A proof by general position is wrong most often at the third point.

Do not trust a picture of dimension 2 too far. In a surface, two curves that cross twice with opposite signs can often be pulled apart. The same step in dimension 4 can fail. In a simply connected manifold of dimension 6 or more it works again when both submanifolds have codimension at least 3. The reason is a disc: a disc in general position does not meet itself when the dimension is at least 5. Ask at each step which dimension it needs.

Three words sound alike in daily speech, and this book never mixes them. Two maps are homotopic when one can be deformed to the other through continuous maps. Two embeddings are isotopic when a smooth family of embeddings joins them. Two manifolds are diffeomorphic when a smooth map with a smooth inverse joins them. A circle in space with a knot in it is homotopic to a round circle, but it is not isotopic to it, although both are diffeomorphic to $S^1$.

A few examples come back in many chapters. Test each new definition and each theorem on them.

- The torus that stands on a table, with the height as a function. It has four critical points.
- The projective plane, where a line meets each small push of itself in an odd number of points, if the two are transverse.
- The complex projective plane $\mathbb{C}P^2$, where two lines meet once and always with the sign $+1$.
- The Hopf link, two circles in $S^3$ with linking number $1$ or $-1$, and the Hopf map $S^3 \to S^2$, whose fibres are such circles.
- The lens spaces, two solid tori that are glued along their boundaries.
- The bundles of spheres $S^3$ over $S^4$. Some of them are spheres of dimension 7 with a new smooth structure.
- The matrix $E_8$, a form of rank 8 with determinant 1, from which Chapter 10 builds another such sphere.

Compute in two ways. An intersection number is a count of points, and it is often a determinant or an integral too. An Euler characteristic is a sum over cells, over critical points or over zeros of a vector field. Do a small case by hand before you run the program of the chapter.

## Notation

$M$, $N$ and $P$ are smooth manifolds without boundary, of dimensions $m$, $n$ and $p$. $X$ is a manifold that may have a boundary $\partial X$, and $\partial f$ is the restriction of a map $f$ to $\partial X$. $Z$ is a submanifold of the target of a map. It is embedded, and closed as a subset, unless the text says otherwise. A closed manifold is a compact manifold without boundary, as in G5.

The sign $f \pitchfork Z$ says that $f$ is transverse to $Z$, as in G4. $I_2(f, Z)$ is the intersection number modulo 2, and $I(f, Z)$ is the one with signs. For two submanifolds the text also writes $S \cdot T$. $\deg_2$ and $\deg$ are the two degrees, $\operatorname{ind}_p(v)$ is the index of the zero $p$ of the vector field $v$, and $\operatorname{lk}(K, L)$ is a linking number. $\nu(Z)$ is the normal bundle of $Z$ in the manifold around it.

From Chapter 6 on, $f$ is most often a Morse function. $\lambda$ is always an index, of a critical point or of a handle, and $c_\lambda$ is the number of critical points of index $\lambda$. $\xi$ is a gradient-like field, and $M_a$ is the set of the points with $f \leq a$. $D^k$ is the closed unit disc of $\mathbb{R}^k$, with the boundary $S^{k-1}$. A handle of index $\lambda$ is the product $D^\lambda \times D^{n-\lambda}$. A cobordism is written $(W; V, V')$, and there $n$ is the dimension of $W$.

$M \mathbin{\#} N$ is the connected sum, and $-M$ is $M$ with the other orientation. $\mathfrak{N}_n$ and $\Omega_n$ are the cobordism groups without and with orientation. $\sigma(M)$ is the signature of a closed oriented manifold whose dimension is a multiple of 4. $\Theta_n$ is the group of homotopy spheres of dimension $n$. In Chapter 11, $J^r(M, N)$ is the space of jets of order $r$, and $\mathcal{R}$ is a differential relation.

Two rules fix all signs. The boundary of an oriented manifold has the outward vector first, as in G4. A preimage $f^{-1}(Z)$ has the normal space first. Chapter 4 prints both rules again with a table of the signs that follow. Other books take other rules, so compare the rules before you compare a sign. A reference such as "G4, Section 4.6" points to a section of G4.

## The four parts

Part I, Chapters 1 and 2, is about general position. Chapter 1 proves Sard's theorem for maps with only finitely many derivatives, shows that the number of derivatives in it cannot be lowered, and embeds every manifold in a Euclidean space. Chapter 2 moves maps until they are transverse, also at a boundary and also while a part stays fixed.

Part II, Chapters 3 and 4, counts intersections. Chapter 3 counts modulo 2. It shows that a closed connected hypersurface cuts space into two parts, and that two bounded sets in the plane can be halved by one line. Chapter 4 counts with signs. It proves that the degree classifies the maps to a sphere of the same dimension, and that the indices of a vector field add up to the Euler characteristic.

Part III, Chapters 5 to 8, takes manifolds apart. Chapter 5 studies the neighbourhood of a submanifold, and it makes gluing and the connected sum precise. Chapter 6 reads the homotopy type of a manifold from a function. Chapter 7 makes the cells of Chapter 6 thick, and finds a second classification of the closed surfaces. Chapter 8 calls two manifolds equal when together they bound a third, and turns this relation into groups.

Part IV, Chapters 9 to 11, is about spheres. Chapter 9 proves the h-cobordism theorem and the milestone. Chapter 10 builds the spheres of Milnor and collects the known facts on smooth structures. Chapter 11 goes another way: it shows that immersions are flexible, and a question on their derivatives decides which of them can be deformed into each other.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions, the theorems and the proofs of its sections need. The program of @fig:g9-chapter-graph checks this section by section. An example or a remark can point to a section outside the path. Leave it out, or read it later.

- The milestone: Sections 1.1, 1.2, 1.6, 1.7, 2.1 to 2.6, 3.1, 3.2, 4.1 to 4.4 and 4.8. Then Sections 5.1 to 5.7, 6.1 to 6.5, 7.1 to 7.6 and 9.1 to 9.7.
- The path to the exotic spheres: the sections of the milestone with Sections 4.5 to 4.7, 7.7, 7.8, 8.1, 8.2 and 8.6 in their places, and Chapter 10.
- The path to G18 Low-Dimensional Topology: Sections 1.1, 1.2, 1.6 and 1.7, Chapter 2, and Sections 3.1, 3.2, 4.1 to 4.4, 4.6 and 4.8. Then Chapters 5 to 7.
- The path to G28 Surgery Theory: Chapters 1 and 2, Sections 3.1 and 3.2, and Chapters 4 to 10.
- The path to G29 Singularities: Chapters 1 and 2, Sections 5.1 to 5.5 and 5.8, and Chapter 6.
- The path to G36 Floer Theory: Chapters 1 and 2, Sections 3.1, 3.2, 4.1 to 4.8 and 5.1 to 5.7, Chapter 6, and Sections 7.1 to 7.6.
- The h-principle: Sections 1.1, 1.6, 1.7, 2.1 to 2.4, 2.6 and 2.7, and Chapter 11.
- A course of one semester: Sections 1.1 to 1.4, 1.6, 1.7, 2.1 to 2.6, 3.1 to 3.6 and 4.1 to 4.8. Then Sections 5.1 to 5.7, 6.1 to 6.7 and 7.1 to 7.7.

A path without Section 1.4 uses Sard's theorem for smooth maps, which G4, Section 4.4 proves. Sections 1.3 to 1.5 are for maps with fewer derivatives.
