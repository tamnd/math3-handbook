---
title: How to use this book
---

The equation $x^2 + y^2 = 1$ has integers as coefficients, so you can look for its solutions in every commutative ring. Over $\mathbb{R}$ they form a circle. Over the field $\mathbb{F}_5$ there are 4 solutions, over $\mathbb{F}_7$ there are 8, and modulo 8 there are 16. Over $\mathbb{F}_2$ something else happens: the polynomial $x^2 + y^2 - 1$ is the square $(x + y + 1)^2$. So the solutions form a line, and the equation counts each point of it twice.

G7 Algebraic Varieties works over one algebraically closed field at a time, and it keeps only the set of zeros. So it treats these solutions as many separate objects, and it cannot see that the line counts twice. A scheme holds all of them in one object. The scheme of the equation $x^2 + y^2 = 1$ lies over the spectrum of $\mathbb{Z}$, the space whose points are the prime numbers and one more point for the field $\mathbb{Q}$. The part of the scheme over the prime 5 is the curve over $\mathbb{F}_5$, and the part over the prime 2 is the double line.

The point $(3/5, 4/5)$ lies on the circle, and it has a value modulo each prime except 5. At 5 it leaves the plane. Now add the points at infinity and take the equation $x^2 + y^2 = z^2$. The point becomes $(3 : 4 : 5)$, and modulo 5 it is $(3 : 4 : 0)$, a point at infinity. In this way every rational point has a value modulo every prime, so no point gets lost. This is one case of the milestone of the book: projective morphisms are proper. @fig:g13-chapter-graph shows the twelve chapters of the book and four ways to read them.

::: figure fig:g13-chapter-graph {fig=g13-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in bands for the four parts. In each column a row has one square for each section of the chapter, in order from left to right. A filled square is a section of the reading path that the column names, and an empty square is a section that the path leaves out. Each chapter uses the chapter before it, so read every path from top to bottom.
:::

## Why read it

A plane curve has points, and functions on it that you can add and multiply. The integers can be added and multiplied too, and the prime numbers look a little like points. The class of 90 modulo the prime $p$ is like the value of a function at $p$. This function is zero at 2, 3 and 5, and at 3 it is zero twice. In the nineteenth century Dedekind and Weber used this likeness between number fields and curves. The language of schemes, which Grothendieck built from about 1958 on, turns it into a theorem: both sides are the same kind of space.

A scheme differs from a variety in three ways. It has a point for every prime ideal, so an irreducible curve is itself the closure of one point. Its functions can be nilpotent, so it remembers that a tangent line meets a curve twice. It can live over any ring, so one equation over $\mathbb{Z}$ is a family with one curve for each prime number. Each of these three makes some statement of G7 shorter and some statement of number theory geometric.

The milestone of the book is the theorem that projective morphisms are proper. A morphism of finite type is proper when limits exist, are unique, and still do so after each change of the base. The proof uses the valuative criterion of properness, which asks for such limits only over valuation rings. Over $\mathbb{Z}$ it says that a rational solution of homogeneous equations can be reduced modulo every prime number.

When you finish the book, you can:

- describe the points, the topology and the functions of the spectrum of a ring that comes from arithmetic or from geometry;
- glue schemes and morphisms, and decide whether a scheme is affine;
- compute fibre products and fibres, and find the bad primes of an equation over $\mathbb{Z}$;
- decide whether a morphism is affine, finite, quasi-finite, of finite type, separated or proper;
- use the valuative criteria, and extend a point over a field to a point over a valuation ring;
- build Proj of a graded ring, and prove that a projective morphism is proper;
- pass between modules and quasi-coherent sheaves, and between graded modules and sheaves on projective space;
- compute class groups and Picard groups, and turn a line bundle with sections into a morphism to $\mathbb{P}^n$;
- compute differentials, and decide whether a morphism is smooth or étale;
- recognize flat families, and compute the flat limit of a family with a Gröbner basis;
- represent a functor by a scheme, and compute a tangent space with the dual numbers;
- read the definitions of Hartshorne's book, of the Stacks Project and of Mathlib.

## Who this book is for

The book is for students in the first year of graduate study who have finished G7 Algebraic Varieties and F6 Category Theory. It is also for adults who learn on their own, with friends or in a study group. Two later books start from it directly: G14 Cohomology of Schemes and X6 Condensed Mathematics. Many others need it through G14.

You do not need manifolds, derived functors, sheaf cohomology or algebraic number theory. You need these parts of earlier books.

- From G7: its path to this book. This is Chapters 1 to 8, Sections 9.1 to 9.4 and Chapter 12. Read also Sections 10.1 and 10.2 on the Grassmannian, for Chapter 12.
- From F6: Chapters 1 to 6 for functors, equivalences and dualities, the Yoneda lemma, limits and adjoint functors. Read also Chapter 9 for exact sequences in abelian categories, and Chapter 12 for sheaves, stalks and sheafification.
- From A7: Chapters 1 to 9, Sections 10.1 to 10.6 and Chapter 11, which add only fractional ideals and the ideal class group to what G7 needs. Read also Chapter 12 on flatness, for Chapters 8, 9 and 11, and Chapter 13 on Gröbner bases, for Sections 5.9, 7.9 and 11.10.
- From A6: Chapter 2 for exact sequences, Chapter 3 for projective modules, Chapter 5 for tensor products of modules and of algebras, and Section 12.3 for Nakayama's lemma.

The closure of this book also holds A1 to A5, F1, F3, G1, N1 and N3, and the school volumes except S22. Take the test @sec:g13-are-you-ready first. It takes about 45 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start. @sec:g13-recall lists what the first four chapters recall from the earlier volumes.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question that G7 cannot answer. Most often it is about a double point, a family or an equation over $\mathbb{Z}$.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. A new idea is first seen in an example with numbers. Then come the definitions, the theorems with full proofs, and more examples. A definition of a property of morphisms comes with a test on affine pieces, one example, and one morphism that does not have the property. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the fibres of an equation over the primes, the reductions of a rational point, the ideal of a flat limit and the points of a Grassmannian over a finite field. The programs are in the folder `examples/G13` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has schemes, fibre products, the valuative criteria, quasi-coherent sheaves and flat morphisms. Each chapter ties its theorems to Mathlib where they are there, and says which ones are not. Each chapter has one exercise in Lean. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers and books. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need cohomology or a whole book of algebra. That regular local rings are unique factorization domains is one of them, and Zariski's main theorem is another. The text marks each of them and says where to find its proof. Where the natural next question needs cohomology, one sentence names G14. Section 10.11 is the only "Link" section. It shows where smooth morphisms meet the submersions of G4 Manifolds, and no other section uses it.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

A statement on schemes often becomes a statement on rings in two steps. First you show that the question is local, and then you answer it for an affine piece with A7. Write the two steps on separate lines. The first step is where most errors happen, because it needs a cover that the hypotheses allow. The text writes "Noetherian" or "quasi-compact" in a theorem when the proof uses it, and says when the theorem holds without it.

Draw pictures, but ask each time what the picture leaves out. A picture of $\operatorname{Spec}\mathbb{Z}[x]$ shows a few primes and a few points over each of them. It cannot show a generic point as a dot in its true place, because this point is dense in a whole curve. The text says which points a picture leaves out.

A few schemes come back in many chapters. Test each new definition and each theorem on them.

- The line $\operatorname{Spec}\mathbb{Z}$, and the curve $\operatorname{Spec}\mathbb{Z}[i]$ over it. Over 2 there is a double point, over 3 one point with a larger residue field, and over 5 there are two points.
- The affine line over $\mathbb{Z}$, whose points are the prime ideals of $\mathbb{Z}[x]$.
- The point with a direction, $\operatorname{Spec} k[\varepsilon]$ with $\varepsilon^2 = 0$. A map from it to a scheme is a point with a tangent vector.
- The line with two origins, where a limit is not unique, and the plane without the origin, which is not affine.
- The family $xy = t$, a hyperbola for $t \neq 0$ and two lines for $t = 0$.
- The conic $x^2 + y^2 = z^2$ over $\mathbb{Z}$, which is a double line over 2.
- The blow-up of the plane at a point, whose fibres jump from one point to a line.
- The cone $uv = w^2$, where a line on the cone is not given by one equation.

Compute in two ways. Many statements of this book are counts, and a program can check them over a finite ring. The projective line over $\mathbb{Z}/4$ has 6 points, and the group $\operatorname{GL}_2(\mathbb{Z}/4)$ has 96 elements. Do a small case by hand before you run the program of the chapter.

## Notation

Rings are commutative and have an identity 1, unless the text says otherwise. $A$ and $B$ are rings, $M$ and $N$ are modules, $\mathfrak{p}$ and $\mathfrak{q}$ are prime ideals, and $\mathfrak{m}$ is a maximal ideal. $k$ is a field of any characteristic. In G7 it was algebraically closed, and here it is so only where the text says it.

$X$, $Y$ and $Z$ are schemes, and $S$ is a base scheme. A7 uses $S$ for a multiplicative set, and G7 uses it for a polynomial ring. Here a graded ring is $S_\bullet$. $x$, $y$ and $\eta$ are points of schemes, and $\eta$ is a generic point. $\mathcal{F}$ and $\mathcal{G}$ are sheaves, $\mathcal{L}$ is a line bundle and $\mathcal{I}$ is a sheaf of ideals. The sections of $\mathcal{F}$ over an open set $U$ form $\mathcal{F}(U)$, which is also written $\Gamma(U, \mathcal{F})$. $\mathcal{O}_X$ is the structure sheaf of $X$. $\mathcal{O}_{X, x}$ is the local ring at the point $x$, $\mathfrak{m}_x$ is its maximal ideal, and $\kappa(x)$ is its residue field.

A morphism $f : X \to Y$ has a map of sheaves $f^\flat : \mathcal{O}_Y \to f_\ast\mathcal{O}_X$, which most books write $f^\sharp$. F6 uses $\mathcal{F}^{\#}$ for the sheaf of a presheaf. As in F6, $f_\ast$ is the direct image and $f^{-1}$ is the inverse image of a sheaf. $f^\ast$ is the pullback of a sheaf of modules. In G7 the same sign $f^\ast$ was the pullback of functions.

$D(f)$ and $V(I)$ are the basic open sets and the closed sets of $\operatorname{Spec} A$. $D_+(f)$ and $V_+(I)$ are those of $\operatorname{Proj} S_\bullet$. The ring $S_{(f)}$ is the part of degree 0 of $S_\bullet$ with $f$ inverted. $\widetilde{M}$ is the sheaf of a module $M$. $\mathbb{A}^n_S$ and $\mathbb{P}^n_S$ are affine and projective $n$-space over $S$, and $(x_0 : \dots : x_n)$ is a point of projective space, which G7 writes with square brackets. $X(T)$ is the set of the maps $T \to X$, and $X(A)$ is the set of the maps $\operatorname{Spec} A \to X$. $X_s$ is the fibre over a point $s$, and $X_T$ is the base change to $T$.

In Chapters 1, 6, 7 and 12, $R$ is a valuation ring and $K$ is its field of fractions. $K(X)$ is the function field of an integral scheme, which G7 writes $k(X)$. $D$ without an argument is a divisor, $\operatorname{Cl}(X)$ is the class group and $\operatorname{Pic}(X)$ is the Picard group. $\Omega_{X/S}$ is the sheaf of differentials, $\omega_X$ is the canonical sheaf and $K_X$ is a canonical divisor. $\mathcal{O}_X(D)$ is the sheaf of a divisor $D$, $\mathcal{L}^\vee$ is the dual of a line bundle, and $\mathcal{H}om_{\mathcal{O}_X}$ is the sheaf of homomorphisms. $\mathbb{P}(\mathcal{E})$ is the projective bundle whose points are the quotient line bundles of $\mathcal{E}$. A reference such as "A7, Section 1.5" points to a section of A7.

## The four parts

Part I, Chapters 1 to 3, is about sheaves, rings and schemes. Chapter 1 takes the sheaves of F6 and adds rings of functions and their values at points. Chapter 2 puts a sheaf of rings on the spectrum of a ring, so that a ring becomes the ring of functions on a space. Chapter 3 glues such spaces to schemes, builds projective space over any ring, and shows that the varieties of G7 are schemes.

Part II, Chapters 4 to 7, is about morphisms, and it holds the milestone. Chapter 4 builds fibre products, and with them reduction modulo a prime, extension of the field and the fibres of a morphism. Chapter 5 sorts morphisms by their fibres and their images, and studies dimension and normalization. Chapter 6 defines separated and proper morphisms, and proves that both can be tested on valuation rings. Chapter 7 builds a scheme from a graded ring, proves the milestone and blows up a closed subscheme.

Part III, Chapters 8 and 9, is about sheaves of modules. Chapter 8 shows that quasi-coherent sheaves are to schemes what modules are to rings, and proves that a coherent sheaf on projective space has enough sections after a twist. Chapter 9 studies the sheaves of rank 1. They unite the ideal classes of number theory with the divisors of geometry, and they describe all maps to projective space.

Part IV, Chapters 10 to 12, is about families and functors. Chapter 10 defines derivatives without limits and finds out which morphisms are smooth. Chapter 11 says which families of schemes are good ones, and rebuilds objects over a small field from objects over a larger field. Chapter 12 describes a scheme by its points in all rings, and uses this to build Grassmannians, group schemes and tangent spaces.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:g13-chapter-graph checks this section by section.

- The milestone: Chapters 1 to 4, and Sections 5.1 to 5.4, 6.1 to 6.7 and 7.1 to 7.6.
- The path to G14 Cohomology of Schemes: Chapters 1 to 11.
- The path to X6 Condensed Mathematics: Chapters 1 to 4, and Sections 8.2 to 8.4, 11.2, 11.8 and 12.1 to 12.3. In Section 11.2, a regular curve is a curve whose local rings at closed points are discrete valuation rings, as in A7.
- A course of one semester: Chapters 1 to 7, and Sections 8.1 to 8.7 and 9.1 to 9.5.
