---
title: Thứ tự tốt và số thứ tự trong Lean
source: content/F3-set-theory/03-well-orders-ordinals/08-wo-lean.md
source_hash: "314193ec"
translator: agent
reviewed_by: ""
---

Mục này trình bày cách Lean và Mathlib phát biểu các kết quả chính của chương này. Như trong F1, bạn có thể đọc mục này mà không chạy Lean, và phần văn bản giải thích từng dòng. Mọi đoạn mã đã được kiểm tra bằng Lean 4 và Mathlib.

Mathlib làm việc với các kiểu ở chỗ chương này làm việc với các tập, và với một quan hệ `r : α → α → Prop` trên một kiểu `α` ở chỗ ta viết $<$ trên $W$. Các số thứ tự của Mathlib không phải là các tập của von Neumann: chúng là các thứ tự tốt sai khác một đẳng cấu, như trong @sec:wo-order-types. Các số thứ tự von Neumann cũng xuất hiện, bên trong mô hình ZFC của Mathlib, ở cuối mục.

## Thứ tự tốt

Lớp `IsWellOrder α r` nói rằng `r` là một thứ tự tuyến tính ngặt trên `α` và bị chặn dưới tốt. Một quan hệ là bị chặn dưới tốt khi mỗi tập khác rỗng có một phần tử mà không có gì nằm dưới nó. Với một thứ tự tuyến tính, đây là một phần tử nhỏ nhất, nên lớp này nói đúng điều mà @def:wo-well-order nói.

```lean
example : IsWellOrder ℕ (· < ·) := inferInstance

example : ¬ WellFounded ((· < ·) : ℤ → ℤ → Prop) := by
  intro h
  obtain ⟨m, -, hm⟩ := h.has_min Set.univ ⟨0, trivial⟩
  exact hm (m - 1) trivial (by omega)
```

Dòng đầu yêu cầu Lean tìm chứng minh rằng `<` sắp tốt $\mathbb{N}$, và `inferInstance` tìm thấy nó trong thư viện. Đây là nguyên lý sắp thứ tự tốt của F1. Đoạn mã thứ hai là phần 1 của @ex:wo-not-well, ở một dạng không có tập con: toàn bộ $\mathbb{Z}$ không có phần tử nhỏ nhất. Giả sử `h` nói rằng `<` bị chặn dưới tốt trên `ℤ`. Bổ đề `h.has_min` áp dụng cho tập mọi số nguyên, một tập khác rỗng vì nó chứa 0, cho một số nguyên `m` và một chứng minh `hm` rằng không phần tử nào của tập nằm dưới `m`. Nhưng `m - 1` thuộc tập và nằm dưới `m`, và tactic `omega` chứng minh `m - 1 < m`. Vậy `hm` cho một mâu thuẫn.

## So sánh các thứ tự tốt

Mathlib viết một phép nhúng đoạn đầu là `InitialSeg r s`, hay `r ≼i s`. Đó là một đơn ánh tăng từ `α` vào `β` mà ảnh là một đoạn đầu của `β`, có thể là toàn bộ `β`. Vậy `Nonempty (InitialSeg r s)` là quan hệ $A \preceq B$ của @sec:wo-comparison. Mathlib chứng minh @thm:wo-comparison thông qua thứ tự trên các số thứ tự, và đoạn mã dưới đây lấy lại định lý từ đó.

```lean
open Ordinal in
example {α β : Type} (r : α → α → Prop) (s : β → β → Prop)
    [IsWellOrder α r] [IsWellOrder β s] :
    Nonempty (InitialSeg r s) ∨ Nonempty (InitialSeg s r) := by
  rcases le_total (type r) (type s) with h | h
  · exact Or.inl (type_le_iff.mp h)
  · exact Or.inr (type_le_iff.mp h)

example {α β : Type} (r : α → α → Prop) (s : β → β → Prop)
    [IsWellOrder α r] [IsWellOrder β s] (f g : InitialSeg r s) : f = g :=
  Subsingleton.elim f g
```

Ở đây `type r` là số thứ tự của thứ tự tốt `r`, kiểu thứ tự của nó theo nghĩa của @def:wo-order-type. Các số thứ tự được sắp tuyến tính trong Mathlib, và `le_total` cho $\operatorname{type}(r) \le \operatorname{type}(s)$ hoặc chiều ngược lại. Bổ đề `type_le_iff` nói rằng $\operatorname{type}(r) \le \operatorname{type}(s)$ đúng khi và chỉ khi có một phép nhúng đoạn đầu từ `r` vào `s`. Lệnh `rcases` tách hai trường hợp, và `Or.inl` và `Or.inr` chọn vế.

Ví dụ thứ hai là phần duy nhất của định lý, phần chứa @prop:wo-iso-unique. Mathlib chứng minh rằng kiểu các phép nhúng đoạn đầu từ `r` vào `s` có nhiều nhất một phần tử. Tên của một kiểu như vậy là `Subsingleton`, và `Subsingleton.elim` nói rằng hai phần tử bất kỳ của nó bằng nhau.

## Kiểu thứ tự, đoạn và số thứ tự giới hạn

```lean
open Ordinal in
example : type ((· < ·) : ℕ → ℕ → Prop) = ω := type_nat_lt

open Ordinal in
example {α : Type} (r : α → α → Prop) [IsWellOrder α r] (a : α) :
    typein r a < type r :=
  typein_lt_type r a

open Ordinal in
example (o : Ordinal) : o = 0 ∨ o ∈ Set.range Order.succ ∨ Order.IsSuccLimit o :=
  zero_or_succ_or_isSuccLimit o

open Ordinal in
example : Order.IsSuccLimit ω := isSuccLimit_omega0
```

Dòng đầu nói rằng kiểu của $\mathbb{N}$ là $\omega$, như trong @ex:wo-order-types. Hàm `typein r a` là kiểu thứ tự của đoạn dưới `a`, số thứ tự $\operatorname{type}(W_a)$ của @eq:wo-typein, và ví dụ thứ hai nói rằng nó nằm dưới kiểu của toàn bộ thứ tự. Nghịch đảo của nó là `Ordinal.enum r`, hàm đưa một số thứ tự nằm dưới `type r` tới phần tử của `α` ở vị trí đó.

Ví dụ thứ ba là @prop:wo-three-kinds. Một số thứ tự là `0`, hoặc nó thuộc tập giá trị của hàm kế tiếp `Order.succ`, hoặc nó là một số thứ tự giới hạn. Tên Mathlib cho số thứ tự giới hạn là `Order.IsSuccLimit`, được định nghĩa cho mọi thứ tự: một phần tử không cực tiểu và không có phần tử nào ngay dưới nó. Ví dụ thứ tư nói rằng $\omega$ là một số thứ tự giới hạn, phần 1 của @ex:wo-limits.

## Số thứ tự von Neumann và Burali-Forti

Mathlib có một mô hình của ZFC bên trong Lean, kiểu `ZFSet`, và trong đó `ZFSet.IsOrdinal x` nói rằng `x` là một số thứ tự von Neumann như trong @def:wo-ordinal. Ánh xạ `Ordinal.toZFSet` gửi mỗi số thứ tự của Mathlib tới tập von Neumann của nó.

```lean
example (x y : ZFSet) (hx : x.IsOrdinal) (hy : y ∈ x) : y.IsOrdinal :=
  hx.mem hy

example (x : ZFSet) (hx : x.IsOrdinal) : x.IsTransitive :=
  hx.isTransitive

example (a b : Ordinal) : a.toZFSet ∈ b.toZFSet ↔ a < b :=
  Ordinal.toZFSet_mem_toZFSet_iff

example : ¬ Small.{0} Ordinal.{0} := not_small_ordinal
```

Ví dụ đầu là phần 1 của @prop:wo-ordinal-elements: một phần tử của một số thứ tự là một số thứ tự. Ví dụ thứ hai nói rằng một số thứ tự là một tập bắc cầu. Ví dụ thứ ba nói rằng thứ tự trên các số thứ tự của Mathlib là quan hệ thuộc giữa các tập von Neumann của chúng, tức phát biểu $\alpha < \beta \iff \alpha \in \beta$ của @prop:wo-ordinal-trichotomy.

Dòng cuối là nghịch lý Burali-Forti, @thm:wo-burali-forti. Lean không có lớp thực sự. Thay vào đó nó có một phân cấp các vũ trụ: các kiểu của vũ trụ 0 đóng vai trò các tập, và `Ordinal.{0}`, các số thứ tự của các thứ tự tốt trên những kiểu như vậy, là một kiểu của vũ trụ 1. `Small.{0} Ordinal.{0}` sẽ nói rằng các số thứ tự này song ánh với một kiểu nào đó của vũ trụ 0. Bổ đề `not_small_ordinal` nói rằng không phải vậy: các số thứ tự của các tập không tạo thành một tập.
