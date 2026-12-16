---
title: Bản số trong Lean
source: content/F3-set-theory/06-cardinals/08-crd-lean.md
source_hash: "c20bc722"
translator: agent
reviewed_by: ""
---

Mục này cho thấy Mathlib phát biểu các sự kiện của chương này như thế nào. Như trước, bạn có thể đọc nó mà không chạy Lean, và văn bản giải thích từng dòng. Mọi đoạn mã đã được kiểm tra bằng Lean 4 và Mathlib.

Mathlib không xây dựng bản số như các số thứ tự đầu. Kiểu `Cardinal` của nó là kiểu của mọi kiểu sai khác một quan hệ cùng lực lượng, và `#α` là lớp của kiểu `α`. Sau đó Mathlib chứng minh rằng mỗi bản số là lực lượng của một số thứ tự đầu, bằng `Cardinal.ord`. Vậy nó đi từ các lớp tới các số thứ tự, ngược với thứ tự của ta. Nó viết `ℵ_ o` và `ℶ_ o` cho $\aleph_o$ và $\beth_o$, `ℵ₀` cho $\aleph_0$, `ω_ o` cho số thứ tự đầu $\omega_o$, và `𝔠` cho $\mathfrak{c}$. Mỗi đoạn mã mở không gian tên `Cardinal`, để các tên ngắn dùng được.

## Lực lượng và phép so sánh

```lean
open Cardinal in
example (α β : Type) (f : α → β) (hf : Function.Injective f) : #α ≤ #β :=
  mk_le_of_injective hf

example (α β : Type) (f : α → β) (g : β → α)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    ∃ h : α → β, Function.Bijective h :=
  Function.Embedding.schroeder_bernstein hf hg

open Cardinal in
example (a : Cardinal) : a < 2 ^ a := cantor a
```

Ví dụ thứ nhất là một nửa của phần 2 của @prop:crd-compare: một đơn ánh cho $|A| \le |B|$. Ví dụ thứ hai là định lý Schröder-Bernstein, @thm:schroeder-bernstein, với hai đơn ánh theo hai chiều ngược nhau và một song ánh là kết quả. Ví dụ thứ ba là định lý Cantor ở dạng $\kappa < 2^\kappa$ của @sec:crd-exponentiation. Trong Lean, thứ tự trên `Cardinal` là toàn phần, vì Mathlib giả định tiên đề chọn ở mọi nơi.

## Hartogs và các aleph

```lean
open Cardinal in
example (α : Type) : ∃ o : Ordinal.{0}, ¬ (o.card ≤ #α) :=
  ⟨(Order.succ #α).ord, by rw [card_ord]; exact not_le.mpr (Order.lt_succ #α)⟩

open Cardinal in
example : ℵ_ 0 = ℵ₀ := aleph_zero

open Cardinal in
example (o₁ o₂ : Ordinal) : ℵ_ o₁ < ℵ_ o₂ ↔ o₁ < o₂ := aleph_lt_aleph

open Cardinal in
example (o : Ordinal) : ℵ_ (o + 1) = Order.succ (ℵ_ o) := (succ_aleph o).symm

open Cardinal Ordinal in
example (o : Ordinal) : (ℵ_ o).ord = ω_ o := ord_aleph o
```

Ví dụ thứ nhất là một số thứ tự không đơn ánh vào `α`, như trong @thm:crd-hartogs. Số hạng `Order.succ #α` là bản số kế tiếp $|A|^+$, và `.ord` là số thứ tự đầu của nó. Bổ đề `card_ord` biến lực lượng của số thứ tự đó trở lại thành $|A|^+$, và `Order.lt_succ` nói rằng $|A| < |A|^+$. Chứng minh dùng bản số kế tiếp của Mathlib, mà Mathlib xây dựng bằng tiên đề chọn. Chứng minh của ta cho @thm:crd-hartogs không dùng tiên đề chọn. Ba ví dụ tiếp theo là @def:crd-aleph và phần 1 của @prop:crd-alephs, cùng trường hợp kế tiếp. Ví dụ cuối nói rằng số thứ tự đầu của $\aleph_o$ là $\omega_o$, như trong định nghĩa của ta.

## Tổng và tích

```lean
open Cardinal in
example (α β : Type) : #(α ⊕ β) = #α + #β := by simp

open Cardinal in
example (α β : Type) : #(α × β) = #α * #β := by simp

open Cardinal in
example (c : Cardinal) (h : ℵ₀ ≤ c) : c * c = c := mul_eq_self h

open Cardinal in
example (a b : Cardinal) (ha : ℵ₀ ≤ a) (hb : b ≤ a) : a + b = a := by
  rw [add_eq_max ha, max_eq_left hb]

open Cardinal in
example (a b : Cardinal) (ha : ℵ₀ ≤ a) (hb : ℵ₀ ≤ b) : a * b = max a b := mul_eq_max ha hb
```

Kiểu `α ⊕ β` chứa một bản sao của `α` và một bản sao của `β`, nên ví dụ thứ nhất là @def:crd-sum. Ví dụ thứ hai là @def:crd-product. Chiến thuật `simp` tìm các bổ đề Mathlib `mk_sum` và `mk_prod`. Ví dụ thứ ba, `mul_eq_self`, là @thm:crd-hessenberg. Hai ví dụ cuối là @prop:crd-max. Bổ đề `add_eq_max` cho $a + b = \max(a, b)$, và `max_eq_left` biến $\max(a, b)$ thành $a$ khi $b \le a$.

## Lũy thừa và continuum

```lean
open Cardinal in
example (α β : Type) : #α ^ #β = #(β → α) := power_def α β

open Cardinal in
example (α : Type) : #(Set α) = 2 ^ #α := mk_set

open Cardinal in
example (a b c : Cardinal) : a ^ (b + c) = a ^ b * a ^ c := power_add a b c

open Cardinal in
example (a b c : Cardinal) : a ^ (b * c) = (a ^ b) ^ c := power_mul

open Cardinal in
example : #ℝ = 𝔠 := mk_real

open Cardinal in
example : ℵ₀ ^ ℵ₀ = 𝔠 := by
  rw [power_self_eq le_rfl]; rfl
```

Ví dụ thứ nhất là @def:crd-power, với các hàm từ `β` vào `α`. Ví dụ thứ hai là $|\mathcal{P}(A)| = 2^{|A|}$, vì `Set α` là kiểu các tập con của `α`. Hai ví dụ tiếp theo là các phần 1 và 2 của @prop:crd-power-laws. Hai ví dụ cuối là @prop:crd-continuum. Bổ đề `power_self_eq` nói rằng $\kappa^\kappa = 2^\kappa$ với $\kappa$ vô hạn. Mục tiêu trở thành $2^{\aleph_0} = \mathfrak{c}$, đúng theo định nghĩa của `𝔠`, nên `rfl` đóng nó lại.

## Hợp và các số beth

```lean
open Cardinal in
example {α ι : Type} (f : ι → Set α) : #(⋃ i, f i) ≤ #ι * ⨆ i, #(f i) := mk_iUnion_le f

open Cardinal in
example : ℶ_ 0 = ℵ₀ := beth_zero

open Cardinal in
example (o : Ordinal) : ℶ_ (o + 1) = 2 ^ ℶ_ o := beth_add_one o

open Cardinal in
example : ℶ_ 1 = 𝔠 := by
  rw [← zero_add (1 : Ordinal), beth_add_one, beth_zero, two_power_aleph0]
```

Ví dụ thứ nhất là @thm:crd-union-bound, với `⨆ i, #(f i)` cho cận trên nhỏ nhất của các lực lượng. Hai ví dụ tiếp theo là các trường hợp 1 và 2 của @def:crd-beth. Trong ví dụ cuối, `rw` viết $1$ thành $0 + 1$, áp dụng hai trường hợp, và kết thúc bằng `two_power_aleph0`, nói rằng $2^{\aleph_0} = \mathfrak{c}$. Mathlib không có bổ đề nào cho $|C(\mathbb{R})| = \mathfrak{c}$, @prop:crd-continuous-functions, và ta không đưa ra đoạn mã nào cho nó.
