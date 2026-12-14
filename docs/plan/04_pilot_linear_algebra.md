# 04 The pilot: A1 Linear Algebra and A2 Advanced Linear Algebra

This file is the plan of the two pilot volumes. It decides, for A1 Linear Algebra (undergraduate, year 1, about 500 pages) and A2 Advanced Linear Algebra (undergraduate, year 1, about 450 pages), the reader, the outcomes, the prerequisites, the parts, the page budget of each chapter, and for each chapter its sections, its main definitions and theorems with their labels, its figures, its exercise themes, its algorithms with their Go listings, and its Lean plan with the Mathlib declaration that each theorem maps to. It then decides the order in which the chapters are written, what each first chapter must prove about the toolchain and the Lean link, and the review that the pilot must pass before phase 2 starts. The two volumes set the standard for all of Math 3.0: every later volume plan copies the form of this file.

## 1. Summary of the decisions

- A1 has 14 chapters in 5 parts, 424 pages of chapters and 86 pages of front and back matter, 510 pages in total.
- A2 has 14 chapters in 5 parts, 372 pages of chapters and 78 pages of front and back matter, 450 pages in total.
- A1 has one formal prerequisite, S24 Precalculus (`prerequisites: [S24]` in `volume.yaml`), a reading prerequisite with no Lean import ([lean.md](../lean.md)). F1 Proofs is its companion: the introduction says which chapters of F1 each chapter of A1 uses, and concept references point to F1. A2 has the prerequisites A1 and N1; F1 comes with N1, which needs it. A2 is written before F1 and N1, so its references to them are open promises (C009) until phase 2 releases them, as for A1.
- Applications are inside the chapters that teach the tool they use, and two chapters are applications from start to end: A1.C9 (Markov chains, graphs and differential equations, after eigenvalues) and A1.C14 (data and principal component analysis, after the SVD).
- A1 gives the rank-nullity theorem twice. In C2 it is the counting form for a matrix (pivots plus free variables), with the label `thm:rank-nullity` on the page `/A1/02-systems/row-reduction/` named in D17. In C6 it is the form for linear maps, `thm:rank-nullity-maps`.
- A2 reaches the Jordan form by a direct path (generalized eigenspaces and nilpotent chains, C6) and then the rational canonical form through the module over F[x] given by one operator and the Smith form of xI - A, computed by elementary operations over F[x] (C7). Section 5.5 gives the reasons.
- The Go listings live in `examples/A1/` and `examples/A2/` of math3-handbook, as [content-format.md](../content-format.md) fixes. Each package has tests. `figs/A1/` imports these packages, so a figure and the listing in the text show the same numbers.
- The Lean modules follow [lean.md](../lean.md): one file for each chapter, `Math3/A1/Ch02Systems.lean`, namespace `Math3.A1`; exercises in `Math3/Exercises/A1/`, solutions in `Math3/Solutions/A1/`.
- The Mathlib names in this file were checked by grep on server3 against the Mathlib of the pinned Lean v4.36.0. A name that could not be confirmed carries **(verify)**. A theorem that Mathlib does not have carries **(new)**: math3-lean proves it. Section 10 lists both kinds.
- A1.C2 is written first (it is the sample chapter of v0.3.0), then the other chapters of A1 in book order. A2 is written in book order, with three Lean spikes (the Jordan form, the spectral theorem for normal operators, and the Perron-Frobenius theorem) started at the first day of v0.5.0.

## 2. Place in the map

A1 is the first algebra volume and one of the seven volumes of the first year (D3). It is the first volume in the reading order of every path of the roadmap (roadmap/paths.md) after the school shelf, together with F1, and it is written first because linear algebra is the subject where Mathlib is strongest, where the figures teach most, and where algorithms are short enough to print. A1 is a prerequisite of A2, A3 Groups, N2 Multivariable Calculus, D2 Combinatorics, D3 Graph Theory and F4 Formal Mathematics, and through A2 of most of the map.

A2 is the second volume of the algebra shelf. It is the last linear algebra that most readers will read as a course. It is a prerequisite of A6 Modules, N4 Ordinary Differential Equations, N7 Functional Analysis, G3 Curves and Surfaces, G4 Manifolds, P2 Statistics, C1 Numerical Analysis and C4 Optimization. A4 Rings, Chapter 9, derives the canonical forms of A2 as a corollary of modules over a principal ideal domain; A2.C7 prepares that chapter. C3 Numerical Linear Algebra continues A1.C10 to C13 and A2.C13 to C14.

What A1 and A2 leave to later volumes: modules over rings in general (A4, A6), the tensor product of modules (A6), operators on infinite-dimensional spaces (N7, N12), the computation of eigenvalues and Krylov methods in depth (C3), representations of groups (A3 and later), and the spectra of graphs in depth (D3).

## 3. Conventions of the chapter plans

Each chapter plan has a header `**A1.Cn Title.**` with the folder name, the page budget and the Lean module, then these items:

- **Sections.** One item for each section: the number, the title, the file slug (which gives the label `sec:<slug>` and the web address), and a phrase that says what the section does.
- **Definitions.** The labels of the main definitions. A definition with a home in this chapter gets its home in `concepts/algebra.yaml` (D5).
- **Theorems.** The labels of the theorems (at most five for each chapter, [writing.md](../writing.md)) and the main propositions and corollaries, each with a short statement.
- **Algorithms.** The labels of the algorithms and the Go files of their listings, with the region names. The listing is the code that runs; its test in the same package checks it on the examples of the text.
- **Figures.** The figure names (prefix `a1-` or `a2-`) and what each shows. The first figure is the opening figure.
- **Exercises.** The themes of the exercises on the ladder ★ to ★★★★. A ★★★★ theme names its source.
- **Sources.** At least three keys of `refs/` for each chapter: a classic, a recent or open work, and a work of another kind ([refs/README.md](../../refs/README.md)).
- **Lean.** The book's own definitions (D7) with their Math3 names, and for each formal statement the Mathlib declaration that its proof uses or restates.

The page budgets assume about 300 words of text on a page, after the space of figures, displays and boxes. The rule of [quality.md](../quality.md) (F004: at least one figure for each 1,000 words) then asks for at least 9 figures in a chapter of 30 pages. Each chapter plan gives 10 to 14.

Each chapter has 18 exercises as a default: 6 at ★, 6 at ★★, 4 at ★★★ and 2 at ★★★★. This passes the rule of [writing.md](../writing.md) (at least 15, at least 3 at each of levels 1 to 3) with a margin of three exercises that can be cut. ★ and ★★ have full solutions in the solutions appendix, ★★★ have hints, ★★★★ have a source. About a quarter of the exercises carry (Lean) or (Compute).

A Lean item reads as follows. `thm:rank-nullity` to `LinearMap.finrank_range_add_finrank_ker` means that the statement of the book is proven in `Math3.A1` and that the proof uses or restates that Mathlib declaration. "Own" introduces a definition of the book in `Math3.A1` with a theorem that it equals the Mathlib definition (D7). A statement without a formal form has `lean="none: reason"` in the text, and this file names it.

Vectors are bold in A1 and plain in A2, as [writing.md](../writing.md) sets for linear algebra (bold in the first volume, plain after it, with a remark at the switch).

## 4. A1 Linear Algebra

### 4.1 The reader

The reader has finished school algebra and is in a first university year. The reader has read F1 Proofs or reads its chapters beside A1: A1 writes full proofs from the first chapter, and expects the reader to know what a set, a function, a proof by induction and a proof by contradiction are. The reader may also be a student of science, engineering or computing who needs linear algebra for its uses; such a reader can follow every chapter, skip the longer proofs on a first reading, and use the Go listings and the (Compute) exercises. The reader does not need calculus, except in C9 (sections 9.4 and 9.5 use the derivative of e^(at)) and in one theme of C11 (functions as vectors).

### 4.2 What the reader can do at the end

- Solve any linear system by row reduction, by hand for small systems and with code for large ones; say from the reduced row echelon form whether the system has no solution, one or infinitely many, and write the general solution.
- Compute with matrices as linear maps: products as compositions, inverses, LU factorization, change of basis.
- Prove that a set is a subspace; find a basis and the dimension of the four fundamental subspaces of a matrix; use the rank-nullity theorem.
- Compute determinants by elimination and by cofactors, and explain a determinant as a signed volume and as the unique alternating multilinear function with value 1 on the identity.
- Find eigenvalues and eigenvectors, decide whether a matrix is diagonalizable, and use diagonalization for powers, Markov chains and systems of differential equations.
- Orthogonalize by Gram-Schmidt and by Householder reflections, project onto a subspace, and solve least squares problems by the normal equations and by QR.
- State and use the spectral theorem for real symmetric matrices, test a matrix for positive definiteness, and compute and interpret the singular value decomposition, including low-rank approximation and principal component analysis.
- Read the Lean statement of each theorem of the book, and check that it says what the text says.

### 4.3 Prerequisites

Formal prerequisites: S24 Precalculus only (`prerequisites: [S24]`), with no Lean import. Companion: F1 Proofs. The introduction of A1 has a table of the F1 chapters that each A1 chapter uses: sets and set-builder notation (C1, C2, C4), functions, injective and surjective maps and inverses (C3, C6), induction (C2, C5, C7), proof by contradiction and the contrapositive (C5), permutations and their sign (C7, which also teaches what it needs), equivalence relations (C6, similarity). These are concept references to F1 in the registry. F1 is written in phase 2, so they stay open promises (C009) until F1 is released; the check allows them in the pilot and lists them in the review (section 9). The A1 Lean library imports no F1 module.

### 4.4 Parts and page budget

| Part | Chapter | Title | Folder | Pages |
| --- | --- | --- | --- | --- |
| I Vectors and systems | C1 | Vectors | `01-vectors` | 26 |
| | C2 | Systems of linear equations | `02-systems` | 42 |
| | C3 | Matrices | `03-matrices` | 30 |
| II Spaces and maps | C4 | Vector spaces and subspaces | `04-spaces` | 26 |
| | C5 | Bases and dimension | `05-dimension` | 32 |
| | C6 | Linear maps | `06-linear-maps` | 34 |
| III Determinants and eigenvalues | C7 | Determinants | `07-determinants` | 32 |
| | C8 | Eigenvalues and eigenvectors | `08-eigenvalues` | 32 |
| | C9 | Markov chains, graphs and differential equations | `09-markov-graphs-odes` | 30 |
| IV Orthogonality | C10 | Inner products and orthogonality | `10-orthogonality` | 32 |
| | C11 | Least squares | `11-least-squares` | 24 |
| V Symmetric matrices and the SVD | C12 | Symmetric matrices and the spectral theorem | `12-symmetric` | 30 |
| | C13 | The singular value decomposition | `13-svd` | 30 |
| | C14 | Data and principal components | `14-data-pca` | 24 |
| | | Chapters | | 424 |
| Front and back | | Title, contents, introduction with the F1 table, reading paths, how to use the book | | 14 |
| | | How to read Lean | | 8 |
| | | Solutions of ★ and ★★ exercises, hints of ★★★ | | 36 |
| | | Formal statements appendix | | 12 |
| | | Notation, bibliography, index | | 16 |
| | | Volume | | 510 |

The parts in order of size: Part I (98 pages) is concrete and holds the sample chapter; Part III (94) and Part II (92) carry the core theory; Part V (84) is the summit and its uses; Part IV (56) is short because the spectral theory of Part V uses its tools at once. The application table of section 4.6 shows where each application sits.

### 4.5 The chapters of A1

**A1.C1 Vectors.** Folder `01-vectors`, 26 pages. Lean module `Math3/A1/Ch01Vectors.lean`.

- 1.1 Arrows and lists (`arrows-and-lists`): vectors in R^2 and R^3 as arrows from the origin and as columns of numbers, and why the two views agree.
- 1.2 Sums and multiples (`sums-and-multiples`): the parallelogram rule, scalar multiples, and the eight rules of vector arithmetic checked on columns.
- 1.3 Linear combinations and span (`linear-combinations`): all combinations of one, two and three vectors in R^3 as a line, a plane or all of space; the first look at dependence.
- 1.4 Length, angle and the dot product (`dot-product`): the dot product, length, unit vectors, the angle formula, Cauchy-Schwarz and the triangle inequality.
- 1.5 Lines and planes (`lines-and-planes`): parametric and normal equations, distance from a point to a plane.
- 1.6 The cross product (`cross-product`): the cross product in R^3 as area and orientation, and the triple product as a first view of volume.
- 1.7 Vectors with n entries (`r-n`): R^n for data, prices and pixels; what carries over from R^3 and what the eye can no longer check.
- Definitions: `def:vector`, `def:linear-combination`, `def:span`, `def:dot-product`, `def:length`, `def:angle`, `def:cross-product`.
- Theorems: `thm:cauchy-schwarz` (|**u**·**v**| ≤ |**u**||**v**|, with equality exactly when one vector is a multiple of the other); `thm:triangle-inequality`; `prop:parallelogram-law`; `prop:cross-orthogonal` (**u**×**v** is orthogonal to **u** and **v**, and its length is the area of the parallelogram); `prop:triple-product` (**u**·(**v**×**w**) is the determinant of the 3 by 3 matrix of the three vectors, stated now, proved again in C7).
- Algorithms: none. A listing `examples/A1/mat/vec.go` region `dot` shows the dot product as a loop, the start of the shared package.
- Figures: `a1-vectors-opening` (one arrow and its column of numbers side by side); `a1-parallelogram` (the sum of two arrows); `a1-scalar-multiples` (multiples of one vector filling a line); `a1-span-line-plane` (span of one and of two vectors in R^3); `a1-grid-of-combinations` (the lattice of integer combinations of two vectors that do not lie on one line); `a1-dot-projection` (the dot product as length times the shadow of one vector on the other); `a1-angle-cosine` (the angle formula on a triangle); `a1-cauchy-schwarz` (equality case: two arrows on one line); `a1-triangle-inequality`; `a1-plane-normal` (a plane with its normal vector and a point); `a1-point-plane-distance`; `a1-cross-area` (the cross product standing on the parallelogram it measures); `a1-r4-data-vector` (a row of a table read as a vector in R^4).
- Exercises: ★ arithmetic of vectors and dot products, angles between given vectors; ★★ equations of planes through three points, distance problems, when three vectors in R^3 span a plane; ★★★ proof of Cauchy-Schwarz by the discriminant of |**u** + t**v**|^2, the parallelogram law and its converse for norms in R^2 (Lean for the first); ★★★★ the angle between two diagonals of the n-cube and its limit as n grows (source: hefferon2020, Topic on dimensions), and Heron's formula from the cross product.
- Sources: `strang2023` (Chapter 1), `hefferon2020` (One.II), `axler2024` (Chapter 1 for R^n), `crowe1967` (history of vector analysis: Hamilton 1843, Grassmann 1844, Gibbs and Heaviside in the 1880s).
- Lean: own `Math3.A1.Vec n := Fin n → ℝ` (abbrev) with the dot product `dotProduct` of Mathlib (root, `Data/Matrix/Mul.lean`) and own `Math3.A1.length v := Real.sqrt (v ⬝ᵥ v)`, proven equal to the norm of the same vector in `EuclideanSpace ℝ (Fin n)` through `EuclideanSpace.inner_eq_star_dotProduct` and `WithLp.toLp` **(verify: a structure constructor, which grep for `def` does not find)**. The sup norm that Mathlib puts on `Fin n → ℝ` is never used in A1; the "How to read Lean" appendix explains why. Ties: `def:span` to `Submodule.span` with `Submodule.mem_span_range_iff_exists_fun`; `thm:cauchy-schwarz` to `abs_real_inner_le_norm` (equality case from `norm_inner_eq_norm_iff`); `thm:triangle-inequality` to `norm_add_le`; `prop:parallelogram-law` to `norm_add_sq_real` and `norm_sub_sq_real`; `prop:cross-orthogonal` to `dot_self_cross` and `cross_anticomm`; `prop:triple-product` to `triple_product_eq_det`. `def:angle` is own, tied to `InnerProductGeometry.angle`.

**A1.C2 Systems of linear equations.** Folder `02-systems`, 42 pages (the plan gave 32; the written chapter has 42 in the PDF, and the budget was raised to keep it whole; `volume.yaml` and the roadmap keep 500 pages for the volume until the review of section 9). Lean module `Math3/A1/Ch02Systems.lean`. This is the sample chapter of v0.3.0 (15_first_milestones.md).

- 2.1 Two pictures (`two-pictures`): the row picture (lines and planes that meet) and the column picture (a combination of columns that reaches **b**) of one system.
- 2.2 Elimination (`elimination`): the three row operations, why they do not change the solution set, and back substitution on a triangular system.
- 2.3 Row reduction (`row-reduction`): echelon and reduced echelon forms, pivots and free variables, the Gauss-Jordan algorithm, the uniqueness of the reduced form, and the counting form of the rank-nullity theorem.
- 2.4 Solution sets (`solution-sets`): consistency, the general solution as a particular solution plus the solutions of the homogeneous system, and the three cases.
- 2.5 Homogeneous systems (`homogeneous`): more unknowns than equations forces a nonzero solution; special solutions as a preview of a basis of the null space.
- 2.6 Networks and balances (`networks`): currents in a circuit by Kirchhoff's laws, traffic flow, and balancing a chemical equation, each as a system solved by 2.3.
- 2.7 Cost and exactness (`cost`): counting the operations of elimination (about 2n^3/3 for n equations), exact rational arithmetic against floating point, and a first example of round-off.
- Definitions: `def:linear-system`, `def:augmented-matrix`, `def:row-operation`, `def:row-equivalent`, `def:echelon-form`, `def:reduced-echelon-form`, `def:pivot`, `def:free-variable`, `def:rank` (the number of pivots), `def:homogeneous-system`.
- Theorems: `thm:row-operations-preserve` (row-equivalent augmented matrices give the same solution set); `thm:rref-exists` (Gauss-Jordan ends in reduced echelon form); `thm:rref-unique` (a matrix is row-equivalent to exactly one reduced echelon matrix, so the rank is well defined; proof by induction on the number of columns, after yuster1984); `thm:solution-structure` (the solution set of A**x** = **b** is empty or a particular solution plus the solutions of A**x** = **0**); `thm:rank-nullity` (for an m by n matrix of rank r, the solutions of A**x** = **0** are exactly the combinations of the n - r special solutions, and these are independent). `cor:consistency` (A**x** = **b** has a solution exactly when the augmented matrix has the same rank as A); `cor:more-unknowns` (a homogeneous system with more unknowns than equations has a nonzero solution).
- Algorithms: `alg:back-substitution` in `examples/A1/rref/backsub.go` region `backsub`; `alg:gauss-jordan` in `examples/A1/rref/rref.go` regions `pivot` and `eliminate` (float64 with partial pivoting and a tolerance) and in `examples/A1/rref/rref_rat.go` region `rat` (exact, with `math/big.Rat`); `alg:special-solutions` in `examples/A1/rref/nullspace.go` region `special`. The tests compare the float and the exact versions on all worked examples of the chapter.
- Figures: `a1-systems-opening` (three planes in R^3 that meet in one point, with the column picture beside); `a1-planes-meet` (the three cases for two planes and three planes: a point, a line, nothing); `a1-row-picture-2d` (two lines and their meeting point); `a1-column-picture-2d` (the combination of columns that reaches **b**); `a1-elimination-steps` (the three planes after each row operation, the solution point fixed); `a1-staircase` (the staircase shape of an echelon matrix with pivots marked); `a1-free-variable-line` (a one-parameter family of solutions as a line); `a1-particular-plus-null` (the solution set as the null space shifted by a particular solution); `a1-circuit` (a circuit with three loops and its currents); `a1-traffic-network` (a road network with flows at its nodes); `a1-elimination-cost` (operation count against n, measured times from the Go code on a log scale); `a1-roundoff` (a nearly singular 2 by 2 system: two nearly parallel lines and the wide region of near solutions).
- Exercises: ★ solve small systems by elimination, put matrices in reduced form, read off solution sets; ★★ systems with a parameter (for which values is there no, one, many solutions), balancing chemical equations, polynomial interpolation through given points as a linear system; ★★★ prove that row operations are reversible, prove `cor:more-unknowns` (Lean), find all 2 by 3 reduced echelon forms; ★★★★ the "Lights Out" puzzle as a system over the field with two elements (source: anderson1998), and the number of operations of Gauss-Jordan against Gaussian elimination with back substitution (source: trefethenbau1997, Lecture 20) (Compute).
- Sources: `hart2011` (the Nine Chapters, chapter 8, and the counting board), `grcar2011` (how elimination came to be named after Gauss), `strang2023` (Chapter 2), `hefferon2020` (One.I), `trefethenbau1997` (Lecture 20).
- Lean: own `Math3.A1.RowOp m K`, an inductive type with the constructors `swap i j`, `scale i c (hc : c ≠ 0)` and `addMul i j c (hij : i ≠ j)`, with `RowOp.toMatrix` proven equal to `Matrix.swap`, `Matrix.rowScale` and `Matrix.transvection`; own `Math3.A1.rref` (Gauss-Jordan as a computable function on matrices over a field with decidable equality), with `Math3.A1.rref_isReducedRowEchelon` to `Matrix.IsReducedRowEchelon` and `Math3.A1.rowEquivalent_rref` to `Matrix.RowEquivalent`; the run of `rref` also builds an `Echelon.Decomposition` certificate. Ties: `thm:row-operations-preserve` proven in the module from `Matrix.RowEquivalent`; `thm:rref-exists` to `Math3.A1.rref_isReducedRowEchelon`; `thm:rref-unique` **(new)**; `thm:solution-structure` proven in the module; `thm:rank-nullity` to `LinearMap.finrank_range_add_finrank_ker` applied to `Matrix.mulVecLin A`, with `Matrix.range_mulVecLin` and `Echelon.Decomposition.rank_eq` to identify the number of pivots with `Matrix.rank`; `cor:consistency` from `Matrix.rank_eq_finrank_span_cols`; `cor:more-unknowns` to `Matrix.exists_mulVec_eq_zero_iff`. The book's `def:rank` (number of pivots) is proven equal to `Matrix.rank` (D7). A `#eval` of `rref` on the matrix of Example 2.3 in the module checks that the Lean function and the Go listing agree.

**A1.C3 Matrices.** Folder `03-matrices`, 30 pages. Lean module `Math3/A1/Ch03Matrices.lean`.

- 3.1 Matrices as maps of R^n (`matrices-as-maps`): A**x** as a combination of columns, and a matrix as a rule that moves every point of the plane.
- 3.2 The product (`product`): the product as composition of maps, the four ways to compute it (entries, columns, rows, sums of outer products), and why AB ≠ BA.
- 3.3 Inverses (`inverses`): the inverse matrix, one-sided inverses of square matrices, the inverse of a product, and inversion by Gauss-Jordan.
- 3.4 Elementary matrices (`elementary-matrices`): each row operation as multiplication by an elementary matrix; an invertible matrix as a product of elementary matrices.
- 3.5 Transpose and symmetric matrices (`transpose`): rules for the transpose, symmetric and skew matrices, A^T A.
- 3.6 Block matrices (`blocks`): multiplication by blocks, block triangular systems.
- 3.7 LU factorization (`lu`): elimination as A = LU, PA = LU with row exchanges, solving many systems with one factorization.
- 3.8 Walks in a graph (`walks`): the adjacency matrix, and the entries of A^k as the numbers of walks of length k.
- Definitions: `def:matrix`, `def:matrix-product`, `def:identity-matrix`, `def:inverse-matrix`, `def:elementary-matrix`, `def:transpose`, `def:symmetric-matrix`, `def:lu-factorization`, `def:permutation-matrix`, `def:adjacency-matrix`.
- Theorems: `thm:product-composition` (the matrix of a composition is the product of the matrices); `thm:one-sided-inverse` (for square matrices, AB = I implies BA = I); `thm:invertible-elementary` (a square matrix is invertible exactly when it is a product of elementary matrices, exactly when its reduced form is I); `thm:lu` (if elimination needs no row exchange, A = LU with L unit lower triangular and U upper triangular, and the factors are unique when A is invertible; with exchanges, PA = LU); `thm:walks` (the (i, j) entry of A^k counts walks of length k from i to j). `prop:inverse-product` ((AB)^-1 = B^-1 A^-1); `prop:transpose-product` ((AB)^T = B^T A^T); `prop:block-product`.
- Algorithms: `alg:matrix-product` in `examples/A1/mat/mul.go` region `ijk` and region `blocked` (the same product in tiles, with the measured speed in a figure); `alg:inverse` in `examples/A1/rref/inverse.go` region `gaussjordan`; `alg:lu` in `examples/A1/lu/lu.go` regions `factor` and `solve`, with partial pivoting in region `pivot`.
- Figures: `a1-matrices-opening` (the unit square and a grid of the plane before and after a matrix acts); `a1-map-gallery` (rotation, reflection, shear, stretch and projection acting on a picture of a house); `a1-columns-image` (where **e**1 and **e**2 go, and the grid they span); `a1-composition` (rotate then shear against shear then rotate); `a1-product-four-ways` (the four views of one product, coloured by the entries used); `a1-inverse-undo` (a map and its inverse returning the grid); `a1-singular-collapse` (a singular matrix flattening the plane to a line); `a1-elementary-matrices` (the three elementary maps of the plane); `a1-block-structure`; `a1-lu-pattern` (the nonzero pattern of L and U for a band matrix); `a1-blocked-speed` (measured speed of the plain and the tiled product against n); `a1-graph-walks` (a small graph, its adjacency matrix and A^3).
- Exercises: ★ products and inverses of small matrices, LU of 3 by 3 matrices; ★★ matrices of given geometric maps of the plane, when AB = BA, inverses of block triangular matrices, counting walks; ★★★ prove `thm:one-sided-inverse` from `cor:more-unknowns` (Lean), nilpotent matrices and (I - N)^-1, the LU factors of the second-difference matrix and their pattern; ★★★★ Strassen's product of 2 by 2 matrices with seven multiplications and the exponent log2 7 (source: strassen1969) (Compute), and the count of LU operations for band matrices (source: golubvanloan2013, Section 4.3).
- Sources: `cayley1858` (the memoir that introduced the algebra of matrices), `strang2023` (Chapter 2), `axler2024` (Chapter 3), `golubvanloan2013` (Chapter 3), `strassen1969`.
- Lean: no own definitions beyond C2; `Matrix` of Mathlib is the book's matrix. Ties: `thm:product-composition` to `LinearMap.toMatrix_comp` and `Matrix.toLin_mul`; `thm:one-sided-inverse` to the root lemma `mul_eq_one_comm` **(verify: the instance that makes it apply to square matrices over a field)**, with a direct proof through `Matrix.mulVec_injective_iff_isUnit` as the fallback; `thm:invertible-elementary` to `Matrix.Pivot.exists_list_transvec_mul_diagonal_mul_list_transvec` and the own `rref` of C2; `thm:lu` **(new)**, stated with own `Math3.A1.IsLU`; `thm:walks` to `SimpleGraph.adjMatrix_pow_apply_eq_card_walk`; `prop:inverse-product` to `Matrix.mul_inv_rev`; `prop:transpose-product` to `Matrix.transpose_mul`; `prop:block-product` to `Matrix.fromBlocks_multiply`.

**A1.C4 Vector spaces and subspaces.** Folder `04-spaces`, 26 pages. Lean module `Math3/A1/Ch04Spaces.lean`.

- 4.1 The axioms (`axioms`): the eight rules of C1 taken as the definition of a real vector space, and first consequences (0**v** = **0**, (-1)**v** = -**v**).
- 4.2 Examples (`examples`): R^n, matrices, polynomials, functions on a set, solutions of a homogeneous system, sequences that obey a linear recurrence.
- 4.3 Subspaces (`subspaces`): the subspace test, and examples and non-examples in R^2 and R^3.
- 4.4 Span (`span`): the span of a set as the smallest subspace that contains it.
- 4.5 The column space and the null space (`column-and-null-space`): the two subspaces of a matrix, and what C2 says about them.
- 4.6 Sums and intersections (`sums`): U + W and U ∩ W, and direct sums of two subspaces.
- 4.7 Other fields (`other-fields`): the axioms over Q, C and the field with two elements; a parity check code (the Hamming code of length 7) as a subspace over that field.
- Definitions: `def:vector-space`, `def:subspace`, `def:span-subspace` (span in any vector space; the R^n form of C1 is a special case), `def:column-space`, `def:null-space`, `def:subspace-sum`, `def:direct-sum-two`, `def:field` (a short definition with the four examples; A2.C1 gives the full one).
- Theorems: `thm:subspace-test` (a nonempty subset closed under sums and scalar multiples is a subspace); `thm:span-smallest` (span S is a subspace, and lies in every subspace that contains S); `thm:null-space-subspace` (the null space of an m by n matrix is a subspace of R^n and the column space a subspace of R^m); `thm:direct-sum-criterion` (U + W is direct exactly when U ∩ W = {**0**}). `prop:zero-unique` and the other consequences of the axioms.
- Algorithms: `alg:column-space-test` (is **b** in the column space?) in `examples/A1/rref/colspace.go` region `member`; `alg:hamming` in `examples/A1/codes/hamming.go` regions `encode` and `syndrome`, over the field with two elements.
- Figures: `a1-spaces-opening` (a plane through the origin in R^3 with vectors added inside it); `a1-subspace-or-not` (a line through the origin, a line not through it, a quadrant, a union of two lines); `a1-function-space` (two functions and their sum as graphs, functions as vectors); `a1-polynomial-space` (a polynomial and its coefficient vector); `a1-span-smallest` (the span of two vectors inside a larger subspace); `a1-null-space-plane` (the null space of a 1 by 3 matrix as the plane orthogonal to its row); `a1-column-space` (the column space of a 3 by 2 matrix as a plane, with **b** inside and outside); `a1-sum-of-lines` (two lines in R^3 whose sum is a plane); `a1-intersection-planes` (two planes meeting in a line); `a1-hamming-cube` (the 16 code words as corners of a cube in the 7-dimensional space over the field with two elements, drawn as a Fano plane diagram).
- Exercises: ★ decide which subsets are subspaces, test membership in a span; ★★ null spaces and column spaces of given matrices, solution sets of recurrences as subspaces, the four vector spaces of 2 by 2 matrices with a property (symmetric, trace zero and others); ★★★ show that a vector space over R is never a union of two proper subspaces (Lean), the Hamming code corrects one error; ★★★★ a real vector space is never a finite union of proper subspaces (source: roman2008, Chapter 1 exercises), and the space of solutions of the Fibonacci recurrence and its two geometric sequences (source: hefferon2020, Topic on linear recurrences).
- Sources: `peano1888` (the first axioms of a vector space), `axler2024` (Chapter 1), `hefferon2020` (Two.I), `hamming1950`.
- Lean: own `Math3.A1.RealVectorSpace V`, a structure with the eight axioms of the book in the order of the text, and `Math3.A1.RealVectorSpace.toModule`, with a theorem that every `Module ℝ V` gives a `RealVectorSpace V` and back (D7); the "How to read Lean" appendix explains why the book uses `Module` after this chapter. Own `Math3.A1.IsSubspace S` (zero, sums, multiples) proven equivalent to `∃ W : Submodule ℝ V, (W : Set V) = S`. Ties: `thm:subspace-test` to the own equivalence; `thm:span-smallest` to `Submodule.span_le`; `thm:null-space-subspace` to `LinearMap.ker` and `LinearMap.range` of `Matrix.mulVecLin`, with `Matrix.range_mulVecLin`; `thm:direct-sum-criterion` to `Submodule.disjoint_def` and `IsCompl`. The Hamming code is stated over `ZMod 2`.

**A1.C5 Bases and dimension.** Folder `05-dimension`, 32 pages. Lean module `Math3/A1/Ch05Dimension.lean`.

- 5.1 Linear independence (`independence`): independence as "no vector is a combination of the others" and as "only the trivial combination gives zero", and the test by elimination.
- 5.2 The exchange lemma (`exchange`): Steinitz's exchange, and its consequence that an independent list is never longer than a spanning list.
- 5.3 Bases (`bases`): a basis as an independent spanning list; every spanning list contains a basis; every independent list extends to one.
- 5.4 Dimension (`dimension`): all bases have the same length; the dimension of the examples of C4; subspaces of a finite-dimensional space.
- 5.5 Coordinates (`coordinates`): the coordinate vector in a basis, and why coordinates turn every n-dimensional space into R^n.
- 5.6 The four fundamental subspaces (`four-subspaces`): bases and dimensions of the column space, row space, null space and left null space from the reduced form, and row rank equals column rank.
- 5.7 The dimension of a sum (`dimension-of-sum`): dim(U + W) = dim U + dim W - dim(U ∩ W), with examples in R^4.
- Definitions: `def:linearly-independent`, `def:basis`, `def:dimension`, `def:finite-dimensional`, `def:coordinates`, `def:row-space`, `def:left-null-space`, `def:standard-basis`.
- Theorems: `thm:exchange` (if a list of m independent vectors lies in the span of n vectors, then m ≤ n); `thm:basis-exists` (in a finite-dimensional space every spanning list contains a basis and every independent list extends to a basis); `thm:dimension-well-defined` (any two bases have the same length); `thm:row-rank-column-rank` (the row space and the column space have the same dimension, the rank); `thm:dimension-of-sum`. `cor:n-vectors-basis` (in an n-dimensional space, n independent vectors form a basis, and so do n spanning vectors); `prop:subspace-dimension` (a subspace has dimension at most that of the space, with equality only for the space itself).
- Algorithms: `alg:pivot-columns-basis` (a basis of the column space from the pivot columns) in `examples/A1/rref/basis.go` region `pivotcols`; `alg:extend-basis` in the same file region `extend`; `alg:four-subspaces` in `examples/A1/rref/subspaces.go`.
- Figures: `a1-dimension-opening` (three arrows in R^3, one in the plane of the other two, then all three out of it); `a1-dependent-planar` (three dependent vectors in one plane); `a1-exchange-step` (one step of the exchange lemma: a vector leaves the spanning list and a new one enters); `a1-basis-grid` (the coordinate grid of a nonstandard basis of R^2 laid over the standard grid); `a1-coordinates-two-bases` (one point and its coordinates in two bases); `a1-polynomial-basis` (the monomial and the Lagrange bases of polynomials of degree 2, as graphs); `a1-four-subspaces` (Strang's picture of the four subspaces with their dimensions and the arrows of A and A^T); `a1-row-column-rank` (a rank 1 matrix: its row space line and its column space line); `a1-sum-dimension` (two planes in R^4 drawn by their shadows, with their intersection line); `a1-basis-extension` (an independent pair extended to a basis of R^3); `a1-subspace-lattice` (the subspaces of R^3 by dimension, 0 to 3).
- Exercises: ★ test independence, find bases of given subspaces; ★★ dimensions of spaces of matrices and polynomials with conditions, coordinates in a given basis, the four subspaces of a 3 by 4 matrix; ★★★ prove `thm:dimension-of-sum` (Lean), prove that rank(A + B) ≤ rank A + rank B, show that the functions sin x, sin 2x, ..., sin nx are independent; ★★★★ the Oddtown theorem: in a town of n people, clubs with odd sizes and even pairwise intersections number at most n (source: babai1992) (Lean), and the dimension of the space of 3 by 3 matrices whose rows, columns and two diagonals all have the same sum (source: hefferon2020, the Topic on these squares).
- Sources: `steinitz1913`, `grassmann1844`, `halmos1958` (Sections 5 to 8), `axler2024` (Chapter 2), `strang2023` (Chapter 3), `babai1992`.
- Lean: no own definitions; `LinearIndependent`, `Module.Basis` and `Module.finrank` are the book's terms, with the book's list form tied through `Fintype.linearIndependent_iff` (D7 note: the book's definition by finite lists is the `Fin n` case). Ties: `thm:exchange` to `LinearIndependent.fintype_card_le_finrank` and `linearIndependent_iff_card_eq_finrank_span`; `thm:basis-exists` to `LinearIndepOn.extend` and `Module.Basis.extend`; `thm:dimension-well-defined` to `Module.finrank_eq_card_basis`; `thm:row-rank-column-rank` to `Matrix.rank_transpose` and `Matrix.rank_eq_finrank_span_cols`; `thm:dimension-of-sum` to `Submodule.finrank_sup_add_finrank_inf_eq`; `cor:n-vectors-basis` to `linearIndependent_iff_card_eq_finrank_span`; `prop:subspace-dimension` to `Submodule.finrank_le`; `def:coordinates` to `Module.Basis.equivFun`; R^n to `Module.finrank_fin_fun`.

**A1.C6 Linear maps.** Folder `06-linear-maps`, 34 pages. Lean module `Math3/A1/Ch06LinearMaps.lean`.

- 6.1 Linear maps (`linear-maps`): the two rules, examples (matrices, differentiation of polynomials, integration from 0 to x, shifts of sequences), and maps that are not linear.
- 6.2 Kernel and image (`kernel-and-image`): both are subspaces; a map is injective exactly when its kernel is zero.
- 6.3 The rank-nullity theorem (`rank-nullity`): dim V = dim ker T + dim range T, its proof from a basis of the kernel, and what it says about systems.
- 6.4 The matrix of a linear map (`matrix-of-a-map`): the matrix in chosen bases, column by column; composition is the product.
- 6.5 Change of basis (`change-of-basis`): the change of basis matrix, B = P^-1 A P, similar matrices and what they share.
- 6.6 Isomorphisms (`isomorphisms`): invertible maps, finite-dimensional spaces of the same dimension are isomorphic, and the invertible matrix theorem in its first form.
- 6.7 Computer graphics (`graphics`): homogeneous coordinates, translations as 3 by 3 and 4 by 4 matrices, the camera projection, and the pipeline of a renderer as a product of matrices.
- Definitions: `def:linear-map`, `def:kernel`, `def:image`, `def:rank-of-map`, `def:nullity`, `def:matrix-of-map`, `def:change-of-basis-matrix`, `def:similar`, `def:isomorphism`, `def:homogeneous-coordinates`.
- Theorems: `thm:matrix-of-map` (each linear map R^n → R^m is multiplication by exactly one m by n matrix, whose columns are the images of the standard basis); `thm:rank-nullity-maps` (for T: V → W with V finite-dimensional, dim V = dim ker T + dim range T); `thm:composition-matrix` (the matrix of S ∘ T in given bases is the product of the matrices); `thm:change-of-basis` (the matrices of one operator in two bases are similar, B = P^-1 A P); `thm:invertible-matrix` (for a square A, these are equivalent: A is invertible; A**x** = **0** has only **x** = **0**; the columns are independent; the columns span; the rank is n; the reduced form is I; A is a product of elementary matrices; C7 adds det A ≠ 0 and C8 adds "0 is not an eigenvalue"). `prop:kernel-injective`; `cor:injective-iff-surjective` (an operator on a finite-dimensional space is injective exactly when it is surjective); `prop:similar-trace` (similar matrices have the same trace and rank).
- Algorithms: `alg:matrix-of-map` (build the matrix from the images of the basis) in `examples/A1/mat/ofmap.go`; `alg:graphics-pipeline` in `examples/A1/graphics/transform.go` regions `homogeneous`, `compose` and `project`.
- Figures: `a1-linear-maps-opening` (a portrait on a grid before and after a linear map); `a1-not-linear` (a translation and a squaring map breaking the grid); `a1-kernel-image` (a map from R^3 to R^2 with its kernel line and its image plane); `a1-rank-nullity` (the dimensions of kernel and image for a family of maps as bars that always add up to n); `a1-fibers` (the preimages of points as parallel lines, translates of the kernel); `a1-matrix-columns` (the images of **e**1, **e**2, **e**3 read as the columns); `a1-two-bases-one-map` (one map drawn in the standard grid and in an eigenbasis grid, where it is a stretch); `a1-similarity-diagram` (the square of maps V → V and coordinates in two bases); `a1-derivative-matrix` (the matrix of d/dx on polynomials of degree 3); `a1-homogeneous-translation` (a translation of the plane as a shear of R^3 restricted to the plane z = 1); `a1-graphics-pipeline` (a cube taken through model, view and projection matrices to the screen); `a1-perspective` (the camera projection of a grid of lines to a picture with a vanishing point).
- Exercises: ★ decide which maps are linear, write matrices of given maps; ★★ kernels and images, change of basis computations, matrices of maps on polynomials; ★★★ prove `thm:rank-nullity-maps` from a basis of the kernel (Lean), there is no linear map with given kernel and image dimensions that do not add up, ST and TS have the same nonzero spectrum as a preview of C8; ★★★★ the rank of a product: Sylvester's inequality rank A + rank B - n ≤ rank AB (source: hornjohnson2013, Section 0.4) (Lean), and the 4 by 4 matrices of rotations about any axis by Rodrigues' formula (source: foley1990, Chapter 5) (Compute).
- Sources: `axler2024` (Chapter 3), `halmos1958` (Chapter 2), `treil` (Chapter 1; year from the refs record), `foley1990` **(verify edition)** for the graphics section.
- Lean: own `Math3.A1.matrixOf (T : (Fin n → K) →ₗ[K] (Fin m → K)) : Matrix (Fin m) (Fin n) K := fun i j => T (Pi.single j 1) i`, proven equal to `LinearMap.toMatrix'` (D7; the example of [lean.md](../lean.md)). Ties: `thm:matrix-of-map` to `LinearMap.toMatrix'`, `Matrix.toLin'` and `Matrix.mulVecLin`; `thm:rank-nullity-maps` to `LinearMap.finrank_range_add_finrank_ker`, with the Math3 name `Math3.A1.finrank_eq_finrank_ker_add_finrank_range` that [lean.md](../lean.md) uses; `thm:composition-matrix` to `LinearMap.toMatrix_comp`; `thm:change-of-basis` to `basis_toMatrix_mul_linearMap_toMatrix_mul_basis_toMatrix` and `Module.Basis.toMatrix`; `thm:invertible-matrix` to `Matrix.mulVec_injective_iff_isUnit`, `Matrix.rank_of_isUnit`, `Matrix.rank_unit` and the C2 and C3 results; `prop:kernel-injective` to `LinearMap.ker_eq_bot`; `cor:injective-iff-surjective` to `LinearMap.injective_iff_surjective`; `prop:similar-trace` to `Matrix.trace_conj`.

**A1.C7 Determinants.** Folder `07-determinants`, 32 pages. Lean module `Math3/A1/Ch07Determinants.lean`.

- 7.1 Area and volume (`volume`): the signed area of a parallelogram and the signed volume of a parallelepiped, and three properties of volume that a determinant must have.
- 7.2 The axioms (`axioms`): the determinant as a function of the rows that is linear in each row, changes sign when two rows are exchanged, and is 1 on I; uniqueness from these axioms.
- 7.3 Computing by elimination (`elimination`): the effect of each row operation, the determinant as the product of the pivots with a sign, and its cost.
- 7.4 The formula with permutations (`permutations`): permutations, their sign, the Leibniz formula, and det A^T = det A.
- 7.5 Cofactors (`cofactors`): expansion along a row or a column, and the recursive definition.
- 7.6 The product rule (`product-rule`): det AB = det A det B, and det A ≠ 0 exactly when A is invertible.
- 7.7 Cramer's rule and the inverse (`cramer`): the adjugate, the formula for the inverse, Cramer's rule, and why software does not use them.
- 7.8 Volume scaling (`volume-scaling`): a linear map multiplies every volume by |det A|; the cross product and the triple product again.
- Definitions: `def:determinant` (by the axioms), `def:permutation-sign`, `def:minor`, `def:cofactor`, `def:adjugate`, `def:parallelepiped`.
- Theorems: `thm:det-unique` (exactly one function of the rows of n by n matrices satisfies the three axioms, and it is given by the Leibniz formula); `thm:det-elimination` (exchange changes the sign, scaling a row by c scales the determinant by c, adding a multiple of a row changes nothing; so det A is plus or minus the product of the pivots); `thm:det-product` (det AB = det A det B); `thm:det-invertible` (det A ≠ 0 exactly when A is invertible); `thm:det-volume` (for a linear map T of R^n and a measurable set S, vol T(S) = |det T| vol S; proved in the book for boxes and stated in full). `prop:det-transpose`; `prop:cofactor-expansion`; `prop:triangular-det`; `prop:adjugate` (A adj A = det A I); `cor:cramer`.
- Algorithms: `alg:det-elimination` in `examples/A1/det/det.go` region `pivots`; `alg:det-cofactor` in `examples/A1/det/cofactor.go` region `recursive` (with a test that times it and shows the growth like n!); `alg:cramer` in `examples/A1/det/cramer.go`.
- Figures: `a1-determinants-opening` (the unit square and its image parallelogram with area det A, shaded by sign); `a1-signed-area` (orientation: the same parallelogram with its sides swapped); `a1-shear-preserves-area` (adding a multiple of one row as a shear that keeps the area); `a1-linearity-in-a-row` (two parallelograms with a common side and their sum); `a1-parallelepiped` (the volume in R^3 and the triple product); `a1-elimination-volume` (the steps of elimination as shears that turn a parallelepiped into a box); `a1-permutation-sign` (permutations of 3 drawn as crossing strings, sign as the parity of the crossings); `a1-cofactor-expansion` (the expansion along the first row, with the deleted rows and columns shaded); `a1-product-rule` (area scaling of two maps composed); `a1-singular-flat` (a matrix with det 0 flattening the cube to a plane); `a1-volume-scaling` (a disk and its image ellipse, with areas in the ratio |det A|); `a1-cramer-cost` (time of cofactor expansion, Cramer's rule and elimination against n, measured).
- Exercises: ★ 2 by 2 and 3 by 3 determinants, area of a triangle by a determinant; ★★ determinants of special matrices (triangular, block, tridiagonal by a recurrence), the effect of operations, Cramer's rule for 2 by 2; ★★★ the Vandermonde determinant (Lean), det of a skew-symmetric matrix of odd order is 0 (Lean), the determinant is not linear in the matrix; ★★★★ Dodgson's condensation method for determinants (source: dodgson1866) (Compute), and the Lindström-Gessel-Viennot lemma for counting lattice paths by a determinant (source: gessel1985).
- Sources: `leibniz1693` (the letter to L'Hospital with the first determinant in Europe), `seki1683`, `cramer1750`, `muir1906` **(verify year of the first volume of The Theory of Determinants in the Historical Order of Development)**, `axler2024` (Chapter 9), `strang2023` (Chapter 5), `hoffmankunze1971` (Chapter 5).
- Lean: own `Math3.A1.cofactorDet`, defined by recursion on the size with expansion along the first row, proven equal to `Matrix.det` through `Matrix.det_succ_row_zero` (D7); own `Math3.A1.IsDetLike f` (the three axioms of 7.2), with the theorem that `IsDetLike f` holds exactly when `f = Matrix.det`. Ties: `thm:det-unique` to `Matrix.detRowAlternating`, `AlternatingMap.eq_smul_basis_det` and `Matrix.det_apply` (the Leibniz formula); `thm:det-elimination` to `Matrix.det_permute`, `Matrix.det_updateRow_add` and `Matrix.det_updateRow_smul`, with `Echelon.Decomposition.prod_diag_mul_det` for the product of the pivots; `thm:det-product` to `Matrix.det_mul`; `thm:det-invertible` to `Matrix.isUnit_iff_isUnit_det`; `thm:det-volume` to `MeasureTheory.Measure.addHaar_image_linearMap` with `LinearMap.det_toLin'`; `prop:det-transpose` to `Matrix.det_transpose`; `prop:cofactor-expansion` to `Matrix.det_succ_row_zero` and `Matrix.det_succ_column_zero`; `prop:triangular-det` to `Matrix.det_of_upperTriangular`; `prop:adjugate` to `Matrix.mul_adjugate`; `cor:cramer` to `Matrix.cramer_eq_adjugate_mulVec`. Exercise ties: Vandermonde to `Matrix.det_vandermonde`; the small formulas to `Matrix.det_fin_two` and `Matrix.det_fin_three`.

**A1.C8 Eigenvalues and eigenvectors.** Folder `08-eigenvalues`, 32 pages. Lean module `Math3/A1/Ch08Eigenvalues.lean`.

- 8.1 Directions that do not turn (`eigenvectors`): A**v** = λ**v** seen on the grid, and eigenvectors of projections, reflections, shears and rotations.
- 8.2 The characteristic polynomial (`characteristic-polynomial`): det(λI - A) = 0, its degree and its coefficients, the trace and the determinant.
- 8.3 Eigenspaces (`eigenspaces`): the eigenspace as a null space, and eigenvectors of distinct eigenvalues are independent.
- 8.4 Diagonalization (`diagonalization`): A = PDP^-1 exactly when there are n independent eigenvectors; powers A^k = PD^kP^-1.
- 8.5 Multiplicities (`multiplicities`): algebraic and geometric multiplicity, the bound between them, and the shear as the matrix that cannot be diagonalized.
- 8.6 Complex eigenvalues (`complex-eigenvalues`): the complex numbers as far as needed, rotation-scaling matrices, and the real form of a complex eigenpair.
- 8.7 Linear recurrences (`recurrences`): Fibonacci numbers by diagonalization (Binet's formula), and the growth rate as the largest eigenvalue.
- 8.8 The power method (`power-method`): repeated multiplication finds the dominant eigenvector, with its rate |λ2/λ1|.
- Definitions: `def:eigenvalue`, `def:eigenvector`, `def:eigenspace`, `def:characteristic-polynomial` (det(λI - A), monic, the convention of Mathlib; the text notes the convention det(A - λI) of other books), `def:trace`, `def:diagonalizable`, `def:algebraic-multiplicity`, `def:geometric-multiplicity`.
- Theorems: `thm:eigenvalue-root` (λ is an eigenvalue of A exactly when it is a root of the characteristic polynomial); `thm:eigenvectors-independent` (eigenvectors of distinct eigenvalues are linearly independent); `thm:diagonalizable-criterion` (A is diagonalizable exactly when R^n, or C^n, has a basis of eigenvectors of A, exactly when the geometric multiplicities add up to n); `thm:multiplicity-bound` (geometric multiplicity ≤ algebraic multiplicity); `thm:trace-det-eigenvalues` (over C, det A is the product and tr A the sum of the eigenvalues counted with algebraic multiplicity). `cor:distinct-eigenvalues` (n distinct eigenvalues imply diagonalizable); `prop:similar-charpoly` (similar matrices have the same characteristic polynomial); `prop:power-method` (convergence of the power method when |λ1| > |λ2| and the start has a component along the first eigenvector; stated with `lean="none: a statement about the limit of floating point iterates is replaced by the exact statement on directions, proved in A2.C13"`).
- Algorithms: `alg:charpoly-small` (the characteristic polynomial of 2 by 2 and 3 by 3 matrices from trace, sums of minors and determinant) in `examples/A1/eigen/charpoly.go`; `alg:power-method` in `examples/A1/eigen/power.go` regions `iterate` and `rayleigh`; `alg:inverse-iteration` in the same file region `inverse`.
- Figures: `a1-eigenvalues-opening` (a grid under a matrix, with the two eigenvector lines that stay in place drawn in colour); `a1-eigen-gallery` (eigenvectors of a projection, a reflection, a shear and a rotation, the last with none); `a1-av-circle` (the vectors **v** on the unit circle and A**v** from each, the eigen-directions where they line up); `a1-charpoly-graph` (the graph of the characteristic polynomial of a 3 by 3 matrix with its three real roots); `a1-trace-det-plane` (the trace-determinant plane with the parabola tr^2 = 4 det dividing real from complex eigenvalues); `a1-eigenbasis-grid` (the eigenbasis grid in which A is a stretch along the axes); `a1-diagonal-powers` (A^k**x** for k = 0 to 6 following the dominant direction); `a1-shear-defective` (a shear: one eigenline only); `a1-rotation-scaling` (complex eigenvalues as rotation with scaling, the spiral of A^k**x**); `a1-fibonacci-growth` (Fibonacci vectors approaching the eigenline of slope the golden ratio); `a1-power-method` (iterates of the power method on the unit circle converging to the eigen-direction); `a1-power-convergence` (error against step for three ratios |λ2/λ1|, measured).
- Exercises: ★ eigenvalues and eigenvectors of 2 by 2 and triangular matrices, diagonalize a given matrix; ★★ eigenvalues of A^2, A^-1 and A + cI, A^100 by diagonalization, which matrices of a family are diagonalizable, the general term of a linear recurrence; ★★★ prove `thm:eigenvectors-independent` (Lean), AB and BA have the same characteristic polynomial (Lean), the companion matrix of a monic polynomial has that polynomial as its characteristic polynomial; ★★★★ Gershgorin's disc theorem and its use to locate eigenvalues (source: gershgorin1931; a full chapter in A2.C13), and commuting diagonalizable matrices are diagonalized by one P (source: hornjohnson2013, Theorem 1.3.21).
- Sources: `cayley1858` (the characteristic equation), `axler2024` (Chapters 5 and 8), `strang2023` (Chapter 6), `misespollaczek1929` (the power method), `trefethenbau1997` (Lecture 24).
- Lean: own `Math3.A1.IsDiagonalizable A := ∃ P : Matrix n n K, IsUnit P ∧ (P⁻¹ * A * P).IsDiag`, proven equivalent to the existence of a basis of eigenvectors (D7, with `Matrix.IsDiag`). Ties: `def:eigenvector` to `Module.End.HasEigenvector` of `Matrix.toLin'` and `Module.End.mem_eigenspace_iff`; `def:characteristic-polynomial` to `Matrix.charpoly`; `thm:eigenvalue-root` to `Matrix.mem_spectrum_iff_isRoot_charpoly` and `Module.End.hasEigenvalue_iff_isRoot` **(verify: this name was found for the minimal polynomial; the charpoly form is `Module.End.mem_spectrum_iff_isRoot_charpoly`)**; `thm:eigenvectors-independent` to `Module.End.eigenvectors_linearIndependent`; `thm:diagonalizable-criterion` **(new: the equivalence is short from `Module.End.eigenspaces_iSupIndep` and the own definition)**; `thm:multiplicity-bound` **(new)**; `thm:trace-det-eigenvalues` to `Matrix.det_eq_prod_roots_charpoly` and `Matrix.trace_eq_sum_roots_charpoly`, with `Matrix.det_eq_prod_roots_charpoly_of_splits` for the real case; `prop:similar-charpoly` to `Matrix.charpoly_units_conj`; exercise AB and BA to `Matrix.charpoly_mul_comm`; `def:trace` to `Matrix.trace` with `Matrix.trace_eq_neg_charpoly_coeff`.

**A1.C9 Markov chains, graphs and differential equations.** Folder `09-markov-graphs-odes`, 30 pages. Lean module `Math3/A1/Ch09MarkovGraphsOdes.lean`.

- 9.1 Markov chains (`markov-chains`): column-stochastic matrices, the state vector **x**_(k+1) = P**x**_k, the eigenvalue 1 and the steady state.
- 9.2 Ranking web pages (`pagerank`): the PageRank matrix with damping as a positive stochastic matrix, and its steady state by the power method.
- 9.3 Graphs and their Laplacians (`laplacian`): the incidence and Laplacian matrices, the quadratic form as the sum of squares over edges, and connected components as the null space.
- 9.4 Systems of differential equations (`linear-odes`): **x**' = A**x**, solutions from eigenvectors, and the phase portraits of 2 by 2 systems (saddle, node, spiral, center).
- 9.5 The matrix exponential (`matrix-exponential`): e^(tA) as a series, its value for diagonalizable A, and the solution e^(tA)**x**_0.
- 9.6 Stability (`stability`): the sign of the real parts of the eigenvalues decides decay or growth, for differential equations and (with |λ| < 1) for iterations.
- Definitions: `def:stochastic-matrix` (column sums 1, entries at least 0), `def:steady-state`, `def:regular-chain`, `def:graph-laplacian`, `def:matrix-exponential`, `def:stable`.
- Theorems: `thm:stochastic-eigenvalue` (1 is an eigenvalue of a stochastic matrix and every eigenvalue has |λ| ≤ 1); `thm:perron-positive` (a stochastic matrix with all entries positive has a unique steady state with positive entries, and P^k**x** converges to it for every probability vector **x**; stated here as a `def ... : Prop` and proved in A2.C13, see the Lean item); `thm:laplacian-components` (the dimension of the null space of the Laplacian is the number of connected components); `thm:linear-ode` (the unique solution of **x**' = A**x**, **x**(0) = **x**_0 is e^(tA)**x**_0); `thm:exp-diagonal` (if A = PDP^-1 then e^(tA) = P e^(tD) P^-1, and e^(tD) is diagonal with entries e^(tλ_i)). `prop:laplacian-form` (**x**^T L**x** is the sum of (x_i - x_j)^2 over the edges); `prop:stability`.
- Algorithms: `alg:markov-iterate` in `examples/A1/markov/markov.go`; `alg:pagerank` in `examples/A1/markov/pagerank.go` regions `matrix` and `power`; `alg:laplacian` in `examples/A1/graph/laplacian.go`; `alg:expm` (scaling and squaring with a Taylor polynomial) in `examples/A1/ode/expm.go`; `alg:phase-portrait` (Euler steps against the exact solution) in `examples/A1/ode/phase.go`.
- Figures: `a1-dynamics-opening` (a 2 by 2 phase portrait with the eigenlines and the flow); `a1-markov-weather` (a three-state chain drawn as a graph with transition probabilities); `a1-markov-convergence` (the state vector moving on the probability triangle towards the steady state); `a1-pagerank-web` (a small web of eight pages with arrows and node sizes by rank); `a1-pagerank-convergence` (error of the power method on the PageRank matrix against the step for damping 0.85, 0.95 and 0.99); `a1-graph-laplacian` (a graph and its Laplacian matrix); `a1-components-nullspace` (a graph with two components and the two indicator vectors that span the null space); `a1-fiedler-split` (the eigenvector of the second smallest eigenvalue colouring the vertices of a graph into two parts, after fiedler1973); `a1-phase-gallery` (saddle, node, spiral, center in four panels); `a1-trace-det-stability` (the trace-determinant plane with the kinds of phase portrait); `a1-exp-series` (partial sums of e^(tA)**x**_0 approaching the solution curve); `a1-euler-vs-exact` (Euler steps leaving a center orbit).
- Exercises: ★ steady states of 2 by 2 chains, solve 2 by 2 systems of differential equations from eigenvectors; ★★ the long-run share in a population model, the Laplacian of paths and cycles and their eigenvalues, classify phase portraits from trace and determinant; ★★★ prove `thm:stochastic-eigenvalue` (Lean), the eigenvalues of the cycle graph by the discrete Fourier vectors, e^(A+B) ≠ e^A e^B for two non-commuting matrices (Lean); ★★★★ Kirchhoff's matrix-tree theorem: the number of spanning trees is any cofactor of the Laplacian (source: kirchhoff1847, with the proof by the Cauchy-Binet formula) and PageRank as the stationary distribution of a random surfer (source: brin1998) (Compute).
- Sources: `markov1906`, `brin1998`, `kirchhoff1847`, `fiedler1973`, `strang2023` (Chapter 6 and the chapter on applications), `hirsch2013` **(verify: Hirsch, Smale and Devaney, Differential Equations, Dynamical Systems and an Introduction to Chaos, 3rd edition)**.
- Lean: own `Math3.A1.PerronPositive : Prop`, the statement of `thm:perron-positive` as a `def` (D6: a statement whose proof is not in the volume); A2.C13 proves `Math3.A2.perronPositive_holds : Math3.A1.PerronPositive`, and `bookexport` records the link (the first proof of a statement of one volume in a later volume, section 8). Ties: `def:stochastic-matrix` to `Matrix.colStochastic` (the column convention of A1; P1 and later use the row form `Matrix.rowStochastic`, and the text says so); `thm:stochastic-eigenvalue` **(new, short; the row form uses `one_vecMul_of_mem_rowStochastic`)**; `thm:laplacian-components` to `SimpleGraph.card_connectedComponent_eq_finrank_ker_toLin'_lapMatrix` with `SimpleGraph.lapMatrix_mulVec_eq_zero_iff_forall_reachable`; `prop:laplacian-form` to `SimpleGraph.lapMatrix_toLinearMap₂'` and `SimpleGraph.posSemidef_lapMatrix`; `def:matrix-exponential` to `NormedSpace.exp`; `thm:linear-ode` to `hasDerivAt_exp_smul_const` (existence) and `ODE_solution_unique` (uniqueness, `Analysis/ODE/ExistUnique.lean`); `thm:exp-diagonal` to `Matrix.exp_conj` and `Matrix.exp_diagonal`; exercise on e^(A+B) to `Matrix.exp_add_of_commute` for the commuting case. `prop:stability` is tied for the diagonalizable case and has `lean="none: the general case needs the Jordan form of A2.C6"` for the rest.

**A1.C10 Inner products and orthogonality.** Folder `10-orthogonality`, 32 pages. Lean module `Math3/A1/Ch10Orthogonality.lean`.

- 10.1 Inner products (`inner-products`): the axioms of a real inner product, the dot product and weighted products on R^n, and ∫ f g on continuous functions on [0, 1].
- 10.2 Orthogonal and orthonormal bases (`orthonormal-bases`): orthogonal sets are independent; coordinates in an orthonormal basis are dot products.
- 10.3 Orthogonal complements (`complements`): W^⊥, dim W + dim W^⊥ = n, and the row space and null space as complements.
- 10.4 Projections (`projections`): projection onto a line and onto a subspace, the projection matrix, and the best approximation property.
- 10.5 Gram-Schmidt (`gram-schmidt`): the process, its result as A = QR, and the modified form that loses less to round-off.
- 10.6 Orthogonal matrices (`orthogonal-matrices`): Q^T Q = I, rotations and reflections, length and angle kept, det Q = ±1.
- 10.7 Householder reflections (`householder`): a reflection that sends a vector to a multiple of **e**1, and QR by reflections.
- Definitions: `def:inner-product`, `def:inner-product-space`, `def:orthogonal`, `def:orthonormal`, `def:orthogonal-complement`, `def:orthogonal-projection`, `def:orthogonal-matrix`, `def:qr-factorization`, `def:householder-reflection`.
- Theorems: `thm:orthogonal-independent` (nonzero orthogonal vectors are independent); `thm:complement` (for a subspace W of a finite-dimensional inner product space, V = W ⊕ W^⊥ and (W^⊥)^⊥ = W); `thm:best-approximation` (the orthogonal projection of **v** on W is the unique point of W nearest to **v**, characterized by **v** - p ⊥ W); `thm:gram-schmidt` (from independent **a**1, ..., **a**k the process gives orthonormal **q**1, ..., **q**k with the same span at each step); `thm:qr` (a matrix with independent columns is QR with Q having orthonormal columns and R upper triangular with positive diagonal, and the factors are unique). `prop:orthogonal-matrix` (Q is orthogonal exactly when it keeps lengths, exactly when its columns are orthonormal); `prop:fundamental-orthogonality` (the null space is the orthogonal complement of the row space).
- Algorithms: `alg:gram-schmidt` in `examples/A1/qr/gramschmidt.go` regions `classical` and `modified`; `alg:householder-qr` in `examples/A1/qr/householder.go` regions `reflector` and `factor`; `alg:projection` in `examples/A1/qr/project.go`. A test measures the loss of orthogonality ‖Q^T Q - I‖ of the three methods on a Hilbert matrix of order 10.
- Figures: `a1-orthogonality-opening` (a vector, its projection on a plane and the error at a right angle); `a1-orthonormal-coordinates` (coordinates as dot products in a tilted orthonormal basis); `a1-complement-line-plane` (a line and its orthogonal plane in R^3); `a1-row-null-orthogonal` (the row space and null space of a 2 by 3 matrix meeting at a right angle); `a1-projection-line` (projection onto a line with the formula); `a1-best-approximation` (the circle of points of W at equal distance and the nearest point); `a1-gram-schmidt-steps` (three vectors made orthogonal one step at a time); `a1-qr-columns` (the columns of A and of Q with the triangular R relating them); `a1-orthogonal-maps` (a rotation and a reflection keeping a shape); `a1-householder-mirror` (the mirror that reflects **x** to |**x**|**e**1); `a1-loss-of-orthogonality` (‖Q^T Q - I‖ for classical Gram-Schmidt, modified Gram-Schmidt and Householder, measured); `a1-function-angle` (two functions on [0, 1] with their inner product as an area).
- Exercises: ★ projections onto lines and planes, check orthogonality, run Gram-Schmidt by hand; ★★ projection matrices and their properties P^2 = P = P^T, orthogonal complements of given subspaces, QR of small matrices; ★★★ prove `thm:complement` (Lean), prove that the product of orthogonal matrices is orthogonal and det Q = ±1 (Lean), the Legendre polynomials from Gram-Schmidt on 1, x, x^2, x^3; ★★★★ Householder's QR and its count of operations (source: householder1958) (Compute), and the Cartan-Dieudonné theorem in R^n: every orthogonal map is a product of at most n reflections (source: gallier2011 **(verify)**, with the proof by the reflections of 10.7).
- Sources: `gram1883`, `schmidt1907`, `householder1958`, `trefethenbau1997` (Lectures 7 to 10), `axler2024` (Chapter 6), `strang2023` (Chapter 4).
- Lean: the book works in `EuclideanSpace ℝ (Fin n)` from this chapter on, and in a general `InnerProductSpace ℝ V` for 10.1; the bridge from `Math3.A1.Vec n` of C1 is `EuclideanSpace.inner_eq_star_dotProduct`. Own `Math3.A1.qr`, a definition of Q and R from `InnerProductSpace.gramSchmidtNormed` with the proof that A = QR (D7 does not apply: Mathlib has no QR). Ties: `def:orthonormal` to `Orthonormal`; `thm:orthogonal-independent` to `linearIndependent_of_ne_zero_of_inner_eq_zero`; `thm:complement` to `Submodule.finrank_add_finrank_orthogonal` and `Submodule.orthogonal_orthogonal`, with `Submodule.exists_isCompl` for the direct sum; `thm:best-approximation` to `Submodule.starProjection_minimal` and `Submodule.norm_eq_iInf_iff_real_inner_eq_zero`, with `Submodule.orthogonalProjection` for `def:orthogonal-projection`; `thm:gram-schmidt` to `InnerProductSpace.gramSchmidt_orthogonal`, `InnerProductSpace.span_gramSchmidt`, `InnerProductSpace.gramSchmidt_ne_zero` and `InnerProductSpace.gramSchmidtNormed_orthonormal`; `thm:qr` **(new)**; `prop:orthogonal-matrix` to `Matrix.mem_orthogonalGroup_iff` and `Matrix.orthogonalGroup`; `prop:fundamental-orthogonality` **(new, short)**; extension of an orthonormal set to `Orthonormal.exists_orthonormalBasis_extension`.

**A1.C11 Least squares.** Folder `11-least-squares`, 24 pages. Lean module `Math3/A1/Ch11LeastSquares.lean`.

- 11.1 When A**x** = **b** has no solution (`inconsistent-systems`): too many equations, measurement error, and the residual to be made small.
- 11.2 The normal equations (`normal-equations`): A^T A**x** = A^T **b** from the best approximation of C10, and when A^T A is invertible.
- 11.3 Fitting lines and curves (`fitting`): regression lines, polynomial fits, and fitting a circle by a linear trick.
- 11.4 Least squares by QR (`least-squares-qr`): R**x** = Q^T **b**, and why it is better than the normal equations.
- 11.5 Approximation of functions (`approximation`): the best trigonometric polynomial in the inner product of 10.1, and Fourier coefficients as projections, on samples of a function so that all is in R^n.
- 11.6 Conditioning (`conditioning`): a first look at the sensitivity of least squares, with the condition number given by the SVD of C13 as a forward reference.
- Definitions: `def:least-squares-solution`, `def:residual`, `def:normal-equations`, `def:regression-line`, `def:fourier-coefficient`.
- Theorems: `thm:normal-equations` (**x** is a least squares solution of A**x** = **b** exactly when A^T A**x** = A^T **b**); `thm:ata-invertible` (A^T A is invertible exactly when the columns of A are independent; in general rank A^T A = rank A); `thm:least-squares-unique` (the least squares solution exists, and is unique exactly when the columns are independent); `thm:least-squares-qr` (if A = QR with independent columns, the least squares solution is R^-1 Q^T **b**). `prop:regression-line` (the formulas for slope and intercept, and the line passes through the mean point); `prop:discrete-fourier` (on N equally spaced samples, the sampled sines and cosines are orthogonal).
- Algorithms: `alg:lsq-normal` and `alg:lsq-qr` in `examples/A1/lsq/lsq.go` regions `normal` and `qr`; `alg:polyfit` in `examples/A1/lsq/fit.go`; a test shows the two methods agree on the data of the chapter and differ on a nearly dependent polynomial basis.
- Figures: `a1-least-squares-opening` (**b** outside the column space plane, its projection A**x**-hat and the residual at a right angle); `a1-regression-line` (points and the line with vertical residuals); `a1-residuals-squares` (the squares of the residuals drawn as squares, the sum made least); `a1-polyfit-degrees` (fits of degree 1, 3 and 9 to the same noisy data); `a1-circle-fit` (a circle fitted to points by the linear trick); `a1-ceres-orbit` (observations of Ceres in 1801 and the fitted path, drawn from published data **(verify data source)**); `a1-normal-vs-qr` (error of the normal equations and of QR against the condition number, measured); `a1-fourier-square-wave` (partial Fourier sums of a sampled square wave); `a1-fourier-projection` (the projection of a sampled function on the span of a few sines, as a picture in function space).
- Exercises: ★ normal equations for small systems, regression lines through given points; ★★ fit a parabola, the projection matrix A(A^T A)^-1 A^T, weighted least squares; ★★★ prove `thm:normal-equations` (Lean), prove `thm:ata-invertible` (Lean), the mean of the data minimizes the sum of squared deviations; ★★★★ the history of least squares: Legendre 1805 and Gauss 1809 (source: stigler1981), and the effect of one outlier, with least absolute deviations as a contrast (source: huber1981) (Compute).
- Sources: `legendre1805`, `gauss1809`, `stigler1981`, `strang2023` (Chapter 4), `trefethenbau1997` (Lectures 11 and 18), `bjorck1996` **(verify: Björck, Numerical Methods for Least Squares Problems, SIAM 1996)**.
- Lean: own `Math3.A1.IsLeastSquares A b x : Prop := ∀ y, ‖A *ᵥ x - b‖ ≤ ‖A *ᵥ y - b‖` in `EuclideanSpace ℝ (Fin m)` (D7 does not apply: Mathlib has no least squares by name). Ties: `thm:normal-equations` **(new)**, from `Submodule.norm_eq_iInf_iff_real_inner_eq_zero` applied to the column space `LinearMap.range (Matrix.mulVecLin A)`; `thm:ata-invertible` to `Matrix.rank_transpose_mul_self` and `Matrix.ker_mulVecLin_conjTranspose_mul_self`; `thm:least-squares-unique` **(new)**; `thm:least-squares-qr` **(new, from the `Math3.A1.qr` of C10)**; `prop:regression-line` **(new, short)**; `prop:discrete-fourier` **(new)**.

**A1.C12 Symmetric matrices and the spectral theorem.** Folder `12-symmetric`, 30 pages. Lean module `Math3/A1/Ch12Symmetric.lean`.

- 12.1 Real eigenvalues (`real-eigenvalues`): a real symmetric matrix has real eigenvalues and orthogonal eigenvectors for distinct eigenvalues.
- 12.2 The spectral theorem (`spectral-theorem`): A = QΛQ^T, with a proof by induction on n through an eigenvector and its orthogonal complement.
- 12.3 Quadratic forms and principal axes (`principal-axes`): **x**^T A**x**, change to the eigenbasis, ellipses and hyperbolas in their axes, and the sum of rank one projections.
- 12.4 Positive definite matrices (`positive-definite`): the five tests (energy, eigenvalues, pivots, leading minors, A = R^T R) and their equivalence.
- 12.5 Cholesky factorization (`cholesky`): A = LL^T, its algorithm, and its cost (half of LU).
- 12.6 The Rayleigh quotient (`rayleigh`): the largest and smallest eigenvalues as the maximum and minimum of **x**^T A**x** / **x**^T **x**, and the Jacobi method for all eigenvalues of a small symmetric matrix.
- Definitions: `def:symmetric-matrix` (home in C3; here the operator form), `def:spectral-decomposition`, `def:quadratic-form`, `def:positive-definite`, `def:positive-semidefinite`, `def:cholesky-factorization`, `def:rayleigh-quotient`.
- Theorems: `thm:symmetric-real-eigenvalues` (every eigenvalue of a real symmetric matrix is real, and eigenvectors of distinct eigenvalues are orthogonal); `thm:spectral-real` (a real symmetric matrix is QΛQ^T with Q orthogonal and Λ real diagonal); `thm:positive-definite-tests` (for symmetric A, these are equivalent: **x**^T A**x** > 0 for **x** ≠ **0**; all eigenvalues are positive; A = R^T R with R invertible; all leading principal minors are positive; all pivots are positive); `thm:cholesky` (a positive definite matrix is LL^T with L lower triangular with positive diagonal, in one way only); `thm:rayleigh` (the maximum of the Rayleigh quotient is the largest eigenvalue and is reached at its eigenvectors, and the same for the minimum). `cor:principal-axes` (every quadratic form is a sum of λ_i y_i^2 in orthonormal coordinates); `prop:spectral-sum` (A = Σ λ_i **q**_i **q**_i^T).
- Algorithms: `alg:cholesky` in `examples/A1/chol/chol.go`; `alg:jacobi-eigen` in `examples/A1/jacobi/jacobi.go` regions `rotation` and `sweep` (Jacobi 1846); a test checks A = QΛQ^T to round-off on random symmetric matrices of order 50.
- Figures: `a1-symmetric-opening` (the unit circle and its image ellipse under a symmetric matrix, with the eigenvectors along the axes); `a1-orthogonal-eigenvectors` (the two eigenlines of a symmetric 2 by 2 matrix at a right angle, against a non-symmetric one); `a1-spectral-rank-one` (A as a sum of two rank one pieces drawn as stretches along lines); `a1-quadratic-surfaces` (the graphs of **x**^T A**x** for positive definite, indefinite and semidefinite A); `a1-level-sets` (level curves: ellipses, hyperbolas, parallel lines); `a1-principal-axes` (a tilted ellipse and its principal axes); `a1-conic-classification` (the plane of 2 by 2 symmetric matrices divided by the type of conic); `a1-cholesky-pattern` (the fill of L for a band matrix); `a1-rayleigh-sphere` (the Rayleigh quotient as a colour on the unit sphere with its maximum and minimum at the eigenvectors); `a1-jacobi-sweeps` (the off-diagonal mass against the sweep number, measured); `a1-energy-bowl` (gradient descent on a quadratic bowl, as a preview of optimization).
- Exercises: ★ diagonalize symmetric 2 by 2 and 3 by 3 matrices by orthogonal Q, classify quadratic forms; ★★ test positive definiteness by each of the five tests, the principal axes of a conic, Cholesky of a 3 by 3 matrix; ★★★ prove that A^T A is positive semidefinite and is positive definite exactly when A has independent columns (Lean), prove that the sum of positive definite matrices is positive definite (Lean), the square root of a positive definite matrix and its uniqueness; ★★★★ the Courant-Fischer min-max theorem for the middle eigenvalues (source: fischer1905, courant1920; proof in hornjohnson2013, Theorem 4.2.6 **(verify theorem number)**), and Sylvester's criterion for semidefinite matrices needs all principal minors, not only the leading ones (source: hornjohnson2013, Section 7.2).
- Sources: `sylvester1852`, `jacobi1846`, `axler2024` (Chapter 7), `strang2023` (Chapter 7), `hornjohnson2013` (Chapters 4 and 7), `trefethenbau1997` (Lecture 23).
- Lean: Mathlib states the spectral theorem for Hermitian matrices over `RCLike` fields; the book's real statement is the case `𝕜 = ℝ`, through `Matrix.isHermitian_iff_isSymm`. Own `Math3.A1.spectralReal`, the statement in the form A = QΛQ^T with `Q ∈ Matrix.orthogonalGroup`, derived from Mathlib (D7: the book's form and Mathlib's form are proven equal). Ties: `thm:symmetric-real-eigenvalues` to `Matrix.IsHermitian.eigenvalues_mem_spectrum_real` and `LinearMap.IsSymmetric.orthogonalFamily_eigenspaces`; `thm:spectral-real` to `Matrix.IsHermitian.spectral_theorem`, `Matrix.IsHermitian.eigenvectorUnitary` and `LinearMap.IsSymmetric.eigenvectorBasis`; `thm:positive-definite-tests` to `Matrix.IsHermitian.posDef_iff_eigenvalues_pos`, `Matrix.posDef_iff_dotProduct_mulVec` and `Matrix.PosDef.det_pos`, with the leading minors test **(new: Mathlib has no Sylvester criterion)**; `thm:cholesky` to `LDL.lower_conj_diag` (root namespace `LDL`, `Analysis/Matrix/LDL.lean`) with the step from LDL^T to LL^T **(new, short)**; `thm:rayleigh` to `LinearMap.IsSymmetric.hasEigenvalue_iSup_of_finiteDimensional` and `LinearMap.IsSymmetric.hasEigenvalue_iInf_of_finiteDimensional`, with `ContinuousLinearMap.rayleighQuotient`; `cor:principal-axes` to `LinearMap.IsSymmetric.diagonalization`; exercise on A^T A to `Matrix.posSemidef_conjTranspose_mul_self`; determinant and trace by eigenvalues to `Matrix.IsHermitian.det_eq_prod_eigenvalues` and `LinearMap.IsSymmetric.trace_eq_sum_eigenvalues`.

**A1.C13 The singular value decomposition.** Folder `13-svd`, 30 pages. Lean module `Math3/A1/Ch13Svd.lean`.

- 13.1 The circle and the ellipse (`circle-to-ellipse`): every matrix maps the unit circle to an ellipse; its axes are the singular vectors and their lengths the singular values.
- 13.2 The decomposition (`svd`): A = UΣV^T for every m by n matrix, by the spectral theorem for A^T A, and the reduced form.
- 13.3 Reading the SVD (`reading-the-svd`): rank, the four fundamental subspaces, and A as a sum of rank one matrices σ_i **u**_i **v**_i^T.
- 13.4 Norms and the condition number (`norms`): ‖A‖ = σ_1, the Frobenius norm, and κ(A) = σ_1/σ_n; least squares sensitivity again.
- 13.5 The pseudoinverse (`pseudoinverse`): A^+ = VΣ^+U^T and the least squares solution of least length.
- 13.6 Low-rank approximation (`low-rank`): the Eckart-Young theorem, and the best rank k approximation as the first k terms.
- 13.7 Image compression (`image-compression`): a grey image as a matrix, its singular values, and the image at ranks 1, 5, 20, 50.
- Definitions: `def:singular-value`, `def:singular-vectors`, `def:svd`, `def:spectral-norm`, `def:frobenius-norm`, `def:condition-number`, `def:pseudoinverse`.
- Theorems: `thm:svd` (every real m by n matrix is UΣV^T with U and V orthogonal and Σ diagonal with σ_1 ≥ ... ≥ σ_r > 0 and zeros after; the σ_i are the square roots of the eigenvalues of A^T A); `thm:svd-rank` (the rank of A is the number of nonzero singular values, and the singular vectors give orthonormal bases of the four fundamental subspaces); `thm:norm-sigma` (‖A‖ = σ_1, and ‖A‖_F^2 is the sum of the σ_i^2); `thm:pseudoinverse` (A^+ **b** is the least squares solution of A**x** = **b** of least length); `thm:eckart-young` (A_k, the sum of the first k terms, is a nearest matrix of rank at most k to A in the spectral norm and in the Frobenius norm). `prop:ellipse` (the image of the unit sphere is an ellipsoid with semi-axes σ_i**u**_i, for A square and invertible).
- Algorithms: `alg:svd-jacobi` (one-sided Jacobi, after hestenes1958) in `examples/A1/svd/svd.go` regions `rotate` and `sweep`; `alg:pinv` in `examples/A1/svd/pinv.go`; `alg:compress` in `examples/A1/svd/compress.go` (reads a PGM file from `examples/A1/svd/testdata/`); the text says why the SVD is not computed from A^T A, with the loss measured in a test.
- Figures: `a1-svd-opening` (the unit circle, V^T turning it, Σ stretching it, U turning the ellipse into place: four panels); `a1-circle-ellipse` (the unit circle and its image with singular vectors marked); `a1-svd-factors` (the shapes of U, Σ and V^T for a tall, a wide and a square matrix); `a1-svd-subspaces` (the four subspaces with the singular vectors as bases, after the picture of C5); `a1-rank-one-sum` (a matrix drawn as an image and its rank one terms); `a1-singular-value-decay` (singular values of an image on a log scale); `a1-compression-ranks` (one image at ranks 1, 5, 20 and 50, beside the original); `a1-condition-ellipse` (a thin ellipse: small σ_n and a large condition number); `a1-pseudoinverse-geometry` (A^+ sending **b** to the row space point of least length); `a1-eckart-young-error` (the error ‖A - A_k‖ against k, equal to σ_(k+1)); `a1-svd-sphere-3d` (the unit sphere and its image ellipsoid in R^3).
- Exercises: ★ the SVD of 2 by 2 matrices and of rank one matrices; ★★ the norm and condition number from the singular values, pseudoinverses of small matrices, the SVD of a symmetric matrix and of an orthogonal one; ★★★ prove that the singular values of A and A^T are the same nonzero numbers (Lean), prove `thm:norm-sigma` (Lean), the polar decomposition A = QS from the SVD; ★★★★ randomized SVD: a range sketch with a Gaussian matrix and its error (source: halko2011) (Compute), and the Eckart-Young theorem in the Frobenius norm by Weyl's inequalities for singular values (source: eckart1936, with the proof in hornjohnson2013, Section 7.4 **(verify section)**).
- Sources: `beltrami1873` and `jordan1874` (the first SVD, for square real matrices), `eckart1936`, `golub1965` (Golub and Kahan, the computation), `stewart1993` (Stewart, On the early history of the singular value decomposition, SIAM Review), `trefethenbau1997` (Lectures 4 and 5), `strang2023` (Chapter 7).
- Lean: Mathlib v4.36.0 has `LinearMap.singularValues` (file `Analysis/InnerProductSpace/SingularValues.lean`) but no factorization theorem. Own `Math3.A1.svd_exists` (the statement of `thm:svd` for `Matrix (Fin m) (Fin n) ℝ`), proven from the spectral theorem for A^T A and `Matrix.rank_transpose_mul_self`; own `Math3.A1.singularValues A`, the sorted square roots of the eigenvalues of A^T A, proven equal to `LinearMap.singularValues` of `Matrix.toEuclideanLin A` on its first min(m, n) indices (D7). Ties: `thm:svd` **(new)**; `thm:svd-rank` to `Matrix.IsHermitian.rank_eq_card_non_zero_eigs` and `LinearMap.support_singularValues`; `thm:norm-sigma` to `Matrix.l2_opNorm_conjTranspose_mul_self` and `Matrix.frobenius_norm_def`, with `LinearMap.sq_singularValues_fin` and `LinearMap.hasEigenvalue_adjoint_comp_self_sq_singularValues`; `thm:pseudoinverse` **(new)**; `thm:eckart-young` **(new)**; `prop:ellipse` **(new)**; the ordering to `LinearMap.singularValues_antitone`.

**A1.C14 Data and principal components.** Folder `14-data-pca`, 24 pages. Lean module `Math3/A1/Ch14DataPca.lean`.

- 14.1 Data as a matrix (`data-matrix`): rows as samples, columns as features, centring and scaling.
- 14.2 The covariance matrix (`covariance`): sample covariance as (1/(N - 1)) X^T X for centred X, and why it is positive semidefinite.
- 14.3 Principal components (`principal-components`): the direction of largest variance as the top eigenvector, by the Rayleigh quotient of C12, and the next ones under orthogonality.
- 14.4 PCA by the SVD (`pca-svd`): principal directions as right singular vectors of X, scores as UΣ, explained variance as σ_i^2.
- 14.5 The best subspace (`best-subspace`): the first k principal directions span the k-dimensional subspace nearest to the data in the sum of squared distances, by Eckart-Young.
- 14.6 An example and its limits (`iris`): the iris data of Anderson and Fisher in two components, and what PCA cannot see (scale, outliers, curved structure).
- Definitions: `def:centred-data`, `def:sample-covariance`, `def:principal-direction`, `def:principal-score`, `def:explained-variance`.
- Theorems: `thm:covariance-psd` (the sample covariance matrix is symmetric positive semidefinite); `thm:pca-variance` (the variance of the data along a unit vector **w** is **w**^T S**w**, and its maximum over unit vectors is the largest eigenvalue of S, reached at its eigenvectors; the k-th direction maximizes it among unit vectors orthogonal to the first k - 1); `thm:pca-svd` (the eigenvectors of S are the right singular vectors of the centred X, with eigenvalues σ_i^2/(N - 1)); `thm:best-subspace` (the span of the first k principal directions minimizes the sum of squared distances from the data points among all k-dimensional subspaces).
- Algorithms: `alg:pca` in `examples/A1/pca/pca.go` regions `centre`, `svd` and `scores`, using the SVD package of C13; the iris data in `examples/A1/pca/testdata/iris.csv` (the data set of fisher1936, in the public domain).
- Figures: `a1-pca-opening` (a cloud of points in the plane with its two principal axes and the ellipse of the covariance); `a1-centring` (the cloud before and after centring); `a1-variance-direction` (variance along directions as a rose curve around the cloud, longest at the first component); `a1-covariance-ellipse` (the ellipse **x**^T S^-1 **x** = 1 and its axes); `a1-scree-plot` (explained variance against component number for the iris data); `a1-iris-pca` (the 150 flowers in the plane of the first two components, coloured by species); `a1-best-line` (the line through the cloud that minimizes perpendicular distances, against the regression line of C11 that minimizes vertical ones); `a1-pca-fails` (points on a circle, where no direction is preferred, and a curved band that a line misses).
- Exercises: ★ covariance matrices of small data sets, principal directions of 2 by 2 covariances; ★★ PCA of a 3-dimensional cloud by hand and by code, scale and units (standardized against raw), the relation of scores to the SVD; ★★★ prove `thm:covariance-psd` (Lean), prove that the total variance is the trace of S and is kept by any orthonormal change of axes (Lean), the difference between the best line of PCA and the regression line; ★★★★ eigenfaces: PCA on face images (source: turk1991) (Compute), and PCA as the first use of the SVD in statistics (source: pearson1901, hotelling1933).
- Sources: `pearson1901`, `hotelling1933`, `fisher1936`, `anderson1935`, `jolliffe2002` (Jolliffe, Principal Component Analysis, 2nd edition), `strang2019` **(verify: Strang, Linear Algebra and Learning from Data, 2019)**.
- Lean: own `Math3.A1.centre X`, `Math3.A1.sampleCov X` and `Math3.A1.variance X w`, with no Mathlib counterpart in the form of the book (Mathlib's covariance is for random variables; the bridge to it belongs to P1 and P2, not here). Ties: `thm:covariance-psd` to `Matrix.posSemidef_conjTranspose_mul_self` and `Matrix.PosSemidef`; `thm:pca-variance` to `LinearMap.IsSymmetric.hasEigenvalue_iSup_of_finiteDimensional` and the Rayleigh results of C12, with the orthogonal steps **(new)**; `thm:pca-svd` **(new, from `Math3.A1.svd_exists`)**; `thm:best-subspace` **(new, from `thm:eckart-young` in the Frobenius norm)**. Statements about the iris data are numerical examples, not formal statements.

### 4.6 Where the applications sit

| Application | Chapter and section | The tool it teaches |
| --- | --- | --- |
| Circuits, traffic, chemical balance | C2, 2.6 | Row reduction and free variables |
| Walks in a graph | C3, 3.8 | Matrix powers as compositions |
| Error-correcting codes | C4, 4.7 | Subspaces over another field |
| Computer graphics | C6, 6.7 | Matrices of maps, composition, homogeneous coordinates |
| Volume of a transformed region | C7, 7.8 | Determinant as volume scale |
| Fibonacci and linear recurrences | C8, 8.7 | Diagonalization and powers |
| Markov chains and PageRank | C9, 9.1 and 9.2 | The eigenvalue 1, the power method |
| Graph Laplacians and clustering | C9, 9.3 | Null spaces and symmetric eigenvectors |
| Differential equations | C9, 9.4 to 9.6 | Eigenvectors and the matrix exponential |
| Regression and curve fitting | C11, 11.3 | Projections and normal equations |
| Fourier approximation | C11, 11.5 | Orthogonal bases and coefficients as dot products |
| Conic sections and energy | C12, 12.3 | The spectral theorem |
| Image compression | C13, 13.7 | Low-rank approximation |
| Data and PCA | C14 | Covariance, Rayleigh quotient, the SVD |

### 4.7 The Go examples of A1

All listings come from one Go module, `examples/go.mod` (module `github.com/tamnd/math3-handbook/examples`, Go 1.27.3, standard library only). The packages of A1:

| Package | Files | Used by |
| --- | --- | --- |
| `examples/A1/mat` | `mat.go` (a dense float64 matrix type), `vec.go`, `mul.go`, `ofmap.go`, `rat.go` (the same over `math/big.Rat`) | all chapters |
| `examples/A1/rref` | `backsub.go`, `rref.go`, `rref_rat.go`, `nullspace.go`, `inverse.go`, `colspace.go`, `basis.go`, `subspaces.go` | C2 to C5 |
| `examples/A1/lu` | `lu.go` | C3, C12 |
| `examples/A1/codes` | `hamming.go` | C4 |
| `examples/A1/graphics` | `transform.go` | C6 |
| `examples/A1/det` | `det.go`, `cofactor.go`, `cramer.go` | C7 |
| `examples/A1/eigen` | `charpoly.go`, `power.go` | C8, C9 |
| `examples/A1/markov`, `examples/A1/graph`, `examples/A1/ode` | `markov.go`, `pagerank.go`, `laplacian.go`, `expm.go`, `phase.go` | C9 |
| `examples/A1/qr` | `gramschmidt.go`, `householder.go`, `project.go` | C10, C11 |
| `examples/A1/lsq` | `lsq.go`, `fit.go` | C11 |
| `examples/A1/chol`, `examples/A1/jacobi` | `chol.go`, `jacobi.go` | C12 |
| `examples/A1/svd` | `svd.go`, `pinv.go`, `compress.go` | C13, C14 |
| `examples/A1/pca` | `pca.go` | C14 |

Each package has a `_test.go` file that runs every worked example of the text that uses it, with the numbers printed in the book as the expected values, and the build of the examples runs these tests on a server ([content-format.md](../content-format.md)). A listing is at most 40 lines; a longer function is printed in regions. The code is written to be read: plain loops, no generics beyond what makes `mat` serve float64 and `big.Rat`, and names that follow the text (`pivot`, `free`, `q`, `r`). The figures of `figs/A1/` import these packages, so a figure of an algorithm draws the output of the listing in the text.

## 5. A2 Advanced Linear Algebra

### 5.1 The reader

The reader has finished A1 and F1, and is in the second half of a first year or in a second year. The reader can write a proof by induction and by contradiction, has computed with matrices for a semester, and wants the structure under the computations: spaces without coordinates, the shape of one operator, forms, tensors and the analysis of matrices. The reader may be heading for algebra (A3 to A6), for analysis (N4, N7), for geometry (G3, G4) or for computation and data (C1, C3, C4, P2). A2 is level 2, so vectors are plain, proofs are the main content, and the computations of A1 are taken as known.

### 5.2 What the reader can do at the end

- Work with vector spaces over any field, including finite fields and infinite-dimensional spaces, and with quotients and duals without choosing bases.
- Decompose a space under one operator: invariant subspaces, the minimal polynomial, the primary decomposition, the Jordan form and the rational canonical form; decide whether two matrices are similar, over any field.
- Use complex inner product spaces: adjoints, unitary and normal operators, the spectral theorem and its consequences (square roots, the polar decomposition, the SVD of an operator).
- Classify bilinear, quadratic and alternating forms, and use Sylvester's law of inertia.
- Build and compute with tensor products and exterior powers, and see the determinant as the action on the top exterior power.
- Estimate eigenvalues and errors with norms, Gershgorin discs, min-max principles and the Perron-Frobenius theorem.
- Name the main algorithms of numerical linear algebra, say what each costs and how stable it is, and choose the next volume.
- Read and adapt the Lean statements of the book, including statements about modules over F[x] and about operators on inner product spaces.

### 5.3 Prerequisites

`prerequisites: [A1, N1]`; F1 is in the closure through N1, and the roadmap check rejects it as a redundant direct prerequisite. All of A1 is used; A2 cites A1 by label (`A1, Theorem 6.2`). From F1: sets, functions, equivalence relations (for quotients), induction, cardinality (for C1), and the statement of Zorn's lemma, which A2.C1 states and uses without proof (its proof belongs to F3 Set Theory). From N1: the real numbers as a complete ordered field, and in Chapter 13 limits of sequences and series of real and complex numbers; the chapter prerequisite is also written in `chapter.yaml` of `13-matrix-analysis` and in the introduction. A2 is released at v0.5.0, before F1 and N1, so these references are open promises (C009) that the check lists until phase 2 closes them. The A2 Lean library imports `Math3.A1` and nothing else of Math3 (D8).

### 5.4 Parts and page budget

| Part | Chapter | Title | Folder | Pages |
| --- | --- | --- | --- | --- |
| I Spaces over any field | C1 | Vector spaces over a field | `01-vector-spaces` | 24 |
| | C2 | Quotients | `02-quotients` | 22 |
| | C3 | Duality | `03-duality` | 26 |
| | C4 | Direct sums and invariant subspaces | `04-invariant-subspaces` | 26 |
| II One operator | C5 | Polynomials of operators | `05-polynomials-of-operators` | 28 |
| | C6 | The Jordan form | `06-jordan-form` | 30 |
| | C7 | Modules over F[x] and the rational canonical form | `07-rational-form` | 30 |
| III Inner products and forms | C8 | Complex inner product spaces | `08-complex-inner-products` | 26 |
| | C9 | Normal operators and the spectral theorem | `09-spectral-theorem` | 30 |
| | C10 | Bilinear and quadratic forms | `10-forms` | 28 |
| IV Tensors | C11 | Tensor products | `11-tensor-products` | 26 |
| | C12 | Multilinear and exterior algebra | `12-exterior-algebra` | 26 |
| V Analysis and computation | C13 | Matrix analysis | `13-matrix-analysis` | 30 |
| | C14 | Numerical linear algebra and the road ahead | `14-numerical` | 20 |
| | | Chapters | | 372 |
| Front and back | | Title, contents, introduction, reading paths | | 12 |
| | | How to read Lean, second part (modules, `AEval'`, inner product spaces) | | 4 |
| | | Solutions and hints | | 34 |
| | | Formal statements appendix | | 12 |
| | | Notation, bibliography, index | | 16 |
| | | Volume | | 450 |

### 5.5 The path to the canonical forms

The brief offers two paths: the structure theorem for finitely generated modules over a principal ideal domain, or a direct path. A2 takes both, in this order, for these reasons.

1. **The direct path first (C6).** Generalized eigenspaces and chains of a nilpotent operator give the Jordan form with nothing beyond C4 and C5, and every step has a picture (the kernel chain, the dot diagram). The reader who stops after C6 has the Jordan form, its uniqueness through ranks, and its uses for e^(tA) and stability. This is the path of Axler and of most first courses, and it serves the readers who go to analysis and computation.
2. **Then the module over F[x] (C7).** The rational canonical form works over any field, and the similarity test by the Smith form of xI - A is the only complete algorithm for similarity over Q. A2 proves the Smith form over F[x] by elementary operations and Euclid's algorithm in F[x] (taught in C5), with no ring theory beyond F[x]: this keeps A4 Rings out of the prerequisites. The chapter then re-derives the Jordan form from the elementary divisors, so the reader sees the two paths meet.
3. **The general theory goes to A4.** Modules over a principal ideal domain in general, and the canonical forms as a corollary, are chapters of A4 (roadmap/A-algebra.md). A2.C7 is written so that A4 can cite it as the first example.
4. **The Lean side follows the module path for the rational form.** Mathlib has the structure theorem over a principal ideal domain (`Module.equiv_directSum_of_isTorsion`) and the module of an operator (`Module.AEval'`), so the rational form comes from Mathlib's theorem; the Jordan form has no Mathlib statement and is proven by the direct path, as in the text. The two proofs check each other: math3-lean proves that the Jordan form of C6 agrees with the elementary divisors of C7.

### 5.6 The chapters of A2

**A2.C1 Vector spaces over a field.** Folder `01-vector-spaces`, 24 pages. Lean module `Math3/A2/Ch01VectorSpaces.lean`.

- 1.1 Fields (`fields`): the axioms, Q, R, C, the fields F_p, fields of rational functions, and the characteristic.
- 1.2 Vector spaces over a field (`vector-spaces`): the axioms of A1.C4 over F; F^n, F[x], functions F^X, and a field as a vector space over a smaller field.
- 1.3 Families, independence and bases (`bases`): families indexed by any set, finite support, the basis of F[x].
- 1.4 Every space has a basis (`zorn`): Zorn's lemma (stated), existence of bases and extension of independent sets.
- 1.5 Dimension (`dimension`): all bases of a space have the same cardinality; R over Q has uncountable dimension.
- 1.6 The space of linear maps (`hom`): Hom(V, W), maps given freely on a basis, dim Hom(V, W) = dim V dim W.
- 1.7 Change of field (`change-of-field`): C^n as R^(2n), and the tower law for finite extensions.
- Definitions: `def:field` (full form; A1.C4 gave the short one), `def:characteristic`, `def:family-independent`, `def:basis-family`, `def:dimension-cardinal`, `def:hom-space`, `def:restriction-of-scalars`.
- Theorems: `thm:basis-exists-general` (every vector space has a basis, and every independent set extends to one); `thm:dimension-invariant` (any two bases have the same cardinality); `thm:free-on-basis` (a linear map is the same as a function on a basis); `thm:dim-hom`; `thm:tower` (dim_F V = [K : F] dim_K V).
- Algorithms: `alg:field-arith` and `alg:rref-field` (row reduction over any field given as a Go interface, run over F_p and over Q) in `examples/A2/field/field.go` and `examples/A2/field/rref.go`.
- Figures: `a2-vector-spaces-opening` (the plane over F_3 as a 3 by 3 grid of points with its four lines through the origin); `a2-finite-plane-lines` (all lines of the plane over F_3, parallel classes coloured); `a2-polynomial-basis` (the monomials as an infinite basis, finite support shown as a bar chart); `a2-zorn-chain` (a chain of independent sets with its union as an upper bound); `a2-c-over-r` (C as R^2 with basis 1, i); `a2-tower` (the tower Q ⊂ Q(√2) ⊂ Q(√2, √3) with dimensions 2 and 2); `a2-hom-grid` (Hom(F^3, F^2) as the grid of 2 by 3 matrices with the basis E_ij); `a2-q-span` (the Q-span of 1 and √2 dense on the real line); `a2-subspace-count` (the subspaces of the plane over F_2 and over F_3).
- Exercises: ★ arithmetic in F_5 and F_7, systems over F_5; ★★ bases of field extensions, dim Hom, count the 2-dimensional subspaces of F_2^4; ★★★ the number of k-dimensional subspaces of F_q^n (Gaussian binomial coefficients) (Lean for n ≤ 3 by `decide`), R is infinite-dimensional over Q (Lean), a finite field has p^n elements; ★★★★ a Hamel basis and discontinuous solutions of f(x + y) = f(x) + f(y) (source: hamel1905), and Dehn's invariant: a cube and a regular tetrahedron of the same volume are not equidecomposable (source: aigner2018, chapter on Hilbert's third problem).
- Sources: `halmos1958`, `roman2008` (Chapters 1 and 2), `lang2002` (Chapter III), `hamel1905`.
- Lean: `Module K V` over a `Field K` is the book's vector space; `ZMod p` with `Fact p.Prime` for F_p. Ties: `thm:basis-exists-general` to `Module.Basis.ofVectorSpace` and `Module.Basis.extend`; `thm:dimension-invariant` to `Module.rank` with `mk_eq_mk_of_basis` (root namespace); `thm:free-on-basis` to `Module.Basis.constr`; `thm:dim-hom` to `Module.finrank_linearMap`; `thm:tower` to `Module.finrank_mul_finrank`.

**A2.C2 Quotients.** Folder `02-quotients`, 22 pages. Lean module `Math3/A2/Ch02Quotients.lean`.

- 2.1 Cosets (`cosets`): v + W, affine subspaces, the solution sets of A1.C2 again.
- 2.2 The quotient space (`quotient-space`): V/W, the operations, why they are well defined.
- 2.3 The first isomorphism theorem (`first-isomorphism`): V/ker T ≅ range T, and rank-nullity as a corollary.
- 2.4 The second and third isomorphism theorems (`more-isomorphisms`): (U + W)/W ≅ U/(U ∩ W) and (V/U)/(W/U) ≅ V/W.
- 2.5 Codimension (`codimension`): dim V/W = dim V - dim W, and codimension in infinite dimension.
- 2.6 Exact sequences (`exact-sequences`): short exact sequences, every one splits over a field, the alternating sum of dimensions.
- Definitions: `def:coset`, `def:quotient-space`, `def:quotient-map`, `def:codimension`, `def:exact-sequence`.
- Theorems: `thm:quotient-universal` (a map that is zero on W factors through V/W in exactly one way); `thm:first-isomorphism`; `thm:second-isomorphism`; `thm:third-isomorphism`; `thm:quotient-dimension`. `cor:alternating-sum` (in an exact sequence of finite-dimensional spaces the alternating sum of dimensions is 0).
- Algorithms: `alg:coset-normal-form` (a normal form for v + W by reduction against an echelon basis of W) in `examples/A2/quotient/normal.go`.
- Figures: `a2-quotients-opening` (R^2 cut into parallel lines, each line one point of R^2/W, the quotient drawn as a transversal line); `a2-cosets-planes` (parallel planes in R^3 as cosets of a plane); `a2-coset-sum` (adding two cosets through representatives); `a2-first-isomorphism` (the fibres of T collapsing to the points of its range); `a2-second-isomorphism` (the lattice diagram of U, W, U + W, U ∩ W); `a2-third-isomorphism`; `a2-exact-bars` (dimensions in a short exact sequence as bars); `a2-normal-form` (representatives in normal form picked out on the cosets).
- Exercises: ★ cosets and quotients of R^3 by lines and planes; ★★ F[x] modulo the multiples of a polynomial p as a space of dimension deg p, quotient maps of given maps; ★★★ prove `thm:quotient-universal` (Lean), prove `cor:alternating-sum` (Lean), continuous functions modulo those that vanish at 0 form a one-dimensional space; ★★★★ dim V = dim W + dim V/W as cardinals (source: roman2008, Chapter 3), and sequences modulo sequences with finite support (source: roman2008).
- Sources: `roman2008` (Chapter 3), `axler2024` (Section 3E), `lang2002` (Chapter III), `halmos1958`.
- Lean: `V ⧸ W` of Mathlib is the book's quotient. Ties: `thm:quotient-universal` to `Submodule.liftQ` and `Submodule.mkQ`; `thm:first-isomorphism` to `LinearMap.quotKerEquivRange`; `thm:second-isomorphism` to `LinearMap.quotientInfEquivSupQuotient`; `thm:third-isomorphism` to `Submodule.quotientQuotientEquivQuotient`; `thm:quotient-dimension` to `Submodule.finrank_quotient_add_finrank`; `cor:alternating-sum` **(new, short)**, with exactness as `Function.Exact`.

**A2.C3 Duality.** Folder `03-duality`, 26 pages. Lean module `Math3/A2/Ch03Duality.lean`.

- 3.1 Linear functionals (`functionals`): the dual space, and examples: coordinates, evaluation at a point, integrals, the trace.
- 3.2 The dual basis (`dual-basis`): the dual basis, and dim V* = dim V in finite dimension.
- 3.3 The double dual (`double-dual`): the natural map V → V**, an isomorphism in finite dimension that needs no basis, and its failure in infinite dimension.
- 3.4 Annihilators (`annihilators`): W^0, dim W + dim W^0 = dim V, and the order-reversing match of subspaces.
- 3.5 The dual map (`dual-map`): T* : W* → V*, its matrix is the transpose, and its kernel and range.
- 3.6 Rank again (`rank-again`): row rank equals column rank, without coordinates.
- 3.7 Hyperplanes and interpolation (`hyperplanes`): kernels of functionals, and Lagrange interpolation as a dual basis to evaluations.
- Definitions: `def:dual-space`, `def:linear-functional`, `def:dual-basis`, `def:double-dual-map`, `def:annihilator`, `def:dual-map`.
- Theorems: `thm:dual-basis` (the dual basis exists and dim V* = dim V for finite dimension); `thm:double-dual` (the natural map is an isomorphism in finite dimension); `thm:annihilator-dimension`; `thm:dual-map-matrix` (in dual bases the matrix of T* is the transpose); `thm:dual-map-rank` (ker T* = (range T)^0 and rank T* = rank T).
- Algorithms: `alg:dual-basis` (rows of the inverse of the basis matrix) in `examples/A2/dual/dual.go`; `alg:lagrange` in `examples/A2/dual/lagrange.go`.
- Figures: `a2-duality-opening` (a functional on R^2 as its stack of level lines, and its value on a vector as the number of lines crossed); `a2-dual-basis` (a skew basis and the level lines of its dual basis); `a2-functional-sum` (the sum of two functionals as stacks); `a2-annihilator` (a line in R^3 and the plane of functionals that vanish on it); `a2-dual-map-diagram`; `a2-lagrange-basis` (the Lagrange polynomials for four nodes, each 1 at one node and 0 at the others); `a2-double-dual-diagram`; `a2-hyperplanes-meet` (solution set of two equations as the meet of two kernels); `a2-infinite-dual` (finite sequences and their dual, all sequences, drawn as bars).
- Exercises: ★ dual bases in R^2 and R^3; ★★ annihilators, the trace as the only functional with f(AB) = f(BA) up to a factor, dual maps of maps on polynomials; ★★★ prove `thm:annihilator-dimension` (Lean), every functional on n by n matrices is X ↦ tr(AX) (Lean), Simpson's rule as a combination of evaluations exact on cubics; ★★★★ the Erdős-Kaplansky theorem: for infinite-dimensional V, dim V* > dim V (source: roman2008), and the trace form of a finite separable extension is nondegenerate (source: lang2002, Chapter VI).
- Sources: `halmos1958`, `axler2024` (Section 3F), `roman2008` (Chapter 3), `lang2002`.
- Lean: `Module.Dual K V`. Ties: `thm:dual-basis` to `Module.Basis.dualBasis`; `thm:double-dual` to `Module.evalEquiv` and `Module.Dual.eval`; `thm:annihilator-dimension` to `Subspace.finrank_add_finrank_dualAnnihilator_eq` with `Submodule.dualAnnihilator` and `Submodule.dualCoannihilator`; `thm:dual-map-matrix` to `LinearMap.toMatrix_transpose` (in `LinearAlgebra/Matrix/Dual.lean`) and `LinearMap.dualMap`; `thm:dual-map-rank` to `LinearMap.finrank_range_dualMap_eq_finrank_range` and `Module.Dual.transpose`.

**A2.C4 Direct sums and invariant subspaces.** Folder `04-invariant-subspaces`, 26 pages. Lean module `Math3/A2/Ch04InvariantSubspaces.lean`.

- 4.1 Direct sums (`direct-sums`): internal and external sums of many subspaces, independence of subspaces.
- 4.2 Complements and projections (`projections`): every subspace has a complement; projections and their match with decompositions.
- 4.3 Invariant subspaces (`invariant-subspaces`): kernels, ranges, eigenspaces and cyclic spans as invariant subspaces; restriction.
- 4.4 Block triangular matrices (`block-triangular`): an invariant subspace gives a block triangular matrix, a decomposition gives a block diagonal one; the quotient operator.
- 4.5 Triangularization (`triangularization`): over an algebraically closed field every operator has an invariant flag and an upper triangular matrix.
- 4.6 Commuting operators (`commuting`): commuting operators keep each other's eigenspaces; simultaneous triangularization.
- Definitions: `def:internal-direct-sum`, `def:external-direct-sum`, `def:complement`, `def:projection`, `def:invariant-subspace`, `def:restriction`, `def:quotient-operator`, `def:flag`.
- Theorems: `thm:direct-sum-many` (a sum of subspaces is direct exactly when each vector has one decomposition, exactly when, in finite dimension, the dimensions add up); `thm:complement-exists`; `thm:projection-correspondence` (projections match pairs of complementary subspaces); `thm:invariant-block` (W is invariant exactly when the matrix in a basis that extends a basis of W is block upper triangular, with the quotient operator in the lower block); `thm:triangularization`.
- Algorithms: `alg:oblique-projection` in `examples/A2/proj/proj.go`; `alg:triangularize` (deflation by eigenvectors in complex128) in `examples/A2/proj/flag.go`.
- Figures: `a2-invariant-opening` (a plane in R^3 mapped into itself, and a vector outside the plane leaving it); `a2-direct-sum-lines` (R^2 as the sum of two lines at an angle, with one decomposition of a vector); `a2-many-complements` (one line and several complements); `a2-oblique-projection` (projection onto a line along another line); `a2-projection-pair` (P and I - P); `a2-block-triangular` (matrix shape beside the invariant subspace); `a2-flag` (a flag 0 ⊂ line ⊂ plane ⊂ R^3); `a2-triangular-shape`; `a2-commuting-eigenspaces` (an eigenspace of A carried into itself by B).
- Exercises: ★ test whether sums are direct, projection matrices along given subspaces; ★★ invariant subspaces of rotations, of d/dx on polynomials, of shifts; ★★★ prove `thm:projection-correspondence` (Lean), every operator on a real space has an invariant subspace of dimension 1 or 2, the restriction of a diagonalizable operator to an invariant subspace is diagonalizable; ★★★★ a commuting family of operators on a complex space has a common eigenvector (source: axler2024, Section 5E), and the invariant subspaces of a nilpotent operator with one Jordan block form a chain (source: roman2008).
- Sources: `axler2024` (Chapter 5), `hoffmankunze1971` (Chapter 6), `roman2008`, `halmos1958`.
- Lean: own `Math3.A2.IsInvariant T W : Prop := ∀ v ∈ W, T v ∈ W`, proven equivalent to `W ∈ Module.End.invtSubmodule T` (D7). Ties: `thm:direct-sum-many` to `DirectSum.IsInternal` and `iSupIndep`; `thm:complement-exists` to `Submodule.exists_isCompl`; `thm:projection-correspondence` to `LinearMap.IsProj`, `Submodule.linearProjOfIsCompl` and `Submodule.prodEquivOfIsCompl`; `thm:invariant-block` to `Matrix.BlockTriangular` with `Matrix.BlockTriangular.det` for the determinant **(the statement in the book's form is new, short)**; `thm:triangularization` **(new; the first step is `Module.End.exists_eigenvalue`)**.

**A2.C5 Polynomials of operators.** Folder `05-polynomials-of-operators`, 28 pages. Lean module `Math3/A2/Ch05PolynomialsOfOperators.lean`.

- 5.1 Polynomials over a field (`polynomials`): division with remainder, Euclid's algorithm, the gcd and Bézout's identity, irreducible polynomials and unique factorization in F[x], all proved here.
- 5.2 Evaluating at an operator (`evaluation`): p(T), p ↦ p(T) as a ring map, polynomials in T commute.
- 5.3 The minimal polynomial (`minimal-polynomial`): it exists by a dimension count, divides every polynomial that kills T, and its roots are the eigenvalues.
- 5.4 The Cayley-Hamilton theorem (`cayley-hamilton`): χ_T(T) = 0, by the adjugate of xI - A over F[x].
- 5.5 Primary decomposition (`primary-decomposition`): coprime factors split the space into invariant subspaces.
- 5.6 Diagonalizability (`diagonalizability`): T is diagonalizable exactly when its minimal polynomial splits with distinct roots.
- 5.7 Semisimple plus nilpotent (`jordan-chevalley`): T = S + N with S semisimple, N nilpotent, SN = NS, both polynomials in T.
- Definitions: `def:polynomial-ring`, `def:gcd-polynomials`, `def:irreducible-polynomial`, `def:minimal-polynomial`, `def:nilpotent`, `def:semisimple`.
- Theorems: `thm:minimal-polynomial` (exists, is unique, divides every annihilating polynomial, and has the eigenvalues as its roots); `thm:cayley-hamilton`; `thm:primary-decomposition` (if p = qr with q, r coprime and p(T) = 0, then V = ker q(T) ⊕ ker r(T), both invariant); `thm:diagonalizable-minpoly`; `thm:jordan-chevalley`. `prop:division`, `prop:bezout`, `prop:unique-factorization`.
- Algorithms: `alg:poly-divmod` and `alg:poly-gcd` (over `math/big.Rat`) in `examples/A2/poly/poly.go` regions `divmod` and `gcd`; `alg:minpoly-krylov` (the first dependence among v, Tv, T^2 v, ...) in `examples/A2/minpoly/minpoly.go`; `alg:primary-projections` (projections from Bézout) in `examples/A2/minpoly/primary.go`.
- Figures: `a2-polynomials-opening` (I, A, A^2, A^3 of a 2 by 2 matrix as points in the space of matrices, the third a combination of the first two); `a2-euclid-steps` (degrees falling through Euclid's algorithm); `a2-krylov-sequence` (v, Tv, T^2 v until they become dependent); `a2-divisor-lattice` (the divisors of the characteristic polynomial with the minimal polynomial marked); `a2-cayley-hamilton` (A^2 - (tr A)A + (det A)I = 0 drawn on a 2 by 2 example); `a2-primary-decomposition` (R^4 split into two invariant planes); `a2-roots-distinct` (minimal polynomials with distinct and with repeated roots); `a2-semisimple-nilpotent` (a stretch plus a shear as S + N); `a2-functional-calculus` (p(T) acting on each eigenvector by p(λ)).
- Exercises: ★ minimal polynomials of small matrices, polynomial division; ★★ minimal polynomials of projections, nilpotents and companion matrices, inverses and powers by Cayley-Hamilton; ★★★ T is invertible exactly when the constant term of its minimal polynomial is nonzero (Lean), prove `thm:primary-decomposition` (Lean), the minimal polynomial of a block diagonal matrix is the lcm of those of the blocks; ★★★★ Cayley-Hamilton over any commutative ring by the adjugate (source: lang2002, Chapter XIV), and the number of nilpotent n by n matrices over F_q is q^(n^2 - n) (source: fine1958).
- Sources: `frobenius1878` (the first general proof of Cayley-Hamilton), `hoffmankunze1971` (Chapters 4, 6 and 7), `axler2024` (Chapters 5 and 8), `lang2002`, `roman2008`.
- Lean: own `Math3.A2.minPoly T`, the monic polynomial of least degree with p(T) = 0, proven equal to `minpoly K T` (D7: the book's definition by least degree, Mathlib's as a generator). Ties: `thm:minimal-polynomial` to `minpoly.aeval`, `minpoly.dvd` and `Module.End.hasEigenvalue_iff_isRoot`; `thm:cayley-hamilton` to `Matrix.aeval_self_charpoly` and `LinearMap.aeval_self_charpoly`, with `Matrix.minpoly_dvd_charpoly`; `thm:primary-decomposition` to `Polynomial.sup_ker_aeval_eq_ker_aeval_mul_of_coprime`; `thm:diagonalizable-minpoly` to `Module.End.isSemisimple_of_squarefree_aeval_eq_zero` and the A1 definition `Math3.A1.IsDiagonalizable` **(the equivalence with the book's form is new)**; `thm:jordan-chevalley` to `Module.End.exists_isNilpotent_isSemisimple`; `prop:division` to the `EuclideanDomain` instance of `Polynomial K` and `Polynomial.modByMonic`; `prop:bezout` to `EuclideanDomain.gcd_eq_gcd_ab`; `prop:unique-factorization` to the `UniqueFactorizationMonoid` instance of `Polynomial K`; p(T) is `Polynomial.aeval T p`.

**A2.C6 The Jordan form.** Folder `06-jordan-form`, 30 pages. Lean module `Math3/A2/Ch06JordanForm.lean`.

- 6.1 Generalized eigenvectors (`generalized-eigenvectors`): the kernels of (T - λ)^k grow and stop; the generalized eigenspace.
- 6.2 The generalized eigenspace decomposition (`generalized-decomposition`): over an algebraically closed field V is the direct sum of the generalized eigenspaces, each of dimension the algebraic multiplicity.
- 6.3 Nilpotent operators (`nilpotent`): chains v, Nv, N^2 v, ..., the dot diagram from the ranks of N^k, and a basis of chains.
- 6.4 Existence (`jordan-form`): chains give Jordan blocks; the blocks of all eigenvalues give the Jordan form.
- 6.5 Uniqueness (`uniqueness`): the number of blocks of size at least k for λ is rank(A - λ)^(k-1) - rank(A - λ)^k; similarity by Jordan forms.
- 6.6 Computing and its limits (`computing`): exact computation over Q with known eigenvalues; a perturbation of size ε moves the eigenvalues of a block of size n by about ε^(1/n).
- 6.7 Functions of a matrix (`functions`): powers and e^(tJ) of a Jordan block, all solutions of x' = Ax, stability in general (closing A1.C9), and the real Jordan form.
- Definitions: `def:generalized-eigenvector`, `def:generalized-eigenspace`, `def:jordan-block`, `def:jordan-form`, `def:dot-diagram`, `def:real-jordan-form`.
- Theorems: `thm:generalized-decomposition`; `thm:nilpotent-structure` (a nilpotent operator has a basis of chains, whose lengths the ranks of N^k fix); `thm:jordan-existence`; `thm:jordan-uniqueness`; `thm:jordan-similarity` (over an algebraically closed field two matrices are similar exactly when they have the same Jordan form up to the order of blocks). `cor:stability` (all solutions of x' = Ax tend to 0 exactly when every eigenvalue has negative real part); `prop:det-exp` (det e^A = e^(tr A)).
- Algorithms: `alg:jordan-structure` (the block sizes from the rank sequence, exact over Q) in `examples/A2/jordan/jordan.go` regions `ranks` and `chains`; `alg:exp-jordan` in `examples/A2/jordan/expblock.go`; a test perturbs a block of size 10 by 10^-10 and checks the eigenvalues lie near the circle of radius 0.1.
- Figures: `a2-jordan-opening` (dot diagrams of the nilpotent parts beside the block matrix they give); `a2-kernel-chain` (dim ker (T - λ)^k against k, rising and then flat); `a2-generalized-spaces` (R^3 split into a generalized eigenplane and an eigenline); `a2-chain-basis` (v → Nv → N^2 v → 0); `a2-dot-diagram` (dots in columns, ranks read from rows); `a2-jordan-matrix` (the block shape); `a2-jordan-unstable` (eigenvalues of a perturbed block of size 10 on a circle); `a2-degenerate-node` (the phase portrait of a 2 by 2 Jordan block); `a2-exp-jordan` (the entries t^k e^(λt)/k! as graphs); `a2-real-jordan` (rotation-scaling blocks as planes turning).
- Exercises: ★ Jordan forms of 2 by 2 and 3 by 3 matrices; ★★ Jordan forms from rank data, e^(tJ), decide similarity of pairs; ★★★ the similarity classes of nilpotent n by n matrices match the partitions of n (Lean), A^k → 0 exactly when every eigenvalue has |λ| < 1, prove `prop:det-exp` from the Jordan form (Lean); ★★★★ which nilpotent matrices have a square root (source: hornjohnson1991, Section 6.4), and the dispute of 1874 between Jordan and Kronecker on the canonical form (source: brechenmacher2007 **(verify)**).
- Sources: `jordan1870`, `weierstrass1868`, `axler2024` (Chapter 8), `gantmacher1959` (Chapters VI and VII), `hornjohnson2013` (Chapter 3).
- Lean: Mathlib v4.36.0 has no Jordan form. Own `Math3.A2.jordanBlock (λ : K) (k : ℕ)`, `Math3.A2.IsJordanForm`, `Math3.A2.exists_jordan_form` and `Math3.A2.jordan_form_unique` (all **new**; the largest proof of the pilot, section 6.3). Ties: `thm:generalized-decomposition` to `Module.End.iSup_maxGenEigenspace_eq_top`, `Module.End.genEigenspace` and `Module.End.mem_maxGenEigenspace`, with the independence of the generalized eigenspaces by `Module.End.independent_maxGenEigenspace`; `thm:nilpotent-structure` **(new)**, on top of `Module.End.isNilpotent_restrict_maxGenEigenspace_sub_algebraMap` and `IsNilpotent.charpoly_eq_X_pow_finrank`; `thm:jordan-existence`, `thm:jordan-uniqueness` and `thm:jordan-similarity` **(new)**; `cor:stability` **(new)**; `prop:det-exp` **(new; a TODO in Mathlib's `MatrixExponential.lean`, and a candidate for an upstream pull request)**.

**A2.C7 Modules over F[x] and the rational canonical form.** Folder `07-rational-form`, 30 pages. Lean module `Math3/A2/Ch07RationalForm.lean`.

- 7.1 The module of an operator (`module-of-an-operator`): V as an F[x]-module with x acting as T; submodules are invariant subspaces, isomorphisms are similarities.
- 7.2 Cyclic subspaces (`cyclic-subspaces`): the cyclic subspace of v, its Krylov basis, and the companion matrix.
- 7.3 Matrices over F[x] (`polynomial-matrices`): row and column operations over F[x], and the Smith form by Euclid's algorithm.
- 7.4 Invariant factors (`invariant-factors`): the Smith form of xI - A gives the invariant factors; A and B are similar exactly when xI - A and xI - B have the same Smith form.
- 7.5 The rational canonical form (`rational-form`): V as a direct sum of cyclic subspaces whose minimal polynomials divide each other; existence and uniqueness over any field.
- 7.6 Elementary divisors (`elementary-divisors`): split the invariant factors into powers of irreducibles; over an algebraically closed field each (x - λ)^k is a Jordan block, and C6 is recovered.
- 7.7 Similarity and the field (`field-independence`): matrices over F that are similar over a larger field are similar over F.
- Definitions: `def:module-of-operator`, `def:cyclic-subspace`, `def:companion-matrix`, `def:polynomial-matrix`, `def:smith-form`, `def:invariant-factors`, `def:rational-canonical-form`, `def:elementary-divisors`.
- Theorems: `thm:cyclic-companion` (on a cyclic subspace with minimal polynomial p the matrix in the Krylov basis is the companion matrix of p, and its characteristic polynomial is p); `thm:smith-form` (every matrix over F[x] is equivalent to a diagonal matrix with d_1 | d_2 | ..., and the d_i are unique up to units, by the gcds of minors); `thm:similarity-invariant-factors`; `thm:rational-form`; `thm:similarity-field-independent`.
- Algorithms: `alg:smith-polynomial` in `examples/A2/smith/smith.go` regions `euclid` and `diagonalize`; `alg:rational-form` in `examples/A2/smith/rational.go`; `alg:similarity-test` in `examples/A2/smith/similar.go`, all over Q with the polynomial package of C5.
- Figures: `a2-rational-opening` (a block companion matrix with the chain of its invariant factors written over the blocks); `a2-cyclic-krylov` (the cyclic subspace of v drawn with its Krylov basis); `a2-companion-matrix` (shape with ones under the diagonal and the coefficients in the last column); `a2-smith-steps` (the degrees of the entries falling through the elimination); `a2-smith-diagonal`; `a2-divisibility-ladder` (d_1 | d_2 | d_3); `a2-elementary-divisors-grid` (invariant factors split into prime powers in a table); `a2-two-paths` (the direct path of C6 and the module path of C7 meeting at the Jordan form); `a2-module-dictionary` (invariant subspace and submodule, similarity and isomorphism, side by side).
- Exercises: ★ companion matrices, rational forms of 3 by 3 matrices; ★★ Smith forms of 2 by 2 and 3 by 3 polynomial matrices, similarity of pairs over Q; ★★★ prove `thm:cyclic-companion` (Lean), every matrix is similar to its transpose (xI - A^T is the transpose of xI - A), the number of similarity classes of 3 by 3 matrices over F_2; ★★★★ Frobenius's form (source: frobenius1879), and the Smith form of integer matrices and the finite abelian groups it describes (source: smith1861; continued in A3 and A4).
- Sources: `frobenius1879`, `smith1861`, `hoffmankunze1971` (Chapter 7), `gantmacher1959` (Chapter VI), `dummitfoote2004` (Chapter 12), `lang2002` (Chapter XIV).
- Lean: own `Math3.A2.companion (p : K[X])` with `Math3.A2.charpoly_companion` **(new)**; the module of T is `Module.AEval' T` (and `Module.AEval`). Ties: `thm:cyclic-companion` **(new)**; `thm:smith-form` **(new in the matrix form of the book; Mathlib's `Submodule.smithNormalForm` and `Module.Basis.SmithNormalForm` state it for a submodule of a free module over a principal ideal domain, and the book's form is derived from them)**; `thm:similarity-invariant-factors` **(new)**; `thm:rational-form` from `Module.equiv_directSum_of_isTorsion` applied to `Module.AEval' T` **(the statement with companion blocks is new)**; `thm:similarity-field-independent` **(new)**. The check that the Jordan form of C6 and the elementary divisors of C7 agree is a theorem of the module, `Math3.A2.jordan_eq_elementaryDivisors`.

**A2.C8 Complex inner product spaces.** Folder `08-complex-inner-products`, 26 pages. Lean module `Math3/A2/Ch08ComplexInnerProducts.lean`.

- 8.1 Hermitian inner products (`hermitian-inner-products`): conjugate symmetry, linearity in the second slot (the convention of Mathlib and of physics; the text names the other convention), C^n.
- 8.2 Norms and orthonormal bases (`orthonormal-bases`): Cauchy-Schwarz, the polarization identity and Gram-Schmidt over C.
- 8.3 The Riesz representation (`riesz`): every functional is ⟨u, ·⟩, and V ≅ V* is conjugate-linear.
- 8.4 The adjoint (`adjoint`): T*, its matrix is the conjugate transpose in an orthonormal basis, ker T* = (range T)^⊥.
- 8.5 Unitary operators (`unitary`): U*U = I, inner products kept, the unitary group, eigenvalues on the unit circle.
- 8.6 Self-adjoint operators (`self-adjoint`): Hermitian matrices, real eigenvalues, T = A + iB with A and B self-adjoint.
- 8.7 Function spaces and Fourier sums (`fourier`): the inner product on continuous functions on [0, 2π], the exponentials e^(ikx) as an orthonormal family, Bessel's inequality, and the discrete Fourier transform as a unitary matrix.
- Definitions: `def:hermitian-inner-product`, `def:complex-inner-product-space`, `def:adjoint`, `def:unitary`, `def:self-adjoint`, `def:conjugate-transpose`, `def:riesz-map`.
- Theorems: `thm:cauchy-schwarz-complex`; `thm:riesz-representation`; `thm:adjoint-exists` (each operator has one adjoint, with the conjugate transpose as its matrix in an orthonormal basis); `thm:unitary-equivalent` (U*U = I, U keeps norms, the columns are orthonormal: all equivalent); `thm:self-adjoint-real-eigenvalues`. `prop:polarization`; `prop:bessel`; `prop:dft-unitary`.
- Algorithms: `alg:complex-gram-schmidt` in `examples/A2/cqr/cqr.go` (complex128); `alg:dft` in `examples/A2/fourier/dft.go`, with a test of U*U = I.
- Figures: `a2-complex-inner-opening` (the eight columns of the DFT matrix of order 8 as arrows turning at eight speeds); `a2-c2-vector` (a vector of C^2 as two arrows in two complex planes); `a2-riesz` (the kernel of a functional and the vector that represents it at a right angle to it); `a2-adjoint-diagram`; `a2-unitary-spectrum` (eigenvalues of a random unitary matrix on the unit circle); `a2-hermitian-spectrum` (eigenvalues of a random Hermitian matrix on the real line); `a2-fourier-sums` (partial Fourier sums of a sawtooth); `a2-bessel-bars` (squared coefficients adding up towards the squared norm); `a2-cartesian-decomposition` (T = A + iB on a 2 by 2 example).
- Exercises: ★ inner products in C^2, conjugate transposes, unitarity checks; ★★ adjoints of maps on polynomials with an integral inner product, Hermitian and skew parts, the DFT matrix of order 4; ★★★ prove `prop:polarization` (Lean), prove ker T* = (range T)^⊥ (Lean), Gram matrices are positive semidefinite; ★★★★ the numerical range is convex (source: toeplitz1918, hausdorff1919), and the fast Fourier transform as a product of sparse matrices (source: cooley1965) (Compute).
- Sources: `axler2024` (Chapters 6 and 7), `halmos1958` (Chapter III), `roman2008` (Chapter 9), `cooley1965`.
- Lean: `InnerProductSpace ℂ E` over `RCLike`; the book's convention is Mathlib's. Ties: `thm:cauchy-schwarz-complex` to `norm_inner_le_norm`; `thm:riesz-representation` to `InnerProductSpace.toDual` (in `Analysis/InnerProductSpace/Dual.lean`); `thm:adjoint-exists` to `LinearMap.adjoint`, `LinearMap.adjoint_inner_left` and `LinearMap.toMatrix_adjoint`; `thm:unitary-equivalent` to `Matrix.unitaryGroup` and `Matrix.mem_unitaryGroup_iff`; `thm:self-adjoint-real-eigenvalues` to `LinearMap.isSymmetric_iff_isSelfAdjoint` and `Matrix.IsHermitian.eigenvalues_mem_spectrum_real`; `prop:polarization` to `inner_eq_sum_norm_sq_div_four`; `prop:bessel` to `Orthonormal.sum_inner_products_le`; `prop:dft-unitary` **(new)**.

**A2.C9 Normal operators and the spectral theorem.** Folder `09-spectral-theorem`, 30 pages. Lean module `Math3/A2/Ch09SpectralTheorem.lean`.

- 9.1 Schur's theorem (`schur`): every complex square matrix is unitarily similar to an upper triangular one.
- 9.2 Normal operators (`normal-operators`): T*T = TT*, examples, ‖Tv‖ = ‖T*v‖, and shared eigenvectors of T and T*.
- 9.3 The complex spectral theorem (`complex-spectral`): T is normal exactly when it has an orthonormal basis of eigenvectors.
- 9.4 Real normal operators (`real-normal`): the real spectral theorem again in operator form, and normal real matrices as blocks of rotation-scalings.
- 9.5 Commuting families (`commuting-families`): commuting normal operators have one orthonormal eigenbasis.
- 9.6 Positive operators (`positive-operators`): positive operators and their unique positive square roots.
- 9.7 The polar decomposition and the SVD (`polar-svd`): T = U|T|, and the SVD of an operator between inner product spaces, with the A1 SVD as its matrix case.
- Definitions: `def:normal-operator`, `def:schur-form`, `def:positive-operator`, `def:operator-square-root`, `def:polar-decomposition`, `def:operator-singular-values`.
- Theorems: `thm:schur`; `thm:complex-spectral`; `thm:commuting-spectral`; `thm:positive-square-root`; `thm:polar-decomposition`. `cor:real-normal-form` (a real normal matrix is orthogonally similar to a block diagonal matrix of 1 by 1 blocks and 2 by 2 rotation-scaling blocks).
- Algorithms: `alg:normal-diagonalize` (by the commuting Hermitian parts) in `examples/A2/normal/normal.go`; `alg:polar-newton` (X ← (X + X^(-*))/2, after higham1986) in `examples/A2/polar/polar.go`.
- Figures: `a2-spectral-opening` (the eigenvalues of a normal matrix in the complex plane with an orthonormal eigenbasis, beside a non-normal matrix with the same eigenvalues and skewed eigenvectors); `a2-schur-shape`; `a2-transient-growth` (‖A^k‖ against k for a normal and a non-normal matrix with the same eigenvalues); `a2-rotation-blocks` (a real normal map as planes that turn and scale); `a2-commuting-basis`; `a2-positive-sqrt` (the ellipse of a positive matrix and of its square root); `a2-polar` (a shape stretched by |T| and then turned by U); `a2-polar-newton` (error of the Newton iteration against the step, measured); `a2-unitary-diagonalization`.
- Exercises: ★ test normality, unitarily diagonalize 2 by 2 normal matrices; ★★ Schur forms, square roots and polar decompositions of 2 by 2 matrices; ★★★ prove `thm:schur` (Lean), a normal triangular matrix is diagonal (Lean), a normal matrix with real eigenvalues is Hermitian; ★★★★ Fuglede's theorem in finite dimension (source: fuglede1950), and transient growth and pseudospectra (source: trefethen2005) (Compute).
- Sources: `schur1909`, `axler2024` (Chapter 7), `hornjohnson2013` (Chapter 2), `higham1986`, `trefethen2005`.
- Lean: Mathlib v4.36.0 has the spectral theorem for self-adjoint operators (`LinearMap.IsSymmetric.eigenvectorBasis`, `LinearMap.IsSymmetric.diagonalization`) and lemmas on `IsStarNormal` (`IsStarNormal.ker_adjoint_eq_ker`, `IsStarNormal.orthogonal_range`), but no spectral theorem for normal operators and no Schur form. Ties: `thm:schur` **(new)**; `thm:complex-spectral` **(new)**, by the route T = A + iB with A, B self-adjoint and commuting, and `LinearMap.IsSymmetric.directSum_isInternal_of_commute` (in `JointEigenspace.lean`); `thm:commuting-spectral` to `LinearMap.IsSymmetric.directSum_isInternal_of_commute` for the self-adjoint case, the normal case **(new)**; `thm:positive-square-root` to `LinearMap.IsPositive` and the continuous functional calculus `Matrix.IsHermitian.cfc` with `CFC.sqrt`, uniqueness **(new)**; `thm:polar-decomposition` **(new)**; operator singular values to `LinearMap.singularValues`, and the A1 matrix statement `Math3.A1.svd_exists` reused.

**A2.C10 Bilinear and quadratic forms.** Folder `10-forms`, 28 pages. Lean module `Math3/A2/Ch10Forms.lean`.

- 10.1 Bilinear forms (`bilinear-forms`): the matrix of a form, congruence P^T B P, rank and nondegeneracy, the map V → V*.
- 10.2 Orthogonal bases (`orthogonal-bases`): in characteristic not 2 every symmetric form has an orthogonal basis, by symmetric elimination.
- 10.3 Quadratic forms (`quadratic-forms`): Q(v) = B(v, v), polarization, and examples over Q, R, C and F_p.
- 10.4 Sylvester's law of inertia (`inertia`): the numbers of positive, negative and zero coefficients do not depend on the basis; the signature.
- 10.5 Quadrics (`quadrics`): conics and quadric surfaces by rank and signature; the second derivative test as a link to N2.
- 10.6 Alternating forms (`alternating-forms`): symplectic bases, even rank, and the Pfaffian as a remark.
- 10.7 Hermitian forms (`hermitian-forms`): the complex case and its inertia.
- Definitions: `def:bilinear-form`, `def:matrix-of-form`, `def:congruent`, `def:nondegenerate`, `def:quadratic-form-general`, `def:signature`, `def:alternating-form`, `def:symplectic-basis`, `def:hermitian-form`.
- Theorems: `thm:polarization-quadratic` (in characteristic not 2, symmetric bilinear forms and quadratic forms match one to one); `thm:symmetric-orthogonal-basis`; `thm:sylvester-inertia`; `thm:real-classification` (two real quadratic forms are equivalent exactly when they have the same rank and signature); `thm:symplectic-basis`.
- Algorithms: `alg:inertia` (symmetric elimination with pivoting, the signs of the pivots) in `examples/A2/forms/inertia.go`; `alg:symplectic-basis` in `examples/A2/forms/symplectic.go`.
- Figures: `a2-forms-opening` (level sets of quadratic forms on R^2 for signatures (2, 0), (1, 1) and (1, 0)); `a2-congruence` (one form in two bases); `a2-orthogonal-basis` (a basis orthogonal for a form that is not orthonormal in the dot product); `a2-inertia-counts` (diagonal forms from two bases: different numbers, same signs); `a2-quadric-gallery` (ellipsoid, hyperboloids of one and two sheets, cone, two paraboloids); `a2-saddle-hessian`; `a2-light-cone` (the form x^2 + y^2 - t^2 and its cone); `a2-symplectic-pairs` (the area form and a symplectic basis); `a2-signature-table` (the classes of real forms in dimension 3).
- Exercises: ★ matrices of forms, diagonalize by congruence; ★★ signatures, classify conics and quadrics, rank of alternating forms; ★★★ prove `thm:polarization-quadratic` (Lean), alternating forms have even rank (Lean), the form tr(XY) on 2 by 2 real matrices has signature (3, 1); ★★★★ Witt's cancellation theorem (source: witt1937), and quadratic forms over F_q, q odd, are classified by rank and discriminant (source: serre1973, Chapter IV).
- Sources: `sylvester1852`, `witt1937`, `lang2002` (Chapter XV), `roman2008` (Chapter 11), `serre1973`.
- Lean: Ties: `def:bilinear-form` to `LinearMap.BilinForm` and the matrix to `LinearMap.BilinForm.toMatrix`; `def:quadratic-form-general` to `QuadraticMap` and `QuadraticForm`; `thm:polarization-quadratic` to `QuadraticMap.associated` and `QuadraticMap.polarBilin`; `thm:symmetric-orthogonal-basis` to `LinearMap.BilinForm.exists_orthogonal_basis` with `LinearMap.BilinForm.IsSymm`; `thm:sylvester-inertia` to `QuadraticMap.Equivalent.sigPos_eq` and `QuadraticMap.Equivalent.sigNeg_eq` (file `LinearAlgebra/QuadraticForm/Signature.lean`, new in 2026), with `sigPos` and `sigNeg` **(verify: defined outside any namespace at lines 65 and 98 of that file, while its docstring writes `QuadraticForm.sigPos`)**; `thm:real-classification` to `QuadraticForm.equivalent_signType_weighted_sum_squared`, `QuadraticForm.equivalent_one_zero_neg_one_weighted_sum_squared` and `QuadraticForm.sigPos_of_equiv_weightedSumSquares`, with `QuadraticMap.weightedSumSquares` and `QuadraticMap.Equivalent`; `thm:symplectic-basis` **(new)**, with `LinearMap.IsAlt` and `Matrix.symplecticGroup`; nondegeneracy to `LinearMap.BilinForm.Nondegenerate`.

**A2.C11 Tensor products.** Folder `11-tensor-products`, 26 pages. Lean module `Math3/A2/Ch11TensorProducts.lean`.

- 11.1 The problem (`bilinear-problem`): turning bilinear maps into linear ones.
- 11.2 The tensor product (`tensor-product`): the universal property, the construction as a quotient of a free space, uniqueness up to one isomorphism.
- 11.3 Bases and rank (`bases`): the basis e_i ⊗ f_j, dim = mn, pure tensors against sums, the rank of a tensor in V ⊗ W as the rank of a matrix.
- 11.4 Tensor products of maps (`tensor-maps`): S ⊗ T and the Kronecker product, its determinant and trace, the vec identity.
- 11.5 Maps as tensors (`hom-and-dual`): V* ⊗ W ≅ Hom(V, W) in finite dimension, and the trace as a contraction.
- 11.6 Extension of scalars (`extension-of-scalars`): V ⊗ C for a real space V, and the complex eigenvalues of real matrices again.
- 11.7 Tensor rank and matrix multiplication (`tensor-rank`): the tensor of 2 by 2 matrix multiplication, Strassen's decomposition of rank 7, and the exponent ω.
- Definitions: `def:tensor-product`, `def:pure-tensor`, `def:tensor-rank`, `def:kronecker-product`, `def:complexification`, `def:contraction`.
- Theorems: `thm:tensor-universal`; `thm:tensor-basis`; `thm:kronecker-matrix` (the matrix of S ⊗ T in the product basis is the Kronecker product); `thm:hom-tensor`; `thm:tensor-isomorphisms` (V ⊗ W ≅ W ⊗ V and (U ⊗ V) ⊗ W ≅ U ⊗ (V ⊗ W), naturally). `prop:kronecker-det` (det(A ⊗ B) = det(A)^m det(B)^n for A of size n and B of size m); `prop:strassen` (the seven products give the 2 by 2 product over any commutative ring).
- Algorithms: `alg:kronecker` and `alg:vec-trick` in `examples/A2/tensor/kron.go`; `alg:strassen` in `examples/A2/strassen/strassen.go`, with a test of the crossover size on the server.
- Figures: `a2-tensor-opening` (the 3 by 3 grid of basis tensors e_i ⊗ f_j); `a2-universal-diagram`; `a2-pure-vs-sum` (a rank one matrix as a pure tensor against a sum of two); `a2-kronecker-pattern` (the block pattern of A ⊗ B); `a2-vec-trick`; `a2-contraction` (the trace as a contraction, in a string diagram); `a2-strassen-products` (the seven products and the blocks each uses); `a2-omega-bounds` (published upper bounds for ω by year, from strassen1969 to vassilevskawilliams2024, with the data and sources in `figs/A2/data/omega.csv`); `a2-strassen-speed` (measured time of plain and Strassen products).
- Exercises: ★ tensors in coordinates, Kronecker products; ★★ rank of tensors in F^2 ⊗ F^2, eigenvalues of A ⊗ B and of A ⊗ I + I ⊗ B, vec(AXB) = (B^T ⊗ A) vec X; ★★★ prove `thm:tensor-basis` from the universal property (Lean), tr(A ⊗ B) = tr A tr B (Lean), a real 2 by 2 by 2 tensor whose rank over R and over C differ; ★★★★ the rank of 2 by 2 matrix multiplication is exactly 7 (source: winograd1971), and check one decomposition found by AlphaTensor (source: fawzi2022) (Compute).
- Sources: `strassen1969`, `winograd1971`, `fawzi2022`, `vassilevskawilliams2024`, `roman2008` (Chapter 14), `lang2002` (Chapter XVI), `landsberg2012`.
- Lean: `TensorProduct K V W` with notation `V ⊗[K] W`. Ties: `thm:tensor-universal` to `TensorProduct.lift` (`LinearAlgebra/TensorProduct/Basic.lean`) and `TensorProduct.mk`; `thm:tensor-basis` to `Module.Basis.tensorProduct` and `Module.finrank_tensorProduct`; `thm:kronecker-matrix` to `TensorProduct.toMatrix_map` and `Matrix.kroneckerMap`; `thm:hom-tensor` to `dualTensorHomEquiv`, with `TensorProduct.dualDistrib`; `thm:tensor-isomorphisms` to `TensorProduct.comm` and `TensorProduct.assoc`; `prop:kronecker-det` to `Matrix.det_kronecker`; `def:complexification` to `LinearMap.BilinForm.baseChange` for forms and to `LinearMap.baseChange` and `Module.Basis.baseChange` for maps and bases; `def:tensor-rank` own **(new)**; `prop:strassen` **(new; a `ring` proof)**.

**A2.C12 Multilinear and exterior algebra.** Folder `12-exterior-algebra`, 26 pages. Lean module `Math3/A2/Ch12ExteriorAlgebra.lean`.

- 12.1 Multilinear maps (`multilinear-maps`): k-linear maps, symmetric and alternating ones, and the determinant, the cross product and volume as examples.
- 12.2 Exterior powers (`exterior-powers`): Λ^k V by its universal property, the wedge product, the basis e_I, dim = C(n, k).
- 12.3 The determinant again (`determinant-again`): Λ^n V is a line, T acts on it by det T, and the product rule follows with no matrices.
- 12.4 The exterior algebra (`exterior-algebra`): ΛV with the wedge, anticommutativity, dimension 2^n.
- 12.5 Subspaces as wedges (`grassmannian`): a k-dimensional subspace as a line in Λ^k V, Plücker coordinates, and the lines of projective 3-space as a quadric.
- 12.6 Volume and the Hodge star (`volume-hodge`): the k-volume of a parallelepiped by the Gram determinant, orientation, and the Hodge star of R^3 as the cross product.
- 12.7 Symmetric powers (`symmetric-powers`): S^k V, polynomials as symmetric tensors, dim C(n + k - 1, k).
- Definitions: `def:multilinear-map`, `def:alternating-map`, `def:exterior-power`, `def:wedge-product`, `def:exterior-algebra`, `def:decomposable`, `def:plucker-coordinates`, `def:hodge-star`, `def:symmetric-power`.
- Theorems: `thm:exterior-basis` (the e_I with |I| = k form a basis, so dim Λ^k V = C(n, k)); `thm:det-top-power` (Λ^n T is multiplication by det T, and det(ST) = det S det T); `thm:wedge-independence` (v_1, ..., v_k are independent exactly when v_1 ∧ ... ∧ v_k ≠ 0); `thm:decomposable-criterion` (ω in Λ^2 V is decomposable exactly when ω ∧ ω = 0); `thm:gram-volume` (‖v_1 ∧ ... ∧ v_k‖^2 is the Gram determinant).
- Algorithms: `alg:wedge` (wedge products in coordinates with permutation signs) in `examples/A2/exterior/wedge.go`; `alg:plucker` in `examples/A2/exterior/plucker.go`.
- Figures: `a2-exterior-opening` (u ∧ v as an oriented parallelogram with its area and turning arrow); `a2-bivector-equal` (different parallelograms in one plane with the same bivector); `a2-wedge-anticommute`; `a2-trivector` (an oriented parallelepiped); `a2-pascal-dimensions` (dim Λ^k V as a row of Pascal's triangle); `a2-det-top` (the line Λ^n V and T acting on it by det T); `a2-klein-quadric` (lines of projective 3-space and points of the Plücker quadric, as a diagram); `a2-gram-volume`; `a2-hodge-cross` (the Hodge star of e_1 ∧ e_2 is e_3, and the cross product).
- Exercises: ★ wedges in R^3 and R^4; ★★ bases of Λ^2 R^4, decomposability tests, the area of a parallelogram in R^4; ★★★ prove `thm:wedge-independence` (Lean), the coefficients of the characteristic polynomial are the traces of Λ^k T, prove the Plücker relation of G(2, 4); ★★★★ the Plücker relations define the Grassmannian (source: harris1992, Lecture 6), and the Cauchy-Binet formula from Λ^k (source: lang2002, Chapter XIX).
- Sources: `grassmann1844`, `lang2002` (Chapter XIX), `harris1992`, `spivak1965` (Chapter 4).
- Lean: Ties: `def:multilinear-map` to `MultilinearMap`; `def:alternating-map` to `AlternatingMap`, with `AlternatingMap.curryLeft` and `MultilinearMap.domCoprod`; `def:exterior-power` to `exteriorPower` (notation `⋀[K]^k V`) with `exteriorPower.ιMulti` and `exteriorPower.map`; `def:exterior-algebra` to `ExteriorAlgebra`, `ExteriorAlgebra.ιMulti` and `ExteriorAlgebra.ι_sq_zero`; `thm:exterior-basis` to `exteriorPower.finrank_eq` and `Module.Basis.exteriorPower`; `thm:det-top-power` to `LinearMap.det`, `LinearMap.det_comp` and `AlternatingMap.eq_smul_basis_det`, with the statement on `exteriorPower.map` **(new, short)**; `thm:wedge-independence` **(new, unless found at writing)**; `thm:decomposable-criterion` **(new)**; `thm:gram-volume` **(new)**; `def:hodge-star` to the declarations of `LinearAlgebra/ExteriorPower/HodgeStar.lean` (`hodgeStar`, `exteriorPower_hodgeStar_eq_wedgePairing`; the namespace **(verify)**); `def:plucker-coordinates` with `Projectivization`.

**A2.C13 Matrix analysis.** Folder `13-matrix-analysis`, 30 pages. Lean module `Math3/A2/Ch13MatrixAnalysis.lean`. Chapter prerequisite: N1, sequences and series.

- 13.1 Norms (`norms`): the norms ℓ1, ℓ2 and ℓ∞, all norms equivalent in finite dimension, operator norms and their formulas, the Frobenius norm.
- 13.2 The spectral radius (`spectral-radius`): ρ(A) ≤ ‖A‖, Gelfand's formula, A^k → 0 exactly when ρ(A) < 1, the Neumann series.
- 13.3 Perturbation of linear systems (`perturbation`): the condition number bound and the backward error.
- 13.4 Locating eigenvalues (`gershgorin`): Gershgorin discs, continuity of eigenvalues, the Bauer-Fike theorem.
- 13.5 Min-max (`min-max`): Courant-Fischer, Weyl's inequalities, Cauchy interlacing.
- 13.6 Nonnegative matrices (`perron-frobenius`): Perron's theorem for positive matrices, Frobenius's for irreducible ones, the Collatz-Wielandt formula, and the proof of A1's `thm:perron-positive`.
- 13.7 Markov chains again (`markov-again`): the rate of convergence by the second eigenvalue, periodicity, mixing.
- Definitions: `def:vector-norm`, `def:operator-norm`, `def:spectral-radius`, `def:irreducible-matrix`, `def:primitive-matrix`, `def:gershgorin-disc`.
- Theorems: `thm:gelfand` (ρ(A) = lim ‖A^k‖^(1/k), and A^k → 0 exactly when ρ(A) < 1); `thm:perturbation` (for A**x** = **b** and (A + E)**y** = **b** + **e**, the relative error is at most about κ(A) times the relative size of E and **e**, with the exact bound); `thm:gershgorin`; `thm:courant-fischer` (the min-max formula for each eigenvalue of a Hermitian matrix, with Weyl's inequalities and interlacing as corollaries); `thm:perron-frobenius` (an irreducible nonnegative matrix has a positive eigenvalue equal to its spectral radius, simple, with a positive eigenvector). `cor:weyl`, `cor:interlacing`, `prop:bauer-fike`, `cor:neumann`.
- Algorithms: `alg:perron-vector` in `examples/A2/perron/perron.go`; `alg:condition-estimate` in `examples/A2/cond/cond.go`; `alg:gershgorin` in `examples/A2/gershgorin/gershgorin.go`.
- Figures: `a2-analysis-opening` (the Gershgorin discs of a 6 by 6 matrix and its eigenvalues); `a2-unit-balls` (the unit balls of ℓ1, ℓ2 and ℓ∞ in R^2); `a2-operator-norm` (the image of the unit ball and its largest stretch); `a2-gelfand` (‖A^k‖^(1/k) against k for a non-normal matrix); `a2-neumann` (partial sums of the Neumann series converging); `a2-perturbed-solutions` (solutions of perturbed systems spread in a thin ellipse for large κ); `a2-eigenvalue-paths` (eigenvalues moving as the off-diagonal part grows from 0); `a2-interlacing` (eigenvalues of A and of a principal submatrix alternating); `a2-weyl-bounds`; `a2-perron-cone` (the positive orthant mapped into itself, the Perron vector as the fixed ray); `a2-collatz-wielandt` (the ratios (A**x**)_i/x_i squeezing the Perron root); `a2-mixing` (distance to the stationary distribution against the step for a lazy random walk).
- Exercises: ★ matrix norms, Gershgorin discs; ★★ condition numbers, spectral radius of 2 by 2 matrices, interlacing checks; ★★★ prove ρ(A) ≤ ‖A‖ (Lean), prove Gershgorin's theorem (Lean), the Perron root lies between the least and the greatest row sum; ★★★★ Huang's proof of the sensitivity conjecture by interlacing (source: huang2019), and the Hoffman-Wielandt inequality (source: hoffman1953).
- Sources: `perron1907`, `frobenius1912`, `gershgorin1931`, `weyl1912`, `fischer1905`, `courant1920`, `hornjohnson2013` (Chapters 4, 5, 6 and 8), `seneta2006`, `huang2019`.
- Lean: Mathlib's matrix norms are local instances, chosen per file; the module opens the ℓ∞ operator norm, the ℓ2 operator norm or the Frobenius norm by section, and the text says which. Ties: operator norms to `Matrix.linfty_opNorm_mul`, `Matrix.linfty_opNorm_mulVec`, `Matrix.l2_opNorm_mul`, `Matrix.l2_opNorm_def`, `Matrix.frobenius_norm_mul` and `Matrix.frobenius_norm_def`; `thm:gelfand` to `spectrum.gelfand_formula` and `spectralRadius`; `cor:neumann` to `tsum_geometric_of_norm_lt_one`; `thm:perturbation` **(new, short)**; `thm:gershgorin` to `eigenvalue_mem_ball` (root namespace, `LinearAlgebra/Matrix/Gershgorin.lean`); `thm:courant-fischer`, `cor:weyl`, `cor:interlacing` and `prop:bauer-fike` **(new)**; `thm:perron-frobenius` **(new; the Collatz-Wielandt proof, section 6.3)**, which also gives `Math3.A2.perronPositive_holds : Math3.A1.PerronPositive`.

**A2.C14 Numerical linear algebra and the road ahead.** Folder `14-numerical`, 20 pages. Lean module `Math3/A2/Ch14Numerical.lean`.

- 14.1 Floating point (`floating-point`): IEEE double precision, machine epsilon, and the model fl(x op y) = (x op y)(1 + δ).
- 14.2 Backward stability (`backward-stability`): Householder QR is backward stable; elimination with partial pivoting and its growth factor.
- 14.3 The QR algorithm (`qr-algorithm`): Hessenberg reduction, shifted QR steps, deflation, and the link to the power method.
- 14.4 Krylov methods (`krylov`): Arnoldi, Lanczos, and conjugate gradients with its bound by Chebyshev polynomials.
- 14.5 Randomized methods (`randomized`): the randomized range finder and the randomized SVD.
- 14.6 Where to go next (`next`): C1 and C3 for computation, A3, A4 and A6 for algebra, N4, N7 and N12 for analysis, G4 for forms on manifolds, P2 and C12 for statistics and learning, D3 for spectra of graphs, F4 for formal mathematics.
- Definitions: `def:floating-point-number`, `def:machine-epsilon`, `def:backward-stable`, `def:hessenberg`, `def:krylov-subspace`.
- Theorems: `thm:hessenberg-reduction` (every square matrix is unitarily similar to an upper Hessenberg matrix); `thm:qr-step` (a QR step is a unitary similarity and keeps the Hessenberg form); `thm:cg-optimal` (the k-th iterate of conjugate gradients minimizes the A-norm of the error over the k-th Krylov space, so CG ends in at most n steps in exact arithmetic). The statements about rounding have `lean="none: the rounding model is an assumption about the hardware; the proofs of backward stability are in C3"`.
- Algorithms: `alg:qr-algorithm` (Hessenberg reduction and shifted QR) in `examples/A2/qralg/qralg.go`; `alg:lanczos` in `examples/A2/lanczos/lanczos.go`; `alg:cg` in `examples/A2/cg/cg.go`; `alg:randomized-svd` in `examples/A2/rsvd/rsvd.go`.
- Figures: `a2-numerical-opening` (the subdiagonal of a Hessenberg matrix shrinking through QR steps, as a row of heat maps); `a2-floating-line` (the floating point numbers on a log line); `a2-growth-factor` (Wilkinson's matrix with growth 2^(n-1)); `a2-qr-convergence` (subdiagonal entries against the step); `a2-ritz-values` (Lanczos Ritz values converging to the extreme eigenvalues); `a2-cg-convergence` (CG error against the step for two condition numbers, with the Chebyshev bound); `a2-rsvd-error` (error of the randomized SVD against the oversampling); `a2-next-volumes` (the volumes that follow A2, as a graph drawn from the roadmap data in roadmap/).
- Exercises: ★ machine epsilon, Hessenberg reduction of a 3 by 3 matrix; ★★ one QR step by hand, CG ends in two steps on a 2 by 2 system; ★★★ prove `thm:hessenberg-reduction` (Lean), prove `thm:qr-step` (Lean), derive the Lanczos recurrence from Arnoldi; ★★★★ Francis's implicit double shift (source: francis1961), and Wilkinson's error analysis of elimination (source: wilkinson1963).
- Sources: `trefethenbau1997`, `golubvanloan2013`, `higham2002`, `francis1961`, `kublanovskaya1961`, `lanczos1950`, `arnoldi1951`, `hestenes1952`, `halko2011`, `wilkinson1965`.
- Lean: own `Math3.A2.krylov A b k := Submodule.span K (Set.range fun i : Fin k => (A ^ (i : ℕ)) *ᵥ b)`. Ties: `def:hessenberg` to `Matrix.IsUpperHessenberg`; `thm:hessenberg-reduction` **(new)**; `thm:qr-step` **(new, from `Math3.A1.qr`)**; `thm:cg-optimal` **(new)**.

### 5.7 The Go examples of A2

A2 adds packages under `examples/A2/` in the same module, and may import `examples/A1/mat` and the other A1 packages: `field` (a field interface, F_p and Q, row reduction over any field), `quotient`, `dual`, `proj`, `poly` (polynomials over `big.Rat`), `minpoly`, `jordan`, `smith`, `cqr` and `fourier` (complex128), `normal`, `polar`, `forms`, `tensor`, `strassen`, `exterior`, `perron`, `cond`, `gershgorin`, `qralg`, `lanczos`, `cg`, `rsvd`. The rules of section 4.7 hold. The exact packages (`field`, `poly`, `jordan`, `smith`) are tested against the Lean side: for each worked example of C6 and C7, the test data file holds the answer that a `#eval` in math3-lean prints, and a mismatch fails the build of the examples.

## 6. Lean coverage

### 6.1 Libraries and imports

The pilot adds two `lean_lib` targets to math3-lean: `A1` with the modules `Math3/A1/Ch01Vectors.lean` to `Math3/A1/Ch14DataPca.lean`, and `A2` with `Math3/A2/Ch01VectorSpaces.lean` to `Math3/A2/Ch14Numerical.lean`. `Math3.A1` imports Mathlib and nothing of Math3; F1 is a companion, not an import, because A1 uses no definition of F1 that Mathlib does not have. `Math3.A2` imports `Math3.A1` (D8). Each chapter also has `Math3/Exercises/A1/ChNN....lean` (with `sorry`) and `Math3/Solutions/A1/ChNN....lean` (without), and the same for A2 ([lean.md](../lean.md)). The library of each volume ends with zero `sorry` and with no axioms beyond `propext`, `Classical.choice` and `Quot.sound`.

### 6.2 The book's own definitions

Each row is a definition of the book in Lean with the theorem that ties it to Mathlib (D7). Where Mathlib has no counterpart, the row says so, and the definition is checked by its theorems only.

| Own definition | Chapter | Tied to | Kind of tie |
| --- | --- | --- | --- |
| `Math3.A1.Vec n` | A1.C1 | `Fin n → ℝ` | abbrev, equal by definition |
| `Math3.A1.length` | A1.C1 | the norm of `EuclideanSpace ℝ (Fin n)` | theorem of equality |
| `Math3.A1.RowOp`, `RowOp.toMatrix` | A1.C2 | `Matrix.swap`, `Matrix.rowScale`, `Matrix.transvection` | theorem for each constructor |
| `Math3.A1.rref` | A1.C2 | `Matrix.IsReducedRowEchelon`, `Matrix.RowEquivalent` | the output satisfies Mathlib's predicate |
| `Math3.A1.IsLU` | A1.C3 | none | checked by `thm:lu` |
| `Math3.A1.RealVectorSpace` | A1.C4 | `Module ℝ V` | an equivalence of structures |
| `Math3.A1.IsSubspace` | A1.C4 | `Submodule ℝ V` | theorem of equivalence |
| `Math3.A1.matrixOf` | A1.C6 | `LinearMap.toMatrix'` | theorem of equality (the example of [lean.md](../lean.md)) |
| `Math3.A1.cofactorDet` | A1.C7 | `Matrix.det` | theorem of equality |
| `Math3.A1.IsDetLike` | A1.C7 | `Matrix.det` | `IsDetLike f ↔ f = Matrix.det` |
| `Math3.A1.IsDiagonalizable` | A1.C8 | `Matrix.IsDiag`, eigenbases | theorem of equivalence |
| `Math3.A1.PerronPositive` | A1.C9 | none | a `Prop`, proved in A2.C13 |
| `Math3.A1.qr` | A1.C10 | `InnerProductSpace.gramSchmidtNormed` | built from it; no Mathlib QR |
| `Math3.A1.IsLeastSquares` | A1.C11 | none | checked by `thm:normal-equations` |
| `Math3.A1.spectralReal` | A1.C12 | `Matrix.IsHermitian.spectral_theorem` | the real form proven equal |
| `Math3.A1.singularValues`, `Math3.A1.svd_exists` | A1.C13 | `LinearMap.singularValues` | theorem of equality on the first min(m, n) indices |
| `Math3.A1.centre`, `sampleCov`, `variance` | A1.C14 | none in the book's form | the bridge to random variables is in P1 and P2 |
| `Math3.A2.IsInvariant` | A2.C4 | `Module.End.invtSubmodule` | theorem of equivalence |
| `Math3.A2.minPoly` | A2.C5 | `minpoly K T` | theorem of equality |
| `Math3.A2.jordanBlock`, `Math3.A2.IsJordanForm` | A2.C6 | none | checked by the Jordan theorems |
| `Math3.A2.companion` | A2.C7 | none | checked by `Math3.A2.charpoly_companion` |
| `Math3.A2.tensorRank` | A2.C11 | none | checked on the examples of C11 |
| `Math3.A2.krylov` | A2.C14 | `Submodule.span` | defined from it |

### 6.3 Proofs that are new to math3-lean

These theorems have no Mathlib statement in v4.36.0 (R4). The sizes are planning guesses in lines of Lean, set before any of them is written; the measurement of A1.C2 (section 8) corrects them, and the corrected table goes into the review of the pilot (section 9).

| Theorem | Chapter | Lines (guess) | Route |
| --- | --- | --- | --- |
| Uniqueness of the reduced row echelon form | A1.C2 | 300 | induction on columns, with the own `rref` |
| LU factorization without row exchanges | A1.C3 | 250 | elimination as a product of lower transvections |
| Algebraic and geometric multiplicity, the bound | A1.C8 | 150 | `Module.End.eigenspaces_iSupIndep` and the characteristic polynomial of a block matrix |
| Diagonalizable criterion, book form | A1.C8 | 80 | from the own definition |
| Stochastic matrices: the eigenvalue 1 and the bound on all eigenvalues | A1.C9 | 80 | row sums and the transpose |
| QR from Gram-Schmidt | A1.C10 | 250 | `InnerProductSpace.gramSchmidtNormed` |
| Normal equations, uniqueness, least squares by QR | A1.C11 | 200 | the orthogonal projection theorems of Mathlib |
| Sylvester's criterion, Cholesky from LDL | A1.C12 | 400 | `LDL.lowerInv` and leading minors |
| SVD existence | A1.C13 | 400 | the spectral theorem for A^T A |
| Pseudoinverse | A1.C13 | 200 | from the SVD |
| Eckart-Young in the spectral and Frobenius norms | A1.C13 | 600 | min-max for singular values |
| PCA statements and small propositions of A1 | A1.C9 to C14 | 450 | from the results above |
| **A1 total** | | **3,360** | |
| Triangularization | A2.C4 | 150 | an eigenvector and induction on the quotient |
| Jordan form: nilpotent structure, existence, uniqueness, similarity | A2.C6 | 1,500 | the direct path of section 5.5 |
| Stability and det e^A = e^(tr A) | A2.C6 | 300 | from the Jordan form; offered upstream |
| Companion matrix, Smith form over F[x], rational form, field independence | A2.C7 | 1,000 | `Module.AEval'`, `Module.equiv_directSum_of_isTorsion` |
| Schur form | A2.C9 | 300 | induction with an eigenvector and its orthogonal complement |
| Spectral theorem for normal operators, commuting case | A2.C9 | 400 | Hermitian parts and `LinearMap.IsSymmetric.directSum_isInternal_of_commute` |
| Square root uniqueness and polar decomposition | A2.C9 | 350 | `CFC.sqrt` and the SVD of A1 |
| Symplectic basis | A2.C10 | 250 | induction on hyperbolic pairs |
| Wedge independence, decomposable criterion, Gram volume | A2.C12 | 400 | `exteriorPower.ιMulti` and bases |
| Strassen's identity, tensor rank examples | A2.C11 | 100 | `ring` and `decide` |
| Perturbation bound and Bauer-Fike | A2.C13 | 250 | operator norms of Mathlib |
| Courant-Fischer, Weyl, interlacing | A2.C13 | 900 | the eigenbasis of `Matrix.IsHermitian` |
| Perron-Frobenius, Collatz-Wielandt, and `perronPositive_holds` | A2.C13 | 1,200 | the Collatz-Wielandt function on the simplex, compactness from Mathlib |
| Hessenberg reduction, QR step, CG optimality | A2.C14 | 700 | Householder reflections, `Matrix.IsUpperHessenberg` |
| DFT is unitary, small propositions of A2 | A2.C2 to C14 | 150 | direct |
| **A2 total** | | **7,950** | |

The guesses say that A2 has more than twice the new Lean of A1, and that three proofs (Jordan, Perron-Frobenius, Courant-Fischer with its corollaries) are half of it. This is why the A2 schedule starts these spikes on the first day (section 7). A proof that is general and short enough (det e^A = e^(tr A), Schur, the normal spectral theorem, Sylvester's criterion) is a candidate for a pull request to Mathlib after the pilot; the book never waits for one.

### 6.4 Links between the two volumes

Three kinds of link cross from A1 to A2 in Lean, and the pilot tests all three.

1. **A statement proved later.** `Math3.A1.PerronPositive` is a `def ... : Prop` in A1.C9; `Math3.A2.perronPositive_holds` proves it in A2.C13. `bookexport` writes the link into both `book.json` files, the A1 page shows "proved in A2, Theorem 13.5", and until A2 is released the A1 page shows "statement only" (D6).
2. **A statement completed later.** `prop:stability` of A1.C9 is tied for diagonalizable matrices and has `lean="none: the general case needs the Jordan form of A2.C6"`; A2.C6 `cor:stability` proves the general case, and the reason in A1 changes to a link.
3. **A definition reused.** A2 uses `Math3.A1.svd_exists`, `Math3.A1.qr` and `Math3.A1.IsDiagonalizable` by import, never by copy.

## 7. The order of writing

### 7.1 A1

1. **A1.C2 Systems and elimination**, the sample chapter of v0.3.0 (15_first_milestones.md). It is written first because it exercises every part of the pipeline (section 8.1) and because `thm:rank-nullity` is the label of D17. Its Lean module includes the own `rref` and the uniqueness of the reduced form, the first new proof.
2. **A1.C1 Vectors**, second, because C2 refers to it and because its introduction fixes the list of F1 sections that A1 uses.
3. **A1.C3 to A1.C14** in book order. The chapter agent writes chapter n while the Lean agent finishes chapter n - 1 (R2: one chapter of lag, never two). A chapter is merged only when its Lean module builds with zero `sorry`.
4. The front and back matter last: the introduction, the "How to read Lean" appendix (which names the patterns that the 14 modules use), the formal statements appendix (generated), the solutions, the index.

After A1.C2, A1.C6 and A1.C13 the time spent in Lean is compared with the guesses of section 6.3; if the ratio is over 2, the plan of A2 is corrected before v0.5.0 starts.

### 7.2 A2

A2 is written in book order, C1 to C14, with three exceptions that run from the first day of v0.5.0:

- **Spike 1, the Jordan form** (A2.C6). The Lean agent writes the nilpotent structure theorem first, before the text of C1 is written, because it is the longest proof and because C7 depends on it.
- **Spike 2, the normal spectral theorem and Schur** (A2.C9). Short in the text, unknown in Lean; a spike settles the route (Hermitian parts against induction with Schur).
- **Spike 3, Perron-Frobenius** (A2.C13). It also closes the open promise of A1.C9, so the A1 web pages lose their last "statement only" mark when it lands.

A spike that is over twice its guess after two weeks is stopped and reviewed; the fallback is a statement without a proof marked as open (a `def ... : Prop` with the open item recorded), which D6 forbids at release in an undergraduate volume, so the fallback blocks the release and must be reported, not hidden.

## 8. What each first chapter must prove about the process

Each item below is a question that the named chapter must answer with a yes before the next step starts. The answers go into the pull request of the chapter.

### 8.1 A1.C2, the first chapter of all

- The whole pipeline runs on one chapter: Markdown with directives, `mhb build` to PDF, EPUB and web pages, the figures from `figs/A1/` that import `examples/A1/`, the Go listings from region markers with their tests, `mhb check` with no errors, the Lean module with zero `sorry`, and `bookexport` into `book.json` with the Lean statements shown on the web page.
- D7 works: the own `rref` and `RowOp` are tied to Mathlib, and the tie is printed in the text from `book.json`, not by hand (R3).
- The label `thm:rank-nullity` is on the page `/A1/02-systems/row-reduction/` of D17 and the anchor resolves.
- The budget holds: the chapter is within 10 percent of 42 pages in the PDF (D14, R8), and the figure count passes F004.
- The cost of Lean is measured: hours of the Lean agent and of review, lines of Lean, and the build time of the module on server3. This is the issue "Measure the cost of Lean" of 15_first_milestones.md, and its numbers correct section 6.3 (R2).
- The Mathlib names are checked by the tool, not by grep: `bookexport --mathlib-names` lists every Mathlib name used in the text and fails if one does not resolve in the pinned Mathlib.

### 8.2 The other first chapters

- **A1.C1** shows that the companion F1 works without being written: each use of an F1 result is a concept reference with an open promise (check C009), and the list of open promises is part of the A1 release notes until F1 is out.
- **A1.C6** shows the bridge `Math3.A1.matrixOf = LinearMap.toMatrix'` in the text, the example of [lean.md](../lean.md), and that a rank-nullity in two places (C2 and C6) has two labels and two Lean declarations that cite each other.
- **A1.C7** shows a tie outside linear algebra: the volume view of the determinant tied to `MeasureTheory.Measure.addHaar_image_linearMap`, with the import cost of measure theory measured (build time of the module).
- **A1.C9** shows the first statement proved in a later volume (section 6.4), with the "statement only" mark on the web page.
- **A1.C10 and A1.C13** show the first theorems that Mathlib does not have at all (QR, SVD), stated by the book and proved in math3-lean (R4), and the first Python figure that reads data (`figs/A1/` with the image for compression).
- **A2.C1** shows the import of one volume's library by another (`import Math3.A1`), cross-volume references in the text (`A1, Theorem 6.2`), and the import check of D8 (`importcheck` fails if `Math3.A2` imports a library that is not a prerequisite).
- **A2.C6** shows the cost of the largest proof of the pilot, and whether the spike plan of section 7.2 works.
- **The website goes live with A1** (v0.4.0): all 14 chapters of A1 at their final addresses, the A1 statements shown from `book.json`, and the search over the volume.

### 8.3 Measured: the cost of Lean for A1.C2

The module `Math3/A1/Ch02Systems.lean` of math3-lean (tamnd/math3-lean#3) ties all 13 formal labels of the chapter, with zero `sorry`. `#print axioms` on the main theorems gives only `propext`, `Classical.choice` and `Quot.sound`.

| Measure | Value |
| --- | --- |
| Hours of the Lean agent | 1.4 |
| Hours of review | 0.2 |
| Lines of the module | 803 |
| Lines of the uniqueness of the reduced echelon form | about 90, against the guess of 300 in section 6.3 |
| Lines of the computable `rref`, its correctness and the row operations as invertible matrices | about 380, with no line in section 6.3 |
| Lines of rank, solution sets and the three cases | about 130 |
| Build of the module on server3 | 148 s to 239 s, at a load of 30 to 60 |
| Build of the whole A1 library on server3 | 364 s to 544 s; 55 s when nothing changed |

What this changes in section 6.3:

- A proof that Mathlib lacks costs less than the guess when the book's own definitions are set up for it: the uniqueness proof is short because the elimination already gives each pivot column as a unit vector.
- The cost is in the computable definitions that the book uses in its examples (`rref`, `RowOp`), which the guesses did not count. For each later chapter with an algorithm (LU in C3, Gram-Schmidt and QR in C10, the SVD in C13), add about 300 to 400 lines for the algorithm and its correctness to the guess of its theorems.
- Two statements in Lean are stronger than in the book, and each docstring says so: the three cases hold over any infinite field, and rank-nullity is the dimension formula `A.rank + finrank K (ker A) = n`.
- The figure of 3,360 lines for A1 stays as the plan until the review of section 9, which corrects it with the numbers of C3 and C10.

## 9. The review before phase 2

Phase 2 (F1, N1, N2, D1, P1) starts only when the pilot passes this review. The review is the issue "Review of the pilot" of v0.5.0 (15_first_milestones.md). Each criterion has a measure and a threshold.

| Criterion | Measure | Threshold |
| --- | --- | --- |
| Budgets | pages of each chapter and volume in the PDF | every chapter within 10 percent of its budget, each volume within 5 percent (D14) |
| Exercises | count by level for each chapter | at least 15, at least 3 at each of ★ to ★★★, at least 1 at ★★★★ ([writing.md](../writing.md)) |
| Figures | figures for each 1,000 words | F004 passes in every chapter |
| Lean, proofs | `sorry` and axioms in `A1` and `A2` | zero `sorry`; only `propext`, `Classical.choice`, `Quot.sound` |
| Lean, coverage | statements tied, or `lean="none: reason"` | 100 percent; every reason read by the reviewer |
| D7 | own definitions with a tie | every row of section 6.2 has its theorem or its "none" with a reason |
| Mathlib names | `bookexport --mathlib-names` | no unresolved name; every (verify) of section 10 resolved |
| Checks | `mhb check` | no errors and no warnings left without a written waiver |
| Second reading | a second reader for each chapter (12_workflow.md) | every finding closed or moved to an issue |
| Go | `go test ./...` in `examples/` on a server | passes; every listing at most 40 lines |
| Cost of Lean | hours per chapter, lines per chapter, against section 6.3 | recorded for all 28 chapters, with a forecast for each volume of phase 2 |
| Build times | `lake build A1`, `lake build A2`, `mhb build` of each volume, on server3 | recorded; a target for phase 2 set from them |
| Open promises | concept references to unwritten volumes | listed, each with the volume that closes it |
| Website | the A1 and A2 pages | live, links resolve, Lean statements shown |

The review also writes the changes that the pilot asks of the other plan files: the volume entries of A1 and A2 in roadmap/A-algebra.md (if the pilot changes their page count or scope), the phase 2 plan in 05_year_one.md, the writing rules in [writing.md](../writing.md), the format in [content-format.md](../content-format.md), and the checks in [quality.md](../quality.md). A plan file that does not change after the pilot is recorded as checked.

## 10. Mathlib names

All names in this file were checked by grep in the Mathlib of the pinned toolchain on server3 (no build was run). This section records what the check found.

### 10.1 Confirmed

Every Mathlib name in this file without a mark was found as a declaration, in the namespace written, with the file path recorded in the plan notes. Names in the root namespace are written without a prefix (`mk_eq_mk_of_basis`, `eigenvalue_mem_ball`, `dotProduct`, `ODE_solution_unique`, `norm_inner_le_norm`, `tsum_geometric_of_norm_lt_one`, `dualTensorHomEquiv`, `mul_eq_one_comm`), and `LDL.lowerInv` and `LDL.lower_conj_diag` are in the namespace `LDL`, not `Matrix.LDL`.

### 10.2 Marked (verify)

| Name | Chapter | What is not settled |
| --- | --- | --- |
| `WithLp.toLp` | A1.C1 | `WithLp` is a structure; `toLp` is taken to be its constructor |
| `mul_eq_one_comm` | A1.C3 | the instance that makes the root lemma apply to square matrices over a field |
| `Module.End.hasEigenvalue_iff_isRoot` | A1.C8 | found, but for the minimal polynomial; the charpoly form is `Module.End.mem_spectrum_iff_isRoot_charpoly` |
| `sigPos`, `sigNeg` | A2.C10 | defined at lines 65 and 98 of `LinearAlgebra/QuadraticForm/Signature.lean` outside a namespace, while the docstring writes `QuadraticForm.sigPos` |
| `hodgeStar` | A2.C12 | found in `LinearAlgebra/ExteriorPower/HodgeStar.lean`; the namespace is not settled |

Some bibliography items carry (verify) for an edition, a year, a theorem number or a data source (`foley1990`, `muir1906`, `hirsch2013`, `bjorck1996`, `strang2019`, `gallier2011`, `brechenmacher2007`, the theorem number in `hornjohnson2013` and the Ceres data of A1.C11); these are checks of [refs/README.md](../../refs/README.md), not of Mathlib.

### 10.3 Absent from Mathlib

Searches found no Mathlib statement of: the uniqueness of the reduced row echelon form, the LU and QR factorizations, the Cholesky factorization by name, Sylvester's criterion, least squares by name, the SVD factorization, the Eckart-Young theorem, the Jordan form, the rational canonical form, the companion matrix, the Smith form of a matrix over F[x] in matrix form, the Schur form, the spectral theorem for normal operators, the polar decomposition, Courant-Fischer, Weyl's inequalities, Cauchy interlacing, the Bauer-Fike theorem, the Perron-Frobenius theorem, det e^A = e^(tr A) (a TODO in `MatrixExponential.lean`), the Hessenberg reduction and the optimality of conjugate gradients. The names `Matrix.det_exp`, `Matrix.trace_exp`, `Matrix.det_fromBlocks_zero₂₁`, `LinearMap.IsSymmetric.eigenvalues_def`, `Submodule.quotEquivOfIsCompl`, `LinearMap.adjoint_toMatrix` and `Matrix.mul_eq_one_comm` were looked for and do not exist; the file uses other names in their place. Each absent result is a row of section 6.3.
