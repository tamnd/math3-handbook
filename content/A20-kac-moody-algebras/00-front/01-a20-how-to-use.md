---
title: How to use this book
---

Take the matrix $\begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$. It has $2$ on the diagonal and nonpositive integers off it, as a Cartan matrix of A9 has. But its determinant is $0$, and the vector $(1, 1)$ is in its kernel, so it is on no list of A9. In 1968 Kac and Moody found, each on his own, that Serre's relations make sense for every matrix of this kind. For this matrix they give an algebra of infinite dimension. It is built from the loops $\mathfrak{sl}_2 \otimes \mathbb{C}[t, t^{-1}]$, with one central element and one derivation added. Its roots are not all of the same kind: some have length $0$. Its characters are infinite sums, and the formula of Weyl for them, once extended, gives Jacobi's triple product. This book builds these algebras, finds their roots and their modules, and proves the character formula of Weyl and Kac. @fig:a20-chapter-graph shows the twelve chapters and how they depend on each other.

::: figure fig:a20-chapter-graph {fig=a20-front-chapter-graph width=0.95}
The twelve chapters of this book in four parts, with short titles. Each box names its part, and the boxes of each part share a color. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it.
:::

## Why read it

A9 ends with the list of the semisimple Lie algebras over $\mathbb{C}$ and the formulas of Weyl for their modules. Each algebra comes from its Cartan matrix, and the matrix is positive definite after a scaling. This book drops the last condition. A generalized Cartan matrix has $2$ on the diagonal, nonpositive integers off it, and zeros in symmetric places. Each such matrix gives a Lie algebra, its Kac-Moody algebra.

The matrices fall into three types (@sec:gcmx-trichotomy). The matrices of finite type give the algebras of A9 again. The matrices of affine type give the affine algebras, which are central extensions of algebras of loops in a simple Lie algebra. These algebras have a rich theory of modules. With the right factors, the characters of each level span a space that $\mathrm{SL}_2(\mathbb{Z})$ maps to itself (Chapter 10). The denominator identities of these algebras are the identities of Euler, Jacobi and Macdonald. The matrices of indefinite type give algebras whose root multiplicities have no known simple formula in general (as far as we know on 29 December 2026). Among them are the hyperbolic algebras, such as the algebra of $E_{10}$.

When you finish the book, you can:

- decide whether a generalized Cartan matrix is of finite, affine or indefinite type, and name its diagram in the first two cases;
- build the algebra of a matrix, and find its centre, its ideals and its root multiplicities in small height;
- find the invariant form and the Casimir operator of a symmetrizable algebra;
- list the real and the imaginary roots of an affine algebra, and write an affine Weyl group as a semidirect product;
- pass between an affine algebra and a loop algebra, and explain why the central extension is unique;
- decide whether a highest weight module is integrable, and list its weights;
- prove the Weyl-Kac formula, and compute root multiplicities and weight multiplicities from it;
- prove Jacobi's triple product, Euler's pentagonal number theorem and the Macdonald identities from one denominator identity;
- build the Virasoro algebra from currents, and compute central charges;
- transform characters under $\tau \mapsto -1/\tau$, and check a table of the matrix $S$;
- build the basic representation of an affine algebra of type A, D or E with vertex operators;
- say what the moonshine conjecture claims, and how a Lie algebra with imaginary simple roots enters its proof.

## Who this book is for

The book is for graduate students who have finished A9 Lie Algebras. You need the root space decomposition, root systems with their bases, the Weyl group and its presentation, and the Dynkin diagrams with their classification. You need the theorem of Poincaré, Birkhoff and Witt, Verma modules, the theorem of the highest weight and the Weyl character formula. A9 proves all of these, except Serre's theorem and the conjugacy of Cartan subalgebras. This book uses neither of these two theorems in a proof.

From A2 Advanced Linear Algebra you need the theorem of Perron and Frobenius on nonnegative matrices, in Chapter 13, and symmetric bilinear forms with their signature, in Chapter 10. Chapter 1 of this book decides the type of a matrix by the Perron root of a nonnegative matrix. From A3 Groups you need semidirect products, in Chapter 7, and presentations of groups, in Chapter 11. The affine Weyl groups of the fourth chapter are semidirect products. From A6 Modules you need the tensor and symmetric algebras, in Chapter 8, and Schur's lemma, in Chapter 10.

The closure of this book also holds A1, A4, F1, N1 and the school volumes except S22. Modular forms, complex analysis, partitions and vertex algebras are not assumed. The chapter on theta functions states three facts of analysis with their sources, and it uses nothing else from analysis. Take the test @sec:a20-are-you-ready first. It takes about an hour. Each answer names the section of A9, A2, A3 or A6 that teaches the skill.

## How a chapter goes

Each chapter has the same parts.

1. An opening section with a question and a small computation on one of the examples of the stock below.
2. Goals and prerequisites.
3. The sections, at most nine. Each section gives definitions, theorems with full proofs, and worked examples. Before a long proof, the text gives its plan in four lines.
4. "Check yourself" at the end of each section: three short questions, with answers at the end of the chapter.
5. Notes: the history of the ideas, where they go, and other books.
6. A summary, with a table of the symbols of the chapter.
7. Sixteen exercises on a ladder of four steps. One star (★) is a direct use of a section, and four stars (★★★★) are harder problems, each from a source that the solution names. One exercise asks you to compute with the program of the chapter, and one asks you to write a proof in Lean. Every exercise has a solution.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read the proof of a general theorem, check it on the smallest example of the stock. After the proof, close the book and write the proof again in your own words.

The book keeps these rules.

- Each new idea starts with the smallest example. Each chapter works out the affine algebra of $\mathfrak{sl}_2$ before it states a general theorem.
- A number that a sentence claims is in a table, and a program of `examples/A20` computes the table.
- Before each long proof the text gives its plan in four lines, and the proof follows the plan.
- A theorem that the book states and does not prove is marked "stated", with its source. The text says at this place that it is not proved here. No result with a full proof rests on a stated theorem, with two exceptions. The chapter on theta functions rests on its three facts of analysis. The outline of the proof of the moonshine conjecture rests on the theorem on the moonshine module. The last chapters say so where they use them.
- The word "open" always has a date. A problem is open on that date in the sources that the text names. The text does not call a problem open without such a date.

The book states some theorems with their sources and does not prove them. These are the theorems of Peterson and Kac on conjugacy, of Kumar and Mathieu, of Friedan, Qiu and Shenker, and of Feigin and Frenkel. The theorems of Lepowsky and Wilson, of Frenkel, Lepowsky and Meurman, of Borcherds, and of Khovanov, Lauda and Rouquier are stated too, and so is Verlinde's formula.

You can check some numbers of the first chapter now. The matrix $E_{10}$ has the determinant $-1$ (@prop:gcmx-e10). The affine diagram $E_8^{(1)}$ has the marks $a_0, \dots, a_8$ equal to $1, 2, 3, 4, 6, 5, 4, 3, 2$, with the sum $30$. For $F_4^{(1)}$ the sums of the marks and of the comarks are $12$ and $9$, and for $G_2^{(1)}$ they are $6$ and $4$ (@sec:gcmx-marks). There are $238$ hyperbolic diagrams, of ranks $3$ to $10$ (@sec:gcmx-hyperbolic).

## The stock of examples

The same examples run through the book.

- The four matrices of size $2$ of the opening section of Chapter 1: $\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$ of finite type, $\begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$ and $\begin{pmatrix} 2 & -4 \\ -1 & 2 \end{pmatrix}$ of affine type, and $\begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$ of indefinite type (@sec:gcmx-opening).
- The affine algebras of $\mathfrak{sl}_2$, of $\mathfrak{sl}_3$ and of the algebra of type $E_8$. The first one, written $\widehat{\mathfrak{sl}}_2$, comes first in every chapter.
- The hyperbolic matrix $E_{10}$ (@sec:gcmx-hyperbolic).

The matrix $\begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$ is the smallest symmetric one of size $2$ whose algebra has roots of negative squared length. Its root multiplicities return in the chapter on generators and relations and in the chapter on the character formula.

## Notation

All Lie algebras are over $\mathbb{C}$, unless a section says $\mathbb{R}$. A generalized Cartan matrix is $A = (a_{ij})$ of size $n$, with $a_{ij} = \langle \alpha_i^\vee, \alpha_j \rangle$, as in the book of Kac [@kac1990]. A9 uses $c_{ij} = \langle \alpha_i, \alpha_j \rangle$. So $A = C^T$ for the Cartan matrix $C$ of A9, and the types $B$ and $C$ change places if you forget the transpose. For $B_2$, with $\alpha_2$ short, A9 has $C = \begin{pmatrix} 2 & -2 \\ -1 & 2 \end{pmatrix}$, and this book has $A = \begin{pmatrix} 2 & -1 \\ -2 & 2 \end{pmatrix}$ (@sec:gcmx-matrices). The arrow of a diagram points to the shorter root, as in A9.

$\mathfrak{h}$ is the Cartan subalgebra and $\mathfrak{h}^*$ its dual. $\alpha_i$ are the simple roots and $\alpha_i^\vee$ the simple coroots. $e_i$ and $f_i$ are the Chevalley generators. $Q$ is the root lattice, and $Q_+$ the set of sums of simple roots with coefficients in $\mathbb{N}$. $\mathfrak{g}(A)$ is the Kac-Moody algebra, $\mathfrak{g}'(A)$ its derived algebra, and $\mathfrak{n}_+$, $\mathfrak{n}_-$ its positive and negative parts. $\Delta$ is the set of roots of $\mathfrak{g}(A)$, with the positive roots $\Delta_+$, the real roots $\Delta^{\mathrm{re}}$ and the imaginary roots $\Delta^{\mathrm{im}}$. The letter $\Phi$ stays for a finite root system, and $\operatorname{mult} \alpha$ is the dimension of $\mathfrak{g}_\alpha$.

$(x \mid y)$ is the invariant form, $\Omega$ the Casimir operator, and $\rho$ an element of $\mathfrak{h}^*$ with $\langle \rho, \alpha_i^\vee \rangle = 1$ for all $i$. $W$ is the Weyl group, $\ell(w)$ the length and $\varepsilon(w) = (-1)^{\ell(w)}$ the sign. A dot marks the finite object under an affine algebra: $\dot{\mathfrak{g}}$, $\dot{\mathfrak{h}}$, $\dot\rho$ and $\dot W$, with the highest root $\theta$ and the rank $\ell$. $\delta$ is the null root of an affine algebra and never the Weyl vector. $a_i$ and $a_i^\vee$ are the marks and the comarks, and $h$ and $h^\vee$ the Coxeter number and the dual Coxeter number. An element of $\mathfrak{h}$ is $h$ too, and the text says which. $K$ is the canonical central element, $d$ the scaling element and $k$ the level.

$\Lambda$, $\lambda$ and $\mu$ are weights, and $\Lambda_i$ the fundamental weights. $P$ is the set of integral weights and $P_+$ that of the dominant integral weights. $M(\Lambda)$ is the Verma module and $L(\Lambda)$ its irreducible quotient, as in A9. $\operatorname{ch} V$ is the formal character, and $e^\lambda$ a formal exponential. $\varphi(q)$ is the product of the factors $1 - q^n$ over $n \ge 1$, and $\eta(\tau) = q^{1/24} \varphi(q)$ with $q = e^{2\pi i \tau}$. $\mathrm{Vir}$ is the Virasoro algebra, with the basis $L_n$, the central element $C$ and the central charge $c$.

The simple roots of an affine algebra are $\alpha_0, \dots, \alpha_\ell$. In type $A_{2\ell}^{(2)}$ the numbering is that of Kac, with $a_0 = 2$. The affine algebra of $\dot{\mathfrak{g}}$ is $\mathbb{C}[t, t^{-1}] \otimes \dot{\mathfrak{g}} \oplus \mathbb{C}K \oplus \mathbb{C}d$, with $d$. The text writes "with $d$" and "without $d$" where the difference matters. A reference such as "A9, Theorem 9.4" points to a result of A9.

## The four parts

Part I, Chapters 1 to 4, goes from a matrix to an algebra. Chapter 1 sorts the generalized Cartan matrices into three types and lists the diagrams of finite and of affine type. Chapter 2 builds the Kac-Moody algebra of a matrix by generators and relations, and shows that Serre's relations hold in it. Chapter 3 builds the invariant form of a symmetrizable algebra and its Casimir operator. Chapter 4 builds the Weyl group, the Tits cone and the real and imaginary roots, and finds the roots and the Weyl group of an affine algebra.

Part II, Chapters 5 and 6, is about affine algebras and their modules. Chapter 5 realizes each untwisted affine algebra as a central extension of a loop algebra, and shows that the extension is unique. Chapter 6 builds the integrable highest weight modules, finds their weights, and proves complete reducibility and unitarity.

Part III, Chapters 7 to 10, is about characters and identities. Chapter 7 proves the Weyl-Kac character formula, the milestone of the book, and shows that Serre's relations are enough. Chapter 8 proves the Macdonald identities, with Jacobi's triple product and Euler's pentagonal number theorem as the smallest cases. Chapter 9 builds the Virasoro algebra and the construction of Sugawara, and computes central charges. Chapter 10 makes the characters into functions on the upper half plane and finds how they change under $\tau \mapsto -1/\tau$.

Part IV, Chapters 11 and 12, is about vertex operators and moonshine. Chapter 11 builds the basic representation of an affine algebra of type A, D or E by vertex operators, the theorem of Frenkel, Kac and Segal. Chapter 12 is an overview. It treats the Lie algebras of Borcherds with imaginary simple roots and their denominator formula, and it outlines how Borcherds proved the moonshine conjecture.

## Programs and Lean

Each chapter has a package in the language Go, in the folder `examples/A20` of the source of the book, with tests that check it. The package of Chapter 1 is `examples/A20/cartan`. It decides the type of a matrix, computes the marks and the comarks, and counts the hyperbolic matrices of size $3$. The packages compute with exact integers and fractions. A program finds a wrong case and does not prove a claim, so the text proves each claim and uses the program as a check.

Lean is a computer program that checks every step of a proof, and F1 teaches how to read it. The library of the series plans a module for each chapter of this book. In the version that we use, Mathlib has the Cartan matrices of finite type with `Matrix.IsFiniteCartan`. It has the Lie algebra of a matrix by Serre's relations with `Matrix.ToLieAlgebra`, loop algebras and the pentagonal number theorem. It has no predicate for generalized Cartan matrices of all types and no Weyl-Kac formula.

## Reading paths

You can read the book in order. The paths below are shorter. The program of @fig:a20-chapter-graph checks that each path holds every section that its sections use. Each path also holds the opening section of each chapter that it enters, which proves nothing that a later section uses.

- The shortest path to the milestone: Sections 1.2 to 1.4, 2.2 to 2.6, 3.2 to 3.4, 3.6 and 3.7. Then Sections 4.2 to 4.4, 6.2 to 6.5 and 7.2 to 7.5. This path gives the Weyl-Kac formula for every symmetrizable matrix.
- The path to the identities: the shortest path, then Sections 1.5 to 1.7, 3.5, 4.5 to 4.8, 5.2 to 5.6 and 8.2 to 8.5.
- Serre's relations are enough: Sections 1.2 to 1.5, 2.2 to 2.6, 3.2 to 3.4, 3.6, 3.7, 4.2, 4.5, 4.6, 6.2 and 7.6.
- Affine algebras: Sections 1.2 to 1.7, 2.2 to 2.6, 3.2 to 3.6, 4.2 to 4.8 and Chapter 5.
- Number theory: the path to the identities, then Sections 5.7, 6.6, 7.8, 8.6, 8.7, 9.2, 9.5 and 9.6, and Chapter 10.
- Mathematical physics: the path to the identities, then Chapter 6, Section 8.6, and Chapters 9 and 11. On a first reading you can take the formula of Section 7.4 as stated and skip its proof.
- Moonshine: the path to the identities, then Sections 11.2 to 11.5 and Chapter 12. To read Chapter 12 by itself, you need only Sections 1.2, 1.3, 2.2 to 2.4, 3.2 and 3.3.
- A course of one semester: Chapters 1 to 7 without Sections 1.8, 2.8, 4.9, 5.7, 6.8 and 7.8, and then Sections 8.2 to 8.6.
