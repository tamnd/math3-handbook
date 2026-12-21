# 05. The first year: F1, N1, N2, D1 and P1

This file is the plan of the five first year volumes that follow the pilot: F1 Proofs, N1 Calculus, N2 Multivariable Calculus, D1 Discrete Mathematics and P1 Probability. For each volume it decides the place in the map, the reader, the parts and each chapter: the sections, the labelled statements, the figures, the exercise themes, the Go listings and the Lean plan with the Mathlib declarations that each main theorem maps to. It also decides the order in which the five volumes are written, which concept lives in which volume, and how the five volumes link to the pilot A1.

## 1. Rules common to the five volumes

### 1.1 Budgets

The page budgets are those of the roadmap ([roadmap/](roadmap/README.md)). A volume budget covers the chapters and the apparatus of D12 (introduction, solutions and hints, notation appendix, "How to read Lean", formal statements appendix, glossary, index, bibliography). The plan gives each chapter its own budget, and `mhb check` checks both (D14).

| Volume | Title | Level | Prerequisites (roadmap) | Pages | Chapters | Pages in chapters | Pages of apparatus | Figures planned |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F1 | Proofs | 1 | none | 363 | 12 | 348 | 15 | 94 |
| N1 | Calculus | 1 | none | 550 | 17 | 470 | 80 | 148 |
| N2 | Multivariable Calculus | 1 | N1, A1 | 500 | 16 | 425 | 75 | 136 |
| D1 | Discrete Mathematics | 1 | F1 | 450 | 16 | 394 | 56 | 123 |
| P1 | Probability | 1 | N1, D1 | 450 | 13 | 393 | 57 | 120 |
| Total | | | | 2,313 | 74 | 2,030 | 283 | 621 |

A chapter has 20 to 34 pages, inside the range of [writing.md](../writing.md). The apparatus share is 14 to 15 percent of each volume; the solutions of the ★ and ★★ exercises take most of it.

### 1.2 The form of a chapter entry

Each chapter entry below has the same parts:

- The heading **N1.C4 Title.** with the page budget, then the numbered sections with what each does.
- **Statements:** the main labelled statements of the chapter, with the label prefixes of [content-format.md](../content-format.md) (`def:`, `thm:`, `prop:`, `lem:`, `cor:`). A chapter has at most five `thm:` statements ([writing.md](../writing.md)). Smaller lemmas, examples and remarks are left to the writer.
- **Figures:** the figure names with their content. A figure name is the volume code in lower case and a slug, as `n1-mvt-slope`; the program is `figs/<code>/<name>.go` or `.py` (D11). The rule is one figure for each 1000 words or fewer. A page holds about 300 words of running text, so a chapter of P pages has at least 0.3 P figures; the counts below meet this.
- **Exercises:** themes on the ladder ★ to ★★★★. Each chapter has at least 15 exercises, with at least three at each of the levels ★, ★★ and ★★★ ([writing.md](../writing.md)). A ★★★★ exercise names its source. (Lean) and (Compute) mark the exercises that ask for a Lean proof or a program.
- **Algorithms:** the Go listings, where an algorithm teaches. The code lives in `examples/<code>/<topic>/` of the handbook, with tests, and the text prints regions of it ([content-format.md](../content-format.md), section on listings). An algorithm in the text has a label `alg:`.
- **Lean:** the module under `Math3/<code>/` with namespace `Math3.<code>` (D8, [lean.md](../lean.md)), the book's own definitions where D7 applies with their bridge to Mathlib, and the Mathlib declarations behind the main statements. A statement that Mathlib does not have is proved in the volume where a proof is in reach in the first year, and otherwise is a `def ... : Prop` with a name in UpperCamelCase (D6).

### 1.3 How the Mathlib names were checked

Each Mathlib name in this file was checked against the Mathlib checkout on server3 (commit `fc4f59e5` of 2026-11-16, Lean `v4.36.0`) by a search of the declarations, without running Lean. Each name was found in that search, either as a declaration or, for names that Mathlib generates with `to_additive` (as `Summable`, `HasSum`, `tsum`, `Finset.sum_range_succ` and `MeasureTheory.Measure.conv`) or with `alias` (as `Choose.lucas_theorem`), from its source line. Names under `Math3.` are the book's own and do not exist yet. Where this file says "not in Mathlib in this search", a search of the source found no such theorem; the Lean pull request of the chapter checks again before it writes a `def ... : Prop`. When the pinned Mathlib of math3-lean moves, the Lean pull request of each chapter checks its names again; the names here are a plan, not a contract.

### 1.4 The reader of the first year

The reader has finished school algebra and trigonometry. F1 teaches the reader to read and write proofs, and the other four volumes assume that skill. The five volumes keep the voice of [writing.md](../writing.md): each definition comes with an example and a non-example, each theorem with a figure or a computation where one helps, and each chapter with a short Lean box per section at most.

## 2. F1 Proofs

**Place in the map.** Code F1, shelf F (foundations), undergraduate, year 1. Prerequisites: S24 Precalculus (the end of the school shelf). Budget 363 pages, 12 chapters. In `volumes.json` F1 requires no volume (the edge to S24 has no Lean import). F1 is the entry to the university volumes: D2 sends each reader who has finished school here first.

**The reader and the outcome.** The reader knows school algebra and has seen few or no proofs. At the end the reader can: read a proof line by line and say why each line holds; write proofs by direct argument, contrapositive, contradiction, cases and induction; work with sets, functions, relations, equivalence classes and quotients; prove the basic facts of divisibility, primes and congruences; compare the sizes of infinite sets; and read a short Lean proof, change it, and write a Lean proof of five to ten lines with the tactics of chapter 12.

**How Lean enters.** Lean enters gently. Chapter 1 shows how Lean writes a statement. Chapters 3, 5, 7 and 10 each end with one section that does in Lean one proof of the chapter. Chapter 12 puts the pieces together. Every chapter has at least two (Lean) exercises, and the first ones only ask the reader to change one line of a given proof. F1 has the longest appendix "How to read Lean" of all volumes; later volumes refer to it.

**Parts.** Part I Logic and proof (chapters 1 to 3). Part II Sets, functions and relations (chapters 4 to 6). Part III Numbers (chapters 7 to 9 and 11). Part IV Infinity and practice (chapters 10 and 12).

**F1.C1 Statements and connectives.** 36 pages.

- Sections:
  - 1.1 Statements and their truth values: what a mathematical statement is, and what it is not.
  - 1.2 Not, and, or: the connectives and their truth tables.
  - 1.3 If-then and if-and-only-if: the material implication, with the four cases of a promise, and why a false premise gives a true implication.
  - 1.4 Logical equivalence: De Morgan's laws, distributive laws, the contrapositive.
  - 1.5 Tautologies and valid arguments: modus ponens, modus tollens, chains of implications.
  - 1.6 A first look at Lean: a statement is written as a `Prop`, a proof is checked by the machine, and the reader learns to read the line `theorem name : statement := proof`.
- Statements: `def:statement`, `def:connective`, `def:implication`, `def:logical-equivalence`, `def:tautology`; `prop:de-morgan-logic`, `prop:contrapositive`, `prop:implication-as-or`.
- Figures (6): `f1-switches` (and and or as switches in series and in parallel); `f1-venn-connectives` (the truth sets of not, and, or, implies as four Venn diagrams); `f1-promise-cases` (the four cases of "if it rains, I take an umbrella"); `f1-equivalence-chain` (a chain of laws that turns p implies q into not q implies not p); `f1-argument-forms` (modus ponens and modus tollens as box diagrams); `f1-lean-anatomy` (the parts of a Lean theorem line, labelled).
- Exercises: ★ truth tables; translation of English sentences into symbols and back. ★★ equivalences proved by laws, not tables; the number of truth functions of n variables is 2 to the power 2^n. ★★★ every truth function is built from nand only; {not, and} is complete and {and, or} is not. ★★★★ knights and knaves puzzles (Smullyan, *What Is the Name of This Book?*, 1978). (Lean) state three equivalences of 1.4 as `Prop`s.
- Algorithms: `examples/F1/truthtable/`: a Go program that parses a formula and prints its truth table over all 2^n rows (`alg:truth-table`).
- Lean: module `Math3/F1/Ch01Statements.lean`. D7 does not apply: Lean's `Prop`, `Not`, `And`, `Or` and `Iff` are the book's notions. Mathlib names: `not_and_or`, `not_or`, `not_not`, `imp_iff_not_or`, `not_imp_not`, `Classical.em`.

**F1.C2 Quantifiers.** 28 pages.

- Sections:
  - 2.1 Predicates and their domains: open sentences, truth sets.
  - 2.2 For all and there exists, with examples over ℕ, ℤ and ℝ (the reals used here only as the school number line).
  - 2.3 Negation of quantified statements: the swap rule.
  - 2.4 Nested quantifiers and their order: ∃∀ against ∀∃, and the form of the definition of a limit as a preview of N1.
  - 2.5 Unique existence.
  - 2.6 Quantifiers in Lean: a proof of ∀ is a function, a proof of ∃ is a witness and a proof.
- Statements: `def:predicate`, `def:universal-quantifier`, `def:existential-quantifier`, `def:unique-existence`; `prop:negate-forall`, `prop:negate-exists`, `prop:exists-forall-implies-forall-exists`.
- Figures (7): `f1-truth-set` (a domain of dots with the truth set of a predicate shaded); `f1-quantifier-grid` (a grid of pairs x, y with the patterns of ∀x∃y and ∃y∀x); `f1-negation-swap` (the swap of ∀ and ∃ under not); `f1-quantifier-game` (a nested statement as a game of two players); `f1-limit-preview` (the band of width ε around a limit and the index N); `f1-unique-point` (a truth set with exactly one point); `f1-lean-forall` (∀ as a function from points to proofs).
- Exercises: ★ negations of statements in words and in symbols. ★★ the truth of nested statements over ℕ, ℤ and ℚ. ★★★ ∃∀ implies ∀∃, and a counterexample to the converse; uniqueness proofs. ★★★★ every formula has an equivalent prenex form (Enderton, *A Mathematical Introduction to Logic*, 2nd edition, 2001). (Lean) prove a negation with `push_neg`.
- Lean: module `Math3/F1/Ch02Quantifiers.lean`. Mathlib names: `Classical.not_forall`, `not_exists`, `ExistsUnique`.

**F1.C3 Proofs.** 26 pages.

- Sections:
  - 3.1 What a proof is: axioms, definitions, theorems, and the chain of reasons.
  - 3.2 Direct proof, with even and odd integers.
  - 3.3 Proof by contrapositive.
  - 3.4 Proof by contradiction: there is no rational number whose square is 2.
  - 3.5 Proof by cases and by exhaustion.
  - 3.6 Counterexamples: how to disprove a statement, with n² + n + 41.
  - 3.7 Proofs in Lean: `intro`, `exact`, `apply`, `rcases`, `by_contra`, on the results of 3.2 to 3.5.
- Statements: `def:even`, `def:odd`, `def:proof`; `thm:no-rational-square-two`, `prop:even-or-odd`, `prop:square-even-iff`, `prop:sum-of-odds-even`.
- Figures (8): `f1-proof-shapes` (direct, contrapositive, contradiction and cases as flow diagrams); `f1-even-odd-dots` (even numbers as pairs of dots, odd ones with one dot left); `f1-contrapositive-arrows`; `f1-square-diagonal` (the unit square and its diagonal); `f1-sqrt2-descent` (the descent proof: a smaller isosceles right triangle with integer sides inside a larger one); `f1-cases-tree`; `f1-euler-polynomial` (the values of n² + n + 41 for n from 0 to 40, prime until n = 40); `f1-lean-goal-view` (the goal and the hypotheses in the Lean infoview).
- Exercises: ★ parity facts; the square of an odd number is odd. ★★ no rational square roots of 3 and of 6; no positive integers a, b with 2^a = 3^b. ★★★ √2 + √3 is not rational; the product of four consecutive integers plus one is a square. ★★★★ there are irrational numbers a and b with a^b rational, by the two-case proof (Jarden, 1953). (Lean) parity proofs with `omega` and with `rcases`.
- Lean: module `Math3/F1/Ch03Proofs.lean`. The book's theorem `thm:no-rational-square-two` is `¬ ∃ q : ℚ, q ^ 2 = 2`, proved in `Math3.F1` by the parity argument, with a bridge remark to `irrational_sqrt_two`. Mathlib names: `Even`, `Odd`, `Nat.even_or_odd`, `Int.even_or_odd`, `irrational_sqrt_two`, `Nat.Prime.irrational_sqrt`, `Classical.byContradiction`.

**F1.C4 Sets.** 25 pages.

- Sections:
  - 4.1 Sets, elements and the notation {x | P x}.
  - 4.2 Subsets and equality: the principle of extensionality.
  - 4.3 Union, intersection, difference, complement.
  - 4.4 The laws of set algebra, proved by element chasing.
  - 4.5 Indexed families of sets, their unions and intersections.
  - 4.6 The power set and the Cartesian product.
  - 4.7 Russell's paradox, and why the book and Lean give each set a type (pointer to F3).
- Statements: `def:set`, `def:subset`, `def:union`, `def:intersection`, `def:set-difference`, `def:complement`, `def:indexed-union`, `def:power-set`, `def:cartesian-product`; `prop:extensionality`, `thm:de-morgan-sets`, `prop:distributive-sets`, `thm:russell`.
- Figures (8): `f1-venn-two`; `f1-venn-three` (with its eight regions numbered); `f1-de-morgan-sets`; `f1-indexed-union` (the intervals (1/n, 1] and their union (0, 1]); `f1-indexed-intersection` (the intervals (0, 1/n) and their empty intersection); `f1-power-set-cube` (the eight subsets of {1, 2, 3} as the corners of a cube); `f1-product-grid` (A × B as a grid of pairs); `f1-russell-table` (the diagonal of the membership table, flipped).
- Exercises: ★ compute unions, intersections, power sets. ★★ prove set laws by element chasing; A ⊆ B iff A ∪ B = B. ★★★ the symmetric difference is associative; unions and intersections of the intervals of a family. ★★★★ there is no set of all sets, from Russell's argument in the form of Cantor (Russell, letter to Frege, 1902). (Lean) `Set.ext` proofs of two laws.
- Lean: module `Math3/F1/Ch04Sets.lean`. D7 does not apply: Mathlib's `Set α` is the book's set of elements of a type, and 4.7 explains the type. `thm:russell` is proved in `Math3.F1` in the form `¬ ∃ R, ∀ x, r x R ↔ ¬ r x x` for any relation `r`. Mathlib names: `Set`, `Set.ext`, `Set.subset_def`, `Set.union_comm`, `Set.compl_union`, `Set.iUnion`, `Set.iInter`, `Set.powerset`, `Set.prod`.

**F1.C5 Functions.** 28 pages.

- Sections:
  - 5.1 Functions as rules and as graphs; domain, codomain, range.
  - 5.2 Image and preimage of a set.
  - 5.3 Composition.
  - 5.4 Injective, surjective and bijective functions.
  - 5.5 Inverses: a function has an inverse if and only if it is bijective; left and right inverses.
  - 5.6 Sequences and families as functions on ℕ and on index sets.
  - 5.7 Functions in Lean: types of functions, `Function.Injective`, and a Lean proof that a composition of injections is an injection.
- Statements: `def:function`, `def:graph-of-function`, `def:image`, `def:preimage`, `def:composition`, `def:injective`, `def:surjective`, `def:bijective`, `def:inverse-function`, `def:left-inverse`, `def:sequence`; `thm:bijective-iff-inverse`, `prop:comp-injective`, `prop:comp-surjective`, `prop:left-inverse-injective`, `prop:preimage-laws`.
- Figures (9): `f1-arrow-diagram`; `f1-function-graph` (the graph of x ↦ x² in the plane); `f1-not-a-function` (a vertical line that meets a curve twice); `f1-image-preimage`; `f1-composition-chain`; `f1-injective-surjective` (four arrow diagrams: neither, injective, surjective, bijective); `f1-inverse-mirror` (the graph of a function and of its inverse, mirrored in y = x); `f1-left-right-inverse`; `f1-sequence-function` (a sequence as points over ℕ).
- Exercises: ★ decide if given maps are injective or surjective. ★★ f(A ∩ B) ⊆ f(A) ∩ f(B), with equality for all A, B iff f is injective; preimages preserve all set operations. ★★★ each surjection has a right inverse (and this uses choice); g ∘ f injective implies f injective. ★★★★ there is no function f from ℕ to ℕ with f(f(n)) = n + 1987 (IMO 1987, Problem 4). (Lean) composition of surjections.
- Lean: module `Math3/F1/Ch05Functions.lean`. D7 does not apply: Mathlib's definitions are the book's. Mathlib names: `Function.Injective`, `Function.Surjective`, `Function.Bijective`, `Function.Injective.comp`, `Function.LeftInverse`, `Function.LeftInverse.injective`, `Function.RightInverse.surjective`, `Function.bijective_iff_has_inverse`, `Function.invFun`, `Set.image`, `Set.preimage`, `Set.image_preimage_subset`, `Equiv`.

**F1.C6 Relations, equivalence and order.** 28 pages.

- Sections:
  - 6.1 Relations as sets of pairs, as tables and as directed graphs.
  - 6.2 Reflexive, symmetric, antisymmetric and transitive relations.
  - 6.3 Equivalence relations and equivalence classes.
  - 6.4 Partitions, and the theorem that equivalence relations and partitions are the same data.
  - 6.5 Quotient sets and well-defined functions on them: congruence classes, and the integers built from pairs of natural numbers.
  - 6.6 Partial and total orders; Hasse diagrams.
  - 6.7 Upper bounds, least upper bounds, maximal and greatest elements (the home of the least upper bound; N1 uses it for ℝ).
- Statements: `def:relation`, `def:reflexive`, `def:symmetric`, `def:antisymmetric`, `def:transitive`, `def:equivalence-relation`, `def:equivalence-class`, `def:partition`, `def:quotient-set`, `def:partial-order`, `def:total-order`, `def:upper-bound`, `def:least-upper-bound`; `thm:equivalence-partition`, `prop:well-defined-quotient-map`, `prop:lub-unique`, `prop:int-from-pairs`.
- Figures (9): `f1-relation-grid` (a relation as a 0 and 1 table); `f1-relation-digraph`; `f1-relation-properties` (one small digraph for each property); `f1-equivalence-classes` (a set cut into classes); `f1-clock-mod-12`; `f1-int-from-pairs` (the lattice ℕ × ℕ with each diagonal line one integer); `f1-hasse-divisors-12`; `f1-hasse-subsets` (the subsets of {1, 2, 3} ordered by inclusion); `f1-upper-bounds` (a set on a line, its upper bounds and the least one).
- Exercises: ★ test the properties of given relations. ★★ there are five equivalence relations on a set of three elements; the classes of a congruence. ★★★ the rationals as a quotient of pairs (a, b) with b ≠ 0, and the proof that addition is well defined; a maximal element that is not greatest. ★★★★ each partial order on a finite set extends to a total order, and the statement for all sets (Szpilrajn, 1930). (Lean) prove that a given relation is an equivalence.
- Lean: module `Math3/F1/Ch06Relations.lean`. D7 applies to the integers from pairs: the book defines `Math3.F1.IntPair` as the quotient of `ℕ × ℕ` by (a, b) ~ (c, d) iff a + d = b + c, with addition, and the bridge `Math3.F1.intPairEquiv : IntPair ≃ ℤ` (`@[book_bridge "def:int-pair"]`). Mathlib names: `Equivalence`, `Setoid`, `Quotient`, `Quotient.mk`, `Quotient.sound`, `Quotient.exact`, `PartialOrder`, `LinearOrder`, `upperBounds`, `IsLUB`, `IsLUB.unique`.

**F1.C7 Induction and recursion.** 30 pages.

- Sections:
  - 7.1 The natural numbers and the principle of induction; the book's ℕ contains 0, stated once here for all volumes.
  - 7.2 Proofs by induction: sums, inequalities, divisibility.
  - 7.3 Strong induction.
  - 7.4 The well-ordering principle and its equivalence with induction.
  - 7.5 Recursive definitions: sum and product notation, powers, the factorial, the Fibonacci numbers.
  - 7.6 Binomial coefficients by Pascal's rule, and the binomial theorem.
  - 7.7 Induction in Lean: the tactic `induction` and the shape of its two goals.
- Statements: `def:natural-numbers`, `def:sum-notation`, `def:product-notation`, `def:factorial`, `def:fibonacci`, `def:binomial-coefficient`; `thm:induction`, `thm:strong-induction`, `thm:well-ordering`, `thm:binomial-theorem`, `prop:gauss-sum`, `prop:finite-geometric-sum`, `prop:bernoulli-inequality`.
- Figures (9): `f1-dominoes`; `f1-gauss-staircase` (two staircases that make a rectangle, for 1 + 2 + ... + n); `f1-odd-squares` (L-shapes that make squares, for the sum of odd numbers); `f1-strong-induction-ladder`; `f1-least-element`; `f1-pascal-triangle`; `f1-tromino-tiling` (a 2^n by 2^n board less one square, tiled by L-trominoes); `f1-fibonacci-squares`; `f1-horses-flaw` (the step from one horse to two in the false proof that all horses have one color).
- Exercises: ★ closed forms of sums by induction. ★★ 2^n > n² for n ≥ 5; Bernoulli's inequality; each n ≥ 2 is a product of primes (strong induction). ★★★ the tromino tiling; the stamps of 3 and 5 cents give each amount from 8 on; Fibonacci identities. ★★★★ the inequality of arithmetic and geometric means by Cauchy's forward and backward induction (Cauchy, *Cours d'analyse*, 1821). (Lean) induction proofs of the Gauss sum and the geometric sum.
- Algorithms: `examples/F1/recursion/`: factorial, Fibonacci by recursion and by iteration, and Pascal's triangle, with a count of calls that shows the cost of naive recursion (`alg:fib-iter`).
- Lean: module `Math3/F1/Ch07Induction.lean`. D7 does not apply: `Nat.choose` is defined by Pascal's rule, as in the book. Mathlib names: `Nat.rec`, `Nat.le_induction`, `Nat.strong_induction_on`, `Nat.find`, `Nat.find_spec`, `Nat.find_min`, `WellFounded.induction`, `Finset.sum_range_succ`, `Finset.sum_range_id_mul_two`, `geom_sum_eq`, `Nat.factorial`, `Nat.fib`, `Nat.fib_add_two`, `Nat.choose`, `Nat.choose_succ_succ`, `add_pow`.

**F1.C8 The integers and division.** 27 pages.

- Sections:
  - 8.1 The integers: the rules of arithmetic and of order, listed as the axioms that the book uses.
  - 8.2 Divisibility and its rules.
  - 8.3 The division algorithm, proved from well-ordering.
  - 8.4 The greatest common divisor and Euclid's algorithm, with a proof that it stops and is correct.
  - 8.5 Bézout's identity and the extended algorithm.
  - 8.6 Representation in base b.
- Statements: `def:divides`, `def:gcd`, `def:lcm`, `def:coprime`, `def:base-representation`; `thm:division-algorithm`, `thm:euclid-algorithm`, `thm:bezout`, `prop:gcd-times-lcm`, `prop:base-representation-unique`.
- Figures (8): `f1-division-line` (a = qb + r on the number line); `f1-euclid-rectangle` (a 21 by 13 rectangle cut into squares); `f1-euclid-table` (the steps of the algorithm for 252 and 198); `f1-bezout-line` (the line ax + by = d through lattice points); `f1-divisor-lattice-60`; `f1-base-two-blocks`; `f1-visible-points` (the lattice points with coprime coordinates); `f1-gcd-steps-cost` (the number of steps of Euclid's algorithm for all pairs up to 100, with the Fibonacci worst cases marked).
- Exercises: ★ gcd and Bézout coefficients by hand. ★★ gcd(a, b) · lcm(a, b) = ab; consecutive Fibonacci numbers are coprime. ★★★ the number of steps of Euclid's algorithm is at most about 5 times the number of decimal digits of the smaller number (Lamé); all solutions of ax + by = c. ★★★★ the Frobenius number of two coprime integers is ab − a − b (Sylvester, 1884). (Compute) the step counts of `f1-gcd-steps-cost`. (Lean) the division algorithm on ℤ.
- Algorithms: `examples/F1/euclid/`: gcd and the extended algorithm (`alg:euclid`, `alg:extended-euclid`); `examples/F1/base/`: conversion between bases.
- Lean: module `Math3/F1/Ch08Division.lean`. D7 applies to Euclid's algorithm: the book defines `Math3.F1.euclidGcd : ℕ → ℕ → ℕ` by the recursion of the text, with a termination proof, and the bridge `euclidGcd_eq_gcd` to `Nat.gcd`. Mathlib names: `Int.ediv_emod_unique`, `Int.emod_nonneg`, `Int.emod_lt_of_pos`, `Nat.div_add_mod`, `Nat.gcd`, `Int.gcd`, `Nat.gcd_rec`, `Nat.gcd_comm`, `Nat.lcm`, `Nat.gcd_mul_lcm`, `Nat.xgcd`, `Nat.gcd_eq_gcd_ab`, `Int.gcd_eq_gcd_ab`, `Nat.Coprime`, `Nat.digits`, `Nat.ofDigits_digits`, `Nat.digits_lt_base`.

**F1.C9 Primes and congruences.** 27 pages.

- Sections:
  - 9.1 Primes and Euclid's lemma.
  - 9.2 There are infinitely many primes.
  - 9.3 The fundamental theorem of arithmetic: existence and uniqueness of the factorization.
  - 9.4 Congruences and arithmetic modulo n; the residue classes as a quotient (recall of chapter 6).
  - 9.5 Inverses modulo n, Fermat's little theorem and Euler's theorem.
  - 9.6 The Chinese remainder theorem.
  - 9.7 RSA with small numbers, as an application.
- Statements: `def:prime`, `def:congruence`, `def:residue-class`, `def:euler-phi`; `thm:euclid-lemma`, `thm:infinitely-many-primes`, `thm:fundamental-theorem-arithmetic`, `thm:fermat-little`, `thm:chinese-remainder`; `prop:euler-theorem`, `prop:inverse-mod-n`.
- Figures (8): `f1-sieve-100` (the sieve of Eratosthenes on 1 to 100); `f1-factor-tree-360`; `f1-clock-mod-7`; `f1-multiplication-mod-7` (the table, with each row a permutation); `f1-units-mod-10` (only the classes coprime to 10 have inverses); `f1-necklaces` (necklaces of p beads in a colors, for the counting proof of Fermat's theorem); `f1-crt-grid` (n mod 15 walks the grid ℤ/3 × ℤ/5); `f1-rsa-flow`.
- Exercises: ★ computations mod n; last digits of powers. ★★ n⁵ ≡ n mod 30; infinitely many primes of the form 4k + 3; divisibility tests by 3, 9 and 11. ★★★ Wilson's theorem; the number of divisors from the factorization. ★★★★ each prime p ≡ 1 mod 4 is a sum of two squares, by the involution proof (Zagier, "A one-sentence proof that every prime p ≡ 1 (mod 4) is a sum of two squares", 1990). (Compute) a toy RSA round trip. (Lean) Euclid's proof of infinitely many primes, step by step.
- Algorithms: `examples/F1/sieve/` (`alg:sieve`); `examples/F1/modpow/`: square and multiply (`alg:modpow`); `examples/F1/crt/`; `examples/F1/rsa/` (a toy, with a warning that real keys need other care).
- Lean: module `Math3/F1/Ch09Primes.lean`. D7 applies to congruence: the book defines `Math3.F1.Congr (n a b : ℤ) : Prop := n ∣ b - a`, with the bridge `congr_iff_modEq` to `Int.ModEq` by `Int.modEq_iff_dvd`. Mathlib names: `Nat.Prime`, `Nat.prime_def_lt`, `Nat.Prime.two_le`, `Nat.Prime.dvd_mul`, `Int.Prime.dvd_mul`, `Nat.minFac_prime`, `Nat.exists_infinite_primes`, `Nat.primeFactorsList`, `Nat.prod_primeFactorsList`, `Nat.primeFactorsList_unique`, `Nat.ModEq`, `Int.ModEq`, `Nat.ModEq.add`, `Nat.ModEq.mul`, `Nat.ModEq.pow`, `ZMod`, `ZMod.pow_card_sub_one_eq_one`, `Int.ModEq.pow_card_sub_one_eq_one`, `Nat.totient`, `Nat.ModEq.pow_totient`, `Nat.chineseRemainder`, `ZMod.chineseRemainder`.

**F1.C10 Cardinality.** 30 pages.

- Sections:
  - 10.1 Same size: two sets with a bijection between them.
  - 10.2 Finite sets: the size of a finite set is well defined, because there is no injection from n + 1 elements into n (the form of the pigeonhole principle that D1 builds on).
  - 10.3 Countable sets: ℕ × ℕ, ℤ and ℚ.
  - 10.4 Unions and products of countable sets, and where countable choice enters.
  - 10.5 Cantor's diagonal argument: the set of 0 and 1 sequences is uncountable (the uncountability of ℝ is in N1).
  - 10.6 Cantor's theorem: no surjection from a set onto its power set.
  - 10.7 The Schröder-Bernstein theorem.
  - 10.8 A look ahead: the continuum hypothesis and the axiom of choice, with pointers to F3.
- Statements: `def:equinumerous`, `def:finite-set`, `def:cardinality-finite`, `def:countable`, `def:uncountable`; `thm:no-injection-succ`, `thm:rationals-countable`, `thm:cantor-diagonal`, `thm:cantor-power-set`, `thm:schroeder-bernstein`.
- Figures (9): `f1-hilbert-hotel`; `f1-pairing-zigzag` (the zigzag through ℕ × ℕ); `f1-rationals-grid` (the fractions p/q in a grid, the repeats crossed out); `f1-calkin-wilf-tree`; `f1-diagonal-table`; `f1-cantor-set-d` (the set of x not in f(x)); `f1-schroeder-bernstein-chains` (the chains of the proof); `f1-interval-to-line` (a bijection from (0, 1) onto the line, drawn by projection); `f1-cardinal-ladder` (ℕ, its power set, the power set of that).
- Exercises: ★ explicit bijections between ℕ and the even numbers, ℤ, ℕ × ℕ. ★★ a subset of a countable set is countable; the set of finite subsets of ℕ is countable. ★★★ [0, 1] and (0, 1) are equinumerous, by an explicit map; the set of all functions ℕ → ℕ is uncountable. ★★★★ the algebraic numbers are countable, so transcendental numbers exist (Cantor, 1874). (Compute) Cantor pairing and its inverse. (Lean) Cantor's theorem from `Function.cantor_surjective`, then by hand.
- Algorithms: `examples/F1/pairing/`: the Cantor pairing and its inverse (`alg:pairing`); `examples/F1/calkinwilf/`: a list of all positive rationals without repeats (`alg:calkin-wilf`).
- Lean: module `Math3/F1/Ch10Cardinality.lean`. D7 applies: the book defines `Math3.F1.Equinumerous (α β : Type*) : Prop := Nonempty (α ≃ β)` and `Math3.F1.IsCountableSet (s : Set α) : Prop` as "there is an injection from s into ℕ", with the bridge to `Set.Countable` by `Set.countable_iff_exists_injective`. Mathlib names: `Equiv`, `Fintype.card`, `Fintype.card_fin`, `Fintype.card_congr`, `Nat.card`, `Set.Finite`, `Set.Infinite`, `Fintype.exists_ne_map_eq_of_card_lt`, `Countable`, `Set.Countable`, `Set.Countable.union`, `Set.countable_iUnion`, `Nat.pair`, `Nat.unpair`, `Nat.pair_unpair`, `Denumerable`, `Uncountable`, `Function.cantor_surjective`, `Function.cantor_injective`, `Cardinal.cantor`, `Cardinal.mk_set`, `Function.Embedding.schroeder_bernstein`.

**F1.C11 From ℕ to ℚ.** 20 pages.

- Sections:
  - 11.1 The Peano axioms and the recursion theorem.
  - 11.2 Addition, multiplication and order on ℕ, defined by recursion and proved by induction.
  - 11.3 The integers as a quotient (recall of chapter 6) and their order.
  - 11.4 The rationals as a quotient of pairs, with the field operations.
  - 11.5 The gaps in ℚ: the set of rationals with square less than 2 has no least upper bound in ℚ.
  - 11.6 What the real numbers must do: a preview of N1, chapter 1, which is the home of the real numbers.
- Statements: `def:peano-system`, `def:rat-pair`; `thm:recursion-theorem`, `prop:nat-add-comm`, `prop:rat-pair-field-ops`, `prop:rationals-gap`.
- Figures (6): `f1-peano-chain` (0 and the arrows of the successor); `f1-addition-recursion`; `f1-rational-lines` (each rational as a line through the origin and a lattice point); `f1-rationals-gap` (the rationals with square below 2, crowding at a point that is not rational); `f1-number-towers` (ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ, with what each step adds); `f1-decimal-expansion` (the decimals of 1/7 as a cycle of remainders).
- Exercises: ★ addition is associative, from the axioms. ★★ multiplication is commutative; the order on ℤ from pairs is well defined. ★★★ a rational has a decimal expansion that repeats, and conversely; ℚ has no least upper bound for the set of prop:rationals-gap. ★★★★ the Peano axioms determine ℕ up to a unique isomorphism (Dedekind, *Was sind und was sollen die Zahlen?*, 1888). (Lean) addition on a home-made `MyNat` type.
- Lean: module `Math3/F1/Ch11NumberSystems.lean`. D7 applies: the book defines `Math3.F1.MyNat` (the Peano type of the text) with the bridge `myNatEquiv : MyNat ≃ ℕ` that respects addition and multiplication, and `Math3.F1.RatPair`, the quotient of pairs, with the bridge `ratPairEquiv : RatPair ≃ ℚ`. `prop:rationals-gap` is proved in `Math3.F1`. Mathlib names: `Nat.rec`, `Nat.add_succ`, `Quotient`, `Rat`, `Rat.num_div_den`, `IsLUB`.

**F1.C12 Reading and writing proofs, with Lean.** 25 pages.

- Sections:
  - 12.1 How to read a proof: find the goal, find the plan, check each step, test on an example.
  - 12.2 How to write a proof: the order of a proof, the words (let, suppose, then, hence, so), notation, the right level of detail.
  - 12.3 The common faults: a converse in place of the statement, a hidden case, a quantifier in the wrong order, a division by zero, circular use of the result.
  - 12.4 From a written proof to a Lean proof: `intro`, `apply`, `exact`, `rw`, `simp`, `induction`, `rcases`, `use`, `constructor`, `omega`, `decide`.
  - 12.5 How to find a lemma: `exact?`, `apply?` and the Mathlib documentation.
  - 12.6 What Lean checks and what it does not: a proof is checked, the match of the statement with the intent is not.
- Statements: this chapter has few formal statements; it works on statements of chapters 3 to 10. `def:tactic` (informal; tied with `{lean="none: a tactic is not a declaration"}`).
- Figures (7): `f1-proof-outline` (a proof as a tree of goals); `f1-lean-infoview` (the infoview at three moments of a proof); `f1-tactic-goals` (how `intro`, `apply` and `rcases` change the goal); `f1-draft-and-final` (a first draft of a proof beside the final text); `f1-fault-gallery` (five wrong proofs, each fault marked); `f1-mathlib-search` (the path from a statement to a Mathlib lemma); `f1-statement-intent` (a true Lean theorem whose statement says less than its name suggests).
- Exercises: ★ find the fault in a given proof. ★★ rewrite a poor proof in good form. ★★★ formalize in Lean three theorems of chapters 7 to 9 from a given statement. ★★★★ a formal proof of the infinitude of primes without Mathlib's lemma (Euclid, *Elements*, Book IX, Proposition 20). Most exercises of this chapter are (Lean).
- Lean: module `Math3/F1/Ch12Practice.lean`; the exercises go to `Math3.Exercises.F1` with `sorry` and their solutions to `Math3.Solutions.F1` (D6). The appendix "How to read Lean" of F1 is the reference for all later volumes.

Budget change (2026-12-21, tamnd/math3-handbook#2507). Planned figures, exercises and proofs exceed the first estimate; trims done in tamnd/math3-handbook#2601 and #2621. The last build has 407 pages, 393 of them without the Lean boxes. The trims cut 835 units, about 1.6 pages at 530 units a page, so the volume now takes about 391.3 pages, and the volume budget goes from 350 to 363 pages (391.3 / 1.08, rounded up). Chapter 1, which uses 29.1 pages, goes from 40 to 36, and Chapter 2, which uses 23.2, from 30 to 28. Chapter 4 (26.0 pages) goes from 24 to 25, Chapter 7 (32.0) from 28 to 30, Chapter 8 (28.5) from 26 to 27, Chapter 9 (28.2) from 26 to 27 and Chapter 12 (26.0) from 24 to 25, so that each is within 8 percent of its budget. The chapter budgets still sum to 348 pages, and the apparatus room is the other 15. Earlier changes had moved the chapter budgets away from the entries above; the entries of the chapters changed here give the new budgets.

## 3. N1 Calculus

**Place in the map.** Code N1, shelf N (analysis), undergraduate, year 1. Prerequisites in the roadmap: F1. The text uses the language of F1 (sets, functions, quantifiers, induction, least upper bounds in an order) and refers to its homes there; `volumes.json` gives the edge N1 → F1 for the same reason. Budget 550 pages, 17 chapters. N1 is the home of the real numbers for the whole book (D5).

**The reader and the outcome.** The reader has met derivatives and integrals at school as rules, perhaps, and has read F1 or knows its content. At the end the reader can: state the axioms of the real numbers and prove from them the facts of the school number line; prove limits with ε and N and with ε and δ; prove and use the intermediate value theorem, the extreme value theorem, the mean value theorem and Taylor's theorem with a remainder; define the Riemann integral and prove the fundamental theorem of calculus; test series for convergence and handle power series; define exp, log, sin, cos and π from series and prove their properties; solve the first differential equations and know when a solution exists and is unique; and compute: find roots by bisection and Newton's method, integrate by the trapezoidal and Simpson rules, with error bounds that the reader can prove.

**How the elementary functions enter.** The book defines exp, log, sin and cos in chapter 16, from power series. Chapters 2 to 15 use them only in examples and exercises, each marked with a reference to chapter 16, and no theorem before chapter 16 depends on them. The reader sees the functions early and their honest definition once.

**Parts.** Part I The real numbers and limits (chapters 1 to 6). Part II Derivatives (chapters 7 to 9). Part III Integrals (chapters 10 to 13). Part IV Series of functions and the elementary functions (chapters 14 to 16). Part V A first look at differential equations (chapter 17).

**N1.C1 The real numbers.** 30 pages.

- Sections:
  - 1.1 Why the rationals are not enough (recall of F1, chapter 11).
  - 1.2 The axioms of an ordered field, and the rules of inequalities and absolute value that follow; the triangle inequality.
  - 1.3 The completeness axiom: each nonempty set that is bounded above has a least upper bound.
  - 1.4 The Archimedean property, integer parts, and the density of ℚ in ℝ.
  - 1.5 Square roots and n-th roots exist.
  - 1.6 Intervals and the nested interval property.
  - 1.7 ℝ is uncountable (recall of F1, chapter 10).
  - 1.8 Two constructions of ℝ in outline, by Dedekind cuts and by Cauchy sequences, and the statement that a complete ordered field is unique up to a unique isomorphism.
- Statements: `def:ordered-field`, `def:absolute-value`, `def:bounded-above`, `def:supremum`, `def:infimum`, `def:complete-ordered-field`, `def:real-numbers`, `def:interval`; `thm:triangle-inequality`, `thm:archimedean`, `thm:rationals-dense`, `thm:nth-root-exists`, `thm:reals-uncountable`; `prop:nested-intervals`, `prop:complete-ordered-field-unique`.
- Figures (9): `n1-number-line` (ℕ, ℤ, ℚ and the gaps of ℚ); `n1-abs-distance` (|x − y| as a distance); `n1-triangle-inequality`; `n1-sup-inf` (a bounded set, its upper bounds and its supremum); `n1-sup-approx` (for each ε an element of the set within ε of the supremum); `n1-archimedes` (copies of a small length that pass a large one); `n1-rational-between` (a rational between two reals, with the grid of step 1/n); `n1-nested-intervals`; `n1-dedekind-cut` (a cut of ℚ into two rays).
- Exercises: ★ inequalities with absolute values; sup and inf of given sets. ★★ sup(A + B) = sup A + sup B; the irrationals are dense; |x| − |y| ≤ |x − y|. ★★★ the nested interval property implies completeness when the Archimedean property holds; ℝ is uncountable by nested intervals. ★★★★ the construction of ℝ by Dedekind cuts, checked axiom by axiom (Rudin, *Principles of Mathematical Analysis*, 3rd edition, 1976, appendix to chapter 1). (Compute) √2 to 30 digits by bisection on rationals. (Lean) the density of ℚ from `exists_rat_btwn`.
- Algorithms: `examples/N1/bisection/`: bisection on exact rationals (`math/big.Rat`) for √2, with the interval printed at each step (`alg:bisection-sqrt`).
- Lean: module `Math3/N1/Ch01Reals.lean`. D7 applies to the axioms: the book states the complete ordered field axioms as a structure `Math3.N1.CompleteOrderedFieldAxioms` and proves that `ℝ` of Mathlib satisfies them; the uniqueness of `prop:complete-ordered-field-unique` maps to `ConditionallyCompleteLinearOrderedField.inducedOrderRingIso`. Mathlib's ℝ is built from Cauchy sequences (`Real.mk`, `CauSeq.Completion.Cauchy`), and 1.8 says so. Mathlib names: `abs_sub_abs_le_abs_sub`, `abs_add_le`, `Real.exists_isLUB`, `Real.isLUB_sSup`, `Real.sSup_le`, `csSup_le`, `le_csSup`, `exists_lt_of_lt_csSup`, `Archimedean`, `Real.instArchimedean`, `exists_nat_gt`, `exists_floor`, `Int.floor_le`, `Int.lt_floor_add_one`, `exists_rat_btwn`, `Real.sqrt`, `Real.sq_sqrt`, `Cardinal.not_countable_real`, `Cardinal.mk_real`.

**N1.C2 Sequences and limits.** 29 pages.

- Sections:
  - 2.1 Sequences of real numbers.
  - 2.2 The definition of a limit with ε and N, read as a game (recall of F1, chapter 2).
  - 2.3 Uniqueness of the limit; convergent sequences are bounded.
  - 2.4 The algebra of limits: sums, products, quotients.
  - 2.5 Limits and order: the squeeze theorem.
  - 2.6 Standard limits: 1/n, r^n for |r| < 1, n^(1/n), n^k / r^n.
  - 2.7 Divergence to infinity.
- Statements: `def:sequence-limit`, `def:convergent-sequence`, `def:bounded-sequence`, `def:tends-to-infinity`; `thm:limit-unique`, `thm:limit-algebra`, `thm:squeeze`, `prop:convergent-bounded`, `prop:geometric-sequence-limit`, `prop:limit-preserves-le`.
- Figures (9): `n1-sequence-plot` (a sequence as points over ℕ); `n1-epsilon-band` (the band of width 2ε around L and the index N after which all points stay inside); `n1-epsilon-game`; `n1-limit-unique` (two disjoint bands, which a sequence cannot both enter); `n1-bounded-sequence`; `n1-squeeze`; `n1-geometric-sequences` (r^n for r = 0.5, −0.8, 1.1); `n1-nth-root-n` (n^(1/n) tending to 1); `n1-divergent-gallery` (oscillating, unbounded and tending to infinity).
- Exercises: ★ limits of rational expressions in n, proved from the definition. ★★ if a_n → L then the averages tend to L; √(n + 1) − √n → 0. ★★★ the limit of n^(1/n); a recursive sequence of square roots converges to the golden ratio. ★★★★ for x_1 in (0, π) and x_{n+1} = sin x_n, n x_n² → 3 (Pólya and Szegő, *Problems and Theorems in Analysis I*, 1972). (Compute) the first 50 terms of the examples, and the index N for given ε. (Lean) a limit from the definition with `Metric.tendsto_atTop`.
- Lean: module `Math3/N1/Ch02Sequences.lean`. D7 applies: `Math3.N1.SeqLim (a : ℕ → ℝ) (L : ℝ) : Prop := ∀ ε > 0, ∃ N, ∀ n ≥ N, |a n - L| < ε`, with the bridge `seqLim_iff_tendsto : SeqLim a L ↔ Tendsto a atTop (𝓝 L)` by `Metric.tendsto_atTop`. From then on the chapter uses Mathlib's filters behind the book's notation. Mathlib names: `Filter.Tendsto`, `Metric.tendsto_atTop`, `tendsto_nhds_unique`, `Filter.Tendsto.add`, `Filter.Tendsto.mul`, `Filter.Tendsto.div`, `Filter.Tendsto.const_mul`, `tendsto_of_tendsto_of_tendsto_of_le_of_le`, `squeeze_zero`, `tendsto_inv_atTop_zero`, `tendsto_one_div_add_atTop_nhds_zero_nat`, `tendsto_pow_atTop_nhds_zero_of_lt_one`, `tendsto_const_div_atTop_nhds_zero_nat`.

**N1.C3 Completeness at work.** 24 pages.

- Sections:
  - 3.1 Monotone sequences: a bounded monotone sequence converges.
  - 3.2 The number e as the limit of (1 + 1/n)^n, by monotonicity (its link with exp waits for chapter 16).
  - 3.3 Subsequences and the Bolzano-Weierstrass theorem.
  - 3.4 Cauchy sequences, and the theorem that a sequence of reals converges if and only if it is Cauchy.
  - 3.5 Limit superior and limit inferior.
- Statements: `def:monotone-sequence`, `def:subsequence`, `def:cauchy-sequence`, `def:limsup`, `def:liminf`, `def:euler-number`; `thm:monotone-convergence`, `thm:bolzano-weierstrass`, `thm:cauchy-criterion`; `prop:e-limit-exists`, `prop:limsup-characterization`.
- Figures (8): `n1-monotone-bounded` (an increasing sequence below its supremum); `n1-e-sequence` ((1 + 1/n)^n and (1 + 1/n)^(n+1) closing in on e); `n1-subsequence`; `n1-bisection-bw` (the halving of intervals in the proof of Bolzano-Weierstrass); `n1-peak-points` (the peak points of a sequence, for the monotone subsequence lemma); `n1-cauchy-tail` (the tail of a Cauchy sequence inside a short interval); `n1-limsup-liminf` (the sup and inf of the tails); `n1-heron-iteration` (Heron's iteration for √2 as a monotone sequence).
- Exercises: ★ monotone recursive sequences. ★★ every sequence has a monotone subsequence; a contractive sequence is Cauchy. ★★★ limsup(a_n + b_n) ≤ limsup a_n + limsup b_n, with a strict example; the set of limits of subsequences is closed. ★★★★ the sequence sin n is dense in [−1, 1] (Kronecker, 1884; the proof uses the irrationality of π from chapter 16). (Compute) Heron's iteration with exact rationals. (Lean) Bolzano-Weierstrass from `tendsto_subseq_of_bounded`.
- Lean: module `Math3/N1/Ch03Completeness.lean`. Mathlib names: `tendsto_atTop_ciSup`, `tendsto_atTop_isLUB`, `Monotone.ge_of_tendsto`, `tendsto_subseq_of_bounded`, `CauchySeq`, `Metric.cauchySeq_iff`, `cauchySeq_tendsto_of_complete`, `Real.instCompleteSpace`, `cauchySeq_of_le_geometric`, `Filter.limsup`. D7 applies to the Cauchy property with the book's `Math3.N1.IsCauchySeq` in ε and N, bridged by `Metric.cauchySeq_iff`.

**N1.C4 Series of numbers.** 28 pages.

- Sections:
  - 4.1 Series as sequences of partial sums; the geometric series.
  - 4.2 The terms of a convergent series tend to 0; the harmonic series diverges.
  - 4.3 Series of nonnegative terms: comparison, limit comparison, condensation, the p-series.
  - 4.4 The ratio and root tests.
  - 4.5 Alternating series and Leibniz's test.
  - 4.6 Absolute and conditional convergence; rearrangements and Riemann's theorem.
  - 4.7 The Cauchy product of two absolutely convergent series.
- Statements: `def:series`, `def:partial-sum`, `def:series-converges`, `def:absolute-convergence`, `def:conditional-convergence`, `def:rearrangement`, `def:cauchy-product`; `thm:comparison-test`, `thm:ratio-test`, `thm:alternating-series-test`, `thm:riemann-rearrangement`, `thm:cauchy-product`; `prop:harmonic-diverges`, `prop:p-series`, `prop:absolute-implies-convergent`.
- Figures (9): `n1-partial-sums` (the partial sums of a series as a sequence); `n1-geometric-squares` (1/2 + 1/4 + ... filling a unit square); `n1-harmonic-blocks` (the blocks of the harmonic series that each pass 1/2); `n1-condensation`; `n1-ratio-test-cases`; `n1-alternating-zigzag` (the partial sums of an alternating series closing in from both sides); `n1-rearrangement` (a rearrangement of the alternating harmonic series that tends to 2); `n1-cauchy-product-grid` (the diagonals of the product grid); `n1-p-series-map` (convergence of the p-series by the value of p).
- Exercises: ★ test given series. ★★ the sum of 1/(n(n + 1)) by telescoping; condensation for the p-series. ★★★ a rearrangement of the alternating harmonic series that diverges; the root test is stronger than the ratio test. ★★★★ the sum of the reciprocals of the primes diverges (Euler, 1737; Erdős's counting proof, 1938). (Compute) partial sums with error bounds for alternating series. (Lean) the comparison test from `Summable.of_nonneg_of_le`.
- Algorithms: `examples/N1/series/`: partial sums with a proved error bound for alternating series and for series with a ratio bound (`alg:series-sum`).
- Lean: module `Math3/N1/Ch04Series.lean`. D7 applies, and the bridge is not an equality of notions. Mathlib's `Summable` and `HasSum` for real series are unconditional convergence, which is absolute convergence; the book's convergence is the convergence of the partial sums. The book defines `Math3.N1.SeriesConv (a : ℕ → ℝ) : Prop := ∃ L, Tendsto (fun n => ∑ i ∈ range n, a i) atTop (𝓝 L)` and proves two bridges: `summable_iff_seriesConv_abs` (Summable a ↔ SeriesConv |a|) and `seriesConv_of_summable`; conditional convergence stays in the book's notion. `thm:riemann-rearrangement` is not in Mathlib; it is proved in `Math3.N1` (target), else `def RiemannRearrangement : Prop`. Mathlib names: `Summable`, `HasSum`, `tsum`, `summable_geometric_of_lt_one`, `tsum_geometric_of_lt_one`, `hasSum_geometric_of_lt_one`, `Summable.tendsto_atTop_zero`, `Real.not_summable_natCast_inv`, `Real.not_summable_one_div_natCast`, `Real.summable_nat_rpow_inv`, `Real.summable_one_div_nat_pow`, `Summable.of_nonneg_of_le`, `summable_of_ratio_test_tendsto_lt_one`, `summable_of_ratio_norm_eventually_le`, `Antitone.tendsto_alternating_series_of_tendsto_zero`, `Antitone.cauchySeq_alternating_series_of_tendsto_zero`, `Summable.of_norm`, `summable_abs_iff`, `tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm`.

**N1.C5 Limits of functions and continuity.** 26 pages.

- Sections:
  - 5.1 The limit of a function at a point, with ε and δ; one-sided limits; limits at infinity.
  - 5.2 The sequential criterion: limits of functions through limits of sequences.
  - 5.3 The algebra of limits of functions.
  - 5.4 Continuity at a point and on a set; sums, products, quotients and compositions of continuous functions.
  - 5.5 Kinds of discontinuity; monotone functions have only jumps.
  - 5.6 A gallery: the Dirichlet function, Thomae's function, x sin(1/x).
- Statements: `def:function-limit`, `def:one-sided-limit`, `def:limit-at-infinity`, `def:continuous-at`, `def:continuous-on`, `def:jump-discontinuity`; `thm:sequential-criterion`, `thm:continuity-algebra`, `thm:composition-continuous`; `prop:monotone-discontinuities-countable`, `prop:polynomials-continuous`.
- Figures (8): `n1-epsilon-delta` (the boxes of width 2δ and height 2ε around a point of a graph); `n1-one-sided-limits`; `n1-limit-at-infinity`; `n1-continuity-failures` (a jump, a removable gap, an oscillation); `n1-composition-continuity`; `n1-dirichlet` (the Dirichlet function as two dotted lines); `n1-thomae` (Thomae's function, the "popcorn" graph); `n1-x-sin-inv-x` (x sin(1/x) between the lines ±x).
- Exercises: ★ limits from the definition for polynomials and rational functions. ★★ a function continuous at one point only; the sequential criterion in both directions. ★★★ a monotone function has at most countably many discontinuities; f continuous and f(x + y) = f(x) + f(y) imply f(x) = cx. ★★★★ Thomae's function is continuous at each irrational and discontinuous at each rational, and no function is continuous exactly at the rationals (Thomae, 1875; Volterra, 1881). (Lean) continuity of a polynomial from the rules.
- Lean: module `Math3/N1/Ch05Continuity.lean`. D7 applies: `Math3.N1.FunLim f a L` and `Math3.N1.ContAt f a` in ε and δ, bridged to `Tendsto f (𝓝[≠] a) (𝓝 L)` by `Metric.tendsto_nhdsWithin_nhds` and to `ContinuousAt` by `Metric.continuousAt_iff`. Mathlib names: `ContinuousAt`, `ContinuousOn`, `Continuous`, `tendsto_nhds_iff_seq_tendsto`, `Filter.Tendsto.comp`, `Continuous.add`, `Continuous.mul`, `Monotone.countable_not_continuousAt`.

**N1.C6 Continuous functions on intervals.** 26 pages.

- Sections:
  - 6.1 The intermediate value theorem, with the bisection proof.
  - 6.2 Roots of polynomials of odd degree; fixed points of maps of [a, b] into itself.
  - 6.3 The extreme value theorem.
  - 6.4 Uniform continuity, and the theorem that a continuous function on [a, b] is uniformly continuous.
  - 6.5 Continuous injective functions on intervals are strictly monotone, and their inverses are continuous.
- Statements: `def:uniformly-continuous`, `def:strictly-monotone`; `thm:intermediate-value`, `thm:extreme-value`, `thm:heine-cantor`, `thm:continuous-inverse`; `prop:odd-degree-root`, `prop:fixed-point-interval`.
- Figures (8): `n1-ivt` (a continuous graph that crosses a level line); `n1-ivt-bisection` (the halving steps of the proof); `n1-fixed-point-diagonal` (a graph from [0, 1] to [0, 1] crossing y = x); `n1-evt` (a maximum and a minimum on [a, b]); `n1-evt-failures` (no maximum on an open interval, or for an unbounded function); `n1-uniform-continuity` (one δ for all points, against 1/x near 0); `n1-monotone-inverse`; `n1-universal-chord` (a horizontal chord of length 1/2 of a graph with f(0) = f(1)).
- Exercises: ★ show that given equations have roots in given intervals. ★★ a continuous f from [0, 1] onto itself has a fixed point; √x is uniformly continuous on [0, ∞). ★★★ a continuous injective function on an interval is strictly monotone; there is no continuous function that takes each value exactly twice. ★★★★ the universal chord theorem: chords of length 1/n exist, and other lengths can fail (Lévy, 1934). (Compute) bisection for x³ − x − 1 with a proved bound on the error. (Lean) the IVT for a given polynomial from `intermediate_value_Icc`.
- Algorithms: `examples/N1/bisection/`: bisection for a continuous function in `float64`, with the stopping rule and the error bound (`alg:bisection`).
- Lean: module `Math3/N1/Ch06Intervals.lean`. The book's own continuity is bridged in chapter 5, so the theorems here are Mathlib's. Mathlib names: `intermediate_value_Icc`, `intermediate_value_Icc'`, `CompactIccSpace`, `IsCompact.exists_isMaxOn`, `IsCompact.exists_isMinOn`, `UniformContinuousOn`, `IsCompact.uniformContinuousOn_of_continuous`, `Continuous.strictMono_of_inj`.

**N1.C7 The derivative.** 28 pages.

- Sections:
  - 7.1 Tangent lines and rates of change; the derivative as the limit of difference quotients.
  - 7.2 The derivative as the best linear approximation: f(a + h) = f(a) + f'(a)h + o(h), which is the form N2 extends.
  - 7.3 Differentiable functions are continuous.
  - 7.4 The rules: sum, product, quotient, chain rule, with a full proof of the chain rule.
  - 7.5 The derivative of an inverse function.
  - 7.6 Higher derivatives and the classes C^k.
- Statements: `def:derivative`, `def:differentiable-at`, `def:differentiable-on`, `def:tangent-line`, `def:higher-derivative`, `def:class-ck`; `thm:differentiable-continuous`, `thm:derivative-rules`, `thm:chain-rule`, `thm:inverse-derivative`; `prop:power-rule`, `prop:linear-approximation`.
- Figures (9): `n1-secant-to-tangent` (secants through a point turning into the tangent); `n1-difference-quotient`; `n1-linear-approximation` (the graph and its tangent line, with the error o(h) shaded); `n1-corner` (|x| with no tangent at 0); `n1-product-rule-area` (the area of a rectangle with sides f and g growing); `n1-chain-rule-gears` (rates multiplied through two maps); `n1-inverse-derivative` (the tangent slopes of a function and its inverse, mirrored); `n1-derivative-graph` (a function and its derivative, stacked); `n1-ck-ladder` (x|x|, x²|x|: one more derivative at each step).
- Exercises: ★ derivatives from the definition. ★★ the derivative of x^n for n in ℤ; a differentiable function whose derivative is not continuous (x² sin(1/x)). ★★★ the chain rule with the "Carathéodory" form of differentiability; Leibniz's rule for the n-th derivative of a product. ★★★★ the points of continuity of a derivative are dense (Baire, 1899). (Lean) the product rule from `HasDerivAt.mul` for given functions.
- Lean: module `Math3/N1/Ch07Derivative.lean`. D7 applies: `Math3.N1.HasDeriv f a L : Prop := FunLim (fun h => (f (a + h) - f a) / h) 0 L`, bridged to `HasDerivAt f L a` by `hasDerivAt_iff_tendsto_slope`. Mathlib names: `HasDerivAt`, `deriv`, `HasDerivAt.continuousAt`, `HasDerivAt.add`, `HasDerivAt.mul`, `HasDerivAt.const_mul`, `HasDerivAt.div`, `HasDerivAt.inv`, `HasDerivAt.comp`, `hasDerivAt_pow`, `HasDerivAt.of_local_left_inverse`, `OpenPartialHomeomorph.hasDerivAt_symm`, `iteratedDeriv`, `ContDiff`.

**N1.C8 The mean value theorem.** 30 pages.

- Sections:
  - 8.1 Local extrema and Fermat's rule.
  - 8.2 Rolle's theorem.
  - 8.3 The mean value theorem, and Cauchy's form.
  - 8.4 Consequences: zero derivative means constant; the sign of the derivative and monotonicity; Lipschitz bounds.
  - 8.5 Darboux's theorem: derivatives have the intermediate value property.
  - 8.6 L'Hôpital's rule.
  - 8.7 Convex functions and the second derivative; Jensen's inequality for finite sums.
  - 8.8 Curve sketching as an application.
- Statements: `def:local-maximum`, `def:local-minimum`, `def:convex-function`; `thm:fermat-extremum`, `thm:rolle`, `thm:mean-value`, `thm:cauchy-mean-value`, `thm:lhopital`; `prop:zero-derivative-constant`, `prop:derivative-sign-monotone`, `prop:darboux`, `prop:convex-second-derivative`, `prop:jensen-finite`.
- Figures (9): `n1-fermat-rule` (horizontal tangents at a maximum and a minimum); `n1-rolle`; `n1-mvt-slope` (a tangent parallel to the chord); `n1-cauchy-mvt` (a parametric curve and a tangent parallel to its chord); `n1-monotone-sign`; `n1-lhopital` (two functions through 0 and their ratio near 0); `n1-convex-chord` (the graph below each chord); `n1-convex-tangent` (the graph above each tangent); `n1-curve-sketch` (the sketch of x³ − 3x with its features labelled).
- Exercises: ★ apply the mean value theorem to bound |sin x − sin y| (marked with a reference to chapter 16) and |√x − √y|. ★★ a polynomial of degree n has at most n real roots; if f' = f and f(0) = 0 then f = 0. ★★★ Darboux's theorem; Jensen gives the inequality of arithmetic and geometric means. ★★★★ a function with f'' ≥ 0 and bounded on ℝ is constant, and the Landau inequality ‖f'‖² ≤ 4‖f‖‖f''‖ on a half line (Landau, 1913). (Lean) Rolle's theorem for a given polynomial.
- Lean: module `Math3/N1/Ch08MeanValue.lean`. Mathlib names: `IsLocalMax.deriv_eq_zero`, `IsLocalMin.deriv_eq_zero`, `exists_deriv_eq_zero` (Rolle), `exists_hasDerivAt_eq_zero`, `exists_deriv_eq_slope` (MVT), `exists_hasDerivAt_eq_slope`, `exists_ratio_deriv_eq_ratio_slope` (Cauchy), `is_const_of_deriv_eq_zero`, `monotoneOn_of_deriv_nonneg`, `strictMonoOn_of_deriv_pos`, `exists_hasDerivWithinAt_eq_of_gt_of_lt` (Darboux), `HasDerivAt.lhopital_zero_right_on_Ioo`, `deriv.lhopital_zero_right_on_Ioo`, `HasDerivAt.lhopital_zero_nhds`, `ConvexOn`, `convexOn_of_deriv2_nonneg`, `ConvexOn.map_sum_le` (Jensen).

**N1.C9 Taylor's theorem.** 24 pages.

- Sections:
  - 9.1 Taylor polynomials: the polynomial that agrees with f to order n at a point.
  - 9.2 Taylor's theorem with the Lagrange remainder, and with the Cauchy remainder.
  - 9.3 Error bounds and their use: computing e and √(1 + x) to a given accuracy.
  - 9.4 The second derivative test and the higher order tests.
  - 9.5 Little-o and big-O near a point; the Peano form of the remainder.
  - 9.6 A smooth function that is not the sum of its Taylor series: exp(−1/x²).
- Statements: `def:taylor-polynomial`, `def:taylor-remainder`, `def:little-o-at-point`; `thm:taylor-lagrange`, `thm:taylor-cauchy`, `thm:taylor-peano`, `thm:second-derivative-test`; `prop:taylor-uniqueness`.
- Figures (8): `n1-taylor-polys-exp` (the Taylor polynomials of degree 1 to 5 of exp at 0); `n1-taylor-polys-sin`; `n1-remainder-band` (the graph inside the band of the error bound); `n1-second-derivative-test`; `n1-flat-function` (exp(−1/x²) and its zero Taylor series); `n1-taylor-sqrt` (√(1 + x) and its polynomials); `n1-taylor-order-contact` (orders of contact of curves with a tangent); `n1-little-o` (h², h³ against h near 0).
- Exercises: ★ Taylor polynomials of given functions. ★★ the error of the degree 3 polynomial of sin on [−0.5, 0.5]; the limit of (sin x − x)/x³ by Taylor. ★★★ e is irrational, from the Taylor remainder (Fourier's proof); the higher order test for extrema. ★★★★ each real sequence is the sequence of derivatives at 0 of some smooth function (Borel, 1895). (Compute) e to 50 digits with a proved bound. (Lean) the bound of `taylor_mean_remainder_bound` for a given function.
- Lean: module `Math3/N1/Ch09Taylor.lean`. Mathlib names: `taylorWithinEval`, `taylor_mean_remainder_lagrange`, `taylor_mean_remainder_lagrange_iteratedDeriv`, `taylor_mean_remainder_cauchy`, `taylor_mean_remainder_bound`, `isLocalMin_of_deriv_deriv_pos`, `iteratedDerivWithin`, `Asymptotics.IsLittleO`. The irrationality of e is not in Mathlib as a named theorem in this search; the exercise solution in `Math3.Solutions.N1` proves `Irrational (Real.exp 1)` and is a candidate for an upstream contribution.

**N1.C10 The Riemann integral.** 32 pages.

- Sections:
  - 10.1 Area under a graph: the problem.
  - 10.2 Partitions, lower and upper sums (the Darboux form).
  - 10.3 The definition of the integral, and Riemann's criterion with ε.
  - 10.4 Monotone functions and continuous functions are integrable.
  - 10.5 Properties: linearity, additivity over intervals, order, the absolute value, products.
  - 10.6 The mean value theorem for integrals.
  - 10.7 Riemann sums and their limit; the equivalence of the two definitions.
  - 10.8 A function that is not integrable, and a remark on Lebesgue's criterion (home in N3).
- Statements: `def:partition`, `def:refinement`, `def:lower-sum`, `def:upper-sum`, `def:riemann-integrable`, `def:riemann-integral`, `def:riemann-sum`, `def:mesh`; `thm:riemann-criterion`, `thm:continuous-integrable`, `thm:monotone-integrable`, `thm:integral-properties`, `thm:riemann-sums-converge`; `prop:mean-value-integral`.
- Figures (10): `n1-area-problem`; `n1-lower-upper-sums` (lower and upper rectangles of a partition); `n1-refinement` (adding a point lowers the upper sum); `n1-riemann-criterion` (the gap between upper and lower sums shrinking); `n1-monotone-telescoping` (the strips of a monotone function stacked into one column); `n1-continuous-integrable` (uniform continuity making each strip thin); `n1-integral-additivity`; `n1-mean-value-integral` (a rectangle of the same area as the region); `n1-riemann-sum-tags` (left, right, middle and random tags); `n1-dirichlet-not-integrable` (lower sums 0 and upper sums 1).
- Exercises: ★ the integral of x and of x² from the definition. ★★ step functions are integrable; |∫f| ≤ ∫|f|. ★★★ the product of integrable functions is integrable; Thomae's function is integrable with integral 0. ★★★★ Lebesgue's criterion: a bounded function is Riemann integrable if and only if its set of discontinuities has measure zero (Lebesgue, 1902). (Compute) upper and lower sums for x² with exact rationals. (Lean) the integral of a step function in the book's definition.
- Lean: module `Math3/N1/Ch10RiemannIntegral.lean`. D7 applies, and this is the largest bridge of the first year. The book defines `Math3.N1.lowerSum`, `Math3.N1.upperSum`, `Math3.N1.RiemannIntegrable f a b` and `Math3.N1.riemannIntegral f a b` in the Darboux form over finite partitions. The bridge `riemannIntegral_eq_intervalIntegral` states that for f continuous on [a, b], or monotone on [a, b], the book's integral equals `∫ x in a..b, f x`; it goes through the Riemann box integral of Mathlib (`BoxIntegral.HasIntegral` with `BoxIntegral.IntegrationParams.Riemann`, and `MeasureTheory.ContinuousOn.hasBoxIntegral`). The bridge for all Riemann integrable functions waits for N3, where Lebesgue's criterion has its home; until then it is `def RiemannIntegrableIntervalIntegrable : Prop` (D6). From chapter 11 on, the book's integral of a continuous function is Mathlib's interval integral. Mathlib names: `intervalIntegral`, `ContinuousOn.intervalIntegrable`, `Continuous.intervalIntegrable`, `intervalIntegral.integral_add`, `intervalIntegral.integral_add_adjacent_intervals`, `intervalIntegral.integral_mono_on`, `BoxIntegral.integrable_of_continuousOn`, `MeasureTheory.IntegrableOn.hasBoxIntegral`.

**N1.C11 The fundamental theorem of calculus.** 26 pages.

- Sections:
  - 11.1 The integral as a function of its upper limit is continuous.
  - 11.2 The first form: the derivative of x ↦ ∫ from a to x of f is f at points of continuity.
  - 11.3 Antiderivatives, and the second form: ∫ from a to b of f' = f(b) − f(a).
  - 11.4 Integration by parts.
  - 11.5 Substitution.
  - 11.6 The logarithm as an integral, as a preview of chapter 16: ∫ from 1 to x of dt/t has the rules of a logarithm.
- Statements: `def:antiderivative`, `def:integral-function`; `thm:ftc-first`, `thm:ftc-second`, `thm:integration-by-parts`, `thm:substitution`; `prop:integral-function-continuous`, `prop:antiderivatives-differ-by-constant`.
- Figures (8): `n1-area-function` (the area up to x as x moves); `n1-ftc-strip` (the thin strip of width h with area about f(x)h); `n1-ftc-chain` (f, its integral function and the derivative of that, stacked); `n1-antiderivative-family` (the antiderivatives as vertical shifts); `n1-parts-area` (integration by parts as two areas that make a rectangle); `n1-substitution-stretch` (the change of variable as a stretch of the axis); `n1-log-area` (the area under 1/t from 1 to x); `n1-log-product` (the area from a to ab equals the area from 1 to b).
- Exercises: ★ integrals by antiderivatives. ★★ the derivative of ∫ from x to x² of f; a function with an antiderivative that is not Riemann integrable is ruled out for continuous f. ★★★ the Riemann-Lebesgue lemma for step functions and then for continuous functions; Young's inequality from areas. ★★★★ Volterra's function: a function with a bounded derivative whose derivative is not Riemann integrable (Volterra, 1881). (Lean) the second form for a polynomial with `intervalIntegral.integral_eq_sub_of_hasDerivAt`.
- Lean: module `Math3/N1/Ch11FundamentalTheorem.lean`. Mathlib names: `intervalIntegral.integral_hasDerivAt_right` (first form), `intervalIntegral.integral_eq_sub_of_hasDerivAt` (second form), `intervalIntegral.integral_eq_sub_of_hasDeriv_right_of_le`, `intervalIntegral.integral_mul_deriv_eq_deriv_mul` (parts), `intervalIntegral.integral_comp_mul_deriv` (substitution), `integral_one_div`.

**N1.C12 Techniques and improper integrals.** 31 pages.

- Sections:
  - 12.1 A table of antiderivatives, with each entry proved.
  - 12.2 Partial fractions for rational functions.
  - 12.3 Trigonometric integrals and substitutions (marked as using chapter 16).
  - 12.4 Improper integrals on unbounded intervals and of unbounded functions; comparison tests.
  - 12.5 The integral test for series, and the estimate of the harmonic sums by log n.
  - 12.6 The Gaussian integral ∫ exp(−x²) = √π by a one variable proof (differentiation under the integral sign on a compact interval), with the proof by polar coordinates left to N2.
  - 12.7 The gamma function, the factorial, Wallis's product and Stirling's formula.
- Statements: `def:improper-integral`, `def:improper-converges`, `def:gamma-function`; `thm:partial-fractions`, `thm:integral-test`, `thm:gaussian-integral`, `thm:wallis-product`, `thm:stirling`; `prop:improper-comparison`, `prop:gamma-factorial`.
- Figures (9): `n1-partial-fractions` (a rational function and its simple parts); `n1-trig-substitution` (the triangle of x = sin θ); `n1-improper-tail` (the area under 1/x² out to infinity, finite, against 1/x); `n1-improper-singular` (1/√x near 0); `n1-integral-test` (rectangles under and over a decreasing graph); `n1-harmonic-log` (the sums of 1/k against log n, with Euler's constant as the gap); `n1-gaussian` (the bell curve and its area); `n1-gamma` (the gamma function through the factorials); `n1-stirling-ratio` (n! over the Stirling term tending to 1).
- Exercises: ★ integrals by parts and by partial fractions. ★★ the convergence of ∫ sin x / x on [1, ∞); Γ(x + 1) = xΓ(x). ★★★ Euler's constant exists; Wallis's product from the integrals of sin^n. ★★★★ Stirling's formula with the constant √(2π) (Stirling, *Methodus Differentialis*, 1730). (Compute) the harmonic sums against log n + γ. (Lean) the integral test from `AntitoneOn.integral_le_sum` and `AntitoneOn.sum_le_integral`.
- Lean: module `Math3/N1/Ch12Techniques.lean`. D7 applies to improper integrals: `Math3.N1.ImproperIntegral f a L` as the limit of ∫ from a to b as b → ∞, bridged for integrable continuous f to the integral over `Set.Ioi a` with `MeasureTheory.integral_Ioi_of_hasDerivAt_of_tendsto`. Mathlib names: `integral_pow`, `integral_exp`, `integral_sin`, `integral_one_div`, `integral_exp_neg_Ioi`, `integral_gaussian`, `Real.Gamma`, `Real.Gamma_nat_eq_factorial`, `Real.Gamma_one_half_eq`, `AntitoneOn.integral_le_sum`, `AntitoneOn.sum_le_integral`, `Real.tendsto_sum_range_one_div_nat_succ_atTop`, `Real.Wallis.W`, `Real.tendsto_prod_pi_div_two` (Wallis), `Stirling.stirlingSeq`, `Stirling.tendsto_stirlingSeq_sqrt_pi`, `Stirling.factorial_isEquivalent_stirling`, `intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le` (differentiation under the integral sign).

**N1.C13 Numerical methods.** 24 pages.

- Sections:
  - 13.1 Floating point numbers in one page: what `float64` can and cannot do, and why the book proves error bounds.
  - 13.2 Bisection, recalled, and its linear rate.
  - 13.3 Fixed point iteration and contractions.
  - 13.4 Newton's method: the idea from the tangent line, the theorem of quadratic convergence near a simple root, and the cases where it fails.
  - 13.5 Numerical integration: the trapezoidal rule and its error bound for C² functions; Simpson's rule and its error bound for C⁴ functions.
  - 13.6 Richardson extrapolation and Romberg's method.
- Statements: `def:contraction`, `def:order-of-convergence`, `def:newton-iteration`, `def:trapezoidal-rule`, `def:simpson-rule`; `thm:contraction-fixed-point`, `thm:newton-quadratic`, `thm:trapezoidal-error`, `thm:simpson-error`; `prop:bisection-rate`.
- Figures (8): `n1-cobweb` (the cobweb diagram of a fixed point iteration); `n1-newton-tangents` (three Newton steps on a convex function); `n1-newton-failures` (a cycle, a flat tangent, a runaway); `n1-newton-error-log` (the error on a log scale: the number of correct digits doubles); `n1-trapezoid` (trapezoids under a curve); `n1-simpson-parabolas` (the parabolas through triples of points); `n1-quadrature-errors` (the error against the number of points, for both rules, on log scales, with slopes 2 and 4); `n1-romberg-table`.
- Exercises: ★ hand steps of Newton's method for √2. ★★ Newton's method for √a is Heron's iteration; the trapezoidal rule is exact for linear functions and Simpson's rule for cubics. ★★★ the proof of `thm:simpson-error`; Newton's method converges only linearly at a double root. ★★★★ Kantorovich's theorem for Newton's method in one variable (Kantorovich, 1948). (Compute) all methods of the chapter on given functions, with the error plots. (Lean) a contraction on [1, 2] has a unique fixed point, from `ContractingWith.fixedPoint`.
- Algorithms: `examples/N1/fixedpoint/` (`alg:fixed-point`); `examples/N1/newton/` with the stopping rule and the failure cases (`alg:newton`); `examples/N1/quadrature/`: trapezoidal, Simpson and Romberg (`alg:trapezoid`, `alg:simpson`, `alg:romberg`). The tests check the error rates of the theorems on smooth functions.
- Lean: module `Math3/N1/Ch13Numerical.lean`. Mathlib has the trapezoidal rule with its error bound: `trapezoidal_integral`, `trapezoidal_error_le`, `trapezoidal_error_le_of_c2`. Mathlib has the contraction theorem: `ContractingWith.fixedPoint`, `ContractingWith.fixedPoint_isFixedPt`, `ContractingWith.tendsto_iterate_fixedPoint`. Mathlib has no theorem on Newton's method for real functions (`Polynomial.newtonMap` is algebraic) and no Simpson's rule. `thm:newton-quadratic` and `thm:simpson-error` are proved in `Math3.N1` from Taylor's theorem; if a proof runs over its time budget, the statement is `def NewtonQuadraticConvergence : Prop` or `def SimpsonError : Prop` until it lands.

**N1.C14 Sequences and series of functions.** 28 pages.

- Sections:
  - 14.1 Pointwise convergence and what it loses: continuity, integrals, derivatives.
  - 14.2 Uniform convergence and the uniform norm; the Cauchy criterion.
  - 14.3 Uniform limits of continuous functions are continuous.
  - 14.4 Integrals and uniform limits; derivatives and uniform limits.
  - 14.5 Series of functions and the Weierstrass M-test.
  - 14.6 A continuous function that is nowhere differentiable.
  - 14.7 The Weierstrass approximation theorem, with Bernstein polynomials.
- Statements: `def:pointwise-convergence`, `def:uniform-convergence`, `def:uniform-norm`, `def:bernstein-polynomial`; `thm:uniform-limit-continuous`, `thm:uniform-limit-integral`, `thm:uniform-limit-derivative`, `thm:weierstrass-m-test`, `thm:weierstrass-approximation`.
- Figures (9): `n1-xn-pointwise` (x^n on [0, 1] tending to a discontinuous limit); `n1-moving-bump` (bumps of area 1 that tend to 0 pointwise); `n1-uniform-band` (a function inside the ε-band around the limit on the whole interval); `n1-uniform-not-derivative` (sin(nx)/n tending to 0 while the derivatives do not); `n1-m-test`; `n1-weierstrass-function` (the partial sums of a nowhere differentiable function); `n1-bernstein` (Bernstein polynomials of |x − 1/2| of degree 5, 20, 80); `n1-blancmange` (Takagi's function); `n1-dini` (monotone convergence to a continuous limit is uniform).
- Exercises: ★ decide pointwise and uniform convergence of given sequences. ★★ Dini's theorem; the M-test for a given series. ★★★ Bernstein's proof of the approximation theorem; Takagi's function is continuous. ★★★★ Weierstrass's function is continuous and nowhere differentiable (Weierstrass, 1872; the proof for Takagi's function is the starting point). (Compute) Bernstein polynomials and their uniform error. (Lean) continuity of a uniform limit from `TendstoUniformlyOn.continuousOn`.
- Algorithms: `examples/N1/bernstein/`: Bernstein polynomials by de Casteljau's scheme (`alg:bernstein`).
- Lean: module `Math3/N1/Ch14UniformConvergence.lean`. Mathlib names: `TendstoUniformly`, `TendstoUniformlyOn`, `TendstoUniformlyOn.continuousOn`, `TendstoUniformly.continuous`, `hasDerivAt_of_tendstoUniformlyOn`, `hasDerivAt_of_tendstoUniformly`, `tendstoUniformlyOn_tsum` (M-test), `continuousOn_tsum`, `intervalIntegral.tendsto_integral_filter_of_dominated_convergence`, `exists_polynomial_near_of_continuousOn` (Weierstrass approximation), `polynomialFunctions_closure_eq_top'`. The nowhere differentiable function is not in Mathlib in this search: `def WeierstrassNowhereDifferentiable : Prop` for the ★★★★ exercise; Takagi's case is a target for a proof in `Math3.Solutions.N1`.

**N1.C15 Power series.** 26 pages.

- Sections:
  - 15.1 Power series and the radius of convergence; the Cauchy-Hadamard formula.
  - 15.2 Uniform convergence on smaller intervals.
  - 15.3 Term by term differentiation and integration; a power series is smooth inside its interval.
  - 15.4 Taylor series of a function, and when the function equals its series.
  - 15.5 The binomial series.
  - 15.6 Abel's theorem at the end point, with log 2 and π/4 as examples.
  - 15.7 Products of power series.
- Statements: `def:power-series`, `def:radius-of-convergence`, `def:taylor-series`, `def:analytic-at`; `thm:cauchy-hadamard`, `thm:power-series-differentiable`, `thm:taylor-series-converges`, `thm:binomial-series`, `thm:abel`.
- Figures (8): `n1-radius` (the interval of convergence, with the four cases at the ends); `n1-geometric-partial-sums` (partial sums of 1/(1 − x) and the blow-up at 1); `n1-termwise-derivative`; `n1-log-series` (partial sums of log(1 + x) on (−1, 1]); `n1-arctan-series`; `n1-binomial-series` (partial sums of √(1 + x)); `n1-abel-limit` (the sum of a power series as x tends to the end point); `n1-analytic-vs-smooth` (exp(−1/x²) beside exp).
- Exercises: ★ radii of given series. ★★ the series of log(1 + x) and of arctan x by termwise integration; the radius of the derivative series is the same. ★★★ the binomial series; 1 − 1/2 + 1/3 − ... = log 2 by Abel's theorem. ★★★★ Abel's theorem and its converse with Tauber's condition (Abel, 1826; Tauber, 1897). (Compute) π from the arctan series of Machin's formula with a proved error bound. (Lean) the radius of a geometric series.
- Algorithms: `examples/N1/machin/`: π to 1000 digits from Machin's formula with `math/big` (`alg:machin`).
- Lean: module `Math3/N1/Ch15PowerSeries.lean`. D7 applies: the book's power series is a coefficient sequence `c : ℕ → ℝ` with `Math3.N1.radius c` by the Cauchy-Hadamard formula, bridged to `FormalMultilinearSeries.radius` of `FormalMultilinearSeries.ofScalars ℝ c`, a construction of Mathlib that the reader does not see. Mathlib names: `FormalMultilinearSeries.radius`, `FormalMultilinearSeries.ofScalars`, `FormalMultilinearSeries.ofScalars_radius_eq_inv_of_tendsto`, `HasFPowerSeriesOnBall`, `HasFPowerSeriesAt`, `HasFPowerSeriesAt.hasDerivAt`, `AnalyticAt`, `hasDerivAt_tsum`, `Real.hasSum_pow_div_log_of_abs_lt_one`, `Real.tendsto_tsum_powerSeries_nhdsWithin_lt` (Abel), `Complex.tendsto_tsum_powerSeries_nhdsWithin_stolzSet`, `tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm`.

**N1.C16 The elementary functions.** 34 pages.

- Sections:
  - 16.1 The exponential function defined by its series; exp(x + y) = exp x · exp y from the Cauchy product; exp' = exp.
  - 16.2 The logarithm as the inverse of exp, and its agreement with the integral of chapter 11.
  - 16.3 Powers a^x for a > 0 and real x; the rules of exponents, proved.
  - 16.4 Growth: exp beats each polynomial, log loses to each power.
  - 16.5 Sine and cosine defined by their series; the derivative rules and sin² + cos² = 1.
  - 16.6 The number π defined as twice the least positive zero of cos; periodicity; the link with the circle (arc length waits for N2, chapter 3).
  - 16.7 Tangent, arctangent, and the series for π/4.
  - 16.8 The hyperbolic functions.
  - 16.9 π is irrational; e is irrational; bounds on e and π.
- Statements: `def:exp`, `def:log`, `def:real-power`, `def:sin`, `def:cos`, `def:pi`, `def:tan`, `def:arctan`, `def:sinh`, `def:cosh`; `thm:exp-add`, `thm:exp-derivative`, `thm:sin-cos-derivatives`, `thm:pi-well-defined`, `thm:pi-irrational`; `prop:exp-dominates-polynomials`, `prop:log-rules`, `prop:power-rules`, `prop:sin-sq-add-cos-sq`, `prop:leibniz-pi`, `prop:e-irrational`.
- Figures (11): `n1-exp-log` (exp and log mirrored in y = x); `n1-exp-growth` (exp against x^10 on a long interval); `n1-power-family` (a^x for a = 1/2, 1, 2, e, 10); `n1-sin-cos` (sin and cos on [−2π, 2π]); `n1-first-zero-cos` (cos on [0, 2] with its first zero π/2 marked); `n1-unit-circle` ((cos t, sin t) on the circle); `n1-tan-arctan`; `n1-leibniz-partial-sums` (the slow approach to π/4); `n1-sinh-cosh` (the hyperbola and (cosh t, sinh t)); `n1-pi-bounds` (the inscribed and circumscribed polygons of Archimedes); `n1-niven-integrand` (the polynomial of Niven's proof, small on [0, π]).
- Exercises: ★ derivatives and limits with exp, log, sin, cos. ★★ the addition formulas from the series; log x ≤ x − 1. ★★★ the route by log as an integral first, with exp as its inverse, gives the same functions; e < 3; 3 < π < 3.2 from the series. ★★★★ π is irrational (Niven, "A simple proof that π is irrational", 1947). (Compute) exp, log and sin to full `float64` accuracy with range reduction and a series, checked against the Go library. (Lean) sin² + cos² = 1 from the Mathlib lemma, and `Real.pi_gt_three`.
- Algorithms: `examples/N1/elementary/`: exp, log and sin from series with range reduction (`alg:exp-series`, `alg:sin-series`).
- Lean: module `Math3/N1/Ch16Elementary.lean`. D7 applies: the book defines `Math3.N1.expSeries x := ∑' n, x ^ n / n !` and proves `expSeries_eq_exp : expSeries = Real.exp` through `Real.exp_eq_exp_ℝ` and `NormedSpace.exp_eq_tsum`; sin and cos the same way with `Real.hasSum_sin` and `Real.hasSum_cos`. Mathlib defines `Real.pi` as twice the zero of cos in [1, 2], which is the book's definition, and the book proves `pi_eq_two_mul_first_zero` (own). Mathlib names: `Real.exp`, `Real.exp_add`, `Real.hasDerivAt_exp`, `Real.exp_pos`, `Real.add_one_le_exp`, `Real.tendsto_exp_atTop`, `Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero`, `Real.tendsto_one_add_div_pow_exp`, `Real.exp_one_lt_d9`, `Real.exp_one_gt_d9`, `Real.log`, `Real.exp_log`, `Real.log_exp`, `Real.log_mul`, `Real.hasDerivAt_log`, `Real.log_le_sub_one_of_pos`, `Real.rpow`, `Real.rpow_natCast`, `Real.rpow_add`, `Real.rpow_def_of_pos`, `Real.sin`, `Real.cos`, `Real.hasDerivAt_sin`, `Real.hasDerivAt_cos`, `Real.sin_sq_add_cos_sq`, `Real.cos_sq_add_sin_sq`, `Real.pi`, `Real.cos_pi_div_two`, `Real.sin_pi`, `Real.cos_eq_zero_iff`, `Real.pi_gt_three`, `Real.pi_gt_d2`, `Real.pi_lt_d2`, `Real.tan`, `Real.arctan`, `Real.hasDerivAt_arctan`, `Real.arctan_one`, `Real.tendsto_sum_pi_div_four` (Leibniz), `Real.sinh`, `Real.cosh`, `Real.cosh_sq`, `irrational_pi`. The irrationality of e: see chapter 9.

**N1.C17 A first look at differential equations.** 24 pages.

- Sections:
  - 17.1 What a differential equation is; direction fields.
  - 17.2 y' = ky: all solutions, by the derivative of y·exp(−kx); growth and decay.
  - 17.3 Separable equations; the logistic equation.
  - 17.4 Linear first order equations and the integrating factor.
  - 17.5 y'' + y = 0: all solutions are a cos + b sin, which characterizes sin and cos.
  - 17.6 Existence and uniqueness: the Picard-Lindelöf theorem for a Lipschitz right side, with the proof by iteration on a short interval; Grönwall's inequality; the non-unique example y' = 3y^(2/3).
  - 17.7 Euler's method and its error.
- Statements: `def:ode-first-order`, `def:solution-ivp`, `def:lipschitz`, `def:euler-method`; `thm:exp-ode-unique`, `thm:linear-first-order`, `thm:sin-cos-ode`, `thm:picard-lindelof`, `thm:gronwall`; `prop:euler-method-error`.
- Figures (8): `n1-direction-field` (the field of y' = y − x with solution curves); `n1-exponential-family`; `n1-logistic` (logistic curves for several starting values); `n1-integrating-factor`; `n1-harmonic-oscillator` (solutions of y'' + y = 0 in the plane (y, y')); `n1-picard-iterates` (the Picard iterates for y' = y closing in on exp); `n1-non-uniqueness` (the many solutions of y' = 3y^(2/3) from 0); `n1-euler-method` (Euler steps against the true solution for three step sizes).
- Exercises: ★ solve separable and linear equations. ★★ Newton's law of cooling; the half life of a decay. ★★★ Grönwall's inequality and the uniqueness it gives; Euler's method has error O(h) for Lipschitz right sides. ★★★★ Peano's existence theorem for a continuous right side (Peano, 1890). (Compute) Euler's and Heun's methods with the error against h. (Lean) the uniqueness for y' = ky from `ODE_solution_unique`.
- Algorithms: `examples/N1/euler/`: Euler's method and Heun's method (`alg:euler-method`, `alg:heun-method`).
- Lean: module `Math3/N1/Ch17ODE.lean`. Mathlib names: `IsPicardLindelof`, `IsPicardLindelof.exists_eq_forall_mem_Icc_hasDerivWithinAt`, `IsPicardLindelof.exists_eq_forall_mem_Icc_hasDerivWithinAt₀`, `ODE_solution_unique`, `ODE_solution_unique_of_mem_Icc`, `ODE_solution_unique_of_mem_Icc_right`, `gronwallBound`, `norm_le_gronwallBound_of_norm_deriv_right_le`, `LipschitzWith`. `prop:euler-method-error` is proved in `Math3.N1` (own); Mathlib has no numerical ODE solver.

Budget change (2026-12-21, tamnd/math3-handbook#2507). Planned figures, exercises and proofs exceed the first estimate; trims done in tamnd/math3-handbook#2651. After the trim Chapter 12 takes about 32.9 bare pages, and the rest is definitions, proofs, worked examples, figures and code. Its budget goes from 30 to 31 pages, so that it is within 8 percent, and Chapter 2 (22.6 bare pages) goes from 30 to 29. The sum of the chapter budgets stays 470.

## 4. N2 Multivariable Calculus

**Place in the map.** Code N2, shelf N, undergraduate, year 1. Prerequisites: N1 and A1. Budget 500 pages, 16 chapters. In `volumes.json` N2 requires N1 and A1. N2 is the home of the topology of ℝ^n in the first year, of the total derivative, of multiple integrals, and of line and surface integrals.

**The reader and the outcome.** The reader knows N1 and the matrices, linear maps and determinants of A1. At the end the reader can: work with open, closed and compact sets in ℝ^n; compute and use the total derivative as a matrix and the chain rule as a product of matrices; find and classify extrema, with and without constraints; state and use the inverse and implicit function theorems; compute multiple integrals with Fubini's theorem and with a change of variables; compute line and surface integrals; use Green's, Stokes's and Gauss's theorems and know their hypotheses; and read the language of differential forms that later volumes use.

**The honest line.** N2 proves in the first year what can be proved in the first year in full: the derivative theorems, Fubini's theorem for continuous functions on boxes, the change of variables theorem, Green's theorem on rectangles and on elementary regions, Stokes's theorem for a surface given by one chart on a rectangle, and Gauss's theorem on boxes. For general regions and surfaces the book states the theorem, explains what the proof needs (a partition of unity, the Jordan curve theorem, manifolds with boundary) and points to G4 Manifolds and the other volumes of shelf G. The Lean plan follows the same line.

**Parts.** Part I The space ℝ^n (chapters 1 to 3). Part II Differential calculus (chapters 4 to 9). Part III Integral calculus (chapters 10 and 11). Part IV Vector calculus (chapters 12 to 16).

**N2.C1 The space ℝ^n.** 22 pages.

- Sections:
  - 1.1 Points and vectors in ℝ^n (recall of A1).
  - 1.2 The dot product, the norm and the distance; the Cauchy-Schwarz and triangle inequalities (recall of A1, with the proof from N1 inequalities).
  - 1.3 Other norms: the max norm and the 1-norm; all norms on ℝ^n give the same limits.
  - 1.4 Linear maps and their norm: the operator norm bounded by the entries of the matrix.
  - 1.5 Lines, planes and hyperplanes as the setting of tangent objects.
- Statements: `def:euclidean-norm`, `def:distance-rn`, `def:max-norm`, `def:operator-norm`, `def:hyperplane`; `thm:norms-equivalent`, `prop:operator-norm-bound`, `prop:linear-maps-continuous`.
- Figures (7): `n2-vectors-r3`; `n2-unit-balls` (the unit balls of the 1-norm, 2-norm and max norm in the plane); `n2-norm-equivalence` (one ball inside another inside the first, scaled); `n2-cauchy-schwarz` (the projection picture); `n2-operator-norm` (the image of the unit circle under a matrix, an ellipse, with its largest radius); `n2-hyperplane-normal`; `n2-distance-point-plane`.
- Exercises: ★ norms and distances. ★★ the operator norm of a diagonal matrix; the reverse triangle inequality. ★★★ all norms on ℝ^n are equivalent (with compactness from chapter 2); the operator norm of a 2 by 2 matrix from its entries. ★★★★ the unit ball of a norm is a compact convex set, symmetric with 0 inside, and each such set is the unit ball of a norm (Minkowski, 1896). (Lean) the triangle inequality in `EuclideanSpace ℝ (Fin 3)`.
- Lean: module `Math3/N2/Ch01Rn.lean`. The book's ℝ^n is `EuclideanSpace ℝ (Fin n)`. Mathlib names: `EuclideanSpace`, `EuclideanSpace.norm_eq`, `EuclideanSpace.inner_eq_star_dotProduct`, `EuclideanSpace.single`, `EuclideanSpace.basisFun`, `real_inner_le_norm`, `norm_add_le`, `ContinuousLinearMap.opNorm_le_bound`.

**N2.C2 Open sets, limits and continuity.** 22 pages.

- Sections:
  - 2.1 Balls, open sets, closed sets, interior, closure, boundary.
  - 2.2 Sequences in ℝ^n converge coordinate by coordinate.
  - 2.3 Bolzano-Weierstrass in ℝ^n and compact sets; Heine-Borel: compact means closed and bounded.
  - 2.4 Limits and continuity of functions of several variables; limits along lines are not enough.
  - 2.5 Continuous functions on compact sets have a maximum and are uniformly continuous.
  - 2.6 Connected and path-connected sets, and the intermediate value theorem on them.
- Statements: `def:open-ball`, `def:open-set`, `def:closed-set`, `def:interior`, `def:closure`, `def:boundary`, `def:compact-rn`, `def:continuous-rn`, `def:path-connected`; `thm:heine-borel`, `thm:bolzano-weierstrass-rn`, `thm:extreme-value-rn`, `thm:uniform-continuity-rn`; `prop:coordinatewise-convergence`, `prop:path-connected-ivt`.
- Figures (8): `n2-open-closed` (an open disc, a closed disc, a set that is neither); `n2-interior-boundary`; `n2-boxes-bw` (the halving of boxes in the proof of Bolzano-Weierstrass); `n2-limit-along-lines` (the function xy²/(x² + y⁴) with limit 0 along each line but not along a parabola); `n2-surface-continuous` (the graph of a continuous function of two variables); `n2-level-sets` (level curves of x² − y²); `n2-path-connected` (a path between two points of a region); `n2-compact-not` (an unbounded closed set and a bounded open set, each without a maximum for some function).
- Exercises: ★ decide if given sets are open, closed, compact. ★★ limits of functions of two variables, or proofs that they do not exist; the closure of a ball. ★★★ the image of a compact set under a continuous map is compact; a set that is connected but not path-connected (the topologist's sine curve). ★★★★ the Lebesgue number lemma and its use for uniform continuity (Lebesgue, 1904). (Lean) a closed ball is compact, from `Metric.isCompact_iff_isClosed_bounded`.
- Lean: module `Math3/N2/Ch02Topology.lean`. D7 does not apply: Mathlib's metric notions on `EuclideanSpace` are the book's after unfolding. Mathlib names: `Metric.ball`, `IsOpen`, `IsClosed`, `interior`, `closure`, `frontier`, `IsCompact`, `Metric.isCompact_iff_isClosed_bounded`, `IsCompact.exists_isMinOn`, `IsCompact.exists_isMaxOn`, `IsCompact.uniformContinuousOn_of_continuous`, `IsPathConnected`.

**N2.C3 Curves.** 26 pages.

- Sections:
  - 3.1 Parametrized curves; velocity and speed.
  - 3.2 Arc length as the supremum of the lengths of inscribed polygons, and the formula ∫|γ'| for C¹ curves.
  - 3.3 Reparametrization by arc length.
  - 3.4 Curvature of plane curves and of space curves; the osculating circle.
  - 3.5 The Frenet frame and torsion in ℝ³, in brief.
  - 3.6 The arc length of the circle and the link with π (recall of N1, chapter 16): the parameter t of (cos t, sin t) is the arc length.
- Statements: `def:parametrized-curve`, `def:regular-curve`, `def:arc-length`, `def:reparametrization`, `def:curvature`, `def:torsion`, `def:frenet-frame`; `thm:arc-length-integral`, `thm:arc-length-parametrization`, `thm:frenet-equations`; `prop:circle-arc-length`, `prop:curvature-plane-formula`.
- Figures (8): `n2-curve-velocity` (a curve with velocity vectors); `n2-inscribed-polygons` (polygons with more and more vertices approaching a curve); `n2-cycloid`; `n2-helix-frenet` (the helix with T, N, B at three points); `n2-osculating-circle`; `n2-curvature-comb` (a curvature comb along a plane curve); `n2-non-rectifiable` (the graph of x sin(1/x) near 0, with polygons that grow without bound); `n2-circle-arc` (arc length and angle on the unit circle).
- Exercises: ★ lengths of the helix, the cycloid, a parabola arc. ★★ the curvature of the graph of a function; a curve of constant curvature in the plane is a circle. ★★★ a non-rectifiable continuous curve; curves with constant curvature and torsion are helices. ★★★★ the four vertex theorem for convex plane curves (Mukhopadhyaya, 1909). (Compute) arc length by polygons and by quadrature. (Lean) the length of a segment.
- Algorithms: `examples/N2/arclength/`: arc length by inscribed polygons and by Simpson's rule on |γ'|, compared (`alg:arc-length`).
- Lean: module `Math3/N2/Ch03Curves.lean`. D7 applies: the book's `Math3.N2.arcLength γ a b` is the supremum over partitions, bridged to `eVariationOn` (the total variation, which for a curve in a normed space is its length). The formula `thm:arc-length-integral` for C¹ curves is not in Mathlib in this search; it is proved in `Math3.N2` (target), else `def ArcLengthIntegralFormula : Prop`. Mathlib names: `eVariationOn`, `BoundedVariationOn`, `Path`, `HasDerivAt`, `crossProduct` (for the Frenet frame).

**N2.C4 Partial derivatives and the total derivative.** 26 pages.

- Sections:
  - 4.1 Partial derivatives and directional derivatives.
  - 4.2 Why partial derivatives are not enough: a function with all directional derivatives that is not continuous.
  - 4.3 The total derivative as the best linear approximation, as in N1, chapter 7, with the linear map in place of the number.
  - 4.4 The Jacobian matrix: the matrix of the total derivative in the standard bases (A1).
  - 4.5 Continuous partial derivatives imply differentiability: the class C¹.
  - 4.6 The gradient, its direction of steepest ascent, and level sets; the tangent plane of a graph.
- Statements: `def:partial-derivative`, `def:directional-derivative`, `def:total-derivative`, `def:jacobian-matrix`, `def:gradient`, `def:class-c1-rn`, `def:tangent-plane`; `thm:total-derivative-unique`, `thm:jacobian-represents-derivative`, `thm:c1-implies-differentiable`, `thm:gradient-steepest`; `prop:differentiable-continuous-rn`, `prop:directional-from-gradient`.
- Figures (9): `n2-partial-slices` (a surface cut by planes x = const and y = const, with the slopes); `n2-directional` (the slope of a surface in a direction u); `n2-bad-function` (xy/(x² + y²): partials at 0 but no continuity); `n2-tangent-plane` (a surface and its tangent plane at a point); `n2-linear-approximation-rn` (the error shrinking faster than the distance); `n2-gradient-field` (the gradient of a function drawn on its level curves); `n2-steepest-ascent`; `n2-jacobian-grid` (a small grid square and its image under a map, nearly a parallelogram given by the Jacobian); `n2-c1-proof-path` (the path along the axes in the proof of `thm:c1-implies-differentiable`).
- Exercises: ★ partial derivatives, gradients, tangent planes. ★★ the Jacobian matrices of polar and spherical coordinates; a function that is differentiable but not C¹. ★★★ `thm:c1-implies-differentiable` in full; the gradient is orthogonal to level sets. ★★★★ a function on ℝ² that is Gateaux differentiable at 0 in every direction with a linear map, yet not differentiable (Fréchet, 1911; the example is in the book's notes). (Lean) the Jacobian of a polynomial map from `fderiv` and `LinearMap.toMatrix'`.
- Lean: module `Math3/N2/Ch04TotalDerivative.lean`. D7 applies twice. The book's `Math3.N2.partialDeriv f i x` is the N1 derivative of t ↦ f(x + t e_i), bridged to `lineDeriv ℝ f x (EuclideanSpace.single i 1)` and, for differentiable f, to `fderiv ℝ f x (EuclideanSpace.single i 1)` by `DifferentiableAt.lineDeriv_eq_fderiv`. The book's `Math3.N2.jacobian f x : Matrix (Fin m) (Fin n) ℝ` is the matrix of the partial derivatives, bridged to `LinearMap.toMatrix'` of `fderiv ℝ f x`. Mathlib names: `HasFDerivAt`, `fderiv`, `DifferentiableAt`, `hasFDerivAt_iff_isLittleO_nhds_zero`, `hasFDerivAt_iff_tendsto`, `lineDeriv`, `HasLineDerivAt`, `HasFDerivAt.hasLineDerivAt`, `gradient`, `HasGradientAt`, `DifferentiableAt.hasGradientAt`, `LinearMap.toMatrix'`, `hasStrictFDerivAt_uncurry_coprod` (continuous partials give strict differentiability, two variables), `contDiff_iff_continuous_differentiable`.

**N2.C5 The chain rule.** 24 pages.

- Sections:
  - 5.1 The chain rule for total derivatives.
  - 5.2 In matrices: the Jacobian of a composition is the product of the Jacobians (A1, matrix product as composition).
  - 5.3 The classical forms: ∂z/∂t = Σ ∂z/∂x_i dx_i/dt; derivatives along curves.
  - 5.4 The mean value inequality in ℝ^n; a function with zero derivative on a connected open set is constant.
  - 5.5 Homogeneous functions and Euler's identity.
  - 5.6 Coordinates: polar, cylindrical and spherical maps and their Jacobians.
- Statements: `def:homogeneous-function`, `def:polar-map`, `def:spherical-map`; `thm:chain-rule-rn`, `thm:jacobian-product`, `thm:mean-value-inequality`; `prop:zero-derivative-constant-rn`, `prop:euler-homogeneous`.
- Figures (8): `n2-chain-diagram` (ℝ^n to ℝ^m to ℝ^p with the matrices on the arrows); `n2-chain-curve` (a function along a curve); `n2-chain-tree` (the tree of variables of the classical form); `n2-mvt-segment` (the segment between two points in a convex set); `n2-mvt-failure` (a function on a non-convex set with small derivative and a large jump between two points); `n2-polar-grid` (the polar grid and its image); `n2-spherical-coordinates`; `n2-cylindrical-coordinates`.
- Exercises: ★ chain rule computations. ★★ the Laplacian in polar coordinates; Euler's identity. ★★★ the chain rule with the o-notation in full; the mean value equality fails for maps into ℝ² (the circle (cos t, sin t)). ★★★★ a C¹ map from ℝ^n into ℝ^n whose Jacobian has nonzero determinant everywhere need not be injective, and Hadamard's global inverse theorem gives a condition (Hadamard, 1906). (Lean) the chain rule from `HasFDerivAt.comp` and the matrix form from `LinearMap.toMatrix'_comp`.
- Lean: module `Math3/N2/Ch05ChainRule.lean`. Mathlib names: `HasFDerivAt.comp`, `fderiv_comp`, `LinearMap.toMatrix'_comp`, `Matrix.toLin_mul`, `Convex.norm_image_sub_le_of_norm_fderiv_le`, `Convex.norm_image_sub_le_of_norm_hasFDerivWithin_le`, `polarCoord`. The book's `thm:jacobian-product` is `jacobian (g ∘ f) x = jacobian g (f x) * jacobian f x`, proved in `Math3.N2` from the two bridges.

**N2.C6 Higher derivatives and Taylor's formula.** 24 pages.

- Sections:
  - 6.1 Second partial derivatives and the Hessian matrix.
  - 6.2 Schwarz's theorem: mixed partials agree for C² functions; a counterexample without continuity.
  - 6.3 The classes C^k and C^∞.
  - 6.4 Taylor's formula of order two with remainder, from N1 along a segment.
  - 6.5 Taylor's formula of higher order in multi-index notation.
  - 6.6 The Laplacian and harmonic functions in the plane, as examples.
- Statements: `def:hessian`, `def:class-ck-rn`, `def:multi-index`, `def:laplacian`, `def:harmonic`; `thm:schwarz`, `thm:taylor-second-order-rn`, `thm:taylor-higher-order-rn`; `prop:hessian-symmetric`.
- Figures (8): `n2-mixed-partials` (the four corner points of the difference quotient in the proof of Schwarz's theorem); `n2-schwarz-counterexample` (xy(x² − y²)/(x² + y²) and its unequal mixed partials at 0); `n2-quadratic-approx` (a surface and its second order Taylor surface); `n2-taylor-segment` (the restriction of f to a segment); `n2-hessian-shapes` (bowl, cap and saddle); `n2-harmonic` (the graph of a harmonic function, with no interior maximum); `n2-multi-index-grid` (the multi-indices of order up to 3 in two variables); `n2-laplacian-stencil` (the five point stencil and the Laplacian).
- Exercises: ★ Hessians of given functions. ★★ the counterexample to Schwarz; x² − y² and log(x² + y²) are harmonic. ★★★ Taylor's formula of order 3 in two variables; a harmonic function on a disc has the mean value property on circles (with the integral of chapter 12). ★★★★ the maximum principle for harmonic functions on bounded domains (Gauss, 1840, in the setting of potential theory). (Lean) symmetry of the second derivative from `second_derivative_symmetric`.
- Lean: module `Math3/N2/Ch06HigherDerivatives.lean`. D7 applies: `Math3.N2.hessian f x : Matrix (Fin n) (Fin n) ℝ` from second partial derivatives, bridged to `fderiv ℝ (fderiv ℝ f) x` applied to basis vectors. Mathlib names: `second_derivative_symmetric`, `second_derivative_symmetric_of_eventually`, `ContDiffAt.isSymmSndFDerivAt`, `IsSymmSndFDerivAt`, `iteratedFDeriv`, `ftaylorSeries`, `HasFTaylorSeriesUpToOn`, `ContDiff`. Taylor's formula with remainder in several variables is not a named theorem in Mathlib in this search; `thm:taylor-second-order-rn` is proved in `Math3.N2` from N1's Taylor along a segment (target); `thm:taylor-higher-order-rn` is `def TaylorHigherOrderRn : Prop` unless the proof is in reach.

**N2.C7 Extrema.** 28 pages.

- Sections:
  - 7.1 Local extrema and critical points; the gradient vanishes at an interior extremum.
  - 7.2 Quadratic forms and the definiteness of a symmetric matrix (recall of A1).
  - 7.3 The second derivative test, and the 2 by 2 case with the determinant and the trace.
  - 7.4 Saddle points and degenerate cases.
  - 7.5 Global extrema on compact sets: interior and boundary.
  - 7.6 Least squares as a minimum problem, linked to the normal equations of A1.
  - 7.7 Convex functions on ℝ^n: a critical point of a convex function is a global minimum.
- Statements: `def:critical-point`, `def:saddle-point`, `def:convex-function-rn`; `thm:fermat-rn`, `thm:second-derivative-test-rn`, `thm:convex-critical-global`; `prop:two-by-two-test`, `prop:least-squares-minimum`.
- Figures (8): `n2-critical-points` (a surface with a maximum, a minimum and a saddle, and its contour map); `n2-saddle`; `n2-monkey-saddle` (a degenerate critical point); `n2-contour-classification` (level curves near each kind of point); `n2-compact-extrema` (a function on a disc with the maximum on the boundary); `n2-least-squares-plane` (data points and the best plane); `n2-convex-bowl`; `n2-gradient-descent-path` (the path of gradient descent on a valley).
- Exercises: ★ find and classify critical points. ★★ the global maximum of a function on a triangle; the 2 by 2 test from the general test. ★★★ the second derivative test in full; the least squares line by calculus agrees with A1's normal equations. ★★★★ the mountain pass lemma in finite dimensions for coercive functions with two strict local minima (Courant, 1950). (Compute) gradient descent with a fixed step and with a line search on a quadratic and on Rosenbrock's function. (Lean) Fermat's rule from `IsLocalMin.hasFDerivAt_eq_zero`.
- Algorithms: `examples/N2/graddescent/`: gradient descent with a fixed step and with backtracking (`alg:gradient-descent`).
- Lean: module `Math3/N2/Ch07Extrema.lean`. The book uses `Matrix.PosDef` for definiteness, with its home in A1 (section 9 of this file). Mathlib names: `IsLocalMin.hasFDerivAt_eq_zero`, `IsLocalMin.fderiv_eq_zero`, `Matrix.PosDef`, `Matrix.det_fin_two`, `ConvexOn`. The second derivative test in several variables is not in Mathlib in this search: `thm:second-derivative-test-rn` is proved in `Math3.N2` from `thm:taylor-second-order-rn` and the compactness of the unit sphere (target), else `def SecondDerivativeTestRn : Prop`.

Budget change (2026-12-21, tamnd/math3-handbook#2507). Chapter 7 came out at about 29.4 bare pages after a trim of its repetition, and the rest is statements, proofs, worked examples and code. Its budget goes from 24 to 28 pages, Chapter 2 (20.5 bare pages) goes from 26 to 24, and Chapter 4 (22.6 bare pages) from 28 to 26. The sum of the chapter budgets stays 425.

**N2.C8 The inverse and implicit function theorems.** 32 pages.

- Sections:
  - 8.1 Local invertibility: the linear case (A1, invertible matrices) and what the derivative suggests.
  - 8.2 The contraction principle in ℝ^n (N1, chapter 13, generalized).
  - 8.3 The inverse function theorem, with a full proof by contraction.
  - 8.4 The implicit function theorem for one equation in two variables, with a picture-led proof.
  - 8.5 The implicit function theorem in general, derived from the inverse function theorem.
  - 8.6 Level sets as graphs: curves and surfaces defined by equations; the tangent space as a kernel.
  - 8.7 Newton's method in ℝ^n.
- Statements: `def:local-diffeomorphism`, `def:regular-value`, `def:tangent-space-level-set`; `thm:contraction-rn`, `thm:inverse-function`, `thm:implicit-function-two-variables`, `thm:implicit-function`, `thm:newton-rn`; `prop:inverse-derivative-rn`, `prop:tangent-space-kernel`.
- Figures (10): `n2-local-inverse` (a map of the plane that is invertible near a point but not globally); `n2-fold-map` (the fold (x, y) ↦ (x², y) and its critical line); `n2-contraction-balls`; `n2-ift-grid` (a small grid and its image, a curved grid); `n2-implicit-curve` (the circle x² + y² = 1 as two graphs near most points, not near (±1, 0)); `n2-implicit-slope` (the slope dy/dx = −F_x/F_y); `n2-level-surface` (a surface F = c with its tangent plane and normal); `n2-figure-eight` (a level set with a crossing at a critical point); `n2-newton-basins` (the basins of Newton's method for z³ = 1 on ℝ²); `n2-newton-rn-steps` (Newton steps for two equations).
- Exercises: ★ apply the theorems to given maps and equations. ★★ the derivative of an implicit function; the inverse function theorem fails for f(x) = x + 2x² sin(1/x). ★★★ the implicit function theorem from the inverse function theorem in full; the solutions of a system near a known solution. ★★★★ the Kantorovich theorem for Newton's method in ℝ^n (Kantorovich, 1948). (Compute) Newton's method for a system, with the error plot. (Lean) a local inverse from `ContDiffAt.toOpenPartialHomeomorph`.
- Algorithms: `examples/N2/newtonrn/`: Newton's method for systems, with the linear solve from A1's elimination (`alg:newton-rn`); `examples/N2/basins/`: the basin picture of `n2-newton-basins`.
- Lean: module `Math3/N2/Ch08InverseImplicit.lean`. Mathlib names: `ContractingWith.fixedPoint`, `HasStrictFDerivAt`, `ContDiffAt.hasStrictFDerivAt`, `hasStrictFDerivAt_of_hasFDerivAt_of_continuousAt`, `HasStrictFDerivAt.toOpenPartialHomeomorph`, `HasStrictFDerivAt.localInverse`, `HasStrictFDerivAt.to_localInverse`, `ContDiffAt.toOpenPartialHomeomorph` (inverse function theorem), `HasStrictFDerivAt.implicitFunction`, `HasStrictFDerivAt.implicitFunction_apply_image`, `HasStrictFDerivAt.map_implicitFunction_eq`, `ImplicitFunctionData`, `HasStrictFDerivAt.implicitFunctionOfProdDomain`, `implicitFunctionOfBivariate`, `hasStrictFDerivAt_implicitFunctionOfBivariate` (two variables). Mathlib's statements use complete normed spaces and strict derivatives; the book states its theorems on `EuclideanSpace` with C¹ hypotheses and proves them from Mathlib's. `thm:newton-rn` is proved in `Math3.N2` (target), else `def NewtonQuadraticConvergenceRn : Prop`.

**N2.C9 Lagrange multipliers.** 22 pages.

- Sections:
  - 9.1 Extrema on a curve in the plane: the gradient of f is parallel to the gradient of the constraint.
  - 9.2 The theorem of Lagrange for one constraint, from the implicit function theorem.
  - 9.3 Several constraints.
  - 9.4 Applications: the largest box, the distance to a surface, the inequality of means, the eigenvalues of a symmetric matrix as extreme values of a quadratic form on the sphere (link with A1).
  - 9.5 A word on inequality constraints, with a pointer to the volumes of optimization.
- Statements: `def:constrained-extremum`, `def:lagrange-multiplier`; `thm:lagrange-one-constraint`, `thm:lagrange-several-constraints`; `prop:rayleigh-quotient-extremum`.
- Figures (7): `n2-lagrange-tangency` (level curves of f touching the constraint curve); `n2-lagrange-gradients` (the two gradients parallel at the touching point); `n2-box-in-ellipsoid`; `n2-distance-to-surface`; `n2-rayleigh-sphere` (the quadratic form on the unit sphere, with its extreme points on the eigenvectors); `n2-two-constraints` (the curve where two surfaces meet); `n2-lagrange-failure` (a constraint with a zero gradient at the extremum).
- Exercises: ★ extrema with one constraint. ★★ the arithmetic and geometric mean inequality by multipliers; the closest point of a plane to the origin. ★★★ the maximum of a symmetric quadratic form on the sphere is the largest eigenvalue; an example where the multiplier rule fails because the constraint is degenerate. ★★★★ the isoperimetric inequality for polygons with n sides (Zenodorus, as reported by Pappus; a proof by multipliers). (Lean) the multiplier rule from `IsLocalExtrOn.exists_multipliers_of_hasStrictFDerivAt` for a given example.
- Lean: module `Math3/N2/Ch09Lagrange.lean`. Mathlib names: `IsLocalExtrOn.exists_linear_map_of_hasStrictFDerivAt`, `IsLocalExtrOn.exists_multipliers_of_hasStrictFDerivAt`, `IsLocalExtrOn.range_ne_top_of_hasStrictFDerivAt`.

**N2.C10 Multiple integrals.** 32 pages.

- Sections:
  - 10.1 The Riemann integral over a box, from N1, chapter 10, with partitions into sub-boxes.
  - 10.2 Continuous functions on boxes are integrable.
  - 10.3 Sets of content zero and of measure zero; the integral over a bounded region whose boundary has content zero.
  - 10.4 Fubini's theorem for continuous functions on a box, with a full proof.
  - 10.5 Regions between graphs, and the order of integration.
  - 10.6 Area, volume, mass, centre of mass, moments of inertia.
  - 10.7 Improper multiple integrals, briefly.
  - 10.8 A remark on what Lebesgue's integral changes (pointer to N6).
- Statements: `def:box`, `def:box-partition`, `def:riemann-integral-box`, `def:content-zero`, `def:jordan-measurable`, `def:integral-over-region`, `def:centre-of-mass`; `thm:continuous-integrable-box`, `thm:fubini-box`, `thm:fubini-region`; `prop:content-zero-graph`, `prop:volume-additive`.
- Figures (10): `n2-box-partition` (a box cut into sub-boxes); `n2-riemann-boxes` (columns under a surface); `n2-content-zero` (a curve covered by small squares of small total area); `n2-fubini-slices` (the volume as slices in x, then in y); `n2-region-type-1` (a region between two graphs y = g(x) and y = h(x)); `n2-region-type-2`; `n2-order-swap` (one region read in both orders); `n2-centre-of-mass` (a plate and its balance point); `n2-tetrahedron-volume`; `n2-fubini-failure` (a function on the unit square whose two iterated integrals differ).
- Exercises: ★ double and triple integrals over boxes and simple regions. ★★ change the order of integration; the volume of a tetrahedron and of a cone. ★★★ the graph of a continuous function has content zero; a function whose iterated integrals differ. ★★★★ the Basel sum Σ 1/n² = π²/6 from a double integral over the unit square (Calabi's change of variables; Beukers, Calabi and Kolk, 1993). (Compute) midpoint cubature against Monte Carlo on given regions, with errors. (Lean) Fubini for a continuous function on a rectangle from `MeasureTheory.integral_prod`.
- Algorithms: `examples/N2/cubature/`: midpoint and Simpson product rules on boxes, and Monte Carlo with its error estimate (`alg:cubature`, `alg:monte-carlo-integral`).
- Lean: module `Math3/N2/Ch10MultipleIntegrals.lean`. D7 applies: `Math3.N2.boxIntegral` in the Darboux form over box partitions, bridged for continuous functions to the Lebesgue integral of Mathlib over `Set.Icc a b` by the same route as N1, chapter 10 (`BoxIntegral.HasIntegral` with `BoxIntegral.IntegrationParams.Riemann`, `MeasureTheory.ContinuousOn.hasBoxIntegral`). Mathlib names: `MeasureTheory.integral_prod`, `MeasureTheory.integral_prod_symm`, `MeasureTheory.integral_integral_swap`, `MeasureTheory.setIntegral_prod`, `MeasureTheory.Measure.prod`, `MeasureTheory.volume_preserving_finTwoArrow`, `MeasureTheory.integral_fin_nat_prod_eq_prod`. Fubini over regions between graphs is proved in `Math3.N2` from `MeasureTheory.integral_prod` with an indicator function.

**N2.C11 Change of variables.** 29 pages.

- Sections:
  - 11.1 The linear case: a linear map multiplies volume by |det| (A1, determinant as volume).
  - 11.2 The change of variables theorem for a C¹ diffeomorphism, with the proof idea: small boxes go to near parallelograms.
  - 11.3 Polar coordinates; the Gaussian integral by polar coordinates (the second proof, after N1, chapter 12).
  - 11.4 Cylindrical and spherical coordinates.
  - 11.5 The volume of the ball in ℝ^n.
  - 11.6 Linear changes of variables and the Gaussian integral in ℝ^n.
- Statements: `def:diffeomorphism`, `def:jacobian-determinant`; `thm:linear-change-volume`, `thm:change-of-variables`, `thm:polar-integral`, `thm:spherical-integral`, `thm:volume-ball`; `prop:gaussian-integral-polar`, `prop:gaussian-integral-rn`.
- Figures (9): `n2-det-volume` (the unit square and its image parallelogram, area |det|); `n2-small-box-image` (a small box and its curved image, close to the parallelogram of the derivative); `n2-polar-area-element` (the polar rectangle of area r dr dθ); `n2-gaussian-polar` (the bell surface over the plane); `n2-spherical-element` (the spherical box of volume ρ² sin φ dρ dφ dθ); `n2-cylindrical-element`; `n2-ball-volumes` (the volume of the unit ball in ℝ^n as a function of n, with its peak at n = 5); `n2-ellipse-area` (an ellipse as the image of a disc); `n2-shear` (a shear that keeps area).
- Exercises: ★ integrals in polar, cylindrical and spherical coordinates. ★★ the area of an ellipse and the volume of an ellipsoid; the mass of a ball with density by radius. ★★★ the volume of the unit ball in ℝ^n by recursion; the Gaussian integral in ℝ^n with a symmetric positive definite matrix. ★★★★ the change of variables theorem in full for C¹ diffeomorphisms of open sets (Jacobi, 1841, for the formula; the proof by Schwartz, 1954, in the form used today). (Compute) the volume of the unit ball by Monte Carlo against the formula. (Lean) the area of a disc from `integral_comp_polarCoord_symm`.
- Lean: module `Math3/N2/Ch11ChangeOfVariables.lean`. Mathlib names: `MeasureTheory.Measure.addHaar_image_linearMap`, `MeasureTheory.integral_image_eq_integral_abs_det_fderiv_smul`, `MeasureTheory.integral_target_eq_integral_abs_det_fderiv_smul`, `polarCoord`, `integral_comp_polarCoord_symm`, `integral_gaussian`, `EuclideanSpace.volume_ball`, `InnerProductSpace.volume_ball`, `LinearMap.det`, `Matrix.det`. Spherical coordinates are not in Mathlib in this search; `thm:spherical-integral` is proved in `Math3.N2` from the general theorem with the map and its Jacobian determinant (target).

**N2.C12 Line integrals and vector fields.** 30 pages.

- Sections:
  - 12.1 Vector fields in the plane and in space; flow lines.
  - 12.2 The line integral of a function with respect to arc length; the line integral of a vector field (work).
  - 12.3 Independence of the parametrization, and reversal of orientation.
  - 12.4 Gradient fields and the gradient theorem: ∫ ∇f · dγ = f(end) − f(start).
  - 12.5 Conservative fields: path independence, closed curves, and the test ∂P/∂y = ∂Q/∂x on convex and star-shaped regions.
  - 12.6 The field (−y, x)/(x² + y²) on the punctured plane: closed but not a gradient, and the winding number.
- Statements: `def:vector-field`, `def:line-integral-scalar`, `def:line-integral-vector`, `def:conservative-field`, `def:closed-field`, `def:winding-number`; `thm:line-integral-reparametrization`, `thm:gradient-theorem`, `thm:conservative-iff-path-independent`, `thm:poincare-convex`; `prop:angle-form-not-exact`.
- Figures (9): `n2-vector-field-gallery` (four fields of the plane as arrows); `n2-flow-lines`; `n2-work-along-curve` (F and the velocity along a curve, with F · γ' as colour); `n2-reversal`; `n2-gradient-field-contours` (a gradient field across its level curves); `n2-path-independence` (two paths between the same points); `n2-star-shaped` (a star-shaped region and its centre); `n2-angle-field` (the field (−y, x)/(x² + y²) and a loop around 0); `n2-winding-number` (a curve that winds twice around a point).
- Exercises: ★ line integrals along given curves. ★★ find a potential for a given field; the work of a central force. ★★★ the angle field has integral 2π around the circle and is closed; the winding number of a closed curve is an integer. ★★★★ the fundamental theorem of algebra from the winding number (a proof in the spirit of Gauss's second proof, 1816). (Compute) line integrals by quadrature along sampled curves. (Lean) the gradient theorem for a given field from `curveIntegral_eq_intervalIntegral_deriv`.
- Lean: module `Math3/N2/Ch12LineIntegrals.lean`. D7 applies: the book's `Math3.N2.lineIntegral F γ a b := ∫ t in a..b, ⟪F (γ t), deriv γ t⟫` for a C¹ curve, bridged to Mathlib's `curveIntegral` of the 1-form x ↦ ⟪F x, ·⟫ along a `Path` by `curveIntegral_eq_intervalIntegral_deriv`. `thm:gradient-theorem` is proved in `Math3.N2` from that bridge and `intervalIntegral.integral_eq_sub_of_hasDerivAt`. Mathlib names: `curveIntegral`, `CurveIntegrable`, `curveIntegral_eq_intervalIntegral_deriv`, `curveIntegral_symm`, `curveIntegral_trans`, `curveIntegral_segment`, `curveIntegral_add`, `HasFDerivAt.curveIntegral_segment_source`, `Convex.exists_forall_hasFDerivAt_of_fderiv_symmetric` (closed implies exact on convex sets), `ContinuousMap.Homotopy.curveIntegral_add_curveIntegral_eq_of_hasFDerivWithinAt` (homotopy invariance). The star-shaped case of `thm:poincare-convex` is proved in `Math3.N2` (target), else stated for convex sets only.

**N2.C13 Green's theorem.** 24 pages.

- Sections:
  - 13.1 The statement for a rectangle, proved by Fubini and the fundamental theorem.
  - 13.2 Regions that are of both types of chapter 10 (elementary regions), with a full proof.
  - 13.3 Regions cut into elementary pieces; the cancellation of inner edges.
  - 13.4 The general statement for a region bounded by a piecewise C¹ simple closed curve, and what its proof needs (the Jordan curve theorem).
  - 13.5 Area by a line integral; the planimeter.
  - 13.6 The two forms: circulation and flux (divergence) in the plane.
- Statements: `def:elementary-region`, `def:positively-oriented-boundary`, `def:divergence-plane`, `def:scalar-curl`; `thm:green-rectangle`, `thm:green-elementary`, `thm:green-general`; `prop:area-line-integral`, `prop:green-flux-form`.
- Figures (8): `n2-green-rectangle` (the four sides of a rectangle with their orientation); `n2-green-elementary` (a region of both types with its boundary pieces); `n2-green-cancellation` (a region cut in two, the inner edge traversed twice in opposite senses); `n2-green-annulus` (an annulus with its two boundary circles oriented); `n2-planimeter` (the planimeter tracing a region); `n2-circulation-cells` (small circulations adding up to the boundary circulation); `n2-flux-boundary` (the outward normal along a boundary); `n2-shoelace` (the shoelace formula for a polygon as Green's theorem).
- Exercises: ★ line integrals by Green's theorem and the other way round. ★★ the area of an ellipse by a line integral; the shoelace formula. ★★★ Green's theorem for an annulus; the angle field and Green's theorem do not contradict each other. ★★★★ Pick's theorem for lattice polygons (Pick, 1899), with a proof by Green's theorem or by triangulation. (Compute) the shoelace formula and a planimeter simulation. (Lean) Green on a rectangle from `MeasureTheory.integral2_divergence_prod_of_hasFDerivAt`.
- Algorithms: `examples/N2/shoelace/`: the area of a polygon (`alg:shoelace`).
- Lean: module `Math3/N2/Ch13Green.lean`. `thm:green-rectangle` maps to `MeasureTheory.integral2_divergence_prod_of_hasFDerivAt` and `MeasureTheory.integral2_divergence_prod_of_hasFDerivAt_off_countable` (Green in divergence form on a rectangle), with the book's line integral form proved from them. `thm:green-elementary` is not in Mathlib; it is proved in `Math3.N2` from Fubini over regions between graphs and the fundamental theorem (target), else `def GreenElementary : Prop`. `thm:green-general` needs the Jordan curve theorem, which Mathlib does not have in this search: it is `def GreenTheorem : Prop`, stated for a region bounded by a piecewise C¹ simple closed curve given as a `Path`.

**N2.C14 Surfaces and surface integrals.** 28 pages.

- Sections:
  - 14.1 Parametrized surfaces: graphs, spheres, cylinders, tori, surfaces of revolution.
  - 14.2 The tangent plane and the normal vector r_u × r_v (cross product, recall of A1).
  - 14.3 Surface area: the formula ∬ |r_u × r_v|, and why inscribed polyhedra fail (the Schwarz lantern).
  - 14.4 Surface integrals of functions.
  - 14.5 Orientation; the flux of a vector field through a surface.
  - 14.6 Independence of the parametrization.
- Statements: `def:parametrized-surface`, `def:regular-surface-patch`, `def:normal-vector`, `def:surface-area`, `def:surface-integral-scalar`, `def:orientation-surface`, `def:flux-integral`; `thm:surface-area-reparametrization`, `thm:flux-reparametrization`; `prop:sphere-area`, `prop:graph-surface-area`.
- Figures (9): `n2-surface-patch` (a parameter grid on a domain and its image on a surface); `n2-tangent-vectors` (r_u, r_v and their cross product); `n2-surface-area-element` (a small curved patch and its parallelogram); `n2-schwarz-lantern` (inscribed polyhedra of a cylinder whose areas grow without bound); `n2-sphere-parametrization`; `n2-torus`; `n2-flux-through-surface` (a field crossing a surface, with the normal); `n2-mobius` (the Möbius band, which has no orientation); `n2-surface-of-revolution`.
- Exercises: ★ areas of spheres, cones and graphs. ★★ the flux of a radial field through a sphere; the area of a torus. ★★★ the Schwarz lantern; the area of a surface of revolution (Pappus's theorem). ★★★★ Archimedes's hat-box theorem: the projection of the sphere onto its circumscribed cylinder keeps area (Archimedes, *On the Sphere and Cylinder*). (Compute) surface area by quadrature on the parameter domain. (Lean) the cross product identities from `crossProduct`.
- Lean: module `Math3/N2/Ch14Surfaces.lean`. D7 applies in a weak form: the book's surface integral is its own definition, `Math3.N2.surfaceIntegral` over a parameter domain with the integrand times `‖r_u ×₃ r_v‖`, because Mathlib has no surface integral; Mathlib has the Hausdorff measure `MeasureTheory.Measure.hausdorffMeasure` but not the area formula, so the bridge is `def SurfaceAreaEqHausdorff : Prop` (D6) and the book's definition stands on its own. Mathlib names: `crossProduct`, `cross_anticomm`, `dot_self_cross`, `Matrix.det_fin_three`, `fderiv`.

**N2.C15 The theorems of Stokes and Gauss.** 32 pages.

- Sections:
  - 15.1 Curl and divergence in ℝ³, and their meaning as circulation density and source density.
  - 15.2 Stokes's theorem for a surface given by one chart over a rectangle, proved from Green's theorem and the chain rule.
  - 15.3 Stokes's theorem for surfaces made of several patches with matching boundaries, stated.
  - 15.4 Gauss's divergence theorem for a box, proved from Fubini; for elementary solids, proved in the same way.
  - 15.5 The general statements and their hypotheses.
  - 15.6 Applications: Gauss's law for the electric field, conservation laws, the continuity equation.
  - 15.7 grad, curl, div and the identities curl grad = 0 and div curl = 0.
- Statements: `def:curl`, `def:divergence`, `def:elementary-solid`; `thm:stokes-patch`, `thm:stokes-surface`, `thm:gauss-box`, `thm:gauss-elementary`, `thm:gauss-general`; `prop:curl-grad-zero`, `prop:div-curl-zero`.
- Figures (10): `n2-curl-paddle` (a paddle wheel turning in a field); `n2-divergence-source` (a source, a sink and a field with zero divergence); `n2-stokes-patch` (a surface over a rectangle and its boundary curve, with the orientations matching); `n2-stokes-same-boundary` (two surfaces with the same boundary circle); `n2-gauss-box` (the six faces of a box with outward normals); `n2-gauss-elementary` (a solid between two graphs); `n2-gauss-law` (a charge inside a closed surface and the flux); `n2-continuity-equation` (fluid entering and leaving a small box); `n2-vector-identities` (the chain grad, curl, div with zero compositions); `n2-stokes-cancellation` (patches whose shared edges cancel).
- Exercises: ★ curl and divergence of given fields; flux by Gauss's theorem. ★★ the flux of the inverse square field through spheres and through any surface around the origin; Stokes for a hemisphere and for a disc with the same boundary. ★★★ Stokes's theorem for a patch in full; Gauss for a solid between two graphs. ★★★★ Gauss's law and the inverse square field: the flux through a closed surface is 4π times the enclosed charge (Gauss, 1813, for the theorem in the setting of attraction of ellipsoids). (Compute) flux through a box face by face against the volume integral of the divergence. (Lean) Gauss on a box from `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable`.
- Lean: module `Math3/N2/Ch15StokesGauss.lean`. Mathlib has the divergence theorem on boxes in ℝ^(n+1): `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable`, `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable'`, `MeasureTheory.integral_divergence_prod_Icc_of_hasFDerivAt_off_countable_of_le`, `BoxIntegral.hasIntegral_GP_divergence_of_forall_hasDerivWithinAt`; `thm:gauss-box` maps to them. `thm:stokes-patch` is not in Mathlib; it is proved in `Math3.N2` from `thm:green-rectangle`, the chain rule and the book's surface integral (target), else `def StokesPatch : Prop`. `thm:gauss-elementary` is a target in `Math3.N2`, else `def GaussElementary : Prop`. `thm:stokes-surface` and `thm:gauss-general` are `def StokesTheorem : Prop` and `def GaussTheorem : Prop` (D6), because Mathlib has no surfaces with boundary and no surface integrals. `prop:curl-grad-zero` and `prop:div-curl-zero` follow from `second_derivative_symmetric`.

**N2.C16 A first look at differential forms.** 24 pages.

- Sections:
  - 16.1 Why forms: the three theorems of chapters 13 and 15 look alike.
  - 16.2 1-forms on open sets of ℝ^n: dx_i and their combinations; line integrals of 1-forms (recall of chapter 12).
  - 16.3 k-forms: the wedge product and the determinant (A1); the basis dx_I.
  - 16.4 The exterior derivative d, and d ∘ d = 0; grad, curl and div as d in ℝ³.
  - 16.5 Pullback by a smooth map, and the change of variables formula as the pullback of an n-form.
  - 16.6 Integrals of k-forms over k-cubes, and Stokes's theorem for cubes: ∫ dω = ∫ ω over the boundary.
  - 16.7 The Poincaré lemma on star-shaped sets, stated; a pointer to G4 Manifolds.
- Statements: `def:differential-1-form`, `def:k-form`, `def:wedge-product`, `def:exterior-derivative`, `def:pullback-form`, `def:closed-form`, `def:exact-form`, `def:singular-cube`, `def:integral-form-cube`; `thm:d-squared-zero`, `thm:pullback-commutes-d`, `thm:stokes-cube`, `thm:poincare-lemma`.
- Figures (8): `n2-forms-table` (grad, curl, div against d on 0-, 1- and 2-forms in ℝ³); `n2-one-form-levels` (a 1-form drawn as stacks of level lines); `n2-wedge-area` (dx ∧ dy measuring the oriented area of a parallelogram); `n2-pullback` (a form on the target pulled back to the domain of a map); `n2-cube-boundary` (the faces of a 2-cube with their signs); `n2-stokes-unified` (the fundamental theorem, Green, Stokes and Gauss as one picture); `n2-closed-not-exact` (the angle form again, as a 1-form on the punctured plane); `n2-star-shaped-homotopy` (the cone construction in the Poincaré lemma).
- Exercises: ★ compute d of given forms; wedge products in ℝ³. ★★ d ∘ d = 0 for 0-forms in ℝ³ is curl grad = 0; pullbacks by polar coordinates. ★★★ Stokes's theorem for a 2-cube from Green's theorem; the Poincaré lemma for 1-forms on a star-shaped set. ★★★★ the Poincaré lemma for k-forms by the cone construction (Poincaré, 1887; the proof in Spivak, *Calculus on Manifolds*, 1965). (Lean) d ∘ d = 0 from `extDeriv_extDeriv` on an example.
- Lean: module `Math3/N2/Ch16DifferentialForms.lean`. D7 applies: the book's forms are coefficient functions on the basis dx_I, `Math3.N2.Form n k`, with a bridge to Mathlib's forms as maps into `ContinuousAlternatingMap` and the book's d to `extDeriv`. Mathlib names: `ContinuousAlternatingMap`, `extDeriv`, `extDerivWithin`, `extDeriv_extDeriv` (d ∘ d = 0), `extDeriv_pullback`, `Matrix.det`. Mathlib has no integration of forms over cubes or chains in this search: the book's `integral_form_cube` is its own definition, and `thm:stokes-cube` is proved in `Math3.N2` from `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable` (target), else `def StokesCube : Prop`. `thm:poincare-lemma` for k-forms is `def PoincareLemma : Prop`; its 1-form case is `Convex.exists_forall_hasFDerivAt_of_fderiv_symmetric`.

Budget change (2026-12-21, tamnd/math3-handbook#2507). Planned figures, exercises and proofs exceed the first estimate; trims done in tamnd/math3-handbook#2646 and #2647. After the trim Chapter 12 takes about 31.7 bare pages, and the rest is definitions, proofs, worked examples, figures and code. Its budget goes from 28 to 30 pages, so that it is within 8 percent, and Chapter 2 (20.5 bare pages) goes from 24 to 22. Chapter 13 takes about 24.2 bare pages after its trim and keeps its 24. The sum of the chapter budgets stays 425.

## 5. D1 Discrete Mathematics

**Place in the map.** Code D1, shelf D, undergraduate, year 1. Prerequisite: F1. Budget 450 pages, 16 chapters. In `volumes.json` D1 requires F1. D1 is the home of counting, of recurrences and generating functions in the first year, of graphs, trees, matchings and colorings in the first year, of the finite probability space, and of the O-notation. D2 Combinatorics and D3 Graph Theory go deeper; P1 generalizes the finite probability space; C2 Algorithms takes the analysis of algorithms further.

**The reader and the outcome.** The reader knows F1: sets, functions, induction, binomial coefficients, divisibility and finite cardinality. The reader does not need N1 or A1; where a section uses a limit or a matrix it is marked as a link (section 9). At the end the reader can: count arrangements and selections and prove the count by a bijection or a double count; use the pigeonhole principle and inclusion-exclusion; solve linear recurrences and use generating functions; prove the basic theorems on graphs, trees, matchings and colorings and run the algorithms behind them; prove the small Ramsey facts; compute probabilities and expectations on finite spaces; and state and prove the running time of a simple algorithm in O-notation.

**Parts.** Part I Counting (chapters 1 to 5). Part II Recurrences and generating functions (chapters 6 to 8). Part III Graphs (chapters 9 to 14). Part IV Chance and cost (chapters 15 and 16).

**D1.C1 Counting principles.** 22 pages.

- Sections:
  - 1.1 What it means to count: a bijection with {1, ..., n} (recall of F1, chapter 10).
  - 1.2 The sum rule for disjoint unions.
  - 1.3 The product rule and its general form for sequences of choices.
  - 1.4 Counting functions, subsets and words.
  - 1.5 The bijection principle and double counting.
  - 1.6 The handshake count as a first double count.
- Statements: `def:finite-count`, `def:word`; `thm:sum-rule`, `thm:product-rule`, `thm:count-functions`, `thm:count-subsets`, `thm:double-counting`; `prop:handshake-count`.
- Figures (7): `d1-sum-rule` (two disjoint sets and their union); `d1-product-tree` (the tree of choices for a two step process); `d1-function-arrows` (all maps from a 2 set to a 3 set); `d1-subsets-bits` (subsets of a 3 set and their bit strings); `d1-double-count-matrix` (a 0 and 1 matrix counted by rows and by columns); `d1-licence-plates`; `d1-bijection-proof` (a bijection between two families drawn as arrows).
- Exercises: ★ counts of words, plates, passwords. ★★ the number of divisors of n from its prime factors; the number of subsets with an even number of elements. ★★★ double count proofs of Σ k C(n, k) = n 2^(n−1); the number of functions from an m set onto a 2 set. ★★★★ the number of n by n 0 and 1 matrices with all row sums and column sums 1 is n!, and with sums 2 a formula by recursion (Anand, Dumir and Gupta, 1966, for the case of sums 2 by generating functions). (Compute) count by brute force and compare with the formula. (Lean) the product rule from `Fintype.card_prod`.
- Algorithms: `examples/D1/enumerate/`: list all subsets and all words of length k, with the counts (`alg:enumerate-subsets`).
- Lean: module `Math3/D1/Ch01Counting.lean`. D7 does not apply: the book's count is `Fintype.card` and `Finset.card`, as in F1, chapter 10. Mathlib names: `Fintype.card`, `Finset.card`, `Fintype.card_sum`, `Fintype.card_prod`, `Fintype.card_fun`, `Fintype.card_pi`, `Fintype.card_finset`, `Finset.card_powerset`, `Finset.card_product`, `Finset.card_sigma`, `Finset.card_biUnion`, `Finset.card_eq_of_equiv`, `Finset.sum_comm`, `Finset.sum_const`, `Finset.sum_boole`.

**D1.C2 Permutations and combinations.** 22 pages.

- Sections:
  - 2.1 Arrangements: permutations and falling factorials.
  - 2.2 Selections: combinations, the count n!/(k!(n − k)!) and its proof from the product rule.
  - 2.3 Selections with repetition: stars and bars and the multichoose numbers.
  - 2.4 Words with given letter counts: multinomial coefficients.
  - 2.5 Circular arrangements and counting up to symmetry, in a first form (division by the size of the symmetry when no arrangement is fixed).
  - 2.6 A table of the twelve basic counts of balls into boxes (Rota's twelvefold way), the parts not yet proved marked with the chapter that proves them.
- Statements: `def:permutation`, `def:falling-factorial`, `def:combination`, `def:multiset-selection`, `def:multinomial-coefficient`; `thm:count-permutations`, `thm:count-injections`, `thm:count-combinations`, `thm:stars-and-bars`, `thm:multinomial-count`.
- Figures (7): `d1-permutations-tree` (the tree of permutations of three letters); `d1-stars-bars` (a selection with repetition as stars and bars); `d1-anagrams` (the anagrams of a short word grouped); `d1-round-table` (rotations of a seating); `d1-twelvefold-way` (the table of the twelve counts); `d1-lattice-paths` (lattice paths as words in E and N); `d1-necklace-rotations` (necklaces of four beads in two colors).
- Exercises: ★ counts of committees, seatings, anagrams. ★★ lattice paths through a given point; solutions of x₁ + ... + x_k = n in nonnegative integers. ★★★ the count of k-subsets of {1, ..., n} with no two consecutive elements; the multinomial theorem by counting. ★★★★ the number of necklaces of n beads in k colors by Burnside's lemma, with the lemma proved by double counting (Burnside, 1897, after Cauchy and Frobenius). (Compute) list the permutations of n in lexicographic order. (Lean) the count of injections from `Fintype.card_embedding_eq`.
- Algorithms: `examples/D1/permutations/`: next permutation in lexicographic order and Heap's algorithm (`alg:next-permutation`).
- Lean: module `Math3/D1/Ch02Selections.lean`. Mathlib names: `Fintype.card_perm`, `Fintype.card_embedding_eq`, `Nat.descFactorial`, `Finset.card_powersetCard`, `Nat.choose_mul_factorial_mul_factorial`, `Nat.multichoose`, `Sym.card_sym_eq_multichoose`, `Nat.multinomial`, `Finset.sum_pow_eq_sum_piAntidiag_of_commute` (the multinomial theorem), `MulAction.card_eq_sum_card_group_div_card_stabilizer` (Burnside's lemma).

**D1.C3 Binomial coefficients.** 25 pages.

- Sections:
  - 3.1 The two meanings of C(n, k): Pascal's rule (F1, chapter 7) and the number of k-subsets; the theorem that they agree.
  - 3.2 Identities by counting: symmetry, the hockey stick, Vandermonde.
  - 3.3 Identities by the binomial theorem: alternating sums, Σ k C(n, k).
  - 3.4 The central binomial coefficient and bounds for it.
  - 3.5 Lattice paths, the reflection principle and the ballot problem.
  - 3.6 Binomial coefficients modulo a prime: Lucas's theorem stated, the case of rows 2^k proved.
- Statements: `def:lattice-path`, `def:central-binomial`; `thm:choose-counts-subsets`, `thm:vandermonde`, `thm:hockey-stick`, `thm:reflection-principle`, `thm:ballot`; `prop:central-binomial-bounds`, `prop:pascal-mod-2`.
- Figures (8): `d1-pascal-identities` (Pascal's triangle with the hockey stick and the symmetry marked); `d1-vandermonde` (a committee of men and women); `d1-central-binomial` (the row n = 20 as a bar chart, with its peak); `d1-reflection` (a lattice path that touches the line and its reflection); `d1-ballot-paths`; `d1-sierpinski-pascal` (Pascal's triangle modulo 2, the Sierpiński pattern); `d1-binomial-rows` (rows of Pascal's triangle as curves, scaled); `d1-subset-chain` (subsets of {1, 2, 3} as a cube, by size).
- Exercises: ★ evaluate sums of binomial coefficients. ★★ Vandermonde by counting and by the binomial theorem; Σ C(n, k)² = C(2n, n). ★★★ the ballot theorem by reflection; 4^n/(2n + 1) ≤ C(2n, n) ≤ 4^n. ★★★★ Lucas's theorem in full (Lucas, 1878). (Compute) Pascal's triangle modulo 2 and modulo 3 as an image. (Lean) Vandermonde from `Nat.add_choose_eq`; the bound from `Nat.four_pow_le_two_mul_self_mul_centralBinom`.
- Lean: module `Math3/D1/Ch03Binomial.lean`. `thm:choose-counts-subsets` is `Finset.card_powersetCard`. Mathlib names: `Nat.choose`, `Nat.choose_symm`, `Nat.add_choose_eq`, `Nat.sum_range_choose`, `Nat.sum_range_choose_halfway`, `Nat.centralBinom`, `Nat.four_pow_le_two_mul_self_mul_centralBinom`, `Choose.lucas_theorem`, `Finset.card_powersetCard`. The reflection principle and the ballot theorem are proved in `Math3.D1` with paths as lists of steps (the Archive of Mathlib has a ballot problem, which the book does not import).

**D1.C4 The pigeonhole principle.** 21 pages: 19 for the text, and 2 for the six `::: lean` boxes, which the Lean ties added (the PDF build went from 22 to 24 pages with 24 more words).

- Sections:
  - 4.1 The principle: no injection from n + 1 elements into n (recall of F1, chapter 10).
  - 4.2 The general form: some box holds at least ⌈m/n⌉ objects.
  - 4.3 Classic uses: equal sums, divisibility among n + 1 numbers from {1, ..., 2n}, points in a square.
  - 4.4 Dirichlet's approximation theorem.
  - 4.5 The Erdős-Szekeres theorem on monotone subsequences.
  - 4.6 The infinite pigeonhole principle, as a bridge to chapter 14.
- Statements: `thm:pigeonhole`, `thm:pigeonhole-general`, `thm:dirichlet-approximation`, `thm:erdos-szekeres`, `thm:pigeonhole-infinite`; `prop:divisor-pair`.
- Figures (6): `d1-pigeons` (n + 1 objects in n boxes); `d1-square-points` (five points in a unit square, two close); `d1-dirichlet-circle` (the fractional parts of kα on a circle, two close); `d1-erdos-szekeres-labels` (a sequence with the pair labels of the proof); `d1-monotone-subsequence` (a permutation plot with a long increasing subsequence marked); `d1-divisor-chains` (the chains m 2^k in {1, ..., 2n}).
- Exercises: ★ direct uses of the principle. ★★ among n + 1 numbers from {1, ..., 2n} one divides another; in a party two people have the same number of friends. ★★★ Erdős-Szekeres in full; Dirichlet's approximation. ★★★★ the length of the longest increasing subsequence of a random permutation is about 2√n, stated, with a simulation (Vershik and Kerov, 1977; Logan and Shepp, 1977). (Compute) the longest increasing subsequence by patience sorting. (Lean) the pigeonhole principle from `Fintype.exists_ne_map_eq_of_card_lt`.
- Algorithms: `examples/D1/lis/`: patience sorting for the longest increasing subsequence in O(n log n) (`alg:patience-sorting`).
- Lean: module `Math3/D1/Ch04Pigeonhole.lean`. Mathlib names: `Fintype.exists_ne_map_eq_of_card_lt`, `Finset.exists_ne_map_eq_of_card_lt_of_maps_to`, `Finset.exists_le_card_fiber_of_mul_le_card_of_maps_to`, `Finset.card_le_mul_card_image`, `Finite.exists_infinite_fiber`, `Real.exists_int_int_abs_mul_sub_le` (Dirichlet). Erdős-Szekeres is in the Archive of Mathlib, not in Mathlib; it is proved in `Math3.D1`.

**D1.C5 Inclusion and exclusion.** 24 pages.

- Sections:
  - 5.1 Two and three sets, with Venn diagrams.
  - 5.2 The general principle, proved by counting how often each element is counted.
  - 5.3 Derangements, and the limit 1/e of their proportion (marked as using N1).
  - 5.4 Surjections and the Stirling numbers of the second kind by a formula.
  - 5.5 Euler's totient function by inclusion-exclusion.
  - 5.6 Bonferroni inequalities.
- Statements: `def:derangement`, `def:surjection-count`, `def:euler-totient`; `thm:inclusion-exclusion`, `thm:derangement-count`, `thm:surjection-count`, `thm:totient-formula`, `thm:bonferroni`.
- Figures (8): `d1-venn-two`; `d1-venn-three` (the regions and the signs); `d1-inclusion-exclusion-count` (one element counted with signs 1, −3, 3, −1); `d1-derangements-hats` (hats returned to the wrong owners); `d1-derangement-ratio` (D_n/n! approaching 1/e); `d1-surjection-boxes` (balls into boxes with no box empty); `d1-totient-sieve` (the numbers up to 30 with multiples of 2, 3, 5 crossed out); `d1-bonferroni-bounds` (partial sums above and below the true value).
- Exercises: ★ counts with two or three conditions. ★★ the number of integers up to 1000 divisible by none of 2, 3, 5; the recurrence D_n = (n − 1)(D_{n−1} + D_{n−2}). ★★★ the surjection formula; φ(n) = n ∏ (1 − 1/p). ★★★★ the ménage problem (Lucas, 1891; the formula of Touchard, 1934). (Compute) derangements by brute force for n ≤ 9 against the formula. (Lean) the totient of a prime power from `Nat.totient_prime_pow`.
- Algorithms: `examples/D1/sieve/`: the sieve of Eratosthenes and the totient sieve (`alg:totient-sieve`).
- Lean: module `Math3/D1/Ch05InclusionExclusion.lean`. Mathlib names: `Finset.card_union_add_card_inter`, `Finset.inclusion_exclusion_card_biUnion`, `Finset.inclusion_exclusion_sum_biUnion`, `derangements`, `numDerangements`, `card_derangements_eq_numDerangements`, `numDerangements_sum`, `Nat.totient`, `Nat.totient_eq_card_coprime`, `Nat.totient_prime_pow`, `Nat.sum_totient`. The surjection formula and the Bonferroni inequalities are proved in `Math3.D1`.

**D1.C6 Recurrences.** 26 pages.

- Sections:
  - 6.1 Recurrences as definitions (F1, chapter 7): towers of Hanoi, Fibonacci, the number of regions of n lines.
  - 6.2 Linear recurrences with constant coefficients: the characteristic polynomial, distinct roots.
  - 6.3 Repeated roots.
  - 6.4 Inhomogeneous recurrences: a particular solution plus the homogeneous ones.
  - 6.5 Binet's formula and the golden ratio.
  - 6.6 Recurrences that are not linear: a first look, with the divide and conquer form T(n) = aT(n/b) + f(n) left to chapter 16.
- Statements: `def:linear-recurrence`, `def:characteristic-polynomial`; `thm:distinct-roots-solution`, `thm:repeated-roots-solution`, `thm:inhomogeneous-solution`, `thm:binet`; `prop:hanoi-moves`, `prop:lines-regions`.
- Figures (8): `d1-hanoi` (the towers of Hanoi with three discs and the seven moves); `d1-lines-regions` (n lines in general position and the regions); `d1-fibonacci-rabbits`; `d1-golden-spiral`; `d1-fibonacci-ratio` (F_{n+1}/F_n approaching φ); `d1-domino-tilings` (tilings of a 2 by n strip, counted by Fibonacci); `d1-recurrence-growth` (solutions with roots 2, 1 and −1 on a log scale); `d1-characteristic-roots` (the roots in the plane for a few recurrences).
- Exercises: ★ solve given linear recurrences. ★★ tilings of a 2 by n strip; the number of binary words without two consecutive 1s. ★★★ the solution with a repeated root; Fibonacci identities from Binet's formula. ★★★★ the Fibonacci numbers modulo m are periodic, and the period for m = 10 is 60 (Wall, 1960). (Compute) Fibonacci numbers by the recurrence, by fast doubling and by Binet in floating point, with the point where floating point fails. (Lean) Binet's formula from `Real.coe_fib_eq`.
- Algorithms: `examples/D1/fibonacci/`: fast doubling and the comparison with `float64` (`alg:fast-doubling`).
- Lean: module `Math3/D1/Ch06Recurrences.lean`. Mathlib names: `LinearRecurrence`, `LinearRecurrence.IsSolution`, `LinearRecurrence.solSpace`, `LinearRecurrence.geom_sol_iff_root_charPoly`, `Nat.fib`, `Nat.fib_add_two`, `Nat.fib_add`, `Nat.fib_gcd`, `Real.goldenRatio`, `Real.goldenConj`, `Real.coe_fib_eq`, `Real.goldenRatio_sq`. The repeated roots case is proved in `Math3.D1`.

**D1.C7 Generating functions.** 29 pages.

- Sections:
  - 7.1 A sequence as a formal power series; sums and products; the product as a convolution.
  - 7.2 The geometric series 1/(1 − x) and its relatives, as formal identities.
  - 7.3 Solving linear recurrences with generating functions and partial fractions.
  - 7.4 The Catalan numbers: binary trees, parenthesizations, Dyck paths; the generating function equation and the formula.
  - 7.5 Integer partitions and Euler's product; odd parts and distinct parts.
  - 7.6 Exponential generating functions: derangements and set partitions again.
  - 7.7 When a formal series is a function (marked as using N1, chapter 15).
- Statements: `def:formal-power-series`, `def:ordinary-generating-function`, `def:exponential-generating-function`, `def:catalan-number`, `def:integer-partition`; `thm:geometric-series-formal`, `thm:catalan-formula`, `thm:euler-partition-product`, `thm:odd-equals-distinct`; `prop:convolution-product`.
- Figures (9): `d1-convolution` (coefficients of a product as sums along diagonals); `d1-binary-trees` (the five binary trees with three nodes); `d1-dyck-paths` (Dyck paths of length 6); `d1-triangulations` (the triangulations of a hexagon); `d1-catalan-bijections` (a tree, a path and a parenthesization that match); `d1-ferrers` (the Ferrers diagram of a partition and its conjugate); `d1-odd-distinct` (Glaisher's bijection on an example); `d1-partition-growth` (p(n) on a log scale); `d1-egf-derangements`.
- Exercises: ★ the generating functions of simple sequences. ★★ solve a recurrence by generating functions; the number of ways to make change. ★★★ the Catalan formula by the generating function; odd parts equal distinct parts by Glaisher's bijection and by Euler's product. ★★★★ Euler's pentagonal number theorem and its recurrence for p(n), with Franklin's bijective proof (Franklin, 1881). (Compute) p(n) by the pentagonal recurrence up to n = 1000 with big integers. (Lean) the Catalan formula from `catalan_eq_centralBinom_div`.
- Algorithms: `examples/D1/partitions/`: p(n) by dynamic programming and by the pentagonal recurrence (`alg:partition-numbers`).
- Lean: module `Math3/D1/Ch07GeneratingFunctions.lean`. D7 does not apply: the book's formal power series is `PowerSeries ℚ` or `PowerSeries ℤ`. Mathlib names: `PowerSeries`, `PowerSeries.coeff`, `PowerSeries.mk`, `PowerSeries.coeff_mul`, `PowerSeries.invUnitsSub`, `catalan`, `catalan_succ`, `catalan_eq_centralBinom_div`, `Nat.Partition`, `Nat.Partition.odds`, `Nat.Partition.distincts`, `Nat.Partition.card_odds_eq_card_distincts`. The pentagonal number theorem is `def PentagonalNumberTheorem : Prop` unless a proof is in reach.

**D1.C8 Set partitions, integer partitions and Stirling numbers.** 21 pages.

- Sections:
  - 8.1 Set partitions and the Stirling numbers of the second kind; their recurrence.
  - 8.2 The Bell numbers.
  - 8.3 Permutations by cycles and the Stirling numbers of the first kind.
  - 8.4 Integer partitions with given numbers of parts; the conjugate partition.
  - 8.5 A table that links the counts of chapters 2, 5 and 8.
- Statements: `def:set-partition`, `def:stirling-second`, `def:bell-number`, `def:cycle-decomposition`, `def:stirling-first`; `thm:stirling-second-recurrence`, `thm:stirling-first-recurrence`, `thm:cycle-decomposition-unique`, `thm:conjugate-partition`; `prop:powers-by-falling-factorials`.
- Figures (6): `d1-set-partitions` (the partitions of {1, 2, 3, 4} as blocks); `d1-stirling-triangle`; `d1-bell-triangle`; `d1-permutation-cycles` (a permutation as arrows forming cycles); `d1-conjugate-partition` (a Ferrers diagram and its transpose); `d1-counting-table` (the twelvefold way table, now complete).
- Exercises: ★ small Stirling and Bell numbers by hand. ★★ x^n = Σ S(n, k) x(x − 1)...(x − k + 1); the number of permutations with one cycle. ★★★ the recurrences in full; the number of partitions of n into at most k parts equals the number into parts of size at most k. ★★★★ Dobiński's formula B_n = (1/e) Σ k^n/k! (Dobiński, 1877). (Compute) the Stirling and Bell triangles. (Lean) the cycle type of a permutation from `Equiv.Perm.cycleType`.
- Lean: module `Math3/D1/Ch08Partitions.lean`. D7 does not apply to the Stirling numbers: Mathlib defines `Nat.stirlingFirst` and `Nat.stirlingSecond` by the recurrences of the text, and the book uses them. Mathlib has no Bell numbers in this search, so the book defines `Math3.D1.bell` as the sum of the Stirling numbers of the second kind. The counting theorems (`thm:stirling-second-recurrence` as a count of set partitions, `thm:cycle-decomposition-unique` as a count of permutations) are proved in `Math3.D1` against `Finpartition` and `Equiv.Perm.cycleType`. Mathlib names: `Finpartition`, `Finpartition.card_parts_le_card`, `Equiv.Perm.cycleType`, `Equiv.Perm.card_fixedPoints`, `Nat.Partition`, `Nat.Partition.card_restricted_eq_card_countRestricted`.

**D1.C9 Graphs.** 26 pages.

- Sections:
  - 9.1 Graphs as models: maps, networks, schedules.
  - 9.2 Simple graphs: vertices, edges, adjacency, degree.
  - 9.3 The handshake lemma and its corollary on odd degrees.
  - 9.4 Special graphs: complete, cycle, path, complete bipartite, hypercube, Petersen.
  - 9.5 Subgraphs, induced subgraphs, complements.
  - 9.6 Isomorphism, and invariants that tell graphs apart.
  - 9.7 Data structures: adjacency lists and adjacency matrices; the matrix is a table here, and its algebra is in section 9 of this file (link to A1).
- Statements: `def:simple-graph`, `def:degree`, `def:subgraph`, `def:induced-subgraph`, `def:complement-graph`, `def:graph-isomorphism`, `def:bipartite-graph`; `thm:handshake`, `thm:odd-degree-even`; `prop:isomorphism-invariants`.
- Figures (8): `d1-konigsberg` (the bridges and the graph); `d1-graph-gallery` (K_5, C_6, P_4, K_{3,3}, Q_3, Petersen); `d1-handshake` (a graph with degrees written at the vertices); `d1-subgraph-induced` (a subgraph that is not induced and one that is); `d1-complement` (a graph and its complement); `d1-isomorphic-pair` (two drawings of one graph); `d1-non-isomorphic` (two graphs with the same degrees that are not isomorphic); `d1-adjacency` (a graph, its adjacency lists and its adjacency table).
- Exercises: ★ degrees, complements, small isomorphism checks. ★★ no graph has degrees 3, 3, 3, 1; the number of labelled graphs on n vertices. ★★★ a graph and its complement on 6 vertices: one has a triangle (prepares chapter 14); a self-complementary graph has n ≡ 0 or 1 mod 4. ★★★★ the Erdős-Gallai criterion for degree sequences (Erdős and Gallai, 1960), with the Havel-Hakimi algorithm. (Compute) Havel-Hakimi. (Lean) the handshake lemma from `SimpleGraph.sum_degrees_eq_twice_card_edges`.
- Algorithms: `examples/D1/graphs/`: a graph type with adjacency lists, read from a text format, shared by chapters 9 to 14 (`alg:graph-type`); `examples/D1/havelhakimi/` (`alg:havel-hakimi`).
- Lean: module `Math3/D1/Ch09Graphs.lean`. D7 does not apply: the book's graph is `SimpleGraph V` with `V` a `Fintype`. Mathlib names: `SimpleGraph`, `SimpleGraph.degree`, `SimpleGraph.neighborFinset`, `SimpleGraph.sum_degrees_eq_twice_card_edges`, `SimpleGraph.even_card_odd_degree_vertices`, `SimpleGraph.completeGraph`, `SimpleGraph.cycleGraph`, `SimpleGraph.pathGraph`, `completeBipartiteGraph`, `SimpleGraph.Iso`, `SimpleGraph.Dart`, `SimpleGraph.adjMatrix`, `SimpleGraph.minDegree`, `SimpleGraph.maxDegree`.

**D1.C10 Walks, paths and connectivity.** 24 pages.

- Sections:
  - 10.1 Walks, trails, paths and cycles.
  - 10.2 Connected graphs and connected components; the reachability relation is an equivalence (F1, chapter 6).
  - 10.3 Distance and breadth-first search, with its proof of correctness.
  - 10.4 Depth-first search; bridges.
  - 10.5 Euler's theorem on Eulerian trails, with Hierholzer's algorithm.
  - 10.6 Hamiltonian cycles: Dirac's theorem, and why no simple test is known (a pointer to C2).
  - 10.7 Bipartite graphs are those with no odd cycle.
- Statements: `def:walk`, `def:trail`, `def:path`, `def:cycle`, `def:connected`, `def:connected-component`, `def:graph-distance`, `def:eulerian-trail`, `def:hamiltonian-cycle`, `def:bridge`; `thm:bfs-distance`, `thm:euler-trail`, `thm:dirac`, `thm:bipartite-odd-cycle`; `prop:walk-contains-path`.
- Figures (8): `d1-walk-trail-path` (the same graph with a walk, a trail and a path); `d1-components`; `d1-bfs-layers` (the layers of breadth-first search from a vertex); `d1-dfs-tree` (the tree and back edges of depth-first search); `d1-euler-circuit` (Hierholzer's splicing of cycles); `d1-hamilton-dodecahedron` (Hamilton's game on the dodecahedron); `d1-dirac-rotation` (the rotation step in the proof of Dirac's theorem); `d1-odd-cycle-bipartite` (a two coloring and an odd cycle that blocks it).
- Exercises: ★ find paths, components, distances. ★★ a graph with minimum degree k has a path of length k; Euler trails in given graphs. ★★★ Dirac's theorem in full; the bipartite criterion. ★★★★ the Bondy-Chvátal closure and Ore's theorem (Ore, 1960; Bondy and Chvátal, 1976). (Compute) breadth-first and depth-first search on a maze; Hierholzer's algorithm. (Lean) the Euler parity condition from `SimpleGraph.Walk.IsEulerian.even_degree_iff`.
- Algorithms: `examples/D1/bfs/` (`alg:bfs`), `examples/D1/dfs/` (`alg:dfs`), `examples/D1/euler/` (`alg:hierholzer`).
- Lean: module `Math3/D1/Ch10Connectivity.lean`. Mathlib names: `SimpleGraph.Walk`, `SimpleGraph.Walk.length`, `SimpleGraph.Walk.IsTrail`, `SimpleGraph.Walk.IsPath`, `SimpleGraph.Walk.IsCycle`, `SimpleGraph.Walk.toPath`, `SimpleGraph.Walk.bypass`, `SimpleGraph.Reachable`, `SimpleGraph.Preconnected`, `SimpleGraph.Connected`, `SimpleGraph.ConnectedComponent`, `SimpleGraph.dist`, `SimpleGraph.IsBridge`, `SimpleGraph.Walk.IsEulerian`, `SimpleGraph.Walk.IsEulerian.even_degree_iff`, `SimpleGraph.Walk.IsEulerian.card_odd_degree`, `SimpleGraph.Walk.IsHamiltonian`, `SimpleGraph.Walk.IsHamiltonianCycle`, `SimpleGraph.IsHamiltonian`, `SimpleGraph.isBipartite_iff_forall_walk_even_length`. The converse of Euler's theorem (even degrees give an Eulerian circuit) and Dirac's theorem are not in Mathlib in this search; they are proved in `Math3.D1` (target), else `def EulerCircuitExists : Prop` and `def DiracTheorem : Prop`. The correctness of breadth-first search is proved in `Math3.D1` for the book's Lean version of the algorithm on lists.

**D1.C11 Trees.** 26 pages.

- Sections:
  - 11.1 Trees and forests; equivalent definitions (connected and acyclic; unique paths; n − 1 edges and connected).
  - 11.2 Leaves, and induction on trees.
  - 11.3 Spanning trees exist in connected graphs.
  - 11.4 Minimum spanning trees: the cut property, Kruskal's algorithm with union-find, Prim's algorithm.
  - 11.5 Rooted trees, binary trees and their counts (link to chapter 7).
  - 11.6 Cayley's formula n^(n−2) by Prüfer codes.
  - 11.7 The matrix-tree theorem, stated, with a link to A1.
- Statements: `def:tree`, `def:forest`, `def:leaf`, `def:spanning-tree`, `def:minimum-spanning-tree`, `def:rooted-tree`, `def:pruefer-code`; `thm:tree-characterizations`, `thm:spanning-tree-exists`, `thm:cut-property`, `thm:kruskal-correct`, `thm:cayley-formula`; `prop:tree-two-leaves`.
- Figures (8): `d1-trees-six` (the six trees on six vertices up to isomorphism); `d1-tree-leaves`; `d1-spanning-tree` (a graph and a spanning tree in bold); `d1-cut-property` (a cut and its lightest edge); `d1-kruskal-steps` (Kruskal's algorithm in four frames); `d1-union-find` (the forest of union-find with path compression); `d1-pruefer` (a labelled tree and its Prüfer code, step by step); `d1-cayley-counts` (the 16 labelled trees on four vertices).
- Exercises: ★ check the tree properties on examples. ★★ a tree with a vertex of degree k has at least k leaves; the number of edges of a forest with c components. ★★★ the cut property and the correctness of Kruskal; Prüfer codes are a bijection. ★★★★ (Link to A1, optional) the matrix-tree theorem for K_n gives Cayley's formula (Kirchhoff, 1847; Cayley, 1889). (Compute) Kruskal and Prim on random weighted graphs, with the totals compared. (Lean) a tree on n vertices has n − 1 edges, from `SimpleGraph.IsTree.card_edgeFinset`.
- Algorithms: `examples/D1/mst/`: Kruskal with union-find and Prim with a heap (`alg:kruskal`, `alg:prim`, `alg:union-find`); `examples/D1/pruefer/` (`alg:pruefer`).
- Lean: module `Math3/D1/Ch11Trees.lean`. Mathlib names: `SimpleGraph.IsTree`, `SimpleGraph.IsAcyclic`, `SimpleGraph.isTree_iff_existsUnique_path`, `SimpleGraph.isAcyclic_iff_forall_adj_isBridge`, `SimpleGraph.IsTree.card_edgeFinset`, `SimpleGraph.isTree_iff_connected_and_card`, `SimpleGraph.Connected.card_vert_le_card_edgeSet_add_one`, `SimpleGraph.Connected.exists_isTree_le` (spanning trees). Mathlib has no minimum spanning trees and no Cayley formula in this search: `thm:cut-property` and `thm:kruskal-correct` are proved in `Math3.D1` for the book's Lean model of weighted graphs (target), else `def KruskalCorrect : Prop`; `thm:cayley-formula` is proved by Prüfer codes in `Math3.D1` (target), else `def CayleyFormula : Prop`; the matrix-tree theorem is `def MatrixTreeTheorem : Prop`, stated with `SimpleGraph.lapMatrix`.

**D1.C12 Matchings.** 24 pages.

- Sections:
  - 12.1 Matchings, perfect matchings and vertex covers.
  - 12.2 Hall's marriage theorem, with a proof by induction.
  - 12.3 Kőnig's theorem for bipartite graphs.
  - 12.4 Augmenting paths and Berge's theorem; the augmenting path algorithm for bipartite graphs.
  - 12.5 Stable matchings and the Gale-Shapley algorithm.
  - 12.6 Tutte's theorem, stated with an example, for general graphs.
- Statements: `def:matching`, `def:perfect-matching`, `def:vertex-cover`, `def:augmenting-path`, `def:stable-matching`; `thm:hall`, `thm:konig`, `thm:berge`, `thm:gale-shapley`, `thm:tutte`.
- Figures (8): `d1-matching` (a bipartite graph with a maximum matching in bold); `d1-hall-violator` (a set S with fewer than |S| neighbours); `d1-konig-cover` (a matching and a cover of the same size); `d1-augmenting-path` (a path that alternates and its switch); `d1-gale-shapley-rounds` (proposals and rejections in three rounds); `d1-stable-blocking` (a blocking pair in an unstable matching); `d1-tutte-odd` (a set whose removal leaves too many odd components); `d1-latin-rectangle` (a Latin rectangle extended by Hall's theorem).
- Exercises: ★ find maximum matchings in small graphs. ★★ a k-regular bipartite graph has a perfect matching; a Latin rectangle extends to a Latin square. ★★★ Kőnig's theorem from Hall's theorem; Gale-Shapley gives the best stable matching for the side that proposes. ★★★★ (Link to A1, optional) Birkhoff's theorem: a doubly stochastic matrix is a convex combination of permutation matrices (Birkhoff, 1946), with Hall's theorem as the step. (Compute) Gale-Shapley; maximum bipartite matching by augmenting paths. (Lean) Hall's theorem from `Finset.all_card_le_biUnion_card_iff_exists_injective`.
- Algorithms: `examples/D1/matching/`: augmenting paths for bipartite matching (`alg:bipartite-matching`); `examples/D1/galeshapley/` (`alg:gale-shapley`).
- Lean: module `Math3/D1/Ch12Matchings.lean`. Mathlib names: `SimpleGraph.Subgraph.IsMatching`, `SimpleGraph.Subgraph.IsPerfectMatching`, `SimpleGraph.IsVertexCover`, `SimpleGraph.vertexCoverNum`, `Finset.all_card_le_biUnion_card_iff_exists_injective` (Hall), `SimpleGraph.exists_isMatching_of_forall_ncard_le` and `SimpleGraph.exists_isPerfectMatching_of_forall_ncard_le` (Hall for bipartite graphs), `SimpleGraph.tutte` (Tutte's theorem). Kőnig's theorem, Berge's theorem and Gale-Shapley are not in Mathlib in this search; they are proved in `Math3.D1` (targets), else `def KonigTheorem : Prop`, `def BergeTheorem : Prop`, `def GaleShapleyStable : Prop`.

**D1.C13 Colorings and planar graphs.** 25 pages.

- Sections:
  - 13.1 Vertex colorings and the chromatic number.
  - 13.2 The greedy algorithm and the bound Δ + 1.
  - 13.3 Bipartite graphs are 2-colorable; odd cycles need 3.
  - 13.4 Brooks's theorem, stated.
  - 13.5 Planar graphs: drawings without crossings; Euler's formula v − e + f = 2, with a proof by induction for connected plane graphs given by drawings.
  - 13.6 K_5 and K_{3,3} are not planar; e ≤ 3v − 6.
  - 13.7 The five color theorem, and the four color theorem as a statement with its history.
  - 13.8 Edge colorings, briefly.
- Statements: `def:coloring`, `def:chromatic-number`, `def:plane-graph`, `def:face`, `def:edge-coloring`; `thm:greedy-bound`, `thm:euler-formula`, `thm:five-color`, `thm:brooks`, `thm:four-color`; `prop:planar-edge-bound`, `prop:odd-cycle-chromatic`.
- Figures (8): `d1-map-coloring` (a map and its graph colored); `d1-greedy-order` (two orders that give different greedy colorings); `d1-odd-cycle-colors`; `d1-plane-graph-faces` (a plane graph with its faces numbered); `d1-euler-formula-steps` (removing an edge in a cycle, and a leaf); `d1-k5-k33` (K_5 and K_{3,3} with a forced crossing); `d1-five-color-kempe` (a Kempe chain swap); `d1-platonic-graphs` (the five Platonic solids as plane graphs, with v − e + f).
- Exercises: ★ chromatic numbers of small graphs. ★★ e ≤ 3v − 6 for planar graphs and K_5 is not planar; e ≤ 2v − 4 without triangles and K_{3,3} is not planar. ★★★ the five color theorem in full; the Platonic solids from Euler's formula. ★★★★ the Mycielski construction: triangle-free graphs of large chromatic number (Mycielski, 1955). (Compute) greedy coloring in random orders, and the best count found. (Lean) the chromatic number of an odd cycle from `SimpleGraph.chromaticNumber_cycleGraph_of_odd`.
- Algorithms: `examples/D1/coloring/`: greedy coloring and the Welsh-Powell order (`alg:greedy-coloring`).
- Lean: module `Math3/D1/Ch13Colorings.lean`. Mathlib names: `SimpleGraph.Coloring`, `SimpleGraph.Colorable`, `SimpleGraph.chromaticNumber`, `SimpleGraph.Colorable.mono`, `SimpleGraph.colorable_of_fintype`, `SimpleGraph.chromaticNumber_le_two_iff_isBipartite`, `SimpleGraph.chromaticNumber_cycleGraph_of_odd`, `SimpleGraph.Walk.three_le_chromaticNumber_of_odd_loop`, `SimpleGraph.EdgeLabeling`. The greedy bound Δ + 1 is not in Mathlib in this search; it is proved in `Math3.D1`. Mathlib has no planar graphs: the book defines a plane graph combinatorially by a rotation system (the order of the edges around each vertex) in `Math3.D1.PlaneGraph`, and `thm:euler-formula` is proved for that model (target), else `def EulerFormulaPlanar : Prop`. `thm:five-color` is `def FiveColorTheorem : Prop` unless the proof for the model is in reach; `thm:four-color` and `thm:brooks` are `def FourColorTheorem : Prop` and `def BrooksTheorem : Prop`.

**D1.C14 A little Ramsey theory.** 21 pages.

- Sections:
  - 14.1 The party problem: R(3, 3) = 6.
  - 14.2 Ramsey numbers R(s, t) exist, with the bound R(s, t) ≤ C(s + t − 2, s − 1).
  - 14.3 More colors.
  - 14.4 Erdős's lower bound R(k, k) > 2^(k/2) by counting, a first use of the probabilistic method (with chapter 15).
  - 14.5 Schur's theorem on monochromatic solutions of x + y = z.
  - 14.6 The infinite Ramsey theorem for pairs, and a word on van der Waerden.
- Statements: `def:ramsey-number`, `def:monochromatic`; `thm:r33`, `thm:ramsey-finite`, `thm:ramsey-upper-bound`, `thm:erdos-lower-bound`, `thm:schur`; `prop:ramsey-infinite-pairs`.
- Figures (6): `d1-k6-coloring` (K_6 with two colors and a triangle forced); `d1-k5-no-triangle` (the coloring of K_5 with no one color triangle); `d1-ramsey-recursion` (the split of neighbours in the proof of the bound); `d1-ramsey-table` (the known values and bounds of small Ramsey numbers); `d1-schur-coloring` (a coloring of {1, ..., 13} with three colors and no x + y = z of one color, stated as a near example); `d1-infinite-ramsey` (the infinite sequence of choices in the proof).
- Exercises: ★ R(3, 3) = 6 in full; colorings of small complete graphs. ★★ R(3, 4) ≤ 10; the bound by binomial coefficients. ★★★ Erdős's lower bound; Schur's theorem from Ramsey's theorem for three colors. ★★★★ R(3, 3, 3) = 17, the upper bound by the argument and the lower bound by the Greenwood-Gleason coloring (Greenwood and Gleason, 1955). (Compute) search for colorings of K_n without one color K_4. (Lean) R(3, 3) ≤ 6 by `decide` on `Fin 6`, and the bound in general.
- Algorithms: `examples/D1/ramsey/`: a backtracking search for colorings without monochromatic triangles (`alg:ramsey-search`).
- Lean: module `Math3/D1/Ch14Ramsey.lean`. Mathlib has the Hales-Jewett theorem (`Combinatorics.Line.exists_mono_in_high_dimension`) and the infinite van der Waerden from it, but no Ramsey numbers for graphs in this search. The book defines `Math3.D1.ramseyNumber` with `SimpleGraph.EdgeLabeling` of `SimpleGraph.completeGraph`, and proves `thm:r33`, `thm:ramsey-finite`, `thm:ramsey-upper-bound` and `thm:erdos-lower-bound` in `Math3.D1` (targets, all in reach). `thm:schur` is a target, else `def SchurTheorem : Prop`. Mathlib names: `SimpleGraph.EdgeLabeling`, `SimpleGraph.completeGraph`, `SimpleGraph.CliqueFree`, `SimpleGraph.cliqueFree_of_card_lt`, `Fintype.exists_ne_map_eq_of_card_lt`.

**D1.C15 Discrete probability.** 28 pages.

- Sections:
  - 15.1 Finite probability spaces: outcomes, events, the uniform case as counting.
  - 15.2 Conditional probability, the law of total probability and Bayes's rule.
  - 15.3 Independence of events and of random variables on finite spaces.
  - 15.4 Random variables, expectation and its linearity, with indicator variables.
  - 15.5 Variance and Chebyshev's inequality on finite spaces.
  - 15.6 The binomial and the geometric distributions in finite form; the birthday problem; the coupon collector.
  - 15.7 The probabilistic method: a graph with no large clique and no large independent set (chapter 14), and a large cut in every graph.
- Statements: `def:finite-probability-space`, `def:event`, `def:conditional-probability-finite`, `def:independent-events`, `def:random-variable-finite`, `def:expectation-finite`, `def:variance-finite`, `def:indicator-variable`; `thm:total-probability-finite`, `thm:bayes-finite`, `thm:linearity-expectation-finite`, `thm:chebyshev-finite`; `prop:birthday`, `prop:coupon-collector`, `prop:large-cut`.
- Figures (9): `d1-sample-space-dice` (the 36 outcomes of two dice); `d1-conditional-tree` (a probability tree); `d1-bayes-test` (a medical test as a 2 by 2 table of counts); `d1-monty-hall`; `d1-indicator-sum` (a count as a sum of indicators); `d1-birthday-curve` (the probability of a shared birthday by group size); `d1-coupon-collector` (the expected waiting time with the harmonic sums); `d1-binomial-bars` (binomial distributions for n = 10 and three values of p); `d1-large-cut` (a random cut of a graph and its expected size).
- Exercises: ★ probabilities by counting. ★★ Bayes's rule for tests; the expected number of fixed points of a random permutation is 1. ★★★ the coupon collector expectation; every graph has a cut with at least half the edges. ★★★★ the expected number of comparisons of randomized quicksort is 2n H_n − 4n + O(1) asymptotically (Hoare, 1962; the analysis in Knuth, TAOCP, volume 3). (Compute) simulate the birthday problem and the coupon collector, compared with the formulas. (Lean) the linearity of expectation on a finite space with the book's definitions.
- Algorithms: `examples/D1/simulate/`: a seeded generator from `math/rand/v2`, dice and coupons, with the empirical means (`alg:simulate-finite`).
- Lean: module `Math3/D1/Ch15DiscreteProbability.lean`. D7 applies: the book's `Math3.D1.FinProbSpace Ω` is a function `p : Ω → ℚ` with nonnegative values and sum 1 on a `Fintype`, events are `Finset Ω`, `prob E := Σ ω ∈ E, p ω` and `expect X := Σ ω, p ω * X ω`; all theorems of the chapter are proved for this model with finite sums. The bridge sends a space with real weights to `PMF.ofFintype` and the uniform space to `ProbabilityTheory.uniformOn` (with `ProbabilityTheory.uniformOn_apply_finset`), and states `expect` as the integral for the measure of the PMF; P1, chapter 1, uses this bridge when it generalizes. Mathlib names: `PMF`, `PMF.ofFintype`, `PMF.toMeasure`, `ProbabilityTheory.uniformOn`, `MeasureTheory.Measure.uniformOfFinset`, `ProbabilityTheory.cond`, `ProbabilityTheory.cond_apply`, `Finset.sum_boole`, `Finset.card_filter`.

**D1.C16 Asymptotics and algorithms.** 30 pages.

- Sections:
  - 16.1 How to measure cost: steps of a simple machine model.
  - 16.2 The O, Ω and Θ notation for sequences, with the rules for sums and products.
  - 16.3 Comparing growth: logs, powers, exponentials, factorials (the limits used here are marked as using N1).
  - 16.4 Sorting: insertion sort and merge sort, their correctness by invariants and their costs.
  - 16.5 Divide and conquer recurrences and the master theorem in its simple form, proved.
  - 16.6 Shortest paths: Dijkstra's algorithm and its proof.
  - 16.7 What lies beyond: lower bounds for sorting by comparisons (n log n), and the classes P and NP named, with a pointer to C2.
- Statements: `def:big-o`, `def:big-omega`, `def:big-theta`, `def:loop-invariant`, `def:running-time`; `thm:big-o-rules`, `thm:merge-sort-correct`, `thm:master-theorem`, `thm:dijkstra-correct`, `thm:comparison-lower-bound`; `prop:growth-hierarchy`, `prop:harmonic-log`.
- Figures (9): `d1-growth-curves` (log n, n, n log n, n², 2^n on one plot, log scale); `d1-big-o-definition` (f below c g after n₀); `d1-insertion-sort-trace`; `d1-merge-sort-tree` (the recursion tree with the work at each level); `d1-master-cases` (the three cases as recursion trees with growing, equal and shrinking levels); `d1-dijkstra-steps` (Dijkstra's algorithm in four frames); `d1-decision-tree` (the comparison tree of sorting three items, with 6 leaves); `d1-timing-plot` (measured times of the Go sorts against n log n and n²); `d1-binary-search` (the halving of the interval).
- Exercises: ★ order given functions by growth; O-proofs with explicit constants. ★★ the cost of binary search; the invariant of insertion sort. ★★★ the master theorem in the simple form; the comparison lower bound log₂(n!) ≥ (n/2) log₂(n/2). ★★★★ the Akra-Bazzi theorem, stated, applied to T(n) = T(n/3) + T(2n/3) + n (Akra and Bazzi, 1998). (Compute) time the Go sorts and fit the exponents. (Lean) merge sort sorts and keeps the elements, from `List.sortedLE_mergeSort` and `List.mergeSort_perm`.
- Algorithms: `examples/D1/sorting/`: insertion sort and merge sort with counters (`alg:insertion-sort`, `alg:merge-sort`); `examples/D1/dijkstra/` with a binary heap (`alg:dijkstra`); `examples/D1/binsearch/` (`alg:binary-search`).
- Lean: module `Math3/D1/Ch16Asymptotics.lean`. D7 applies: the book's `Math3.D1.BigO f g` for `f g : ℕ → ℝ` is "there are C and n₀ with |f n| ≤ C |g n| for n ≥ n₀", bridged to `Asymptotics.IsBigO Filter.atTop f g` by `Asymptotics.isBigO_iff` and `Filter.eventually_atTop`. Mathlib names: `Asymptotics.IsBigO`, `Asymptotics.isBigO_iff`, `Asymptotics.IsLittleO`, `Asymptotics.IsTheta`, `AkraBazziRecurrence`, `AkraBazziRecurrence.isBigO_asympBound` (the Akra-Bazzi theorem, which contains the master theorem), `List.mergeSort`, `List.mergeSort_perm`, `List.sortedLE_mergeSort`, `List.insertionSort`, `List.perm_insertionSort`. The book's simple master theorem is proved in `Math3.D1`. Dijkstra's algorithm and the comparison lower bound are proved in `Math3.D1` for the book's Lean models (targets), else `def DijkstraCorrect : Prop` and `def ComparisonSortLowerBound : Prop`.

Budget change (2026-12-21, tamnd/math3-handbook#2507). Planned figures, exercises and proofs exceed the first estimate in six chapters. Chapter 16 came out at about 32.3 bare pages against its 28. After a trim of its repetition and side remarks it is about 31.5, and the rest is definitions, proofs, worked examples, figures and code. Chapters 3, 7, 8, 13 and 14 measure about 26.6, 30.4, 22.5, 26.8 and 22.6 bare pages against 24, 28, 20, 24 and 20. No sibling chapter is under its budget by enough to give pages, so these chapters take pages from the room the volume leaves unassigned. Chapter 16 goes from 28 to 30, Chapter 3 from 24 to 25, Chapter 7 from 28 to 29, Chapter 8 from 20 to 21, Chapter 13 from 24 to 25 and Chapter 14 from 20 to 21. Each is then within 8% of its budget. The chapter budgets now sum to 394 of the 450, and the apparatus room is 56 pages. The volume total and warning B002 do not change.

## 6. P1 Probability

**Place in the map.** Code P1, shelf P, undergraduate, year 1. Prerequisites: N1 and D1. Budget 450 pages, 13 chapters. In `volumes.json` P1 requires N1 and D1. P1 is the home of the probability space in general, of random variables and their distributions, of expectation in general, of conditional expectation in the first year, of probability and moment generating functions, of the laws of large numbers, of the central limit theorem, and of Markov chains on finite and countable state spaces in the first year. P2 Statistics, P3 and P4 build on it.

**The reader and the outcome.** The reader knows N1 (limits, series, the Riemann integral, improper integrals, exp and log) and D1 (counting and the finite probability space). At the end the reader can: build a probability model and compute with it; work with discrete and continuous random variables, their distributions, densities and distribution functions; compute expectations, variances and covariances; work with joint and conditional distributions; use generating functions; prove and use the inequalities of Markov, Chebyshev and Chernoff; state and use the laws of large numbers and the central limit theorem, with a proof of the weak law and of the central limit theorem for variables with a moment generating function; analyse finite Markov chains; and write simulations whose error is known.

**The honest line on measure theory.** P1 does not build Lebesgue's integral; N6 does. P1 states the axioms of a probability space with a σ-algebra and countable additivity from the first chapter, and says plainly why: there is no countably additive uniform probability on all subsets of [0, 1] (the Vitali set, sketched in a remark). P1 then computes only with two kinds of distribution: discrete ones, with sums, and those with a density that is Riemann integrable in the improper sense of N1, with integrals. Theorems that hold for all random variables (the linearity of expectation, the strong law, the existence of conditional expectation) are stated in general, proved in the two cases, and marked "general proof in N6". The Lean side is general from the start, because Mathlib is: each such theorem maps to its measure theoretic form, and the book's two cases are corollaries in `Math3.P1`. This is the meaning of "does not need measure theory but does not lie about it".

**Parts.** Part I Probability spaces and random variables (chapters 1 to 4). Part II Distributions (chapters 5 to 9). Part III Limit theorems (chapters 10 and 11). Part IV Processes and simulation (chapters 12 and 13).

**P1.C1 Probability spaces.** 32 pages.

- Sections:
  - 1.1 Experiments, outcomes and events; the finite case of D1, chapter 15, recalled.
  - 1.2 Why finite is not enough: infinitely many coin tosses, a point uniform in [0, 1].
  - 1.3 σ-algebras and the axioms of Kolmogorov.
  - 1.4 Consequences: complements, monotonicity, inclusion-exclusion, the union bound.
  - 1.5 Continuity from below and from above.
  - 1.6 Discrete probability spaces on countable sets.
  - 1.7 The uniform probability on an interval, through lengths of intervals; the existence of the extension stated, proved in N6.
  - 1.8 Remark: why not all subsets (the Vitali set).
- Statements: `def:sigma-algebra`, `def:probability-space`, `def:event-general`, `def:discrete-probability-space`, `def:uniform-interval`; `thm:probability-properties`, `thm:union-bound`, `thm:continuity-of-probability`, `thm:uniform-interval-exists`, `thm:no-uniform-all-subsets`; `prop:finite-space-is-probability-space`.
- Figures (10): `p1-sample-space` (outcomes, events as regions); `p1-coin-tree-infinite` (the infinite binary tree of coin tosses); `p1-dart-board` (a point uniform in a square); `p1-sigma-algebra` (the σ-algebra generated by two events, as eight regions); `p1-union-bound` (overlapping events and the sum that bounds the union); `p1-continuity-below` (increasing events and their union); `p1-continuity-above` (shrinking events and their intersection); `p1-geometric-probability` (Buffon's needle); `p1-interval-lengths` (the probability of an interval as its length); `p1-vitali` (the classes of [0, 1] modulo the rationals, a picture of the remark).
- Exercises: ★ probabilities from the axioms. ★★ the union bound and its use; the probability that the first head comes at an even toss. ★★★ continuity of probability in full; the σ-algebra generated by a finite partition. ★★★★ Buffon's needle: the probability 2ℓ/(πd), and an estimate of π from it (Buffon, 1777). (Compute) Buffon's needle by simulation. (Lean) the union bound from `MeasureTheory.measure_iUnion_le`.
- Algorithms: `examples/P1/buffon/` (`alg:buffon`).
- Lean: module `Math3/P1/Ch01Spaces.lean`. D7 does not apply to the general space: the book's probability space is a type `Ω` with `MeasureSpace Ω` and `IsProbabilityMeasure (volume : Measure Ω)`, as in Mathlib, and the chapter has a short "How to read Lean" box on this form. The concept `probability space` generalizes D1's finite space (D5, roadmap relation `generalizes`): the bridge theorem in `Math3.P1` sends `Math3.D1.FinProbSpace` to a measure through `PMF.ofFintype` and `PMF.toMeasure` and proves that `prob` agrees. Mathlib names: `MeasurableSpace`, `MeasurableSet`, `MeasureTheory.MeasureSpace`, `MeasureTheory.IsProbabilityMeasure`, `MeasureTheory.measure_union`, `MeasureTheory.measure_compl`, `MeasureTheory.measure_mono`, `MeasureTheory.measure_iUnion`, `MeasureTheory.measure_iUnion_le`, `MeasureTheory.prob_le_one`, `MeasureTheory.prob_compl_eq_one_sub`, `MeasureTheory.tendsto_measure_iUnion_atTop`, `MeasureTheory.tendsto_measure_iInter_atTop`, `MeasureTheory.Measure.count`, `MeasureTheory.Measure.dirac`, `PMF.toMeasure`, `unitInterval`, `MeasureTheory.Measure.restrict`. The Vitali remark is `def NoUniformOnAllSubsets : Prop` (no Lean proof in the first year).

**P1.C2 Conditional probability and independence.** 28 pages.

- Sections:
  - 2.1 Conditional probability as a new probability measure.
  - 2.2 The multiplication rule, the law of total probability and Bayes's rule for countable partitions.
  - 2.3 Independence of two events and of families; pairwise is not enough.
  - 2.4 Independent trials: infinite coin tossing as a model.
  - 2.5 The Borel-Cantelli lemmas.
  - 2.6 Classic puzzles with their honest models: Monty Hall, the two children, the prosecutor's fallacy.
- Statements: `def:conditional-probability`, `def:independent-events-general`, `def:mutually-independent`, `def:limsup-events`; `thm:conditional-is-probability`, `thm:total-probability`, `thm:bayes`, `thm:borel-cantelli-first`, `thm:borel-cantelli-second`; `prop:pairwise-not-mutual`.
- Figures (9): `p1-conditioning-zoom` (conditioning as zooming into B and rescaling); `p1-total-probability` (a partition and an event cut by it); `p1-bayes-tree`; `p1-bayes-natural-frequencies` (a test on 1000 people as counts); `p1-pairwise-independent` (the three events of two coins that are pairwise but not mutually independent); `p1-monty-hall-tree`; `p1-borel-cantelli` (events A_n with summable probabilities, and only finitely many occurring); `p1-infinite-monkey` (a word appearing in a random text, the second lemma); `p1-prosecutor` (the two conditional probabilities confused).
- Exercises: ★ conditional probabilities in urns and cards. ★★ Bayes's rule for tests; the gambler's view of independent trials. ★★★ the Borel-Cantelli lemmas in full; a sequence of independent events with Σ P(A_n) = ∞ occurs infinitely often. ★★★★ the secretary problem and its 1/e rule (Lindley, 1961; the history in Ferguson, 1989). (Compute) the secretary problem by simulation for n = 100. (Lean) Bayes's rule from `ProbabilityTheory.cond_eq_inv_mul_cond_mul`.
- Lean: module `Math3/P1/Ch02Conditioning.lean`. Mathlib names: `ProbabilityTheory.cond`, `ProbabilityTheory.cond_apply`, `ProbabilityTheory.cond_mul_eq_inter`, `ProbabilityTheory.cond_eq_inv_mul_cond_mul` (Bayes), `ProbabilityTheory.sum_meas_smul_cond_fiber` (total probability), `ProbabilityTheory.cond_cond_eq_cond_inter`, `ProbabilityTheory.IndepSet`, `ProbabilityTheory.iIndepSet`, `ProbabilityTheory.indepSet_iff_measure_inter_eq_mul`, `MeasureTheory.measure_limsup_atTop_eq_zero` (first Borel-Cantelli), `ProbabilityTheory.measure_limsup_eq_one` (second Borel-Cantelli).

**P1.C3 Random variables and distributions.** 30 pages.

- Sections:
  - 3.1 A random variable as a measurable function; why measurability is the condition that makes P(X ≤ x) exist.
  - 3.2 The distribution of X as a probability on ℝ.
  - 3.3 The distribution function and its properties; a distribution is fixed by its distribution function.
  - 3.4 Discrete random variables and probability mass functions.
  - 3.5 Random variables with a density.
  - 3.6 Functions of a random variable: the change of variables for densities in one variable, from N1.
  - 3.7 Quantiles and the inverse distribution function (prepares chapter 13).
- Statements: `def:random-variable`, `def:distribution`, `def:distribution-function`, `def:pmf`, `def:density`, `def:quantile-function`; `thm:cdf-properties`, `thm:cdf-determines-distribution`, `thm:density-transform`, `thm:quantile-transform`; `prop:pmf-sums-to-one`.
- Figures (9): `p1-random-variable-map` (Ω mapped to ℝ, an event as a preimage); `p1-distribution-pushforward`; `p1-cdf-discrete` (a step function with jumps); `p1-cdf-continuous`; `p1-cdf-mixed` (a distribution function with a jump and a ramp); `p1-pmf-bars`; `p1-density-area` (a probability as an area under a density); `p1-density-transform` (the density of X² from that of X); `p1-quantile` (the generalized inverse of a distribution function with flat parts and jumps).
- Exercises: ★ distribution functions and densities of given variables. ★★ the density of aX + b and of X²; the distribution function of the maximum of n independent uniforms. ★★★ a distribution function determines the distribution (with the uniqueness theorem stated); the quantile transform. ★★★★ the Cantor distribution: continuous distribution function, no density (Cantor, 1884; the probabilistic view in Lebesgue, 1904). (Compute) the empirical distribution function of samples against the true one. (Lean) the limits of a distribution function from `ProbabilityTheory.tendsto_cdf_atTop` and `ProbabilityTheory.tendsto_cdf_atBot`.
- Lean: module `Math3/P1/Ch03RandomVariables.lean`. Mathlib names: `Measurable`, `MeasureTheory.Measure.map`, `MeasureTheory.Measure.map_apply`, `ProbabilityTheory.HasLaw`, `ProbabilityTheory.cdf`, `ProbabilityTheory.cdf_le_one`, `ProbabilityTheory.tendsto_cdf_atTop`, `ProbabilityTheory.tendsto_cdf_atBot`, `ProbabilityTheory.measure_cdf`, `MeasureTheory.Measure.cdf_eq_iff` (`thm:cdf-determines-distribution`), `MeasureTheory.Measure.ext_of_Iic`, `StieltjesFunction`, `MeasureTheory.HasPDF`, `MeasureTheory.pdf`. The density transform of `thm:density-transform` is proved in `Math3.P1` for C¹ monotone maps from N1's substitution rule.

**P1.C4 Expectation.** 32 pages.

- Sections:
  - 4.1 Expectation of a discrete random variable as a sum, with absolute convergence (N1, chapter 4).
  - 4.2 Expectation of a random variable with a density as an integral.
  - 4.3 The general definition named, by approximation from below, and the statement that it agrees with both; proof in N6.
  - 4.4 Linearity and monotonicity; the expectation of g(X) (the law of the unconscious statistician).
  - 4.5 Variance, standard deviation and moments.
  - 4.6 Markov's and Chebyshev's inequalities.
  - 4.7 Jensen's inequality for convex functions (N1, convexity).
  - 4.8 Expectation of nonnegative variables by the tail formula.
- Statements: `def:expectation-discrete`, `def:expectation-density`, `def:expectation-general`, `def:variance`, `def:moment`; `thm:linearity-expectation`, `thm:lotus`, `thm:markov-inequality`, `thm:chebyshev-inequality`, `thm:jensen`; `prop:variance-formula`, `prop:tail-formula`.
- Figures (10): `p1-expectation-balance` (the mean as the balance point of a bar chart); `p1-expectation-density` (the mean as the balance point of a density); `p1-cauchy-no-mean` (the Cauchy density and its heavy tails, running means that do not settle); `p1-lotus` (the distribution of g(X) and the sum over X); `p1-variance-spread` (densities with equal means and different variances); `p1-markov-bound` (the area beyond a, below E X / a); `p1-chebyshev-bound` (the two tails beyond k σ); `p1-jensen` (a convex function above its chord at the mean); `p1-tail-formula` (the area above the distribution function); `p1-st-petersburg` (the St Petersburg payoffs and their infinite mean).
- Exercises: ★ means and variances of given distributions. ★★ the expectation of a geometric variable by the tail formula; Var(aX + b). ★★★ Jensen in full for the discrete case and for densities; the Cauchy distribution has no mean. ★★★★ the St Petersburg paradox and Feller's solution by a weak law with a normalization n log₂ n (Bernoulli, 1738; Feller, 1945). (Compute) running means of Cauchy samples against normal samples. (Lean) Chebyshev's inequality from `ProbabilityTheory.meas_ge_le_variance_div_sq`.
- Lean: module `Math3/P1/Ch04Expectation.lean`. D7 applies in the cases: `Math3.P1.expectDiscrete` as a `tsum` and `Math3.P1.expectDensity` as an improper integral of N1, chapter 12, each bridged to the Bochner integral `∫ x, x ∂(Measure.map X P)` by `MeasureTheory.integral_countable` and `integral_withDensity_eq_integral_smul`. The general expectation is Mathlib's integral. Mathlib names: `MeasureTheory.integral`, `MeasureTheory.Integrable`, `MeasureTheory.integral_add`, `MeasureTheory.integral_smul`, `MeasureTheory.integral_mono`, `MeasureTheory.integral_map`, `MeasureTheory.integral_fintype`, `MeasureTheory.mul_meas_ge_le_integral_of_nonneg` (Markov), `ProbabilityTheory.variance`, `ProbabilityTheory.evariance`, `ProbabilityTheory.variance_eq_sub`, `ProbabilityTheory.variance_nonneg`, `ProbabilityTheory.variance_smul`, `ProbabilityTheory.meas_ge_le_variance_div_sq` (Chebyshev), `ConvexOn.map_integral_le` (Jensen), `ProbabilityTheory.moment`. The tail formula is proved in `Math3.P1` for the two cases.

**P1.C5 Classic discrete distributions.** 26 pages.

- Sections:
  - 5.1 Bernoulli and binomial.
  - 5.2 Geometric and negative binomial; the memoryless property.
  - 5.3 Hypergeometric, and when it is close to binomial.
  - 5.4 Poisson, and the Poisson limit of binomials.
  - 5.5 The Poisson process in discrete form: rare events in many trials.
  - 5.6 A table of the classic discrete laws with means, variances and generating functions (filled in chapter 9).
- Statements: `def:bernoulli`, `def:binomial`, `def:geometric`, `def:negative-binomial`, `def:hypergeometric`, `def:poisson`; `thm:binomial-mean-variance`, `thm:geometric-memoryless`, `thm:poisson-limit`, `thm:poisson-mean-variance`; `prop:hypergeometric-binomial-limit`.
- Figures (8): `p1-binomial-shapes` (binomial pmfs for several n and p); `p1-geometric` (the geometric pmf and the memoryless shift); `p1-hypergeometric-urn`; `p1-poisson-shapes` (Poisson pmfs for λ = 1, 4, 10); `p1-poisson-limit` (binomial(n, λ/n) against Poisson(λ) for n = 10, 50, 500); `p1-rare-events` (the Bortkiewicz horse kick data against a Poisson fit); `p1-negative-binomial`; `p1-law-table` (the table of 5.6 as a figure with small plots).
- Exercises: ★ probabilities from the classic laws. ★★ the mean and variance of the binomial by indicators; the memoryless property characterizes the geometric law. ★★★ the Poisson limit in full; the sum of independent Poisson variables is Poisson. ★★★★ the Bortkiewicz horse kick data and the fit of the Poisson law (Bortkiewicz, *Das Gesetz der kleinen Zahlen*, 1898). (Compute) the Poisson fit to the horse kick data. (Lean) the Poisson limit from `ProbabilityTheory.tendsto_choose_mul_pow_of_tendsto_mul_atTop`.
- Lean: module `Math3/P1/Ch05DiscreteLaws.lean`. Mathlib names: `PMF.binomial`, `ProbabilityTheory.binomial`, `ProbabilityTheory.geometricMeasure`, `ProbabilityTheory.integral_geometricMeasure`, `ProbabilityTheory.hasSum_one_geometricMeasure`, `ProbabilityTheory.poissonMeasure`, `ProbabilityTheory.poissonMeasure_real_singleton`, `ProbabilityTheory.tendsto_choose_mul_pow_of_tendsto_mul_atTop`. The memoryless property, the hypergeometric law and the negative binomial law are defined and proved in `Math3.P1`.

**P1.C6 Classic continuous distributions.** 29 pages.

- Sections:
  - 6.1 Uniform on an interval.
  - 6.2 Exponential; the memoryless property; the exponential as the limit of geometric waiting times.
  - 6.3 The normal law: the density, the Gaussian integral (recall of N1, chapter 12), standardization, the table of Φ.
  - 6.4 Gamma and beta laws, with the gamma function of N1.
  - 6.5 Chi-squared, Cauchy and others as functions of normals, in brief.
  - 6.6 Simulation needs: which laws are easy to sample (prepares chapter 13).
- Statements: `def:uniform-law`, `def:exponential-law`, `def:normal-law`, `def:standard-normal-cdf`, `def:gamma-law`, `def:beta-law`, `def:cauchy-law`; `thm:normal-density-integrates`, `thm:exponential-memoryless`, `thm:normal-affine`, `thm:gamma-mean-variance`; `prop:exponential-geometric-limit`.
- Figures (9): `p1-uniform-density`; `p1-exponential-density` (densities for three rates); `p1-memoryless-exponential`; `p1-normal-family` (normal densities for several means and variances); `p1-normal-68-95` (the areas within 1, 2, 3 σ); `p1-gamma-family`; `p1-beta-family` (beta densities with several shapes); `p1-cauchy-normal` (the Cauchy and normal densities on one plot); `p1-chi-squared`.
- Exercises: ★ probabilities from the normal table; exponential waiting times. ★★ the mean and variance of the normal law; if X is normal then aX + b is normal. ★★★ the exponential law is the only memoryless continuous law; the square of a standard normal has the chi-squared law with one degree of freedom. ★★★★ the Maxwell distribution of molecular speeds from the assumption of independent normal velocity components (Maxwell, 1860). (Compute) Φ by numerical integration (N1, chapter 13) against `math.Erf`. (Lean) the normal density integrates to 1, from `ProbabilityTheory.integral_gaussianPDFReal_eq_one`.
- Lean: module `Math3/P1/Ch06ContinuousLaws.lean`. Mathlib names: `MeasureTheory.pdf.IsUniform`, `MeasureTheory.pdf.uniformPDF`, `ProbabilityTheory.expMeasure`, `ProbabilityTheory.exponentialPDF`, `ProbabilityTheory.exponentialPDFReal`, `ProbabilityTheory.cdf_expMeasure_eq`, `ProbabilityTheory.gaussianReal`, `ProbabilityTheory.gaussianPDF`, `ProbabilityTheory.gaussianPDFReal`, `ProbabilityTheory.integral_gaussianPDFReal_eq_one`, `ProbabilityTheory.lintegral_gaussianPDFReal_eq_one`, `ProbabilityTheory.integral_id_gaussianReal`, `ProbabilityTheory.variance_id_gaussianReal`, `ProbabilityTheory.gaussianReal_map_add_const`, `ProbabilityTheory.gaussianReal_map_const_mul`, `ProbabilityTheory.gammaPDF`, `ProbabilityTheory.gammaPDFReal`, `ProbabilityTheory.gammaMeasure`, `ProbabilityTheory.betaPDF`, `ProbabilityTheory.betaPDFReal`, `ProbabilityTheory.betaMeasure`, `integral_gaussian`, `Real.Gamma`. The Cauchy law is defined in `Math3.P1` with its density.

**P1.C7 Joint distributions.** 33 pages.

- Sections:
  - 7.1 Random vectors and joint distribution functions.
  - 7.2 Joint pmfs and joint densities; marginals.
  - 7.3 Independence of random variables: the product of marginals.
  - 7.4 Sums of independent variables: discrete convolution and the convolution of densities.
  - 7.5 Expectation of products, covariance and correlation; the variance of a sum.
  - 7.6 Functions of two variables with a density: the change of variables in the plane. This section is a "Link to N2" (section 9 of this file): P1 does not require N2, so it states the two variable formula with a short justification from N1 for the linear case and polar coordinates, and points to N2, chapter 11 for the proof.
  - 7.7 The bivariate normal law.
- Statements: `def:random-vector`, `def:joint-cdf`, `def:joint-density`, `def:marginal`, `def:independent-random-variables`, `def:covariance`, `def:correlation`, `def:bivariate-normal`; `thm:independence-product-density`, `thm:convolution-density`, `thm:expectation-product-independent`, `thm:variance-of-sum`, `thm:cauchy-schwarz-expectation`; `prop:correlation-bounds`.
- Figures (10): `p1-joint-pmf-table` (a joint pmf as a table with margins); `p1-joint-density-surface`; `p1-marginal-projection` (a joint density and its marginals on the axes); `p1-independent-dependent` (scatter plots of independent and dependent pairs); `p1-convolution-dice` (the sum of two dice as a convolution); `p1-convolution-uniforms` (the triangle density of the sum of two uniforms, and the sum of three); `p1-correlation-gallery` (scatter plots with correlation −0.9 to 0.9); `p1-zero-correlation-dependent` (Y = X² with X symmetric); `p1-bivariate-normal-contours` (elliptic level curves for several correlations); `p1-polar-normal` (two independent normals in polar form).
- Exercises: ★ marginals and independence checks. ★★ the sum of two independent exponentials has a gamma law; covariance of indicators. ★★★ the convolution formula for densities; uncorrelated but dependent variables. ★★★★ Bertrand's paradox: three answers to "a random chord" from three models (Bertrand, *Calcul des probabilités*, 1889). (Compute) Bertrand's three models simulated. (Lean) independent variables have zero covariance, from `ProbabilityTheory.IndepFun.covariance_eq_zero`.
- Lean: module `Math3/P1/Ch07JointLaws.lean`. Mathlib names: `ProbabilityTheory.IndepFun`, `ProbabilityTheory.iIndepFun`, `ProbabilityTheory.IndepFun.comp`, `ProbabilityTheory.IndepFun.integral_mul_eq_mul_integral`, `ProbabilityTheory.IndepFun.integral_fun_mul_eq_mul_integral`, `ProbabilityTheory.IndepFun.variance_add`, `ProbabilityTheory.IndepFun.variance_sum`, `ProbabilityTheory.covariance`, `ProbabilityTheory.covariance_add_left`, `ProbabilityTheory.IndepFun.covariance_eq_zero`, `MeasureTheory.Measure.prod`, `MeasureTheory.integral_prod_mul`, `MeasureTheory.Measure.mconv` (the additive form `MeasureTheory.Measure.conv` by `to_additive`), `ProbabilityTheory.gaussianReal_conv_gaussianReal`, `ProbabilityTheory.multivariateGaussian`. The convolution formula for densities is not in Mathlib in this search; it is proved in `Math3.P1` from Fubini (target), else `def ConvolutionDensity : Prop`.

**P1.C8 Conditional distributions and conditional expectation.** 31 pages.

- Sections:
  - 8.1 Conditional pmf given a discrete variable; conditional expectation E[Y | X = x] as a function of x.
  - 8.2 Conditional density given a variable with a density.
  - 8.3 E[Y | X] as a random variable; the tower rule E[E[Y | X]] = E[Y], proved in both cases.
  - 8.4 The conditional variance formula.
  - 8.5 Conditional expectation as the best predictor in mean square, with the picture of projection (a link to A1, orthogonal projection).
  - 8.6 The general definition named and the statement of existence; proof in N6 or P3.
  - 8.7 Random sums: Wald's identity.
- Statements: `def:conditional-pmf`, `def:conditional-density`, `def:conditional-expectation-value`, `def:conditional-expectation`, `def:conditional-variance`; `thm:tower-rule`, `thm:total-variance`, `thm:best-predictor`, `thm:wald-identity`, `thm:conditional-expectation-exists`; `prop:independent-conditioning`.
- Figures (9): `p1-conditional-slice` (a joint density cut at X = x and rescaled); `p1-conditional-table` (a joint pmf with a row normalized); `p1-regression-curve` (E[Y | X = x] drawn through a scatter plot); `p1-tower` (averaging within groups, then over groups); `p1-total-variance` (within-group and between-group spread); `p1-projection` (E[Y | X] as the projection of Y onto functions of X); `p1-random-sum` (a random number of terms); `p1-bivariate-normal-regression` (the line of conditional means); `p1-conditioning-paradox` (the Borel-Kolmogorov paradox on the sphere, in a remark).
- Exercises: ★ conditional pmfs and densities. ★★ the tower rule on examples; the expected number of tosses until two heads in a row by conditioning. ★★★ the conditional variance formula; Wald's identity. ★★★★ the Borel-Kolmogorov paradox: conditioning on a great circle depends on how it is approached (Kolmogorov, *Grundbegriffe*, 1933, chapter V). (Compute) estimate E[Y | X = x] by binning simulated data. (Lean) the tower rule from `MeasureTheory.integral_condExp`.
- Lean: module `Math3/P1/Ch08ConditionalExpectation.lean`. D7 applies in the cases: the book's `Math3.P1.condExpDiscrete` and `Math3.P1.condExpDensity`, functions of x, bridged to `MeasureTheory.condExp` with respect to the σ-algebra of X (`ProbabilityTheory.condExp_ae_eq_integral_condDistrib` gives the form through `ProbabilityTheory.condDistrib`). Mathlib names: `MeasureTheory.condExp`, `MeasureTheory.integral_condExp` (tower rule), `MeasureTheory.condExp_condExp_of_le`, `MeasureTheory.condExp_indep_eq`, `ProbabilityTheory.condDistrib`, `ProbabilityTheory.condExp_ae_eq_integral_condDistrib`, `ProbabilityTheory.condVar`. Wald's identity is proved in `Math3.P1` for the case of a count independent of the terms.

**P1.C9 Generating functions and transforms.** 25 pages.

- Sections:
  - 9.1 Probability generating functions of variables in ℕ (D1, chapter 7, now with a radius of convergence from N1).
  - 9.2 Sums of independent variables: products of generating functions.
  - 9.3 Branching processes and the probability of extinction.
  - 9.4 Moment generating functions; moments from derivatives at 0.
  - 9.5 Uniqueness: a moment generating function that is finite near 0 fixes the distribution, stated, with the proof left to P3.
  - 9.6 Where this goes: the characteristic function, which exists for every law, is named in a closing paragraph as a pointer forward; its home is P3, chapter 6 (D5 and the concept registry), so P1 gives it no definition and no exercise.
- Statements: `def:pgf`, `def:mgf`, `def:branching-process`; `thm:pgf-sum-independent`, `thm:mgf-sum-independent`, `thm:mgf-moments`, `thm:extinction-probability`, `thm:mgf-uniqueness`; `prop:mgf-normal`.
- Figures (8): `p1-pgf-curve` (a pgf on [0, 1] and its fixed points); `p1-branching-tree` (a Galton-Watson tree); `p1-extinction-fixed-point` (the iteration s, G(s), G(G(s)), ... to the extinction probability); `p1-mgf-curves` (mgfs of several laws); `p1-mgf-moments` (the tangent at 0 gives the mean); `p1-mgf-sum` (the mgf of a sum as the product of two mgfs); `p1-mgf-infinite` (a law with heavy tails whose mgf is finite only at 0); `p1-sum-of-dice-pgf`.
- Exercises: ★ pgfs and mgfs of the classic laws. ★★ the sum of independent normals is normal, by mgfs; moments of the exponential law. ★★★ extinction happens with probability 1 iff the mean number of children is at most 1 (with the trivial case excluded); the mgf of a sum of independent variables. ★★★★ the extinction of family names (Galton and Watson, 1874; the history in Kendall, 1966). (Compute) simulate a branching process and compare the extinction frequency with the fixed point. (Lean) the mgf of the normal law from `ProbabilityTheory.mgf_gaussianReal`.
- Algorithms: `examples/P1/branching/` (`alg:branching`).
- Lean: module `Math3/P1/Ch09Transforms.lean`. The pgf is the book's own `Math3.P1.pgf` as a power series sum (Mathlib has none in this search). Mathlib names: `ProbabilityTheory.mgf`, `ProbabilityTheory.cgf`, `ProbabilityTheory.IndepFun.mgf_add`, `ProbabilityTheory.iIndepFun.mgf_sum`, `ProbabilityTheory.deriv_mgf_zero`, `ProbabilityTheory.iteratedDeriv_mgf_zero`, `ProbabilityTheory.mgf_gaussianReal`, `ProbabilityTheory.mgf_id_gaussianReal`, The uniqueness of a distribution from an mgf finite near 0 was not found in this search: `thm:mgf-uniqueness` is `def MgfDeterminesLaw : Prop` unless Mathlib has it when the chapter is written. A Lean proof may go through `MeasureTheory.Measure.ext_of_charFun` inside `Math3.P1`; that is a matter of the proof and does not make the characteristic function a concept of P1. `thm:extinction-probability` is proved in `Math3.P1` (target).

**P1.C10 Inequalities and the laws of large numbers.** 28 pages.

- Sections:
  - 10.1 Modes of convergence: in probability, almost surely, in distribution, with examples that tell them apart.
  - 10.2 The weak law of large numbers, proved from Chebyshev for finite variance.
  - 10.3 Chernoff bounds and Hoeffding's inequality for bounded variables.
  - 10.4 The strong law, stated in general; proved for finite fourth moments by Borel-Cantelli.
  - 10.5 Applications: the frequency interpretation, Monte Carlo integration, the Weierstrass theorem by Bernstein polynomials (N1, chapter 14, again).
- Statements: `def:convergence-in-probability`, `def:almost-sure-convergence`, `def:convergence-in-distribution`; `thm:weak-law`, `thm:chernoff-bound`, `thm:hoeffding`, `thm:strong-law-fourth-moment`, `thm:strong-law`; `prop:as-implies-probability`, `prop:bernstein-polynomials`.
- Figures (9): `p1-running-mean` (running means of coin tosses settling at 1/2); `p1-modes-of-convergence` (a diagram of the implications); `p1-typewriter` (the sliding blocks that converge in probability but not almost surely); `p1-chebyshev-vs-chernoff` (tail bounds on a log scale against the true tail of a binomial); `p1-hoeffding-band` (confidence bands around running means); `p1-many-paths` (many running mean paths in a narrowing funnel); `p1-monte-carlo-pi` (points in a square, the quarter disc, the estimate); `p1-bernstein` (Bernstein polynomials approaching a function); `p1-borel-cantelli-strong` (the events |S_n/n − μ| > ε occurring finitely often).
- Exercises: ★ the weak law on examples; Chebyshev bounds for sample sizes. ★★ Chernoff's bound for the binomial; convergence in probability does not imply almost sure. ★★★ the strong law with a fourth moment in full; Bernstein polynomials converge uniformly. ★★★★ Borel's normal numbers: almost every number in [0, 1] is normal in base 10 (Borel, 1909). (Compute) Monte Carlo estimates of π with Hoeffding intervals. (Lean) the strong law from `ProbabilityTheory.strong_law_ae`, and the weak law in `Math3.P1` from Chebyshev.
- Algorithms: `examples/P1/montecarlo/`: Monte Carlo integration with error bars (`alg:monte-carlo`).
- Lean: module `Math3/P1/Ch10LawsOfLargeNumbers.lean`. Mathlib names: `MeasureTheory.TendstoInMeasure`, `MeasureTheory.tendstoInMeasure_of_tendsto_ae`, `MeasureTheory.TendstoInDistribution`, `ProbabilityTheory.measure_ge_le_exp_mul_mgf` (Chernoff), `ProbabilityTheory.measure_ge_le_exp_cgf`, `ProbabilityTheory.HasSubgaussianMGF`, `ProbabilityTheory.HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun` (Hoeffding through sub-Gaussian bounds), `ProbabilityTheory.strong_law_ae`, `ProbabilityTheory.strong_law_ae_real`, `ProbabilityTheory.strong_law_Lp`, `ProbabilityTheory.IdentDistrib`, `ProbabilityTheory.IdentDistrib.integral_eq`, `ProbabilityTheory.meas_ge_le_variance_div_sq`. The weak law is not a named theorem in Mathlib in this search; it is proved in `Math3.P1` from Chebyshev and `ProbabilityTheory.IndepFun.variance_sum` (in reach), and also follows from `ProbabilityTheory.strong_law_ae` with `MeasureTheory.tendstoInMeasure_of_tendsto_ae`. `thm:strong-law-fourth-moment` is proved in `Math3.P1` (target), and `thm:strong-law` maps to `ProbabilityTheory.strong_law_ae`.

**P1.C11 The central limit theorem.** 34 pages: 30 for the text, and 4 for the eight `::: lean` boxes and `exr:clt-lean`, which the Lean ties added (the PDF build went from 34 to 38 pages with 33 more words).

- Sections:
  - 11.1 What the theorem says, with pictures of sums of dice, coins and exponentials.
  - 11.2 Convergence in distribution in terms of distribution functions; continuity points.
  - 11.3 The de Moivre-Laplace theorem for binomials, from Stirling's formula (N1, chapter 12).
  - 11.4 The continuity theorem for moment generating functions, stated, with the proof left to P3.
  - 11.5 Proof of the central limit theorem for independent identically distributed variables with an mgf finite near 0, by Taylor expansion of the mgf.
  - 11.6 The general theorem with finite variance, stated, proved in Lean through Mathlib.
  - 11.7 Uses: normal approximation with continuity correction, confidence intervals in a first form, the error of Monte Carlo.
  - 11.8 How fast: the Berry-Esseen bound, stated.
- Statements: `def:standardized-sum`; `thm:de-moivre-laplace`, `thm:mgf-continuity`, `thm:clt-mgf`, `thm:clt`; `prop:normal-approximation-binomial`, `prop:berry-esseen`.
- Figures (9): `p1-clt-dice` (the distribution of the sum of n dice for n = 1, 2, 5, 20, standardized); `p1-clt-exponential` (sums of exponentials, skewed then normal); `p1-de-moivre` (a binomial histogram with the normal curve); `p1-continuity-correction`; `p1-galton-board` (the quincunx and its bell shape); `p1-clt-cdf` (distribution functions of standardized sums converging to Φ); `p1-mgf-taylor` (the mgf of the standardized sum approaching exp(t²/2)); `p1-confidence-interval` (many intervals, most covering the true mean); `p1-berry-esseen` (the sup distance to Φ against 1/√n).
- Exercises: ★ normal approximations to binomial and Poisson probabilities. ★★ the continuity correction; the number of samples for a given Monte Carlo error. ★★★ de Moivre-Laplace in full from Stirling; the CLT for sums of exponentials by the explicit gamma law. ★★★★ the Lindeberg condition and the CLT for non-identical summands (Lindeberg, 1922). (Compute) the Galton board simulated, and the sup distance of the empirical distribution of standardized sums to Φ. (Lean) the CLT from `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub`.
- Algorithms: `examples/P1/galton/` (`alg:galton-board`).
- Lean: module `Math3/P1/Ch11CentralLimit.lean`. Mathlib has the central limit theorem for independent identically distributed real variables with finite variance, by characteristic functions: `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum` and `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub`, proved in Mathlib with characteristic functions (`ProbabilityTheory.charFun_inv_sqrt_mul_sum`, `MeasureTheory.taylorWithinEval_charFun_two_zero`). `thm:clt` maps to these. The book's proof `thm:clt-mgf` follows the roadmap (proof by mgf) and is proved in `Math3.P1` from `thm:mgf-continuity`; `thm:mgf-continuity` is `def MgfContinuityTheorem : Prop` unless a proof is in reach, so `thm:clt-mgf` is a corollary of `thm:clt` in Lean if it is not. The Lean proof of `thm:mgf-continuity`, if it is written, may use `MeasureTheory.tendstoInDistribution_iff_tendsto_charFun` (Lévy's continuity theorem) inside the proof. `thm:de-moivre-laplace` is a corollary of `thm:clt` in Lean, and the book's proof by Stirling is in the text. `prop:berry-esseen` is `def BerryEsseen : Prop`. Other names: `MeasureTheory.TendstoInDistribution`, `ProbabilityTheory.HasLaw`, `ProbabilityTheory.gaussianReal`, `ProbabilityTheory.iIndepFun`, `ProbabilityTheory.IdentDistrib`.

**P1.C12 Markov chains.** 38 pages: 34 for the text, and 4 for the eight `::: lean` boxes, which the Lean ties added (the PDF build went from 40 to 44 pages with 37 more words).

- Sections:
  - 12.1 The Markov property; transition probabilities on a finite or countable state space; the chain as a random walk on a weighted directed graph (D1).
  - 12.2 n-step transitions and the Chapman-Kolmogorov equations, written with sums. The matrix form P^n is a "Link to A1" (section 9): the reader who has A1 sees matrix powers, the others see sums.
  - 12.3 Communicating classes, irreducibility, period.
  - 12.4 Hitting probabilities and expected hitting times by first step analysis; the gambler's ruin.
  - 12.5 Recurrence and transience; simple random walk in one, two and three dimensions (Pólya).
  - 12.6 Stationary distributions: existence and uniqueness for finite irreducible chains.
  - 12.7 The convergence theorem for finite irreducible aperiodic chains, by coupling.
  - 12.8 The ergodic theorem for Markov chains, stated; reversible chains and detailed balance; random walks on graphs and PageRank as examples.
- Statements: `def:markov-chain`, `def:transition-matrix`, `def:communicating-class`, `def:irreducible-chain`, `def:period`, `def:hitting-probability`, `def:recurrent-state`, `def:stationary-distribution`, `def:reversible-chain`; `thm:chapman-kolmogorov`, `thm:first-step-analysis`, `thm:polya-recurrence`, `thm:stationary-exists-unique`, `thm:markov-convergence`; `prop:gamblers-ruin`, `prop:detailed-balance-stationary`.
- Figures (11): `p1-chain-diagram` (a three state chain as a weighted directed graph); `p1-weather-chain`; `p1-n-step` (the distribution after 1, 2, 5, 20 steps); `p1-classes` (a chain with transient and closed classes); `p1-periodic-chain` (a bipartite chain with period 2); `p1-gamblers-ruin` (the ruin probability as a function of the start); `p1-random-walk-1d` (sample paths); `p1-random-walk-2d-3d` (paths in two and three dimensions); `p1-coupling` (two copies of a chain meeting); `p1-convergence-tv` (the total variation distance to the stationary law falling geometrically); `p1-random-walk-graph` (a random walk on a graph with the stationary law proportional to degree).
- Exercises: ★ n-step probabilities and classes. ★★ the gambler's ruin with p ≠ 1/2; the stationary law of a random walk on a graph. ★★★ the convergence theorem by coupling; simple random walk on ℤ is recurrent. ★★★★ Pólya's theorem: simple random walk on ℤ^d is recurrent for d ≤ 2 and transient for d ≥ 3 (Pólya, 1921). (Compute) PageRank on a small web graph by power iteration and by simulation. (Lean) a stochastic matrix fixes the all ones vector, with `Matrix.rowStochastic`.
- Algorithms: `examples/P1/markov/`: simulation of a finite chain, the empirical occupation against the stationary law, and power iteration for PageRank (`alg:markov-simulate`, `alg:power-iteration`).
- Lean: module `Math3/P1/Ch12MarkovChains.lean`. D7 applies: the book's finite chain is `Math3.P1.FiniteChain S` with a transition function `P : S → S → ℝ` with nonnegative entries and row sums 1, and the law of the path is built from it; the theorems of the chapter are proved for this model with finite sums. Bridges: to `Matrix.rowStochastic` through `Matrix.mem_rowStochastic_iff_sum`, to Mathlib's irreducibility `Matrix.IsIrreducible` and primitivity `Matrix.IsPrimitive`, and to Markov kernels `ProbabilityTheory.IsMarkovKernel` with `ProbabilityTheory.Kernel.Invariant` for stationary laws and `ProbabilityTheory.Kernel.IsReversible` for detailed balance. Mathlib has no Markov chain convergence theorem in this search: `thm:stationary-exists-unique` and `thm:markov-convergence` are proved in `Math3.P1` (targets; the coupling proof is in reach for finite chains), else `def StationaryExistsUnique : Prop` and `def MarkovConvergence : Prop`. `thm:polya-recurrence` is `def PolyaRecurrence : Prop` with the proof in the text; the one dimensional case is a target.

**P1.C13 Simulation.** 30 pages.

- Sections:
  - 13.1 Pseudorandom numbers: what a generator is and what it is not; the generators of Go's `math/rand/v2` (PCG and ChaCha8), seeds and reproducibility.
  - 13.2 The inverse transform method, from the quantile transform of chapter 3.
  - 13.3 Discrete laws: the table method and the alias method.
  - 13.4 Rejection sampling, with its proof and its cost.
  - 13.5 Normal samples: the Box-Muller transform (polar coordinates of chapter 7).
  - 13.6 Monte Carlo estimates with error bars from the CLT; variance reduction by antithetic variables and control variates.
  - 13.7 Simulating Markov chains, and a first look at the Metropolis algorithm.
  - 13.8 Testing a generator and a sampler: the chi-squared test named, the empirical distribution function compared.
- Statements: `def:pseudorandom-generator`, `def:alias-table`, `def:rejection-sampler`, `def:monte-carlo-estimator`; `thm:inverse-transform`, `thm:rejection-correct`, `thm:box-muller`, `thm:monte-carlo-error`, `thm:metropolis-stationary`; `prop:alias-correct`.
- Figures (9): `p1-inverse-transform` (uniform points mapped through the quantile function); `p1-alias-table` (the bars of the alias method after levelling); `p1-rejection` (accepted and rejected points under an envelope); `p1-box-muller` (uniform pairs mapped to normal pairs); `p1-monte-carlo-error` (the error against n on log scales, slope −1/2); `p1-antithetic` (variance with and without antithetic pairs); `p1-metropolis-trace` (a Metropolis chain sampling a two-hump density); `p1-qq-plot` (sample quantiles against normal quantiles); `p1-bad-generator` (the planes of RANDU in three dimensions).
- Exercises: ★ inverse transforms for given laws. ★★ the acceptance rate of a rejection sampler; the alias table for a small law by hand. ★★★ the correctness of rejection sampling; Box-Muller in full with the change of variables (Link to N2, section 9; optional). ★★★★ the defect of RANDU: the triples lie on 15 planes (Marsaglia, 1968). (Compute) all the samplers of the chapter with tests against the true laws. (Lean) the correctness of the inverse transform for a distribution function with a continuous inverse.
- Algorithms: `examples/P1/sampling/`: inverse transform, alias method, rejection, Box-Muller and Metropolis, each with a test (`alg:inverse-transform`, `alg:alias-method`, `alg:rejection`, `alg:box-muller`, `alg:metropolis`); `examples/P1/randu/` (`alg:randu`).
- Lean: module `Math3/P1/Ch13Simulation.lean`. Mathlib has no sampling algorithms in this search. `thm:inverse-transform` is proved in `Math3.P1` from `ProbabilityTheory.cdf` and the quantile of chapter 3 (target). `thm:rejection-correct` is proved in `Math3.P1` for laws with densities (target), else `def RejectionSamplingCorrect : Prop`. `thm:box-muller` uses `integral_comp_polarCoord_symm` and the Gaussian measure (target), else `def BoxMuller : Prop`. `thm:monte-carlo-error` is a corollary of `thm:clt`. `thm:metropolis-stationary` is detailed balance for the book's `FiniteChain`, proved in `Math3.P1`.

Budget change (2026-12-21, tamnd/math3-handbook#2507). Planned figures, exercises and proofs exceed the first estimate; trims done in tamnd/math3-handbook#2516, #2649 and #2650. After the trims Chapter 7 takes about 34.8 bare pages, Chapter 8 about 32.9 and Chapter 13 about 32.0, and the rest is definitions, proofs, worked examples, figures and code. Chapter 7 goes from 32 to 33 pages, Chapter 8 from 30 to 31 and Chapter 13 from 28 to 30, so that each is within 8 percent of its budget. Chapter 9 (24.4 bare pages) goes from 26 to 25, and the other three pages come from the room of the volume. The sum of the chapter budgets goes from 394 to 397, and the volume budget stays 450.

## 7. The order of writing

### 7.1 The order

The five volumes are written after the pilot (A1 at v0.4.0, A2 at v0.5.0) and after the review of the pilot, which fixes the measured cost of a chapter of text and of Lean. The order follows the prerequisites and the milestones of 15_first_milestones.md:

| Milestone | Volume | Starts when | Needs finished |
| --- | --- | --- | --- |
| v0.6.0 | F1 Proofs | the review of the pilot is done | nothing (A1 and A2 are done) |
| v0.7.0 | N1 Calculus | F1 chapters 1 to 6 are merged | F1 for the language of sets, functions and order |
| v0.8.0 | D1 Discrete Mathematics | F1 is released | F1 |
| v0.8.0 | N2 Multivariable Calculus | N1 chapters 1 to 11 are merged | N1 and A1 |
| v0.9.0 | P1 Probability | D1 chapter 15 and N1 are merged | N1 and D1 |

F1 comes first because it is first on each reading path (roadmap/paths.md) and because N1, D1 and the later volumes recall its homes: sets, functions, relations, induction, the binomial coefficient, divisibility and cardinality. N1 comes next because N2 and P1 need it. D1 and N2 share the milestone v0.8.0; if the pilot shows that one milestone cannot hold two volumes, v0.8.0 is N2, v0.8.5 is D1, and P1 stays at v0.9.0, as 15_first_milestones.md allows.

### 7.2 What runs in parallel

- **N1 and D1.** D1 needs only F1. Its writing starts as soon as F1 is released, in parallel with N1. D1 releases with N2 at v0.8.0, so it has two milestones of time; this is the slack of phase 2.
- **N2 and the end of D1.** N2 starts when N1 has the integral (chapter 11). N1 chapters 12 to 17 and N2 chapters 1 to 9 can be written at the same time, because N2 uses only N1 chapters 1 to 11 before its chapter 10.
- **P1 and the end of N2.** P1 chapters 1 to 3 and 5 need only N1 series and D1, chapter 15, and start when D1 chapter 15 is merged. P1 chapters 6 to 8 need N1 chapter 12 (improper integrals and the Gaussian integral). P1 never needs N2, so P1 does not wait for it.
- **Lean behind the text.** In each volume the Lean pull request of a chapter follows the text by one chapter ([quality.md](../quality.md), definition of done). The Lean work of N1, chapter 10 (the Riemann integral with its bridge) and of N2, chapters 10 to 16 (the integrals and the theorems of Green, Stokes and Gauss) is the largest of phase 2; it is planned on server3 and server4 in parallel with the text of the next chapters.
- **Figures and Go listings.** The figures of a volume are drawn with its chapters, but the shared Go programs come first: the graph type of D1 (`examples/D1/graphs/`) before D1 chapter 9, and the sampling package of P1 (`examples/P1/sampling/`) before P1 chapter 10. N2, chapter 10 is written before P1, so its Monte Carlo listing has its own small sampler; the listings of one volume do not import the listings of another.

### 7.3 Inside each volume

Each volume is written in chapter order, with two exceptions. In N1, chapter 16 (elementary functions) is written right after chapter 15, but the earlier chapters mark each use of exp, log, sin and cos as an example that waits for chapter 16; the writer checks these marks when chapter 16 is merged. In D1, chapter 15 (discrete probability) is written before chapter 14 (Ramsey), because Erdős's lower bound in chapter 14 uses it; the chapter numbers do not change.

## 8. One concept, one home (D5)

### 8.1 The homes

The table gives the home of each concept that more than one first year volume uses. The registry `concepts/<shelf>.yaml` takes these homes when each volume starts; the other volumes recall the concept with a concept reference ([content-format.md](../content-format.md)) and do not define it again.

| Concept | Home | Recalled in |
| --- | --- | --- |
| Statement, connective, quantifier, proof by contradiction, contrapositive | F1 chapters 1 to 3 | all |
| Set, subset, union, intersection, complement, power set, product | F1 chapter 4 | all |
| Function, injective, surjective, bijective, inverse, image, preimage | F1 chapter 5 | all |
| Relation, equivalence relation, partition, partial order, upper bound, least upper bound in an order | F1 chapter 6 | N1 chapter 1 (supremum in ℝ), D1 chapter 8 |
| Natural numbers with 0, induction, recursion, sum and product notation, factorial, Fibonacci numbers | F1 chapter 7 | N1, D1 chapters 1, 6 |
| Binomial coefficient, binomial theorem | F1 chapter 7 | D1 chapter 3 (the counting meaning is a theorem there, not a new concept), N1 chapter 15, P1 chapter 5 |
| Divisibility, gcd, prime, congruence, ℤ/nℤ | F1 chapters 8 and 9 | D1 chapter 5 (totient), A1 (finite fields as examples) |
| Finite set and its size, countable set, uncountable set | F1 chapter 10 | D1 chapter 1, N1 chapter 1, P1 chapter 1 |
| Pigeonhole principle (no injection from n + 1 into n) | F1 chapter 10 | D1 chapter 4 (the general form is a theorem there) |
| Ordered field, real numbers, supremum in ℝ, completeness | N1 chapter 1 | N2, P1 |
| Limit of a sequence, series, absolute convergence | N1 chapters 2 and 4 | N2, D1 (Link), P1 |
| Limit and continuity of a function of one variable | N1 chapter 5 | N2 chapter 2 (generalizes to ℝ^n), P1 |
| Derivative of a function of one variable | N1 chapter 7 | N2 chapter 4 (the total derivative generalizes it), P1 |
| Riemann integral on an interval, improper integral | N1 chapters 10 and 12 | N2 chapter 10 (generalizes to boxes), P1 chapters 3, 4 and 6 |
| Power series, radius of convergence | N1 chapter 15 | D1 chapter 7 (Link), P1 chapter 9 |
| exp, log, sin, cos, π, the gamma function | N1 chapters 12 and 16 | N2, P1 |
| Gaussian integral | N1 chapter 12 | N2 chapter 11 (second proof), P1 chapter 6 |
| Differential equation, initial value problem | N1 chapter 17 | N2 (flow lines), later N4 |
| Contraction and fixed point (one variable) | N1 chapter 13 | N2 chapter 8 (generalizes to ℝ^n) |
| Vector in ℝ^n, dot product, norm, matrix, linear map, matrix of a linear map, determinant, eigenvalue, inner product, orthogonal projection | A1 | N2, and D1 and P1 in Link sections only |
| Symmetric matrix, quadratic form, positive definite matrix, with the 2 by 2 test | A1 (required of A1 by this plan) | N2 chapters 7 and 9, P1 chapter 7 (bivariate normal, as a Link) |
| Cross product in ℝ³ | A1 | N2 chapters 3, 14 and 15 |
| Open set, closed set, compact set in ℝ^n | N2 chapter 2 | later N3 (metric spaces, with `generalizes`) |
| Partial derivative, total derivative, Jacobian matrix, gradient, Hessian | N2 chapters 4 to 6 | P1 (gradient only in remarks), later volumes |
| Multiple integral, change of variables in ℝ^n | N2 chapters 10 and 11 | P1 chapter 7 in a Link section |
| Line integral, surface integral, curl, divergence, differential form | N2 chapters 12 to 16 | later volumes |
| Counting principles, permutation, combination, multinomial coefficient | D1 chapters 1 and 2 | P1 chapter 5 |
| Inclusion-exclusion, derangement | D1 chapter 5 | P1 chapter 1 (the probability form is a corollary) |
| Linear recurrence, generating function (formal) | D1 chapters 6 and 7 | P1 chapter 9 (the pgf as a function) |
| Graph, walk, path, cycle, connected, tree, matching, coloring | D1 chapters 9 to 13 | P1 chapter 12 (chains as weighted graphs), later D3 |
| Ramsey number | D1 chapter 14 | later D3 |
| Finite probability space, event, conditional probability (finite), independence (finite), random variable (finite), expectation (finite), variance (finite) | D1 chapter 15 | P1 chapters 1 to 4 define the general concepts with `generalizes` |
| O-notation at infinity, Θ, running time | D1 chapter 16 | P1 chapter 13 |
| Little o and big O near a point | N1 chapter 9 | N1 chapter 13 (error bounds), N2 chapters 4 and 6 |
| Probability space (general), σ-algebra, random variable, distribution, distribution function, density | P1 chapters 1 and 3 | later P2, P3 |
| Expectation, variance, covariance (general) | P1 chapters 4 and 7 | later P2, P3 |
| Conditional expectation (first year) | P1 chapter 8 | P3 (generalizes) |
| Moment generating function, probability generating function | P1 chapter 9 | later P2, P3 |
| Convergence in probability, almost surely, in distribution | P1 chapter 10 | P3 (generalizes) |
| Markov chain (discrete time, countable states) | P1 chapter 12 | later P4 |
| Characteristic function of a random variable | P3 chapter 6 (D5 and the concept registry) | P1 names it only in a pointer forward |

### 8.2 Concepts that two volumes need in two forms

Four pairs need care. In each pair the later form gets its own concept id with `generalizes` and a Lean theorem that the earlier form is a special case (roadmap/graph.md, concept rule 3).

- **Finite and general probability.** D1, chapter 15 defines the finite space with sums (`Math3.D1.FinProbSpace`); P1, chapter 1 defines the general space with Mathlib's `MeasureSpace` and proves in `Math3.P1` that the finite space gives a probability measure with the same probabilities and expectations. Expectation, independence, variance and conditional probability follow the same pattern.
- **Limits in ℝ and in ℝ^n.** N1 defines limits and continuity with the absolute value; N2, chapter 2 defines them with the norm and proves that for n = 1 they agree with N1's. Both bridge to Mathlib's filters, so the agreement is also a Lean theorem.
- **The Riemann integral on an interval and on a box.** N1, chapter 10 defines `Math3.N1.Darboux`; N2, chapter 10 defines the integral over a box and proves that on an interval it is N1's.
- **The O-notation.** D1, chapter 16 defines O for sequences at infinity; N1 uses o and O at a point for Taylor's formula and error bounds. These are one concept in Mathlib (`Asymptotics.IsBigO` with a filter). The book keeps one home in D1 for O at infinity and gives N1 its own concept "little o and big O at a point" with its own home in N1, chapter 9; neither generalizes the other in the book, and both bridge to `Asymptotics.IsBigO`.

### 8.3 Lean modules and imports

By D8 each volume is one `lean_lib`, and `Math3/<code>/` imports only Mathlib, `Math3.Core` and the libraries of its prerequisites. The imports of the five volumes:

| Library | Imports |
| --- | --- |
| `Math3.F1` | Mathlib, `Math3.Core` |
| `Math3.N1` | Mathlib, `Math3.Core`, `Math3.F1` |
| `Math3.N2` | Mathlib, `Math3.Core`, `Math3.N1`, `Math3.A1` |
| `Math3.D1` | Mathlib, `Math3.Core`, `Math3.F1` |
| `Math3.P1` | Mathlib, `Math3.Core`, `Math3.N1`, `Math3.D1` |

The import of `Math3.F1` by `Math3.N1` follows `volumes.json` of [lean.md](../lean.md). The bridge theorems of `generalizes` live in the later library: `Math3.P1` proves the bridge from `Math3.D1.FinProbSpace`, `Math3.N2` the bridge from `Math3.N1.Darboux`. Link sections (section 9.2) have no Lean import: when a Link section needs a Lean fact from a volume outside the closure, it uses the Mathlib form directly, as P1, chapter 13 does with `integral_comp_polarCoord_symm`.

## 9. Links between the volumes and with A1

### 9.1 What A1 gives to the first year

A1 is a prerequisite of N2 only. N2 uses from A1:

| N2 chapter | What it uses from A1 |
| --- | --- |
| 1 | vectors, dot product, norm, Cauchy-Schwarz, matrices as linear maps |
| 4 and 5 | the matrix of a linear map; the chain rule as the product of the Jacobian matrices, which is the theorem of A1 that the matrix of a composition is the product of the matrices |
| 7 | symmetric matrices, quadratic forms, positive definite matrices and the 2 by 2 test with the determinant and the trace; the normal equations of least squares |
| 8 | invertible matrices and the solution of linear systems by elimination (Newton's method in ℝ^n) |
| 9 | eigenvalues of a symmetric matrix as extreme values of the quadratic form on the sphere; this proves the real case of the spectral theorem in a weak form, which A2 proves in full |
| 11 | the determinant as the factor of volume of a linear map; the Gaussian integral with a positive definite matrix |
| 14 and 15 | the cross product in ℝ³ and its length as an area |
| 16 | the determinant as an alternating multilinear form (the wedge product) |

Two items are requirements on A1 from this plan. A1 must define positive definite symmetric matrices with the 2 by 2 test, and must state that the determinant of a linear map is the factor by which it multiplies area and volume. If the plan of A1 puts them in A2, N2 moves them into a "Link to A2" section or the roadmap adds A2 as a prerequisite of N2; the review of the pilot decides.

F1 gives to A1 the language of sets, functions and relations. A1 is written before F1 (D2, 15_first_milestones.md), so A1 uses that language with a short recall in its introduction; when F1 is written, the concept registry moves the homes of set, function and equivalence relation to F1, and A1 keeps recalls (roadmap/graph.md, section 3, rule 4).

### 9.2 Link sections

Three volumes need a concept whose home is outside their prerequisite closure: D1 and P1 use matrices from A1, P1 uses the change of variables of N2, and D1 uses limits and power series of N1. This plan uses a "Link to X" section or exercise for each such case:

- A Link section is marked in the source with the code of the volume it links to, as `{link=A1}`. It recalls the concept with a concept reference to its home, uses it, and adds nothing to the volume that the rest of the volume depends on. Its exercises are marked "(Link to X, optional)" and are never at the ★ level.
- `mhb check` accepts a concept use outside the closure only inside a Link section, and fails if a section outside a Link section refers to a statement inside one.
- A Link section has no Lean import from outside the closure (section 8.3).

The Link sections of the first year:

| Volume and place | Links to | Content |
| --- | --- | --- |
| D1 chapter 5.3 | N1 | the proportion of derangements tends to 1/e |
| D1 chapter 7.7 | N1 | when a formal power series is a function |
| D1 chapter 9.7 | A1 | the adjacency matrix and its powers count walks (`SimpleGraph.adjMatrix_pow_apply_eq_card_walk`) |
| D1 chapter 11.7 and the ★★★★ exercise | A1 | the matrix-tree theorem with the Laplacian (`SimpleGraph.lapMatrix`) |
| D1 chapter 12, ★★★★ exercise | A1 | Birkhoff's theorem on doubly stochastic matrices |
| D1 chapter 16.3 | N1 | the growth of log, powers and exponentials by limits |
| P1 chapter 7.6 | N2 | the change of variables for joint densities |
| P1 chapter 7.7 | A1 | the covariance matrix of the bivariate normal |
| P1 chapter 8.5 | A1 | conditional expectation as an orthogonal projection |
| P1 chapter 12.2 | A1 | the transition matrix and its powers |
| P1 chapter 13, ★★★ Box-Muller exercise | N2 | the proof by the change of variables |

D5 allows Link sections (roadmap/graph.md, rule 5). A pointer forward has no proofs or exercises; a Link section goes further, because it uses the concept. The alternative is to add A1 to the prerequisites of D1 and P1 and N2 to those of P1; that would delay P1 behind N2 and break the parallel plan of section 7.2. P1 has two exceptions outside its Link sections, and its text recalls what it uses in both places: Section 7.2 takes double integrals from N2, Chapter 10, and Section 13.5 uses the change of variables theorem of the Link section 7.6.

### 9.3 Links among the five volumes

| From | To | What passes |
| --- | --- | --- |
| F1 chapter 6 | N1 chapter 1 | the least upper bound in an order; N1 adds completeness of ℝ |
| F1 chapter 7 | D1 chapters 1, 3 and 6 | induction, recursion, the binomial coefficient by Pascal's rule; D1 proves its counting meaning |
| F1 chapter 10 | D1 chapter 4; N1 chapter 1 | the no-injection theorem; countability, used for the uncountability of ℝ |
| F1 chapter 11 | N1 chapter 1 | the gaps in ℚ, the motive for ℝ |
| N1 chapters 7 to 11 | N2 chapters 4 to 12 | derivatives and integrals of one variable, used along lines, segments and curves |
| N1 chapter 13 | N2 chapter 8 | contractions and Newton's method, generalized to ℝ^n |
| N1 chapter 12 | N2 chapter 11; P1 chapter 6 | the Gaussian integral and the gamma function |
| N1 chapters 4 and 15 | P1 chapters 4 and 9 | absolute convergence for expectations; power series for generating functions |
| N1 chapter 14 | P1 chapter 10 | the Weierstrass theorem, proved again with Bernstein polynomials |
| D1 chapter 7 | P1 chapter 9 | formal generating functions become probability generating functions |
| D1 chapters 9 and 10 | P1 chapter 12 | graphs and walks; a Markov chain is a random walk on a weighted directed graph |
| D1 chapter 15 | P1 chapters 1 to 4 | the finite probability space, generalized |
| D1 chapter 16 | P1 chapter 13 | the cost of sampling algorithms in O-notation |
| N2 chapter 11 | P1 chapter 7 | change of variables (Link) |

### 9.4 What the first year hands on

The five volumes and A1 and A2 are the first year. The year 2 volumes recall their homes: N3 recalls N1 and generalizes the limits of N2, chapter 2 to metric spaces; N4 recalls N1, chapter 17 and N2, chapter 8; D2 and D3 recall D1 and use A1; P2 recalls P1, N2 and A2; C1 recalls N1, chapter 13 and N2, chapter 8; C2 recalls D1, chapter 16 and P1. Each first year volume ends with a "Where this goes" paragraph that names these volumes as pointers forward (roadmap/graph.md, section 1, rule 4).
