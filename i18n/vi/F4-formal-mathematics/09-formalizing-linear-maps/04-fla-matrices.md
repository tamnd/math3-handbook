---
title: Ma trận và ánh xạ
source: content/F4-formal-mathematics/09-formalizing-linear-maps/04-fla-matrices.md
source_hash: "5ee60b4c"
translator: agent
reviewed_by: ""
---

A1 chứng minh trong @thm:matrix-of-map rằng mỗi ánh xạ tuyến tính $T \colon K^n \to K^m$ là phép nhân với đúng một ma trận $m \times n$ là $A$: ma trận có cột $j$ là $T\mathbf{e}_j$. Mục này phát biểu và chứng minh định lý đó trong Lean, rồi chứng minh rằng ma trận của một hợp là tích của các ma trận.

## Ma trận trong Mathlib

Trong Mathlib, một ma trận là một hàm của hai chỉ số.

```lean
#print Matrix
```

```text
def Matrix.{u, u', v} : Type u → Type u' → Type v → Type (max u u' v) :=
fun m n α => m → n → α
```

Vậy `Matrix (Fin m) (Fin n) K` là kiểu `Fin m → Fin n → K`, và `A i j` là phần tử ở hàng `i` và cột `j`, với các chỉ số bắt đầu từ 0. Một vectơ của `Kⁿ` là một hàm `Fin n → K`. Tích của một ma trận và một vectơ là `A *ᵥ x`, và phần tử thứ `i` của nó là tổng theo `j` của `A i j * x j`. Ký hiệu `!![1, 2; 3, 4]` viết một ma trận theo từng hàng, và `![1, 0]` viết một vectơ.

```lean
open Matrix

#eval !![1, 2; 3, 4] *ᵥ ![1, 0]
#eval !![1, 2; 3, 4] *ᵥ ![0, 1]
```

```text
![1, 3]
![2, 4]
```

Hai kết quả là các cột của ma trận. Đây là ý tưởng của toàn bộ mục này: một ma trận nhân với vectơ đơn vị $\mathbf{e}_j$ là cột $j$. Trong Lean, vectơ đơn vị $\mathbf{e}_j$ là `Pi.single j 1`: hàm bằng `1` tại `j` và bằng `0` ở mọi chỗ khác.

Ánh xạ $\mathbf{x} \mapsto A\mathbf{x}$ là tuyến tính, và Mathlib đóng gói nó cùng các chứng minh thành `Matrix.mulVecLin A : (Fin n → K) →ₗ[K] (Fin m → K)`. Các giá trị của nó là các tích, bằng tính toán:

```lean
example (A : Matrix (Fin 2) (Fin 3) ℚ) (x : Fin 3 → ℚ) : A.mulVecLin x = A *ᵥ x := rfl
```

## Ma trận của một ánh xạ

Ta định nghĩa ma trận của một ánh xạ tuyến tính theo từng phần tử, như A1 làm: phần tử `(i, j)` là tọa độ `i` của $T\mathbf{e}_j$.

```lean
open Matrix

variable {K : Type*} [Field K] {m n p : ℕ}

namespace F4

def matrixOf (T : (Fin n → K) →ₗ[K] (Fin m → K)) : Matrix (Fin m) (Fin n) K :=
  fun i j => T (Pi.single j 1) i
```

::: theorem thm:fla-matrix-of-map (Ma trận của một ánh xạ, dạng hình thức) {lean="none: the theorem matrix_of_map of this chapter, below"}
Với mỗi `T : (Fin n → K) →ₗ[K] (Fin m → K)`, ta có `T x = matrixOf T *ᵥ x` với mọi `x`, và mỗi ma trận `A` với `T x = A *ᵥ x` với mọi `x` đều là `matrixOf T`. Nó hình thức hóa @thm:matrix-of-map.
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

Chứng minh sự tồn tại là chứng minh của A1. Vectơ $\mathbf{x}$ là tổ hợp $\sum_j x_j \mathbf{e}_j$ của các vectơ đơn vị, đó là `hx`. Tactic `conv_lhs => rw [hx]` chỉ đặt dạng này của `x` vào vế trái của mục tiêu, vì một `rw [hx]` thông thường cũng sẽ đổi `x` ở vế phải. Sau đó `map_sum` và `simp` với `map_smul` cho $T\mathbf{x} = \sum_j x_j\, T\mathbf{e}_j$. Tọa độ `i` của tổng này là $\sum_j T(\mathbf{e}_j)_i\, x_j$, chính là tọa độ `i` của `matrixOf T *ᵥ x`. `simp` cuối cùng thấy điều này sau khi nó mở rộng `mulVec` và `dotProduct`, với `mul_comm` cho thứ tự của các thừa số.

Chứng minh tính duy nhất lấy phần tử `(i, j)` của `A`. Vì `A *ᵥ Pi.single j 1` là cột `j` của `A`, giả thiết `hA` tại vectơ đơn vị nói rằng cột này là $T\mathbf{e}_j$. Mathlib có sự kiện này về các cột dưới dạng một bổ đề cho `simp`, và `simp` tìm ra nó. @fig:fla-matrix-map cho thấy cả hai phần.

::: figure fig:fla-matrix-map {fig=f4-fla-matrix-map width=1.0}
Ma trận của ánh xạ $T(x, y, z) = (x + 2y,\, y + 3z)$. Bên trái: các vectơ đơn vị `Pi.single 0 1`, `Pi.single 1 1` và `Pi.single 2 1` của $\mathbb{Q}^3$. Ở giữa: ma trận `matrixOf T`, có cột $j$ là $T\mathbf{e}_j$. Bên phải: một vectơ $\mathbf{x}$ đi tới $T\mathbf{x}$, là tổ hợp của các cột với các trọng số $x_0, x_1, x_2$.
:::

Một phép thử với `#eval`: ma trận của ánh xạ của một ma trận lại chính là ma trận đó.

```lean
def A0 : Matrix (Fin 2) (Fin 3) ℚ := !![1, 2, 0; 0, 1, 3]

#eval matrixOf A0.mulVecLin
#eval A0 *ᵥ ![1, 1, 1]
```

```text
!![1, 2, 0; 0, 1, 3]
![3, 4]
```

Dòng đầu tính $T\mathbf{e}_j$ với mỗi $j$ và dựng ma trận từ các kết quả. `#eval` chạy được ở đây vì các số là số hữu tỉ.

## Ma trận của một hợp

A1 chứng minh @thm:composition-matrix cho các cơ sở của các không gian bất kỳ. Ở đây ta chứng minh nó cho các vectơ đơn vị của $K^n$, và lấy dạng tổng quát từ Mathlib ở dưới. Chứng minh dùng phần duy nhất của @thm:fla-matrix-of-map: để chứng tỏ một ma trận là ma trận của một ánh xạ, chỉ cần chứng tỏ nó cho các giá trị của ánh xạ đó.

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

Sau `symm` và `apply`, mục tiêu là $S(T\mathbf{x}) = (AB)\mathbf{x}$ với $A$ và $B$ là các ma trận của $S$ và $T$. Các phép viết lại thay $T\mathbf{x}$ bằng $B\mathbf{x}$, rồi $S(B\mathbf{x})$ bằng $A(B\mathbf{x})$, và bổ đề `Matrix.mulVec_mulVec` biến $A(B\mathbf{x})$ thành $(AB)\mathbf{x}$. A1 chứng minh cùng sự kiện đó bằng cách tính cột $j$ của tích. Chứng minh ở đây không cần tính toán với các phần tử, vì định lý của phần trước đã làm việc đó.

## Các dạng của Mathlib

Mathlib có `matrixOf` dưới tên `LinearMap.toMatrix'`, và ánh xạ ngược của nó là `Matrix.toLin'`. Chúng tạo thành một tương đương tuyến tính giữa các ánh xạ từ `Fin n → K` tới `Fin m → K` và các ma trận. Với các cơ sở `b` của `V` và `c` của `W`, ánh xạ `LinearMap.toMatrix b c` cho ma trận của A1, @def:matrix-of-map, và bổ đề `LinearMap.toMatrix_comp` là toàn bộ @thm:composition-matrix. @exr:fla-change-of-basis dùng chúng cho phép đổi cơ sở.

::: check chk:fla-matrices
1. `#eval !![1, 2; 3, 4] *ᵥ ![1, 1]` in ra gì, và vì sao đó là tổng của hai cột?
2. Vì sao chứng minh của `matrix_of_map` dùng `conv_lhs => rw [hx]` mà không dùng `rw [hx]`?
3. Chứng minh của `matrixOf_comp` không bao giờ tính một phần tử của một tích. Định lý nào làm việc đó thay cho nó?
:::
