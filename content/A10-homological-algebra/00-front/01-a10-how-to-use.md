---
title: How to use this book
---

Let the group with two elements act on the integers by $x \mapsto -x$, and look at the exact sequence

$$0 \to \mathbb{Z} \xrightarrow{\;2\;} \mathbb{Z} \to \mathbb{Z}/2 \to 0.$$

The action goes to each term. Now keep only the elements that do not move. In $\mathbb{Z}$ this is the element 0, and in $\mathbb{Z}/2$ both elements stay. So the sequence of the fixed elements is $0 \to 0 \to 0 \to \mathbb{Z}/2 \to 0$, and it is not exact. The class of 1 is fixed, and it does not come from a fixed integer. One element is lost.

Homological algebra finds the place where such an element goes. In this example the place is a group $H^1$ with two elements, made from $\mathbb{Z}$ with this action. After it come the groups $H^2, H^3, H^4, \dots$, which are $0, \mathbb{Z}/2, 0, \dots$ with period 2. The term $\mathbb{Z}/2$ has such groups too. Together they repair the sequence: it becomes a long sequence that is exact at every term.

Such groups are built from other groups of the same kind. Let the symmetric group $S_3$ act on $\mathbb{Z}$ so that nothing moves. Its groups $H^0, H^1, H^2, \dots$ are

$$\mathbb{Z},\ 0,\ \mathbb{Z}/2,\ 0,\ \mathbb{Z}/6,\ 0,\ \mathbb{Z}/2,\ 0,\ \mathbb{Z}/6,\ \dots$$

with period 4 from $H^1$ on. Chapter 10 finds this list from the two smaller groups $C_3$ and $S_3/C_3$, by a spectral sequence. @fig:a10-chapter-graph shows the thirteen chapters of the book in four parts and how they depend on each other.

::: figure fig:a10-chapter-graph {fig=a10-front-chapter-graph width=0.95}
The thirteen chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1 to 6 and 8 to 10 hold the proof and the uses of the main theorem, the Grothendieck spectral sequence. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account. An arrow is left out when a path of other arrows already gives it.
:::

## Why read it

In A6 you saw that a tensor product can lose an injection and that Hom can lose a surjection. Each time an exact sequence went in, and a sequence with a gap came out. This book measures the gaps. The idea is always the same. Replace an object by a resolution, which is a complex of good objects. Apply the functor to the complex. Then take cohomology. The answer does not depend on the resolution, and this is the first theorem that the book needs.

The same few lines then give many theories. The functor $\operatorname{Hom}$ gives the groups $\operatorname{Ext}$, which count extensions of modules. The tensor product gives $\operatorname{Tor}$, which measures how far a module is from being flat. The fixed elements of a group give the cohomology of groups, which counts extensions of groups and describes division algebras over a field. The sections of a sheaf give the cohomology of the sheaf, which measures how far local solutions are from a global one.

The milestone of the book is the Grothendieck spectral sequence. It computes the derived functors of a composite $G \circ F$ from those of $F$ and those of $G$:

$$E_2^{p,q} = (R^pG)(R^qF)(A) \Rightarrow R^{p+q}(GF)(A).$$

For a group with a normal subgroup it builds the cohomology of the group from the subgroup and the quotient. For a continuous map it is the spectral sequence of Leray. The last part of the book works with the complexes themselves in place of their cohomology. There the theorem on composites becomes one short formula.

When you finish the book, you can:

- compute the cohomology of a complex, of a cone and of a total complex, with correct signs;
- resolve a module or a sheaf, and compute derived functors with any resolution by objects on which the derived functors vanish;
- compute $\operatorname{Ext}$ and $\operatorname{Tor}$ over $\mathbb{Z}$, over polynomial rings and over group rings, and read $\operatorname{Ext}^1$ as extensions;
- prove Hilbert's syzygy theorem, and find the global dimension of a polynomial ring;
- classify the extensions of a group with an abelian kernel, and compute the cohomology of small groups;
- use Lie algebra cohomology and Hochschild cohomology for extensions and deformations;
- set up a spectral sequence from a filtration or from a double complex, and read its low degrees;
- prove the Grothendieck spectral sequence, and use it for a normal subgroup and for a continuous map;
- work in a triangulated category, in particular with the octahedral axiom;
- define a derived category, compute its morphisms, and compose derived functors there.

## Who this book is for

The book is for graduate students, and for students in the last year of university, who have finished A6 Modules and F6 Category Theory. It is also for adults who learn on their own, with friends or in a study group. Many later books start from it, among them A16 Cohen-Macaulay Rings, A19 Quiver Representations, G10 Homotopy Theory, G14 Cohomology of Schemes and T6 Class Field Theory.

You do not need algebraic topology, Galois theory, algebraic geometry or Lie algebras. You need these parts of earlier books.

- From A6: Chapters 1 to 3 and 5 to 8. They give modules over any ring, exact sequences, the snake lemma, projective modules, the tensor product, Hom, injective and flat modules, and exterior powers. Chapter 13 gives central simple algebras, for the last section of Chapter 6, and Chapter 14 gives Morita equivalence.
- From F6: Chapters 1 to 6 for categories, limits, filtered colimits and adjunctions, Chapter 9 for abelian categories, Chapter 11 for Kan extensions, and Chapter 12 for sheaves of abelian groups on a space.
- From A3: semidirect products and extensions in Chapter 7, Sylow subgroups in Chapter 5, and free groups with presentations in Chapter 11, all for Chapters 6 and 10.
- From G1: topological spaces, compactness and the product topology, for sheaves in Chapter 4 and profinite groups in Chapter 6.

The closure of this book, which is all the books that it needs directly or through other books, also holds A1, A2, A4, F1, F3, N1 and N3, and the school volumes except S22. Take the test @sec:a10-are-you-ready first. It takes about 45 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question about one small complex, group or algebra, which the chapter answers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. A new idea is first seen on an example that fits on one line. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in numbered steps, and the proof follows the plan. A box with the name "Pitfall" names an error that is easy to make, and many of these errors are signs.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the cohomology of a complex of integer matrices, a minimal resolution, all pages of a spectral sequence, and the group that belongs to a cocycle. The programs are in the folder `examples/A10` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has derived functors, the cohomology of groups, triangulated categories and derived categories. It has no global dimension and no Hochschild cohomology, so some theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on, and F6, Chapter 13 shows categories in Mathlib.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, most of them from papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, most of them because their proofs need tools that this book does not build. The theorem of Poincaré, Birkhoff and Witt and Brown's representability theorem are two of them. The text marks each of them and says where to find its proof. Chapters 6, 7 and 10 end with sections whose titles start with "Link". They show where the chapter meets a book outside the closure. These books are A5 Galois Theory and A9 Lie Algebras. No later section of the core text uses a Link section.

## How to read

Draw every diagram yourself. A page of this book often has more arrows than words, and an arrow that you have drawn is easier to follow than one that you have only seen. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Do the first computations by hand with small numbers. A few examples come back in many chapters. Test each new definition and each theorem on them.

- The module $\mathbb{Z}/2$ over the rings $\mathbb{Z}$ and $\mathbb{Z}/4$, and over the group ring of the group $C_2$.
- The field $k$ as a module over $k[x]$, over $k[x, y]$ and over $k[x]/(x^2)$.
- The complex $\dots \to \mathbb{Z}/4 \to \mathbb{Z}/4 \to \dots$ in which each map is multiplication by 2.
- The groups $C_n$, $S_3$, $C_2 \times C_2$, $D_4$ and $Q_8$.
- The constant sheaf on the interval and on the circle.

Keep the table of signs of Chapter 1 beside you. Different books choose different signs, and no choice is the right one. A computation goes wrong when two choices meet in it. This book has one choice for each object, and the table says how to translate from other books and from Mathlib.

Many groups in this book are computed twice, by hand in the text and by a program of the chapter. Do the same: guess the answer, compute it by hand, and then run the program.

## Notation

$\mathcal{A}$ and $\mathcal{B}$ are abelian categories. $A$, $B$, $C$, $M$ and $N$ are objects of an abelian category or modules or complexes of them, and the text says each time which. All complexes are cochain complexes: the differential $d^i\colon C^i \to C^{i+1}$ raises the degree by 1. A chain complex, whose differential $d_i\colon C_i \to C_{i-1}$ lowers the degree, is read in this way by $C^i = C_{-i}$. A6 and G5 write chain complexes. $H^i(C)$ is the cohomology of a complex and $H_i(C)$ its homology, so $H_i(C) = H^{-i}(C)$.

$C[n]$ is the complex $C$ moved $n$ steps to the left, so $C[1]^i = C^{i+1}$, and its differential gets the sign $(-1)^n$. $\operatorname{cone}(f)$ is the cone of a morphism of complexes, and $\operatorname{Tot}(C)$ is the total complex of a double complex. $\operatorname{Hom}^\bullet(A, B)$ is the complex of the homomorphisms of all degrees. $\mathsf{Ch}(\mathcal{A})$, $\mathsf{K}(\mathcal{A})$ and $\mathsf{D}(\mathcal{A})$ are the category of complexes, the homotopy category and the derived category. The signs $+$, $-$ and $b$ above them mean complexes that are bounded below, bounded above, and bounded on both sides.

$F$ and $G$ are additive functors. $R^iF$ and $L_iF$ are the derived functors of $F$, and $\mathbf{R}F$ and $\mathbf{L}F$ are the functors between derived categories. $\delta$ is a connecting morphism. $\operatorname{Ext}^i_R(M, N)$ and $\operatorname{Tor}_i^R(M, N)$ are the derived functors of Hom and of the tensor product over the ring $R$. In Chapters 6 and 10, $G$ is also a group. Then $A^G$ and $A_G$ are the invariants and the coinvariants of a $G$-module $A$, and $H^n(G, A)$ and $H_n(G, A)$ are the cohomology and the homology of $G$ with values in $A$.

$\mathcal{F}$ and $\mathcal{G}$ are sheaves of abelian groups, which F6 writes $F$ and $G$. $H^i(X, \mathcal{F})$ is the cohomology of the space $X$ with values in the sheaf, with a comma. In G5 the singular cohomology $H^n(X; G)$ has a semicolon. $\mathfrak{g}$ is a Lie algebra and $U(\mathfrak{g})$ its enveloping algebra. $HH^n(A, M)$ is Hochschild cohomology. $E_r^{p,q}$ is a term on page $r$ of a spectral sequence, with $p$ on the horizontal axis and $q$ on the vertical axis, and $d_r$ is its differential. A reference such as "A6, Section 5.3" points to a section of A6.

## The four parts

Part I, Chapters 1 to 4, is about complexes and derived functors. Chapter 1 defines complexes, homotopies and quasi-isomorphisms, and fixes the signs. Chapter 2 finds the long exact sequence of a short exact sequence of complexes, and shows that it is the sequence of a cone. Chapter 3 resolves modules, sheaves and complexes by projective or injective objects. Chapter 4 defines derived functors, characterizes them by a universal property, and uses them for sheaves on the interval and on the circle.

Part II, Chapters 5 to 7, is about the cohomology of rings, groups and algebras. Chapter 5 studies $\operatorname{Ext}$ and $\operatorname{Tor}$, and proves Hilbert's syzygy theorem. Chapter 6 studies the cohomology of groups, and uses it for extensions of groups, for fields and for division algebras. Chapter 7 does the same for Lie algebras and for associative algebras, where the second cohomology group describes deformations.

Part III, Chapters 8 to 10, is about spectral sequences. Chapter 8 explains what a spectral sequence is and how to read one. Chapter 9 builds the spectral sequences of a filtered complex and of a double complex. Chapter 10 proves the milestone, and computes with it for groups, for continuous maps and for open covers.

Part IV, Chapters 11 to 13, is about derived categories. Chapter 11 gives the axioms of a triangulated category, and inverts morphisms by fractions. Chapter 12 builds the derived category, in which a module and its resolutions are isomorphic. Chapter 13 defines derived functors between derived categories. It ends with two algebras whose module categories are not equivalent and whose derived categories are.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use. The program of @fig:a10-chapter-graph checks this section by section.

- The milestone: Chapters 1 to 4, Sections 5.1 to 5.4 and 6.1 to 6.7, Chapter 8, Sections 9.1 to 9.4, and Sections 10.1 to 10.6.
- The path to algebraic geometry and G14: Chapters 1 to 5, 8 and 9, Sections 10.2, 10.3 and 10.7, and Chapters 11 to 13.
- The path to T6 Class Field Theory: Chapters 1 to 6 and 8 to 10.
- The path to A19 Quiver Representations: Chapters 1 to 5 and 11 to 13, without Sections 13.3 and 13.6.
- The path to A16 Cohen-Macaulay Rings: Chapters 1 to 5, 8 and 9.
- The path to G10 Homotopy Theory: Chapters 1 to 6 and 8 to 12.
- A course of one semester: Chapters 1 to 4, Sections 5.1 to 5.6 and Sections 6.1 to 6.6.
