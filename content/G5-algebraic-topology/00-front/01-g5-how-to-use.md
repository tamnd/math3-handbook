---
title: How to use this book
---

Take a square and glue its opposite edges, with the arrows of each pair pointing the same way. You get a torus, the surface of a doughnut. The surface of a cube is a sphere made of cells: it has 8 vertices, 12 edges and 6 faces, and $8 - 12 + 6 = 2$. The torus from the square has one vertex, since the four corners become one point. It has two edges and one face, and $1 - 2 + 1 = 0$. Suppose that the number $V - E + F$ does not depend on how you cut a surface into cells. Then the torus is not a sphere, however much you bend it. This book proves that the number does not depend on the cells, in Chapter 8. Loops give a second proof. On the sphere, each closed rubber band can shrink to a point without leaving the surface. On the torus, a band round the hole cannot. Chapter 2 turns the loops into a group, the fundamental group, and finds that it is $\mathbb{Z}^2$ for the torus and $0$ for the sphere. The method of the whole book is the same: give each space an algebraic object that does not change when the space is bent, and compute that object by hand. @fig:g5-chapter-graph shows the twelve chapters of the book in three parts and how they depend on each other.

::: figure fig:g5-chapter-graph {fig=g5-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the three parts. The shaded Chapters 1 to 4 and 6 to 8 are the core, with Sections 5.1 to 5.4 of the lightly shaded Chapter 5. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it, so Chapter 12 uses Chapters 1 to 10. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

G1 Topology tells you when two spaces are homeomorphic, but it gives few ways to show that two spaces are not. Connectedness shows that $\mathbb{R}$ and $\mathbb{R}^2$ differ, and G1 left the next case, $\mathbb{R}^2$ and $\mathbb{R}^3$, to this book. Algebraic topology gives each space a group, or a ring, that a homeomorphism keeps. If the groups differ, then the spaces differ. The groups also stay the same when a space is deformed, so they find the shape of a space and not its size. The fundamental group counts the loops that cannot shrink. The covering spaces unwrap a space, as the line unwraps the circle. Homology counts the holes of each dimension, and it is easy to compute from cells. Cohomology adds a product, and Poincaré duality, the milestone of the book, shows that the cohomology of a closed oriented manifold is symmetric. With these tools you can prove that $\mathbb{R}^m$ and $\mathbb{R}^n$ are not homeomorphic for $m \neq n$. You can prove that each map of a closed disc to itself has a fixed point, and that two antipodal points on the earth have the same temperature and pressure.

When you finish the book, you can:

- decide whether two spaces have the same homotopy type, and find a deformation retraction or show that none exists;
- compute the fundamental group of a cell complex of dimension 2 from its cells, and decide by the abelianization whether two such groups differ;
- build the covering spaces of a graph or a surface from the subgroups of its fundamental group, and use the lifting criterion;
- classify the closed surfaces by a word of a polygon, and name a surface from its orientability and Euler characteristic;
- compute simplicial, singular and cellular homology, and use the long exact sequence, excision and the Mayer-Vietoris sequence to find the homology of a space glued from simpler ones;
- compute the degree of a map of spheres, and prove the theorems of Brouwer, Borsuk and Ulam, and the invariance of domain;
- compute cohomology with coefficients in $\mathbb{Z}$ and $\mathbb{Z}/2$ by the universal coefficient theorem, and the cup product ring of the surfaces, the tori and the projective spaces;
- prove Poincaré duality, and use it to find the cohomology ring of $\mathbb{C}P^n$ and the intersection form of a surface;
- compute a Lefschetz number, and count the fixed points and the periodic points of a linear map of the torus.

## Who this book is for

The book is for students in the third year of university who have finished G1 Topology and A4 Rings. It is also for adults who study outside a university, with friends or in a study group. It is the topology book of the third year. Twelve later books start from it, in geometry, homotopy theory, data analysis, graphs, logic and analysis. @sec:g5-where-next at the back of the book names them and says what each one takes from this book.

From G1 you need Chapters 1 to 7, Sections 10.1, 10.2 and 10.4, and Section 12.4, as G1 says in its path to this book. They give quotient spaces, with the circle, the torus, the Klein bottle and the projective plane glued from a square, and the wedge sum and the orbit space. They also give path-connected spaces, compact and Hausdorff spaces, manifolds, and homotopies as paths in a space of maps. From A4 you need Chapters 1, 2 and 4 for rings and principal ideal domains, and Chapters 8 and 9 for modules, exact sequences and the Smith normal form.

The closure of this book also holds A3, A2, A1, N3, N1, F3 and F1, and the school volumes. From A3 you need Chapters 1 to 4, Chapter 8 and Chapter 11. They give the abelianization of a group, group actions, free abelian groups with the Smith form over $\mathbb{Z}$, and free groups with presentations and the Nielsen-Schreier theorem. From A2 you need the exact sequences of Section 2.6, the dual space of Chapter 3, the tensor product of Chapter 11 and the exterior algebra of Chapter 12. From A1 you need the trace and the determinant, and from N1 the fixed points of a map. From N3 you need the Lebesgue number lemma of Section 4.4 and the paths of Section 6.5. Zorn's lemma, of F3, Section 7.3, and A2, Section 1.4, appears in Chapters 3 and 9.

Take the test @sec:g5-are-you-ready first. It takes about 45 minutes. Each answer names the section of G1, A3, A4 or A2 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a space on which you can compute by hand. Then it gives the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in numbered steps, and the proof follows the plan. The long proofs are the Seifert-van Kampen theorem, the classification of covering spaces and of surfaces, excision, the equality of cellular and singular homology, the universal coefficient theorem, Poincaré duality and the simplicial approximation theorem. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the removal of beat points from a finite space and the count of the subgroups of index $n$ of a free group. Another is the homology of a simplicial complex by the Smith normal form of its boundary matrices. The programs are in the folder `examples/G5` of the source of the book, with tests that check their numbers against values that you can compute by hand.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has homotopies, the fundamental group and groupoid, covering maps, chain complexes and homology. Many definitions and theorems of this book are tied to their names in Mathlib, and each chapter has one exercise in Lean. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers and books. Every exercise has a solution or a hint at the end of its chapter.

A few theorems are stated without proof, because their proofs are long or need the tools of later books. Examples are Radó's theorem that each surface has a triangulation, and Adams's theorem on the Hopf invariant. The text marks each of them, says where to find its proof, and checks it on examples. Most chapters end with a section whose title starts with "Link". It shows where the chapter meets a book outside the closure, such as N2 Multivariable Calculus, G3 Curves and Surfaces, G4 Manifolds or N10 Dynamical Systems. No later section of this book uses a Link section.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Compute before you read a theorem. Six spaces come back in every chapter, and each is a polygon or a complex with few cells.

- The circle $S^1$: one vertex and one edge. Its fundamental group is $\mathbb{Z}$, and its homology is $\mathbb{Z}$ in degrees 0 and 1.
- The figure eight $S^1 \vee S^1$: one vertex and two edges. Its fundamental group is the free group on two letters $a$ and $b$, in which $ab \neq ba$.
- The torus $T^2$: the square with the word $aba^{-1}b^{-1}$. Its fundamental group is $\mathbb{Z}^2$, and its homology is $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$.
- The real projective plane $\mathbb{R}P^2$: the disc with the word $aa$. Its fundamental group has order 2, and $H_1(\mathbb{R}P^2) = \mathbb{Z}/2$. The square with the word $abab$ also gives $\mathbb{R}P^2$, but its corners fall into two points, and the text warns you where this matters.
- The Klein bottle $K$: the square with the word $abab^{-1}$. Its fundamental group is $\langle a, b \mid abab^{-1} \rangle$, whose abelianization is $\mathbb{Z} \oplus \mathbb{Z}/2$.
- The spheres $S^n$: one point and one cell of dimension $n$. For $n \geq 2$ the fundamental group is $0$, and the homology is $\mathbb{Z}$ in degrees $0$ and $n$.

Before you read a general theorem, check it on one of them. Then ask what the general proof must do that the example does not show. The text does the same.

Draw each space. Most spaces of this book are polygons with their edges glued in pairs, or are built from a few cells. Draw the polygon, mark the arrows on its edges, and follow the corners to see which of them become one point. A picture of the cells is often the whole computation.

Run the program of the chapter after you have done a small case by hand. The torus with 7 vertices, 21 edges and 14 triangles gives the homology $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$. The free group of rank 2 has 1, 3, 13, 71 and 461 subgroups of index 1 to 5. You can check the small cases by hand and let the programs do the larger ones.

## Notation

$X$ and $Y$ are topological spaces, and maps are continuous. $I$ is the interval $[0, 1]$. $X \simeq Y$ says that $X$ and $Y$ have the same homotopy type, and $f \simeq g$ that the maps $f$ and $g$ are homotopic. $[X, Y]$ is the set of homotopy classes of maps from $X$ to $Y$. $\pi_1(X, x_0)$ is the fundamental group of $X$ at the point $x_0$, and $f_*$ is the homomorphism that a map $f$ induces. $G * H$ is the free product of two groups, and $X \vee Y$ is the wedge sum of two spaces. $S^n$ is the unit sphere in $\mathbb{R}^{n+1}$ and $D^n$ is the closed unit disc in $\mathbb{R}^n$. $\mathbb{R}P^n$ and $\mathbb{C}P^n$ are the real and the complex projective spaces, and $L(m, r)$ is a lens space. $T^n$ is the torus of dimension $n$, $K$ is the Klein bottle, and $M \# N$ is the connected sum of two surfaces or manifolds.

$C_n(X)$ is the group of singular $n$-chains of $X$ and $\partial$ is the boundary map. $H_n(X)$ is the singular homology of $X$, $\tilde{H}_n(X)$ is the reduced homology, $H_n(X, A)$ is the homology of a pair, and $H_n(X; G)$ is the homology with coefficients in an abelian group $G$. $H^n(X; G)$ is the cohomology, and $\delta$ is the coboundary map. In this book $\delta$ is always a coboundary, and the text writes the Kronecker delta in words. $\operatorname{Ext}$ and $\operatorname{Tor}$ are the groups of Chapter 9, and $\otimes$ is the tensor product of abelian groups. $\alpha \smile \beta$ is the cup product and $\alpha \frown \mu$ is the cap product. $[M]$ is the fundamental class of a closed oriented manifold $M$. $\chi(X)$ is the Euler characteristic, $\deg f$ is the degree of a map of spheres, and $L(f)$ is the Lefschetz number of a map $f$. The letter $L$ thus names both a lens space and a Lefschetz number, and the arguments keep them apart: a lens space has two numbers, a Lefschetz number has a map. In Section 12.7, $\ell_k$ with one index is the Lucas number. A reference such as "G1, Section 12.4" points to a section of G1. A numbered statement of an earlier book is cited in the same way, with the name of the book first, as "A3, Theorem" and its number.

## The three parts

Part I, Chapters 1 to 4, is about homotopy and the fundamental group. Chapter 1 defines homotopy equivalence, deformation retractions, cones and suspensions, and ends with the finite spaces, where the homotopy type is a question about finite orders. Chapter 2 builds the fundamental group, computes it for the circle, and proves Brouwer's fixed point theorem in dimension 2 and the fundamental theorem of algebra. Chapter 3 proves the Seifert-van Kampen theorem, which computes the fundamental group of a space glued from pieces, and finds the groups of all six running spaces and of the trefoil knot. Chapter 4 classifies the covering spaces of a space by the subgroups of its fundamental group, and gives topological proofs of theorems of A3 on free groups.

Part II, Chapters 5 to 8, is about cell complexes and homology. Chapter 5 builds CW complexes and classifies the closed surfaces by words of polygons. Chapter 6 defines simplicial and singular homology and proves that homotopic maps induce the same map on homology. Chapter 7 proves excision, with the long exact sequence and the Mayer-Vietoris sequence, and computes the homology of the spheres. Its consequences are the invariance of dimension and of domain. Chapter 8 computes homology from cells, with the degree of a map, and proves that the Euler characteristic does not depend on the cells.

Part III, Chapters 9 to 12, is about cohomology and duality. Chapter 9 defines cohomology and proves the universal coefficient theorem with the groups Ext and Tor. Chapter 10 puts a product on cohomology, the cup product, and proves the Künneth formula and the Borsuk-Ulam theorem in all dimensions. Chapter 11 defines orientations and the fundamental class of a manifold, and proves Poincaré duality. Chapter 12 proves the Lefschetz fixed point theorem, with simplicial approximation, and counts the fixed points of the linear maps of the torus.

## Reading paths

You can read the book in order. The paths below are shorter, and most paths after the core lead to a group of later books. Each path holds every section that its sections use.

- The core, for every reader: Chapters 1 to 4, Sections 5.1 to 5.4, and Chapters 6 to 8.
- The path to the milestone: the core, then Sections 5.5 to 5.7 and Chapters 9 to 11.
- The path to G17 Geometric Group Theory: Chapters 1 to 5.
- The path to G6 Riemann Surfaces: Chapters 1 to 8, Sections 9.1 to 9.5, Sections 10.1 to 10.3, and Chapter 11.
- The path to G9 Differential Topology, G10 Homotopy Theory and G11 Characteristic Classes: all chapters.
- The path to C30 Topological Data Analysis: the core, then Chapter 9.
- A course of one semester: the core, with Sections 5.5 and 5.6 as a project.
