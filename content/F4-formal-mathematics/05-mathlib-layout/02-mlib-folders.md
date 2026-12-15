---
title: The folders
---

Each file of Mathlib is a module, and the name of the module is the path of the file with dots: the file `Mathlib/LinearAlgebra/Matrix/ToLin.lean` is the module `Mathlib.LinearAlgebra.Matrix.ToLin`. The files sit in 33 top folders. This section is a tour of the large ones. One of the small ones is called `Basic`, with 52 files. By its README, it holds objects that all areas use and that need few imports. Examples are nonempty, finite and countable types, elementary logic, and the real and the complex numbers with their algebra and order.

## The top folders

The table gives the twelve largest top folders by number of files, with their lines at the pin. The program of Section 5.3 counted them.

| Folder | Files | Lines | What it holds |
| ------------------ | -----: | -------: | ------------------------------------------------------------ |
| `Algebra` | 1400 | 337 163 | groups, rings, fields, modules, ordered algebra, sums and products |
| `CategoryTheory` | 1140 | 278 033 | categories, functors, limits, abelian categories |
| `Analysis` | 817 | 256 242 | normed spaces, derivatives, special functions, inner product spaces |
| `RingTheory` | 735 | 193 835 | ideals, polynomials over rings, localization, Noetherian rings |
| `Topology` | 707 | 201 318 | topological spaces, metric spaces, compactness, continuity |
| `Data` | 663 | 143 584 | numbers, lists, finite sets, matrices, polynomials |
| `Tactic` | 420 | 84 922 | the tactics of Mathlib, such as `ring`, `linarith` and `positivity` |
| `LinearAlgebra` | 391 | 115 088 | spans, bases, dimension, matrices as maps, eigenvalues |
| `MeasureTheory` | 342 | 124 287 | measures, the integral, $L^p$ spaces |
| `Order` | 335 | 101 344 | partial orders, lattices, filters |
| `NumberTheory` | 254 | 79 557 | primes, congruences, arithmetic functions, $p$-adic numbers |
| `Combinatorics` | 192 | 60 298 | graphs, finite sets of sets, additive combinatorics |

`Data` holds the basic types: `Data/Nat` for the natural numbers, `Data/List` for lists, `Data/Matrix` for matrices as arrays of entries. The theory of a structure lives in the folder of its subject. The definition of a matrix is in `Data/Matrix`, and its determinant is in `LinearAlgebra/Matrix/Determinant`. `Tactic` holds programs, not theorems: each tactic of Chapter 7 has a file there.

The content of F1 is spread over a few folders. Elementary logic is in `Basic/Logic` and `Logic`, sets in `Data/Set`, and the number systems in `Data/Nat`, `Data/Int`, `Data/Rat` and `Basic/Real`. Bijections are in `Logic/Equiv`, relations and orders in `Order`, cardinals in `SetTheory/Cardinal`, and congruences in `Data/ZMod` and `NumberTheory`. The content of A1 is mostly in two places, as @fig:mlib-a1-map shows. The algebra is in `LinearAlgebra`, and the chapters with lengths and angles are in `Analysis/InnerProductSpace`, since Mathlib treats an inner product as a part of analysis. Matrices as arrays are in `Data/Matrix`, and linear differential equations are in `Analysis/ODE`.

::: figure fig:mlib-a1-map {fig=f4-mlib-a1-map width=0.8}
The chapters of A1 on the left, joined to the folders of Mathlib that hold their content. Six chapters use files of `LinearAlgebra/Matrix`. The chapter on vectors and the chapters from orthogonality to the SVD go to `Analysis/InnerProductSpace` (coloured lines). Mathlib has no folder for principal component analysis.
:::

## The module of a name

The documentation of Mathlib on the web has a page for each module, and each declaration on the page has a link to its source. In Lean, the environment knows the module of each declaration. This function asks for it:

```lean
open Lean in
/-- The module that declares the constant `n`. -/
def F4.moduleOf (n : Name) : CoreM Name := do
  let env ← getEnv
  let some i := env.getModuleIdxFor? n | throwError "{n} is not imported"
  return env.header.moduleNames[i.toNat]!

#eval F4.moduleOf ``Nat.Prime
#eval F4.moduleOf ``Module.finrank
#eval F4.moduleOf ``LinearMap.ker
#eval F4.moduleOf ``LinearMap.finrank_range_add_finrank_ker
#eval F4.moduleOf ``Real
#eval F4.moduleOf ``Real.pi
#eval F4.moduleOf ``Nat.succ_le_iff
#eval F4.moduleOf ``Function.Injective
```

```text
`Mathlib.Data.Nat.Prime.Defs
`Mathlib.LinearAlgebra.Dimension.Finrank
`Mathlib.Algebra.Module.Submodule.Ker
`Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
`Mathlib.Basic.Real.Basic
`Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
`Init.Data.Nat.Basic
`Init.Data.Function
```

The double backquote in ``` ``Nat.Prime ``` makes a name and checks that a declaration of that name exists. The output shows three things. First, the rank-nullity theorem in the form of A1 is in `FiniteDimensional/Lemmas`, a file of further results, not in a file called rank nullity. Second, the type `Real` is in `Basic/Real`, but the number $\pi$ is defined in the folder of special functions, since Mathlib defines it from the cosine. Third, some names come from Lean itself, in modules that start with `Init`: Lean has its own small library of natural numbers and functions, and Mathlib builds on it.

The names of modules often end with `Defs`, `Basic` or `Lemmas`. A file `Defs` holds the definitions with few lemmas and few imports. A file `Basic` holds the first facts. The other files of the folder hold the theory. This split keeps the definitions cheap to import, as Section 5.3 explains.

::: check chk:mlib-folders
1. In which top folder do you expect the definition of a continuous function? The derivative? The prime numbers?
2. What does `#eval F4.moduleOf ``nat.prime` do, with the name in lower case, and at what time does it fail?
3. Why is the determinant of a matrix not in the folder `Data/Matrix`?
:::
