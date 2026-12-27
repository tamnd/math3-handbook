---
title: How to use this book
---

The equation $x^3 + y^3 + z^3 + 1 = 0$ defines a surface in space. The surface is curved, but it contains straight lines. Put $y = -x$ and $z = -1$. Then the left side is $x^3 - x^3 - 1 + 1 = 0$ for every $x$, so all points $(t, -t, -1)$ lie on the surface, and they form a line. The four terms can be paired in two other ways, and this gives two more lines. Over the real numbers there are no others.

Over the complex numbers there are more. Let $\omega$ and $\omega'$ be cube roots of 1. Then $y = -\omega x$, $z = -\omega'$ is again a line on the surface. There are nine choices of $\omega$ and $\omega'$ and three ways to pair the terms, so the surface has 27 lines. Now change the coefficients of the equation a little. The surface bends and the lines move, but in projective space their number is again exactly 27. In 1849 Cayley and Salmon proved that every smooth cubic surface has exactly 27 lines, whatever its equation is.

To prove this you must know what "smooth" means when there are no limits, only algebra. You must add the points at infinity, and treat all lines of space as the points of one new variety. You must also know the dimension of a set of solutions before you know the solutions. This book builds these tools and proves the theorem in Chapter 11. @fig:g7-chapter-graph shows the twelve chapters of the book in four parts and how they depend on each other.

::: figure fig:g7-chapter-graph {fig=g7-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1 to 5, 10 and 11 hold the proof of the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it, so Chapter 12 uses Chapters 1 to 8. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

A system of polynomial equations has a set of solutions, and this set is a geometric object: a set of points, a curve, a surface or something of higher dimension. Such a set is called a variety. Linear algebra answers every question about linear equations, but one equation of degree 3 in two unknowns can already be hard. Algebraic geometry asks for the shape of the whole set of solutions. How many pieces does it have? What is its dimension? Where is it smooth? Is there a formula that lists its points? Does it contain a line?

The method is to study a variety through the functions on it. On an affine variety these functions form a ring, and A7 Commutative Algebra has proved strong theorems on such rings. This book turns the theorems into geometry. A prime ideal becomes a curve or a surface, a localization becomes a small piece of a variety, and the Krull dimension becomes the dimension that you see. No step needs limits, so most results hold over every algebraically closed field, also over the algebraic closure of a finite field. A few need a condition on the characteristic, and the text states it.

The milestone of the book is the theorem of Cayley and Salmon: every smooth cubic surface in complex projective 3-space contains exactly 27 lines. The proof uses the space of all lines, the theorem on the dimension of fibres and the smoothness of the surface, and it works over every algebraically closed field.

When you finish the book, you can:

- pass between a system of equations, its ideal, its set of points and its ring of functions;
- close an affine variety in projective space, and find its points at infinity;
- decide where a rational map is defined, and prove that two varieties are birational or are not isomorphic;
- find the dimension of a variety from its function field, from its fibres and from its equations;
- find the singular points of a variety, and the tangent lines of a plane curve at each of them;
- compute the intersection number of two plane curves at a point, and use Bézout's theorem;
- compute the genus of a plane curve, and find the functions with given poles by the Riemann-Roch theorem;
- resolve the singularities of a plane curve by blowing up points;
- use the Grassmannian to count the lines that meet given lines, and to find lines on a surface;
- find the 27 lines of a smooth cubic surface, and describe which of them meet;
- build a variety by gluing, and say what the language of schemes adds.

## Who this book is for

The book is for students in the fourth year of university who have finished A7 Commutative Algebra and G1 Topology. It is also for adults who learn on their own, with friends or in a study group. Seven later books start from it: G13 Schemes, A11 Algebraic Groups, G29 Singularities, A28 Tensor Rank, A30 Cluster Algebras, C32 Semidefinite Programming and Sums of Squares, and F18 O-Minimality and Diophantine Geometry.

You do not need manifolds, sheaves, categories, complex analysis or projective geometry. You need these parts of earlier books.

- From A7: its path to this book. This is Chapters 1 to 9, Sections 10.1 to 10.3, and Chapter 11. Read also Sections 10.4 and 10.5 on Dedekind domains, for Chapter 8. These chapters give the prime spectrum, localization, integral extensions, the Nullstellensatz, Noether normalization, Krull's principal ideal theorem, Hilbert functions, discrete valuation rings and regular local rings.
- From G1: Chapters 1 to 4 and Sections 5.1 and 5.2. They give topologies, continuous maps, subspaces and products, connected spaces, compact spaces and Hausdorff spaces.
- From A5: Chapter 1 for the degree of an extension, Chapter 2 for the resultant, Chapter 4 for separable extensions and the primitive element theorem. Read also Section 5.1 for finite fields, Section 10.1 for the discriminant, and Chapter 11 for the transcendence degree and Lüroth's theorem.
- From A4: Chapters 1 to 7 and 9 to 11. They give ideals and quotients, unique factorization in polynomial rings, the Chinese remainder theorem, the Smith and Jordan normal forms, and Hilbert's basis theorem with the first varieties.
- From A6: Chapter 5 for tensor products of algebras, Sections 9.3 and 9.4 for the length of a module, and Section 12.3 for Nakayama's lemma.
- From A2: Section 2.2 for quotient spaces, Sections 3.1 to 3.4 for dual spaces, and Chapter 10 for quadratic forms. Read also Chapter 11 for tensor products, and Sections 12.1 to 12.5 for exterior powers and the Plücker coordinates.
- From A3: the actions of groups of Chapter 4, for Chapters 11 and 12.

The closure of this book also holds A1, F1, F3, N1 and N3, and the school volumes except S22. Take the test @sec:g7-are-you-ready first. It takes about 45 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start. @sec:g7-recall lists what the book recalls from the earlier volumes.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question about one curve or one surface, which the chapter answers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. A new idea is first seen on a curve or a surface that you can draw. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in numbered steps, and the proof follows the plan. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the conic through five points, the intersection number of two curves, the tree of blow-ups of a singular point and the lines of a cubic surface over a finite field. The programs are in the folder `examples/G7` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has the Nullstellensatz, the Krull dimension, regular local rings and schemes. It has no Bézout theorem for plane curves, no Riemann-Roch theorem and no cubic surfaces, so many theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers and books. Every exercise has a solution or a hint at the end of its chapter.

A few theorems are stated without proof, because their proofs need the tools of later books. Hironaka's theorem on the resolution of singularities and the theorem of Lang and Weil on the number of points over a finite field are two of them. The text marks each of them and says where to find its proof. Three chapters end with a section whose title starts with "Link". It shows where the chapter meets a book outside the closure. These books are G4 Manifolds, G6 Riemann Surfaces and G13 Schemes. No later section of this book uses a Link section.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Draw the real points of every curve and surface, and then ask what the picture hides. The circle $x^2 + y^2 = 1$ and the curve $x^2 + y^2 = -1$ look different over $\mathbb{R}$, where the second one has no points. Over $\mathbb{C}$ a change of coordinates turns one into the other. A picture also hides the points at infinity, and in characteristic 2 or 3 it can suggest something false. The text says each time what is missing.

A few varieties come back in many chapters. Test each new definition and each theorem on them.

- The nodal cubic $y^2 = x^3 + x^2$, which crosses itself at the origin, and the cuspidal cubic $y^2 = x^3$, which has a sharp point there. Both are given by polynomials in one parameter.
- The cubic $y^2 = x^3 - x$. In characteristic other than 2 it is smooth, and Chapter 3 proves that no rational functions of one parameter list its points.
- The twisted cubic, the curve of the points $(t, t^2, t^3)$ in space with one point at infinity.
- The cone $xz = y^2$, a surface with one singular point.
- The quadric $xw = yz$ in projective 3-space, which carries two families of lines.
- The Fermat cubic surface $x^3 + y^3 + z^3 + w^3 = 0$, the surface of the first page with its points at infinity. It is smooth when the characteristic is not 3.

Compute in two ways. Many statements of this book are counts, and a program can check them over a finite field. The projective plane over the field with $q$ elements has $q^2 + q + 1$ points, and a conic of rank 3 has $q + 1$. The Fermat cubic surface over the field with 7 elements has all its 27 lines and 99 points. Do a small case by hand before you run the program of the chapter.

## Notation

$k$ is the base field. It is algebraically closed, of any characteristic, and a statement that needs a condition on the characteristic says so. $\mathbb{F}_q$ is a finite field with $q$ elements. $\mathbb{A}^n$ and $\mathbb{P}^n$ are affine and projective $n$-space over $k$, and $[x_0 : \dots : x_n]$ is a point of $\mathbb{P}^n$. P1 Probability uses $\mathbb{P}$ for a probability, which does not occur here. $S$ is the polynomial ring $k[x_0, \dots, x_n]$, and $S_d$ is the space of its forms of degree $d$, the polynomials in which each term has degree $d$. A7 uses $S$ for a multiplicative set.

$V(J)$ is the set of zeros of an ideal $J$, and $I(X)$ is the ideal of a set $X$ of points. As in A4, a variety is a set of zeros, and it may have several components. So "irreducible" is written each time it is needed. $k[X]$ is the ring of polynomial functions on an affine variety $X$, and $k(X)$ is the field of rational functions on an irreducible variety. $\mathcal{O}_X(U)$ is the ring of regular functions on an open set $U$, $\mathcal{O}_{X, p}$ is the local ring at the point $p$, and $\mathfrak{m}_p$ is its maximal ideal. $\varphi^*$ is the pullback of functions along a morphism $\varphi$. $T_pX$ is the tangent space at $p$, with the same symbol as in G4.

For plane curves, $F$ and $G$ are forms, and $f$ and $g$ are the polynomials that they give on an affine piece of the plane. $m_p(F)$ is the multiplicity of a curve at $p$, and $i_p(F, G)$ is the intersection number of two curves at $p$. In Chapters 8 and 9, $g$ is the genus of a curve. $D$ is a divisor on a curve, $\deg D$ is its degree, $L(D)$ is its space of functions and $l(D)$ is the dimension of this space. In these two chapters $K$ is a canonical divisor, as in G6. In some earlier chapters $K$ is a field. $E$ is an exceptional curve of a blow-up. $\mathrm{Gr}(r, n)$ is the Grassmannian of the subspaces of dimension $r$ of $k^n$, so the lines of $\mathbb{P}^3$ form $\mathrm{Gr}(2, 4)$. In Chapter 11, $a_i$, $b_i$ and $c_{ij}$ are the 27 lines. A reference such as "A7, Section 1.5" points to a section of A7.

## The four parts

Part I, Chapters 1 to 3, is about varieties and maps. Chapter 1 reads the Nullstellensatz as a dictionary between ideals and sets of points, and shows that polynomial maps are the same thing as homomorphisms of rings of functions. Chapter 2 adds the points at infinity and builds projective varieties. Chapter 3 defines morphisms and rational maps, and proves that the image of a projective variety is closed.

Part II, Chapters 4 and 5, is about dimension and smoothness. Chapter 4 computes dimensions in several ways, and proves the theorem on the dimension of fibres. Chapter 5 defines the tangent space by algebra, and proves that most points of a variety are smooth and that a general hyperplane cuts a smooth projective variety in a smooth variety.

Part III, Chapters 6 to 9, is about curves. Chapter 6 sorts the points of a plane curve, and finds the flexes, the points where the tangent line meets the curve more than twice. Chapter 7 counts the common points of two plane curves and proves Bézout's theorem. Chapter 8 asks which zeros and poles a function on a curve can have, and proves the Riemann-Roch theorem. Chapter 9 replaces a point by the set of directions through it, and uses this to remove the singular points of a curve.

Part IV, Chapters 10 to 12, is about lines, surfaces and gluing. Chapter 10 makes a variety of all lines of space, and proves that exactly two lines meet four general lines. Chapter 11 proves the milestone. It then shows that a smooth cubic surface is the plane blown up at six points, and finds the group of symmetries of the 27 lines, which has order 51840. Chapter 12 defines varieties without a space around them, by gluing, and ends where the theory of schemes begins.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:g7-chapter-graph checks this section by section.

- The milestone: Chapters 1 and 2, Sections 3.1 to 3.7, 4.1 to 4.7 and 5.1 to 5.6. After these, read Sections 10.1 to 10.5 and 11.1 to 11.4.
- The path to G13 Schemes: Chapters 1 to 8, Sections 9.1 to 9.4, and Chapter 12.
- The path to A11 Algebraic Groups: Chapters 1 to 5 and Sections 8.1, 8.2, 10.1 to 10.4, 10.6 and 12.1 to 12.7. In Section 8.2, leave out the examples of smooth plane curves. They use Sections 6.4 and 7.5, and nothing on this path needs them.
- The path to G29 Singularities: Chapters 1 to 9.
- The path to A28, A30 and C32: Chapters 1 to 5 and 10, with Sections 6.1 to 6.4, 7.1 to 7.4 and 7.7.
- A course of one semester: Chapters 1 to 7, then Sections 10.1 to 10.5 and 11.1 to 11.4.
