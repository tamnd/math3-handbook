---
title: Tiên đề chọn trong Lean
source: content/F3-set-theory/11-sets-in-lean/04-stl-choice.md
source_hash: "9672b7dd"
translator: agent
reviewed_by: ""
---

Trong ZFC, tiên đề chọn là một tiên đề giữa các tiên đề khác (@def:zfc-choice). Trong Lean, nó là một trong ba tiên đề mà Mathlib thêm vào lý thuyết kiểu, và phần lớn Mathlib dùng nó.

## Tiên đề

Tiên đề `Classical.choice` nhận một chứng minh rằng một kiểu không rỗng và trả về một phần tử của kiểu đó.

```lean
noncomputable example (α : Sort _) (h : Nonempty α) : α := Classical.choice h
example (p : Prop) : p ∨ ¬ p := Classical.em p

noncomputable def pick (s : Set ℕ) (h : s.Nonempty) : ℕ := h.some
example (s : Set ℕ) (h : s.Nonempty) : pick s h ∈ s := h.some_mem
```

Một chứng minh của `Nonempty α` nói rằng `α` có một phần tử, nhưng nó không chỉ tên phần tử nào. Tiên đề vẫn chỉ tên một phần tử, và đây là nội dung của tiên đề chọn. Ví dụ thứ hai là luật bài trung. Thư viện lõi của Lean chứng minh nó từ tiên đề chọn, bằng lập luận của Diaconescu, nên logic cổ điển trong Lean đến từ tiên đề chọn.

Một định nghĩa dùng tiên đề chọn không thể được tính toán, và Lean yêu cầu bạn đánh dấu nó là `noncomputable`, như với ví dụ đầu và với `pick`. Hàm `pick` trả về một phần tử nào đó của một tập số tự nhiên khác rỗng, và ví dụ cuối nói rằng giá trị đó thuộc tập. Lean không thể tính giá trị của `pick`, nhưng nó có thể chứng minh các sự kiện về nó.

## Ba tiên đề

Lệnh `#print axioms` liệt kê các tiên đề mà một định lý dùng, qua mọi bổ đề mà chứng minh của nó gọi tới.

```lean
theorem two_ne_three : (2 : ℕ) ≠ 3 := by decide
#print axioms two_ne_three

theorem em_example (p : Prop) : p ∨ ¬ p := Classical.em p
#print axioms em_example
```

Với `two_ne_three`, Lean trả lời rằng định lý không phụ thuộc tiên đề nào: `decide` tính ra câu trả lời. Với `em_example`, nó liệt kê `propext`, `Classical.choice` và `Quot.sound`. Đây là ba tiên đề của Mathlib. Tiên đề thứ nhất nói rằng các phát biểu tương đương thì bằng nhau. Tiên đề thứ ba nói rằng các phần tử có quan hệ với nhau có cùng lớp trong một thương, và từ nó Lean chứng minh rằng các hàm có giá trị bằng nhau thì bằng nhau. Các thương của Mục 11.2, 11.3 và 11.5 dựa trên nó.

## Bổ đề Zorn

```lean
example {α : Type} (S : Set (Set α))
    (h : ∀ c ⊆ S, IsChain (· ⊆ ·) c → ∃ ub ∈ S, ∀ s ∈ c, s ⊆ ub) :
    ∃ m, Maximal (· ∈ S) m :=
  zorn_subset S h
#print axioms Function.Embedding.total
```

Ví dụ đầu là bổ đề Zorn cho các họ tập (@thm:cho-zorn). Chương 7 đã chứng minh rằng tiên đề chọn, bổ đề Zorn và định lý sắp thứ tự tốt là tương đương trên ZF (@thm:cho-equivalence). Mathlib giả thiết tiên đề chọn, nên nó chứng minh hai điều kia và không phát biểu sự tương đương. Dòng cuối cho thấy tính so sánh được của các kiểu, từ Mục 11.2, dùng cả ba tiên đề.

::: check chk:stl-choice
1. Vì sao định nghĩa của `pick` phải được đánh dấu `noncomputable`?
2. Kể tên ba tiên đề mà `#print axioms` cho thấy với phần lớn các định lý của Mathlib.
3. Một chứng minh bằng `decide` của một phát biểu về số tự nhiên có dùng tiên đề chọn không?
:::
