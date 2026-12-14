# Shelf X: Frontiers

Shelf X holds research programs that no single shelf owns. Each volume joins three or more shelves: its methods come from one part of mathematics and its problems from another, as when Langlands joins number theory, representation theory and geometry, or when Hodge theory proves inequalities about matroids. All volumes are at research level and assume the graduate core of the shelves they join. A research field that lives mainly on one shelf stays there (perfectoid spaces and prismatic cohomology on T, tropical geometry on G, the research of tensor categories on F), and shelf X uses it as a prerequisite.

## Summary

| Code | Title | Level | Year | Prerequisites | Pages |
| --- | --- | --- | --- | --- | --- |
| X1 | Higher Categories | research | | G10 | 450 |
| X2 | Derived Algebraic Geometry | research | | X1, G23 | 400 |
| X3 | The Langlands Program | research | | T11, T12 | 500 |
| X4 | Geometric Langlands | research | | X2, X3, A12 | 450 |
| X5 | Mirror Symmetry | research | | G15, G16, G23 | 450 |
| X6 | Condensed Mathematics | research | | A10, N7, G13 | 400 |
| X7 | Topological Field Theory | research | | X1, G18, C16, F25 | 400 |
| X8 | Homogeneous Dynamics | research | | N16, G12, T8 | 400 |
| X9 | Motives | research | | G19, A13 | 400 |
| X10 | Chromatic Homotopy Theory | research | | X1, G11 | 400 |
| X11 | Combinatorial Hodge Theory | research | | D13, G15, A12 | 400 |
| X12 | Quantum Topology | research | | X7, A12, G21 | 400 |
| X13 | Mathematics and Machine Learning | research | | F24, C12, D7 | 400 |
| X14 | Arithmetic Quantum Chaos | research | | N48, T11, X8 | 400 |
| X15 | Vertex Algebras and Moonshine | research | | T7, A8, C16 | 400 |

Totals: 15 volumes, 6,250 pages; by level: research 15 volumes, 6,250 pages.

## Research

### X1 Higher Categories

```yaml
code: X1
title: Higher Categories
slug: higher-categories
level: research
prereqs: [G10]
pages: 450
msc: [18N, 55U, 55P]
status: planned
```

**Why read it.** Derived categories forget too much: a cone is not functorial, and homotopy limits do not exist in them. ∞-categories keep the missing information, and since Lurie's books they are the working language of algebraic topology, derived algebraic geometry and the geometric Langlands program. This volume teaches that language so that X2, X4, X7 and X10 can use it.

**Milestone.** The stable ∞-category of spectra as the stabilization of the ∞-category of spaces, with the theorem that the homotopy category of every stable ∞-category is triangulated (Lurie, Higher Algebra, chapter 1).

**Chapters.** 1 Simplicial sets revisited; 2 Quasi-categories (Joyal); 3 Functors, limits and colimits in ∞-categories; 4 Adjunctions; 5 Straightening and unstraightening; 6 Presentable ∞-categories; 7 Stable ∞-categories; 8 Spectra as a stable ∞-category; 9 ∞-operads and $E_n$-algebras; 10 (∞,2)-categories in outline; 11 Higher categories in Lean: the state of `Mathlib/AlgebraicTopology/Quasicategory` and what is missing.

**Recent research.** Lurie's Higher Topos Theory (2009), Higher Algebra (2017 version) and the online book Kerodon; the unicity theorem for theories of (∞,n)-categories of Barwick and Schommer-Pries (2021); the model-independent treatment of Riehl and Verity in Elements of ∞-Category Theory (2022); Cisinski's Higher Categories and Homotopical Algebra (2019) and the synthetic approach of Cisinski, Cnossen, Nguyen and Walde; the theory of enriched ∞-categories of Gepner and Haugseng (2015); quasi-categories and Kan complexes in Mathlib, with the nerve of a category and the homotopy category of a quasi-category.

**Sources.** Lurie, Higher Topos Theory (2009); Cisinski, Higher Categories and Homotopical Algebra (2019); Land, Introduction to Infinity-Categories (2021).

**Mathlib.** `Mathlib/AlgebraicTopology/Quasicategory`, `Mathlib/AlgebraicTopology/SimplicialSet` (`KanComplex.lean`), `Mathlib/AlgebraicTopology/ModelCategory`, `Mathlib/CategoryTheory/Bicategory`. Limits, adjunctions and stability for ∞-categories are not in Mathlib; they are stated with a written reason.

### X2 Derived Algebraic Geometry

```yaml
code: X2
title: Derived Algebraic Geometry
slug: derived-algebraic-geometry
level: research
prereqs: [X1, G23]
pages: 400
msc: [14A, 14D, 18N]
status: planned
```

**Why read it.** Moduli spaces in algebraic geometry are often singular for no good reason, because an intersection is not transverse or an obstruction space is not zero. Derived algebraic geometry keeps the higher information that classical geometry throws away, so that these spaces become smooth in a derived sense, carry virtual classes and, in the case of Calabi-Yau targets, shifted symplectic forms.

**Milestone.** The theorem of Pantev, Toën, Vaquié and Vezzosi (2013): the derived moduli stack of perfect complexes on a Calabi-Yau variety of dimension $d$ carries a canonical $(2-d)$-shifted symplectic structure, and derived mapping stacks into a shifted symplectic target are shifted symplectic.

**Chapters.** 1 Simplicial commutative rings; 2 Derived schemes; 3 The cotangent complex; 4 Derived stacks and Lurie's representability theorem; 5 Deformation theory; 6 Virtual fundamental classes; 7 Shifted symplectic structures (Pantev, Toën, Vaquié, Vezzosi); 8 Quasi-coherent sheaves on stacks; 9 Ind-coherent sheaves; 10 Formal moduli problems and the Lurie-Pridham theorem; 11 Open directions: derived Donaldson-Thomas theory.

**Recent research.** Shifted symplectic structures (Pantev, Toën, Vaquié and Vezzosi, 2013) and the Darboux theorem for derived schemes with shifted symplectic structure of Brav, Bussi and Joyce (2019); shifted Poisson structures and their quantization (Calaque, Pantev, Toën, Vaquié and Vezzosi, 2017); the two volumes of Gaitsgory and Rozenblyum, A Study in Derived Algebraic Geometry (2017), which set up ind-coherent sheaves for the geometric Langlands program; Lurie's Spectral Algebraic Geometry; virtual classes for Calabi-Yau fourfolds by Oh and Thomas, and the theory of Donaldson-Thomas invariants of Calabi-Yau fourfolds; formal moduli problems and Koszul duality (Lurie; Pridham).

**Sources.** Toën, Derived algebraic geometry, EMS Surveys in Mathematical Sciences (2014); Gaitsgory and Rozenblyum, A Study in Derived Algebraic Geometry (2017); Lurie, Spectral Algebraic Geometry (online).

**Mathlib.** `Mathlib/AlgebraicGeometry`, `Mathlib/RingTheory/Kaehler`, `Mathlib/Algebra/Homology/DerivedCategory`, `Mathlib/AlgebraicTopology/SimplicialSet`. Derived schemes and derived stacks are not in Mathlib; the main theorems are stated with a written reason.

### X3 The Langlands Program

```yaml
code: X3
title: The Langlands Program
slug: langlands-program
level: research
prereqs: [T11, T12]
pages: 500
msc: [11F, 11R, 11S, 22E]
status: planned
```

**Why read it.** The Langlands program predicts that Galois representations, which carry arithmetic, match automorphic representations, which carry analysis, and that the match respects every natural operation. It contains class field theory, the modularity theorem behind Fermat's Last Theorem and the Sato-Tate conjecture as special cases, and it joins number theory, representation theory and algebraic geometry as no other program does.

**Milestone.** The local Langlands correspondence for $\mathrm{GL}_n$ over a $p$-adic field (Harris and Taylor, 2001; Henniart, 2000): a unique family of bijections between irreducible smooth representations of $\mathrm{GL}_n(F)$ and $n$-dimensional Frobenius-semisimple Weil-Deligne representations of $F$, which matches the $L$-factors and $\varepsilon$-factors of pairs.

**Chapters.** 1 Reciprocity from quadratic reciprocity to class field theory; 2 L-groups and functoriality; 3 The local Langlands correspondence for $\mathrm{GL}_n$ (Harris-Taylor; Henniart); 4 Langlands-Tunnell and base change; 5 The trace formula and endoscopy; 6 The fundamental lemma (Ngô); 7 Function fields: Drinfeld for $\mathrm{GL}_2$, L. Lafforgue for $\mathrm{GL}_n$, V. Lafforgue's automorphic to Galois direction for general reductive groups; 8 Shimura varieties and their cohomology; 9 Modularity lifting and potential automorphy; 10 The geometrization of local Langlands (Fargues-Scholze); 11 Open problems: functoriality, the Ramanujan conjecture, Artin's conjecture.

**Recent research.** Ngô's proof of the fundamental lemma (2010); V. Lafforgue's construction of the automorphic to Galois direction for reductive groups over function fields (2018); Scholze's construction of Galois representations attached to torsion classes (2015) and the theorem of Harris, Lan, Taylor and Thorne (2016); the geometrization of the local Langlands correspondence by Fargues and Scholze (2021); the proof of the Sato-Tate conjecture for elliptic curves over totally real fields (Barnet-Lamb, Geraghty, Harris and Taylor, 2011); the modularity of elliptic curves over imaginary quadratic fields in many cases, from the ten-author paper on potential automorphy (2023); the symmetric power functoriality for holomorphic modular forms of Newton and Thorne (2021); the modularity of abelian surfaces in many cases (Boxer, Calegari, Gee and Pilloni, 2021).

**Sources.** Bump, Automorphic Forms and Representations (1997); Gelbart, An elementary introduction to the Langlands program, Bull. AMS (1984); Harris and Taylor, The Geometry and Cohomology of Some Simple Shimura Varieties (2001).

**Mathlib.** `Mathlib/NumberTheory/ModularForms` (congruence subgroups, Eisenstein series, $q$-expansions), `Mathlib/NumberTheory/LSeries`, `Mathlib/RepresentationTheory`, `Mathlib/LinearAlgebra/Matrix/SpecialLinearGroup.lean`. Automorphic representations and the correspondences are not in Mathlib; the FLT project of Buzzard builds part of what chapter 9 needs.

### X4 Geometric Langlands

```yaml
code: X4
title: Geometric Langlands
slug: geometric-langlands
level: research
prereqs: [X2, X3, A12]
pages: 450
msc: [14D, 22E, 14F]
status: planned
```

**Why read it.** Over a complex curve the Langlands correspondence becomes an equivalence of categories: sheaves on the moduli of bundles on one side, sheaves on the moduli of local systems for the dual group on the other. It was proved in 2024, and the proof is a case study in what higher categories and derived geometry can do.

**Milestone.** The proof of the geometric Langlands conjecture in 2024 by Gaitsgory, Raskin and their coauthors: for a smooth projective curve over a field of characteristic 0 and a reductive group $G$, the category of D-modules on $\mathrm{Bun}_G$ is equivalent to the category of ind-coherent sheaves with nilpotent singular support on the stack of de Rham local systems for the dual group.

**Chapters.** 1 The stack $\mathrm{Bun}_G$ and Hecke operators; 2 Geometric class field theory; 3 Local systems and Hecke eigensheaves; 4 Geometric Satake revisited; 5 Opers, the Hitchin system and the Beilinson-Drinfeld construction; 6 The categorical conjecture and the role of nilpotent singular support (Arinkin-Gaitsgory); 7 The proof of 2024: the structure of the argument; 8 Betti and restricted variants, and the link to function fields; 9 Relation with mirror symmetry and four-dimensional gauge theory (Kapustin-Witten); 10 Relative Langlands duality; 11 Open directions.

**Recent research.** The formulation of the conjecture with nilpotent singular support by Arinkin and Gaitsgory (2015); the restricted variant and its trace formula by Arinkin, Gaitsgory, Kazhdan, Raskin, Rozenblyum and Varshavsky; the series of five papers (2024) by Gaitsgory and Raskin with Arinkin, Beraldo, Campbell, Chen, Faergeman, Lin and Rozenblyum that proves the de Rham conjecture; the Breakthrough Prize to Gaitsgory (2025); relative Langlands duality of Ben-Zvi, Sakellaridis and Venkatesh (2024 preprint); the link to $\mathcal{N} = 4$ gauge theory of Kapustin and Witten (2007).

**Sources.** Frenkel, Lectures on the Langlands program and conformal field theory (2007); Gaitsgory and Rozenblyum, A Study in Derived Algebraic Geometry (2017); Arinkin and Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture, Selecta Math. (2015).

**Mathlib.** Little support: `Mathlib/AlgebraicGeometry` has schemes but not stacks, D-modules or ind-coherent sheaves. The milestone is stated with a written reason.

### X5 Mirror Symmetry

```yaml
code: X5
title: Mirror Symmetry
slug: mirror-symmetry
level: research
prereqs: [G15, G16, G23]
pages: 450
msc: [14J, 53D, 14N, 81T]
status: planned
```

**Why read it.** String theory predicted in 1991 that counts of rational curves on a Calabi-Yau threefold are given by period integrals on a different, mirror threefold. The predictions were right, and mirror symmetry is now a bridge between symplectic geometry and algebraic geometry that physics found and mathematics is still proving.

**Milestone.** The genus zero mirror theorem for the quintic threefold (Givental, 1996; Lian, Liu and Yau, 1997): the generating function of genus 0 Gromov-Witten invariants of the quintic equals the function computed from the periods of its mirror, as Candelas, de la Ossa, Green and Parkes predicted.

**Chapters.** 1 Calabi-Yau manifolds; 2 Hodge numbers and the mirror; 3 The quintic threefold and the predictions of Candelas, de la Ossa, Green and Parkes (1991); 4 Gromov-Witten invariants of Calabi-Yau threefolds; 5 The genus zero mirror theorem (Givental; Lian, Liu, Yau); 6 Derived categories of coherent sheaves; 7 Fukaya categories; 8 Homological mirror symmetry (Kontsevich, 1994); 9 The SYZ conjecture (Strominger, Yau, Zaslow, 1996); 10 The Gross-Siebert program and scattering diagrams; 11 Known cases of homological mirror symmetry.

**Recent research.** The reconstruction of mirrors from toric degenerations by Gross and Siebert (2011); mirrors of log Calabi-Yau surfaces (Gross, Hacking and Keel, 2015) and canonical bases for cluster algebras (Gross, Hacking, Keel and Kontsevich, 2018); homological mirror symmetry for Calabi-Yau hypersurfaces in projective space (Sheridan, 2015); the description of wrapped Fukaya categories by Ganatra, Pardon and Shende (2020); Yang Li's work on metric SYZ fibrations for Calabi-Yau hypersurfaces near a large complex structure limit; enumerative mirror symmetry in higher genus and the work on BCOV theory.

**Sources.** Hori, Katz, Klemm, Pandharipande, Thomas, Vafa, Vakil and Zaslow, Mirror Symmetry (Clay Mathematics Monographs, 2003); Cox and Katz, Mirror Symmetry and Algebraic Geometry (1999); Aspinwall and others, Dirichlet Branes and Mirror Symmetry (2009).

**Mathlib.** Little support: `Mathlib/Geometry/Manifold` and `Mathlib/AlgebraicGeometry` give the base objects, but not Gromov-Witten invariants or Fukaya categories.

### X6 Condensed Mathematics

```yaml
code: X6
title: Condensed Mathematics
slug: condensed-mathematics
level: research
prereqs: [A10, N7, G13]
pages: 400
msc: [18F, 46A, 14F, 13D]
status: planned
```

**Why read it.** Topological abelian groups do not form an abelian category, so homological algebra and functional analysis never fit together. Clausen and Scholze replace topological spaces by condensed sets, which fixes this, and then build analytic geometry over the real numbers and the $p$-adic numbers on one footing. Its central theorem was the first research result checked in Lean within two years.

**Milestone.** The main theorem of liquid vector spaces (Clausen and Scholze), checked in Lean by the liquid tensor experiment in 2022: for $0 < p' < p \leq 1$, a profinite set $S$ and a $p$-Banach space $V$, $\operatorname{Ext}^i(\mathcal{M}_{p'}(S), V) = 0$ for all $i \geq 1$.

**Chapters.** 1 What goes wrong with topological abelian groups; 2 Profinite sets and extremally disconnected sets; 3 Condensed sets; 4 Condensed abelian groups and their homological algebra; 5 Solid modules; 6 Liquid vector spaces; 7 The liquid tensor experiment (Lean, completed in 2022); 8 Analytic rings; 9 Light condensed sets; 10 A first look at analytic stacks.

**Recent research.** The lectures of Scholze on condensed mathematics (2019) and on analytic geometry (2020), and of Clausen and Scholze on complex geometry (2022); pyknotic sets (Barwick and Haine, 2019), a variant built on the same site; the completion of the liquid tensor experiment in July 2022; light condensed sets and the course on analytic stacks of Clausen and Scholze (2023 to 2024); condensed sets, light condensed sets and solid modules in Mathlib.

**Sources.** Scholze, Lectures on Condensed Mathematics (2019); Scholze, Lectures on Analytic Geometry (2020); Clausen and Scholze, Condensed Mathematics and Complex Geometry (lecture notes, 2022).

**Mathlib.** `Mathlib/Condensed` (`Light`, `Solid.lean`, `Discrete`), `Mathlib/Topology/Category` (`Profinite`, `LightProfinite`, `Stonean`), `Mathlib/CategoryTheory/Sites`. The milestone was proved in Lean 3 by the liquid tensor experiment and ported in part.

### X7 Topological Field Theory

```yaml
code: X7
title: Topological Field Theory
slug: topological-field-theory
level: research
prereqs: [X1, G18, C16, F25]
pages: 400
msc: [57K, 57R, 81T, 18M]
status: planned
```

**Why read it.** A topological field theory is a functor from manifolds and cobordisms to an algebraic category. The idea comes from physics, it turns modular tensor categories into invariants of 3-manifolds, and in its extended form it says that a whole theory is fixed by what it assigns to a point. It also classifies the invertible phases of matter.

**Milestone.** The cobordism hypothesis (Baez and Dolan; Lurie's 2009 outline): a framed fully extended $n$-dimensional topological field theory with values in a symmetric monoidal $(\infty,n)$-category $\mathcal{C}$ is fixed by its value on a point, which may be any fully dualizable object of $\mathcal{C}$; with the theorem of Douglas, Schommer-Pries and Snyder that fusion categories are fully dualizable, so each gives a 3-dimensional local field theory.

**Chapters.** 1 Atiyah's axioms and the bordism category; 2 Two-dimensional theories and Frobenius algebras; 3 Chern-Simons theory and the Jones polynomial (Witten, 1989); 4 Modular tensor categories and Reshetikhin-Turaev invariants; 5 Fusion categories and Turaev-Viro state sums; 6 Extended field theories and higher bordism categories; 7 The cobordism hypothesis (Baez-Dolan; Lurie's outline); 8 Dualizable tensor categories; 9 Factorization algebras; 10 Invertible field theories, anomalies and the classification of Freed and Hopkins; 11 Open problems.

**Recent research.** Lurie's outline of the proof of the cobordism hypothesis (2009) and the later proofs in progress, including the geometric cobordism hypothesis of Grady and Pavlov (preprint); dualizable tensor categories (Douglas, Schommer-Pries and Snyder, 2020); the classification of reflection positive invertible field theories and its use for topological phases of matter (Freed and Hopkins, 2021); factorization algebras in quantum field theory (Costello and Gwilliam, two volumes, 2017 and 2021); the factorization homology of Ayala and Francis; fusion 2-categories and the classification of topological orders in dimension 3+1 (Douglas and Reutter; Johnson-Freyd).

**Sources.** Freed, Lectures on Field Theory and Topology (CBMS, 2019); Lurie, On the classification of topological field theories (2009); Turaev, Quantum Invariants of Knots and 3-Manifolds (2016).

**Mathlib.** `Mathlib/Geometry/Manifold/Bordism.lean`, `Mathlib/CategoryTheory/Monoidal` (`Braided`, `Rigid`), `Mathlib/CategoryTheory/Bicategory`. Bordism categories and field theories are not in Mathlib; the milestone is stated with a written reason.

### X8 Homogeneous Dynamics

```yaml
code: X8
title: Homogeneous Dynamics
slug: homogeneous-dynamics
level: research
prereqs: [N16, G12, T8]
pages: 400
msc: [37A, 22E, 11J, 11H]
status: planned
```

**Why read it.** A question about the values of a quadratic form at integer points, or about how well a pair of reals can be approximated by rationals, becomes a question about orbits of a group on a space of lattices. The rigidity of those orbits then answers it. This volume joins ergodic theory, Lie groups and number theory.

**Milestone.** Ratner's measure classification theorem (1991): every ergodic invariant probability measure for a unipotent flow on $G/\Gamma$ is algebraic; with Margulis's proof of the Oppenheim conjecture as the first use.

**Chapters.** 1 Lattices and homogeneous spaces; 2 The Mautner phenomenon and the Howe-Moore theorem; 3 The horocycle flow; 4 Ratner's theorems; 5 Margulis's proof of the Oppenheim conjecture; 6 Equidistribution of unipotent orbits; 7 The Littlewood conjecture and the theorem of Einsiedler, Katok and Lindenstrauss; 8 Measure rigidity for diagonal actions; 9 Counting lattice points; 10 Stationary measures and the work of Benoist and Quint; 11 Teichmüller dynamics: the theorems of Eskin, Mirzakhani and Mohammadi; 12 Effective equidistribution.

**Recent research.** The classification of stationary measures for random walks on homogeneous spaces (Benoist and Quint, 2011); the classification of invariant measures and orbit closures for the $\mathrm{SL}_2(\mathbb{R})$ action on moduli spaces of translation surfaces (Eskin and Mirzakhani, 2018; Eskin, Mirzakhani and Mohammadi, 2015); Mirzakhani's Fields Medal (2014) and Lindenstrauss's (2010); effective equidistribution of unipotent orbits with polynomial rates, by Lindenstrauss, Mohammadi, Wang and coauthors; the Littlewood conjecture, still open, with the set of exceptions of Hausdorff dimension zero (Einsiedler, Katok and Lindenstrauss, 2006).

**Sources.** Einsiedler and Ward, Ergodic Theory with a View towards Number Theory (2011); Morris, Ratner's Theorems on Unipotent Flows (2005); Einsiedler, Lindenstrauss and Ward, Entropy in Ergodic Theory and Homogeneous Dynamics (online).

**Mathlib.** `Mathlib/Dynamics/Ergodic`, `Mathlib/MeasureTheory/Group/FundamentalDomain.lean`, `Mathlib/LinearAlgebra/Matrix/SpecialLinearGroup.lean`, `Mathlib/Analysis/Complex/UpperHalfPlane`. Ratner's theorems are not in Mathlib; they are stated where the library has the Haar measure on $G/\Gamma$.

### X9 Motives

```yaml
code: X9
title: Motives
slug: motives
level: research
prereqs: [G19, A13]
pages: 400
msc: [14F, 14C, 19E, 11G]
status: planned
```

**Why read it.** Grothendieck asked for a universal cohomology theory through which all others factor. The full theory is still conjectural, but the parts that exist proved the Milnor and Bloch-Kato conjectures, compute stable homotopy groups of spheres and explain the numbers that appear as periods. It joins algebraic geometry, K-theory and number theory.

**Milestone.** Voevodsky's proof of the Milnor conjecture: for a field $k$ of characteristic not 2, the norm residue map $K^M_n(k)/2 \to H^n_{\text{et}}(k, \mathbb{Z}/2)$ is an isomorphism for all $n$.

**Chapters.** 1 Weil cohomology theories; 2 Pure motives; 3 Grothendieck's standard conjectures; 4 Mixed motives as a conjectural theory; 5 Bloch's higher Chow groups and motivic cohomology; 6 $\mathbb{A}^1$-homotopy theory (Morel-Voevodsky); 7 Voevodsky's triangulated category of motives; 8 Voevodsky's proof of the Milnor conjecture, in outline; 9 The Bloch-Kato conjecture: the structure of the proof by Rost and Voevodsky; 10 Periods (Kontsevich-Zagier) and mixed Tate motives.

**Recent research.** Voevodsky's proof of the Bloch-Kato conjecture (2011); Brown's theorem that the motivic multiple zeta values span the periods of mixed Tate motives over $\mathbb{Z}$ (2012); the book of Cisinski and Déglise on triangulated categories of mixed motives (2019); the computation of stable homotopy groups of spheres through motivic homotopy theory (Isaksen, Wang and Xu); norms in motivic homotopy theory (Bachmann and Hoyois, 2021); motivic infinite loop spaces (Elmanto, Hoyois, Khan, Sosnilo and Yakerson, 2021); the standard conjectures, open.

**Sources.** Mazza, Voevodsky and Weibel, Lecture Notes on Motivic Cohomology (2006); André, Une introduction aux motifs (2004); Morel and Voevodsky, $\mathbb{A}^1$-homotopy theory of schemes, Publ. IHES (1999).

**Mathlib.** `Mathlib/AlgebraicGeometry/Sites` (`Etale.lean`, `ElladicCohomology.lean`), `Mathlib/AlgebraicGeometry`. Motives and Milnor K-theory are not in Mathlib; the milestone is stated with a written reason.

### X10 Chromatic Homotopy Theory

```yaml
code: X10
title: Chromatic Homotopy Theory
slug: chromatic-homotopy-theory
level: research
prereqs: [X1, G11]
pages: 400
msc: [55N, 55P, 55Q, 14L]
status: planned
```

**Why read it.** The stable homotopy groups of spheres look random, but Quillen found that complex cobordism is governed by formal groups, and the heights of formal groups sort stable homotopy into layers. This volume teaches the organizing theorems and the 2023 disproof of the telescope conjecture, where algebra, number theory and higher categories meet topology.

**Milestone.** The nilpotence theorem of Devinatz, Hopkins and Smith (1988): a map between finite spectra is nilpotent if and only if it induces a nilpotent map in complex cobordism, with its corollary, the thick subcategory theorem.

**Chapters.** 1 Complex-oriented cohomology theories; 2 Formal group laws and the Lazard ring; 3 Quillen's theorem on complex cobordism; 4 The Landweber exact functor theorem; 5 Morava K-theories and Lubin-Tate theory; 6 The nilpotence theorem (Devinatz, Hopkins, Smith); 7 The periodicity theorem (Hopkins, Smith); 8 Chromatic convergence; 9 The Kervaire invariant problem (Hill, Hopkins, Ravenel); 10 The telescope conjecture and its disproof (Burklund, Hahn, Levy, Schlank, 2023); 11 Algebraic K-theory and redshift.

**Recent research.** The solution of the Kervaire invariant problem in all dimensions except 126 (Hill, Hopkins and Ravenel, 2016) and the construction of a manifold of Kervaire invariant one in dimension 126 (Lin, Wang and Xu, 2024 preprint); the disproof of the telescope conjecture (Burklund, Hahn, Levy and Schlank, 2023 preprint); the redshift theorem for algebraic K-theory (Hahn and Wilson, 2022; Burklund, Schlank and Yuan with the chromatic Nullstellensatz); the asymptotic algebraicity of chromatic homotopy theory (Barthel, Schlank and Stapleton, 2020); the computation of stable stems up to dimension 90 and beyond by Isaksen, Wang and Xu.

**Sources.** Ravenel, Nilpotence and Periodicity in Stable Homotopy Theory (1992); Ravenel, Complex Cobordism and Stable Homotopy Groups of Spheres (2003); Lurie, Chromatic Homotopy Theory (lecture notes, 2010).

**Mathlib.** `Mathlib/RingTheory/FormalGroup`, `Mathlib/RingTheory/PowerSeries`, `Mathlib/AlgebraicTopology`. Spectra and complex cobordism are not in Mathlib; the milestone is stated with a written reason.

### X11 Combinatorial Hodge Theory

```yaml
code: X11
title: Combinatorial Hodge Theory
slug: combinatorial-hodge-theory
level: research
prereqs: [D13, G15, A12]
pages: 400
msc: [05B, 05E, 14C, 14T, 20F]
status: planned
```

**Why read it.** Many sequences in combinatorics are log-concave, and for decades nobody knew why. Huh and his coauthors showed that the reason is Hodge theory: the hard Lefschetz theorem and the Hodge-Riemann relations hold for rings built from matroids, with no variety behind them. The same idea, in the hands of Elias and Williamson, proved the positivity of Kazhdan-Lusztig polynomials for all Coxeter groups.

**Milestone.** The theorem of Adiprasito, Huh and Katz (2018): the Chow ring of every matroid satisfies Poincaré duality, the hard Lefschetz theorem and the Hodge-Riemann relations; as a corollary, the coefficients of the characteristic polynomial of a matroid form a log-concave sequence (the Heron-Rota-Welsh conjecture).

**Chapters.** 1 Log-concave sequences in combinatorics; 2 Matroids and their characteristic polynomials; 3 The Kähler package of a smooth projective variety; 4 Huh's proof of Read's conjecture for matroids realizable over a field; 5 Chow rings of matroids and Bergman fans; 6 The Kähler package for matroids (Adiprasito, Huh, Katz); 7 Lorentzian polynomials and Mason's conjecture; 8 Intersection cohomology of matroids and the top-heavy conjecture; 9 Kazhdan-Lusztig polynomials of matroids; 10 Soergel bimodules and the Hodge theory of Elias and Williamson; 11 Open problems.

**Recent research.** Huh's proof of Read's conjecture for matroids realizable over a field of characteristic 0 (2012); the Kähler package for matroids (Adiprasito, Huh and Katz, 2018); Lorentzian polynomials (Brändén and Huh, 2020) and the proofs of the strongest form of Mason's conjecture by Anari, Liu, Oveis Gharan and Vinzant and by Brändén and Huh; Lagrangian geometry of matroids (Ardila, Denham and Huh, 2023); the singular Hodge theory of matroids and the top-heavy conjecture (Braden, Huh, Matherne, Proudfoot and Wang); the Hodge theory of Soergel bimodules (Elias and Williamson, 2014); Huh's Fields Medal (2022).

**Sources.** Baker, Hodge theory in combinatorics, Bull. AMS (2018); Huh, Combinatorics and Hodge theory (ICM 2022 proceedings); Elias, Makisumi, Thiel and Williamson, Introduction to Soergel Bimodules (2020).

**Mathlib.** `Mathlib/Combinatorics/Matroid`. Chow rings of matroids and Lorentzian polynomials are not in Mathlib; the log-concavity corollary can be stated, the Kähler package with a written reason.

### X12 Quantum Topology

```yaml
code: X12
title: Quantum Topology
slug: quantum-topology
level: research
prereqs: [X7, A12, G21]
pages: 400
msc: [57K, 57R, 17B, 81T]
status: planned
```

**Why read it.** The Jones polynomial came from operator algebras, and its explanation came from quantum groups and physics. Its categorification, Khovanov homology, then detected the unknot and gave a combinatorial proof of a theorem from gauge theory. This volume joins knot theory, representation theory, gauge theory and physics.

**Milestone.** The theorem of Kronheimer and Mrowka (2011): Khovanov homology detects the unknot; with Rasmussen's combinatorial proof of the Milnor conjecture on the slice genus of torus knots as the second use of knot homology.

**Chapters.** 1 The Jones polynomial and the Kauffman bracket; 2 Quantum groups and the Reshetikhin-Turaev link invariants; 3 Khovanov homology; 4 Rasmussen's invariant and the slice genus; 5 Instanton and Heegaard Floer homology of knots; 6 Khovanov homology detects the unknot (Kronheimer-Mrowka); 7 Categorification of quantum groups (Khovanov-Lauda, Rouquier) and Webster's knot homologies; 8 Stable homotopy refinements (Lipshitz-Sarkar); 9 Skein modules and skein lasagna modules of 4-manifolds; 10 The volume conjecture and quantum modularity; 11 3-manifold invariants from vertex algebras; 12 Open problems: does the Jones polynomial detect the unknot.

**Recent research.** Unknot detection by Khovanov homology (Kronheimer and Mrowka, 2011); Rasmussen's invariant and the slice genus (2010); Piccirillo's proof that the Conway knot is not slice (2020); a Khovanov stable homotopy type (Lipshitz and Sarkar, 2014); Webster's knot invariants from categorified quantum groups; the 3-manifold invariants $\hat{Z}$ of Gukov, Pei, Putrov and Vafa and their predictions; the theorem of Ren and Willis that skein lasagna modules from Khovanov homology detect exotic smooth structures on 4-manifolds (2024 preprint); the volume conjecture, open.

**Sources.** Ohtsuki, Quantum Invariants (2002); Turaev, Quantum Invariants of Knots and 3-Manifolds (2016); Bar-Natan, On Khovanov's categorification of the Jones polynomial, Algebr. Geom. Topol. (2002).

**Mathlib.** Little support: Mathlib has no knots or links. `Mathlib/CategoryTheory/Monoidal/Braided` and `Mathlib/Algebra/Lie` give the algebra; the milestone is stated with a written reason.

### X13 Mathematics and Machine Learning

```yaml
code: X13
title: Mathematics and Machine Learning
slug: mathematics-and-machine-learning
level: research
prereqs: [F24, C12, D7]
pages: 400
msc: [68T, 68V, 03B, 05D]
status: planned
```

**Why read it.** Since 2021 machine learning has found counterexamples in graph theory, new constructions in combinatorics, faster matrix multiplication schemes and formal proofs of olympiad problems. This volume teaches what these systems did, how their results were checked, and where the claims stop, so that you can use them and judge them.

**Milestone.** The search-and-verify method: a learning system proposes candidates (constructions, programs, proofs) and an exact checker (a program or the Lean kernel) accepts or rejects them; with two worked cases, the cap set constructions of FunSearch and the formal solutions of AlphaProof at the 2024 International Mathematical Olympiad.

**Chapters.** 1 What a machine can contribute to mathematics; 2 Learning as a source of conjectures: knots and Kazhdan-Lusztig polynomials; 3 Reinforcement learning for counterexamples in graph theory; 4 Program search with language models: FunSearch and cap sets; 5 Evolutionary search for algorithms: AlphaTensor and AlphaEvolve; 6 Language models for formal proof: premise selection and tactic prediction; 7 Benchmarks: miniF2F, PutnamBench and their limits; 8 AlphaGeometry and synthetic data; 9 Formal olympiad proofs: AlphaProof and later systems; 10 Autoformalization; 11 How to judge a machine result: verification, reproducibility and credit; 12 Open problems.

**Recent research.** The use of learned models to find conjectures in knot theory and representation theory (Davies and others, Nature, 2021); counterexamples to conjectures in graph theory by reinforcement learning (Wagner, 2021); matrix multiplication schemes found by AlphaTensor (Fawzi and others, 2022); larger cap sets found by FunSearch (Romera-Paredes and others, Nature, 2023); AlphaGeometry (Trinh and others, Nature, 2024); AlphaProof's formal solutions to four of the six problems of the 2024 International Mathematical Olympiad, a silver-medal score; natural-language solutions to five of the six problems of the 2025 Olympiad by systems from Google DeepMind and OpenAI; AlphaEvolve's scheme for $4 \times 4$ complex matrices with 48 multiplications (2025); the LeanDojo toolkit and the benchmarks miniF2F and PutnamBench.

**Sources.** Williamson, Is deep learning a useful tool for the pure mathematician?, Bull. AMS (2024); Shalev-Shwartz and Ben-David, Understanding Machine Learning (2014); Avigad, Mathematics and the formal turn, Bull. AMS (2024).

**Mathlib.** Mathlib is both the training data and the checker of the systems in chapters 6 to 10: `Mathlib/Tactic` for the automation, `Mathlib/Combinatorics/Additive` and `Mathlib/Combinatorics/SimpleGraph` for the worked cases.

### X14 Arithmetic Quantum Chaos

```yaml
code: X14
title: Arithmetic Quantum Chaos
slug: arithmetic-quantum-chaos
level: research
prereqs: [N48, T11, X8]
pages: 400
msc: [81Q, 58J, 11F, 37D]
status: planned
```

**Why read it.** Quantum ergodicity (N48) says that most high-frequency eigenfunctions on a chaotic surface spread out evenly. On arithmetic surfaces the Hecke operators give extra symmetry, and with it one can prove that every eigenfunction does. The proof joins automorphic forms, the measure rigidity of homogeneous dynamics and analytic number theory, and is one of the clearest places to see three shelves work as one.

**Milestone.** Lindenstrauss's arithmetic quantum unique ergodicity (2006): on a compact arithmetic hyperbolic surface, Hecke-Maass eigenforms equidistribute as the eigenvalue grows; with Soundararajan's proof that no mass escapes on the modular surface (2010), which completes the case of $\mathrm{SL}_2(\mathbb{Z}) \backslash \mathbb{H}$.

**Chapters.** 1 From quantum ergodicity to the arithmetic question; 2 Arithmetic hyperbolic surfaces and quaternion algebras; 3 Hecke operators and Hecke-Maass forms; 4 Microlocal lifts and invariant quantum limits; 5 Positive entropy from the Hecke correspondence (Bourgain and Lindenstrauss); 6 Measure rigidity for diagonal flows; 7 Arithmetic quantum unique ergodicity (Lindenstrauss); 8 No escape of mass on the modular surface (Soundararajan); 9 Holomorphic quantum unique ergodicity (Holowinsky and Soundararajan); 10 Quantum variance and L-functions; 11 Graphs, random waves and random matrices; 12 Open problems: rates, sup norms and non-arithmetic surfaces.

**Recent research.** Arithmetic quantum unique ergodicity for compact arithmetic surfaces (Lindenstrauss, 2006) and no escape of mass on the modular surface (Soundararajan, 2010); quantum unique ergodicity for holomorphic Hecke eigenforms (Holowinsky and Soundararajan, 2010); quantum variance and its link to central values of L-functions; bounds for sup norms of Hecke-Maass forms; quantum unique ergodicity on large regular graphs and for joint quasimodes (Brooks and Lindenstrauss, 2014); the analytic side, entropy bounds and the fractal uncertainty principle, is in N48. Open: quantum unique ergodicity for non-arithmetic surfaces, and effective rates in the arithmetic case.

**Sources.** Zworski, Semiclassical Analysis (2012); Zelditch, Eigenfunctions of the Laplacian on a Riemannian Manifold (CBMS, 2017); Sarnak, Recent progress on the quantum unique ergodicity conjecture, Bull. AMS (2011).

**Mathlib.** `Mathlib/Analysis/InnerProductSpace/Spectrum.lean`, `Mathlib/Dynamics/Ergodic`, `Mathlib/NumberTheory/ModularForms`, `Mathlib/Analysis/Distribution`. Semiclassical measures and Maass forms are not in Mathlib; the milestone is stated with a written reason.

### X15 Vertex Algebras and Moonshine

```yaml
code: X15
title: Vertex Algebras and Moonshine
slug: vertex-algebras-and-moonshine
level: research
prereqs: [T7, A8, C16]
pages: 400
msc: [17B, 11F, 20D, 81T]
status: planned
```

**Why read it.** The coefficient 196884 of the $j$-function is one more than the dimension of the smallest representation of the Monster group. Explaining this coincidence took a new algebraic structure from string theory, the vertex algebra, and the explanation joins finite groups, modular forms and conformal field theory. New moonshines, for the Mathieu groups and beyond, are still open.

**Milestone.** Borcherds's proof of the monstrous moonshine conjecture of Conway and Norton (1992): for each element $g$ of the Monster, the graded trace of $g$ on the moonshine module of Frenkel, Lepowsky and Meurman is the Hauptmodul of a genus zero group.

**Chapters.** 1 The $j$-function and McKay's observation; 2 The Monster and the Leech lattice; 3 Vertex operator algebras: axioms and first examples; 4 Lattice vertex algebras; 5 The moonshine module of Frenkel, Lepowsky and Meurman; 6 Generalized Kac-Moody algebras and the Monster Lie algebra; 7 Borcherds's proof of the Conway-Norton conjecture; 8 Modular invariance of characters (Zhu); 9 Holomorphic vertex algebras of central charge 24 and Schellekens' list; 10 Mathieu moonshine and the elliptic genus of K3 surfaces; 11 Umbral moonshine and mock modular forms; 12 Open problems: the uniqueness of the moonshine module.

**Recent research.** The observation of Eguchi, Ooguri and Tachikawa that the elliptic genus of K3 surfaces decomposes into representations of the Mathieu group $M_{24}$ (2011) and Gannon's proof of the existence of the modules (2016); umbral moonshine (Cheng, Duncan and Harvey, 2014) and its proof by Duncan, Griffin and Ono (2015); the classification of holomorphic vertex operator algebras of central charge 24 with nonzero weight-one space, completed through the work of van Ekeren, Möller, Scheithauer, Lam, Shimakura and others; the uniqueness of the moonshine module, open.

**Sources.** Frenkel, Lepowsky and Meurman, Vertex Operator Algebras and the Monster (1988); Gannon, Moonshine beyond the Monster (2006); Kac, Vertex Algebras for Beginners (1998).

**Mathlib.** `Mathlib/Algebra/Vertex` (`VertexOperator.lean`, `HVertexOperator.lean`), `Mathlib/Algebra/Lie`, `Mathlib/NumberTheory/ModularForms`. Vertex operator algebras in full and the Monster are not in Mathlib; the milestone is stated with a written reason.

## Shelves joined

| Code | Title | Shelves joined | MSC classes |
| --- | --- | --- | --- |
| X1 | Higher Categories | F, G, A | 18, 55 |
| X2 | Derived Algebraic Geometry | G, A, F | 14, 18 |
| X3 | The Langlands Program | T, A, G | 11, 22 |
| X4 | Geometric Langlands | G, A, T, F | 14, 22 |
| X5 | Mirror Symmetry | G, A, C | 14, 53, 81 |
| X6 | Condensed Mathematics | A, N, G, F | 18, 46, 14, 13 |
| X7 | Topological Field Theory | G, C, F, A | 57, 81, 18 |
| X8 | Homogeneous Dynamics | N, G, T | 37, 22, 11 |
| X9 | Motives | G, A, T | 14, 19, 11 |
| X10 | Chromatic Homotopy Theory | G, A, F | 55, 14 |
| X11 | Combinatorial Hodge Theory | D, G, A | 05, 14, 20 |
| X12 | Quantum Topology | G, A, C, F | 57, 17, 81 |
| X13 | Mathematics and Machine Learning | F, C, D | 68, 03, 05 |
| X14 | Arithmetic Quantum Chaos | N, T, C, G | 81, 58, 11, 37 |
| X15 | Vertex Algebras and Moonshine | T, A, C | 17, 11, 20, 81 |

## Changes from the first roadmap

1. **Kept with the same code, prerequisites and budget.** X1, X2, X3, X4, X5, X8, X9, X10. Small changes to chapters: X1 gains a chapter on straightening; X2 names Lurie's representability theorem and gains a chapter on derived Donaldson-Thomas theory; X3 gains a chapter on modularity lifting and potential automorphy; X4 gains a chapter on relative Langlands duality; X5 gains a chapter on the Gross-Siebert program; X8 gains chapters on stationary measures and Teichmüller dynamics; X10 gains a chapter on redshift.
2. **X6 Condensed Mathematics.** Adds G13 as a prerequisite: analytic rings and analytic stacks (chapters 8 and 10) need schemes. Now joins four shelves.
3. **X7 Topological Field Theory.** Adds F25 (Tensor Categories) as a prerequisite, because chapters 4, 5 and 8 build field theories from modular and fusion categories. The knot side (the Jones polynomial beyond Witten's construction) moves to the new X12, and a chapter on dualizable tensor categories replaces it.
4. **New volumes.** X11 Combinatorial Hodge Theory (D, G, A); X12 Quantum Topology (G, A, C, F); X13 Mathematics and Machine Learning (F, C, D); X14 Arithmetic Quantum Chaos (N, T, C, G); X15 Vertex Algebras and Moonshine (T, A, C).
5. **Not added to X, with the reason.** Perfectoid spaces and prismatic cohomology stay on T14 as in the first roadmap. Tropical geometry is a field of shelf G. Random geometry and Liouville quantum gravity belong to shelf P. Tensor categories as a research field are on F25, and X7 and X12 use them.
6. **X10 note.** Chromatic homotopy theory lives mainly on shelf G. It stays on X because it uses higher categories (F), formal groups (A) and, in Lubin-Tate theory, local number theory; if shelf G takes it, its code can move without change to its content.
