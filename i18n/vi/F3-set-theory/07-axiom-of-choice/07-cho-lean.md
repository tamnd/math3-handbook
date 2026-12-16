---
title: Tiên đề chọn trong Lean
source: content/F3-set-theory/07-axiom-of-choice/07-cho-lean.md
source_hash: "cab4e448"
translator: agent
reviewed_by: ""
---

Lean là một nền tảng khác với ZF, và tiên đề chọn đi vào nó theo một cách khác. Logic của Lean có tiên đề `Classical.choice`, tiên đề này nhận một chứng minh rằng một kiểu khác rỗng và trả về một phần tử của kiểu đó. Mathlib dùng nó một cách tự do. Vậy trong Mathlib, mỗi mệnh đề của @thm:cho-equivalence là một định lý, và sự tương đương không có nội dung gì để phát biểu: Mathlib không chứng minh sự tương đương trên một lý thuyết không có tiên đề chọn. Mục này cho thấy Mathlib phát biểu các sự kiện của chương này như thế nào. Mọi đoạn mã đã được kiểm tra bằng Lean 4 và Mathlib.

## Hàm chọn và nghịch đảo phải

```lean
example (ι α : Type) (A : ι → Set α) (h : ∀ i, (A i).Nonempty) :
    ∃ f : ι → α, ∀ i, f i ∈ A i :=
  ⟨fun i => (h i).some, fun i => (h i).some_mem⟩

example (α β : Type) (f : α → β) (hf : Function.Surjective f) :
    ∃ g : β → α, ∀ b, f (g b) = b :=
  ⟨Function.surjInv hf, Function.rightInverse_surjInv hf⟩
```

Ví dụ thứ nhất là phần 1 của @prop:cho-forms cho một họ được đánh chỉ số bởi `ι`. Số hạng `(h i).some` là một phần tử của `A i`, được chọn bằng `Classical.choice`, và `(h i).some_mem` nói rằng nó nằm trong `A i`. Ví dụ thứ hai là phần 3: `Function.surjInv` là một nghịch đảo phải của một toàn ánh, được dựng từ cùng tiên đề đó.

## Bổ đề Zorn

```lean
example (α : Type) [PartialOrder α]
    (h : ∀ c : Set α, IsChain (· ≤ ·) c → BddAbove c) :
    ∃ m : α, IsMax m :=
  zorn_le h

example (α : Type) (S : Set (Set α))
    (h : ∀ c ⊆ S, IsChain (· ⊆ ·) c → ∃ ub ∈ S, ∀ s ∈ c, s ⊆ ub) :
    ∃ m, Maximal (· ∈ S) m :=
  zorn_subset S h
```

Ví dụ thứ nhất là @thm:cho-zorn. `IsChain (· ≤ ·) c` nói rằng $c$ là một xích, `BddAbove c` nói rằng nó có một cận trên, và `IsMax m` nói rằng $m$ là tối đại. Ví dụ thứ hai là dạng cho các họ tập mà Mục 7.4 và Mục 7.5 dùng. Nếu mỗi xích gồm các phần tử của $S$ có một cận trên trong $S$, thì $S$ có một phần tử tối đại.

## Thứ tự tốt và tính so sánh được

```lean
example (α : Type) : IsWellOrder α WellOrderingRel := inferInstance

example (α β : Type) : Nonempty (α ↪ β) ∨ Nonempty (β ↪ α) :=
  Function.Embedding.total α β
```

`WellOrderingRel` là một thứ tự tốt trên mỗi kiểu, nên ví dụ thứ nhất là @thm:cho-well-ordering. Ví dụ thứ hai là phần 4 của @thm:cho-equivalence: `α ↪ β` là kiểu các đơn ánh từ `α` vào `β`.

## Mở rộng tuyến tính và hợp đếm được

```lean
example (α : Type) (r : α → α → Prop) [IsPartialOrder α r] :
    ∃ s : α → α → Prop, IsLinearOrder α s ∧ r ≤ s :=
  extend_partialOrder r

example (α : Type) (A : ℕ → Set α) (h : ∀ n, (A n).Countable) :
    (⋃ n, A n).Countable :=
  Set.countable_iUnion h
```

Ví dụ thứ nhất là @thm:cho-szpilrajn: `extend_partialOrder` cho một thứ tự toàn phần `s` chứa `r`, trong đó `r ≤ s` nói rằng mỗi cặp của `r` là một cặp của `s`. Ví dụ thứ hai là @prop:cho-countable-union. Mathlib chứng minh nó bằng tiên đề chọn đầy đủ, nên nó không cho thấy tiên đề yếu hơn mà chứng minh cần.
