---
title: Lời giải
source: content/F4-formal-mathematics/09-formalizing-linear-maps/solutions.md
source_hash: "bfdaeeee"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fla-plan
1. Trình kiểm tra tìm ra một chứng minh không chứng minh phát biểu của nó. Nó không thể tìm ra một định nghĩa khác với cuốn sách, hay một phát biểu nói điều gì đó khác với cuốn sách, vì nó không biết cuốn sách muốn nói gì.
2. Hai mũi tên: một từ @cor:injective-iff-surjective tới @thm:rank-nullity-maps, và một từ nó tới @prop:kernel-injective.
3. Định lý đếm số chiều của `V`, của hạt nhân và của ảnh. Hạt nhân là một không gian con của `V`, và ảnh là ảnh của `V`, nên cả hai có số chiều hữu hạn khi `V` có số chiều hữu hạn. Không gian `W` không đóng vai trò gì, và nó có thể có số chiều vô hạn, như A1 ghi chú sau định lý.
:::

::: answer chk:fla-maps
1. Hàm `toFun : V → W` không nhắc tới `K`; chỉ có luật `map_smul` nhắc tới nó. Cùng một nhóm có thể là không gian vectơ trên nhiều trường. Chẳng hạn, `ℂ` là một không gian vectơ trên `ℂ` và trên `ℝ`. Một ánh xạ có thể tuyến tính trên `ℝ` nhưng không tuyến tính trên `ℂ`, như phép liên hợp phức.
2. Các trường `map_add` và `map_smul` là các chứng minh. Hai chứng minh của cùng một mệnh đề thì bằng nhau theo tính không phân biệt chứng minh, nên `congr` đóng các phương trình này mà không cần trợ giúp.
3. `σ` là một ánh xạ vành từ các vô hướng của `V` tới các vô hướng của `W`. Trong `V →ₗ[K] W` nó là `RingHom.id K`, và `σ m` rút gọn về `m`.
:::

::: answer chk:fla-kernel-image
1. `LinearMap.ker T` được định nghĩa với tập nền `{v | T v = 0}`, cùng tập hợp như `kernel T`, nên hai cấu trúc trùng nhau bằng tính toán. `LinearMap.range T` được xây dựng như ảnh của `⊤` qua `T`, có tập nền là tập hợp `{w | ∃ v, v ∈ ⊤ ∧ T v = w}`. Nó có cùng các phần tử như `image T`, nhưng là một hạng thức khác, nên chứng minh phải so sánh các phần tử.
2. Vectơ `![1, 0, 0]`. Mỗi vectơ $(x, y, z)$ với $x + y = 1$ đều được, chẳng hạn `![0, 1, 7]`.
3. Bổ đề `map_sub` của Mathlib. Nó thay cho `LinMap.map_sub` của Mục 9.2.
:::

::: answer chk:fla-matrices
1. Nó in ra `![3, 7]`. Vectơ `![1, 1]` là $\mathbf{e}_0 + \mathbf{e}_1$, và tích với một vectơ đơn vị là một cột, nên kết quả là tổng của hai cột $(1, 3)$ và $(2, 4)$.
2. Một lệnh `rw [hx]` đơn thuần thay mỗi `x` trong mục tiêu, kể cả `x` trong `matrixOf T *ᵥ x` ở vế phải. Khi đó vế phải cũng trở thành một tổng dài, và lệnh `simp` cuối cùng không thấy các tọa độ của `matrixOf T *ᵥ x`. `conv_lhs` giới hạn phép viết lại ở vế trái.
3. Phần về tính duy nhất của `matrix_of_map`. Nó đưa khẳng định về các giá trị của ánh xạ trên các vectơ, và `Matrix.mulVec_mulVec` làm phần còn lại.
:::

::: answer chk:fla-dimension
1. Nó là `0`. Không gian `ℕ → ℝ` có số chiều vô hạn, và `finrank` cho giá trị rác `0` với một không gian như vậy.
2. Mỗi đường thẳng qua $\mathbf{0}$ không nằm trong mặt phẳng $x + y = 0$, chẳng hạn đường thẳng qua $(0, 1, 0)$ hoặc qua $(1, 1, 1)$.
3. Mỗi trường là một vành chia. Mathlib có một thể hiện cho ra một `DivisionRing K` từ một `Field K`, và tìm kiếm thể hiện tìm thấy nó khi một bổ đề đòi một vành chia.
:::

::: answer chk:fla-rank-nullity
1. Bước `hspan : C.map T = LinearMap.range T`.
2. Thứ tự `≤` trên các không gian con là quan hệ bao hàm, nên mục tiêu mở ra thành `∀ w, w ∈ LinearMap.range T → w ∈ C.map T`. Tactic `rintro` đưa vào `w` và một chứng minh của `∃ v, T v = w`, và mẫu `⟨v, rfl⟩` tách chứng minh đó ra và thay `w` bằng `T v`.
3. Nó biết các phương trình `hdim` và `hCdim`, trong đó `finrank K C` là thêm một số chưa biết. Mục tiêu suy ra từ hai phương trình bằng số học tuyến tính, việc mà `omega` làm được.
:::

::: answer chk:fla-corollaries
1. Kiểu `V ≃ₗ[K] W` là dữ liệu: các hạng thức của nó là các tương đương tuyến tính. Một phát biểu phải là một mệnh đề, và `Nonempty (V ≃ₗ[K] W)` là mệnh đề rằng kiểu đó có một hạng thức.
2. `Module.finBasis K W` được đánh chỉ số bởi `Fin (finrank K W)`, còn `Module.Basis.constr` cần các vectơ của `W` được đánh chỉ số bởi cùng kiểu với cơ sở của `V`, tức `Fin (finrank K V)`. Hai kiểu này chỉ bằng nhau nhờ giả thiết `hd`, không phải bằng tính toán, nên chứng minh xin Mathlib một cơ sở của `W` với kiểu chỉ số đúng.
3. Phần của Mục 9.3, với 67 dòng cho khoảng 1300 từ của A1. Nó tự tay xây dựng những gì Mathlib cho sẵn: hạt nhân và ảnh như các tập hợp, chứng minh rằng chúng là không gian con, và lại chính các tập hợp đó như các không gian con của Mathlib. A1 chỉ cần vài dòng cho các định nghĩa này và cho chứng minh.
:::

## Bài tập

::: solution exr:fla-state-five
Mã Lean của mọi lời giải tạo thành một tệp. Nó bắt đầu với các biến chung và với định nghĩa `LinMap` của Mục 9.2 cùng ép kiểu của nó.

```lean
open Module Matrix

variable {K V W U : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W] [AddCommGroup U] [Module K U]

namespace F4.Sol

structure LinMap (K V W : Type*) [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] where
  toFun : V → W
  map_add : ∀ u v, toFun (u + v) = toFun u + toFun v
  map_smul : ∀ (c : K) (v : V), toFun (c • v) = c • toFun v

instance : CoeFun (LinMap K V W) (fun _ => V → W) := ⟨LinMap.toFun⟩
```

Mỗi phát biểu là một định nghĩa có kiểu `Prop`. Lean kiểm tra các kiểu và các tên trong nó, và `#check` cho thấy nó là một mệnh đề.

```lean
section
variable (K V W)

def FibersStatement : Prop :=
  ∀ (T : V →ₗ[K] W) (v₀ v : V) (w : W), T v₀ = w → (T v = w ↔ v - v₀ ∈ LinearMap.ker T)

def DimensionBoundStatement : Prop :=
  FiniteDimensional K V → FiniteDimensional K W →
    ∀ T : V →ₗ[K] W, Function.Injective T → finrank K V ≤ finrank K W

def MapFromBasisStatement : Prop :=
  ∀ (n : ℕ) (b : Module.Basis (Fin n) K V) (w : Fin n → W),
    ∃! T : V →ₗ[K] W, ∀ i, T (b i) = w i

def InverseLinearStatement : Prop :=
  ∀ T : V →ₗ[K] W, Function.Bijective T →
    ∃ S : W →ₗ[K] V, (∀ w, T (S w) = w) ∧ ∀ v, S (T v) = v

def SimilarTraceStatement : Prop :=
  ∀ (n : ℕ) (A P : Matrix (Fin n) (Fin n) K), IsUnit P → (P⁻¹ * A * P).trace = A.trace

end

#check FibersStatement
```

```text
F4.Sol.FibersStatement.{u_1, u_2, u_3} (K : Type u_1) (V : Type u_2) (W : Type u_3) [Field K] [AddCommGroup V]
  [Module K V] [AddCommGroup W] [Module K W] : Prop
```

Trong (b), các giả thiết về số chiều hữu hạn xuất hiện như các tiền đề của một phép kéo theo, vì một định nghĩa có kiểu `Prop` không thể nhận đối số thể hiện sau `:=`. Một cách khác là đặt chúng vào dòng `variable`.
:::

::: solution exr:fla-read-statement
Nó cố hình thức hóa nửa sau của @cor:injective-iff-surjective, trường hợp một toán tử. Nó thiếu giả thiết `[FiniteDimensional K V]`. Trên không gian `ℕ → K` của mọi dãy, phép dịch phải `fun f n => if n = 0 then 0 else f (n - 1)` là tuyến tính và là đơn ánh. Nó không là toàn ánh, vì mỗi giá trị của nó có phần tử `0` tại `n = 0`. A1 đưa ra ví dụ này sau hệ quả.
:::

::: solution exr:fla-eval-matrix
```lean
#eval !![1, 2; 3, 4] *ᵥ ![2, -1]
#eval (!![1, 2; 3, 4] * !![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℚ)
#eval (Matrix.mulVecLin !![1, 2; 3, 4] : (Fin 2 → ℚ) →ₗ[ℚ] (Fin 2 → ℚ)) ![2, 5]
```

```text
![0, 2]
!![2, 1; 4, 3]
![12, 26]
```

Dòng đầu là $2$ lần cột thứ nhất trừ cột thứ hai. Tích với ma trận hoán đổi hai tọa độ thì hoán đổi hai cột. Dòng cuối là $2 (1, 3) + 5 (2, 4)$.
:::

::: solution exr:fla-ker-member
```lean
example : ![2, 1, -1] ∈ LinearMap.ker (Matrix.mulVecLin !![(1 : ℚ), -1, 1; 0, 1, 1]) := by
  rw [LinearMap.mem_ker]
  ext i
  fin_cases i <;> norm_num

example : ![1, 0] ∈ LinearMap.range (Matrix.mulVecLin !![(1 : ℚ), -1, 1; 0, 1, 1]) :=
  ⟨![1, 0, 0], by
    ext i
    fin_cases i <;> simp⟩
```

Vectơ `![1, 0]` là cột thứ nhất, nên `![1, 0, 0]` được biến thành nó.
:::

::: solution exr:fla-linear-map-rules
```lean
theorem LinMap.map_zero (T : LinMap K V W) : T 0 = 0 := by
  have h := T.map_smul 0 0
  rwa [zero_smul, zero_smul] at h

theorem LinMap.map_finsum (T : LinMap K V W) {ι : Type*} (s : Finset ι) (f : ι → V) :
    T (∑ i ∈ s, f i) = ∑ i ∈ s, T (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using T.map_zero
  | insert a s ha ih => rw [Finset.sum_insert ha, Finset.sum_insert ha, T.map_add, ih]

theorem LinMap.map_combination (T : LinMap K V W) {n : ℕ} (c : Fin n → K) (v : Fin n → V) :
    T (∑ i, c i • v i) = ∑ i, c i • T (v i) := by
  rw [T.map_finsum]
  simp only [T.map_smul]
```

Phép quy nạp trên tập hữu hạn tường minh có hai trường hợp. Với tập rỗng, hai vế là `T 0` và `0`. Với `insert a s` trong đó `a ∉ s`, cả hai tổng tách ra số hạng tại `a`, và `map_add` cùng giả thiết quy nạp làm phần còn lại.
:::

::: solution exr:fla-projection-kernel
```lean
def proj : LinMap K (K × K) (K × K) where
  toFun p := (p.1, 0)
  map_add p q := by simp
  map_smul c p := by simp

example : {p | proj (K := K) p = 0} = {p | p.1 = 0} := by
  ext p
  show (p.1, (0 : K)) = 0 ↔ p.1 = 0
  simp [Prod.ext_iff]

example : {w | ∃ p, proj (K := K) p = w} = {p | p.2 = 0} := by
  ext w
  constructor
  · rintro ⟨p, rfl⟩
    exact rfl
  · intro hw
    have hw' : w.2 = 0 := hw
    exact ⟨w, Prod.ext rfl hw'.symm⟩
```

Đối số `(K := K)` gọi tên trường, điều mà Lean không tự tìm ra được từ tập hợp.
:::

::: solution exr:fla-rotation
```lean
def ofMatrix {m n : ℕ} (A : Matrix (Fin m) (Fin n) K) : LinMap K (Fin n → K) (Fin m → K) where
  toFun x := A *ᵥ x
  map_add x y := Matrix.mulVec_add A x y
  map_smul c x := Matrix.mulVec_smul A c x

noncomputable def rot (θ : ℝ) : LinMap ℝ (Fin 2 → ℝ) (Fin 2 → ℝ) :=
  ofMatrix !![Real.cos θ, -Real.sin θ; Real.sin θ, Real.cos θ]

example (θ : ℝ) : rot θ ![1, 0] = ![Real.cos θ, Real.sin θ] := by
  ext i
  fin_cases i <;> simp [rot, ofMatrix]

example (θ φ : ℝ) (x : Fin 2 → ℝ) : rot θ (rot φ x) = rot (θ + φ) x := by
  ext i
  fin_cases i <;> simp [rot, ofMatrix, Real.cos_add, Real.sin_add] <;> ring
```

Sau `simp` với các công thức cộng, mỗi tọa độ là một phương trình giữa các đa thức theo $\cos\theta$, $\sin\theta$, $\cos\varphi$, $\sin\varphi$ và các tọa độ của $\mathbf{x}$, và `ring` chứng minh nó.
:::

::: solution exr:fla-zero-map
```lean
def zeroMap : LinMap K V W where
  toFun _ := 0
  map_add _ _ := by simp
  map_smul _ _ := by simp

example : {v | (zeroMap : LinMap K V W) v = 0} = Set.univ := by
  ext v
  simp only [Set.mem_univ, iff_true]
  exact rfl

example : {w | ∃ v, (zeroMap : LinMap K V W) v = w} = {0} := by
  ext w
  simp only [Set.mem_singleton_iff]
  constructor
  · rintro ⟨v, rfl⟩
    exact rfl
  · rintro rfl
    exact ⟨0, rfl⟩
```

Phần 4 của @ex:kernel-image phát biểu cả hai sự kiện. Ảnh là không gian con không, nên hạng là $0$, và hạt nhân là toàn bộ $V$, nên số khuyết là $\dim V$. Định lý hạng và số khuyết trở thành $\dim V = \dim V + 0$.
:::

::: solution exr:fla-equiv-id
```lean
def LinMap.id : LinMap K V V where
  toFun v := v
  map_add _ _ := rfl
  map_smul _ _ := rfl

def LinMap.comp (S : LinMap K W U) (T : LinMap K V W) : LinMap K V U where
  toFun v := S (T v)
  map_add u v := by rw [T.map_add, S.map_add]
  map_smul c v := by rw [T.map_smul, S.map_smul]

def LinMap.toLinearMap (T : LinMap K V W) : V →ₗ[K] W where
  toFun := T
  map_add' := T.map_add
  map_smul' := T.map_smul

def LinMap.ofLinearMap (T : V →ₗ[K] W) : LinMap K V W where
  toFun := T
  map_add := T.map_add
  map_smul := T.map_smul

example : (LinMap.id : LinMap K V V).toLinearMap = LinearMap.id := rfl

example (S : W →ₗ[K] U) (T : V →ₗ[K] W) :
    LinMap.ofLinearMap (S ∘ₗ T) = (LinMap.ofLinearMap S).comp (LinMap.ofLinearMap T) := rfl
```

Cả hai vế là các cấu trúc được xây dựng từ cùng một hàm, `fun v => v` hoặc `fun v => S (T v)`, và từ các chứng minh. Các hàm trùng nhau khi mở các định nghĩa, và các chứng minh trùng nhau theo tính không phân biệt chứng minh, điều mà nhân kiểm tra dùng khi kiểm tra đẳng thức định nghĩa.
:::

::: solution exr:fla-dimension-bounds
```lean
theorem rank_nullity [FiniteDimensional K V] (T : V →ₗ[K] W) :
    finrank K V = finrank K (LinearMap.ker T) + finrank K (LinearMap.range T) := by
  have h1 := Submodule.finrank_quotient_add_finrank (LinearMap.ker T)
  have h2 := LinearEquiv.finrank_eq (LinearMap.quotKerEquivRange T)
  omega

theorem le_of_injective [FiniteDimensional K V] [FiniteDimensional K W] (T : V →ₗ[K] W)
    (h : Function.Injective T) : finrank K V ≤ finrank K W := by
  have h1 := rank_nullity T
  have h2 := Submodule.finrank_le (LinearMap.range T)
  rw [LinearMap.ker_eq_bot.mpr h, finrank_bot] at h1
  omega

theorem le_of_surjective [FiniteDimensional K V] (T : V →ₗ[K] W)
    (h : Function.Surjective T) : finrank K W ≤ finrank K V := by
  have h1 := rank_nullity T
  rw [LinearMap.range_eq_top.mpr h, finrank_top] at h1
  omega
```

Với một đơn ánh, hạt nhân là `⊥`, có số chiều $0$, nên $\dim V = \dim \operatorname{im} T \le \dim W$. Với một toàn ánh, ảnh là `⊤`, có số chiều $\dim W$, nên $\dim V = \dim \ker T + \dim W$. Nửa thứ hai không cần `W` có số chiều hữu hạn: nó suy ra từ phương trình.
:::

::: solution exr:fla-map-from-basis
```lean
theorem map_from_basis {n : ℕ} (b : Module.Basis (Fin n) K V) (w : Fin n → W) :
    ∃! T : V →ₗ[K] W, ∀ i, T (b i) = w i := by
  refine ⟨b.constr K w, fun i => b.constr_basis K w i, ?_⟩
  intro S hS
  apply b.ext
  intro i
  rw [hS, b.constr_basis]
```

`b.constr K w` là ánh xạ của A1: nó biến $\sum c_i \mathbf{b}_i$ thành $\sum c_i \mathbf{w}_i$. Về tính duy nhất, `Module.Basis.ext` nói rằng hai ánh xạ tuyến tính trùng nhau trên một cơ sở thì bằng nhau.
:::

::: solution exr:fla-matrix-rank-nullity
`#print Matrix.rank` cho thấy `A.rank` là `finrank R ↥A.mulVecLin.range`, số chiều của không gian cột.

```lean
theorem matrix_rank_nullity {m n : ℕ} (A : Matrix (Fin m) (Fin n) K) :
    A.rank + finrank K (LinearMap.ker A.mulVecLin) = n := by
  rw [Matrix.rank, LinearMap.finrank_range_add_finrank_ker, Module.finrank_fin_fun]
```

Đây là phép đếm của A1, Chương 2 cho một hệ $A\mathbf{x} = \mathbf{0}$ với $n$ ẩn. Hạng cộng số biến tự do bằng $n$, và các biến tự do cho một cơ sở của không gian null.
:::

::: solution exr:fla-nonzero-kernel
```lean
theorem exists_ne_zero_of_lt [FiniteDimensional K V] [FiniteDimensional K W]
    (T : V →ₗ[K] W) (h : finrank K W < finrank K V) : ∃ v, v ≠ 0 ∧ T v = 0 := by
  have h1 := rank_nullity T
  have h2 := Submodule.finrank_le (LinearMap.range T)
  have h3 : LinearMap.ker T ≠ ⊥ := by
    intro hk
    rw [hk, finrank_bot] at h1
    omega
  obtain ⟨v, hv, hne⟩ := Submodule.exists_mem_ne_zero_of_ne_bot h3
  exact ⟨v, hne, hv⟩
```

Với một ma trận có $m$ hàng và $n > m$ cột, hãy lấy `T = A.mulVecLin` từ `Kⁿ` tới `Kᵐ`. Khi đó hệ $A\mathbf{x} = \mathbf{0}$ có một nghiệm $\mathbf{x} \neq \mathbf{0}$.
:::

::: solution exr:fla-inverse-linear
```lean
noncomputable def LinMap.inverse (T : LinMap K V W) (h : Function.Bijective T) :
    LinMap K W V where
  toFun := Function.surjInv h.2
  map_add u w := by
    apply h.1
    rw [T.map_add]
    simp only [Function.surjInv_eq h.2]
  map_smul c w := by
    apply h.1
    rw [T.map_smul]
    simp only [Function.surjInv_eq h.2]
```

`Function.surjInv h.2` chọn cho mỗi `w` một vectơ mà `T` biến thành `w`, nhờ tiên đề chọn, nên định nghĩa là `noncomputable`. Để chứng minh một phương trình giữa các vectơ của `V`, `apply h.1` đòi cùng phương trình đó sau khi áp dụng `T`. Ở đó cả hai vế trở thành `u + w`, nhờ `map_add` và tính chất `Function.surjInv_eq` của các vectơ được chọn. Đây là chứng minh của A1.
:::

::: solution exr:fla-change-of-basis
```lean
theorem change_of_basis {n : ℕ} (b b' : Module.Basis (Fin n) K V) (T : V →ₗ[K] V) :
    LinearMap.toMatrix b' b' T =
      (b.toMatrix b')⁻¹ * LinearMap.toMatrix b b T * b.toMatrix b' := by
  have hinv : (b.toMatrix b')⁻¹ = b'.toMatrix b :=
    Matrix.inv_eq_left_inv (b'.toMatrix_mul_toMatrix_flip b)
  rw [hinv, basis_toMatrix_mul_linearMap_toMatrix_mul_basis_toMatrix]
```

Ma trận `b.toMatrix b'` có cột `j` là các tọa độ của `b' j` trong `b`, tức là ma trận $P$ của A1. Nghịch đảo của nó là ma trận theo chiều ngược lại, `b'.toMatrix b`, vì tích của hai ma trận là ma trận đơn vị theo `Module.Basis.toMatrix_mul_toMatrix_flip`. Bổ đề `basis_toMatrix_mul_linearMap_toMatrix_mul_basis_toMatrix` là phép đổi cơ sở cho một ánh xạ giữa hai không gian, mỗi không gian có hai cơ sở, và trường hợp của ta là trường hợp cả bốn cơ sở đều nằm trong `V`. Lệnh tìm kiếm `rw?` hoặc Loogle với `LinearMap.toMatrix, Module.Basis.toMatrix` tìm ra nó.
:::

::: solution exr:fla-section-six
Trong A1, một đẳng cấu là một ánh xạ tuyến tính song ánh. Trong Lean ta phát biểu nó như một vị từ, và nghịch đảo đến từ `LinearEquiv.ofBijective`, hàm gói ánh xạ cùng với nghịch đảo của nó.

```lean
def IsIsomorphism (T : V →ₗ[K] W) : Prop := Function.Bijective T

noncomputable def inverseOf (T : V →ₗ[K] W) (h : IsIsomorphism T) : W →ₗ[K] V :=
  (LinearEquiv.ofBijective T h).symm.toLinearMap

example (T : V →ₗ[K] W) (h : IsIsomorphism T) (w : W) : T (inverseOf T h w) = w :=
  (LinearEquiv.ofBijective T h).apply_symm_apply w

theorem isomorphic_iff_finrank [FiniteDimensional K V] [FiniteDimensional K W] :
    Nonempty (V ≃ₗ[K] W) ↔ finrank K V = finrank K W :=
  FiniteDimensional.nonempty_linearEquiv_iff_finrank_eq

theorem invertible_matrix {n : ℕ} (A : Matrix (Fin n) (Fin n) K) :
    (Function.Injective A.mulVecLin ↔ Function.Surjective A.mulVecLin) ∧
      (Function.Injective A.mulVec ↔ IsUnit A) ∧ (IsUnit A ↔ IsUnit A.det) :=
  ⟨LinearMap.injective_iff_surjective_of_finrank_eq_finrank rfl,
    Matrix.mulVec_injective_iff_isUnit, Matrix.isUnit_iff_isUnit_det A⟩

end F4.Sol
```

Mục 9.7 tự tay chứng minh @thm:isomorphic-iff-dimension. Mathlib có nó dưới tên `FiniteDimensional.nonempty_linearEquiv_iff_finrank_eq`, cho các môđun tự do có hạng hữu hạn trên các vành có điều kiện hạng mạnh. Phần của @thm:invertible-matrix về đơn ánh và toàn ánh là `LinearMap.injective_iff_surjective_of_finrank_eq_finrank`, cho các vành chia, và chứng minh `rfl` cho các số chiều bằng nhau, vì cả hai vế đều là `finrank K (Fin n → K)`. Mathlib phát biểu tính khả nghịch của một ma trận là `IsUnit A`. Các phát biểu khác của định lý trong A1 đến từ `Matrix.mulVec_injective_iff_isUnit` và `Matrix.isUnit_iff_isUnit_det`, và định thức chỉ xuất hiện ở A1, Chương 7. Mathlib phát biểu phần lớn các sự kiện này cho các vành giao hoán, không chỉ cho các trường, và với một kiểu chỉ số hữu hạn bất kỳ thay cho `Fin n`.
:::
