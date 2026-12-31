---
title: How to use this book
---

Take the group $\mathrm{SL}_2$ of $2 \times 2$ matrices with determinant $1$, and the group $\mathrm{PGL}_2$ of invertible $2 \times 2$ matrices up to a scalar. Over $\mathbb{C}$ the map $\mathrm{SL}_2 \to \mathrm{PGL}_2$ is onto, its kernel is $\{\pm 1\}$, and its differential is an isomorphism of Lie algebras. The two groups have the same roots and the same Weyl group. Over a field of characteristic $2$ the kernel has only one point, since $-1 = 1$, and the map is a bijection on points. It is still not an isomorphism. In characteristic $2$ the identity matrix has trace $0$, so it lies in $\mathfrak{sl}_2$, and the differential of the map sends it to $0$. So a group is more than its set of points, and more than its Lie algebra and its roots. This book finds the data that fix a connected reductive group up to isomorphism: its root datum. For $\mathrm{SL}_2$ the root datum is $(\mathbb{Z}, \{\pm 2\}, \mathbb{Z}, \{\pm 1\})$, and for $\mathrm{PGL}_2$ it is $(\mathbb{Z}, \{\pm 1\}, \mathbb{Z}, \{\pm 2\})$. The milestone of the book is the theorem that over an algebraically closed field each reduced root datum comes from a connected reductive group, and from only one up to isomorphism. @fig:a11-chapter-graph shows the twelve chapters and how they depend on each other.

::: figure fig:a11-chapter-graph {fig=a11-front-chapter-graph width=0.95}
The twelve chapters of this book in five parts, with short titles. Each box names its part, and the boxes of each part share a color. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it.
:::

## Why read it

A linear algebraic group is a group of matrices that polynomial equations define: $\mathrm{GL}_n$, $\mathrm{SL}_n$, the symplectic groups, the orthogonal groups, the groups of upper triangular matrices, and the groups of diagonal matrices. These groups make sense over every field, also over a finite field and over a field of characteristic $p$. Over $\mathbb{F}_q$ their points give most of the finite simple groups. Over $\mathbb{R}$ and over $\mathbb{C}$ they give the classical Lie groups. Over a number field they carry arithmetic.

A9 classifies the semisimple Lie algebras over $\mathbb{C}$ by their root systems. This book does the same for groups, over every algebraically closed field, in every characteristic. The proofs cannot use the exponential map or analysis, so they use geometry: orbits, quotients, complete varieties and fixed points. The answer is finer than the root system. The root datum also sees the centre of the group and its fundamental group, as the example of $\mathrm{SL}_2$ and $\mathrm{PGL}_2$ shows. After the classification, the book finds the simple modules of a reductive group in characteristic $p$, where Weyl's theorem on complete reducibility fails. At the end it leaves the algebraically closed field and counts the forms of a group over any field by Galois cohomology.

When you finish the book, you can:

- write the Hopf algebra of a classical group, and compute its Lie algebra as the kernel of $G(k[\varepsilon]) \to G(k)$;
- tell a smooth group scheme from one that is not, with $\mu_p$ and $\alpha_p$ as the examples;
- find the identity component, the Jordan decomposition and the unipotent elements of a linear algebraic group;
- compute the character group of a diagonalizable group, and the weights of a torus on a representation;
- build the quotient $G/H$, and prove that $G/B$ is projective;
- find the Borel subgroups, the maximal tori and the Weyl group of each classical group;
- compute the root datum of a reductive group, and of its dual;
- write a matrix of $\mathrm{GL}_n$ in its Bruhat cell, and count the cells of $G/B$;
- decide whether two reductive groups are isomorphic from their root data, and list the central isogenies between them;
- build the Chevalley group of a root datum from a Lie algebra with a Chevalley basis;
- name the simple modules of a reductive group by their highest weights, and compute small cases of Steinberg's tensor product theorem;
- classify the forms of a group by Galois cohomology, and write the Langlands dual group of a classical group.

## Who this book is for

The book is for graduate students who have finished three volumes. From A9 Lie Algebras you need root systems with their bases, the Weyl group, the Dynkin diagrams and the Cartan matrices (@sec:dynk-cartan-matrix). You also need the roots of the classical Lie algebras (@sec:rtsp-classical), the weight lattice and the highest weight modules (@sec:hwm-weights), and the Weyl dimension formula (@sec:wchf-dimension). From G7 Algebraic Varieties you need affine and projective varieties, morphisms, dimension (@sec:vdim-cutting), tangent spaces (@sec:tspc-tangent) and the completeness of projective varieties (@sec:mrat-complete). From F14 Monoidal Categories you need affine group schemes as functors and as Hopf algebras (@sec:tnag-group-schemes), and representations as comodules (@sec:tnag-representations). Chapter 1 recalls these facts of F14 and adds the ones that this book needs.

Some tools come from earlier volumes. From A2 Advanced Linear Algebra you need the Jordan-Chevalley decomposition of a matrix (@sec:minp-jordan-chevalley) and the simultaneous triangularization of commuting matrices, in Chapter 3. From A3 Groups you need solvable groups and the derived series (@sec:solv-solvable), and semidirect products, in Chapter 5. From A5 Galois Theory you need finite fields and their Frobenius (@sec:ffld-frobenius), in Chapters 10 and 12, and Hilbert's Theorem 90, in Chapter 12. From A6 Modules you need Nakayama's lemma, semisimple modules and the Skolem-Noether theorem (@sec:csa-skolem-noether). From A7 Commutative Algebra you need the Nullstellensatz (@sec:nlst-weak) and regular local rings, in Chapter 1. From A10 Homological Algebra you need group cohomology in low degrees, crossed homomorphisms and Hilbert's Theorem 90 in the form of Noether (@sec:grco-galois), in Chapter 12.

The closure of this book holds A1 to A10, F1, F3, F6, F14, G1, G7, N1, N3 and the school volumes S1 to S21, S23 and S24. Schemes that are not affine, Lie groups and manifolds are not assumed. No proof uses an exponential map. Take the test @sec:a11-are-you-ready first. It takes about an hour. Each answer names the section of an earlier volume that teaches the skill.

## How a chapter goes

Each chapter has the same parts.

1. An opening section with a question and a small computation on one of the examples of the stock below.
2. Goals and prerequisites.
3. The sections, at most nine. Each section gives definitions, theorems with full proofs, and worked examples.
4. "Check yourself" at the end of each section: three short questions, with answers at the end of the chapter.
5. Notes: the history of the ideas, where they go, and other books.
6. A summary, with a table of the symbols of the chapter.
7. Sixteen exercises on a ladder of four steps. One star (★) is a direct use of a section, and four stars (★★★★) are harder problems, each from a source that the solution names. One exercise asks you to compute with the program of the chapter, and one asks you to write a proof in Lean. Every exercise has a solution.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read the proof of a general theorem, check it on $\mathrm{SL}_2$ or on the smallest example of the stock. After the proof, close the book and write the proof again in your own words.

The book keeps these rules.

- Each new idea starts with the smallest example. Each chapter computes for $\mathrm{SL}_2$ before it states a general theorem.
- A number that a sentence claims is in a table, and a program of `examples/A11` computes the table.
- Before each long proof the text gives its plan in four lines, and the proof follows the plan.
- A theorem that the book states and does not prove is marked "stated", with its source. The text says at this place that it is not proved here.
- The word "open" always has a date. A problem is open on that date in the sources that the text names. The text does not call a problem open without such a date.

Two results with a full proof rest on a stated theorem, and the text says so where they use it. The first is the milestone. Chapter 7 proves most of the structure of a reductive group of semisimple rank $1$, and it states the last part: the derived group of such a group is $\mathrm{SL}_2$ or $\mathrm{PGL}_2$. It proves this part for each group of the stock by a computation with matrices. The isomorphism theorem of Chapter 9 uses this part, and so it rests on it. The second is Steinberg's tensor product theorem in Chapter 11, which rests on a theorem of Curtis. Chapter 11 proves the case of $\mathrm{SL}_2$ without it.

The other stated theorems are remarks, and no proof uses them. They are the openness of the quotient map $G \to G/H$, Kempf's vanishing theorem, the linkage principle, and the isogeny theorem in characteristic $p$ with its special isogenies. They are also the product formula for the Poincaré polynomial of a Weyl group, and the theorems of Steinberg and of Kneser on Galois cohomology. The last two are the uniqueness of split forms over a field that is not perfect, and the classification of pseudo-reductive groups. The book proves the orders of the finite Chevalley groups as sums over the Weyl group, and the formula for the Poincaré polynomial only turns these sums into products.

## The stock of examples

The same examples run through the book.

- The groups of dimension $1$: the additive group $\mathbb{G}_a$ and the multiplicative group $\mathbb{G}_m$. In characteristic $p$ they have the subgroups $\alpha_p$ and $\mu_p$, which have only one point but are not trivial.
- $\mathrm{GL}_2$, $\mathrm{SL}_2$ and $\mathrm{PGL}_2$, the three groups of type $A_1$.
- The upper triangular group $B_n$ and its subgroup $U_n$ of upper unitriangular matrices in $\mathrm{GL}_n$, with the diagonal group $D_n$.
- $\mathrm{GL}_3$ and $\mathrm{SL}_3$, of type $A_2$.
- $\mathrm{Sp}_4$ and $\mathrm{SO}_5$, of types $C_2$ and $B_2$, whose root data are dual to each other.
- The group of type $G_2$, which Chapter 10 builds.

You can check some numbers now. The Cartan matrix of $A_2$ has determinant $3$, that of $B_2$ has determinant $2$, and that of $G_2$ has determinant $1$. For a simply connected group these are the orders of $X/\mathbb{Z}\Phi$, which Chapter 7 computes. The Weyl group of $B_2$ has one element of length $0$, two each of lengths $1$, $2$ and $3$, and one of length $4$. The finite groups have the orders $|\mathrm{SL}_2(\mathbb{F}_q)| = q(q^2 - 1)$ and $|\mathrm{Sp}_4(\mathbb{F}_q)| = q^4(q^2 - 1)(q^4 - 1)$, which Chapter 10 finds from the Bruhat decomposition.

## Notation

In Chapter 1, $k$ is any field. From Chapter 2 to Chapter 11, $k$ is algebraically closed. In Chapter 12, $k$ is any field again, $k^s$ is a separable closure and $\Gamma = \operatorname{Gal}(k^s/k)$. The letter $p$ is the characteristic exponent of $k$: the characteristic if it is positive, and $1$ if the characteristic is $0$.

From Chapter 2 on, "algebraic group" means linear algebraic group. A variety is a variety of G7: a quasi-projective variety over $k$, which we identify with its set of points. "Affine group scheme" has the meaning of F14, and the book never writes "group scheme" for a linear algebraic group. $\mathcal{O}(G)$ is the Hopf algebra of an affine group scheme $G$, and $k[X]$ is the coordinate ring of an affine variety $X$. For a linear algebraic group they are the same, $\mathcal{O}(G) = k[G]$. $\Delta$, $\varepsilon$ and $S$ are the comultiplication, the counit and the antipode. A representation of $G$ is a finite-dimensional vector space with a homomorphism $G \to \mathrm{GL}(V)$ of algebraic groups.

$G^\circ$ is the identity component, $Z(G)$ the centre, and $(G, G)$ the derived group. $\mathfrak{g} = \operatorname{Lie}(G)$ is the Lie algebra, $d\varphi$ the differential of a morphism $\varphi$ at the identity, and $\operatorname{Ad}$ the adjoint representation. $g = g_s g_u$ is the Jordan decomposition of an element. $F$ is the Frobenius morphism and $G_{(r)}$ the kernel of its $r$-th power. $R(G)$ is the radical and $R_u(G)$ the unipotent radical.

$T$ is a maximal torus and $B \supseteq T$ a Borel subgroup, with $B = T \ltimes U$. $X(T)$ is the group of characters and $Y(T)$ the group of cocharacters. Milne and Springer write $X^*(T)$ and $X_*(T)$. The book writes $X(T)$ additively: the sum $\chi + \chi'$ of two characters is the product $t \mapsto \chi(t)\chi'(t)$. A sentence that moves between the two notations says so. The pairing $\langle \chi, \lambda \rangle$ of $X(T)$ with $Y(T)$ is the integer $n$ with $\chi(\lambda(t)) = t^n$.

$\Phi$ is the set of roots, $\Phi^+$ the positive roots, $\Delta$ the simple roots, and $\Phi^\vee$ the coroots. From Chapter 7 on, $\Delta$ never means a comultiplication. A root datum is $\Psi = (X, \Phi, Y, \Phi^\vee)$, with $\langle \alpha, \alpha^\vee \rangle = 2$ and the reflection $s_\alpha(x) = x - \langle x, \alpha^\vee \rangle \alpha$. The positive roots are the roots of $T$ on $\operatorname{Lie}(B)$. For $\mathrm{GL}_n$ with $B = B_n$, the root $e_i - e_j$ is positive when $i < j$. $W = N_G(T)/T$ is the Weyl group, $\ell(w)$ the length, $w_0$ the longest element and $\rho$ half the sum of the positive roots, as in A9. $U_\alpha$ is the root subgroup of $\alpha$, and $\Omega = U^- T U$ the big cell.

$H^0(\lambda)$ is the module induced from $\lambda$, $V(\lambda)$ the Weyl module and $L(\lambda)$ the simple module of highest weight $\lambda$. Here $H^0(\lambda)$ is the space of $f \in k[G]$ with $f(gb) = \lambda(b)^{-1} f(g)$ for $b \in B^-$, the opposite Borel subgroup, as in the book of Jantzen. With this choice $H^0(\lambda) \ne 0$ exactly when $\lambda$ is dominant, and then $\lambda$ is its highest weight. Other books use other signs, and each citation says which one its source has. $\mathrm{St}$ is the Steinberg module. $\hat G$ is the Langlands dual group and ${}^L G$ the $L$-group. A reference such as "A9, Theorem 9.4" points to a result of A9.

## The five parts

Part I, Chapters 1 to 4, is about group schemes and algebraic groups. Chapter 1 treats affine group schemes and their Hopf algebras, with the Frobenius kernels and the theorem of Cartier: in characteristic $0$ every affine group scheme of finite type is smooth. Chapter 2 defines linear algebraic groups, and proves that the identity component has finite index and that each orbit is open in its closure. It builds the Lie algebra and the adjoint representation. Chapter 3 proves the Jordan decomposition $g = g_s g_u$ in every algebraic group, and studies unipotent groups. Chapter 4 treats diagonalizable groups and tori through their characters, and proves the rigidity of tori.

Part II, Chapters 5 and 6, is about solvable groups and Borel subgroups. Chapter 5 builds the quotient $G/H$ by the theorem of Chevalley. It proves the theorem of Lie and Kolchin, the structure of connected solvable groups, and Borel's fixed point theorem. Chapter 6 proves that the Borel subgroups are conjugate, that $G$ is the union of its Borel subgroups, and that a Borel subgroup is its own normalizer. It defines the radical and the reductive groups.

Part III, Chapters 7 and 8, is about the structure of reductive groups. Chapter 7 studies the groups of semisimple rank $1$, builds the root datum of a reductive group, and finds its root subgroups and their commutators. Chapter 8 proves the Bruhat decomposition $G = \bigsqcup_{w \in W} BwB$, the axioms of Tits, the big cell and the parabolic subgroups.

Part IV, Chapters 9 and 10, is the classification. Chapter 9 proves the isomorphism theorem: two connected reductive groups with isomorphic root data are isomorphic. The proof goes through pinnings, the groups of semisimple rank $2$ and Steinberg's presentation. Chapter 10 builds a Lie algebra with a Chevalley basis for each root system, a $\mathbb{Z}$-form of its enveloping algebra, and from them the Chevalley groups. It proves the existence theorem: each reduced root datum comes from a connected reductive group. With Chapter 9 this is the milestone. Chapter 10 also counts the points of the finite Chevalley groups.

Part V, Chapters 11 and 12, is about representations and arithmetic. Chapter 11 names the simple modules of a reductive group by their highest weights. It builds the Weyl modules, proves complete reducibility in characteristic $0$, and treats Steinberg's tensor product theorem and the Steinberg module in characteristic $p$. Chapter 12 treats Galois descent and the forms of a group, the tori over a field, the split and the quasi-split groups, Lang's theorem over a finite field, and the Langlands dual group.

## Programs and Lean

Each chapter has a package in the language Go, in the folder `examples/A11` of the source of the book, with tests that check it. The package of Chapter 1 is `examples/A11/hopf`. It works with Hopf algebras given by generators and relations over $\mathbb{Q}$ and over $\mathbb{F}_p$. It checks the axioms on the generators, and it computes the dimension of the Lie algebra and of the Frobenius kernels. Later packages compute root data, Bruhat cells, structure constants, Chevalley groups over small finite fields and characters of modules. The packages compute with exact integers and fractions. A program finds a wrong case and does not prove a claim, so the text proves each claim and uses the program as a check.

Lean is a computer program that checks every step of a proof, and F1 teaches how to read it. The library of the series plans a module for each chapter of this book. In the version that we use, Mathlib has Hopf algebras, the affine group scheme of a commutative Hopf algebra, and the matrix groups $\mathrm{GL}_n$, $\mathrm{SL}_n$ and $\mathrm{Sp}_{2n}$. It also has root pairings and root data, and a construction of a Lie algebra from a root system. It has no linear algebraic group as a variety, no Borel subgroup, no quotient of an algebraic group, no Bruhat decomposition of a reductive group and no Chevalley group.

## Reading paths

You can read the book in order. The paths below are shorter. The program of @fig:a11-chapter-graph checks that each path holds every section that its sections use. Each path also holds the opening section of each chapter that it enters, which proves nothing that a later section uses.

- The shortest path to the milestone: Sections 1.2 to 1.7, 2.2 to 2.7 and 3.2 to 3.5. Then Sections 4.2 to 4.7, 5.2 to 5.7 and 6.2 to 6.6. Then Sections 7.2 to 7.6, 8.2 to 8.4, 9.2 to 9.6 and 10.2 to 10.6. This path proves the isomorphism theorem and the existence theorem over an algebraically closed field.
- Other fields: the shortest path, then Sections 12.2, 12.3 and 12.6. This path builds a split group for each reduced root datum over any field. It proves that over a perfect field the root datum fixes the split group, and it finds the quasi-split forms of a split group.
- Representations: the shortest path, then Sections 2.8 and 11.2 to 11.7.
- Arithmetic: the path for other fields, then Sections 9.7, 12.4, 12.5, 12.7 and 12.8.
- A course of one semester: the shortest path through Chapters 1 to 8. Chapter 1 can be reading for the students, with its theorems taken as given in class.
