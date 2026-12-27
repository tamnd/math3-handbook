---
title: How to use this book
---

Is every group of order 1 000 000 solvable? The Sylow theorems of A3 do not settle it at once. Burnside answered the question in 1904, and his proof used the characters of the group: the traces of the matrices by which the group acts on vector spaces. He proved that every group of order $p^a q^b$, with $p$ and $q$ prime, is solvable, and $1\,000\,000 = 2^6 \cdot 5^6$. The first proofs that use no characters came in the 1970s, and they need much more group theory. This book starts with a small case of the same idea. The six symmetries of an equilateral triangle act on the plane by $2 \times 2$ matrices, and the traces of these matrices are $2$, $-1$, $-1$, $0$, $0$ and $0$. These six numbers already tell which symmetries are conjugate, and Chapter 3 shows that they determine the action up to a change of basis. @fig:a8-chapter-graph shows the eleven chapters of the book and how they depend on each other.

::: figure fig:a8-chapter-graph {fig=a8-front-chapter-graph width=0.95}
The eleven chapters of this book in five parts, with short titles. The boxes of each part share a color. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it. The dashed arrow says that Chapter 8 uses only Sections 6.1 to 6.4 of Chapter 6. Sections 7.1 to 7.5 use only Chapters 1 to 4, and the rest of Chapter 7 also uses Chapter 5.
:::

## Why read it

A group is known through the ways in which it acts on vector spaces. Such an action is a representation of the group, and the trace of each matrix of the action gives a function on the group, its character. Characters turn questions about a group into linear algebra and into the arithmetic of roots of unity. They show that the degree of each irreducible representation divides the order of the group. They show that a group of order $p^a q^b$ is solvable. They find the normal subgroups of a group from one table of numbers. The representations of the symmetric groups are a part of combinatorics: they are built from Young tableaux, and their dimensions are counted by the hook length formula. Representations are also the language of the symmetries of physics, chemistry and coding theory, and of the Fourier analysis of finite groups. The book ends with what changes when the characteristic of the field divides the order of the group.

When you finish the book, you can:

- write a representation of a small group as matrices, tell two representations apart, and pass between representations and modules over the group algebra;
- prove Maschke's theorem by averaging, make a representation unitary, and split a representation into isotypic parts;
- compute characters, decide irreducibility by the inner product, and find the multiplicities of the irreducible parts;
- build the character tables of the cyclic, dihedral and quaternion groups and of $A_4$, $S_4$, $A_5$ and $S_5$, and read the normal subgroups and the center from a table;
- induce a character, use Frobenius reciprocity and the Mackey formula, and build the characters of a semidirect product with an abelian normal subgroup by the little group method;
- prove that the degrees of the irreducible characters divide $|G|$, and prove Burnside's $p^a q^b$ theorem;
- build the irreducible representations of $S_n$ from Young tableaux, as Specht modules, count their dimensions by the hook length formula, and compute their characters by the Murnaghan-Nakayama rule;
- decide whether a representation is real, complex or quaternionic by the Frobenius-Schur indicator;
- say what changes when the characteristic of the field divides $|G|$, and compute the Brauer characters and the decomposition matrices of $S_3$ and $S_4$.

## Who this book is for

The book is for students in the third year of university who have finished A6 Modules. It is also for adults who learn on their own. You may study with friends or a class, compute the tables by hand together and compare them with the programs. A15 Finite Group Theory, D6 Algebraic Combinatorics, F14 Monoidal Categories and X15 Vertex Algebras and Moonshine start from this book.

From A6 you need Chapters 1 to 3, 5, 6 and 9 to 13. A6, Chapter 1 defined the group algebra $k[G]$ and showed that a $k[G]$-module is a vector space on which $G$ acts by linear maps. Chapter 1 of this book starts from there. A6, Chapter 6 built the induced module and the dual module and proved Frobenius reciprocity for modules. Chapter 1 of this book uses the dual module, and Chapter 5 uses the induced module. Some reading paths of A6 leave out its Chapters 6 and 13. Read Chapter 6 before Chapter 5 of this book, and Chapter 13 before Chapter 10, if you skipped them. A6, Chapters 9 to 12 proved the Krull-Schmidt theorem, Schur's lemma, the structure of semisimple modules, the Artin-Wedderburn theorem with $\mathbb{C}[G]$ as a product of matrix rings, and built the Jacobson radical. Chapters 10 and 11 of this book use the central simple algebras of A6, Chapter 13.

From A3 you need group actions, orbits, stabilizers, conjugacy classes and the class equation of A3, Chapter 4, and the Sylow theorems of A3, Chapter 5. You also need the cycle types of permutations and the simplicity of $A_5$ of A3, Chapter 6, the semidirect products of A3, Chapter 7, and the solvable groups of A3, Chapter 10. A3, Chapter 10 stated Burnside's $p^a q^b$ theorem, and Chapter 7 of this book proves it. From A2 you need dual spaces, Hermitian inner products and unitary operators, the spectral theorem for commuting normal operators, bilinear forms, tensor products with the Kronecker product of matrices, and exterior and symmetric powers. These are A2, Chapters 3 and 8 to 12. From A4 you need the rings $k[x]/(f)$ (A4, Chapter 2), the Frobenius map of a ring of characteristic $p$ (A4, Chapter 3), Gauss's lemma (A4, Chapter 5) and the cyclotomic polynomials (A4, Chapter 6). You also need the finitely generated modules over $\mathbb{Z}$ (A4, Chapter 9) and the conjugacy classes of $\mathrm{GL}_2$ over a finite field (A4, Chapter 10).

The closure of this book also holds A1, F1, N1 and the school volumes. A5 Galois Theory is not in the closure. Many readers have met it, and the last sections of Chapters 3, 6 and 7 are links to its characters, finite fields and cyclotomic fields. The last section of Chapter 9 is a link to the partitions and tableaux of D1 and D2. You can skip these link sections. Take the test @sec:a8-are-you-ready first. It takes about 45 minutes. Each answer names the section of A1, A2, A3, A4 or A6 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and an opening question about one of the groups of @sec:a8-groups, such as the ways in which the six symmetries of a triangle act by matrices. The chapter answers the question by hand on that group before it states a theorem for all groups.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and worked examples. A long proof starts with its plan in numbered steps, and the proof follows the plan.
5. Programs. Each chapter has a package in the language Go, in the folder `examples/A8` of the source of the book, with tests that check it. Each chapter also has 9 to 11 figures, each drawn by a program.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Eighteen exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers. One exercise asks you to compute with the program of the chapter, and one asks you to write a proof in Lean. Every exercise has a solution or a hint.

A few theorems are stated without proof, because their proofs need more than this book can hold. The Murnaghan-Nakayama rule in Chapter 9 and the theorem that the irreducible Brauer characters are a basis in Chapter 11 are among them. The text marks each of them, says where to find its proof, and checks it on the tables of the book.

Lean is a computer program that checks every step of a proof, and F1 teaches how to read it, from Section 1.6 on. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. The library of the series has a module for each chapter of this book. The Lean library Mathlib has representations and their characters, the orthogonality relations, Maschke's theorem, induction with Frobenius reciprocity, the cycle types of permutations, double cosets, Young diagrams and the integrality of character values. It has no Burnside $p^a q^b$ theorem, no Mackey formula, no Clifford theorem, no Specht modules, no hook length formula, no Frobenius-Schur indicator and no Brauer characters, so these results have no Lean proof yet.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read the proof of a theorem about all character tables, compute the table of a small group by hand, and check the theorem on it. After you read the proof, close the book and write it again in your own words.

The book keeps four rules.

- The same groups run through the book, and @sec:a8-groups lists them. Each chapter meets them before it meets a theorem.
- A picture or a worked table comes before each abstract step. Each definition is first seen on one of these groups, and each theorem is followed by a check on a table.
- Every table that the text prints is computed again by a Go program. The program checks the orthogonality relations and prints the numbers, so you can compute them again.
- Each chapter has 9 to 11 figures, each drawn by a program in the folder `figs/A8`. The figures show groups that act on shapes, tables as colored grids, characters as points of the complex plane, and Young diagrams with their hooks.

You can check some numbers of the book now. The irreducible characters of $S_5$ have the degrees 1, 1, 4, 4, 5, 5 and 6, and their squares add up to 120. Those of $A_5$ have the degrees 1, 3, 3, 4 and 5, and the two characters of degree 3 take the values $(1 + \sqrt{5})/2$ and $(1 - \sqrt{5})/2$ on the 5-cycles. $\mathrm{GL}_2(\mathbb{F}_3)$ has 8 conjugacy classes and the degrees 1, 1, 2, 2, 2, 3, 3 and 4, whose squares add up to 48. The shape $(4, 3, 2, 1)$ has 768 standard Young tableaux. $S_4$ has 9 elements of order 2, and these with the identity make 10 elements. The degrees of the irreducible characters of $S_4$ are 1, 3, 2, 3 and 1, and their sum is also 10. Chapter 10 explains why.

Run the program of a chapter after you have done a small case by hand. Then compare your table with the table of the program. If they differ, the orthogonality relations of Chapter 3 often show which entry is wrong.

## Notation

$G$ is a finite group, $k$ is a field, and $V$ is a vector space over $k$ of finite dimension. A representation is a homomorphism $\rho : G \to \mathrm{GL}(V)$, and its degree is $\dim V$. The character of $V$ is $\chi_V$, with $\chi_V(g) = \operatorname{tr} \rho(g)$. $\operatorname{Irr}(G)$ is the set of irreducible characters over $\mathbb{C}$, and $\chi_1$ is the trivial character. The inner product of two class functions is
$$\langle \varphi, \psi \rangle = \frac{1}{|G|} \sum_{g \in G} \varphi(g) \overline{\psi(g)}.$$
$C_G(g)$ is the centralizer of $g$, and $g^G$ is its conjugacy class. For a subgroup $H$ of $G$, $\operatorname{Res}^G_H$ and $\operatorname{Ind}^G_H$ are restriction and induction. In tables they are written $\chi \downarrow H$ and $\psi \uparrow G$.

A partition $\lambda$ of $n$ is written $\lambda \vdash n$. It has the Young diagram $[\lambda]$, the conjugate partition $\lambda'$ and the hook lengths $h(i, j)$. $f^\lambda$ is the number of standard Young tableaux of shape $\lambda$. $M^\lambda$ is the Young permutation module, $S^\lambda$ is the Specht module, and $\chi^\lambda$ is its character. $z_\lambda$ is the order of the centralizer of a permutation of cycle type $\lambda$. $\nu(\chi)$ is the Frobenius-Schur indicator of $\chi$. In Chapter 11, $p$ is a prime, $\mathbb{F}_p$ is the field with $p$ elements, $\varphi$ is a Brauer character, $D$ is the decomposition matrix and $C$ is the Cartan matrix.

The letter $\chi$ is a character in this book, and not the Euler characteristic, and $\nu$ is the indicator, and not a measure. A reference such as "A6, Theorem 11.10" points to a result of A6. Here it is the Artin-Wedderburn theorem.

## The five parts

Part I, Chapters 1 and 2, is the foundation. Chapter 1 defines representations, gives the examples that run through the book, and shows that a representation of $G$ over $k$ is the same thing as a module over the group algebra $k[G]$. It builds direct sums, duals, tensor products and the space of invariant vectors, and it finds the representations of the smallest groups by hand. Chapter 2 proves Maschke's theorem by averaging: when the characteristic of $k$ does not divide $|G|$, every representation is a direct sum of irreducible ones. It makes each complex representation unitary, and it shows that the regular representation holds each irreducible representation as many times as its degree.

Part II, Chapters 3 and 4, is about characters. Chapter 3 proves that the irreducible characters are orthonormal and form a basis of the class functions, and it uses the inner product to split representations into irreducible parts. Chapter 4 builds the character tables of $S_4$, $A_5$ and other small groups, proves the column orthogonality relations, and reads the normal subgroups, the center and the class algebra constants from a table.

Part III, Chapters 5 to 7, is induction and arithmetic. Chapter 5 induces representations from subgroups and proves Frobenius reciprocity and Artin's induction theorem, and it states Brauer's induction theorem. Chapter 6 proves the Mackey formula and Clifford's theorem, builds the characters of semidirect products, and finds the degrees of the irreducible characters of $\mathrm{GL}_2$ over a finite field. Chapter 7 proves that the degrees divide the order of the group and proves Burnside's $p^a q^b$ theorem, the milestone of the book, and Frobenius's theorem on the kernel of a Frobenius group.

Part IV, Chapters 8 and 9, is about the symmetric groups. Chapter 8 names the irreducible characters of $S_n$ by partitions, through the permutation characters of the Young subgroups and the dominance order. Chapter 9 builds the Specht modules from Young tableaux, proves the standard basis, the branching rule and the hook length formula, and states the Murnaghan-Nakayama rule.

Part V, Chapters 10 and 11, goes beyond the complex numbers. Chapter 10 decides which representations can be written over the real numbers, by the Frobenius-Schur indicator, and it counts square roots in a group. Chapter 11 is a first look at modular representations: Brauer characters, decomposition and Cartan matrices, and blocks, worked out for $S_3$ and $S_4$.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books. The program of @fig:a8-chapter-graph checks that each path holds every chapter that its chapters use.

- The core, for every reader: Chapters 1 to 4.
- The path to the milestone: the core, then Sections 7.1 to 7.5. Sections 7.4 and 7.5 use the table of $A_5$ of Section 4.5.
- The path to the symmetric groups: the core, then Chapter 5, Sections 6.1 to 6.4, and Chapters 8 and 9. Chapter 8 uses the Mackey formula of Section 6.2 and Clifford's theorem of Section 6.4.
- The path to real representations: the core, then Chapter 10. Only the last example of Section 10.4 uses Section 8.6 and Chapter 9.
- The path to modular representations: the core, then Chapter 11. Chapter 11 uses the table of $S_4$ of Chapter 4, and only its Compute exercise uses the Specht modules of Chapter 9.
- The path to A15 Finite Group Theory: the core, then Chapters 5, 6, 7 and 11.
- The path to D6 Algebraic Combinatorics: the core, then Chapter 5, Sections 6.1 to 6.4, and Chapters 8 and 9.
- A course of one semester: Chapters 1 to 5, Sections 6.1 to 6.4, and Chapter 7.
