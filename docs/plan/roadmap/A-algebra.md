# Shelf A: Algebra

Shelf A holds linear algebra, groups, rings, fields, modules, Lie algebras, representations, homological algebra, K-theory, lattices and universal algebra. It is ordered by level. The undergraduate volumes (A1 to A9) are the algebra that every mathematician uses: linear algebra in year 1, groups and rings in year 2, Galois theory, modules and the representations of finite groups in year 3, commutative algebra and Lie algebras in year 4. The graduate volumes (A10, A11, A13 to A21) are the core of each branch: homological algebra, algebraic groups, K-theory, lattices and universal algebra, finite groups, Cohen-Macaulay rings, matrix analysis, noncommutative rings, quivers, Kac-Moody algebras and the representations of p-adic groups. The research volumes (A12, A22 to A33) are research fields as they stand in 2026, from geometric representation theory and cluster algebras to the dichotomy theorem for constraint satisfaction and the trace methods of algebraic K-theory. Galois theory (A5) is the home of field theory for shelf T; the arithmetic of fields is on shelf T. Tensor categories are on shelf F, motives on shelf X.

## Summary

| Code | Title | Level | Year | Prerequisites | Pages |
| --- | --- | --- | --- | --- | --- |
| A1 | Linear Algebra | undergraduate | 1 | S24 | 560 |
| A2 | Advanced Linear Algebra | undergraduate | 1 | A1, N1 | 450 |
| A3 | Groups | undergraduate | 2 | F1, A1 | 400 |
| A4 | Rings | undergraduate | 2 | A2, A3 | 400 |
| A5 | Galois Theory | undergraduate | 3 | A4 | 400 |
| A6 | Modules | undergraduate | 3 | A2, A4 | 400 |
| A7 | Commutative Algebra | undergraduate | 4 | A5, A6 | 450 |
| A8 | Representations of Finite Groups | undergraduate | 3 | A6 | 350 |
| A9 | Lie Algebras | undergraduate | 4 | A6 | 450 |
| A10 | Homological Algebra | graduate | | A6, F6 | 450 |
| A11 | Algebraic Groups | graduate | | A9, A10, G7, F14 | 450 |
| A12 | Geometric Representation Theory | research | | A11, G14 | 450 |
| A13 | Algebraic K-Theory | graduate | | A7, G10 | 450 |
| A14 | Lattices and Universal Algebra | graduate | | A4, F2, G1 | 400 |
| A15 | Finite Group Theory | graduate | | A8 | 503 |
| A16 | Cohen-Macaulay Rings | graduate | | A7, A10 | 400 |
| A17 | Matrix Analysis | graduate | | A2, N3 | 400 |
| A18 | Noncommutative Rings | graduate | | A6 | 400 |
| A19 | Quiver Representations | graduate | | A9, A10 | 400 |
| A20 | Kac-Moody Algebras | graduate | | A9 | 400 |
| A21 | Representations of p-adic Groups | graduate | | A11, T5 | 450 |
| A22 | Constraint Satisfaction | research | | A14, D14 | 400 |
| A23 | Orderable Groups | research | | G18, N10 | 300 |
| A24 | Asymptotic Group Theory | research | | A15, D8 | 400 |
| A25 | Hyperbolic and Cubulated Groups | research | | G17 | 450 |
| A26 | Representations of Finite Groups of Lie Type | research | | A11, A15, G19 | 450 |
| A27 | The Homological Conjectures | research | | A16, T14 | 400 |
| A28 | Tensor Rank | research | | A9, G7, D14 | 350 |
| A29 | Noncommutative Projective Geometry | research | | A18, G14 | 400 |
| A30 | Cluster Algebras | research | | A19, G7 | 400 |
| A31 | Quantum Groups | research | | A11, A20 | 450 |
| A32 | Derived Categories | research | | G14 | 400 |
| A33 | Trace Methods | research | | A13, X1 | 400 |

Totals: 33 volumes, 13,813 pages; by level: undergraduate 9 volumes, 3,860 pages (year 1: 2 volumes, 1,010 pages; year 2: 2 volumes, 800 pages; year 3: 3 volumes, 1,150 pages; year 4: 2 volumes, 900 pages); graduate 11 volumes, 4,703 pages; research 13 volumes, 5,250 pages.

## Undergraduate

### A1 Linear Algebra

```yaml
code: A1
title: Linear Algebra
slug: linear-algebra
level: undergraduate
year: 1
prereqs: [S24]
pages: 560
msc: [15A]
status: released
```

**Why read it.** Linear algebra is the language of every later shelf: of differential equations, statistics, machine learning, quantum mechanics and geometry. After this volume you solve any system of linear equations, compute eigenvalues, fit data by least squares, and compress an image or a data set with the singular value decomposition.

**Milestone.** The spectral theorem for real symmetric matrices, and the singular value decomposition of every real matrix, with principal component analysis as its first use.

**Chapters.** See 04_pilot_linear_algebra.md.

**Sources.** Strang, Introduction to Linear Algebra (2016); Boyd and Vandenberghe, Introduction to Applied Linear Algebra (2018); Axler, Linear Algebra Done Right (2024).

**Mathlib.** `Mathlib/LinearAlgebra/Matrix` (`Determinant`, `Rank.lean`, `PosDef.lean`), `Mathlib/LinearAlgebra/Eigenspace`, `Mathlib/Analysis/InnerProductSpace` (`GramSchmidtOrtho.lean`, `Spectrum.lean`), `Mathlib/Analysis/Matrix`.

### A2 Advanced Linear Algebra

```yaml
code: A2
title: Advanced Linear Algebra
slug: advanced-linear-algebra
level: undergraduate
year: 1
prereqs: [A1, N1]
pages: 450
msc: [15A]
status: released
```

**Why read it.** A1 works with matrices of real numbers. This volume works with any vector space over any field and asks what form a linear map takes in a good basis. You learn the canonical forms, the forms that measure length and angle, and the inequalities that control eigenvalues in numerical work.

**Milestone.** The Jordan normal form of a linear operator over an algebraically closed field, derived from the structure of finitely generated modules over F[x].

**Chapters.** See 04_pilot_linear_algebra.md.

**Sources.** Axler, Linear Algebra Done Right (2024); Halmos, Finite-Dimensional Vector Spaces (1958); Horn and Johnson, Matrix Analysis (2013).

**Mathlib.** `Mathlib/LinearAlgebra/Dual`, `Mathlib/LinearAlgebra/JordanChevalley.lean`, `Mathlib/LinearAlgebra/QuadraticForm`, `Mathlib/LinearAlgebra/TensorProduct`, `Mathlib/LinearAlgebra/ExteriorAlgebra`, `Mathlib/Algebra/Module/PID.lean`, `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`.

### A3 Groups

```yaml
code: A3
title: Groups
slug: groups
level: undergraduate
year: 2
prereqs: [F1, A1]
pages: 400
msc: [20A, 20D, 20E, 20F, 20K]
status: released
```

**Why read it.** A group measures symmetry: of a square, of a crystal, of an equation, of a puzzle. This volume teaches you to take a finite group apart into pieces you can name, and to decide which groups of a given order exist. Every later algebra volume starts here.

**Milestone.** The Sylow theorems, and their use to classify all groups of order at most 15.

**Chapters.** 1 Symmetries and the axioms of a group; 2 Subgroups, cosets and Lagrange's theorem; 3 Homomorphisms, normal subgroups and quotients; 4 Group actions, orbits and the class equation; 5 The Sylow theorems; 6 Symmetric and alternating groups, and the simplicity of $A_n$; 7 Direct and semidirect products; 8 Finitely generated abelian groups; 9 Composition series and the Jordan-Hölder theorem; 10 Solvable and nilpotent groups; 11 Free groups and presentations; 12 The groups of order at most 15.

**Sources.** Armstrong, Groups and Symmetry (1988); Dummit and Foote, Abstract Algebra (2004); Rotman, An Introduction to the Theory of Groups (1995).

**Mathlib.** `Mathlib/GroupTheory` (`Coset`, `QuotientGroup`, `GroupAction`, `Sylow.lean`, `Perm`, `SpecificGroups`, `Solvable.lean`, `Nilpotent`, `FreeGroup`, `PresentedGroup.lean`), `Mathlib/Algebra/Group`.

### A4 Rings

```yaml
code: A4
title: Rings
slug: rings
level: undergraduate
year: 2
prereqs: [A2, A3]
pages: 400
msc: [13A, 13C, 13F]
status: released
```

**Why read it.** The integers and the polynomials share one theory: ideals, factorization and quotients. This volume makes it precise and shows where it breaks, as in $\mathbb{Z}[\sqrt{-5}]$, where $6 = 2 \cdot 3 = (1+\sqrt{-5})(1-\sqrt{-5})$. Its last result, the structure theorem over a principal ideal domain, explains at once finite abelian groups and the canonical forms of A2.

**Milestone.** The structure theorem for finitely generated modules over a principal ideal domain, with the classification of finitely generated abelian groups and the canonical forms of A2 as corollaries.

**Chapters.** 1 Rings, ideals and homomorphisms; 2 Quotient rings and the isomorphism theorems; 3 Integral domains and fields of fractions; 4 Euclidean domains, principal ideal domains and unique factorization domains; 5 Polynomial rings and Gauss's lemma; 6 Irreducibility tests for polynomials; 7 The Chinese remainder theorem for rings; 8 Modules and their homomorphisms; 9 Modules over a principal ideal domain and the Smith normal form; 10 The canonical forms of A2 recovered; 11 Noetherian rings and Hilbert's basis theorem.

**Sources.** Dummit and Foote, Abstract Algebra (2004); Artin, Algebra (2011); Aluffi, Algebra: Chapter 0 (2009).

**Mathlib.** `Mathlib/RingTheory` (`Ideal`, `UniqueFactorizationDomain`, `PrincipalIdealDomain.lean`, `Polynomial/GaussLemma.lean`, `Noetherian`), `Mathlib/Algebra/Module/PID.lean`, `Mathlib/Data/ZMod`.

### A5 Galois Theory

```yaml
code: A5
title: Galois Theory
slug: galois-theory
level: undergraduate
year: 3
prereqs: [A4]
pages: 400
msc: [12F, 12E]
status: released
```

**Why read it.** Why is there a formula for the roots of a quartic but none for the quintic? Why can no ruler and compass trisect an angle? Galois theory answers both by turning a question about a field into a question about a finite group. It is the door to algebraic number theory and to the Galois representations of shelf T.

**Milestone.** The fundamental theorem of Galois theory, and Galois's criterion: a polynomial over $\mathbb{Q}$ is solvable by radicals if and only if its Galois group is solvable.

**Chapters.** 1 Field extensions and degree; 2 Algebraic extensions and splitting fields; 3 Constructions with ruler and compass; 4 Separability and normality; 5 Finite fields; 6 The fundamental theorem of Galois theory; 7 Cyclotomic extensions; 8 Kummer extensions and solvability by radicals; 9 The quintic and Abel-Ruffini; 10 Computing Galois groups; 11 Algebraic closure and transcendence bases; 12 Infinite Galois theory and profinite groups.

**Sources.** Stewart, Galois Theory (2015); Cox, Galois Theory (2012); Artin, Galois Theory (1944).

**Mathlib.** `Mathlib/FieldTheory` (`Galois`, `SplittingField`, `Separable.lean`, `Normal`, `Finite`, `KummerExtension.lean`, `AbelRuffini.lean`, `PrimitiveElement.lean`, `IsAlgClosed`, `KrullTopology.lean`), `Mathlib/RingTheory/Polynomial/Cyclotomic`.

### A6 Modules

```yaml
code: A6
title: Modules
slug: modules
level: undergraduate
year: 3
prereqs: [A2, A4]
pages: 400
msc: [16D, 16K, 16N, 15A]
status: released
```

**Why read it.** A module is a vector space over a ring. This volume gives you the constructions that all of later algebra uses: tensor products, Hom, exact sequences, projective and flat modules. It ends with the classification of semisimple rings, which is the algebra behind the representations of finite groups.

**Milestone.** The Artin-Wedderburn theorem: a semisimple ring is a finite product of matrix rings over division rings.

**Chapters.** 1 Exact sequences and the snake lemma; 2 Tensor products of modules; 3 Hom and the tensor-Hom adjunction; 4 Projective, injective and flat modules; 5 Tensor, symmetric and exterior algebras; 6 Simple and semisimple modules; 7 The Jordan-Hölder and Krull-Schmidt theorems; 8 Artinian rings and the Artin-Wedderburn theorem; 9 The Jacobson radical and Nakayama's lemma; 10 Central simple algebras and the Brauer group; 11 Morita equivalence.

**Sources.** Lam, Lectures on Modules and Rings (1999); Anderson and Fuller, Rings and Categories of Modules (1992); Lam, A First Course in Noncommutative Rings (2001).

**Mathlib.** `Mathlib/Algebra/Module` (`Projective.lean`, `Injective.lean`), `Mathlib/LinearAlgebra/TensorProduct`, `Mathlib/RingTheory/Flat`, `Mathlib/RingTheory/SimpleModule` (`WedderburnArtin.lean`), `Mathlib/RingTheory/Artinian`, `Mathlib/RingTheory/Jacobson`, `Mathlib/Algebra/BrauerGroup`, `Mathlib/Algebra/Azumaya`, `Mathlib/RingTheory/Morita`.

### A7 Commutative Algebra

```yaml
code: A7
title: Commutative Algebra
slug: commutative-algebra
level: undergraduate
year: 4
prereqs: [A5, A6]
pages: 450
msc: [13A, 13B, 13C, 13E, 13H, 13P]
status: released
```

**Why read it.** Commutative algebra is the algebra of algebraic geometry and of algebraic number theory. Here you learn what the dimension of a ring is, why a system of polynomial equations without common zero generates the unit ideal, and how to compute with ideals by Gröbner bases.

**Milestone.** The dimension theorem for a Noetherian local ring: its Krull dimension, the degree of its Hilbert-Samuel polynomial and the least number of generators of an ideal of definition are equal.

**Chapters.** 1 Prime ideals and the spectrum; 2 Localization; 3 Noetherian and Artinian rings; 4 Primary decomposition; 5 Integral extensions, going up and going down; 6 Hilbert's Nullstellensatz; 7 Krull's principal ideal theorem; 8 Completion and the Artin-Rees lemma; 9 Hilbert-Samuel functions and the dimension theorem; 10 Valuation rings, discrete valuation rings and Dedekind domains; 11 Regular local rings; 12 Flatness; 13 Gröbner bases and Buchberger's algorithm.

**Sources.** Atiyah and Macdonald, Introduction to Commutative Algebra (1969); Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry (1995); Matsumura, Commutative Ring Theory (1986).

**Mathlib.** `Mathlib/RingTheory` (`Localization`, `Noetherian`, `Artinian`, `Ideal`, `IntegralClosure`, `Nullstellensatz.lean`, `KrullDimension`, `AdicCompletion`, `DiscreteValuationRing`, `DedekindDomain`, `Valuation`, `LocalRing`, `Flat`, `MvPolynomial/Groebner.lean`).

### A8 Representations of Finite Groups

```yaml
code: A8
title: Representations of Finite Groups
slug: representations-of-finite-groups
level: undergraduate
year: 3
prereqs: [A6]
pages: 350
msc: [20C]
status: released
```

**Why read it.** A finite group is hard to see. Its linear representations, and their characters, turn it into a table of numbers that you can compute with. With them you prove facts about groups that no direct argument is known to reach, and you meet the combinatorics of Young tableaux.

**Milestone.** Burnside's theorem: a group of order $p^a q^b$, with $p$ and $q$ prime, is solvable.

**Chapters.** 1 Representations and modules over the group algebra; 2 Maschke's theorem; 3 Characters and the orthogonality relations; 4 Character tables; 5 Induction and Frobenius reciprocity; 6 Mackey theory; 7 Algebraic integers and Burnside's $p^a q^b$ theorem; 8 Representations of the symmetric group; 9 Young tableaux and Specht modules; 10 Real and quaternionic representations, and the Frobenius-Schur indicator; 11 A first look at modular representations.

**Sources.** Serre, Linear Representations of Finite Groups (1977); James and Liebeck, Representations and Characters of Groups (2001); Fulton and Harris, Representation Theory (1991).

**Mathlib.** `Mathlib/RepresentationTheory` (`Maschke.lean`, `Character.lean`, `FDRep.lean`, `Induced.lean`, `Rep`), `Mathlib/Combinatorics/Young`.

### A9 Lie Algebras

```yaml
code: A9
title: Lie Algebras
slug: lie-algebras
level: undergraduate
year: 4
prereqs: [A6]
pages: 450
msc: [17B]
status: released
```

**Why read it.** Lie algebras are the linear shadows of continuous symmetry groups. The simple ones over the complex numbers fall into four infinite families and five exceptions, read off from small diagrams. This classification, and the highest weight theory that comes with it, is used in physics, geometry and number theory.

**Milestone.** The classification of finite-dimensional simple Lie algebras over $\mathbb{C}$ by the connected Dynkin diagrams $A_n$, $B_n$, $C_n$, $D_n$, $E_6$, $E_7$, $E_8$, $F_4$, $G_2$.

**Chapters.** 1 Lie algebras and examples; 2 The representations of $\mathfrak{sl}_2$; 3 Nilpotent and solvable algebras, Engel's and Lie's theorems; 4 The Killing form and Cartan's criteria; 5 Semisimple algebras and Weyl's complete reducibility theorem; 6 Cartan subalgebras and the root space decomposition; 7 Root systems; 8 The Weyl group; 9 Dynkin diagrams and the classification; 10 The universal enveloping algebra and the PBW theorem; 11 Highest weight modules; 12 The Weyl character formula.

**Sources.** Humphreys, Introduction to Lie Algebras and Representation Theory (1972); Erdmann and Wildon, Introduction to Lie Algebras (2006); Fulton and Harris, Representation Theory (1991).

**Mathlib.** `Mathlib/Algebra/Lie` (`Sl2.lean`, `Engel.lean`, `LieTheorem.lean`, `Killing.lean`, `CartanCriterion.lean`, `Semisimple`, `CartanSubalgebra.lean`, `Weights`, `UniversalEnveloping.lean`), `Mathlib/LinearAlgebra/RootSystem`.

## Graduate

### A10 Homological Algebra

```yaml
code: A10
title: Homological Algebra
slug: homological-algebra
level: graduate
prereqs: [A6, F6]
pages: 450
msc: [18G, 20J, 13D, 18E]
status: released
```

**Why read it.** Homology measures how far an exact construction fails to stay exact. The same machine computes the cohomology of a group, the obstructions to extending a module, and the invariants of a space. After this volume you can read the homological parts of algebraic geometry, topology and number theory.

**Milestone.** The Grothendieck spectral sequence for a composite of derived functors, with the Lyndon-Hochschild-Serre spectral sequence of a group extension as its main use.

**Chapters.** 1 Chain complexes and homology; 2 Long exact sequences; 3 Projective and injective resolutions; 4 Derived functors; 5 Ext, Tor and extensions; 6 Group cohomology and Galois cohomology; 7 Lie algebra and Hochschild cohomology; 8 Spectral sequences; 9 The spectral sequences of a double complex and of a filtered complex; 10 The Grothendieck spectral sequence; 11 Triangulated categories; 12 Derived categories; 13 Derived functors between derived categories.

**Recent research.** Derived categories now rest on dg and infinity-categorical enhancements; Lunts and Orlov proved the uniqueness of the enhancement for the derived category of a projective variety (2010). Condensed mathematics (Clausen and Scholze) gives an abelian category in which topological groups and rings have a homological algebra; its first test, the Liquid Tensor Experiment, was formalized in Lean in 2022. Derived categories, spectral sequences and group cohomology are being built in Mathlib, so the main theorems of this volume can be checked.

**Sources.** Weibel, An Introduction to Homological Algebra (1994); Gelfand and Manin, Methods of Homological Algebra (2003); Kashiwara and Schapira, Categories and Sheaves (2006).

**Mathlib.** `Mathlib/Algebra/Homology` (`ShortComplex`, `DerivedCategory`, `SpectralSequence`, `LocalCohomology.lean`), `Mathlib/CategoryTheory/Abelian`, `Mathlib/CategoryTheory/Triangulated`, `Mathlib/RepresentationTheory/Homological/GroupCohomology`.

### A11 Algebraic Groups

```yaml
code: A11
title: Algebraic Groups
slug: algebraic-groups
level: graduate
prereqs: [A9, A10, G7, F14]
pages: 450
msc: [20G, 14L]
status: planned
```

**Why read it.** Matrix groups such as $\mathrm{GL}_n$, $\mathrm{SL}_n$ and the orthogonal and symplectic groups are defined by polynomial equations, so they make sense over any field, finite or p-adic. This volume classifies the reductive ones by root data. It is the setting of the Langlands program and of the finite groups of Lie type.

**Milestone.** The isomorphism and existence theorems: split reductive groups over a field correspond one to one to reduced root data.

**Chapters.** 1 Affine group schemes and Hopf algebras; 2 Linear algebraic groups and their Lie algebras; 3 The Jordan decomposition; 4 Tori and diagonalizable groups; 5 Solvable groups and Borel's fixed point theorem; 6 Borel and parabolic subgroups; 7 Reductive groups and root data; 8 The Bruhat decomposition; 9 The classification over an algebraically closed field; 10 Representations of reductive groups and highest weights; 11 Forms over other fields and Galois cohomology; 12 The Langlands dual group.

**Recent research.** The classification of pseudo-reductive groups over imperfect fields (Conrad, Gabber and Prasad, 2010), which completed the structure theory of smooth affine groups; a new approach to Bruhat-Tits theory by Kaletha and Prasad (2023); the essential dimension of algebraic groups, which counts the parameters needed to describe torsors; the representation theory of reductive groups in positive characteristic, where the character formula of simple modules is still open for small primes (see A12 and A26).

**Sources.** Milne, Algebraic Groups (2017); Springer, Linear Algebraic Groups (1998); Borel, Linear Algebraic Groups (1991).

**Mathlib.** Little support: `Mathlib/AlgebraicGeometry/Group`, `Mathlib/RingTheory/HopfAlgebra`, `Mathlib/LinearAlgebra/RootSystem`. The structure theory of reductive groups is not in Mathlib; the main theorems are stated with a written reason.

### A13 Algebraic K-Theory

```yaml
code: A13
title: Algebraic K-Theory
slug: algebraic-k-theory
level: graduate
prereqs: [A7, G10]
pages: 450
msc: [19A, 19B, 19C, 19D]
status: planned
```

**Why read it.** $K_0$ counts projective modules, $K_1$ measures determinants, $K_2$ holds the reciprocity laws. Quillen's higher K-groups join them into one invariant of a ring that sees number theory, topology and geometry at once. This volume takes you from the first definitions to Quillen's computation for finite fields.

**Milestone.** Quillen's computation of the K-theory of a finite field: $K_{2i-1}(\mathbb{F}_q) \cong \mathbb{Z}/(q^i - 1)$ and $K_{2i}(\mathbb{F}_q) = 0$ for $i \geq 1$.

**Chapters.** 1 $K_0$ of a ring and the Grothendieck group; 2 $K_0$ of Dedekind domains and class groups; 3 $K_1$, the Whitehead lemma and $SK_1$; 4 $K_2$, Steinberg symbols and Matsumoto's theorem; 5 Milnor K-theory and the tame symbol; 6 Classifying spaces and the plus construction; 7 Exact categories and Quillen's Q-construction; 8 Resolution, localization and dévissage; 9 Quillen's computation of the K-theory of finite fields; 10 Waldhausen K-theory; 11 The norm residue theorem and the Quillen-Lichtenbaum conjecture, as statements; 12 The K-groups of the integers: what is known.

**Recent research.** The norm residue theorem of Rost and Voevodsky, completed around 2011, which settles the Bloch-Kato and Quillen-Lichtenbaum conjectures (proof on X9); the universal characterization of K-theory among localizing invariants by Blumberg, Gepner and Tabuada (2013); the vanishing of negative K-theory below minus the dimension, Weibel's conjecture (Kerz, Strunk and Tamme, 2018); the comparison of K-theory with topological cyclic homology (A33); the open question of $K_{4n}(\mathbb{Z})$ for large $n$, tied to the Vandiver conjecture.

**Sources.** Weibel, The K-book (2013); Rosenberg, Algebraic K-Theory and Its Applications (1994); Milnor, Introduction to Algebraic K-Theory (1971).

**Mathlib.** Little support: `Mathlib/GroupTheory/MonoidLocalization/GrothendieckGroup.lean` for the Grothendieck group. Higher K-theory is not in Mathlib; the main theorems are stated with a written reason.

### A14 Lattices and Universal Algebra

```yaml
code: A14
title: Lattices and Universal Algebra
slug: lattices-universal-algebra
level: graduate
prereqs: [A4, F2, G1]
pages: 400
msc: [06B, 06D, 06E, 06F, 08A, 08B]
status: writing
```

**Why read it.** Groups, rings, lattices and Boolean algebras are all sets with operations that obey equations. Universal algebra studies them at once: which classes are defined by equations, and what the shape of the congruences of an algebra says about it. The same tools, polymorphisms and clones, decide which constraint problems a computer can solve fast (A22).

**Milestone.** Birkhoff's HSP theorem: a class of algebras is defined by equations if and only if it is closed under homomorphic images, subalgebras and products.

**Chapters.** 1 Lattices, closure and fixed points; 2 Modular and distributive lattices; 3 Boolean algebras and Stone duality; 4 Distributive lattices and Priestley duality; 5 Ordered groups and Hölder's theorem; 6 Algebras, congruences and the isomorphism theorems; 7 Free algebras and Birkhoff's HSP theorem; 8 Mal'cev conditions and congruence permutable varieties; 9 Congruence distributive varieties and Jónsson's lemma; 10 Clones, polymorphisms and Taylor's theorem; 11 The Galois connection between operations and relations; 12 Post's lattice. The plan (docs/plan/99_a14.md, the opening) joins the chapters 2 (Modular and distributive lattices: Dedekind's and Birkhoff's criteria) and 3 (Birkhoff's representation of finite distributive lattices) of the first roadmap into Chapter 2, and divides the chapter 12 of the first roadmap (The Galois connection between clones and relations, and Post's lattice) into Chapters 11 and 12.

**Recent research.** The algebraic approach to constraint satisfaction, in which the polymorphism clone of a structure decides the complexity of its problem, ended in the dichotomy theorem of Bulatov and of Zhuk (2017) (A22); the theory of the shape of congruence lattices by Kearnes and Kiss (2013); Stone and Priestley dualities as a tool for regular languages and for logic in computer science; the formalization of lattice theory in Mathlib, where universal algebra itself has little support.

**Sources.** Davey and Priestley, Introduction to Lattices and Order (2002); Burris and Sankappanavar, A Course in Universal Algebra (1981); Bergman, Universal Algebra: Fundamentals and Selected Topics (2012).

**Mathlib.** `Mathlib/Order` (`Lattice.lean`, `ModularLattice.lean`, `BooleanAlgebra`, `Birkhoff.lean`, `Heyting`), `Mathlib/Topology/Category/Profinite`, `Mathlib/Algebra/Order/Group`, `Mathlib/Algebra/Order/Archimedean`. Clones and varieties of algebras have little support.

### A15 Finite Group Theory

```yaml
code: A15
title: Finite Group Theory
slug: finite-group-theory
level: graduate
prereqs: [A8]
pages: 503
msc: [20D, 20E, 20B]
status: released
```

**Why read it.** A3 classifies the groups of order at most 15. This volume gives you the tools with which group theorists took apart all finite groups: transfer, fusion, Frobenius groups, the generalized Fitting subgroup and the structure of primitive permutation groups. It ends with the classification of the finite simple groups and how it is used.

**Milestone.** The O'Nan-Scott theorem: a finite primitive permutation group is of affine, almost simple, diagonal, product or twisted wreath type.

**Chapters.** 1 Permutation groups, primitivity and multiple transitivity; 2 p-groups; 3 The Schur-Zassenhaus theorem and Hall subgroups of solvable groups; 4 Transfer and Burnside's normal p-complement theorem; 5 Fusion and Alperin's fusion theorem; 6 Frobenius groups and Frobenius's theorem by characters; 7 The Fitting subgroup and the generalized Fitting subgroup; 8 The linear groups $\mathrm{PSL}_n(q)$ and their simplicity; 9 The classical groups as groups of Lie type; 10 The O'Nan-Scott theorem; 11 The classification of the finite simple groups: statement, sporadic groups and uses.

**Recent research.** The Ore conjecture, that every element of a finite non-abelian simple group is a commutator (Liebeck, O'Brien, Shalev and Tiep, 2010); the proof of the McKay conjecture (Cabanes and Späth, 2024) and of Brauer's height zero conjecture (Malle, Navarro, Schaeffer Fry and Tiep, 2024), both by reduction to simple groups (A26); Babai's quasipolynomial algorithm for graph isomorphism (announced 2015), built on permutation group theory; the second-generation proof of the classification by Gorenstein, Lyons and Solomon, still being published.

**Sources.** Isaacs, Finite Group Theory (2008); Kurzweil and Stellmacher, The Theory of Finite Groups (2004); Dixon and Mortimer, Permutation Groups (1996); Wilson, The Finite Simple Groups (2009).

**Mathlib.** `Mathlib/GroupTheory` (`Sylow.lean`, `PGroup.lean`, `Transfer.lean`, `SchurZassenhaus.lean`, `Nilpotent`, `Solvable.lean`, `Perm`, `GroupAction/Primitive.lean`, `SpecificGroups`).

### A16 Cohen-Macaulay Rings

```yaml
code: A16
title: Cohen-Macaulay Rings
slug: cohen-macaulay-rings
level: graduate
prereqs: [A7, A10]
pages: 400
msc: [13D, 13H, 13C]
status: planned
```

**Why read it.** Regular rings are the rings of smooth points. Cohen-Macaulay and Gorenstein rings are the next best: their singularities still obey duality. This volume gives the homological tools that tell these classes apart, and uses them on rings of invariants, determinantal rings and the face rings of simplicial complexes.

**Milestone.** The theorem of Auslander, Buchsbaum and Serre: a Noetherian local ring is regular if and only if it has finite global dimension; hence every localization of a regular local ring is regular.

**Chapters.** 1 Regular sequences and depth; 2 Koszul complexes; 3 Projective dimension and the Auslander-Buchsbaum formula; 4 Regular local rings: Serre's theorem, and the Auslander-Buchsbaum theorem that they are unique factorization domains; 5 Cohen-Macaulay rings and modules; 6 Gorenstein rings and injective resolutions; 7 Canonical modules; 8 Local cohomology; 9 Local duality; 10 Hilbert functions and multiplicity; 11 Stanley-Reisner rings and the upper bound theorem; 12 Rings of invariants and the Hochster-Roberts theorem.

**Recent research.** The direct summand theorem (André, 2018) and the Cohen-Macaulay property of the absolute integral closure in mixed characteristic (Bhatt, 2020), both by perfectoid methods (A27); the total rank conjecture on Betti numbers, proved outside characteristic 2 by Walker (2017); Stillman's conjecture on the projective dimension of ideals with a given number and degree of generators (Ananyan and Hochster, 2020); the Boij-Söderberg theory of Betti tables (Eisenbud and Schreyer, 2009); the g-conjecture for simplicial spheres by Adiprasito, and by Papadakis and Petrotou, through Lefschetz properties of face rings.

**Sources.** Bruns and Herzog, Cohen-Macaulay Rings (1998); Matsumura, Commutative Ring Theory (1986); Iyengar and others, Twenty-Four Hours of Local Cohomology (2007).

**Mathlib.** `Mathlib/RingTheory/Regular` (`RegularSequence.lean`, `ProjectiveDimension.lean`), `Mathlib/RingTheory/Depth`, `Mathlib/Algebra/Homology/LocalCohomology.lean`. Cohen-Macaulay and Gorenstein rings are not in Mathlib.

### A17 Matrix Analysis

```yaml
code: A17
title: Matrix Analysis
slug: matrix-analysis
level: graduate
prereqs: [A2, N3]
pages: 400
msc: [15A, 15B, 47A]
status: writing
```

**Why read it.** If you know the eigenvalues of $A$ and of $B$, what can you say about those of $A + B$? Questions of this kind run through numerical analysis, quantum information, statistics and combinatorics. This volume gives the inequalities, the majorization theory and the interlacing arguments that answer them, up to the solution of Horn's problem and the method behind the Kadison-Singer theorem.

**Milestone.** The solution of Horn's problem: the possible eigenvalues of $A + B$ for Hermitian $A$ and $B$ with given spectra are exactly those that satisfy Horn's inequalities (Klyachko, 1998; Knutson and Tao, 1999).

**Chapters.** 1 Unitary similarity, the Schur form and normal matrices; 2 Variational principles and Weyl's inequalities; 3 Majorization and doubly stochastic matrices; 4 The Schur-Horn theorem and Lidskii's theorem; 5 Unitarily invariant norms; 6 Perturbation of eigenvalues and eigenvectors: Bauer-Fike and Davis-Kahan; 7 Positive semidefinite matrices, Schur products and the Loewner order; 8 Matrix monotone and matrix convex functions; 9 Totally positive matrices; 10 Eigenvalues of a sum of Hermitian matrices; 11 Horn's inequalities and the saturation theorem; 12 Real stable polynomials and interlacing families; 13 The Marcus-Spielman-Srivastava theorem. The plan is docs/plan/107_a17.md.

**Recent research.** Interlacing families and the existence of bipartite Ramanujan graphs of every degree, and the proof of the Kadison-Singer conjecture (Marcus, Spielman and Srivastava, 2015); Huang's proof of the sensitivity conjecture (2019) by Cauchy interlacing; matrix concentration inequalities (Tropp, 2012) and their sharp forms by free probability (Bandeira, Boedihardjo and van Handel, 2023); multivariate trace inequalities for quantum information.

**Sources.** Horn and Johnson, Matrix Analysis (2013); Bhatia, Matrix Analysis (1997); Bhatia, Positive Definite Matrices (2007).

**Mathlib.** `Mathlib/LinearAlgebra/Matrix` (`PosDef.lean`, `Hermitian.lean`), `Mathlib/Analysis/Matrix` (`Spectrum.lean`, `PosDef.lean`, `Order.lean`, `Normed.lean`, `HermitianFunctionalCalculus.lean`), `Mathlib/Analysis/CStarAlgebra`.

### A18 Noncommutative Rings

```yaml
code: A18
title: Noncommutative Rings
slug: noncommutative-rings
level: graduate
prereqs: [A6]
pages: 400
msc: [16P, 16N, 16R, 16S, 16K]
status: writing
```

**Why read it.** Rings of differential operators, group algebras and quantum planes do not commute, and A6 covers only the Artinian ones. This volume treats the Noetherian rings that arise in analysis and physics: how to form fractions, how to measure their growth, and which rings satisfy a polynomial identity.

**Milestone.** Goldie's theorem: the regular elements of a ring give a semisimple ring of left fractions exactly when the ring is semiprime and left Goldie. The right version follows from the opposite ring.

**Chapters.** 1 The Weyl algebra and rings of differential operators; 2 Ore's condition and rings of fractions; 3 Prime and semiprime rings; 4 Goldie's theorem; 5 Primitive rings and Jacobson's density theorem; 6 Division algebras: cyclic algebras and crossed products; 7 Skew polynomial rings and quantum planes; 8 Polynomial identities and Kaplansky's theorem; 9 Central polynomials and Posner's theorem; 10 Gelfand-Kirillov dimension; 11 Bernstein's inequality and holonomic modules; 12 Köthe's problem and Kaplansky's conjectures on group rings. The plan is docs/plan/100_a18.md.

**Recent research.** Gardam's counterexample to Kaplansky's unit conjecture for group rings of torsion-free groups (2021), found with a computer search. The stable equivalence of the Dixmier conjecture on the Weyl algebra and the Jacobian conjecture (Belov-Kanel and Kontsevich; Tsuchimoto). A polynomial map in three variables that Alpöge announced in July 2026 has constant Jacobian determinant and is not injective, so both conjectures fail in dimension n ≥ 3 in characteristic 0; the volume proves this by its own computation. Dimension 2 is open. No graded domain has Gelfand-Kirillov dimension strictly between 2 and 3 (Smoktunowicz 2006). As of 29 December 2026 no refereed answer is known to us for Köthe's problem or for the zero divisor conjecture for torsion-free groups. Two preprints of September and December 2026 claim a negative answer to Köthe's problem, and a preprint of OpenAI of September 2026 claims zero divisors over the field with two elements. The volume gives these as dated claims.

**Sources.** McConnell and Robson, Noncommutative Noetherian Rings (2001); Goodearl and Warfield, An Introduction to Noncommutative Noetherian Rings (2004); Lam, A First Course in Noncommutative Rings (2001).

**Mathlib.** `Mathlib/RingTheory/OreLocalization`, `Mathlib/RingTheory/Jacobson`, `Mathlib/RingTheory/SimpleModule`, `Mathlib/Algebra/Azumaya`. Polynomial identities and Gelfand-Kirillov dimension have little support.

### A19 Quiver Representations

```yaml
code: A19
title: Quiver Representations
slug: quiver-representations
level: graduate
prereqs: [A9, A10]
pages: 400
msc: [16G, 16E]
status: planned
```

**Why read it.** A quiver is a directed graph; a representation puts a vector space at each vertex and a linear map on each arrow. Gabriel found that the quivers with finitely many indecomposable representations are exactly the Dynkin diagrams of A9. This volume gives the theory that grew from that surprise and is now used across algebra and geometry.

**Milestone.** Gabriel's theorem: a connected quiver has finitely many indecomposable representations if and only if its underlying graph is of type A, D or E, and then the dimension vector is a bijection onto the positive roots.

**Chapters.** 1 Quivers, path algebras and representations; 2 Projective and injective representations, and hereditary algebras; 3 Reflection functors; 4 Gabriel's theorem; 5 Euclidean quivers and Kac's theorem; 6 Finite-dimensional algebras as quotients of path algebras; 7 Almost split sequences; 8 The Auslander-Reiten quiver; 9 Tilting modules and the Brenner-Butler theorem; 10 Derived equivalences and Happel's theorem; 11 Tame and wild algebras: Drozd's theorem as a statement; 12 Hall algebras and Ringel's theorem.

**Recent research.** The positivity of Kac polynomials (Hausel, Letellier and Rodriguez-Villegas, 2013); tau-tilting theory (Adachi, Iyama and Reiten, 2014) and the classification of tau-tilting finite algebras; quantum groups from Hall algebras of complexes (Bridgeland, 2013); stability conditions and wall crossing for quiver representations; cluster categories (A30).

**Sources.** Schiffler, Quiver Representations (2014); Assem, Simson and Skowroński, Elements of the Representation Theory of Associative Algebras, volume 1 (2006); Auslander, Reiten and Smalø, Representation Theory of Artin Algebras (1995); Derksen and Weyman, An Introduction to Quiver Representations (2017).

**Mathlib.** `Mathlib/Combinatorics/Quiver`, `Mathlib/LinearAlgebra/RootSystem`. Representations of quivers have little support.

### A20 Kac-Moody Algebras

```yaml
code: A20
title: Kac-Moody Algebras
slug: kac-moody-algebras
level: graduate
prereqs: [A9]
pages: 400
msc: [17B]
status: writing
```

**Why read it.** Drop the finiteness condition from a Cartan matrix and you get infinite-dimensional Lie algebras with the same combinatorics. The affine ones are loop algebras; their characters are modular forms, and their denominator identities are the Macdonald identities, which contain Jacobi's triple product. This volume is the bridge from Lie theory to number theory and to conformal field theory.

**Milestone.** The Weyl-Kac character formula for integrable highest weight modules, with the Macdonald identities as the denominator identities of the affine algebras.

**Chapters.** 1 Generalized Cartan matrices; 2 Kac-Moody algebras by generators and relations; 3 The invariant bilinear form; 4 Real and imaginary roots and the Weyl group; 5 Affine algebras as central extensions of loop algebras; 6 Integrable highest weight modules; 7 The Weyl-Kac character formula; 8 The Macdonald identities and Jacobi's triple product; 9 The Virasoro algebra and the Sugawara construction; 10 Theta functions and the modular invariance of characters; 11 Vertex operator constructions of the basic representation; 12 Borcherds algebras and monstrous moonshine: an overview.

**Recent research.** Umbral moonshine (Cheng, Duncan and Harvey, 2014) and its proof (Duncan, Griffin and Ono, 2015); the categorification of Kac-Moody algebras by Khovanov, Lauda and Rouquier (A31); the Feigin-Frenkel centre of the affine algebra at the critical level, an input to geometric Langlands; Kac-Moody groups over finite fields as lattices in the automorphism groups of buildings.

**Sources.** Kac, Infinite Dimensional Lie Algebras (1990); Carter, Lie Algebras of Finite and Affine Type (2005); Kac and Raina, Bombay Lectures on Highest Weight Representations (1987).

**Mathlib.** Little support: `Mathlib/Algebra/Lie` (`Loop.lean`, `Weights`), `Mathlib/LinearAlgebra/RootSystem`. Kac-Moody algebras are not in Mathlib.

### A21 Representations of p-adic Groups

```yaml
code: A21
title: Representations of p-adic Groups
slug: representations-of-p-adic-groups
level: graduate
prereqs: [A11, T5]
pages: 450
msc: [22E, 20G, 11F]
status: planned
```

**Why read it.** An automorphic form is a product of local pieces, one for each prime, and each piece is a representation of a group such as $\mathrm{GL}_n(\mathbb{Q}_p)$. This volume is the local theory: smooth representations, their construction by induction, and their classification for $\mathrm{GL}_2$. It is the bridge from A11 to the automorphic forms of T11 and the Langlands program of X3.

**Milestone.** The Satake isomorphism: the spherical Hecke algebra of a split reductive group over a p-adic field is isomorphic to the Weyl group invariants in the group algebra of the dual torus; hence unramified representations are parametrized by semisimple classes in the dual group.

**Chapters.** 1 Locally profinite groups and smooth representations; 2 Haar measure and the Hecke algebra; 3 Induction and compact induction; 4 The Jacquet functor and Jacquet's lemma; 5 The principal series of $\mathrm{GL}_2(F)$; 6 Supercuspidal representations by compact induction; 7 The classification for $\mathrm{GL}_2(F)$; 8 The Bruhat-Tits tree and buildings; 9 Iwahori-Hecke algebras and unramified representations; 10 The Satake isomorphism; 11 The Bernstein-Zelevinsky classification for $\mathrm{GL}_n$; 12 The local Langlands correspondence for $\mathrm{GL}_n$: statement.

**Recent research.** A new proof of the local Langlands correspondence for $\mathrm{GL}_n$ (Scholze, 2013); the local Langlands correspondence for $\mathrm{GSp}_4$ (Gan and Takeda, 2011); the construction of regular supercuspidal representations (Kaletha, 2019) and the exhaustion results of Fintzen for tame groups; the geometrization of local Langlands by Fargues and Scholze (2021); Bruhat-Tits theory in the new form of Kaletha and Prasad (2023).

**Sources.** Bushnell and Henniart, The Local Langlands Conjecture for GL(2) (2006); Bump, Automorphic Forms and Representations (1997); Renard, Représentations des groupes réductifs p-adiques (2010).

**Mathlib.** Little support: `Mathlib/NumberTheory/Padics`, `Mathlib/MeasureTheory/Measure/Haar`, `Mathlib/RepresentationTheory`. Smooth representations are not in Mathlib.

## Research

### A12 Geometric Representation Theory

```yaml
code: A12
title: Geometric Representation Theory
slug: geometric-representation-theory
level: research
prereqs: [A11, G14]
pages: 450
msc: [22E, 17B, 20G, 14M]
status: planned
```

**Why read it.** The hardest questions about representations of Lie algebras and algebraic groups, such as the characters of simple modules, are answered by geometry: by sheaves on flag varieties and on the affine Grassmannian. This volume teaches that translation and brings you to the questions open in 2026, above all in positive characteristic.

**Milestone.** The Kazhdan-Lusztig conjecture (Beilinson and Bernstein; Brylinski and Kashiwara, 1981): the multiplicities of simple modules in Verma modules of category O are the values at 1 of Kazhdan-Lusztig polynomials.

**Chapters.** 1 Flag varieties and Schubert cells; 2 The Borel-Weil-Bott theorem; 3 D-modules on smooth varieties; 4 Beilinson-Bernstein localization; 5 Category O and its blocks; 6 Perverse sheaves and the decomposition theorem; 7 Kazhdan-Lusztig polynomials and the Kazhdan-Lusztig conjecture; 8 Soergel bimodules and their Hodge theory; 9 The Springer correspondence; 10 The affine Grassmannian and the geometric Satake equivalence; 11 Modular representations and the p-canonical basis; 12 Toward geometric Langlands.

**Recent research.** The algebraic proof of Kazhdan-Lusztig positivity through the Hodge theory of Soergel bimodules (Elias and Williamson, 2014); Williamson's torsion explosion (2017), which showed that Lusztig's character formula fails for many primes far beyond the Coxeter number; tilting characters and the p-canonical basis (Riche and Williamson); Koszul duality for Kac-Moody groups (Achar, Makisumi, Riche and Williamson, 2019); the localization theorems in positive characteristic of Bezrukavnikov, Mirković and Rumynin; Coulomb branches of three-dimensional gauge theories (Braverman, Finkelberg and Nakajima); the proof of the geometric Langlands conjecture by Gaitsgory, Raskin and others (2024), treated on X4; relative Langlands duality (Ben-Zvi, Sakellaridis and Venkatesh).

**Sources.** Hotta, Takeuchi and Tanisaki, D-Modules, Perverse Sheaves, and Representation Theory (2008); Chriss and Ginzburg, Representation Theory and Complex Geometry (1997); Achar, Perverse Sheaves and Applications to Representation Theory (2021); Elias, Makisumi, Thiel and Williamson, Introduction to Soergel Bimodules (2020).

**Mathlib.** Little support: `Mathlib/Algebra/Lie`, `Mathlib/LinearAlgebra/RootSystem`, `Mathlib/CategoryTheory/Triangulated`. D-modules and perverse sheaves are not in Mathlib.

### A22 Constraint Satisfaction

```yaml
code: A22
title: Constraint Satisfaction
slug: constraint-satisfaction
level: research
prereqs: [A14, D14]
pages: 400
msc: [08A, 08B, 06B, 68Q]
status: planned
```

**Why read it.** Graph colouring, 2-SAT, linear equations mod 2 and Sudoku are all constraint satisfaction problems. Feder and Vardi conjectured in 1993 that each such problem over a finite template is either solvable in polynomial time or NP-complete. The proof came from universal algebra: the operations that preserve the constraints decide the answer. This volume tells that story and the open problems it left.

**Milestone.** The dichotomy theorem (Bulatov; Zhuk, 2017): for a finite relational structure, the constraint satisfaction problem is in P if the structure has a Taylor polymorphism, and NP-complete otherwise.

**Chapters.** 1 Constraint problems as homomorphisms of relational structures; 2 Schaefer's theorem for Boolean templates; 3 The Hell-Nešetřil theorem for graphs; 4 Polymorphisms and the Galois connection Pol-Inv; 5 Primitive positive interpretations and the algebraic reduction; 6 Taylor, Siggers and cyclic terms; 7 Local consistency and bounded width; 8 Few subpowers and the Mal'cev algorithm; 9 Absorption theory; 10 The proof of the dichotomy theorem; 11 Promise constraint satisfaction; 12 Valued and infinite-domain constraint problems.

**Recent research.** The Siggers term (2010) and cyclic terms (Barto and Kozik, 2012); the characterization of bounded width (Barto and Kozik, 2014); the dichotomy theorem, proved on independent lines by Bulatov and by Zhuk (2017); the complexity classification of finite-valued constraint problems (Thapper and Živný, 2016) and of general-valued ones (Kolmogorov, Krokhin and Rolínek, 2017); the algebraic theory of promise problems (Barto, Bulín, Krokhin and Opršal, 2021) and its topological methods; Schaefer-type theorems for infinite templates (Bodirsky and Pinsker, 2015). As of December 2026 no refereed proof settles the complexity of approximate graph colouring. A preprint of OpenAI of September 2026 claims that it is NP-hard to colour a 3-colourable graph with any fixed number of colours.

**Sources.** Krokhin and Živný (editors), The Constraint Satisfaction Problem: Complexity and Approximability (2017), with the survey by Barto, Krokhin and Willard; Bodirsky, Complexity of Infinite-Domain Constraint Satisfaction (2021); Bergman, Universal Algebra (2012).

**Mathlib.** Little support: `Mathlib/Order`, `Mathlib/Combinatorics/SimpleGraph` for graph homomorphisms. Clones and polymorphisms are not in Mathlib.

### A23 Orderable Groups

```yaml
code: A23
title: Orderable Groups
slug: orderable-groups
level: research
prereqs: [G18, N10]
pages: 300
msc: [06F, 20F, 57K, 37E]
status: planned
```

**Why read it.** A group is left-orderable when it acts faithfully by order-preserving maps on the real line. That one property links algebra (zero divisors in group rings), dynamics (actions on the line and the circle) and topology (foliations of 3-manifolds). This short volume takes you to the L-space conjecture, a live meeting point of these fields.

**Milestone.** Linnell's theorem (2011): the space of left orders of a group is either finite or uncountable.

**Chapters.** 1 Left orders, bi-orders and positive cones; 2 Examples: free groups, braid groups and surface groups; 3 Dynamical realization: actions on the line; 4 Conradian orders and locally indicable groups; 5 The space of left orders; 6 Isolated orders and Linnell's theorem; 7 Orders and group rings: the zero divisor and unit conjectures; 8 Actions on the circle and rotation numbers; 9 Orderability of 3-manifold groups; 10 The L-space conjecture; 11 Lattices in higher rank and the failure of orderability.

**Recent research.** Linnell's theorem on the space of orders (2011); the L-space conjecture of Boyer, Gordon and Watson (2013), which ties left-orderability, taut foliations and Heegaard Floer homology, and its proof for graph manifolds by Hanselman, Rasmussen, Rasmussen and Watson; Gardam's counterexample to the unit conjecture (2021) in a torsion-free group that is not left-orderable; the proof by Deroin and Hurtado that lattices in higher-rank simple Lie groups are not left-orderable; the dynamical approach to orders of Navas and Rivas.

**Sources.** Clay and Rolfsen, Ordered Groups and Topology (2016); Deroin, Navas and Rivas, Groups, Orders, and Dynamics (2014); Dehornoy, Dynnikov, Rolfsen and Wiest, Ordering Braids (2008).

**Mathlib.** Little support: `Mathlib/Algebra/Order/Group` for bi-ordered groups. Left orders and their spaces are not in Mathlib.

### A24 Asymptotic Group Theory

```yaml
code: A24
title: Asymptotic Group Theory
slug: asymptotic-group-theory
level: research
prereqs: [A15, D8]
pages: 400
msc: [20P, 20D, 20F]
status: planned
```

**Why read it.** Pick two random elements of a large finite simple group: they almost always generate it. Multiply a set by itself a few times: it grows fast unless it is close to a subgroup. This volume studies large groups by probability, counting and additive combinatorics, and ends with the expansion of Cayley graphs.

**Milestone.** The structure theorem for approximate groups (Breuillard, Green and Tao, 2012): every finite $K$-approximate group is covered by $O_K(1)$ translates of a coset nilprogression of bounded rank and step.

**Chapters.** 1 Counting subgroups and subgroup growth; 2 Random generation of finite simple groups; 3 Character bounds and the Witten zeta function; 4 Word maps and Waring problems for groups; 5 Quasirandom groups; 6 Product theorems and Helfgott's theorem for $\mathrm{SL}_2(p)$; 7 Growth in groups of Lie type; 8 Approximate groups and the Breuillard-Green-Tao theorem; 9 Expansion and the Bourgain-Gamburd method; 10 Diameters of Cayley graphs and Babai's conjecture; 11 Random walks on finite groups and the cutoff phenomenon; 12 Random groups in Gromov's density model.

**Recent research.** Helfgott's product theorem for $\mathrm{SL}_2(p)$ (2008) and the expansion theorem of Bourgain and Gamburd (2008); the structure of approximate groups (Breuillard, Green and Tao, 2012); growth in groups of Lie type of bounded rank (Pyber and Szabó, 2016); the Waring problem for finite simple groups (Larsen, Shalev and Tiep, 2011); the Ore conjecture (Liebeck, O'Brien, Shalev and Tiep, 2010); the quasipolynomial diameter bound for symmetric groups (Helfgott and Seress, 2014); Babai's conjecture for classical groups of high rank with random generators (Eberhard and Jezernik).

**Sources.** Lubotzky and Segal, Subgroup Growth (2003); Tao, Expansion in Finite Simple Groups of Lie Type (2015); Tao and Vu, Additive Combinatorics (2006).

**Mathlib.** Little support: `Mathlib/Combinatorics/Additive` (`ApproximateSubgroup.lean`), `Mathlib/GroupTheory`.

### A25 Hyperbolic and Cubulated Groups

```yaml
code: A25
title: Hyperbolic and Cubulated Groups
slug: hyperbolic-cubulated-groups
level: research
prereqs: [G17]
pages: 450
msc: [20F, 20E, 57M, 57K]
status: planned
```

**Why read it.** In 2013 Agol proved the virtual Haken conjecture: every closed hyperbolic 3-manifold has a finite cover that contains an embedded incompressible surface. The proof is group theory, built on Wise's theory of special cube complexes. G17 states the result; this volume proves it and goes on to the theory of groups that act on hyperbolic spaces.

**Milestone.** Agol's theorem (2013): a hyperbolic group that acts properly and cocompactly on a CAT(0) cube complex is virtually special; hence every closed hyperbolic 3-manifold is virtually Haken and virtually fibred.

**Chapters.** 1 Hyperbolic groups and CAT(0) cube complexes recalled from G17; 2 Small cancellation theory; 3 Sageev's construction: cubulating a group from codimension-one subgroups; 4 Special cube complexes; 5 Separability and virtual retractions; 6 Relatively hyperbolic groups and group-theoretic Dehn filling; 7 Wise's malnormal special quotient theorem; 8 Hierarchies and the quasiconvex hierarchy theorem; 9 Agol's theorem; 10 Surface subgroups of 3-manifolds (Kahn and Markovic); 11 Virtual Haken and virtual fibring; 12 Acylindrically hyperbolic groups; 13 Residual finiteness and hyperbolic groups.

**Recent research.** Agol's virtual Haken theorem (2013) with Groves and Manning; the surface subgroup theorem (Kahn and Markovic, 2012); Wise's structure theory of groups with a quasiconvex hierarchy (2021); acylindrically hyperbolic groups (Osin, 2016) and hyperbolically embedded subgroups (Dahmani, Guirardel and Osin, 2017); hierarchically hyperbolic spaces (Behrstock, Hagen and Sisto, 2017). As of December 2026 no refereed answer is known to the question of whether every hyperbolic group is residually finite; a preprint of OpenAI of September 2026 claims a counterexample.

**Sources.** Wise, The Structure of Groups with a Quasiconvex Hierarchy (2021); Bridson and Haefliger, Metric Spaces of Non-Positive Curvature (1999); Aschenbrenner, Friedl and Wilton, 3-Manifold Groups (2015).

**Mathlib.** Little support: `Mathlib/GroupTheory` (`FreeGroup`, `PresentedGroup.lean`, `HNNExtension.lean`, `PushoutI.lean`, `ResiduallyFinite.lean`), `Mathlib/Geometry/Group`.

### A26 Representations of Finite Groups of Lie Type

```yaml
code: A26
title: Representations of Finite Groups of Lie Type
slug: finite-groups-of-lie-type
level: research
prereqs: [A11, A15, G19]
pages: 450
msc: [20C, 20G]
status: planned
```

**Why read it.** Most finite simple groups are groups of Lie type such as $\mathrm{SL}_n(\mathbb{F}_q)$. Deligne and Lusztig built their characters from the étale cohomology of varieties over finite fields. The great conjectures on the representations of all finite groups reduce to these groups, and two of them, McKay's and Brauer's height zero, were proved in 2024 in this way.

**Milestone.** The Deligne-Lusztig theorem (1976): every irreducible character of a finite reductive group $G^F$ occurs in some virtual character $R_T^\theta$, and the inner products of these characters are given by an explicit formula.

**Chapters.** 1 Finite groups of Lie type through Frobenius maps; 2 The Lang-Steinberg theorem; 3 BN-pairs and Harish-Chandra induction; 4 Cuspidal representations and Harish-Chandra series; 5 Iwahori-Hecke algebras; 6 Deligne-Lusztig varieties and their l-adic cohomology; 7 Deligne-Lusztig characters and the character formula; 8 Lusztig's Jordan decomposition of characters; 9 Unipotent characters; 10 Blocks, defect groups and Brauer's main theorems; 11 Broué's abelian defect group conjecture; 12 The local-global conjectures and their reduction to simple groups.

**Recent research.** The proof of the McKay conjecture (Cabanes and Späth, 2024) after the reduction theorem of Isaacs, Malle and Navarro (2007); the proof of Brauer's height zero conjecture (Malle, Navarro, Schaeffer Fry and Tiep, 2024); Broué's conjecture for symmetric groups (Chuang and Rouquier, 2008) and derived equivalences from Deligne-Lusztig varieties (Bonnafé, Dat and Rouquier, 2017); the decomposition numbers of finite groups of Lie type in non-defining characteristic. As of December 2026 no refereed proof is known of the Alperin weight conjecture; a preprint of OpenAI of September 2026 claims a proof of its blockwise form.

**Sources.** Digne and Michel, Representations of Finite Groups of Lie Type (2020); Geck and Malle, The Character Theory of Finite Groups of Lie Type (2020); Carter, Finite Groups of Lie Type (1985); Navarro, Character Theory and the McKay Conjecture (2018).

**Mathlib.** Little support: `Mathlib/RepresentationTheory`, `Mathlib/FieldTheory/Finite`. Deligne-Lusztig theory is not in Mathlib.

### A27 The Homological Conjectures

```yaml
code: A27
title: The Homological Conjectures
slug: homological-conjectures
level: research
prereqs: [A16, T14]
pages: 400
msc: [13D, 13A, 13H]
status: planned
```

**Why read it.** In the 1970s Hochster stated a family of conjectures on local rings that all follow from one: the existence of big Cohen-Macaulay algebras. They were proved in characteristic $p$ by the Frobenius map, but mixed characteristic resisted for forty years, until perfectoid methods from arithmetic geometry settled them. This volume tells both proofs.

**Milestone.** The direct summand theorem (André, 2018): a regular ring is a direct summand, as a module, of every module-finite extension ring.

**Chapters.** 1 Hochster's homological conjectures and how they imply each other; 2 Frobenius and tight closure in characteristic $p$; 3 Big Cohen-Macaulay algebras in characteristic $p$; 4 The new intersection theorem; 5 Why mixed characteristic is hard; 6 Perfectoid rings and almost mathematics; 7 André's flatness lemma and the direct summand theorem; 8 Big Cohen-Macaulay algebras in mixed characteristic; 9 Bhatt's theorem on the absolute integral closure; 10 Singularities in mixed characteristic: perfectoid test ideals; 11 Serre's positivity conjecture and the minimal model program in mixed characteristic.

**Recent research.** André's proof of the direct summand conjecture and the existence of big Cohen-Macaulay algebras (2018); Bhatt's derived proof of the direct summand theorem (2018) and his theorem that the absolute integral closure of an excellent local domain of mixed characteristic is Cohen-Macaulay modulo $p$ (2020); perfectoid singularities and multiplier ideals in mixed characteristic (Ma and Schwede); the minimal model program for threefolds in mixed characteristic by Bhatt, Ma, Patakfalvi, Schwede, Tucker, Waldron and Witaszek. As of December 2026 no refereed proof is known of Serre's positivity conjecture for intersection multiplicities in ramified mixed characteristic; a preprint of OpenAI of September 2026 claims one.

**Sources.** Hochster, Topics in the Homological Theory of Modules over Commutative Rings (1975); Bruns and Herzog, Cohen-Macaulay Rings (1998); Scholze, Perfectoid Spaces (2012).

**Mathlib.** Little support: `Mathlib/RingTheory/Perfectoid`, `Mathlib/RingTheory/WittVector`, `Mathlib/RingTheory/Regular`.

### A28 Tensor Rank

```yaml
code: A28
title: Tensor Rank
slug: tensor-rank
level: research
prereqs: [A9, G7, D14]
pages: 350
msc: [15A, 68Q, 14N]
status: planned
```

**Why read it.** How fast can you multiply two $n \times n$ matrices? The answer is the rank of one tensor, and no refereed proof gives it. Tensor rank, unlike matrix rank, is hard to compute and behaves badly under limits. This volume brings algebraic geometry and representation theory to the question and reaches the central questions of algebraic complexity.

**Milestone.** The Alexander-Hirschowitz theorem: the generic Waring rank of forms of degree $d$ in $n$ variables is $\lceil \binom{n+d-1}{d} / n \rceil$, except in a short list of cases.

**Chapters.** 1 Tensors and their rank; 2 Border rank and degeneration; 3 Strassen's algorithm and the exponent of matrix multiplication; 4 Flattenings and Koszul flattenings: lower bounds; 5 Secant varieties; 6 The symmetries of the matrix multiplication tensor; 7 The laser method; 8 Barriers to the laser method; 9 Symmetric tensors and the Alexander-Hirschowitz theorem; 10 Slice rank and the cap set problem; 11 Geometric complexity theory: permanent versus determinant; 12 Is the exponent 2? What is proved and what is claimed.

**Recent research.** The bound $\omega < 2.37286$ of Alman and Vassilevska Williams (2021) and later improvements by Duan, Wu and Zhou (2023); barriers to the laser method (Ambainis, Filmus and Le Gall, 2015); the cap set bound of Ellenberg and Gijswijt (2017) and its slice rank form (Tao, 2016); a counterexample to Comon's conjecture on symmetric rank (Shitov, 2018); the failure of occurrence obstructions in geometric complexity theory (Bürgisser, Ikenmeyer and Panova, 2019); the asymptotic spectrum of tensors and quantum functionals (Christandl, Vrana and Zuiddam). As of December 2026 no refereed proof gives the value of the exponent. Preprints of OpenAI claim $\omega \le 9/4$ over $\mathbb{C}$ (October 2026) and $\omega = 9/4$ over every field (November 2026).

**Sources.** Landsberg, Tensors: Geometry and Applications (2012); Landsberg, Geometry and Complexity Theory (2017); Bürgisser, Clausen and Shokrollahi, Algebraic Complexity Theory (1997).

**Mathlib.** Little support: `Mathlib/LinearAlgebra/TensorProduct`, `Mathlib/LinearAlgebra/Matrix`. Tensor rank is not in Mathlib.

### A29 Noncommutative Projective Geometry

```yaml
code: A29
title: Noncommutative Projective Geometry
slug: noncommutative-projective-geometry
level: research
prereqs: [A18, G14]
pages: 400
msc: [16S, 16E, 14A]
status: planned
```

**Why read it.** A graded commutative ring gives a projective variety. Artin, Tate and Van den Bergh showed that many graded noncommutative rings also have a geometry, and that it is often an elliptic curve with an automorphism. This volume develops that geometry and its use in the study of singularities.

**Milestone.** The classification of Artin-Schelter regular algebras of global dimension 3 by their point schemes (Artin, Tate and Van den Bergh, 1990).

**Chapters.** 1 Graded algebras and Hilbert series; 2 Artin-Schelter regular algebras; 3 Point modules and point schemes; 4 Sklyanin algebras and elliptic curves; 5 Twisted homogeneous coordinate rings; 6 Noncommutative projective schemes (Artin and Zhang); 7 The classification in dimension 3; 8 Koszul algebras and Koszul duality; 9 Calabi-Yau algebras and superpotentials; 10 Noncommutative surfaces and Artin's conjecture; 11 Orders on surfaces and their birational geometry; 12 Noncommutative crepant resolutions.

**Recent research.** Noncommutative crepant resolutions (Van den Bergh) and their study by Iyama and Wemyss; noncommutative resolutions of quotient singularities for reductive groups (Špenko and Van den Bergh, 2017); Calabi-Yau algebras from superpotentials (Ginzburg); the classification of maximal orders in the Sklyanin algebra by Rogalski, Sierra and Stafford; Artin's conjecture on the birational classes of noncommutative surfaces, open.

**Sources.** Rogalski, An introduction to noncommutative projective algebraic geometry (2016); Stafford and Van den Bergh, Noncommutative curves and noncommutative surfaces (2001); Artin, Tate and Van den Bergh, Some algebras associated to automorphisms of elliptic curves (1990).

**Mathlib.** Little support: `Mathlib/RingTheory/GradedAlgebra`, `Mathlib/RingTheory/OreLocalization`.

### A30 Cluster Algebras

```yaml
code: A30
title: Cluster Algebras
slug: cluster-algebras
level: research
prereqs: [A19, G7]
pages: 400
msc: [13F, 16G, 05E]
status: planned
```

**Why read it.** Fomin and Zelevinsky defined cluster algebras in 2002 by one combinatorial rule, mutation. The same structure then appeared in total positivity, triangulations of surfaces, quiver representations, Teichmüller theory and scattering amplitudes in physics. This volume follows the rule from its finite type classification to the positivity theorems.

**Milestone.** The finite type classification (Fomin and Zelevinsky, 2003): a cluster algebra has finitely many clusters if and only if one of its seeds has a Cartan counterpart of finite type, so the finite type cluster algebras match the Dynkin diagrams.

**Chapters.** 1 Mutation of quivers and seeds; 2 The Laurent phenomenon; 3 The finite type classification; 4 Cluster algebras from triangulated surfaces; 5 Total positivity and Grassmannians; 6 Cluster categories and cluster-tilting objects; 7 The Caldero-Chapoton formula; 8 g-vectors, c-vectors and sign coherence; 9 The positivity theorem of Lee and Schiffler; 10 Scattering diagrams and theta functions; 11 Cluster varieties and Fock-Goncharov duality; 12 Monoidal categorification.

**Recent research.** Positivity for skew-symmetric cluster algebras (Lee and Schiffler, 2015); positivity and theta bases from scattering diagrams (Gross, Hacking, Keel and Kontsevich, 2018); quivers with potentials and sign coherence (Derksen, Weyman and Zelevinsky); monoidal categorification by representations of quantum affine algebras (Hernandez and Leclerc, 2010) and of quantum unipotent coordinate rings (Kang, Kashiwara, Kim and Oh, 2018); cluster structures on positroid varieties (Galashin and Lam); cluster algebras in scattering amplitudes and the amplituhedron.

**Sources.** Fomin, Williams and Zelevinsky, Introduction to Cluster Algebras, chapters 1 to 7 (2016 to 2021); Marsh, Lecture Notes on Cluster Algebras (2013); Keller, Cluster algebras and derived categories (2012).

**Mathlib.** Little support: `Mathlib/Combinatorics/Quiver`. Cluster algebras are not in Mathlib.

### A31 Quantum Groups

```yaml
code: A31
title: Quantum Groups
slug: quantum-groups
level: research
prereqs: [A11, A20]
pages: 450
msc: [17B, 16T, 20G]
status: planned
```

**Why read it.** Deform the enveloping algebra of a Lie algebra by a parameter $q$ and you get a Hopf algebra with an R-matrix that solves the Yang-Baxter equation. At $q = 0$ its representations become combinatorics (crystals); its canonical basis has positivity that only geometry or categorification explains. This volume treats quantum groups as algebra; their tensor categories are on shelf F.

**Milestone.** The canonical basis: the negative part of a quantum group has a unique basis that is bar-invariant and congruent to a PBW basis modulo $q^{-1}$, and it agrees with Kashiwara's global crystal basis (Lusztig, 1990; Kashiwara, 1991).

**Chapters.** 1 Hopf algebras and the quantum plane; 2 $U_q(\mathfrak{sl}_2)$ and its representations; 3 Drinfeld-Jimbo quantum groups; 4 The quantum double and the universal R-matrix; 5 Braid group actions and PBW bases; 6 Lusztig's canonical basis; 7 Kashiwara's crystal bases and crystals; 8 Quantum groups at roots of unity; 9 Quantum affine algebras and their finite-dimensional representations; 10 KLR algebras and the categorification of quantum groups; 11 Canonical bases from categorification; 12 iquantum groups and their canonical bases.

**Recent research.** The categorification of quantum groups by Khovanov and Lauda (2009) and by Rouquier (2008), and the proof that indecomposable projective modules give the canonical basis in characteristic 0 (Varagnolo and Vasserot, 2011; Rouquier, 2012); categorification of tensor products (Webster); canonical bases for iquantum groups (Bao and Wang, 2018); generalized quantum affine Schur-Weyl duality (Kang, Kashiwara and Kim, 2018); cluster structures on categories of modules over quantum affine algebras (Hernandez and Leclerc, 2010).

**Sources.** Jantzen, Lectures on Quantum Groups (1996); Lusztig, Introduction to Quantum Groups (1993); Kassel, Quantum Groups (1995); Hong and Kang, Introduction to Quantum Groups and Crystal Bases (2002).

**Mathlib.** Little support: `Mathlib/RingTheory/HopfAlgebra`, `Mathlib/CategoryTheory/Monoidal/Braided`, `Mathlib/Algebra/Lie`.

### A32 Derived Categories

```yaml
code: A32
title: Derived Categories
slug: derived-categories
level: research
prereqs: [G14]
pages: 400
msc: [18G, 14F, 16E]
status: planned
```

**Why read it.** Two different varieties can have the same derived category of coherent sheaves, and the derived category often shows more of the birational geometry and moduli than the variety itself. This volume builds the tools, Fourier-Mukai transforms, semiorthogonal decompositions and stability conditions, and applies them to abelian varieties, K3 surfaces and cubic fourfolds.

**Milestone.** Orlov's representability theorem (1997): every exact equivalence between the derived categories of two smooth projective varieties is a Fourier-Mukai transform.

**Chapters.** 1 The derived category of a variety; 2 Fourier-Mukai transforms; 3 Serre functors and the Bondal-Orlov reconstruction theorem; 4 Exceptional collections and Beilinson's theorem for projective space; 5 Semiorthogonal decompositions; 6 Mukai's equivalence for abelian varieties; 7 Derived equivalences of K3 surfaces; 8 Flops and derived equivalence; 9 Dg enhancements and their uniqueness; 10 Bridgeland stability conditions; 11 Stability conditions on surfaces and threefolds; 12 Kuznetsov components of cubic fourfolds.

**Recent research.** Bridgeland's space of stability conditions (2007) and its study on surfaces; the uniqueness of dg enhancements (Lunts and Orlov, 2010); stability conditions on the quintic threefold (Chunyi Li, 2019); stability conditions in families (Bayer, Lahoz, Macrì, Nuer, Perry and Stellari, 2021) and the hyper-Kähler moduli spaces of Kuznetsov components; the Kuznetsov component and rationality of cubic fourfolds (Addington and Thomas, 2014); bounded t-structures and negative K-theory (Antieau, Gepner and Heller, 2019).

**Sources.** Huybrechts, Fourier-Mukai Transforms in Algebraic Geometry (2006); Bartocci, Bruzzo and Hernández Ruipérez, Fourier-Mukai and Nahm Transforms in Geometry and Mathematical Physics (2009); Macrì and Schmidt, Lectures on Bridgeland stability (2017).

**Mathlib.** Little support: `Mathlib/Algebra/Homology/DerivedCategory`, `Mathlib/CategoryTheory/Triangulated`, `Mathlib/AlgebraicGeometry`. Coherent sheaves and Fourier-Mukai transforms are not in Mathlib.

### A33 Trace Methods

```yaml
code: A33
title: Trace Methods
slug: trace-methods
level: research
prereqs: [A13, X1]
pages: 400
msc: [19D, 19E, 55P]
status: planned
```

**Why read it.** Algebraic K-theory is hard to compute. The cyclotomic trace maps it to topological cyclic homology, which is computable, and for many rings the map is close to an isomorphism. Since the reformulation of Nikolaus and Scholze (2018) these methods have computed K-groups that were out of reach and led to the prismatic cohomology of Bhatt, Morrow and Scholze.

**Milestone.** The Dundas-Goodwillie-McCarthy theorem: for a nilpotent extension of rings, the relative K-theory equals the relative topological cyclic homology.

**Chapters.** 1 K-theory of stable infinity-categories; 2 Hochschild and cyclic homology; 3 Topological Hochschild homology; 4 The circle action; 5 Cyclotomic spectra in the sense of Nikolaus and Scholze; 6 Topological cyclic homology and the cyclotomic trace; 7 The Dundas-Goodwillie-McCarthy theorem; 8 The K-theory of truncated polynomial rings and of local fields; 9 Rigidity for henselian pairs; 10 Localizing invariants and excision; 11 Syntomic cohomology and its link to prismatic cohomology; 12 Open problems: K-theory of $\mathbb{Z}/p^n$ and of $\mathbb{Z}$.

**Recent research.** The reformulation of topological cyclic homology by Nikolaus and Scholze (2018); integral p-adic Hodge theory through topological Hochschild homology (Bhatt, Morrow and Scholze, 2019); the rigidity theorem for henselian pairs (Clausen, Mathew and Morrow, 2021); excision and pullback squares for localizing invariants (Land and Tamme, 2019); Weibel's conjecture (Kerz, Strunk and Tamme, 2018); the computation of the K-theory of $\mathbb{Z}/p^n$ by Antieau, Krause and Nikolaus; the counterexamples to the telescope conjecture from algebraic K-theory (Burklund, Hahn, Levy and Schlank, 2023).

**Sources.** Dundas, Goodwillie and McCarthy, The Local Structure of Algebraic K-Theory (2013); Loday, Cyclic Homology (1998); Nikolaus and Scholze, On topological cyclic homology (2018).

**Mathlib.** Little support. Spectra and topological Hochschild homology are not in Mathlib; the main theorems are stated with a written reason.

## Coverage

| MSC2020 class | Graduate volumes | Research volumes |
| --- | --- | --- |
| 06 Order, lattices, ordered algebraic structures (algebraic side) | A14 (06B, 06D, 06E, 06F) | A22 (06B), A23 (06F) |
| 08 General algebraic systems | A14 (08A, 08B) | A22 (08A, 08B) |
| 13 Commutative algebra | A10 (13D), A16 (13C, 13D, 13H) | A27 (13A, 13D, 13H), A30 (13F) |
| 15 Linear and multilinear algebra; matrix theory | A17 (15A, 15B) | A28 (15A) |
| 16 Associative rings and algebras | A18 (16K, 16N, 16P, 16R, 16S), A19 (16E, 16G) | A29 (16E, 16S), A30 (16G), A31 (16T), A32 (16E) |
| 17 Nonassociative rings and algebras | A20 (17B) | A12 (17B), A31 (17B) |
| 18G Homological algebra in category theory | A10 (18G) | A32 (18G) |
| 19 K-theory | A13 (19A, 19B, 19C, 19D) | A33 (19D, 19E) |
| 20 Group theory and generalizations | A10 (20J), A11 (20G), A15 (20B, 20D, 20E), A21 (20G) | A23 (20F), A24 (20D, 20F, 20P), A25 (20E, 20F), A26 (20C, 20G) |
| 22 Topological groups, Lie groups (algebraic and representation theory) | A21 (22E) | A12 (22E) |

Weak spots. Class 17 beyond Lie algebras (Jordan, alternative and other nonassociative algebras, 17A and 17C) has no volume; it is a small field and A20 does not reach it. Class 19 has one research volume, on trace methods; motivic cohomology and the K-theory of algebraic cycles are on X9 (Motives). In class 22, the analytic side (harmonic analysis on real reductive groups) is left to shelf G (G12) and shelf N.

## Changes from the first roadmap

1. **Fixed first-year volumes.** A1 got 500 pages (was 450; 560 since 2026-12-25, point 11) and ends with the spectral theorem and the singular value decomposition, as in the finished pilot plan 04_pilot_linear_algebra.md. A2 keeps 450 pages and now takes `[A1, F1, N1]`: it uses the proofs of F1 and the sequences of N1. The general theory of modules over a principal ideal domain stays in A4; A2 treats only modules over $F[x]$.
2. **Re-levelled to undergraduate.** A3 and A4 (old level 2) are year 2. A5 (old level 2) is year 3, because it needs A4, a year 2 volume. A6 and A8 (old level 3) are year 3. A7 and A9 (old level 3) are year 4: A7 needs A5 and A6, and A9 is taught after modules, as at strong universities.
3. **Re-levelled to graduate.** A10 and A11 (old level 4) are graduate. A13 Algebraic K-Theory moves from level 5 to graduate, with 450 pages (was 400): it now ends at Quillen's computation for finite fields, which is graduate material. The norm residue theorem becomes a statement in chapter 11 (its proof is on X9), and the trace methods of old chapter 11 move to the new research volume A33.
4. **A12 kept at research.** Its old chapter 10 (quantum groups and canonical bases) moves to the new A31. In its place come Soergel bimodules and modular representation theory, the two fronts of the field since 2014.
5. **New graduate volumes.** A14 Lattices and Universal Algebra (classes 06 and 08 had no volume); A15 Finite Group Theory (class 20 had no graduate volume on finite groups); A16 Cohen-Macaulay Rings (13 had no graduate volume after A7); A17 Matrix Analysis (15 had no volume after year 1); A18 Noncommutative Rings and A19 Quiver Representations (16 had only A6); A20 Kac-Moody Algebras (17 had only A9); A21 Representations of p-adic Groups (the local theory that T11 and X3 need had no home).
6. **New research volumes.** A22 Constraint Satisfaction (08, with the dichotomy theorem); A23 Orderable Groups (06F and 20F); A24 Asymptotic Group Theory (random and asymptotic group theory); A25 Hyperbolic and Cubulated Groups (geometric group theory at research level); A26 Representations of Finite Groups of Lie Type (modular and Deligne-Lusztig theory); A27 The Homological Conjectures (13 at research level, with perfectoid methods); A28 Tensor Rank (15 at research level); A29 Noncommutative Projective Geometry and A30 Cluster Algebras (16 at research level); A31 Quantum Groups (17 and 16T); A32 Derived Categories (18G at research level); A33 Trace Methods (19 at research level).
7. **Choices of field.** Tensor categories are not on this shelf: shelf F has a research volume on them, so A31 treats quantum groups as algebra and recalls the tensor categories. Algebraic cycles and motivic cohomology stay on X9 (Motives). Geometric group theory at graduate level stays on G17; A25 starts where G17 ends. Additive combinatorics stays on D8, which A24 takes as a prerequisite. Combinatorial order (posets, Dilworth, Sperner) stays on shelf D; A14 covers the algebraic side of class 06.
8. **No merge, split or drop.** Every code of the first roadmap (A1 to A13) is kept with its title.
9. **Edges that break the old Rule G1** (shelf order F, A, N, G, T, D, P, C, X at the same level). This file checks levels and acyclicity instead. These edges go from A to a later shelf at the same level: A2 needs N1 (both undergraduate year 1); A13 needs G10 (both graduate, since A13 moves down from research); A21 needs T5 (both graduate); A26 needs G19, A27 needs T14 and A33 needs X1 (all research).
10. **A new prerequisite (2026-12-24).** A11 takes F14 Monoidal Categories. F14 is the home of `hopf-algebra` and `affine-group-scheme`, which Chapter 1 of A11 needs, and it proves the reconstruction of an affine group scheme from its representations. The edge puts A8 and F14, 750 pages, before A11. A31 has F14 through A11 and does not list it.
11. **Budgets from the written volumes (2026-12-25).** The budget here is now the budget in `volume.yaml`: A1 560 (was 500), A15 503 (was 400, 2026-12-28).
12. **A redundant prerequisite that stays.** A6 keeps A2 on purpose, although A4 implies it, because the book and its plan name A2 as a direct prerequisite.
