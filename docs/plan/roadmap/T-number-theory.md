# Shelf T: Number Theory

Shelf T holds number theory: elementary, algebraic, analytic and arithmetic, and the field theory that serves it. It is ordered by level. The undergraduate volumes (T1, T2, T4) take you from congruences to number fields and elliptic curves. The graduate volumes (T3, T5 to T8, T10, T11, T16) are the core of the subject: analytic number theory, local fields, class field theory, modular forms, Diophantine approximation, abelian varieties, automorphic forms and the arithmetic of elliptic curves. The research volumes (T9, T12 to T15, T17 to T22) are research fields as they stand in 2026: sieves and gaps between primes, Galois representations and modularity, rational points, p-adic Hodge theory, Iwasawa theory, automorphic L-functions, the zeta function, the circle method, arithmetic statistics, heights and unlikely intersections, and transcendence. Galois theory itself is on shelf A (A5); additive combinatorics is on shelf D (D8); the Langlands program as a whole, homogeneous dynamics and motives are on shelf X. The shelf has no high school volume; the section on changes says why.

## Summary

| Code | Title | Level | Year | Prerequisites | Pages |
| --- | --- | --- | --- | --- | --- |
| T1 | Elementary Number Theory | undergraduate | 2 | F1 | 350 |
| T2 | Algebraic Number Theory | undergraduate | 4 | T1, A7, N5 | 450 |
| T3 | Analytic Number Theory | graduate | | T1, N5 | 450 |
| T4 | Elliptic Curves | undergraduate | 3 | T1, A5, N5 | 400 |
| T5 | Local Fields | graduate | | T2, G1 | 510 |
| T6 | Class Field Theory | graduate | | T5, A10 | 480 |
| T7 | Modular Forms | graduate | | T3, G6 | 450 |
| T8 | Diophantine Approximation | graduate | | T2, N6 | 390 |
| T9 | Sieve Methods | research | | T3 | 400 |
| T10 | Abelian Varieties | graduate | | T4, G14 | 400 |
| T11 | Automorphic Forms | graduate | | T6, T7, G12, N12, A21 | 500 |
| T12 | Galois Representations | research | | T4, T6, T7, G19 | 450 |
| T13 | Rational Points | research | | T10, T12 | 450 |
| T14 | p-adic Hodge Theory | research | | T12 | 450 |
| T15 | Iwasawa Theory | research | | T12, T16 | 400 |
| T16 | Arithmetic of Elliptic Curves | graduate | | T4, T6 | 400 |
| T17 | Automorphic L-Functions | research | | T11 | 450 |
| T18 | The Riemann Zeta Function | research | | T3, P9 | 400 |
| T19 | The Circle Method | research | | T3, N13 | 400 |
| T20 | Arithmetic Statistics | research | | T16, P1 | 400 |
| T21 | Heights and Unlikely Intersections | research | | T8, T10 | 400 |
| T22 | Transcendence and Periods | research | | T8, G14 | 400 |

Totals: 22 volumes, 9,380 pages; by level: undergraduate 3 volumes, 1,200 pages (year 2: 1 volume, 350 pages; year 3: 1 volume, 400 pages; year 4: 1 volume, 450 pages); graduate 8 volumes, 3,580 pages; research 11 volumes, 4,600 pages.

## Undergraduate

### T1 Elementary Number Theory

```yaml
code: T1
title: Elementary Number Theory
slug: elementary-number-theory
level: undergraduate
year: 2
prereqs: [F1]
pages: 350
msc: [11A, 11D, 11Y]
status: released
```

**Why read it.** F1 teaches congruences, Fermat's little theorem and the Chinese remainder theorem. This volume asks the next questions: which primes are sums of two squares, which numbers are squares modulo a prime, which equations have integer solutions, and how a computer tests a 600-digit number for primality. It needs only F1, so a strong high school student can read it, and its last chapter gives the methods of olympiad number theory.

**Milestone.** The law of quadratic reciprocity, with two proofs: one by Gauss's lemma and counting lattice points, one by Gauss sums.

**Chapters.** 1 The ring $\mathbb{Z}/n\mathbb{Z}$ and its group of units; 2 Orders and primitive roots; 3 Quadratic residues and the Legendre symbol; 4 Quadratic reciprocity; 5 Arithmetic functions, Dirichlet convolution and Möbius inversion; 6 Sums of two and of four squares; 7 Continued fractions; 8 Pell's equation; 9 Diophantine equations: descent, Pythagorean triples and $x^4 + y^4 = z^2$; 10 Chebyshev's bounds and Bertrand's postulate; 11 Primality tests and factoring; 12 Methods for olympiad problems: orders, lifting the exponent, Vieta jumping and Zsigmondy's theorem.

**Sources.** Niven, Zuckerman and Montgomery, An Introduction to the Theory of Numbers (1991); Ireland and Rosen, A Classical Introduction to Modern Number Theory (1990); Hardy and Wright, An Introduction to the Theory of Numbers (2008).

**Mathlib.** `Mathlib/NumberTheory` (`LegendreSymbol/QuadraticReciprocity.lean`, `GaussSum.lean`, `ArithmeticFunction`, `SumTwoSquares.lean`, `SumFourSquares.lean`, `Pell.lean`, `Bertrand.lean`, `Multiplicity.lean` for lifting the exponent, `LucasLehmer.lean`, `FermatPsp.lean`, `FLT/Four.lean`), `Mathlib/Data/ZMod`, `Mathlib/Algebra/ContinuedFractions`.

### T2 Algebraic Number Theory

```yaml
code: T2
title: Algebraic Number Theory
slug: algebraic-number-theory
level: undergraduate
year: 4
prereqs: [T1, A7, N5]
pages: 450
msc: [11R]
status: released
```

**Why read it.** In $\mathbb{Z}[\sqrt{-5}]$ factorization into irreducibles is not unique, and Kummer saw that this blocked a proof of Fermat's Last Theorem. Ideals restore unique factorization, and the class group measures what is lost. This volume proves the finiteness of the class group, the structure of the units, and the formula that ties them to the zeta function of the field.

**Milestone.** The analytic class number formula: the residue at $s = 1$ of the Dedekind zeta function of a number field equals $2^{r_1} (2\pi)^{r_2} h R / (w \sqrt{|d|})$.

**Chapters.** 1 Number fields and algebraic integers; 2 Norm, trace and discriminant; 3 Factorization of ideals in rings of integers; 4 Ramification and the Kummer-Dedekind theorem; 5 Minkowski's geometry of numbers; 6 Finiteness of the class group; 7 Dirichlet's unit theorem; 8 Quadratic fields; 9 Cyclotomic fields and the first case of Fermat's Last Theorem for regular primes; 10 Dedekind zeta functions and the analytic class number formula; 11 The p-adic numbers as a first look.

**Sources.** Marcus, Number Fields (2018); Stewart and Tall, Algebraic Number Theory and Fermat's Last Theorem (2015); Neukirch, Algebraic Number Theory (1999).

**Mathlib.** `Mathlib/NumberTheory/NumberField` (`ClassNumber.lean`, `Units/DirichletTheorem.lean`, `Discriminant`, `CanonicalEmbedding`, `DedekindZeta.lean`), `Mathlib/NumberTheory/KummerDedekind.lean`, `Mathlib/NumberTheory/Cyclotomic`, `Mathlib/RingTheory/DedekindDomain`, `Mathlib/MeasureTheory/Group/GeometryOfNumbers.lean`, `Mathlib/NumberTheory/Padics`.

### T4 Elliptic Curves

```yaml
code: T4
title: Elliptic Curves
slug: elliptic-curves
level: undergraduate
year: 3
prereqs: [T1, A5, N5]
pages: 400
msc: [11G, 14H]
status: released
```

**Why read it.** The rational points on a cubic curve form a group, and the chord-and-tangent rule makes it computable by hand. Elliptic curves are at the centre of the proof of Fermat's Last Theorem, of one of the Millennium Problems, and of the cryptography in your phone. This volume is the first meeting with all three.

**Milestone.** Mordell's theorem: the group of rational points of an elliptic curve over $\mathbb{Q}$ is finitely generated.

**Chapters.** 1 Plane cubics and the chord-and-tangent rule; 2 The group law and Weierstrass equations; 3 Torsion points and the Nagell-Lutz theorem; 4 Heights and Mordell's theorem; 5 Computing ranks by 2-descent; 6 Curves over finite fields and Hasse's bound; 7 Elliptic curve cryptography and Lenstra's factoring algorithm; 8 Complex tori and the Weierstrass function; 9 Isogenies and endomorphisms; 10 A first look at complex multiplication; 11 Congruent numbers and Tunnell's theorem; 12 The Birch and Swinnerton-Dyer conjecture and the modularity theorem, as statements.

**Sources.** Silverman and Tate, Rational Points on Elliptic Curves (2015); Washington, Elliptic Curves: Number Theory and Cryptography (2008); Koblitz, Introduction to Elliptic Curves and Modular Forms (1993).

**Mathlib.** `Mathlib/AlgebraicGeometry/EllipticCurve` (`Weierstrass.lean`, `Affine`, `Projective`, `Jacobian`, `DivisionPolynomial`, `IsomOfJ.lean`, `NormalForms.lean`). Mordell's theorem and Hasse's bound are not in Mathlib.

## Graduate

### T3 Analytic Number Theory

```yaml
code: T3
title: Analytic Number Theory
slug: analytic-number-theory
level: graduate
prereqs: [T1, N5]
pages: 450
msc: [11M, 11N]
status: released
```

**Why read it.** How many primes are there below $x$, and how are they spread among residue classes? Complex analysis answers both through the zeros of the zeta function and of Dirichlet L-functions. This volume proves the prime number theorem, then goes to the large sieve and the Bombieri-Vinogradov theorem, the tools of modern work on primes.

**Milestone.** The Bombieri-Vinogradov theorem: on average over moduli $q \le x^{1/2} (\log x)^{-B}$, the primes up to $x$ are equidistributed in the residue classes modulo $q$, as the generalized Riemann hypothesis predicts.

**Chapters.** 1 Arithmetic functions and Dirichlet series; 2 The Riemann zeta function in the critical strip; 3 The prime number theorem; 4 Dirichlet characters and L-functions; 5 Primes in arithmetic progressions; 6 Zero-free regions; 7 The explicit formula; 8 Siegel's theorem and the Siegel-Walfisz theorem; 9 Exponential sums; 10 The large sieve; 11 The Bombieri-Vinogradov theorem; 12 The Riemann hypothesis: what is known.

**Recent research.** Bounded gaps between primes (Zhang, 2013; Maynard, 2015), which rest on a distribution of primes in progressions beyond the reach of Bombieri-Vinogradov (T9); the large value estimate for Dirichlet polynomials of Guth and Maynard (2024), the first improvement of Ingham's zero-density bound in 80 years (T18); the multiplicative functions in short intervals of Matomäki and Radziwiłł (2016); Helfgott's proof of the ternary Goldbach conjecture (2013) (T19). Dirichlet's theorem and a weak prime number theorem are in Mathlib.

**Sources.** Davenport, Multiplicative Number Theory (2000); Montgomery and Vaughan, Multiplicative Number Theory I: Classical Theory (2007); Iwaniec and Kowalski, Analytic Number Theory (2004).

**Mathlib.** `Mathlib/NumberTheory/LSeries` (`RiemannZeta.lean`, `Dirichlet.lean`, `DirichletContinuation.lean`, `Nonvanishing.lean`, `PrimesInAP.lean`, `WienerIkehara.lean`, `WeakPNT.lean`), `Mathlib/NumberTheory/ArithmeticFunction`, `Mathlib/NumberTheory/DirichletCharacter`, `Mathlib/NumberTheory/EulerProduct`, `Mathlib/NumberTheory/Chebyshev.lean`.

### T5 Local Fields

```yaml
code: T5
title: Local Fields
slug: local-fields
level: graduate
prereqs: [T2, G1]
pages: 510
msc: [11S, 12J]
status: released
```

**Why read it.** To solve an equation in integers, first solve it modulo every power of every prime. The p-adic numbers collect that information into one field, where analysis works and Hensel's lemma lifts solutions. This volume studies the fields $\mathbb{Q}_p$ and their extensions, and proves the first local-global principle.

**Milestone.** The Hasse-Minkowski theorem: a quadratic form over $\mathbb{Q}$ represents zero if and only if it does so over $\mathbb{R}$ and over every $\mathbb{Q}_p$.

**Chapters.** 1 Absolute values and Ostrowski's theorem; 2 Completions; 3 Hensel's lemma; 4 Complete discrete valuation rings; 5 Extensions of local fields; 6 Unramified and totally ramified extensions; 7 Ramification groups; 8 The different and the discriminant; 9 Witt vectors; 10 Local fields of positive characteristic; 11 Quadratic forms over $\mathbb{Q}_p$ and the Hilbert symbol; 12 The Hasse-Minkowski theorem.

**Recent research.** Scholze's tilting equivalence (2012) between perfectoid fields of characteristic 0 and of characteristic $p$, which extends the theorem of Fontaine and Wintenberger (T14); the ramification theory of local fields with imperfect residue field (Abbes and Saito); the formalization of Witt vectors (Commelin and Lewis, 2021) and of local fields in Mathlib.

**Sources.** Serre, Local Fields (1979); Cassels, Local Fields (1986); Gouvêa, p-adic Numbers (1997).

**Mathlib.** `Mathlib/NumberTheory/Padics` (`PadicNumbers.lean`, `Hensel.lean`, `RingHoms.lean`), `Mathlib/NumberTheory/LocalField`, `Mathlib/RingTheory/Valuation` (`RamificationGroup.lean`), `Mathlib/RingTheory/DiscreteValuationRing`, `Mathlib/RingTheory/WittVector`, `Mathlib/Topology/Algebra/Valued`.

### T6 Class Field Theory

```yaml
code: T6
title: Class Field Theory
slug: class-field-theory
level: graduate
prereqs: [T5, A10]
pages: 480
msc: [11R, 11S, 12G]
status: writing
```

**Why read it.** Quadratic reciprocity says how a prime splits in a quadratic field. Class field theory says the same for every abelian extension of a number field: the splitting of primes is governed by the field's own arithmetic. It is the abelian case of the Langlands program and the base of every later volume of the shelf.

**Milestone.** The Artin reciprocity law: for an abelian extension $L/K$ of number fields, the Artin map induces an isomorphism from the idele class group of $K$ modulo norms from $L$ onto $\mathrm{Gal}(L/K)$.

**Chapters.** 1 Tate cohomology; 2 Cup products and class formations; 3 The cohomology of local fields; 4 Local class field theory; 5 Lubin-Tate theory; 6 Adeles and ideles; 7 The cohomology of ideles and the inequalities; 8 Artin reciprocity; 9 The existence theorem and the Hilbert class field; 10 Chebotarev's density theorem; 11 The Brauer group of a number field; 12 Tate duality.

**Recent research.** The Brumer-Stark conjecture (Dasgupta and Kakde, 2023) and their explicit class field theory for totally real fields, a form of Hilbert's twelfth problem; the Gross-Stark conjecture (Dasgupta, Kakde and Ventullo, 2018); rigid meromorphic cocycles of Darmon and Vonk, a conjectural explicit class field theory for real quadratic fields; the geometrization of the local Langlands correspondence by Fargues and Scholze (2021, in Astérisque 2026), in which local class field theory is the case of tori.

**Sources.** Milne, Class Field Theory (lecture notes, version 4.03, 2020); Milne, Arithmetic Duality Theorems (2006); Neukirch, Algebraic Number Theory (1999); Serre, Local Fields (1979); Artin and Tate, Class Field Theory (2009); Cassels and Fröhlich (editors), Algebraic Number Theory (2010); Cox, Primes of the Form x² + ny² (2013); Neukirch, Schmidt and Wingberg, Cohomology of Number Fields (2008).

**Mathlib.** `Mathlib/RepresentationTheory/Homological/GroupCohomology` (`Hilbert90.lean`), `Mathlib/NumberTheory/NumberField/AdeleRing.lean`, `Mathlib/FieldTheory/AbsoluteGaloisGroup.lean`, `Mathlib/FieldTheory/KrullTopology.lean`, `Mathlib/NumberTheory/Cyclotomic`. Class field theory itself is not in Mathlib; its theorems are stated with a written reason.

### T7 Modular Forms

```yaml
code: T7
title: Modular Forms
slug: modular-forms
level: graduate
prereqs: [T3, G6]
pages: 450
msc: [11F]
status: planned
```

**Why read it.** A modular form is a function on the upper half-plane with so much symmetry that its Fourier coefficients carry arithmetic: the number of ways to write $n$ as a sum of squares, the partition function, the point counts of elliptic curves. This volume builds the theory up to Hecke eigenforms and their L-functions, the objects of the modularity theorem.

**Milestone.** The theory of newforms (Atkin and Lehner): the space of cusp forms of weight $k$ on $\Gamma_0(N)$ has a basis built from Hecke eigenforms of level dividing $N$, and each newform has an L-function with an Euler product and a functional equation.

**Chapters.** 1 $\mathrm{SL}_2(\mathbb{Z})$ and the upper half-plane; 2 Modular forms and Eisenstein series; 3 The valence formula and dimension formulas; 4 Congruence subgroups; 5 Modular curves as Riemann surfaces; 6 Hecke operators; 7 The Petersson inner product and newforms; 8 L-functions of modular forms and their functional equations; 9 Theta functions and sums of squares; 10 The Eichler-Shimura construction; 11 Maass forms.

**Recent research.** Viazovska's solution of the sphere packing problem in dimension 8 (2017) and, with Cohn, Kumar, Miller and Radchenko, in dimension 24 (2017), by modular forms; the unbounded denominators conjecture (Calegari, Dimitrov and Tang, 2021); the formalization of Fermat's Last Theorem in Lean, a project led by Buzzard since 2024, which needs this theory; modularity of elliptic curves over real quadratic fields (T12).

**Sources.** Diamond and Shurman, A First Course in Modular Forms (2005); Serre, A Course in Arithmetic (1973); Miyake, Modular Forms (1989); Iwaniec, Topics in Classical Automorphic Forms (1997).

**Mathlib.** `Mathlib/NumberTheory/ModularForms` (`SlashActions.lean`, `CongruenceSubgroups.lean`, `EisensteinSeries`, `LevelOne`, `QExpansion.lean`, `JacobiTheta`, `DedekindEta.lean`, `Petersson.lean`, `LFunction.lean`, `DimensionFormulas`), `Mathlib/NumberTheory/HeckeRing`.

### T8 Diophantine Approximation

```yaml
code: T8
title: Diophantine Approximation
slug: diophantine-approximation
level: graduate
prereqs: [T2, N6]
pages: 390
msc: [11J]
status: released
```

**Why read it.** How well can an irrational number be approximated by fractions? The answer decides whether $e$ and $\pi$ are transcendental, whether a Thue equation has finitely many solutions, and how large those solutions can be. This volume goes from Dirichlet's pigeonhole argument to Roth's theorem and Schmidt's subspace theorem.

**Milestone.** Roth's theorem: for an algebraic irrational $\alpha$ and $\varepsilon > 0$, there are only finitely many fractions $p/q$ with $|\alpha - p/q| < q^{-2-\varepsilon}$.

**Chapters.** 1 Dirichlet's approximation theorem; 2 Continued fractions revisited; 3 Liouville numbers and the transcendence of $e$ and $\pi$; 4 The Lindemann-Weierstrass theorem; 5 The Gelfond-Schneider theorem; 6 Baker's theory of linear forms in logarithms; 7 Siegel's lemma and auxiliary polynomials; 8 Roth's theorem; 9 Schmidt's subspace theorem; 10 Thue equations and S-unit equations; 11 Metric Diophantine approximation and the Duffin-Schaeffer theorem.

**Recent research.** The proof of the Duffin-Schaeffer conjecture (Koukoulopoulos and Maynard, 2020); Schmidt's conjecture on badly approximable points (Badziahin, Pollington and Velani, 2011); the Littlewood conjecture, open, with its exceptional set of Hausdorff dimension zero (Einsiedler, Katok and Lindenstrauss, 2006) (X8); applications of the subspace theorem to recurrence sequences and integral points (Corvaja and Zannier).

**Sources.** Bugeaud, Approximation by Algebraic Numbers (2004); Baker, Transcendental Number Theory (1975); Schmidt, Diophantine Approximation (1980); Bombieri and Gubler, Heights in Diophantine Geometry (2006).

**Mathlib.** `Mathlib/NumberTheory/DiophantineApproximation`, `Mathlib/NumberTheory/Transcendental` (`Liouville`, `Lindemann`), `Mathlib/NumberTheory/WellApproximable.lean`, `Mathlib/NumberTheory/SiegelsLemma.lean`, `Mathlib/Algebra/ContinuedFractions`.

### T10 Abelian Varieties

```yaml
code: T10
title: Abelian Varieties
slug: abelian-varieties
level: graduate
prereqs: [T4, G14]
pages: 400
msc: [11G, 14K]
status: planned
```

**Why read it.** Abelian varieties are the higher-dimensional elliptic curves, and every curve of higher genus sits inside one, its Jacobian. You need them to state and use Faltings's theorem, the Tate conjecture and the modularity of abelian surfaces. This volume treats them over the complex numbers and over any field.

**Milestone.** Tate's isogeny theorem over finite fields (1966): for abelian varieties $A$ and $B$ over a finite field, $\mathrm{Hom}(A, B) \otimes \mathbb{Z}_\ell \cong \mathrm{Hom}_{\mathrm{Gal}}(T_\ell A, T_\ell B)$.

**Chapters.** 1 Complex tori and abelian varieties over $\mathbb{C}$; 2 Theta functions and polarizations; 3 Abelian varieties over a field; 4 Isogenies and Tate modules; 5 The dual abelian variety; 6 Jacobians of curves; 7 The Weil pairing; 8 Endomorphism algebras; 9 Abelian varieties over finite fields and Tate's theorem; 10 Reduction and the Néron-Ogg-Shafarevich criterion; 11 Moduli of abelian varieties: an overview.

**Recent research.** The averaged Colmez conjecture (Andreatta, Goren, Howard and Madapusi Pera; Yuan and Zhang, 2018) and Tsimerman's proof of André-Oort for $\mathcal{A}_g$ (2018); the modularity of abelian surfaces (Boxer, Calegari, Gee and Pilloni, 2021) (T12); the attack on the SIDH cryptosystem (Castryck and Decru, 2022), built on isogenies of abelian surfaces.

**Sources.** Mumford, Abelian Varieties (1970); Birkenhake and Lange, Complex Abelian Varieties (2004); Milne, Abelian Varieties (lecture notes).

**Mathlib.** Little support: `Mathlib/AlgebraicGeometry/EllipticCurve` for dimension one, `Mathlib/AlgebraicGeometry/Group`.

### T11 Automorphic Forms

```yaml
code: T11
title: Automorphic Forms
slug: automorphic-forms
level: graduate
prereqs: [T6, T7, G12, N12, A21]
pages: 500
msc: [11F, 22E]
status: planned
```

**Why read it.** A modular form becomes, on the adeles, a representation of $\mathrm{GL}_2(\mathbb{A})$, and then the theory extends to $\mathrm{GL}_n$ and to every reductive group. This is the language of the Langlands program. This volume makes the translation, proves the first comparisons by the trace formula, and prepares you for X3.

**Milestone.** The Jacquet-Langlands correspondence: automorphic representations of the multiplicative group of a quaternion algebra correspond to those cuspidal automorphic representations of $\mathrm{GL}_2$ that are discrete series at the places where the algebra ramifies.

**Chapters.** 1 Tate's thesis; 2 Adelic groups and automorphic forms on $\mathrm{GL}_2$; 3 From modular forms to automorphic representations; 4 Local components and the tensor product theorem (recalled from A21); 5 Whittaker models and multiplicity one; 6 L-functions of $\mathrm{GL}_2$ and converse theorems; 7 Eisenstein series and the spectral decomposition; 8 The Selberg trace formula; 9 The Jacquet-Langlands correspondence; 10 Automorphic forms on $\mathrm{GL}_n$ and Godement-Jacquet L-functions; 11 Base change and automorphic induction, as statements; 12 The Arthur-Selberg trace formula: a first look.

**Recent research.** Ngô's proof of the fundamental lemma (2010); Arthur's endoscopic classification for classical groups (2013); the Gan-Gross-Prasad conjecture for unitary groups (Beuzart-Plessis, Liu, Zhang and Zhu, 2021); symmetric power functoriality for holomorphic modular forms (Newton and Thorne, 2021) (T17); torsion classes in the cohomology of locally symmetric spaces and their Galois representations (Scholze, 2015) (T12).

**Sources.** Bump, Automorphic Forms and Representations (1997); Gelbart, Automorphic Forms on Adele Groups (1975); Goldfeld and Hundley, Automorphic Representations and L-Functions for the General Linear Group (2011); Getz and Hahn, An Introduction to Automorphic Representations (2024).

**Mathlib.** Little support: `Mathlib/NumberTheory/NumberField/AdeleRing.lean`, `Mathlib/NumberTheory/ModularForms`, `Mathlib/MeasureTheory/Measure/Haar`.

### T16 Arithmetic of Elliptic Curves

```yaml
code: T16
title: Arithmetic of Elliptic Curves
slug: arithmetic-of-elliptic-curves
level: graduate
prereqs: [T4, T6]
pages: 400
msc: [11G, 14H]
status: planned
```

**Why read it.** T4 proves Mordell's theorem over $\mathbb{Q}$ by hand. This volume does it over every number field with Galois cohomology, and studies the groups that measure the failure of the local-global principle: the Selmer and Tate-Shafarevich groups. These are the objects of the Birch and Swinnerton-Dyer conjecture, of Iwasawa theory and of arithmetic statistics.

**Milestone.** The weak Mordell-Weil theorem through Selmer groups: for an elliptic curve $E$ over a number field $K$, the $n$-Selmer group is finite and sits in an exact sequence $0 \to E(K)/nE(K) \to \mathrm{Sel}_n(E/K) \to \text{Ш}(E/K)[n] \to 0$.

**Chapters.** 1 Weierstrass equations over any field and the j-invariant; 2 Reduction modulo $p$: good, multiplicative and additive; 3 Formal groups; 4 Elliptic curves over local fields and the Néron-Ogg-Shafarevich criterion; 5 Tate's algorithm and the conductor; 6 Galois cohomology and the weak Mordell-Weil theorem; 7 Selmer and Tate-Shafarevich groups; 8 Descent by isogeny in practice; 9 The Cassels-Tate pairing; 10 The Tate curve; 11 Complex multiplication and the main theorem of CM; 12 L-functions, Gross-Zagier and Kolyvagin: statements.

**Recent research.** The average size of 2-Selmer groups (Bhargava and Shankar, 2015) and the proof that a positive proportion of elliptic curves satisfy the rank part of the Birch and Swinnerton-Dyer conjecture (Bhargava, Skinner and Zhang, 2014) (T20); the Poonen-Rains model of Selmer groups (2012); the distribution of 2-Selmer groups in quadratic twist families and Goldfeld's conjecture for congruent numbers (Smith); elliptic curves of large rank, up to the curve of rank at least 29 of Elkies and Klagsbrun (2024).

**Sources.** Silverman, The Arithmetic of Elliptic Curves (2009); Silverman, Advanced Topics in the Arithmetic of Elliptic Curves (1994); Cassels, Lectures on Elliptic Curves (1991).

**Mathlib.** `Mathlib/AlgebraicGeometry/EllipticCurve` (`Reduction.lean`, `Jacobian`, `ModelsWithJ.lean`, `VariableChange.lean`, `LFunction.lean`), `Mathlib/RepresentationTheory/Homological/GroupCohomology`. Selmer groups are not in Mathlib.

## Research

### T9 Sieve Methods

```yaml
code: T9
title: Sieve Methods
slug: sieve-methods
level: research
prereqs: [T3]
pages: 400
msc: [11N]
status: planned
```

**Why read it.** Are there infinitely many pairs of primes at bounded distance? In 2013 Zhang proved the answer is yes, with distance at most 70 million; within a year Maynard and the Polymath project brought it to 246. This volume teaches the sieve methods behind that story, the parity barrier that still blocks the twin prime conjecture, and the new tools that pass around it.

**Milestone.** Maynard's theorem (2015): for every $m$ there is a constant $C_m$ such that infinitely many intervals of length $C_m$ contain $m + 1$ primes.

**Chapters.** 1 The sieves of Eratosthenes and Legendre; 2 Brun's sieve and the twin primes; 3 The Selberg sieve; 4 The large sieve revisited; 5 The parity problem; 6 Chen's theorem; 7 The Goldston-Pintz-Yıldırım method; 8 Zhang's theorem: primes in progressions to smooth moduli beyond $x^{1/2}$; 9 The Maynard-Tao multidimensional sieve; 10 The Polymath bounds and the limits of the method; 11 Large gaps between primes; 12 Beyond parity: primes of special forms and the Chowla conjecture.

**Recent research.** Zhang's bounded gaps theorem (2013); the multidimensional sieve of Maynard (2015) and of Tao; the Polymath8 project, which brought the bound to 246; large gaps between primes (Ford, Green, Konyagin, Maynard and Tao, 2018); primes with a missing digit (Maynard, 2019); multiplicative functions in short intervals (Matomäki and Radziwiłł, 2016) and the logarithmic two-point Chowla conjecture (Tao, 2016); the twin prime conjecture, open, and the parity barrier that blocks it.

**Sources.** Friedlander and Iwaniec, Opera de Cribro (2010); Halberstam and Richert, Sieve Methods (1974); Granville, Primes in intervals of bounded length (2015).

**Mathlib.** `Mathlib/NumberTheory/SelbergSieve.lean`, `Mathlib/NumberTheory/SmoothNumbers.lean`, `Mathlib/NumberTheory/PrimeCounting.lean`; the main theorems have little support.

### T12 Galois Representations

```yaml
code: T12
title: Galois Representations
slug: galois-representations
level: research
prereqs: [T4, T6, T7, G19]
pages: 450
msc: [11F, 11R]
status: planned
```

**Why read it.** Wiles proved Fermat's Last Theorem by showing that the Galois representations of certain elliptic curves come from modular forms. His method, modularity lifting, now proves the modularity of elliptic curves over many fields, of abelian surfaces, and of symmetric powers. This volume teaches the method and takes you to its present frontier.

**Milestone.** The modularity lifting theorem of Wiles and of Taylor and Wiles (1995), and its corollary: Fermat's Last Theorem.

**Chapters.** 1 Profinite groups and l-adic representations; 2 The representations attached to elliptic curves and modular forms; 3 Weil-Deligne representations and local conditions; 4 Mazur's deformation theory; 5 Hecke algebras and Taylor-Wiles patching; 6 Fermat's Last Theorem; 7 The modularity theorem (Breuil, Conrad, Diamond and Taylor, 2001); 8 Serre's modularity conjecture (Khare and Wintenberger); 9 Potential modularity and the Sato-Tate conjecture; 10 Galois representations attached to automorphic forms: an overview; 11 Modularity over totally real and CM fields; 12 Open problems: the Fontaine-Mazur conjecture.

**Recent research.** The proof of Serre's modularity conjecture (Khare and Wintenberger, 2009); the Sato-Tate conjecture (Barnet-Lamb, Geraghty, Harris and Taylor, 2011); modularity of elliptic curves over real quadratic fields (Freitas, Le Hung and Siksek, 2015); Galois representations for torsion classes (Scholze, 2015); modularity lifting beyond the Taylor-Wiles method (Calegari and Geraghty, 2018); potential automorphy over CM fields by Allen, Calegari, Caraiani, Gee, Helm, Le Hung, Newton, Scholze, Taylor and Thorne; modularity of abelian surfaces (Boxer, Calegari, Gee and Pilloni, 2021); modularity of elliptic curves over imaginary quadratic fields (Caraiani and Newton, 2023); new cases of the Fontaine-Mazur conjecture by Pan; the Lean formalization of Fermat's Last Theorem led by Buzzard.

**Sources.** Cornell, Silverman and Stevens (editors), Modular Forms and Fermat's Last Theorem (1997); Darmon, Diamond and Taylor, Fermat's Last Theorem (1997); Gee, Modularity lifting theorems (2022).

**Mathlib.** Little support: `Mathlib/FieldTheory/AbsoluteGaloisGroup.lean`, `Mathlib/FieldTheory/KrullTopology.lean`, `Mathlib/NumberTheory/FLT` (`Three.lean`, `Four.lean`). The Lean FLT project lives outside Mathlib.

### T13 Rational Points

```yaml
code: T13
title: Rational Points
slug: rational-points
level: research
prereqs: [T10, T12]
pages: 450
msc: [11G, 14G]
status: planned
```

**Why read it.** A curve of genus at least 2 has finitely many rational points: Faltings proved it in 1983. But how do you find them all, and why does the local-global principle fail? This volume gives the theory of heights, Faltings's theorem and its new proof by Lawrence and Venkatesh, and the methods that now find all rational points on curves that resisted for decades.

**Milestone.** Faltings's theorem (1983): a curve of genus at least 2 over a number field has only finitely many rational points.

**Chapters.** 1 Heights on projective space and Northcott's theorem; 2 The Néron-Tate height; 3 The Mordell-Weil theorem for abelian varieties; 4 Néron models; 5 Faltings's theorem: the structure of the proof; 6 The Lawrence-Venkatesh proof of Mordell's conjecture; 7 The Chabauty-Coleman method; 8 Nonabelian and quadratic Chabauty; 9 The Birch and Swinnerton-Dyer conjecture and its known cases; 10 The local-global principle and the Brauer-Manin obstruction; 11 Integral points and Siegel's theorem; 12 The Tate conjecture and a first look at Arakelov theory.

**Recent research.** A new proof of Mordell's conjecture by p-adic period maps (Lawrence and Venkatesh, 2020); quadratic Chabauty and the rational points of the cursed curve $X_s(13)$ (Balakrishnan, Dogra, Müller, Tuitman and Vonk, 2019); uniform bounds on the number of rational points (Dimitrov, Gao and Habegger, 2021; Kühne, 2021) (T21); the insufficiency of the Brauer-Manin obstruction for étale covers (Poonen, 2010); the fibration method for rational points (Harpaz and Wittenberg, 2016); Smith's proof of Goldfeld's conjecture for the congruent number family.

**Sources.** Hindry and Silverman, Diophantine Geometry: An Introduction (2000); Bombieri and Gubler, Heights in Diophantine Geometry (2006); Poonen, Rational Points on Varieties (2017).

**Mathlib.** Little support: `Mathlib/NumberTheory/Height`, `Mathlib/AlgebraicGeometry/EllipticCurve`.

### T14 p-adic Hodge Theory

```yaml
code: T14
title: p-adic Hodge Theory
slug: p-adic-hodge-theory
level: research
prereqs: [T12]
pages: 450
msc: [11S, 14F, 14G]
status: planned
```

**Why read it.** The p-adic Galois representations that come from geometry have a special shape, which Fontaine described with his period rings. Scholze's perfectoid spaces turned that theory into a new geometry, which proved the direct summand conjecture (A27), the local Langlands correspondence anew, and many cases of modularity. This volume goes from Tate's first decomposition to prismatic cohomology.

**Milestone.** The theorem of Colmez and Fontaine (2000): weakly admissible filtered $\varphi$-modules are admissible, so they correspond exactly to crystalline representations.

**Chapters.** 1 Tate's Hodge-Tate decomposition; 2 Fontaine's period rings; 3 De Rham, crystalline and semistable representations; 4 Weakly admissible implies admissible; 5 The comparison theorems (Faltings, Tsuji); 6 Perfectoid fields and tilting; 7 Perfectoid spaces; 8 The Fargues-Fontaine curve; 9 Prismatic cohomology; 10 A first look at the p-adic Langlands correspondence for $\mathrm{GL}_2(\mathbb{Q}_p)$.

**Recent research.** Perfectoid spaces (Scholze, 2012); the Fargues-Fontaine curve (2018); integral p-adic Hodge theory (Bhatt, Morrow and Scholze, 2018 and 2019); prisms and prismatic cohomology (Bhatt and Scholze, 2022) and the prismatization of Drinfeld and of Bhatt and Lurie; the geometrization of the local Langlands correspondence (Fargues and Scholze, 2021); the p-adic Langlands correspondence for $\mathrm{GL}_2(\mathbb{Q}_p)$ (Colmez, 2010) and the categorical form of Emerton, Gee and Hellmann.

**Sources.** Brinon and Conrad, CMI Summer School notes on p-adic Hodge theory (2009); Fontaine and Ouyang, Theory of p-adic Galois Representations (draft); Scholze and Weinstein, Berkeley Lectures on p-adic Geometry (2020).

**Mathlib.** `Mathlib/RingTheory/Perfectoid` (`FontaineTheta.lean`, `BDeRham.lean`, `Untilt.lean`), `Mathlib/RingTheory/WittVector`, `Mathlib/NumberTheory/Padics`.

### T15 Iwasawa Theory

```yaml
code: T15
title: Iwasawa Theory
slug: iwasawa-theory
level: research
prereqs: [T12, T16]
pages: 400
msc: [11R, 11G]
status: planned
```

**Why read it.** Class numbers in a tower of cyclotomic fields grow by a strict rule, and their p-parts are controlled by a p-adic L-function. The main conjecture says that an algebraic object, a Selmer group, and an analytic one, a p-adic L-function, carry the same information. This volume proves it for $\mathbb{Q}$ and takes you to the Euler systems that attack the Birch and Swinnerton-Dyer conjecture.

**Milestone.** The main conjecture of Iwasawa theory for $\mathbb{Q}$ (Mazur and Wiles, 1984): the characteristic ideal of the unramified Iwasawa module equals the ideal of the Kubota-Leopoldt p-adic L-function.

**Chapters.** 1 $\mathbb{Z}_p$-extensions; 2 The Iwasawa algebra and its modules; 3 Iwasawa's growth formula for class numbers; 4 The Kubota-Leopoldt p-adic L-function; 5 The main conjecture; 6 The proof of Mazur and Wiles, in outline; 7 Euler systems (Kolyvagin, Rubin); 8 Iwasawa theory of elliptic curves; 9 The Ferrero-Washington theorem; 10 The main conjecture for elliptic curves (Kato; Skinner and Urban).

**Recent research.** The Iwasawa main conjecture for $\mathrm{GL}_2$ (Skinner and Urban, 2014); Euler systems for Rankin-Selberg convolutions (Kings, Loeffler and Zerbes, 2017) and for $\mathrm{GSp}_4$ (Loeffler and Zerbes), with new cases of the Birch and Swinnerton-Dyer conjecture for abelian surfaces; the Gross-Stark conjecture (Dasgupta, Kakde and Ventullo, 2018); Bhargava, Skinner and Zhang's use of the main conjecture to prove BSD for a positive proportion of curves (2014); the vanishing of the $\mu$-invariant for elliptic curves, open.

**Sources.** Washington, Introduction to Cyclotomic Fields (1997); Coates and Sujatha, Cyclotomic Fields and Zeta Values (2006); Rubin, Euler Systems (2000).

**Mathlib.** Little support: `Mathlib/NumberTheory/Cyclotomic`, `Mathlib/NumberTheory/Padics`, `Mathlib/RingTheory/PowerSeries`.

### T17 Automorphic L-Functions

```yaml
code: T17
title: Automorphic L-Functions
slug: automorphic-l-functions
level: research
prereqs: [T11]
pages: 450
msc: [11F, 11M]
status: planned
```

**Why read it.** Every automorphic representation has an L-function, and almost every open problem of the Langlands program is a statement about one: its analytic continuation, its size on the critical line, the location of its zeros. This volume builds the methods that construct these L-functions and the methods that bound them, from Rankin-Selberg to the subconvexity bounds of the last fifteen years.

**Milestone.** The subconvexity theorem of Michel and Venkatesh (2010): the L-functions of automorphic representations of $\mathrm{GL}_2$ and of $\mathrm{GL}_2 \times \mathrm{GL}_2$ over a number field satisfy a bound strictly below the convexity bound, uniformly in all aspects.

**Chapters.** 1 L-functions of automorphic representations: what is expected; 2 Rankin-Selberg integrals for $\mathrm{GL}_n \times \mathrm{GL}_m$; 3 The Langlands-Shahidi method; 4 Converse theorems of Cogdell and Piatetski-Shapiro; 5 Functoriality: symmetric square, cube and fourth power; 6 Bounds toward the Ramanujan conjecture; 7 The convexity bound and the subconvexity problem; 8 Amplification and moments; 9 Subconvexity for $\mathrm{GL}_2$ by periods; 10 Subconvexity for $\mathrm{GL}_3$ and $\mathrm{GL}_n$; 11 Symmetric power functoriality for modular forms; 12 Quantum unique ergodicity and open problems.

**Recent research.** Subconvexity for $\mathrm{GL}_2$ over number fields (Michel and Venkatesh, 2010); quantum unique ergodicity for holomorphic Hecke eigenforms (Holowinsky and Soundararajan, 2010); subconvexity for $\mathrm{GL}_3$ by the delta method (Munshi) and for standard L-functions of $\mathrm{GL}_n$ in the spectral aspect (Nelson); symmetric power functoriality for holomorphic modular forms (Newton and Thorne, 2021); the bound 7/64 toward Ramanujan (Kim and Sarnak), still the best for $\mathrm{GL}_2$ over $\mathbb{Q}$; functoriality beyond endoscopy, open.

**Sources.** Iwaniec and Kowalski, Analytic Number Theory (2004); Cogdell, Kim and Murty, Lectures on Automorphic L-functions (2004); Shahidi, Eisenstein Series and Automorphic L-Functions (2010).

**Mathlib.** Little support: `Mathlib/NumberTheory/LSeries`, `Mathlib/NumberTheory/ModularForms/LFunction.lean`.

### T18 The Riemann Zeta Function

```yaml
code: T18
title: The Riemann Zeta Function
slug: riemann-zeta-function
level: research
prereqs: [T3, P9]
pages: 400
msc: [11M]
status: planned
```

**Why read it.** As of December 2026 no refereed proof is known of the Riemann hypothesis, and a preprint of OpenAI of that month claims one. Much is known about the zeta function: how many zeros lie on the critical line, how large $|\zeta(1/2 + it)|$ can be, and why its zeros repel like the eigenvalues of random matrices. This volume brings you to the results of the last decade, which join analytic number theory with probability.

**Milestone.** Selberg's central limit theorem: as $t$ ranges over $[T, 2T]$, the quantity $\log|\zeta(1/2 + it)| / \sqrt{\tfrac{1}{2} \log\log T}$ tends in distribution to a standard Gaussian.

**Chapters.** 1 The zeta function revisited; 2 Counting zeros and the Riemann-von Mangoldt formula; 3 Zeros on the critical line: Hardy, Selberg, Levinson; 4 Zero-density estimates; 5 Large values of Dirichlet polynomials and the Guth-Maynard bound; 6 Moments: Hardy-Littlewood, Ingham and the conjectures; 7 Random matrix models: Montgomery's pair correlation and Keating-Snaith; 8 Conditional bounds for moments; 9 Selberg's central limit theorem; 10 Maxima in short intervals and the Fyodorov-Hiary-Keating conjecture; 11 The de Bruijn-Newman constant; 12 Universality and the Lindelöf hypothesis.

**Recent research.** A new large value estimate for Dirichlet polynomials and the improved zero-density bound of Guth and Maynard (2024); the proof that the de Bruijn-Newman constant is non-negative (Rodgers and Tao, 2020); sharp conditional bounds for moments (Soundararajan, 2009; Harper, 2013); the Fyodorov-Hiary-Keating conjecture on maxima in short intervals (Arguin, Bourgade and Radziwiłł); more than five twelfths of the zeros on the critical line (Pratt, Robles, Zaharescu and Zeindler, 2020); the verification of the Riemann hypothesis up to height $3 \cdot 10^{12}$ (Platt and Trudgian, 2021).

**Sources.** Titchmarsh, The Theory of the Riemann Zeta-Function (1986); Ivić, The Riemann Zeta-Function (1985); Montgomery and Vaughan, Multiplicative Number Theory I (2007).

**Mathlib.** `Mathlib/NumberTheory/LSeries` (`RiemannZeta.lean`, `HardyZ.lean`, `RiemannZetaLogDeriv.lean`, `ZetaZeros.lean`), `Mathlib/NumberTheory/ZetaValues.lean`. The theorems on zeros and moments have little support.

### T19 The Circle Method

```yaml
code: T19
title: The Circle Method
slug: circle-method
level: research
prereqs: [T3, N13]
pages: 400
msc: [11P, 11L, 11D]
status: planned
```

**Why read it.** Is every odd number above 5 a sum of three primes? Is every large number a sum of a bounded number of $k$-th powers? Hardy and Littlewood answered such questions by Fourier analysis on the circle. The method was transformed in 2016 when decoupling, a tool from harmonic analysis, proved Vinogradov's mean value conjecture. This volume teaches the method and that turn.

**Milestone.** The theorem of Bourgain, Demeter and Guth (2016): the main conjecture in Vinogradov's mean value theorem holds in every degree.

**Chapters.** 1 Waring's problem and the Hardy-Littlewood method; 2 Weyl sums and Weyl differencing; 3 Major arcs and the singular series; 4 Vinogradov's three primes theorem; 5 Vinogradov's mean value theorem: the classical bounds; 6 Efficient congruencing; 7 Decoupling for the moment curve; 8 Waring's problem today; 9 Forms in many variables and Birch's theorem; 10 The delta method and quadratic forms in four variables; 11 Helfgott's proof of the ternary Goldbach conjecture; 12 Counting rational points on hypersurfaces.

**Recent research.** The main conjecture in Vinogradov's mean value theorem, by decoupling (Bourgain, Demeter and Guth, 2016) and, for degree 3 and then all degrees, by efficient congruencing (Wooley); the ternary Goldbach conjecture (Helfgott, 2013); quadratic forms and systems of forms in many variables (Myerson); cubic forms in 14 variables (Heath-Brown, 2007); the dimension growth conjecture for rational points on hypersurfaces; the binary Goldbach conjecture, open.

**Sources.** Vaughan, The Hardy-Littlewood Method (1997); Davenport, Analytic Methods for Diophantine Equations and Diophantine Inequalities (2005); Browning, Quantitative Arithmetic of Projective Varieties (2009).

**Mathlib.** Little support: `Mathlib/Analysis/Fourier`, `Mathlib/NumberTheory/SumFourSquares.lean`.

### T20 Arithmetic Statistics

```yaml
code: T20
title: Arithmetic Statistics
slug: arithmetic-statistics
level: research
prereqs: [T16, P1]
pages: 400
msc: [11R, 11G, 11H, 12F]
status: planned
```

**Why read it.** What is the average rank of an elliptic curve? How often is the class group of a quadratic field divisible by 3? How many number fields have a given Galois group and bounded discriminant? Bhargava's geometry-of-numbers methods answered questions of this kind that had been open for decades. This volume teaches the methods, the heuristics, and the inverse Galois problem.

**Milestone.** The theorem of Bhargava and Shankar (2015): the average size of the 2-Selmer group of elliptic curves over $\mathbb{Q}$, ordered by height, is 3; hence their average rank is less than 1.5.

**Chapters.** 1 Counting cubic fields: the Davenport-Heilbronn theorem; 2 Prehomogeneous vector spaces and the geometry of numbers; 3 Bhargava's parametrizations of rings of rank 3, 4 and 5; 4 Counting quartic and quintic fields; 5 The Cohen-Lenstra heuristics; 6 Function field analogues and Hurwitz spaces; 7 The average size of Selmer groups; 8 The Birch and Swinnerton-Dyer conjecture for a positive proportion of curves; 9 The Poonen-Rains model; 10 Hilbert's irreducibility theorem and the inverse Galois problem; 11 Malle's conjecture and its counterexample; 12 Open problems: the average rank and the minimalist conjecture.

**Recent research.** The average size of 2-Selmer, 3-Selmer and 5-Selmer groups (Bhargava and Shankar); the rank part of the Birch and Swinnerton-Dyer conjecture for a positive proportion of curves (Bhargava, Skinner and Zhang, 2014); the second main term in the Davenport-Heilbronn theorem (Bhargava, Shankar and Tsimerman, 2013); the Poonen-Rains model (2012); the Cohen-Lenstra heuristics over function fields by homological stability of Hurwitz spaces (Ellenberg, Venkatesh and Westerland, 2016); Klüners's counterexample to Malle's conjecture (2005); the inverse Galois problem for every finite group, open.

**Sources.** Serre, Topics in Galois Theory (2008); Malle and Matzat, Inverse Galois Theory (2018); Bhargava, Higher composition laws I to IV (2004 to 2008).

**Mathlib.** Little support: `Mathlib/NumberTheory/NumberField/Discriminant`, `Mathlib/MeasureTheory/Group/GeometryOfNumbers.lean`, `Mathlib/FieldTheory/Galois`.

### T21 Heights and Unlikely Intersections

```yaml
code: T21
title: Heights and Unlikely Intersections
slug: heights-unlikely-intersections
level: research
prereqs: [T8, T10]
pages: 400
msc: [11G, 14G, 11J, 37P]
status: planned
```

**Why read it.** A curve inside its Jacobian meets the torsion points only finitely often; points of small height are few and spread out evenly. Such statements, in which a coincidence is rare unless geometry forces it, are now proved by heights and equidistribution, and give uniform bounds for the rational points of curves. This volume treats the height side of the field; the o-minimal side, with the André-Oort conjecture, is F18 on shelf F.

**Milestone.** The Bogomolov conjecture (Ullmo; Zhang, 1998): a curve of genus at least 2 in its Jacobian contains only finitely many points of Néron-Tate height below some $\varepsilon > 0$.

**Chapters.** 1 Weil heights and Northcott's theorem; 2 Lehmer's problem and Dobrowolski's bound; 3 Canonical heights on abelian varieties; 4 The Manin-Mumford conjecture and Raynaud's theorem; 5 Adelic metrics and arithmetic intersection; 6 Equidistribution of small points; 7 The Bogomolov conjecture; 8 Torsion points in families: Masser and Zannier; 9 Unlikely intersections in tori; 10 Arithmetic dynamics: canonical heights and preperiodic points; 11 Uniform bounds for rational points; 12 The Zilber-Pink conjecture.

**Recent research.** Uniformity in the Mordell conjecture (Dimitrov, Gao and Habegger, 2021) and Kühne's equidistribution theorem (2021), extended to uniform Mordell-Lang by Gao, Ge and Kühne; simultaneous torsion in the Legendre family and its generalizations (Masser and Zannier); unlikely intersections in arithmetic dynamics (Baker and DeMarco, 2011); uniform Manin-Mumford for a family of genus 2 curves (DeMarco, Krieger and Ye, 2020); adelic line bundles on quasi-projective varieties (Yuan and Zhang). As of December 2026 no refereed proof is known of the Zilber-Pink conjecture. Preprints of OpenAI claim it for abelian varieties (September 2026) and for complex mixed Shimura varieties (December 2026).

**Sources.** Bombieri and Gubler, Heights in Diophantine Geometry (2006); Zannier, Some Problems of Unlikely Intersections in Arithmetic and Geometry (2012); Silverman, The Arithmetic of Dynamical Systems (2007).

**Mathlib.** Little support: `Mathlib/NumberTheory/Height`, `Mathlib/AlgebraicGeometry/EllipticCurve`.

### T22 Transcendence and Periods

```yaml
code: T22
title: Transcendence and Periods
slug: transcendence-and-periods
level: research
prereqs: [T8, G14]
pages: 400
msc: [11J, 11M, 14F]
status: planned
```

**Why read it.** Is $\zeta(5)$ irrational? Is $\pi + e$? As of December 2026 no refereed proof is known, and preprints of OpenAI of that month claim that both are. A period is an integral of an algebraic form over an algebraic domain; the conjectures of Grothendieck and of Kontsevich and Zagier say that every algebraic relation among periods comes from geometry. This volume gives the methods that prove irrationality and transcendence, and the motivic theory that predicts the answers.

**Milestone.** The theorem of Ball and Rivoal (2001): infinitely many of the values $\zeta(3), \zeta(5), \zeta(7), \dots$ are irrational.

**Chapters.** 1 Periods in the sense of Kontsevich and Zagier; 2 Siegel E-functions and the Siegel-Shidlovskii theorem; 3 The Schneider-Lang criterion; 4 Wüstholz's analytic subgroup theorem; 5 Transcendence of periods of elliptic curves and abelian varieties; 6 Apéry's theorem on $\zeta(3)$; 7 The Ball-Rivoal theorem; 8 Multiple zeta values and their relations; 9 Mixed Tate motives and Brown's theorem; 10 Arithmetic holonomy bounds; 11 Grothendieck's period conjecture; 12 Schanuel's conjecture and what follows from it.

**Recent research.** Brown's theorem that the motivic multiple zeta values are spanned by those with arguments 2 and 3 (2012); many odd zeta values are irrational (Fischler, Sprang and Zudilin, 2019); the unbounded denominators theorem (Calegari, Dimitrov and Tang, 2021) and their proof of the linear independence of $1$, $\zeta(2)$ and $L(2, \chi_{-3})$ (2024) by arithmetic holonomy bounds; Ayoub's work on a function field form of the Kontsevich-Zagier conjecture; the theory of Nori motives and their periods (Huber and Müller-Stach, 2017). As of December 2026 no refereed proof is known that $\zeta(5)$ is irrational. Preprints of OpenAI of that month claim that $\pi$ and the odd zeta values are algebraically independent, and claim Schanuel's conjecture (`openai2026j`).

**Sources.** Baker and Wüstholz, Logarithmic Forms and Diophantine Geometry (2007); Huber and Müller-Stach, Periods and Nori Motives (2017); Waldschmidt, Diophantine Approximation on Linear Algebraic Groups (2000).

**Mathlib.** Little support: `Mathlib/NumberTheory/Transcendental` (`Liouville`, `Lindemann`), `Mathlib/NumberTheory/ZetaValues.lean`, `Mathlib/NumberTheory/LSeries/HurwitzZetaValues.lean`.

## Coverage

| MSC2020 class | Graduate volumes | Research volumes |
| --- | --- | --- |
| 11 Number theory | T3 (11M, 11N), T5 (11S), T6 (11R, 11S), T7 (11F), T8 (11J), T10 (11G), T11 (11F), T16 (11G) | T9 (11N), T12 (11F, 11R), T13 (11G), T14 (11S), T15 (11R, 11G), T17 (11F, 11M), T18 (11M), T19 (11P, 11L, 11D), T20 (11R, 11H), T21 (11G, 11J), T22 (11J, 11M) |
| 12 Field theory and polynomials | T5 (12J), T6 (12G) | T20 (12F) |

Weak spots. In class 11, the computational side (11Y) has only T1 chapter 11 and the elliptic curve chapters of T4; there is no volume on computational number theory. Function field arithmetic (11R58, 11G09, Drinfeld modules) has no volume of its own; it appears in T5 chapter 10, T20 chapter 6 and X3. In class 12, differential and difference algebra (12H) and real fields (12D) have no volume; 12E and 12F at undergraduate level are in A5.

## Changes from the first roadmap

1. **Re-levelled to undergraduate.** T1 (old level 2) is year 2. T4 (old level 3) is year 3, because it needs A5, a year 3 volume. T2 (old level 3) is year 4, because it needs A7, a year 4 volume.
2. **Re-levelled to graduate.** T3 Analytic Number Theory (old level 3) becomes graduate: it ends with the large sieve and the Bombieri-Vinogradov theorem, graduate material at strong universities, and T7 and T9 rest on it. T5 to T8 (old level 4) are graduate. T10 Abelian Varieties and T11 Automorphic Forms move down from level 5 to graduate: both are standard second-year graduate courses, and the research volumes T13 and T17 now sit on them.
3. **Kept at research.** T9, T12, T13, T14 and T15. T13 is retitled from "Arithmetic Geometry" to "Rational Points", a specific field: it adds Chabauty, quadratic Chabauty and the Lawrence-Venkatesh proof. T15 now also takes T16 as a prerequisite, for Selmer groups. T11 now takes A21 (the local theory) as a prerequisite and recalls its results in chapter 4.
4. **New graduate volume.** T16 Arithmetic of Elliptic Curves: the old map jumped from T4 (undergraduate) to the research volumes T13 and T15 without the standard graduate course on Selmer groups, formal groups and reduction.
5. **New research volumes.** T17 Automorphic L-Functions (automorphic forms and Langlands for $\mathrm{GL}_n$, analytic side); T18 The Riemann Zeta Function; T19 The Circle Method (11P had no volume); T20 Arithmetic Statistics (Bhargava's methods, and 12F at research level); T21 Heights and Unlikely Intersections; T22 Transcendence and Periods.
6. **No merge, split or drop.** Every code of the first roadmap (T1 to T15) is kept.
7. **Choices of field.** p-adic Hodge theory and perfectoid methods stay on T (T14), as in the first roadmap; A27 uses them for commutative algebra. Additive and arithmetic combinatorics stays on D (D8): its methods (Fourier analysis on groups, regularity, Gowers norms) are combinatorial, and D8 already holds Green-Tao; T19 takes the classical additive problems that the circle method solves. The Langlands program as a whole stays on X3; T17 holds only the analytic theory of L-functions. Homogeneous dynamics and its use for Littlewood and Oppenheim stays on X8. Periods appear in X9 chapter 10, which recalls T22. For unlikely intersections, shelf F has the research volume F18 O-Minimality and Diophantine Geometry (Pila-Wilkie, André-Oort, Ax-Schanuel). T21 was planned to cover those topics, but more than a third of its concepts would then have a home there (rule 2). So T21 takes the height and equidistribution side, and Ax-Schanuel is left out of T22.
8. **No high school volume.** The roadmap README says shelf T may start at level high, with an olympiad volume. I did not add one, for three reasons. First, its core concepts already have homes. Divisibility, gcd, Euclid, Bézout, primes, the fundamental theorem of arithmetic, congruences, Fermat, Euler and the Chinese remainder theorem are in F1, whose plan in 05_year_one.md is fixed. Orders, primitive roots, quadratic residues, Pell's equation and sums of squares are in T1. That is far more than a third of the volume, so by D5 and growth rule 2 it would be chapters, not a volume. Second, it could not become the home of those concepts, because F1 is a year 1 volume and cannot take a T prerequisite. Third, the learner loses nothing: T1 needs only F1, so a strong high school student can read F1 and then T1, whose last chapter gives the olympiad methods (orders, lifting the exponent, Vieta jumping, Zsigmondy). If the editor wants a high level T volume, congruences must first move from F1 to a high level volume, and F1's plan must change. That is a change to 05_year_one.md, outside this file.
9. **Edges that break the old Rule G1** (shelf order F, A, N, G, T, D, P, C, X at the same level). This file checks levels and acyclicity instead. All prerequisites of T at the same level come from earlier shelves (A, N, G), so no T edge breaks G1. The edges into T from shelf A that do break it are listed in A-algebra.md (A21 needs T5, A27 needs T14).
10. **Budgets from the written volumes (2026-12-25).** The budget here is now the budget in `volume.yaml`: T5 510 (was 400), T8 390 (was 350).
11. **The plan of T6 (2026-12-31).** The plan ([113_t6.md](../113_t6.md)) has twelve chapters in place of eleven, in another order. Tate cohomology comes first (Chapter 1), since every later chapter uses it, and the class formation gets a chapter of its own (Chapter 2). The Brauer group of a local field moves to Chapter 3, before local class field theory, and the Brauer group of a number field is Chapter 11. The global theory is cut into three chapters by the steps of its proof: the cohomology of the ideles with the two inequalities (Chapter 7), Artin reciprocity (Chapter 8) and the existence theorem (Chapter 9). Chapter 12 proves local Tate duality and states the Poitou-Tate sequence. The budget is 480 pages (was 450). The sources add the works that the plan uses: Milne's Arithmetic Duality Theorems, Neukirch, Serre's Local Fields and Cox. The prerequisites and the milestone stay.
