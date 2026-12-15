---
title: Lượng từ trong Lean
source: content/F2-logic/06-first-order-deduction/08-fnd-lean.md
source_hash: "f4a4f40b"
translator: agent
reviewed_by: ""
---

## Các quy tắc lượng từ dưới dạng tactic {#sec:fnd-lean-link link=F4}

Mục này nối chương với F4, và phần còn lại của cuốn sách không phụ thuộc vào nó. Trong Lean một mệnh đề $\forall x \, P(x)$ về một kiểu `α` là [[dependent-function-type|kiểu hàm phụ thuộc]] `∀ x : α, P x` (@def:typ-dependent-function-type): một chứng minh là một hàm nhận một phần tử `x` và trả về một chứng minh của `P x`. Một chứng minh của `∃ x, P x` là một cặp gồm một phần tử và một chứng minh cho nó. Các quy tắc của chương này trở thành các cách dựng những hạng thức như vậy, như các quy tắc của Chương 3 đã làm trong mục Lean của chương đó. Bảng sau cho hạng thức (@def:tac-term-proof) và tactic (@def:tac-tactic-proof) cho mỗi quy tắc.

| Quy tắc | Hạng thức Lean | Tactic Lean |
| --- | --- | --- |
| ${\forall}\mathrm{I}$ | `fun x => ...` | `intro x` |
| ${\forall}\mathrm{E}$ | `h t` với `h : ∀ x, P x` | `exact h t`, `specialize h t` |
| ${\exists}\mathrm{I}$ | `⟨t, hp⟩` với `hp : P t` | `exact ⟨t, hp⟩`, `use t` (Mathlib) |
| ${\exists}\mathrm{E}$ | `Exists.elim h fun x hx => ...` | `obtain ⟨x, hx⟩ := h` |
| ${=}\mathrm{I}$ | `rfl` | `rfl` |
| ${=}\mathrm{E}$ | `h ▸ hp` với `h : t = u` | `rw [h]` |

Sau đây là phép suy dẫn của @fig:fnd-opening và phép suy dẫn của @prop:fnd-exchange, cái thứ nhất dưới dạng một hạng thức và cái thứ hai dưới dạng một chứng minh bằng tactic:

```lean
theorem forall_and_left' (α : Type) (P Q : α → Prop) : (∀ x, P x ∧ Q x) → ∀ x, P x :=
  fun h1 x => (h1 x).left

theorem exchange (α : Type) (R : α → α → Prop) : (∃ x, ∀ y, R x y) → ∀ y, ∃ x, R x y := by
  intro h y
  obtain ⟨x, hx⟩ := h
  exact ⟨x, hx y⟩
```

Trong hạng thức thứ nhất, `fun h1` là ${\to}\mathrm{I}$ với nhãn 1, `fun x` là ${\forall}\mathrm{I}$, `h1 x` là ${\forall}\mathrm{E}$ với hạng thức $x$, và `.left` là ${\wedge}\mathrm{E}$. Trong chứng minh thứ hai, `intro h y` cho ${\to}\mathrm{I}$ và ${\forall}\mathrm{I}$, `obtain` là ${\exists}\mathrm{E}$, `hx y` là ${\forall}\mathrm{E}$, và cặp là ${\exists}\mathrm{I}$. Lệnh `#print axioms` báo rằng không chứng minh nào phụ thuộc vào một tiên đề.

## Vì sao Lean không có phép thử biến riêng

Lean kiểm tra các chứng minh này mà không có một phép thử riêng cho điều kiện biến riêng, vì điều kiện luôn đúng do cách các hạng thức được dựng. Mỗi hạng thức được tạo trong một ngữ cảnh, một danh sách các biến và các giả thiết trong phạm vi. Hạng thức `fun x => b` thêm một biến mới `x` vào ngữ cảnh của `b`. Các giả thiết đã có trong ngữ cảnh từ trước được tạo ra trước khi `x` tồn tại, nên chúng không thể nhắc tới nó: một giả thiết mở không thể có $x$ tự do. Nếu ngữ cảnh đã có một biến tên `x`, biến mới là một biến khác có cùng tên, và Lean hiển thị biến cũ là `x✝`.

Với ${\exists}\mathrm{E}$, kiểu của `Exists.elim` là `(∃ x, p x) → (∀ a, p a → b) → b`. Mục tiêu `b` được cố định trước khi nhân chứng `a` tồn tại, nên `b` không thể nhắc tới nó, đó chính là điều kiện $x$ không tự do trong $\psi$. Một chứng minh bằng tactic cố để nhân chứng thoát ra ngoài sẽ thất bại, vì `obtain` chỉ đưa nhân chứng vào cho phần còn lại của mục tiêu hiện tại.

## Người uống rượu trong Lean

Công thức người uống rượu của @prop:fnd-drinker cần hai điều mà hệ tính toán đã có sẵn. Một kiểu Lean có thể rỗng, và với kiểu rỗng công thức này sai, nên mệnh đề giả sử `[Nonempty α]`. Chứng minh là cổ điển, và `Classical.not_forall` là phần 1 của @prop:fnd-quantifier-negation cho logic riêng của Lean:

```lean
theorem drinker (α : Type) [Nonempty α] (D : α → Prop) : ∃ x, D x → ∀ y, D y := by
  by_cases h : ∀ y, D y
  · obtain ⟨a⟩ := ‹Nonempty α›
    exact ⟨a, fun _ => h⟩
  · obtain ⟨y, hy⟩ := Classical.not_forall.mp h
    exact ⟨y, fun hd => absurd hd hy⟩
```

Hai trường hợp của `by_cases` là hai cây của @fig:fnd-drinker, và `#print axioms drinker` liệt kê `Classical.choice`. Đây là các định lý về các mệnh đề của Lean, không phải về các công thức của chương này, như trong mục Lean của Chương 3. Một chứng minh trong Lean rằng một công thức suy dẫn được trong hệ tính toán của ta cần hệ tính toán đó dưới dạng một định nghĩa quy nạp trên các công thức, điều mà F4 không cung cấp.
