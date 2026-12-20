---
title: Số thứ tự như một thương của các thứ tự tốt
source: content/F3-set-theory/11-sets-in-lean/03-stl-ordinal.md
source_hash: "ceaa9ffd"
translator: agent
reviewed_by: ""
---

Mathlib dựng các số thứ tự theo cách nó dựng các bản số, và theo cách Chương 3 định nghĩa các kiểu thứ tự (@def:wo-order-type). Một số thứ tự là cái chung của các thứ tự tốt đẳng cấu với nhau.

## Kiểu của một thứ tự tốt

Một thứ tự tốt trên một kiểu `α` là một quan hệ `r` cùng với một thể hiện `IsWellOrder α r`. Số thứ tự của nó là `Ordinal.type r`.

::: proposition prop:stl-ordinal-quotient (Số thứ tự như một thương)
Hai thứ tự tốt `r` trên `α` và `s` trên `β`, với `α` và `β` trong `Type u`, có cùng số thứ tự khi và chỉ khi có một đẳng cấu thứ tự `r ≃r s`. Kiểu `Ordinal.{u}` là thương của các thứ tự tốt trong `Type u` theo đẳng cấu thứ tự, và nó nằm trong `Type (u + 1)`.
:::

::: proof
Quan hệ đẳng cấu giữa các thứ tự tốt phản xạ, đối xứng và bắc cầu, như với các tương đương giữa các kiểu. Mathlib định nghĩa `Ordinal.{u}` là thương theo quan hệ này, và `type r` là lớp của `r`. Hai lớp bằng nhau khi và chỉ khi các thứ tự tốt của chúng đẳng cấu. Thương được dựng từ mọi kiểu của `Type u`, nên nó nằm trong `Type (u + 1)`.
:::

::: lean prop:stl-ordinal-quotient
:::

```lean
open Ordinal

example {α : Type} (r : α → α → Prop) [IsWellOrder α r] : Ordinal.{0} := type r
example {α β : Type} (r : α → α → Prop) (s : β → β → Prop)
    [IsWellOrder α r] [IsWellOrder β s] :
    type r = type s ↔ Nonempty (r ≃r s) := type_eq
example : type ((· < ·) : ℕ → ℕ → Prop) = ω := type_nat_lt
```

Ví dụ thứ hai là @prop:stl-ordinal-quotient. Ví dụ thứ ba nói rằng thứ tự thông thường trên $\mathbb{N}$ có kiểu $\omega$.

## Các đoạn đầu

Trong Chương 3, mỗi số thứ tự là tập các số thứ tự nhỏ hơn, và một phần tử $a$ của một thứ tự tốt cho kiểu thứ tự của đoạn dưới $a$. Mathlib gọi số thứ tự này là `typein r a`. Ánh xạ `enum r` đi theo chiều ngược lại: nó nhận một số thứ tự nhỏ hơn `type r` và cho phần tử ở vị trí đó.

```lean
example {α : Type} (r : α → α → Prop) [IsWellOrder α r] (a : α) :
    typein r a < type r := typein_lt_type r a
example {α : Type} (r : α → α → Prop) [IsWellOrder α r] (a b : α) :
    typein r a < typein r b ↔ r a b := typein_lt_typein r
example {α : Type} (r : α → α → Prop) [IsWellOrder α r] (o : Ordinal) (h : o < type r) :
    typein r (enum r ⟨o, h⟩) = o := typein_enum r h
```

Ví dụ đầu nói rằng một đoạn đầu thực sự có kiểu nhỏ hơn, như trong @prop:wo-no-segment-iso. Ví dụ thứ hai nói rằng `typein r` là một phép nhúng thứ tự `r` vào các số thứ tự, và ví dụ thứ ba nói rằng `enum r` là nghịch đảo của nó.

## Nghịch lý Burali-Forti

Trong ZFC, các số thứ tự không tạo thành một tập (@thm:wo-burali-forti). Trong Lean, các số thứ tự của `Type 0` tạo thành một kiểu, `Ordinal.{0}`, nhưng kiểu này nằm trong `Type 1`. Nghịch lý trở thành một phát biểu về các vũ trụ. Một kiểu là `Small.{u}` khi nó tương đương với một kiểu nào đó trong `Type u`.

::: proposition prop:stl-not-small (Burali-Forti trong Lean)
Kiểu `Ordinal.{u}` không tương đương với bất kỳ kiểu nào trong `Type u`.
:::

::: proof
Giả sử `e : Ordinal.{u} ≃ α`, với `α` trong `Type u`. Chuyển thứ tự của các số thứ tự sang `α` dọc theo `e`. Điều này cho một thứ tự tốt trên `α`, và do đó một số thứ tự $o$ trong `Ordinal.{u}`, kiểu của mọi số thứ tự của `Ordinal.{u}`. Các số thứ tự nhỏ hơn $o$ tạo thành một đoạn đầu thực sự của thứ tự này, và kiểu của đoạn đó chính là $o$, như trong chứng minh của @thm:wo-burali-forti. Vậy thứ tự này đẳng cấu với một đoạn đầu thực sự của chính nó, điều mà @prop:wo-no-segment-iso cấm.
:::

::: lean prop:stl-not-small
:::

```lean
example : Type 1 := Ordinal.{0}
example : ¬ Small.{0} Ordinal.{0} := not_small_ordinal
example : Ordinal.univ.{0, 1} = type ((· < ·) : Ordinal.{0} → Ordinal.{0} → Prop) :=
  type_lt_ordinal.symm
example (c : Cardinal.{0}) : Cardinal.lift.{1} c < Cardinal.univ.{0, 1} := Cardinal.lift_lt_univ c
```

Ví dụ thứ hai là @prop:stl-not-small với $u = 0$. Hai ví dụ cuối nhìn thứ tự của toàn bộ `Ordinal.{0}` từ `Type 1`. Kiểu của nó là một số thứ tự của `Ordinal.{1}`, gọi là `Ordinal.univ.{0, 1}`. Tương tự, bản số `Cardinal.univ.{0, 1}` của `Cardinal.{1}` là bản số của `Cardinal.{0}`, và mỗi bản số của `Cardinal.{0}`, khi được nâng lên `Cardinal.{1}`, đều nằm dưới nó. Chứng minh của Chương 3 tìm ra một mâu thuẫn; Lean thay vào đó tìm ra một vũ trụ lớn hơn.

::: check chk:stl-ordinal
1. `type ((· < ·) : Fin 5 → Fin 5 → Prop)` là gì?
2. `Small.{0} α` nói gì về một kiểu `α`?
3. `Ordinal.univ.{0, 1}` nằm trong vũ trụ nào, và `Ordinal.{0}` nằm trong vũ trụ nào?
:::
