---
title: Hạt nhân và ảnh
source: content/F4-formal-mathematics/09-formalizing-linear-maps/03-fla-kernel-image.md
source_hash: "eddb55a7"
translator: agent
reviewed_by: ""
---

A1 định nghĩa hạt nhân của $T$ là tập các vectơ mà $T$ gửi tới $\mathbf{0}$, và ảnh là tập các giá trị của $T$ (@def:kernel và @def:image). Sau đó nó chứng minh rằng cả hai đều là không gian con, và rằng $T$ là đơn ánh khi và chỉ khi hạt nhân của nó là $\{\mathbf{0}\}$. Mục này làm điều tương tự trong Lean, và so sánh kết quả với `LinearMap.ker` và `LinearMap.range` của Mathlib.

## Hạt nhân và ảnh như các tập hợp

Ta theo A1 và định nghĩa hạt nhân và ảnh như các tập hợp trước. Chương 8 đã cho thấy một tập hợp là một vị từ, và ký hiệu `{v | ...}` dựng nó.

::: definition def:fla-kernel (Hạt nhân, dạng hình thức) {lean="none: the definition kernel of this chapter, below"}
Với `T : V →ₗ[K] W`, tập `kernel T : Set V` là `{v | T v = 0}`. Nó hình thức hóa @def:kernel.
:::

::: definition def:fla-image (Ảnh, dạng hình thức) {lean="none: the definition image of this chapter, below"}
Với `T : V →ₗ[K] W`, tập `image T : Set W` là `{w | ∃ v, T v = w}`. Nó hình thức hóa @def:image.
:::

```lean
variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

namespace F4

def kernel (T : V →ₗ[K] W) : Set V := {v | T v = 0}

def image (T : V →ₗ[K] W) : Set W := {w | ∃ v, T v = w}
```

## Cả hai đều là không gian con

A1 chứng tỏ một tập hợp là không gian con bằng phép thử không gian con, @thm:subspace-test: tập đó chứa $\mathbf{0}$, và đóng với phép cộng và phép nhân vô hướng. Ta viết ba điều kiện đó thành một vị từ `IsSubspace K S`, và phát biểu @prop:kernel-image-subspaces bằng nó.

::: theorem thm:fla-kernel-image-subspaces (Hạt nhân và ảnh là không gian con, dạng hình thức) {lean="none: the theorem kernel_image_subspaces of this chapter, below"}
Với mỗi `T : V →ₗ[K] W`, cả `IsSubspace K (kernel T)` và `IsSubspace K (image T)` đều đúng. Nó hình thức hóa @prop:kernel-image-subspaces.
:::

```lean
variable (K) in
def IsSubspace {X : Type*} [AddCommGroup X] [Module K X] (S : Set X) : Prop :=
  (0 : X) ∈ S ∧ (∀ u v, u ∈ S → v ∈ S → u + v ∈ S) ∧ ∀ (c : K) v, v ∈ S → c • v ∈ S

theorem kernel_image_subspaces (T : V →ₗ[K] W) :
    IsSubspace K (kernel T) ∧ IsSubspace K (image T) := by
  refine ⟨⟨map_zero T, ?_, ?_⟩, ⟨⟨0, map_zero T⟩, ?_, ?_⟩⟩
  · intro u v hu hv
    have hu' : T u = 0 := hu
    have hv' : T v = 0 := hv
    show T (u + v) = 0
    rw [map_add, hu', hv', add_zero]
  · intro c v hv
    have hv' : T v = 0 := hv
    show T (c • v) = 0
    rw [map_smul, hv', smul_zero]
  · rintro _ _ ⟨u, rfl⟩ ⟨v, rfl⟩
    exact ⟨u + v, map_add T u v⟩
  · rintro c _ ⟨v, rfl⟩
    exact ⟨c • v, map_smul T c v⟩
```

Chứng minh có bốn trường hợp của A1: tổng và bội, trong hạt nhân và trong ảnh. Với hạt nhân, các dòng `have hu' : T u = 0 := hu` mở rộng việc thuộc bằng tính toán, và tactic `show` làm điều tương tự cho mục tiêu. Với ảnh, mẫu `⟨u, rfl⟩` từ Mục 8.2 tách một việc thuộc `∃ u, T u = w`, và thay `w` bằng `T u`.

## Từ một tập hợp tới một không gian con

Vị từ `IsSubspace` là của ta. Trong Mathlib, một không gian con của `V` là một hạng thức của cấu trúc `Submodule K V`: một tập `carrier` cùng ba chứng minh tính đóng. Định lý của ta cho đúng các chứng minh này, nên hạt nhân trở thành một `Submodule`.

```lean
def kerSub (T : V →ₗ[K] W) : Submodule K V where
  carrier := kernel T
  zero_mem' := (kernel_image_subspaces T).1.1
  add_mem' := (kernel_image_subspaces T).1.2.1 _ _
  smul_mem' := (kernel_image_subspaces T).1.2.2

def rangeSub (T : V →ₗ[K] W) : Submodule K W where
  carrier := image T
  zero_mem' := (kernel_image_subspaces T).2.1
  add_mem' := (kernel_image_subspaces T).2.2.1 _ _
  smul_mem' := (kernel_image_subspaces T).2.2.2

example (T : V →ₗ[K] W) : kerSub T = LinearMap.ker T := rfl

example (T : V →ₗ[K] W) : rangeSub T = LinearMap.range T := by
  ext w
  rfl
```

`example` thứ nhất nói rằng hạt nhân của ta là hạt nhân của Mathlib, bằng tính toán. Hai không gian con bằng nhau khi các tập nền của chúng bằng nhau, và cả hai tập nền đều mở rộng thành `{v | T v = 0}`. Cái thứ hai cần `ext` trước, vì Mathlib dựng `LinearMap.range T` như ảnh của toàn bộ không gian `⊤` qua `T`, đó là một hạng thức khác có cùng các phần tử. Từ đây trở đi, tệp dùng `LinearMap.ker T` và `LinearMap.range T`, vốn có nhiều bổ đề trong Mathlib.

## Một ví dụ

@fig:fla-kernel-image cho thấy ánh xạ $T \colon \mathbb{R}^3 \to \mathbb{R}^2$ với $T(x, y, z) = (x + y,\, 2x + 2y)$. Hạt nhân của nó là mặt phẳng $x + y = 0$, và ảnh của nó là đường thẳng đi qua $(1, 2)$. Lean có thể kiểm tra các phần tử của cả hai. Ánh xạ này là một ma trận nhân với một vectơ, như Mục 9.4 giải thích, và `fin_cases` kiểm tra đẳng thức vectơ từng tọa độ một.

::: figure fig:fla-kernel-image {fig=f4-fla-kernel-image width=1.0}
Ánh xạ $T(x, y, z) = (x + y, 2x + 2y)$. Bên trái: trong $\mathbb{R}^3$, mặt phẳng $x + y = 0$ là `LinearMap.ker T`, và vectơ $(1, -1, 5)$ nằm trong nó. Bên phải: trong $\mathbb{R}^2$, đường thẳng đi qua $(1, 2)$ là `LinearMap.range T`. Điểm $(1, 0, 0)$ ở bên trái đi tới điểm $(1, 2)$ ở bên phải. Toàn bộ mặt phẳng đi tới gốc tọa độ.
:::

```lean
noncomputable def T3 : (Fin 3 → ℝ) →ₗ[ℝ] (Fin 2 → ℝ) :=
  Matrix.mulVecLin !![1, 1, 0; 2, 2, 0]

example : ![1, -1, 5] ∈ LinearMap.ker T3 := by
  rw [LinearMap.mem_ker]
  ext i
  fin_cases i <;> simp [T3]

example : ![1, 2] ∈ LinearMap.range T3 := ⟨![1, 0, 0], by
  ext i
  fin_cases i <;> simp [T3]⟩
```

Định nghĩa là `noncomputable`, vì các số thực của Mathlib không tính toán được. Các chứng minh không cần tính toán: `simp` tính mỗi tọa độ bằng cách viết lại.

## Ánh xạ đơn ánh

Định lý cuối của phần này là @prop:kernel-injective. Trong Lean, `{0}` là tập có một phần tử `0`.

::: theorem thm:fla-kernel-injective (Đơn ánh khi và chỉ khi hạt nhân bằng không, dạng hình thức) {lean="none: the theorem kernel_injective of this chapter, below"}
Với mỗi `T : V →ₗ[K] W`, `Function.Injective T ↔ kernel T = {0}`. Nó hình thức hóa @prop:kernel-injective.
:::

```lean
theorem kernel_injective (T : V →ₗ[K] W) :
    Function.Injective T ↔ kernel T = {0} := by
  constructor
  · intro h
    ext v
    constructor
    · intro hv
      have hv' : T v = T 0 := by rw [map_zero]; exact hv
      exact h hv'
    · intro hv
      rw [Set.mem_singleton_iff] at hv
      rw [hv]
      exact map_zero T
  · intro h u v huv
    have hk : u - v ∈ kernel T := by
      show T (u - v) = 0
      rw [map_sub, huv, sub_self]
    rw [h, Set.mem_singleton_iff] at hk
    exact sub_eq_zero.mp hk

end F4
```

Chứng minh theo A1 từng dòng một. Nếu $T$ là đơn ánh và $T\mathbf{v} = \mathbf{0} = T\mathbf{0}$, thì $\mathbf{v} = \mathbf{0}$. Ngược lại, nếu $T\mathbf{u} = T\mathbf{v}$, thì $\mathbf{u} - \mathbf{v}$ nằm trong hạt nhân, nên nó là $\mathbf{0}$. Mathlib có cùng định lý dưới dạng `LinearMap.ker_eq_bot : LinearMap.ker f = ⊥ ↔ Function.Injective f`. Ở đó không gian con không là `⊥`, phần tử nhỏ nhất của dàn các không gian con.

::: check chk:fla-kernel-image
1. Vì sao `rangeSub T = LinearMap.range T` cần `ext`, trong khi `kerSub T = LinearMap.ker T` là `rfl`?
2. Trong `example` thứ hai, Lean cần vectơ nào của `ℝ³` để chứng tỏ `![1, 2]` thuộc ảnh? Hãy cho một vectơ khác cũng dùng được.
3. Trong `kernel_injective`, bổ đề nào của Mathlib biến `T (u - v)` thành `T u - T v`? Nó thay cho bổ đề nào của Mục 9.2?
:::
