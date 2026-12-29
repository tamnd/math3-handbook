# Shelf F: Foundations

Shelf F holds the language and the ground of all other shelves: proof, logic, sets, computability, categories, type theory, formal mathematics in Lean, and the history of mathematics. It is ordered by level. The undergraduate volumes (F1 to F7) teach the tools that every later volume uses: F1 teaches proof, F2 and F3 logic and sets, F4 Lean, F5 computability and incompleteness, F6 category theory, F7 type theory. The graduate volumes (F8 to F14) are the core of each branch of mathematical logic and of category theory, and the history of mathematics to 1900. The research volumes (F15 to F25) are research fields as they stand in 2026: two in set theory, two in model theory, two in computability, one in proof theory, one in univalent foundations, one in formalized mathematics, one in tensor categories, and one in the history of modern mathematics. The research of higher categories and of categorical methods across shelves is on shelf X (X1, X7, X12).

## Summary

| Code | Title | Level | Year | Prerequisites | Pages |
| --- | --- | --- | --- | --- | --- |
| F1 | Proofs | undergraduate | 1 | S24 | 363 |
| F2 | Logic | undergraduate | 2 | F1 | 400 |
| F3 | Set Theory | undergraduate | 2 | F1 | 350 |
| F4 | Formal Mathematics | undergraduate | 2 | F1, A1 | 367 |
| F5 | Computability | undergraduate | 3 | F2 | 400 |
| F6 | Category Theory | undergraduate | 3 | A4, G1 | 450 |
| F7 | Type Theory | undergraduate | 3 | F2, F4 | 435 |
| F8 | Model Theory | graduate | | F2, F3, A5 | 450 |
| F9 | Forcing | graduate | | F2, G1 | 510 |
| F10 | Topos Theory | graduate | | F2, F6 | 400 |
| F11 | Homotopy Type Theory | graduate | | F7, G5 | 450 |
| F12 | History of Mathematics | graduate | | A5, N5, G2 | 450 |
| F13 | Proof Theory | graduate | | F3, F5, F7 | 525 |
| F14 | Monoidal Categories | graduate | | F6, A8 | 474 |
| F15 | History of Modern Mathematics | research | | F12, F5, F6 | 400 |
| F16 | Large Cardinals and Inner Models | research | | F9 | 450 |
| F17 | Descriptive Set Theory and Borel Combinatorics | research | | F9, D3, N16 | 400 |
| F18 | O-Minimality and Diophantine Geometry | research | | F8, G7, T7 | 400 |
| F19 | Stability and Neostability | research | | F8, D7 | 400 |
| F20 | Reverse Mathematics | research | | F13, G1 | 400 |
| F21 | Algorithmic Randomness | research | | F5, P3 | 350 |
| F22 | Proof Mining | research | | F13, N7 | 350 |
| F23 | Univalent Foundations | research | | F10, F11, G10 | 400 |
| F24 | Large-Scale Formalization | research | | F7, A10 | 400 |
| F25 | Tensor Categories | research | | F14, A9 | 400 |

Totals: 25 volumes, 10,374 pages; by level: undergraduate 7 volumes, 2,765 pages (year 1: 1 volume, 363 pages; year 2: 3 volumes, 1,117 pages; year 3: 3 volumes, 1,285 pages); graduate 7 volumes, 3,259 pages; research 11 volumes, 4,350 pages.

## Undergraduate

### F1 Proofs

```yaml
code: F1
title: Proofs
slug: proofs
level: undergraduate
year: 1
prereqs: [S24]
pages: 363
msc: [03B, 03E]
status: released
```

**Why read it.** Every later volume of Math 3.0 speaks in proofs, and this volume teaches you to read them line by line and to write your own. You also write your first short proofs that a computer checks, in Lean.

**Milestone.** Cantor's theorem (no set maps onto its power set) and the Schröder-Bernstein theorem, proved in prose and read in Lean, with the reader able to write a Lean proof of five to ten lines.

**Chapters.** See 05_year_one.md.

**Sources.** Velleman, How to Prove It (2019); Hammack, Book of Proof (2018); Avigad, Lewis and van Doorn, Logic and Proof (online).

**Mathlib.** `Mathlib/Logic`, `Mathlib/Order`, `Mathlib/Data/Set`, `Mathlib/SetTheory/Cardinal`; the Mathlib names of each chapter are in 05_year_one.md.

### F2 Logic

```yaml
code: F2
title: Logic
slug: logic
level: undergraduate
year: 2
prereqs: [F1]
pages: 400
msc: [03B, 03C]
status: released
```

**Why read it.** F1 used logic; this volume makes logic itself the object of study. You learn what a proof is as a mathematical object, and why every consistent first-order theory has a model, a fact that gives nonstandard numbers and infinitesimals with no extra cost.

**Milestone.** Gödel's completeness theorem: a first-order theory is consistent if and only if it has a model; with its corollaries, the compactness theorem and the Löwenheim-Skolem theorems.

**Chapters.** 1 Propositional formulas and truth tables; 2 Normal forms, Boolean algebras and the satisfiability problem; 3 Natural deduction for propositional logic; 4 Soundness and completeness for propositional logic; 5 First-order languages and structures; 6 Natural deduction for first-order logic; 7 Gödel's completeness theorem by Henkin's method; 8 Compactness and the Löwenheim-Skolem theorems; 9 Definable sets, theories and interpretations; 10 Peano arithmetic and its nonstandard models; 11 A statement of the incompleteness theorems, with the road to F5.

**Sources.** Enderton, A Mathematical Introduction to Logic (2001); van Dalen, Logic and Structure (2013); Ebbinghaus, Flum and Thomas, Mathematical Logic (2021).

**Mathlib.** `Mathlib/ModelTheory` (`Syntax.lean`, `Semantics.lean`, `Satisfiability.lean` with `FirstOrder.Language.Theory.isSatisfiable_iff_isFinitelySatisfiable` and the Löwenheim-Skolem theorems `exists_elementaryEmbedding_card_eq`), `Mathlib/Order/BooleanAlgebra`. Mathlib proves compactness through ultraproducts and has no deductive calculus; the proof system of chapters 3 and 6 and the completeness theorem are new work in math3-lean.

### F3 Set Theory

```yaml
code: F3
title: Set Theory
slug: set-theory
level: undergraduate
year: 2
prereqs: [F1]
pages: 350
msc: [03E]
status: released
```

**Why read it.** Every object of mathematics can be built from sets by a short list of axioms, and this volume shows how. You learn to count past infinity with ordinals, to compare infinite sizes with cardinals, and to know when a proof uses the axiom of choice.

**Milestone.** The arithmetic of infinite cardinals under the axiom of choice: $\kappa \cdot \kappa = \kappa$ for every infinite cardinal $\kappa$, and König's theorem $\kappa < \kappa^{\operatorname{cf} \kappa}$, which shows that $2^{\aleph_0} \neq \aleph_\omega$.

**Chapters.** 1 The paradoxes and the axioms of ZFC; 2 Relations, functions and the natural numbers inside ZFC; 3 Well-orders and ordinals; 4 Transfinite induction and recursion; 5 Ordinal arithmetic and the Cantor normal form; 6 Cardinals and the cardinality of products and unions; 7 The axiom of choice, Zorn's lemma and the well-ordering theorem; 8 Cofinality, regular cardinals and König's theorem; 9 Filters, ultrafilters, clubs and Fodor's lemma; 10 The cumulative hierarchy and the reflection principle; 11 Sets in Lean: types, `Set`, `Cardinal`, `Ordinal` and `ZFSet`.

**Sources.** Enderton, Elements of Set Theory (1977); Kunen, Set Theory (2011), part I; Hrbacek and Jech, Introduction to Set Theory (1999).

**Mathlib.** `Mathlib/SetTheory/Cardinal` (`Cardinal.mul_eq_self`, `Cardinal.lt_power_cof_ord`, `Regular.lean`, `Cofinality`), `Mathlib/SetTheory/Ordinal` (`CantorNormalForm.lean`, `Arithmetic.lean`), `Mathlib/SetTheory/ZFC` (`ZFSet`, `Class.lean`, `Rank.lean`, `VonNeumann.lean`), `Mathlib/Order/Zorn.lean`, `Mathlib/Order/Filter`.

### F4 Formal Mathematics

```yaml
code: F4
title: Formal Mathematics
slug: formal-mathematics
level: undergraduate
year: 2
prereqs: [F1, A1]
pages: 367
msc: [03B, 68V]
status: released
```

**Why read it.** Every theorem of Math 3.0 has a Lean twin, and this volume makes you able to read, change and write them. You learn to state mathematics so that a machine checks it, to find what Mathlib already knows, and to take part in a formal project.

**Milestone.** A chapter of A1 formalized end to end by the reader, from the definitions to the rank-nullity theorem, in the style of math3-lean.

**Chapters.** 1 Lean 4, the editor and the infoview; 2 Terms, types and propositions; 3 Tactic proofs and term proofs; 4 Structures, classes and instances; 5 The layout and the naming conventions of Mathlib; 6 Finding lemmas: `exact?`, `apply?`, Loogle and the documentation; 7 Automation: `simp`, `ring`, `linarith`, `omega`, `positivity`, `aesop`; 8 Sets, functions and quotients in Lean; 9 Formalizing a chapter of A1 end to end; 10 Large projects and blueprints: the liquid tensor experiment, the PFR project and the FLT project; 11 How math3-lean is built, linked to the book and checked.

**Sources.** Avigad, de Moura, Kong and Ullrich, Theorem Proving in Lean 4 (online); Avigad and Massot, Mathematics in Lean (online); Macbeth, The Mechanics of Proof (online, 2023).

**Mathlib.** `Mathlib/Tactic`, `Mathlib/Logic`, `Mathlib/LinearAlgebra` (`Mathlib/LinearAlgebra/Dimension` for rank-nullity), `Mathlib/Data`; the volume is a guide to the library as a whole.

### F5 Computability

```yaml
code: F5
title: Computability
slug: computability
level: undergraduate
year: 3
prereqs: [F2]
pages: 400
msc: [03D, 68Q]
status: released
```

**Why read it.** Some problems have no algorithm, and this volume proves it. You learn why no program decides whether programs halt, why no consistent theory of arithmetic proves all truths, and why no algorithm decides whether a polynomial equation has an integer solution.

**Milestone.** The theorem of Matiyasevich, Robinson, Davis and Putnam: every computably enumerable set is Diophantine, so Hilbert's tenth problem has no algorithm (Matiyasevich, 1970).

**Chapters.** 1 What an algorithm is; 2 Turing machines; 3 Primitive recursive functions and the Ackermann function; 4 Partial recursive functions and the Church-Turing thesis; 5 The lambda calculus as a model of computation; 6 Universal machines and the halting problem; 7 Reductions and Rice's theorem; 8 Computably enumerable sets and the recursion theorem; 9 Gödel's incompleteness theorems; 10 The arithmetical hierarchy; 11 Turing degrees and the priority method of Friedberg and Muchnik; 12 Kolmogorov complexity; 13 Hilbert's tenth problem.

**Sources.** Cutland, Computability (1980); Soare, Turing Computability (2016); Smith, An Introduction to Gödel's Theorems (2013).

**Mathlib.** `Mathlib/Computability` (`TuringMachine`, `Primrec`, `Partrec.lean`, `PartrecCode.lean`, `Halting.lean` with `ComputablePred.rice`, `Ackermann.lean`, `RE.lean`, `Reduce.lean`, `TuringDegree.lean`), `Mathlib/Logic/Godel/GodelBetaFunction.lean`, `Mathlib/NumberTheory/Dioph.lean` and `Mathlib/NumberTheory/PellMatiyasevic.lean` (exponentiation is Diophantine). The incompleteness theorems and the full MRDP theorem are new work in math3-lean.

### F6 Category Theory

```yaml
code: F6
title: Category Theory
slug: category-theory
level: undergraduate
year: 3
prereqs: [A4, G1]
pages: 450
msc: [18A, 18C, 18E]
status: released
```

**Why read it.** The same constructions return in algebra, topology and logic: products, quotients, free objects, duals. Category theory names them once, so you prove a fact once and use it everywhere; it is the language of A10, G13 and most of research mathematics.

**Milestone.** Freyd's general adjoint functor theorem, with its uses: free groups, abelianization and the Stone-Čech compactification as left adjoints.

**Chapters.** 1 Categories from groups, rings, spaces and orders; 2 Functors and natural transformations; 3 Equivalences of categories; 4 The Yoneda lemma; 5 Limits and colimits; 6 Adjunctions; 7 The adjoint functor theorems; 8 Monads and their algebras; 9 Additive and abelian categories; 10 Monoidal and cartesian closed categories; 11 Kan extensions; 12 Presheaves and sheaves on a topological space; 13 Category theory in Mathlib.

**Sources.** Mac Lane, Categories for the Working Mathematician (1998); Riehl, Category Theory in Context (2016); Leinster, Basic Category Theory (2014).

**Mathlib.** `Mathlib/CategoryTheory` (`Yoneda.lean`, `Limits`, `Adjunction` with `Adjunction/AdjointFunctorTheorems.lean`, `Monad`, `Abelian`, `Monoidal`, `Closed`, `Sites`), `Mathlib/Topology/Category`.

### F7 Type Theory

```yaml
code: F7
title: Type Theory
slug: type-theory
level: undergraduate
year: 3
prereqs: [F2, F4]
pages: 435
msc: [03B, 68N]
status: released
```

**Why read it.** Lean checks proofs because a proof is a program and a proposition is a type. This volume explains that idea from the lambda calculus to the logic of Lean, so that you know exactly what Lean trusts when it accepts your proof.

**Milestone.** Girard's theorem: every term of System F is strongly normalizing, so second-order intuitionistic logic is consistent.

**Chapters.** 1 The untyped lambda calculus; 2 Simple types and Tait's normalization proof; 3 The Curry-Howard correspondence; 4 Sequent calculus and cut elimination for intuitionistic propositional logic; 5 System F and parametricity; 6 Strong normalization of System F by reducibility candidates; 7 Dependent types; 8 Inductive types and recursors; 9 The calculus of inductive constructions; 10 Universes, impredicativity and proof irrelevance; 11 The kernel of Lean and its three axioms; 12 Consistency and the strength of type theories.

**Sources.** Girard, Lafont and Taylor, Proofs and Types (1989); Sørensen and Urzyczyn, Lectures on the Curry-Howard Isomorphism (2006); Nederpelt and Geuvers, Type Theory and Formal Proof (2014).

**Mathlib.** Little support: Mathlib has no lambda calculus. The calculi of the volume are new work in math3-lean, as inductive types with their reduction relations; chapter 11 uses Lean itself (`propext`, `Quot.sound`, `Classical.choice`, `#print axioms`).

## Graduate

### F8 Model Theory

```yaml
code: F8
title: Model Theory
slug: model-theory
level: graduate
prereqs: [F2, F3, A5]
pages: 450
msc: [03C]
status: released
```

**Why read it.** Model theory studies the sets that a first-order formula can define, and from that it proves theorems in algebra and geometry: an injective polynomial map from $\mathbb{C}^n$ to itself is onto, and every first-order fact about $\mathbb{C}$ is true in algebraically closed fields of large characteristic. It opens the research fields F18 and F19.

**Milestone.** Morley's categoricity theorem: a countable theory that has exactly one model of some uncountable size has exactly one model of every uncountable size.

**Chapters.** 1 Structures, theories and elementary maps; 2 Compactness and its first uses; 3 Ultraproducts and Łoś's theorem; 4 Quantifier elimination; 5 Algebraically closed fields, the Lefschetz principle and the Ax-Grothendieck theorem; 6 Real closed fields and Tarski's theorem; 7 Types, saturation and homogeneous models; 8 Omitting types and countable models; 9 Fraïssé limits and the random graph; 10 Morley rank and totally transcendental theories; 11 Morley's categoricity theorem; 12 Stability and forking; 13 O-minimal structures and cell decomposition.

**Recent research.** Hrushovski's model-theoretic study of approximate subgroups (2012), which led to the structure theorem for approximate groups of Breuillard, Green and Tao (2012); Pila's proof of the André-Oort conjecture for products of modular curves through o-minimality (2011); the Ax-Schanuel theorem for Shimura varieties of Mok, Pila and Tsimerman (2019); the stable regularity lemma of Malliaris and Shelah (2014) and the distal regularity lemma of Chernikov and Starchenko; the non-archimedean tame topology of Hrushovski and Loeser (2016); the library of first-order logic in Mathlib, with compactness, ultraproducts, Fraïssé limits and the Lefschetz principle. F18 and F19 take these further.

**Sources.** Marker, Model Theory: An Introduction (2002); Tent and Ziegler, A Course in Model Theory (2012); Hodges, Model Theory (1993).

**Mathlib.** `Mathlib/ModelTheory` (`Ultraproducts.lean`, `Satisfiability.lean`, `ElementaryMaps.lean`, `ElementarySubstructures.lean`, `Types.lean`, `Fraisse.lean`, `Algebra/Field/IsAlgClosed.lean` with the Lefschetz principle), `Mathlib/FieldTheory/AxGrothendieck.lean`. Morley rank and stability are not in Mathlib; they are stated with proofs where the library allows.

### F9 Forcing

```yaml
code: F9
title: Forcing
slug: forcing
level: graduate
prereqs: [F2, G1]
pages: 510
msc: [03E]
status: released
```

**Why read it.** Some questions that every mathematician can ask, such as the size of the real line, have no answer from the axioms of ZFC. This volume proves that with Cohen's method of forcing, the method that every independence result since 1963 uses, and opens the research fields F16 and F17.

**Milestone.** Cohen's theorem: if ZFC is consistent, then so is ZFC with the negation of the continuum hypothesis; with Gödel's theorem that CH holds in L, CH is independent of ZFC.

**Chapters.** 1 Models of ZFC and absoluteness; 2 The constructible universe L; 3 Gödel: the axiom of choice and the generalized continuum hypothesis hold in L; 4 Forcing posets, dense sets and generic filters; 5 Names and the forcing theorem; 6 Cohen: the independence of CH; 7 Chain conditions and the preservation of cardinals; 8 Easton's theorem on the continuum function; 9 Iterated forcing and Martin's axiom; 10 Measurable cardinals and Scott's theorem that they contradict V = L; 11 A first look at descriptive set theory and determinacy; 12 Forcing in a proof assistant.

**Recent research.** The theorem of Asperó and Schindler (2021) that Martin's maximum ++ implies Woodin's axiom (*), which joins two programs that decide the size of the continuum as $\aleph_2$; Malliaris and Shelah's proof that the cardinal characteristics $\mathfrak{p}$ and $\mathfrak{t}$ are equal (2016); Goldberg's Ultrapower Axiom; Woodin's HOD dichotomy and the Ultimate L program; the formal proofs of the independence of CH in Lean 3 (the Flypitch project of Han and van Doorn) and in Isabelle/ZF (Gunther, Pagano, Sánchez Terraf and Steinberg).

**Sources.** Kunen, Set Theory (2011); Jech, Set Theory (2003); Weaver, Forcing for Mathematicians (2014).

**Mathlib.** `Mathlib/SetTheory/ZFC` (`ZFSet`, `Class.lean`, `Rank.lean`), `Mathlib/SetTheory/Cardinal` (`Continuum.lean`, `Regular.lean`, `Cofinality`), `Mathlib/Order/Filter`. Forcing is not in Mathlib; the Flypitch project is in Lean 3 and is not ported, so the forcing theorem is stated with a written reason until math3-lean or a port carries it.

### F10 Topos Theory

```yaml
code: F10
title: Topos Theory
slug: topos-theory
level: graduate
prereqs: [F2, F6]
pages: 400
msc: [18B, 18F, 03G]
status: writing
```

**Why read it.** A topos is a universe of sets that vary, over a space, a site or a logical theory. Sheaf theory in geometry and forcing in logic turn out to be one construction, and each topos has an internal logic in which you can reason as with sets. This volume is the base of F23 and of condensed mathematics (X6).

**Milestone.** Every geometric theory has a classifying topos; as the first use, Cohen's independence of the continuum hypothesis as a fact about a topos of sheaves.

**Chapters.** 1 Presheaf categories as universes of varying sets; 2 Grothendieck topologies and sites; 3 Sheaves on a site and sheafification; 4 Giraud's theorem; 5 Elementary toposes and the subobject classifier; 6 Internal logic and Kripke-Joyal semantics; 7 Geometric morphisms and points; 8 Lawvere-Tierney topologies; 9 Forcing as sheaves: Cohen's topos; 10 Geometric theories and classifying toposes; 11 Realizability and the effective topos; 12 Toposes in Mathlib.

**Recent research.** Lurie's higher topos theory (2009) and its use across algebraic geometry and topology; Shulman's theorem that every (∞,1)-topos models homotopy type theory with univalent universes (2019); condensed sets (Clausen and Scholze, 2019) and pyknotic sets (Barwick and Haine, 2019), which use sheaves on a site of profinite sets in place of topological spaces; Caramello's program of toposes as bridges between theories (2017); the definition of the subobject classifier of a category of sheaves in Mathlib (2026).

**Sources.** Mac Lane and Moerdijk, Sheaves in Geometry and Logic (1992); Johnstone, Sketches of an Elephant (2002); Caramello, Theories, Sites, Toposes (2017).

**Mathlib.** `Mathlib/CategoryTheory/Sites` (sites, sheaves, sheafification, `Point`), `Mathlib/CategoryTheory/Topos/Sheaf.lean` (the subobject classifier of a category of sheaves), `Mathlib/CategoryTheory/Subobject/Classifier`, `Mathlib/CategoryTheory/Closed`, `Mathlib/Order/Heyting`. Classifying toposes and realizability are not in Mathlib.

### F11 Homotopy Type Theory

```yaml
code: F11
title: Homotopy Type Theory
slug: homotopy-type-theory
level: graduate
prereqs: [F7, G5]
pages: 450
msc: [03B, 55U]
status: writing
```

**Why read it.** In homotopy type theory a proof of an equality is a path, and types behave like spaces. You can compute homotopy groups of spheres by writing programs, and isomorphic structures are equal by an axiom. It is a second foundation of mathematics beside sets and the type theory of Lean.

**Milestone.** The Freudenthal suspension theorem in homotopy type theory, and its corollary $\pi_n(S^n) \simeq \mathbb{Z}$ for all $n \geq 1$.

**Chapters.** 1 Martin-Löf type theory and identity types; 2 Paths, transport and the groupoid laws; 3 Homotopies, equivalences and contractible types; 4 The univalence axiom and function extensionality; 5 Propositions, sets and the hierarchy of n-types; 6 Higher inductive types: the circle, suspensions, pushouts; 7 Truncations and the image factorization; 8 The fundamental group of the circle; 9 Covering spaces and the Hopf fibration; 10 The Freudenthal suspension theorem; 11 Univalent mathematics: the structure identity principle; 12 Homotopy type theory and Lean.

**Recent research.** The Homotopy Type Theory book (2013); the proof that $\pi_1(S^1) \simeq \mathbb{Z}$ by Licata and Shulman (2013); Brunerie's proof that $\pi_4(S^3) \simeq \mathbb{Z}/2$ (thesis, 2016), and the later computation in Cubical Agda that the Brunerie number is $\pm 2$ (Ljungström and Mörtberg); cubical type theory (Cohen, Coquand, Huber and Mörtberg, 2018) and Cubical Agda, in which univalence computes; Shulman's models in every (∞,1)-topos (2019, a preprint); synthetic ∞-categories in simplicial type theory (Riehl and Shulman, 2017). F23 takes these further.

**Sources.** The Univalent Foundations Program, Homotopy Type Theory (2013); Rijke, Introduction to Homotopy Type Theory (2025); Hatcher, Algebraic Topology (2002), for the classical side.

**Mathlib.** Lean 4 has definitional proof irrelevance: its equality `a = b` is a proposition, and any two proofs of it are equal. Univalence would give two different proofs of `Bool = Bool`, one from each self-equivalence of `Bool`, so univalence is inconsistent with Lean and the synthetic theorems of F11 cannot be Lean theorems about Lean types. The Lean target is a written reason (D6) for each synthetic statement, and a model in Lean for the semantic ones: Kan complexes in `Mathlib/AlgebraicTopology/SimplicialSet` (`KanComplex`), `Mathlib/AlgebraicTopology/Quasicategory`, and the classical facts in `Mathlib/Topology/Homotopy` and `Mathlib/AlgebraicTopology/FundamentalGroupoid`.

### F12 History of Mathematics

```yaml
code: F12
title: History of Mathematics
slug: history-of-mathematics
level: graduate
prereqs: [A5, N5, G2]
pages: 450
msc: [01A]
status: writing
```

**Why read it.** The theorems of your courses were found by people who did not know the modern definitions, often for other reasons than the ones the textbook gives. This volume reads the sources from Babylon to 1900 in translation, and shows how a field takes its shape, why some ideas waited centuries, and how to tell a historical claim from a legend.

**Milestone.** A source-based account of one problem across four thousand years: the solution of polynomial equations from the Babylonian quadratic through al-Khwarizmi, Khayyam and Cardano to Abel and Galois, each step read in its primary source and restated in modern terms with what the restatement loses.

**Chapters.** 1 Sources and methods: how we know what old mathematicians knew; 2 Mesopotamia and Egypt: tablets, papyri and Plimpton 322; 3 Greek mathematics: Euclid's Elements, incommensurability and exhaustion; 4 Archimedes and Apollonius; 5 China and India: the Nine Chapters, Aryabhata, Brahmagupta and the Kerala series; 6 Mathematics in Arabic: al-Khwarizmi, Khayyam's cubics and al-Kashi; 7 Medieval and Renaissance Europe: Fibonacci and the solution of the cubic; 8 Analytic geometry and the calculus: Descartes, Fermat, Newton and Leibniz; 9 The century of Euler; 10 Rigor in analysis: Cauchy, Weierstrass and Dedekind; 11 Algebra becomes structure: Lagrange, Gauss, Abel, Galois and Dedekind; 12 Geometry, the infinite and Hilbert: non-Euclidean geometry, Riemann, Cantor and the problems of 1900. The plan (docs/plan/98_f12.md, Section 1.3) joins the chapters 12 (Non-Euclidean geometry and Riemann) and 13 (Cantor, the infinite and Hilbert's problems of 1900) of the first roadmap into Chapter 12.

**Recent research.** The reading of Plimpton 322 as a table made by scribal methods (Robson, 2001), against the trigonometric reading of Mansfield and Wildberger (2017); the edition of the Archimedes Palimpsest (Netz, Noel, Tchernetska and Wilson, 2011), which Netz and his co-authors read as Archimedes counting infinite sets in the Method; Netz's A New History of Greek Mathematics (2022); the radiocarbon dating of the Bakhshali manuscript announced by the Bodleian Libraries (2017) and the debate over it; the complete edition of Ramanujan's lost notebook by Andrews and Berndt (five parts, 2005 to 2018); the critical edition of the Nine Chapters by Chemla and Guo Shuchun (2004) and later work on the Chinese commentaries.

**Sources.** Katz, A History of Mathematics (2009); Stillwell, Mathematics and Its History (2010); Robson and Stedall (eds.), The Oxford Handbook of the History of Mathematics (2008).

**Mathlib.** Little support for history as such; the Lean boxes state the theorems in modern form: `Mathlib/NumberTheory/PythagoreanTriples.lean` for Plimpton 322, `Mathlib/FieldTheory/Galois` and `Mathlib/FieldTheory/AbelRuffini.lean` for the milestone.

### F13 Proof Theory

```yaml
code: F13
title: Proof Theory
slug: proof-theory
level: graduate
prereqs: [F3, F5, F7]
pages: 525
msc: [03F]
status: released
```

**Why read it.** Gödel showed that arithmetic cannot prove its own consistency; Gentzen then measured exactly what it lacks, an induction up to the ordinal $\varepsilon_0$. Proof theory turns proofs into objects you can transform and measure, and from that finds the true strength of a theory, the functions it can prove total, and the bounds hidden in its proofs. It opens F20 and F22.

**Milestone.** Gentzen's theorem: Peano arithmetic proves transfinite induction up to each ordinal below $\varepsilon_0$ but not up to $\varepsilon_0$; so PA is consistent relative to that induction, and its provably total functions are those dominated by the fast-growing hierarchy below $\varepsilon_0$.

**Chapters.** 1 Hilbert's program and what remains of it; 2 Cut elimination for first-order logic and Herbrand's theorem; 3 Ordinal notations up to $\varepsilon_0$; 4 Gentzen's consistency proof for Peano arithmetic; 5 Provably total functions and the fast-growing hierarchy; 6 True statements that PA cannot prove: Goodstein, Kirby-Paris hydras, Paris-Harrington; 7 Gödel's Dialectica interpretation and realizability; 8 Fragments of arithmetic: $I\Sigma_n$ and primitive recursive arithmetic; 9 Bounded arithmetic and polynomial time; 10 Subsystems of second-order arithmetic: a first look at reverse mathematics; 11 Predicativity: the Feferman-Schütte ordinal $\Gamma_0$ and $\mathrm{ATR}_0$; 12 Ordinal analysis beyond predicativity, in outline.

**Recent research.** Kohlenbach's proof mining, which extracts explicit rates from proofs in analysis (F22); the study of well-ordering principles, with Freund's equivalence of $\Pi^1_1$ comprehension with a higher well-ordering principle; ordinal analyses beyond $\Pi^1_1$ comprehension (Rathjen, Arai), still not complete for full second-order arithmetic; lower bounds in proof complexity and their link to bounded arithmetic; the formal termination proof of the hydra game in Mathlib.

**Sources.** Takeuti, Proof Theory (1987); Troelstra and Schwichtenberg, Basic Proof Theory (2000); Pohlers, Proof Theory: The First Step into Impredicativity (2009).

**Mathlib.** `Mathlib/SetTheory/Ordinal` (`CantorNormalForm.lean`, `Veblen.lean`, `FundamentalSequence.lean`, `Notation.lean`), `Mathlib/Logic/Hydra.lean`, `Mathlib/Computability/Primrec`, `Mathlib/Computability/Ackermann.lean`. Sequent calculi and Gentzen's proof are new work in math3-lean.

### F14 Monoidal Categories

```yaml
code: F14
title: Monoidal Categories
slug: monoidal-categories
level: graduate
prereqs: [F6, A8]
pages: 474
msc: [18M, 18D, 16T]
status: writing
```

**Why read it.** Tensor products of vector spaces, products of sets and composition of functors all follow the same rules, and string diagrams let you compute with them by drawing. You learn to recover a group or a Hopf algebra from its category of representations, an idea that runs through representation theory, quantum topology and physics.

**Milestone.** Tannaka reconstruction: a finite group, and more generally an affine group scheme over a field, is recovered from its tensor category of finite-dimensional representations with the forgetful functor (Deligne and Milne).

**Chapters.** 1 Monoidal categories from vector spaces, sets and functors; 2 Mac Lane's coherence theorem; 3 String diagrams and why they are correct; 4 Monoids, modules and Hopf algebras in a monoidal category; 5 Braided and symmetric monoidal categories and the braid group; 6 Closed, rigid and pivotal categories; 7 Enriched categories; 8 Ends, coends, profunctors and Day convolution; 9 Representation categories of groups and Hopf algebras; 10 Tannaka reconstruction for finite groups; 11 Tannakian categories and the reconstruction of affine group schemes; 12 Deligne's theorem on tensor categories in characteristic zero, statement and structure.

**Recent research.** The theory of symmetric tensor categories in positive characteristic, where Verlinde categories take the place of super vector spaces (Coulembier, Etingof and Ostrik); Markov categories as a synthetic probability theory (Fritz, 2020); string diagrams in quantum information (Coecke and Kissinger, 2017); the monoidal coherence tactics and Tannaka duality for finite groups in Mathlib (2025).

**Sources.** Etingof, Gelaki, Nikshych and Ostrik, Tensor Categories (2015); Kelly, Basic Concepts of Enriched Category Theory (1982); Deligne and Milne, Tannakian Categories (1982).

**Mathlib.** `Mathlib/CategoryTheory/Monoidal` (`Braided`, `Rigid`, `Closed`, `Free` for coherence, `Mon.lean`, `Hopf_.lean`, `DayConvolution`), `Mathlib/CategoryTheory/Enriched`, `Mathlib/CategoryTheory/MarkovCategory`, `Mathlib/RingTheory/HopfAlgebra`, `Mathlib/RingTheory/Bialgebra`, `Mathlib/RepresentationTheory/Tannaka.lean` (Tannaka duality for finite groups).

## Research

### F15 History of Modern Mathematics

```yaml
code: F15
title: History of Modern Mathematics
slug: history-of-modern-mathematics
level: research
prereqs: [F12, F5, F6]
pages: 400
msc: [01A]
status: planned
```

**Why read it.** The mathematics of the twentieth century changed what a proof is, what an object is and who does mathematics. This volume teaches the methods of research in its history (archives, letters, interviews, publication data) on the case of how structures, categories and computers came to the centre of mathematics.

**Milestone.** A history of one twentieth-century theory written from its archives: the rebuilding of algebraic geometry from Weil's Foundations (1946) to the EGA and SGA, read through the Grothendieck-Serre correspondence (published 2001) and the seminar notes.

**Chapters.** 1 Writing the history of recent mathematics: archives, letters, interviews and citation data; 2 The foundational debates from 1900 to 1931: Hilbert, Brouwer, Russell and Gödel; 3 Göttingen and the structural turn: Noether and van der Waerden's Moderne Algebra; 4 Emigration and the move of mathematics to America, 1933 to 1945; 5 Mathematics at war: codebreaking, operations research and the first computers; 6 Bourbaki and the idea of structure; 7 The Moscow school: Kolmogorov, Gelfand and their seminars; 8 Grothendieck and the rebuilding of algebraic geometry; 9 Langlands's letter to Weil (1967) and the programs of the late century; 10 Computers and proof: the four colour theorem (1976) and the Kepler conjecture; 11 Fermat's Last Theorem from 1986 to 1995; 12 Open questions in the history of mathematics after 1950.

**Recent research.** The edition of Hilbert's lectures on the foundations of arithmetic and logic, 1917 to 1933 (Ewald and Sieg, 2013); the publication of Grothendieck's Récoltes et Semailles by Gallimard (2022) and the online publication of his Montpellier manuscripts by the University of Montpellier; the online archive of the Bourbaki congresses; the publication of Gödel's philosophical notebooks (from 2019); the online collected works of Langlands at the Institute for Advanced Study; the study of the structural turn by Corry and of category theory by Krömer; the history of computer proof from the four colour theorem to the formal proofs of the 2020s, as an open field.

**Sources.** Gray, Plato's Ghost: The Modernist Transformation of Mathematics (2008); Corry, Modern Algebra and the Rise of Mathematical Structures (2004); Krömer, Tool and Object: A History and Philosophy of Category Theory (2007).

**Mathlib.** Little support for history as such; Lean statements of the theorems whose history the volume tells, where they exist (for example `Mathlib/NumberTheory/FLT/Four.lean`, `Mathlib/AlgebraicGeometry/Scheme.lean`).

### F16 Large Cardinals and Inner Models

```yaml
code: F16
title: Large Cardinals and Inner Models
slug: large-cardinals
level: research
prereqs: [F9]
pages: 450
msc: [03E]
status: planned
```

**Why read it.** Large cardinal axioms are the strongest axioms that set theorists use, and they form a single scale of strength on which almost every natural theory sits. They decide questions that ZFC leaves open, such as the determinacy of projective games, and the inner model program builds for each of them a canonical universe like L.

**Milestone.** The theorem of Martin and Steel: if there are infinitely many Woodin cardinals, then every projective set of reals is determined, and so every projective set is Lebesgue measurable.

**Chapters.** 1 Measurable cardinals and elementary embeddings; 2 Kunen's inconsistency and the top of the hierarchy; 3 Strong and supercompact cardinals; 4 Indestructibility and forcing axioms: PFA and Martin's maximum; 5 Inner models: L[U] and the Dodd-Jensen core model; 6 Fine structure and mice; 7 Woodin cardinals and projective determinacy; 8 The core model induction; 9 Woodin's HOD dichotomy and the Ultimate L program; 10 The Ultrapower Axiom; 11 Forcing axioms and the size of the continuum; 12 Open problems: inner models for a supercompact cardinal and the HOD conjecture.

**Recent research.** The theorem of Asperó and Schindler (2021) that Martin's maximum ++ implies Woodin's axiom (*); Woodin's HOD dichotomy theorem and his HOD conjecture, open; the Ultimate L program and its axiom V = Ultimate L, proposed by Woodin; Goldberg's Ultrapower Axiom and its consequences for the order of supercompact cardinals (his book, 2022); Sargsyan's work on the core model induction and hod mice; the equiconsistency of PFA with a supercompact cardinal, open in one direction; Steel's handbook outline of inner model theory (2010), still the map of the field.

**Sources.** Kanamori, The Higher Infinite (2003); Foreman and Kanamori (eds.), Handbook of Set Theory (2010); Jech, Set Theory (2003).

**Mathlib.** `Mathlib/SetTheory/Cardinal` (`Regular.lean`, `Cofinality`), `Mathlib/Order/Filter/Ultrafilter`. An elementary embedding of the universe is a class map, which Lean can state for `ZFSet` only as a schema; math3-lean states measurable cardinals through ultrafilters, and the other large cardinal axioms are stated with a written reason.

### F17 Descriptive Set Theory and Borel Combinatorics

```yaml
code: F17
title: Descriptive Set Theory and Borel Combinatorics
slug: borel-combinatorics
level: research
prereqs: [F9, D3, N16]
pages: 400
msc: [03E, 05C, 37A]
status: planned
```

**Why read it.** A theorem of finite combinatorics often fails when you ask for a solution that is Borel or measurable: the Banach-Tarski paradox is the old example. Borel combinatorics asks which theorems of graph theory survive, with answers from determinacy, from ergodic theory and, since 2020, from distributed algorithms.

**Milestone.** Marks's theorem (2016): for each $d \geq 3$ there is a $d$-regular acyclic Borel graph with Borel chromatic number $d + 1$, so the Borel form of Brooks's theorem fails.

**Chapters.** 1 Polish spaces and the Borel hierarchy; 2 Analytic sets and the separation theorems; 3 Baire category and measure on Polish spaces; 4 Borel determinacy and its uses; 5 Borel graphs and Borel chromatic numbers; 6 Marks's determinacy method; 7 Borel matchings and the Borel circle squaring; 8 Measurable combinatorics and the Lovász local lemma; 9 Distributed algorithms and descriptive combinatorics; 10 Countable Borel equivalence relations and hyperfiniteness; 11 Orbit equivalence and cost; 12 Open problems: Weiss's question and Martin's conjecture.

**Recent research.** Marks's determinacy approach to Borel combinatorics (2016); the Borel circle squaring of Marks and Unger (2017) and the measurable one of Grabowski, Máthé and Pikhurko (2017); Bernshteyn's bridge between the LOCAL model of distributed computing and descriptive combinatorics; the proof that Borel actions of groups of polynomial growth give hyperfinite equivalence relations, through Borel asymptotic dimension (Conley, Jackson, Marks, Seward and Tucker-Drob); Weiss's question whether every Borel action of a countable amenable group is hyperfinite, open; Martin's conjecture on Turing invariant functions, open, with partial results since 2020.

**Sources.** Kechris, Classical Descriptive Set Theory (1995); Kechris and Marks, Descriptive Graph Combinatorics (survey); Pikhurko, Borel Combinatorics of Locally Finite Graphs (survey, 2021).

**Mathlib.** `Mathlib/Topology/MetricSpace/Polish.lean`, `Mathlib/MeasureTheory/Constructions/Polish` (the Lusin-Souslin theorem), `Mathlib/Topology/Baire`, `Mathlib/SetTheory/Descriptive/Tree.lean`, `Mathlib/Combinatorics/SimpleGraph`. Borel determinacy and Borel chromatic numbers are new work.

### F18 O-Minimality and Diophantine Geometry

```yaml
code: F18
title: O-Minimality and Diophantine Geometry
slug: o-minimality
level: research
prereqs: [F8, G7, T7]
pages: 400
msc: [03C, 11G, 14G]
status: planned
```

**Why read it.** A definable set in an o-minimal structure has few rational points unless it contains an algebraic piece; this counting theorem of Pila and Wilkie became the main tool for problems of unlikely intersections in number theory. You see logic prove the André-Oort conjecture and the algebraicity of Hodge loci.

**Milestone.** The Pila-Wilkie counting theorem, and its use in Pila's proof (2011) of the André-Oort conjecture for products of modular curves.

**Chapters.** 1 O-minimal structures and cell decomposition; 2 Wilkie's theorem: the real exponential field is o-minimal; 3 Restricted analytic functions and the structure $\mathbb{R}_{\mathrm{an},\exp}$; 4 The Pila-Wilkie counting theorem; 5 The Pila-Zannier strategy and the Manin-Mumford conjecture; 6 Special points on modular curves and André-Oort for $\mathbb{C}^n$; 7 Shimura varieties and definable fundamental domains; 8 André-Oort for $\mathcal{A}_g$ and for all Shimura varieties; 9 Functional transcendence: the Ax-Schanuel theorem; 10 O-minimal GAGA and the algebraicity of Hodge loci; 11 Effective counting and complex cellular structures; 12 The Zilber-Pink conjecture: what is proved and what is claimed.

**Recent research.** Pila's proof of André-Oort for $\mathbb{C}^n$ (2011); Tsimerman's proof of André-Oort for $\mathcal{A}_g$ (2018), with the averaged Colmez formula of Andreatta, Goren, Howard and Madapusi Pera and of Yuan and Zhang; the proof of the André-Oort conjecture for all Shimura varieties by Pila, Shankar and Tsimerman, with Esnault and Groechenig (2021 preprint); the Ax-Schanuel theorem for Shimura varieties (Mok, Pila and Tsimerman, 2019); the algebraicity of Hodge loci by Bakker, Klingler and Tsimerman (2020) and o-minimal GAGA (Bakker, Brunebarbe and Tsimerman); the complex cellular structures of Binyamini and Novikov (2019) and effective Pila-Wilkie bounds. As of December 2026 no refereed proof is known of the Zilber-Pink conjecture. Preprints of OpenAI claim it for abelian varieties (September 2026) and for complex mixed Shimura varieties (December 2026).

**Sources.** van den Dries, Tame Topology and O-minimal Structures (1998); Pila, Point-Counting and the Zilber-Pink Conjecture (2022); Zannier, Some Problems of Unlikely Intersections in Arithmetic and Geometry (2012).

**Mathlib.** `Mathlib/ModelTheory` (`Order.lean`, `Definability.lean`), `Mathlib/Analysis/Complex/UpperHalfPlane`, `Mathlib/NumberTheory/ModularForms`. O-minimality is not in Mathlib; the main theorems are stated with a written reason.

### F19 Stability and Neostability

```yaml
code: F19
title: Stability and Neostability
slug: neostability
level: research
prereqs: [F8, D7]
pages: 400
msc: [03C, 05C, 11B]
status: planned
```

**Why read it.** Shelah's dividing lines sort first-order theories by how wild their definable sets can be, and each tame class has a theory of independence. Since 2010 these classes have explained regularity lemmas in graph theory and the structure of approximate groups, so this volume is the meeting point of model theory and combinatorics.

**Milestone.** The stable regularity lemma of Malliaris and Shelah (2014): a finite graph with no induced half-graph of size $k$ has an $\varepsilon$-regular partition with no irregular pairs, into a number of parts polynomial in $1/\varepsilon$.

**Chapters.** 1 Shelah's dividing lines: stable, simple, NIP and NSOP1 theories; 2 Stable theories: forking, definability of types and stable groups; 3 Geometric stability: Zilber's trichotomy and Hrushovski's counterexamples; 4 Simple theories and the independence theorem; 5 NIP theories: VC dimension, honest definitions and Keisler measures; 6 Distal theories; 7 NSOP1 theories and Kim-independence; 8 Approximate subgroups through model theory; 9 Regularity lemmas for stable, NIP and distal graphs; 10 Valued fields and the tame topology of Hrushovski and Loeser; 11 Keisler's order; 12 Open problems.

**Recent research.** Hrushovski's model theory of approximate subgroups (2012) and the structure theorem of Breuillard, Green and Tao (2012); the regularity lemma for stable graphs (Malliaris and Shelah, 2014) and for distal structures (Chernikov and Starchenko); Kim-independence in NSOP1 theories (Kaplan and Ramsey, 2020); the theorems of Malliaris and Shelah on Keisler's order, including that SOP2 theories are maximal (2016); the non-archimedean tame topology of Hrushovski and Loeser (2016); the question whether every NIP group has a good theory of generic types, open in general.

**Sources.** Tent and Ziegler, A Course in Model Theory (2012); Simon, A Guide to NIP Theories (2015); Pillay, Geometric Stability Theory (1996).

**Mathlib.** `Mathlib/ModelTheory`, `Mathlib/Combinatorics/SimpleGraph/Regularity` (Szemerédi's regularity lemma), `Mathlib/Combinatorics/Additive/ApproximateSubgroup.lean`. Stability and forking are not in Mathlib.

### F20 Reverse Mathematics

```yaml
code: F20
title: Reverse Mathematics
slug: reverse-mathematics
level: research
prereqs: [F13, G1]
pages: 400
msc: [03B, 03D, 03F]
status: planned
```

**Why read it.** Reverse mathematics asks which axioms a theorem needs, and finds that most theorems of classical mathematics are equivalent to one of five systems. Ramsey's theorem for pairs is the famous exception, and the study of the theorems below it is an active field that joins computability and proof theory.

**Milestone.** Liu's theorem (2012): Ramsey's theorem for pairs and two colours does not imply weak König's lemma over $\mathrm{RCA}_0$.

**Chapters.** 1 Which axioms prove which theorems; 2 Second-order arithmetic and $\mathrm{RCA}_0$; 3 Weak König's lemma: compactness, the Heine-Borel theorem and the completeness theorem; 4 Arithmetic comprehension: Bolzano-Weierstrass and König's lemma; 5 $\mathrm{ATR}_0$ and the comparability of well-orders; 6 $\Pi^1_1$ comprehension and the Cantor-Bendixson theorem; 7 Conservation results and first-order parts; 8 Ramsey's theorem for pairs: Seetapun, Cholak-Jockusch-Slaman and Liu; 9 The zoo below arithmetic comprehension; 10 Weihrauch reducibility and computable reducibility; 11 Higher-order reverse mathematics; 12 Open problems.

**Recent research.** Liu's theorem (2012); Chong, Slaman and Yang's proof that stable Ramsey's theorem for pairs does not imply Ramsey's theorem for pairs over $\mathrm{RCA}_0$ (2014), and the separation of the two over ω-models (Monin and Patey); the conservation results for Ramsey's theorem for pairs of Patey and Yokoyama (2018); Weihrauch complexity as the finer measure of the strength of theorems (survey of Brattka, Gherardi and Pauly, 2021); the higher-order reverse mathematics of Normann and Sanders, which finds that the uncountability of the reals is hard to prove in higher-order systems; Dzhafarov and Mummert's book (2022), which unifies the reductions; the exact first-order strength of Ramsey's theorem for pairs, open.

**Sources.** Simpson, Subsystems of Second Order Arithmetic (2009); Hirschfeldt, Slicing the Truth (2014); Dzhafarov and Mummert, Reverse Mathematics: Problems, Reductions, and Proofs (2022).

**Mathlib.** Little support. `Mathlib/Computability` gives the computable sets that build ω-models, and `Mathlib/ModelTheory` the language of second-order arithmetic as a two-sorted first-order theory; the equivalences are stated as theorems about ω-models, with a written reason for those that need nonstandard models.

### F21 Algorithmic Randomness

```yaml
code: F21
title: Algorithmic Randomness
slug: algorithmic-randomness
level: research
prereqs: [F5, P3]
pages: 350
msc: [03D, 68Q, 28A]
status: planned
```

**Why read it.** A sequence of coin flips is random when no algorithm can compress it, predict it or win money betting on it, and these three ideas give the same notion. That notion now proves classical theorems: theorems of analysis hold exactly at random points, and the dimension of a set reduces to the complexity of its points.

**Milestone.** The point-to-set principle of J. Lutz and N. Lutz (2018): the Hausdorff dimension of a set in $\mathbb{R}^n$ is the least, over all oracles, of the supremum of the effective dimensions of its points; with its first use, a new proof that every Kakeya set in the plane has Hausdorff dimension 2.

**Chapters.** 1 Tests, compression and betting; 2 Prefix-free Kolmogorov complexity and the coding theorem; 3 Martin-Löf randomness and Schnorr's theorem; 4 Chaitin's Ω and left-c.e. reals; 5 Relative randomness and van Lambalgen's theorem; 6 Lowness and K-triviality; 7 Randomness and analysis: differentiability and density; 8 Randomness and ergodic theory: effective Birkhoff theorems; 9 Effective Hausdorff dimension and the point-to-set principle; 10 Kakeya and Furstenberg sets in the plane.

**Recent research.** Randomness and differentiability (Brattka, Miller and Nies, 2016); the effective Birkhoff ergodic theorem for Martin-Löf random points (Bienvenu, Day, Hoyrup, Mezhirov and Shen, 2012); the solution of the covering problem for K-trivial sets through density randomness (Day and Miller, 2015); the point-to-set principle (J. Lutz and N. Lutz, 2018) and its uses for projection and Furstenberg-type theorems by N. Lutz, Stull and others; the books of Nies (2009) and Downey and Hirschfeldt (2010), which fixed the field.

**Sources.** Downey and Hirschfeldt, Algorithmic Randomness and Complexity (2010); Nies, Computability and Randomness (2009); Li and Vitányi, An Introduction to Kolmogorov Complexity and Its Applications (2019).

**Mathlib.** `Mathlib/Computability` (`Partrec.lean`, `RE.lean`, `TuringDegree.lean`), `Mathlib/MeasureTheory/Measure/Hausdorff.lean`, `Mathlib/Topology/MetricSpace/HausdorffDimension.lean`. Kolmogorov complexity and randomness are new work in math3-lean.

### F22 Proof Mining

```yaml
code: F22
title: Proof Mining
slug: proof-mining
level: research
prereqs: [F13, N7]
pages: 350
msc: [03F, 47H]
status: planned
```

**Why read it.** A proof that a sequence converges often hides an explicit rate, even when it uses compactness or the law of the excluded middle. Proof mining extracts such rates by logical transformations, and gives new quantitative theorems in fixed point theory, ergodic theory and convex optimization.

**Milestone.** The logical metatheorems of Kohlenbach and of Gerhardy and Kohlenbach (2005 to 2008) for abstract metric and normed spaces: from a proof of a $\forall\exists$ statement in these theories one extracts a bound that depends only on majorants of the parameters; with a rate of metastability for the mean ergodic theorem as the worked case.

**Chapters.** 1 Kreisel's unwinding and the program of proof mining; 2 Gödel's functional interpretation and its monotone form; 3 Majorizability and the bounded functional interpretation; 4 Logical metatheorems for metric, normed and Hilbert spaces; 5 Metastability: Tao's finitary view of convergence; 6 Rates of metastability for ergodic averages; 7 Fixed point theory: Krasnoselskii-Mann and Halpern iterations; 8 Monotone operators and the proximal point algorithm; 9 Fejér monotone sequences; 10 Open problems and formal proof mining.

**Recent research.** The rates of metastability for ergodic averages of Avigad, Gerhardy and Towsner (2010); Kohlenbach's ICM address on proof-theoretic methods in nonlinear analysis (2018); quantitative results on Fejér monotone sequences (Kohlenbach, Leuştean and Nicolae, 2018); rates for Halpern-type iterations and for the proximal point algorithm in Hilbert and CAT(0) spaces; the use of proof mining in convex optimization and in the analysis of algorithms of machine learning; formalized functional interpretations, still small.

**Sources.** Kohlenbach, Applied Proof Theory: Proof Interpretations and their Use in Mathematics (2008); Avigad and Feferman, Gödel's Functional ("Dialectica") Interpretation (Handbook of Proof Theory, 1998); Tao, Structure and Randomness (2008), for metastability.

**Mathlib.** `Mathlib/Analysis/Normed`, `Mathlib/Analysis/InnerProductSpace`, `Mathlib/Dynamics/Ergodic`, `Mathlib/Topology/MetricSpace`; `Mathlib/CategoryTheory/Dialectica` (the Dialectica category). The functional interpretation itself is new work in math3-lean.

### F23 Univalent Foundations

```yaml
code: F23
title: Univalent Foundations
slug: univalent-foundations
level: research
prereqs: [F10, F11, G10]
pages: 400
msc: [03B, 18N, 55U]
status: planned
```

**Why read it.** F11 taught homotopy type theory from the inside. This volume asks what it means: which mathematical worlds it describes, how univalence can compute, and how far synthetic homotopy theory and synthetic higher category theory reach. It is the research field where logic, topology and higher categories meet.

**Milestone.** Shulman's theorem (2019): every Grothendieck (∞,1)-topos is a model of homotopy type theory with strict univalent universes.

**Chapters.** 1 The semantics of dependent type theory: categories with families and natural models; 2 The simplicial set model of univalent foundations; 3 Cubical sets and the model of Cohen, Coquand, Huber and Mörtberg; 4 Cubical type theory: univalence that computes, and canonicity; 5 Higher inductive types in models; 6 Univalent universes in every (∞,1)-topos; 7 Synthetic homotopy theory: Blakers-Massey and $\pi_4(S^3)$; 8 Modal and cohesive type theory; 9 Simplicial type theory and synthetic ∞-categories; 10 Synthetic algebraic geometry; 11 Proof assistants for univalent mathematics; 12 Open problems.

**Recent research.** The simplicial model (Kapulkin and Lumsdaine, after Voevodsky; published 2021); cubical type theory (Cohen, Coquand, Huber and Mörtberg, 2018), Huber's canonicity theorem and Cubical Agda; Shulman's univalent universes in every (∞,1)-topos (2019); the homotopy-theoretic Blakers-Massey theorem proved in type theory (Favonia, Finster, Licata and Lumsdaine, 2016); Brunerie's $\pi_4(S^3) \simeq \mathbb{Z}/2$ (2016) and the computation of the Brunerie number (Ljungström and Mörtberg); synthetic ∞-categories (Riehl and Shulman, 2017); synthetic algebraic geometry (Cherubini, Coquand and Hutzler); higher observational type theory, in progress; the UniMath library in Rocq (formerly Coq).

**Sources.** Kapulkin and Lumsdaine, The Simplicial Model of Univalent Foundations (after Voevodsky), JEMS (2021); Shulman, All (∞,1)-toposes have strict univalent universes (preprint, 2019); Riehl and Verity, Elements of ∞-Category Theory (2022).

**Mathlib.** The semantic side has a Lean target: `Mathlib/AlgebraicTopology/SimplicialSet` (`KanComplex`), `Mathlib/AlgebraicTopology/ModelCategory`, `Mathlib/AlgebraicTopology/Quasicategory`, `Mathlib/CategoryTheory/Sites`. The synthetic side cannot be stated in Lean, whose proof irrelevance is inconsistent with univalence (see F11); it is stated with a written reason, with pointers to the Agda and Rocq libraries.

### F24 Large-Scale Formalization

```yaml
code: F24
title: Large-Scale Formalization
slug: large-scale-formalization
level: research
prereqs: [F7, A10]
pages: 400
msc: [03B, 68V]
status: planned
```

**Why read it.** Since 2020, research mathematics has been checked by computer within months of its discovery, in projects of dozens of people. This volume teaches how such a project works: how to design definitions that scale, how to plan with a blueprint, and what the large projects of the last twenty years have taught.

**Milestone.** The blueprint method: a research paper turned into a dependency graph of Lean statements and carried to a complete formal proof, with the formalization of the polynomial Freiman-Ruzsa theorem (2023) as the worked case.

**Chapters.** 1 What a formal proof is worth: trusted kernels and the de Bruijn criterion; 2 The four colour theorem and the odd order theorem in Coq; 3 Flyspeck and the Kepler conjecture; 4 Libraries at scale: the design of Mathlib, its algebraic hierarchy and its maintenance; 5 Blueprints and dependency graphs; 6 The liquid tensor experiment; 7 The polynomial Freiman-Ruzsa theorem, from proof to formal proof in weeks; 8 Fermat's Last Theorem in Lean: the plan and the state of the project; 9 Collaborative mathematics: the equational theories project; 10 Proofs that need computation: certified computation and the busy beaver value BB(5); 11 Automation in large projects; 12 Open problems of the field.

**Recent research.** The odd order theorem in Coq (Gonthier and others, 2012); the formal proof of the Kepler conjecture (Flyspeck, completed 2014, published 2017); the liquid tensor experiment, which checked a theorem of Clausen and Scholze in Lean (completed 2022); the end of the port of Mathlib to Lean 4 (2023); the proof of the polynomial Freiman-Ruzsa conjecture by Gowers, Green, Manners and Tao (November 2023) and its formalization in Lean in about three weeks; the project led by Kevin Buzzard, begun in 2024, to formalize a proof of Fermat's Last Theorem and reduce it to results known in the 1980s; the equational theories project (2024) that settled all implications between thousands of laws of magmas; the value BB(5) = 47,176,870 with a proof checked in Coq (2024).

**Sources.** Avigad, Mathematics and the formal turn, Bull. AMS (2024); Buzzard, What is the point of computers? A question for pure mathematicians (ICM 2022); The mathlib Community, The Lean Mathematical Library (CPP 2020).

**Mathlib.** The library as a whole is the object of study; the chapters use `Mathlib/Condensed` (from the liquid tensor experiment), `Mathlib/Combinatorics/Additive` (`PluenneckeRuzsa.lean`, `RuzsaCovering.lean`, `ApproximateSubgroup.lean`), `Mathlib/NumberTheory/FLT` (exponents 3 and 4) and `Mathlib/Tactic`.

### F25 Tensor Categories

```yaml
code: F25
title: Tensor Categories
slug: tensor-categories
level: research
prereqs: [F14, A9]
pages: 400
msc: [18M, 16T, 17B]
status: planned
```

**Why read it.** Fusion and modular tensor categories are the algebra behind quantum invariants of knots and 3-manifolds, behind subfactors, and behind the anyons of topological quantum computing. This volume takes you to the classification problems that drive the field.

**Milestone.** The rank-finiteness theorem of Bruillard, Ng, Rowell and Wang (2016): for each $n$ there are finitely many modular tensor categories of rank $n$, up to equivalence.

**Chapters.** 1 Fusion categories and their Grothendieck rings; 2 Frobenius-Perron dimensions; 3 Module categories and Morita equivalence; 4 The Drinfeld centre; 5 Braided fusion categories and modular tensor categories; 6 Modular data and the congruence subgroup theorem; 7 Quantum groups at roots of unity and their fusion categories; 8 Subfactors and exotic fusion categories; 9 Rank-finiteness and the classification of modular categories of small rank; 10 Symmetric tensor categories in positive characteristic; 11 Fusion 2-categories; 12 Open problems: the property F conjecture and the reach of quantum groups.

**Recent research.** The congruence property of modular data (Ng and Schauenburg, 2010); rank-finiteness (Bruillard, Ng, Rowell and Wang, 2016) and the classification of modular categories of small rank; the extended Haagerup subfactor and its fusion categories (Bigelow, Morrison, Peters and Snyder, 2012), which no quantum group is known to give; Frobenius exact symmetric tensor categories in positive characteristic (Coulembier, Etingof and Ostrik); fusion 2-categories (Douglas and Reutter); the classification of topological orders in terms of higher fusion categories (Johnson-Freyd); the property F conjecture on braid group images, open.

**Sources.** Etingof, Gelaki, Nikshych and Ostrik, Tensor Categories (2015); Bakalov and Kirillov, Lectures on Tensor Categories and Modular Functors (2001); Turaev, Quantum Invariants of Knots and 3-Manifolds (2016).

**Mathlib.** `Mathlib/CategoryTheory/Monoidal` (`Braided`, `Rigid`, `Linear.lean`, `Center.lean`), `Mathlib/RingTheory/HopfAlgebra`, `Mathlib/Algebra/Lie`. Fusion and modular categories are not in Mathlib; the main theorems are stated where the monoidal library allows.

## Coverage

| MSC2020 class | Graduate volumes | Research volumes |
| --- | --- | --- |
| 01 History and biography | F12 (01A) | F15 (01A) |
| 03 Mathematical logic and foundations | F8 (03C), F9 (03E), F10 (03G), F11 (03B), F13 (03F) | F16 (03E), F17 (03E), F18 (03C), F19 (03C), F20 (03B, 03D, 03F), F21 (03D), F22 (03F), F23 (03B), F24 (03B); also X13 (03B) on shelf X |
| 18 Category theory (outside 18G) | F10 (18B, 18F), F14 (18M, 18D) | F23 (18N), F25 (18M); also X1 (18N) and X7 (18M) on shelf X |

The research fields of 03 named in the task are all covered: set theory (F16 large cardinals and forcing axioms, F17 descriptive set theory), model theory (F18 o-minimality and number theory, F19 stability, neostability and combinatorics), computability and reverse mathematics (F20, F21), proof theory (F22, with F13), homotopy type theory and univalent foundations (F23, with F11), formalized mathematics (F24, with F4).

## Changes from the first roadmap

1. **Re-levelled.** F2, F3 and F4 (old level 2) become undergraduate year 2. F5, F6 and F7 (old level 3) become undergraduate year 3: F5 and F7 build on year 2 volumes only, and F6 is year 3 because A10 and G13 need it and because a strong final year teaches it. F8, F9, F10 and F11 (old level 4) become graduate.
2. **F5 Computability.** Reordered so that it ends at a milestone: the chapters now run from Turing machines through incompleteness to the MRDP theorem (Hilbert's tenth problem), and gain a chapter on primitive recursion and the Ackermann function. Same budget.
3. **F6 Category Theory.** Gains a chapter on the adjoint functor theorems (the milestone) and makes "monoidal and cartesian closed categories" the home of the definitions that F14 develops.
4. **F7 Type Theory.** Gains a chapter on the strong normalization of System F (the milestone). Cut elimination stays here for intuitionistic propositional logic; the first-order case and its consequences move to the new F13.
5. **F9 Forcing.** Gains Easton's theorem; its chapters on large cardinals and descriptive set theory stay as first looks and point to F16 and F17.
6. **F10 Topos Theory.** Adds F3 as a prerequisite (classifying toposes and the topos form of Cohen's theorem need ordinals and cardinals), adds Giraud's theorem and a chapter on forcing as sheaves.
7. **F11 Homotopy Type Theory.** Its two last chapters (the simplicial model and cubical type theory) move to the new research volume F23; F11 now ends at the Freudenthal suspension theorem. Its Lean line states the incompatibility of univalence with Lean's proof irrelevance and gives the target: a written reason, or a model in simplicial sets.
8. **New graduate volumes.** F12 History of Mathematics (the class 01 had no volume), F13 Proof Theory (the class 03F had no volume), F14 Monoidal Categories (the class 18M had only one chapter of F6).
9. **New research volumes.** The old shelf F stopped at level 4, so the class 03 and the class 18 had no research volume on F, and the class 01 had none at all. New: F15 History of Modern Mathematics; F16 Large Cardinals and Inner Models; F17 Descriptive Set Theory and Borel Combinatorics; F18 O-Minimality and Diophantine Geometry; F19 Stability and Neostability; F20 Reverse Mathematics; F21 Algorithmic Randomness; F22 Proof Mining; F23 Univalent Foundations; F24 Large-Scale Formalization; F25 Tensor Categories.
10. **Not added.** Higher categories as a research field stay on shelf X as X1, since X2, X7 and X10 need them and they join F with G and A. No volume was merged, split or dropped.
11. **Budgets from the written volumes (2026-12-25).** The budget here is now the budget in `volume.yaml`: F1 363 (was 350), F4 367 (was 350), F7 435 (was 400), F9 510 (was 400), F13 525 (was 450, 2026-12-28).
