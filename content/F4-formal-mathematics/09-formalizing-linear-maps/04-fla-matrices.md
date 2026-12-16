---
title: Matrices and maps
---

A1 proves in @thm:matrix-of-map that each linear map $T \colon K^n \to K^m$ is the multiplication by exactly one $m \times n$ matrix $A$: the matrix whose column $j$ is $T\mathbf{e}_j$. This section states and proves the theorem in Lean, and then proves that the matrix of a composition is the product of the matrices.

## Matrices in Mathlib

In Mathlib a matrix is a function of two indices.

```lean
#print Matrix
```

```text
def Matrix.{u, u', v} : Type u → Type u' → Type v → Type (max u u' v) :=
fun m n α => m → n → α
```

So `Matrix (Fin m) (Fin n) K` is the type `Fin m → Fin n → K`, and `A i j` is the entry in row `i` and column `j`, with indices that start at 0. A vector of `Kⁿ` is a function `Fin n → K`. The product of a matrix and a vector is `A *ᵥ x`, and its entry `i` is the sum over `j` of `A i j * x j`. The notation `!![1, 2; 3, 4]` writes a matrix row by row, and `![1, 0]` writes a vector.

```lean
open Matrix

#eval !![1, 2; 3, 4] *ᵥ ![1, 0]
#eval !![1, 2; 3, 4] *ᵥ ![0, 1]
```

```text
![1, 3]
![2, 4]
```

The two results are the columns of the matrix. This is the idea of the whole section: a matrix times the unit vector $\mathbf{e}_j$ is column $j$. In Lean the unit vector $\mathbf{e}_j$ is `Pi.single j 1`: the function that is `1` at `j` and `0` elsewhere.

The map $\mathbf{x} \mapsto A\mathbf{x}$ is linear, and Mathlib packs it with its proofs as `Matrix.mulVecLin A : (Fin n → K) →ₗ[K] (Fin m → K)`. Its values are the products, by computation:

```lean
example (A : Matrix (Fin 2) (Fin 3) ℚ) (x : Fin 3 → ℚ) : A.mulVecLin x = A *ᵥ x := rfl
```

## The matrix of a map

We define the matrix of a linear map entry by entry, as A1 does: the entry `(i, j)` is coordinate `i` of $T\mathbf{e}_j$.

```lean
open Matrix

variable {K : Type*} [Field K] {m n p : ℕ}

namespace F4

def matrixOf (T : (Fin n → K) →ₗ[K] (Fin m → K)) : Matrix (Fin m) (Fin n) K :=
  fun i j => T (Pi.single j 1) i
```

::: theorem thm:fla-matrix-of-map (The matrix of a map, formal) {lean="none: the theorem matrix_of_map of this chapter, below"}
For each `T : (Fin n → K) →ₗ[K] (Fin m → K)`, `T x = matrixOf T *ᵥ x` for all `x`, and each matrix `A` with `T x = A *ᵥ x` for all `x` is `matrixOf T`. It formalizes @thm:matrix-of-map.
:::

```lean
theorem matrix_of_map (T : (Fin n → K) →ₗ[K] (Fin m → K)) :
    (∀ x, T x = matrixOf T *ᵥ x) ∧
      ∀ A : Matrix (Fin m) (Fin n) K, (∀ x, T x = A *ᵥ x) → A = matrixOf T := by
  constructor
  · intro x
    have hx : x = ∑ j, x j • Pi.single j 1 := by
      ext i
      simp [Finset.sum_apply, Pi.single_apply]
    conv_lhs => rw [hx]
    rw [map_sum]
    ext i
    simp [Matrix.mulVec, dotProduct, matrixOf, Finset.sum_apply, mul_comm]
  · intro A hA
    ext i j
    simp [matrixOf, hA]
```

The proof of existence is the proof of A1. The vector $\mathbf{x}$ is the combination $\sum_j x_j \mathbf{e}_j$ of the unit vectors, which is `hx`. The tactic `conv_lhs => rw [hx]` puts this form of `x` on the left side of the goal only, since a plain `rw [hx]` would also change the `x` on the right side. Then `map_sum` and `simp` with `map_smul` give $T\mathbf{x} = \sum_j x_j\, T\mathbf{e}_j$. Coordinate `i` of this sum is $\sum_j T(\mathbf{e}_j)_i\, x_j$, which is coordinate `i` of `matrixOf T *ᵥ x`. The last `simp` sees this after it unfolds `mulVec` and `dotProduct`, with `mul_comm` for the order of the factors.

The proof of uniqueness takes the entry `(i, j)` of `A`. Since `A *ᵥ Pi.single j 1` is column `j` of `A`, the hypothesis `hA` at the unit vector says that this column is $T\mathbf{e}_j$. Mathlib has this fact about columns as a lemma for `simp`, and `simp` finds it. @fig:fla-matrix-map shows both parts.

::: figure fig:fla-matrix-map {fig=f4-fla-matrix-map width=1.0}
The matrix of the map $T(x, y, z) = (x + 2y,\, y + 3z)$. Left: the unit vectors `Pi.single 0 1`, `Pi.single 1 1` and `Pi.single 2 1` of $\mathbb{Q}^3$. Middle: the matrix `matrixOf T`, whose column $j$ is $T\mathbf{e}_j$. Right: a vector $\mathbf{x}$ goes to $T\mathbf{x}$, which is the combination of the columns with the weights $x_0, x_1, x_2$.
:::

A test with `#eval`: the matrix of the map of a matrix is that matrix again.

```lean
def A0 : Matrix (Fin 2) (Fin 3) ℚ := !![1, 2, 0; 0, 1, 3]

#eval matrixOf A0.mulVecLin
#eval A0 *ᵥ ![1, 1, 1]
```

```text
!![1, 2, 0; 0, 1, 3]
![3, 4]
```

The first line computes $T\mathbf{e}_j$ for each $j$ and builds the matrix from the results. The `#eval` works here since the numbers are rational.

## The matrix of a composition

A1 proves @thm:composition-matrix for bases of any spaces. Here we prove it for the unit vectors of $K^n$, and we take the general form from Mathlib below. The proof uses the uniqueness part of @thm:fla-matrix-of-map: to show that a matrix is the matrix of a map, it is enough to show that it gives the values of the map.

```lean
theorem matrixOf_comp (S : (Fin m → K) →ₗ[K] (Fin p → K))
    (T : (Fin n → K) →ₗ[K] (Fin m → K)) :
    matrixOf (S ∘ₗ T) = matrixOf S * matrixOf T := by
  symm
  apply (matrix_of_map (S ∘ₗ T)).2
  intro x
  rw [LinearMap.comp_apply, (matrix_of_map T).1 x, (matrix_of_map S).1, Matrix.mulVec_mulVec]

end F4
```

After `symm` and `apply`, the goal is $S(T\mathbf{x}) = (AB)\mathbf{x}$ with $A$ and $B$ the matrices of $S$ and $T$. The rewrites replace $T\mathbf{x}$ by $B\mathbf{x}$, then $S(B\mathbf{x})$ by $A(B\mathbf{x})$, and the lemma `Matrix.mulVec_mulVec` turns $A(B\mathbf{x})$ into $(AB)\mathbf{x}$. A1 proves the same fact by the computation of column $j$ of the product. The proof here needs no computation with entries, since the theorem of the last part did that work.

## The forms of Mathlib

Mathlib has `matrixOf` under the name `LinearMap.toMatrix'`, and its inverse `Matrix.toLin'`. They form a linear equivalence between the maps of `Fin n → K` to `Fin m → K` and the matrices. For bases `b` of `V` and `c` of `W`, the map `LinearMap.toMatrix b c` gives the matrix of A1, @def:matrix-of-map, and the lemma `LinearMap.toMatrix_comp` is @thm:composition-matrix in full. @exr:fla-change-of-basis uses them for the change of basis.

::: check chk:fla-matrices
1. What does `#eval !![1, 2; 3, 4] *ᵥ ![1, 1]` print, and why is it the sum of the two columns?
2. Why does the proof of `matrix_of_map` use `conv_lhs => rw [hx]` and not `rw [hx]`?
3. The proof of `matrixOf_comp` never computes an entry of a product. Which theorem does that work for it?
:::
