---
title: Tập hợp như vị từ
source: content/F4-formal-mathematics/08-sets-functions-quotients/01-sfq-sets.md
source_hash: "f20072aa"
translator: agent
reviewed_by: ""
---

F1, Chương 4 coi một tập hợp là một bộ sưu tập các đối tượng, với quan hệ thuộc là khái niệm cơ bản. Lean không có một khái niệm tập hợp riêng. Một tập các số tự nhiên là một tính chất của các số tự nhiên: nó đúng với các phần tử và sai với các số còn lại. Mục này cho thấy Mathlib xây dựng tập hợp trên ý tưởng này ra sao, và các đẳng thức của F1 trở thành những chứng minh ngắn như thế nào.

## Một tập hợp là một vị từ trên một kiểu

Ở phiên bản cố định của cuốn sách này, Mathlib định nghĩa `Set` là một cấu trúc có một trường:

```lean
#print Set
```

```text
structure Set.{u} (α : Type u) : Type u
number of parameters: 1
fields:
  Set.Mem : α → Prop
constructor:
  Set.ofPred.{u} {α : Type u} (Mem : α → Prop) : Set α
```

::: definition def:sfq-set-as-predicate (Tập hợp như vị từ) {lean="none: the structure Set of Mathlib, printed above"}
Với một kiểu `α`, một **tập hợp như vị từ** trên `α` là một hạng thức `s : Set α`. Nó giữ một vị từ `s.Mem : α → Prop`, và `x ∈ s` có nghĩa là `s.Mem x`. Hạng thức dựng tập `{x | p x}` là `Set.ofPred p`.
:::

Mỗi tập hợp sống trong một kiểu. Tập các số chẵn là một hạng thức của `Set ℕ`, và mọi phần tử của nó đều là số tự nhiên. Không có tập hợp nào chứa cả số 1 lẫn tập $\{1\}$, như trong F1, vì `1 : ℕ` và `{1} : Set ℕ` có kiểu khác nhau. F3 xây dựng toán học trên tập hợp theo cách kia, với quan hệ thuộc là khái niệm cơ bản duy nhất.

@fig:sfq-opening ở đầu chương này vẽ một tập hợp theo ba cách: như một vùng của kiểu, như một vị từ, và như một kiểu của riêng nó (Mục 8.5).

Các phiên bản cũ hơn của Mathlib, và nhiều tài liệu về Lean, định nghĩa `Set α` chính là kiểu hàm `α → Prop`. Khi đó một tập hợp có thể được áp dụng vào một phần tử, và `s x` giống như `x ∈ s`. Ở phiên bản cố định, `s x` là một lỗi:

```text
error: Function expected at
  s
but this term has type
  Set α

Note: Expected a function because this term is being applied to the argument
  x
```

Hãy viết `x ∈ s` thay cho `s x`. Ý tưởng là như nhau ở cả hai phiên bản: một tập hợp là một vị từ, và cho một tập hợp là cho tính chất của các phần tử của nó.

## Quan hệ thuộc và ký hiệu dựng tập

Việc thuộc `{x | p x}` theo định nghĩa là `p x`, nên một chứng minh của `p x` là một chứng minh của việc thuộc:

```lean
example : (4 : ℕ) ∈ {x : ℕ | Even x} := ⟨2, rfl⟩
example : (4 : ℕ) ∈ {x : ℕ | Even x} := by decide
example (p : ℕ → Prop) (x : ℕ) : (x ∈ {y | p y}) = p x := rfl
```

Chứng minh thứ nhất dùng định nghĩa của `Even 4` là `∃ r, 4 = r + r`. Bổ đề biến việc thuộc một tập dựng bằng ký hiệu dựng tập thành tính chất là `Set.mem_ofPred_eq`. Tên cũ của nó, `Set.mem_setOf_eq`, vẫn dùng được ở phiên bản cố định, kèm một cảnh báo rằng nó đã lỗi thời:

```text
warning: `Set.mem_setOf_eq` has been deprecated: Use `Set.mem_ofPred_eq` instead
```

Đây là tình huống của Mục 6.6: một công cụ hay một cuốn sách dùng một phiên bản Mathlib khác có thể đưa ra một tên khác với phiên bản cố định. Ở đây cảnh báo nêu tên bổ đề mới.

## Bao hàm, hợp, giao

Các phép toán của F1 được định nghĩa bằng logic của các phần tử của chúng. Mỗi dòng dưới đây được chứng minh bằng `Iff.rfl`, nên mỗi dòng đúng theo định nghĩa:

```lean
example (α : Type) (s t : Set α) (x : α) : x ∈ s ∪ t ↔ x ∈ s ∨ x ∈ t := Iff.rfl
example (α : Type) (s t : Set α) (x : α) : x ∈ s ∩ t ↔ x ∈ s ∧ x ∈ t := Iff.rfl
example (α : Type) (s : Set α) (x : α) : x ∈ sᶜ ↔ x ∉ s := Iff.rfl
example (α : Type) (s t : Set α) : s ⊆ t ↔ ∀ x, x ∈ s → x ∈ t := Iff.rfl
```

Phần bù `sᶜ` được lấy trong kiểu `α`. Trong F1, một phần bù cần một tập vũ trụ; ở đây kiểu chính là vũ trụ. Toàn bộ kiểu là `Set.univ : Set α`, và tập rỗng là `∅`.

Để chứng minh `s ⊆ t`, hãy lấy một phần tử và một chứng minh rằng nó thuộc `s`:

```lean
example (α : Type) (s t : Set α) : s ∩ t ⊆ s ∪ t := by
  intro x hx
  exact Or.inl hx.1
```

Chứng minh `hx : x ∈ s ∩ t` là một chứng minh của một phép hội, nên `hx.1 : x ∈ s`. Rồi `Or.inl` cho vế trái của phép tuyển `x ∈ s ∨ x ∈ t`.

## Tính ngoại diên và các đẳng thức của F1

Hai tập hợp bằng nhau khi chúng có cùng các phần tử. Trong Lean, đây là bổ đề `Set.ext`:

```lean
#check @Set.ext
```

```text
@Set.ext : ∀ {α : Type u_1} {a b : Set α}, (∀ (x : α), x ∈ a ↔ x ∈ b) → a = b
```

Tactic `ext x` áp dụng nó và đưa vào `x`. Khi đó mục tiêu là một phép tương đương về một phần tử, và logic của Chương 3 chứng minh nó. Đây là luật phân phối @prop:distributive-sets của F1, trước hết được chứng minh bằng tay:

```lean
example (α : Type) (s t u : Set α) : s ∩ (t ∪ u) = (s ∩ t) ∪ (s ∩ u) := by
  ext x
  constructor
  · rintro ⟨hs, ht | hu⟩
    · exact Or.inl ⟨hs, ht⟩
    · exact Or.inr ⟨hs, hu⟩
  · rintro (⟨hs, ht⟩ | ⟨hs, hu⟩)
    · exact ⟨hs, Or.inl ht⟩
    · exact ⟨hs, Or.inr hu⟩
```

Các mẫu của `rintro` tách các chứng minh ra: `⟨hs, ht | hu⟩` tách một phép hội rồi tách một phép tuyển thành hai trường hợp. Chứng minh đi theo chứng minh của F1 từng dòng một. Khi phần logic là việc thường lệ, các tactic của Chương 7 làm nó:

```lean
example (α : Type) (s t u : Set α) : s ∩ (t ∪ u) = (s ∩ t) ∪ (s ∩ u) := by
  ext x
  simp only [Set.mem_inter_iff, Set.mem_union]
  tauto

example (α : Type) (s t : Set α) : (s ∪ t)ᶜ = sᶜ ∩ tᶜ := by
  ext x
  simp
```

Lệnh `simp only` thứ nhất biến các quan hệ thuộc thành `∧` và `∨`, và `tauto` chứng minh phát biểu của logic mệnh đề còn lại. Luật De Morgan chỉ cần `simp`. Mathlib có mỗi luật này dưới dạng một bổ đề, chẳng hạn `Set.inter_union_distrib_left` và `Set.compl_union`, và Chương 6 cho thấy cách tìm chúng.

Vì sao `Set.ext` đúng? Một tập hợp là một cấu trúc có một trường, nên hai tập hợp bằng nhau khi các vị từ của chúng bằng nhau. Hai vị từ bằng nhau khi chúng bằng nhau tại mỗi `x`, và hai phát biểu tại `x` bằng nhau khi chúng tương đương. Hai bước này là tính ngoại diên của hàm và của mệnh đề, chủ đề của Mục 8.7. Lean cho biết `Set.ext` dùng hai tiên đề:

```lean
#print axioms Set.ext
```

```text
'Set.ext' depends on axioms: [propext, Quot.sound]
```

::: check chk:sfq-sets
1. Kiểu của `{x : ℕ | x < 5}` là gì, và theo định nghĩa phát biểu `3 ∈ {x : ℕ | x < 5}` là gì?
2. Vì sao trong Lean không có tập hợp nào chứa cả `1` lẫn `{1}`?
3. Sau `ext x` trên một mục tiêu `s = t` với `s t : Set α`, mục tiêu mới là gì?
:::
