---
title: Ảnh và nghịch ảnh
source: content/F4-formal-mathematics/08-sets-functions-quotients/02-sfq-images.md
source_hash: "cfc3e1f0"
translator: agent
reviewed_by: ""
---

F1, Mục 5.2 đã định nghĩa ảnh $f(S)$ và nghịch ảnh $f^{-1}(T)$ của các tập hợp qua một hàm, và chứng minh các luật của chúng. Mục này đưa ra các dạng trong Lean, chứng minh lại các luật, và cho thấy một mẫu chứng minh mà phần lớn các luật cần đến.

## Hai định nghĩa

Với `f : α → β`, `s : Set α` và `t : Set β`, Mathlib viết `f '' s` cho ảnh và `f ⁻¹' t` cho nghịch ảnh. Các dấu `''` và `⁻¹'` phân biệt chúng với giá trị `f x` và với một hàm ngược. Đây là các định nghĩa ở phiên bản cố định:

```lean
#print Set.image
#print Set.preimage
```

```text
def Set.image.{u, v} : {α : Type u} → {β : Type v} → (α → β) → Set α → Set β :=
fun {α} {β} f s => {x | ∃ a ∈ s, f a = x}
@[implicit_reducible] def Set.preimage.{u, v} : {α : Type u} → {β : Type v} → (α → β) → Set β → Set α :=
fun {α} {β} f s => {x | f x ∈ s}
```

Chúng là @def:fun-image và @def:preimage của F1. Ảnh của `s` là tập các `x` sao cho có một `a ∈ s` với `f a = x`. Nghịch ảnh của `t` là tập các `x` với `f x ∈ t`. @fig:sfq-image-preimage cho thấy cả hai với một ánh xạ giữa hai tập nhỏ.

::: figure fig:sfq-image-preimage {fig=f4-sfq-image-preimage width=1.0}
Ảnh và nghịch ảnh qua cùng một ánh xạ `f`. Bên trái: tập `s = {1, 3}` và ảnh của nó `f '' s = {a, b}`. Bên phải: tập `t = {a, d}` và nghịch ảnh của nó `f ⁻¹' t = {1, 2}`. Không phần tử nào được ánh xạ tới `d`, nên ảnh của nghịch ảnh là `{a}`, nhỏ hơn `t`.
:::

Tập giá trị của `f` là `Set.range f`, tập mọi giá trị của nó. Nó là ảnh của toàn bộ kiểu: `Set.image_univ` nói rằng `f '' Set.univ = Set.range f`.

## Một mẫu chứng minh

Để chứng minh `y ∈ f '' s`, hãy đưa ra một phần tử của `s` và phương trình. Để dùng `hy : y ∈ f '' s`, hãy tách nó thành một `x`, một chứng minh `hx : x ∈ s`, và một chứng minh của `f x = y`. Mẫu `rfl` trong `rintro` làm nhiều hơn thế: nó thay `y` bằng `f x` ở mọi nơi. Đây là phép bao hàm thứ nhất của @prop:fun-image-preimage của F1:

```lean
example (α β : Type) (f : α → β) (t : Set β) : f '' (f ⁻¹' t) ⊆ t := by
  rintro y ⟨x, hx, rfl⟩
  exact hx
```

Sau `rintro`, mục tiêu là `f x ∈ t`, và `hx : x ∈ f ⁻¹' t` là cùng phát biểu đó theo định nghĩa của nghịch ảnh. Phép bao hàm thứ hai dựng việc thuộc một ảnh:

```lean
example (α β : Type) (f : α → β) (s : Set α) : s ⊆ f ⁻¹' (f '' s) := by
  intro x hx
  exact ⟨x, hx, rfl⟩
```

Mục tiêu `x ∈ f ⁻¹' (f '' s)` có nghĩa là `f x ∈ f '' s`, và bộ ba `⟨x, hx, rfl⟩` cho phần tử `x`, chứng minh rằng nó thuộc `s`, và chứng minh của `f x = f x`.

## Các luật

::: theorem thm:sfq-image-preimage (Các luật của ảnh và nghịch ảnh)
Cho `f : α → β`, cho `s s₁ s₂ : Set α`, và cho `t t₁ t₂ : Set β`. Khi đó:

1. `f '' (f ⁻¹' t) ⊆ t` và `s ⊆ f ⁻¹' (f '' s)`;
2. `f ⁻¹' (t₁ ∪ t₂) = f ⁻¹' t₁ ∪ f ⁻¹' t₂` và `f ⁻¹' (t₁ ∩ t₂) = f ⁻¹' t₁ ∩ f ⁻¹' t₂`;
3. `f ⁻¹' tᶜ = (f ⁻¹' t)ᶜ`;
4. `f '' (s₁ ∪ s₂) = f '' s₁ ∪ f '' s₂`;
5. `f '' (s₁ ∩ s₂) ⊆ f '' s₁ ∩ f '' s₂`.
:::

::: proof
Phần 1 đã được chứng minh ở trên. Phần 2 và 3 đúng theo định nghĩa, như F1 giải thích: việc thuộc một nghịch ảnh là việc `f x` thuộc tập kia, nên mỗi `∨`, `∧` và `¬` đi qua được. Lean chấp nhận `rfl` làm chứng minh:

```lean
example (α β : Type) (f : α → β) (t₁ t₂ : Set β) :
    f ⁻¹' (t₁ ∩ t₂) = f ⁻¹' t₁ ∩ f ⁻¹' t₂ := rfl
example (α β : Type) (f : α → β) (t₁ t₂ : Set β) :
    f ⁻¹' (t₁ ∪ t₂) = f ⁻¹' t₁ ∪ f ⁻¹' t₂ := rfl
```

Phần 4 cần mẫu chứng minh theo cả hai chiều:

```lean
example (α β : Type) (f : α → β) (s₁ s₂ : Set α) :
    f '' (s₁ ∪ s₂) = f '' s₁ ∪ f '' s₂ := by
  ext y
  constructor
  · rintro ⟨x, hx | hx, rfl⟩
    · exact Or.inl ⟨x, hx, rfl⟩
    · exact Or.inr ⟨x, hx, rfl⟩
  · rintro (⟨x, hx, rfl⟩ | ⟨x, hx, rfl⟩)
    · exact ⟨x, Or.inl hx, rfl⟩
    · exact ⟨x, Or.inr hx, rfl⟩
```

Phần 5 là @exr:sfq-image-laws. ∎
:::

::: lean thm:sfq-image-preimage
:::

Trong Mathlib, các phần là `Set.image_preimage_subset`, `Set.subset_preimage_image`, `Set.preimage_union`, `Set.preimage_inter`, `Set.preimage_compl`, `Set.image_union` và `Set.image_inter_subset`. Các tên theo các quy ước của Mục 5.5: tên đọc vế trái của phát biểu, và `subset` đánh dấu một phép bao hàm.

Phần 5 là một phép bao hàm chứ không phải một phương trình. Ánh xạ hằng cho thấy điều đó: các tập `{0}` và `{1}` có giao rỗng, nhưng mỗi tập có ảnh `{0}`.

```lean
example : ∃ (s₁ s₂ : Set ℕ),
    (fun _ : ℕ => 0) '' (s₁ ∩ s₂) ≠ (fun _ : ℕ => 0) '' s₁ ∩ (fun _ : ℕ => 0) '' s₂ := by
  refine ⟨{0}, {1}, ?_⟩
  intro h
  have : (0 : ℕ) ∈ (fun _ : ℕ => 0) '' ({0} ∩ {1}) := by
    rw [h]
    exact ⟨⟨0, rfl, rfl⟩, ⟨1, rfl, rfl⟩⟩
  obtain ⟨x, ⟨h0, h1⟩, -⟩ := this
  simp at h0 h1
  omega
```

Chứng minh giả sử có phương trình `h`, chỉ ra rằng khi đó `0` thuộc vế trái, và tách việc thuộc đó ra. Nó cho một `x` với `x = 0` và `x = 1`, và `omega` tìm ra mâu thuẫn.

## Ảnh của các tập cụ thể

Với một ánh xạ cụ thể và một tập cụ thể, ảnh là một phép tính. Ảnh của khoảng $[0, 1]$ qua $x \mapsto 2x$ là $[0, 2]$:

```lean
example : (fun x : ℝ => 2 * x) '' Set.Icc 0 1 = Set.Icc 0 2 := by
  ext y
  simp only [Set.mem_image, Set.mem_Icc]
  constructor
  · rintro ⟨x, ⟨h0, h1⟩, rfl⟩
    constructor <;> linarith
  · rintro ⟨h0, h1⟩
    exact ⟨y / 2, ⟨by linarith, by linarith⟩, by ring⟩
```

Chiều thứ nhất kiểm tra rằng các giá trị nằm trong $[0, 2]$. Chiều thứ hai là phần việc thực sự: với mỗi `y`, nó nêu tên phần tử `y / 2` được ánh xạ tới nó. Đây cũng là phần việc của một chứng minh tính toàn ánh lên $[0, 2]$, và @exr:sfq-interval-images yêu cầu làm thêm việc đó.

::: check chk:sfq-images
1. `rintro y ⟨x, hx, rfl⟩` làm gì với một mục tiêu `f '' s ⊆ t`?
2. Vì sao `f ⁻¹' (t₁ ∩ t₂) = f ⁻¹' t₁ ∩ f ⁻¹' t₂` được chứng minh bằng `rfl`, còn `f '' (s₁ ∪ s₂) = f '' s₁ ∪ f '' s₂` thì không?
3. Hãy đưa ra một ánh xạ và hai tập mà với chúng `f '' (s₁ ∩ s₂)` nhỏ hơn `f '' s₁ ∩ f '' s₂`.
:::
