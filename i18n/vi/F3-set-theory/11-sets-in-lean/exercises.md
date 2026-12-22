---
title: Bài tập
source: content/F3-set-theory/11-sets-in-lean/exercises.md
source_hash: "6caedf8c"
translator: agent
reviewed_by: ""
---

Mỗi bài tập là một đoạn Lean có `sorry` ở những chỗ cần điền. Các lời giải biên dịch được với Lean 4 và Mathlib, với `open Cardinal Ordinal` ở đầu.

::: exercise exr:stl-read {level=1 lean=true compute=true}
Hãy phát biểu mỗi phát biểu Lean bằng lời, và gọi tên định lý của tập sách này mà nó biểu diễn.

```lean
example (α : Type) (A B : Set α) : A ∩ B ⊆ A := Set.inter_subset_left
example : #(Set ℕ) = 2 ^ ℵ₀ := by rw [mk_set, mk_nat]
example : ∀ c : Cardinal, c < 2 ^ c := cantor
```
:::

::: lean exr:stl-read
:::

::: exercise exr:stl-names {level=1 lean=true compute=true}
Hãy tìm tên Mathlib của mỗi kết quả, và thay mỗi `sorry` bằng tên đó. Hãy dùng các mục Lean của Chương 3, 6 và 8, hoặc một lần tìm kiếm trong Mathlib như trong F1, Chương 12.

```lean
example (c : Cardinal) : c < 2 ^ c := sorry
example (α β : Type) (f : α → β) (g : β → α)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    ∃ h : α → β, Function.Bijective h := sorry
example (κ : Cardinal) (h : ℵ₀ ≤ κ) : κ * κ = κ := sorry
example : ¬ Small.{0} Ordinal.{0} := sorry
```
:::

::: lean exr:stl-names
:::

::: exercise exr:stl-set-ops {level=1 lean=true compute=true}
Hãy định nghĩa tập `threes` các bội của $3$ trong $\mathbb{N}$, bằng ký hiệu tập hợp. Sau đó chứng minh ba phát biểu, trong đó `evens'` là tập các số chẵn.

```lean
def threes : Set ℕ := sorry
def evens' : Set ℕ := {n | n % 2 = 0}
example : 6 ∈ evens' ∩ threes := sorry
example : 4 ∉ evens' ∩ threes := sorry
example : 3 ∈ evens' ∪ threes := sorry
```
:::

::: lean exr:stl-set-ops
:::

::: exercise exr:stl-card-bool {level=1 lean=true compute=true}
Hãy chứng minh rằng `Bool` có bản số $2$, và rằng `Fin 2` và `Bool` có cùng bản số. Với phát biểu thứ hai, hãy tìm một tương đương trong Mathlib.

```lean
example : #Bool = 2 := sorry
example : #(Fin 2) = #Bool := sorry
```
:::

::: lean exr:stl-card-bool
:::

::: exercise exr:stl-set-ext {level=2 lean=true compute=true}
Hãy chứng minh luật phân phối và một trong các luật De Morgan bằng `ext` và `simp`. Nếu `simp` để lại một mục tiêu thuần túy logic, `tauto` sẽ đóng nó.

```lean
example {α : Type} (A B C : Set α) : A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C) := by
  sorry
example {α : Type} (A B : Set α) : (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ := by
  sorry
```
:::

::: lean exr:stl-set-ext
:::

::: exercise exr:stl-set-diff {level=2 lean=true compute=true}
Hãy chứng minh hai sự kiện về hiệu của các tập: sự kiện thứ nhất bằng một hạng thức, sự kiện thứ hai bằng `ext`.

```lean
example {α : Type} (A B : Set α) : A \ B ⊆ A := sorry
example {α : Type} (A B : Set α) : (A \ B) ∩ B = ∅ := by
  sorry
```
:::

::: lean exr:stl-set-diff
:::

::: exercise exr:stl-card-fin {level=2 lean=true compute=true}
Hãy chứng minh rằng `Fin n` có $n$ phần tử, như một bản số, và tính bản số của `Fin 3 × Fin 4`.

```lean
example (n : ℕ) : #(Fin n) = n := sorry
example : #(Fin 3 × Fin 4) = 12 := sorry
```
:::

::: lean exr:stl-card-fin
:::

::: exercise exr:stl-aleph0 {level=2 lean=true compute=true}
Hãy chứng minh $\aleph_0 + \aleph_0 = \aleph_0$ và $\aleph_0 \cdot \aleph_0 = \aleph_0$ bằng Mathlib. Hãy đưa ra hai chứng minh cho đẳng thức thứ hai: một chứng minh dùng một bổ đề về $\aleph_0$, và một chứng minh dùng phần 1 của @thm:stl-milestone.

```lean
example : ℵ₀ + ℵ₀ = ℵ₀ := sorry
example : ℵ₀ * ℵ₀ = ℵ₀ := sorry
example : ℵ₀ * ℵ₀ = ℵ₀ := sorry
```
:::

::: lean exr:stl-aleph0
:::

::: exercise exr:stl-card-set-nat {level=2 lean=true compute=true}
Hãy chứng minh $\#\mathcal{P}(\mathbb{N}) = 2^{\aleph_0}$, và rằng $\mathbb{N}$ nhỏ hơn tập lũy thừa của nó.

```lean
example : #(Set ℕ) = 2 ^ ℵ₀ := sorry
example : #ℕ < #(Set ℕ) := sorry
```
:::

::: lean exr:stl-card-set-nat
:::

::: exercise exr:stl-continuum-omega-omega {level=3 lean=true compute=true}
Hãy chứng minh $2^{\aleph_0} \ne \aleph_{\omega + \omega}$. Trước hết tính độ đồng cuối của $\aleph_{\omega + \omega}$, rồi đi theo chứng minh của `continuum_ne_aleph_omega`. Bổ đề `Ordinal.cof_add` có thể giúp ích.

```lean
theorem cof_aleph_omega_add : (ℵ_ (ω + ω)).ord.cof = ℵ₀ := by
  sorry
example : (2 : Cardinal) ^ ℵ₀ ≠ ℵ_ (ω + ω) := by
  sorry
```
:::

::: lean exr:stl-continuum-omega-omega
:::

::: exercise exr:stl-omega-transitive {level=3 lean=true compute=true}
Hãy chứng minh rằng `ZFSet.omega` là tập bắc cầu. Mathlib định nghĩa nó là lớp của tiền tập hợp `PSet.omega`, có phần tử tại chỉ số `n` là `PSet.ofNat n`, với `PSet.ofNat (n + 1) = insert (PSet.ofNat n) (PSet.ofNat n)`. Trước hết hãy chứng minh bổ đề bằng quy nạp trên `n`.

```lean
theorem mem_ofNat_mem_omega (n : ℕ) (z : ZFSet) (hz : z ∈ ZFSet.mk (PSet.ofNat n)) :
    z ∈ ZFSet.omega := by
  sorry
example : ZFSet.omega.IsTransitive := by
  sorry
```
:::

::: lean exr:stl-omega-transitive
:::

::: exercise exr:stl-not-small {level=3 lean=true compute=true}
Hãy chứng minh rằng `Ordinal.{0}` không nhỏ, và sau đó rằng không kiểu nào của `Type 0` tương đương với nó. Hãy giải thích vì sao phát biểu thứ hai là nghịch lý Burali-Forti của Chương 3.

```lean
example : ¬ Small.{0} Ordinal.{0} := sorry
example : ¬ ∃ α : Type, Nonempty (Ordinal.{0} ≃ α) := by
  sorry
```
:::

::: lean exr:stl-not-small
:::

::: exercise exr:stl-pset-equal {level=3 lean=true compute=true}
Tiền tập hợp `PSet.mk Bool (fun _ => ∅)` có hai con. Hãy chứng minh rằng nó cho `ZFSet` $\{\emptyset\}$, bằng tiên đề ngoại diên.

```lean
example : ZFSet.mk (PSet.mk Bool (fun _ => ∅)) = {∅} := by
  sorry
```
:::

::: lean exr:stl-pset-equal
:::

::: exercise exr:stl-axioms {level=4 source=mathlib2020 lean=true compute=true}
Hãy đọc phần trình bày về Lean và logic của nó trong bài báo về Mathlib. Sau đó chạy `#print axioms` trên định lý bên dưới, và trên hai định lý tùy bạn chọn từ các mục Lean của tập sách này. Định lý nào trong số đó dùng `Classical.choice`? Với một định lý có dùng, hãy tìm chỗ chứng minh dùng nó.

```lean
theorem pow_example : (2 : Cardinal) ^ ℵ₀ ≠ ℵ₀ := (cantor ℵ₀).ne'
#print axioms pow_example
```
:::

::: lean exr:stl-axioms
:::

::: exercise exr:stl-ch-formal {level=4 source=han2020 lean=true compute=true}
Giả thuyết continuum cho `Cardinal.{0}` là một phát biểu của Lean. Hãy viết nó thành một định nghĩa, và kiểm tra dòng thứ hai. Sau đó đọc bài báo của Han và van Doorn về chứng minh hình thức của họ cho tính độc lập của giả thuyết continuum. Hãy giải thích vì sao kết quả đó nói về ZFC như một lý thuyết trong logic bậc nhất, chứ không nói về phát biểu `CH` bên dưới.

```lean
def CH : Prop := (2 : Cardinal.{0}) ^ ℵ₀ = ℵ_ 1
example : CH ↔ (2 : Cardinal.{0}) ^ ℵ₀ = ℵ_ 1 := Iff.rfl
```
:::

::: lean exr:stl-ch-formal
:::
