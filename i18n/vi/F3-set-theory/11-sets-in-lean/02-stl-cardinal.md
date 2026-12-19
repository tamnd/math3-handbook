---
title: Bản số như một thương của các kiểu
source: content/F3-set-theory/11-sets-in-lean/02-stl-cardinal.md
source_hash: "2f6f2ecb"
translator: agent
reviewed_by: ""
---

Trong Chương 6, bản số của một tập là một số thứ tự đầu (@def:crd-cardinal). Mathlib đi một con đường khác, gần với ý tưởng của chính Cantor: một bản số là cái chung của các kiểu cùng lực lượng. Nó gom các kiểu thành các lớp, và lớp của một kiểu là bản số của nó. @fig:stl-cardinal-quotient cho thấy ba trong các lớp đó.

::: figure fig:stl-cardinal-quotient {fig=f3-stl-cardinal-quotient width=0.9}
Các kiểu được gom thành các lớp nhờ các tương đương. Các kiểu trong cùng một hình bầu dục có các tương đương giữa chúng, là các đường nét đứt, nên chúng có cùng bản số. Các hình bầu dục ở đây là các lớp của $2$, $\aleph_0$ và $2^{\aleph_0}$.
:::

## Các vũ trụ

Bản thân các kiểu là các hạng thức, nên chúng cũng có kiểu. Lean có một dãy các vũ trụ cho việc này.

::: definition def:stl-universe-level (Cấp vũ trụ)
Lean có một vũ trụ `Type u` cho mỗi **cấp vũ trụ** `u`, trong đó các cấp là $0, 1, 2, \dots$ và các biến đại diện cho chúng. Mỗi vũ trụ là một kiểu trong vũ trụ kế tiếp: `Type u : Type (u + 1)`. Một kiểu lượng từ hóa trên mọi kiểu của `Type u` nằm trong `Type (u + 1)`.
:::

Vũ trụ `Type 0`, cũng được viết là `Type`, chứa các kiểu của toán học hằng ngày, như `ℕ`, `ℝ` và `Set ℕ`. Quy tắc rằng `Type u` không phải là phần tử của chính nó đóng vai trò của quy tắc của ZFC rằng lớp của mọi tập không phải là một tập. @fig:stl-universes cho thấy ba vũ trụ đầu tiên.

::: figure fig:stl-universes {fig=f3-stl-universes width=0.85}
Các vũ trụ `Type 0`, `Type 1` và `Type 2`. Các kiểu tô màu, `Ordinal.{0}`, `Cardinal.{0}` và `ZFSet.{0}`, được dựng từ mọi kiểu của `Type 0`, nên chúng nằm trong `Type 1`.
:::

```lean
universe u v
open Cardinal

example : Type (u + 1) := Type u
example : Type (u + 1) := Cardinal.{u}
example (α : Type u) : Cardinal.{u} := #α
```

## Bản số của một kiểu

Bản số của một kiểu `α` là `Cardinal.mk α`, viết là `#α`.

::: proposition prop:stl-cardinal-quotient (Bản số như một thương)
Với các kiểu `α` và `β` trong `Type u`, quan hệ “có một tương đương `α ≃ β`” là một quan hệ tương đương, và `Cardinal.{u}` là thương của `Type u` theo quan hệ đó. Vậy $\#\alpha = \#\beta$ khi và chỉ khi có một song ánh từ `α` tới `β`. Kiểu `Cardinal.{u}` nằm trong `Type (u + 1)`.
:::

::: proof
Một tương đương `α ≃ β` là một song ánh được cho cùng với nghịch đảo của nó. Ánh xạ đồng nhất là một tương đương, nghịch đảo của một tương đương là một tương đương, và hai tương đương hợp thành được với nhau. Vậy quan hệ này phản xạ, đối xứng và bắc cầu. Mathlib định nghĩa `Cardinal.{u}` là thương của `Type u` theo quan hệ này, và `#α` là lớp của `α`. Hai lớp bằng nhau khi và chỉ khi các kiểu của chúng có quan hệ với nhau, đó chính là khẳng định. Thương được dựng từ mọi kiểu của `Type u`, nên nó nằm trong `Type (u + 1)`.
:::

::: lean prop:stl-cardinal-quotient
:::

```lean
example (α β : Type) (e : α ≃ β) : #α = #β := mk_congr e
example (α β : Type) : #α = #β ↔ Nonempty (α ≃ β) := Cardinal.eq
example (n : ℕ) : #(Fin n) = n := mk_fin n
example : #ℕ = ℵ₀ := mk_nat
```

Ví dụ thứ hai là @prop:stl-cardinal-quotient. Phát biểu `Nonempty (α ≃ β)` nói rằng có một tương đương, mà không chỉ tên một tương đương nào. Kiểu `Fin n` có $n$ phần tử $0, \dots, n - 1$, nên bản số của nó là số tự nhiên $n$, được xem như một bản số.

## Nâng lên

Một bản số của `Cardinal.{0}` và một bản số của `Cardinal.{1}` có kiểu khác nhau, nên Lean không thể so sánh chúng trực tiếp. Ánh xạ `Cardinal.lift` chuyển một bản số lên một vũ trụ cao hơn. Nó đưa `#α` tới bản số của `ULift α`, một bản sao của `α` trong vũ trụ cao hơn.

```lean
example (α : Type u) : Cardinal.lift.{v} #α = #(ULift.{v} α) := (mk_uLift α).symm
example (α : Type u) (β : Type v) :
    Cardinal.lift.{v} #α = Cardinal.lift.{u} #β ↔ Nonempty (α ≃ β) := lift_mk_eq'
example : Cardinal.lift.{1} ℵ₀ = ℵ₀ := lift_aleph0
```

Ví dụ thứ hai so sánh các kiểu thuộc hai vũ trụ: nâng cả hai bản số lên một vũ trụ chung. Ví dụ thứ ba nói rằng $\aleph_0$ là như nhau trong mỗi vũ trụ.

## So sánh các bản số

```lean
example (α β : Type) (f : α → β) (g : β → α)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    ∃ h : α → β, Function.Bijective h :=
  Function.Embedding.schroeder_bernstein hf hg
example (α β : Type) : Nonempty (α ↪ β) ∨ Nonempty (β ↪ α) := Function.Embedding.total α β
example (a b : Cardinal) : a ≤ b ∨ b ≤ a := le_total a b
```

Mathlib sắp thứ tự các bản số bởi $\#\alpha \le \#\beta$ khi có một đơn ánh từ `α` tới `β`. Ví dụ đầu là định lý Schröder-Bernstein, nên thứ tự này phản đối xứng. Ví dụ thứ hai là tính so sánh được của các tập, điều cần tiên đề chọn (@thm:cho-equivalence). Với nó, thứ tự trên các bản số là toàn phần, như ví dụ thứ ba nói.

::: check chk:stl-cardinal
1. `Cardinal.{2}` nằm trong vũ trụ nào?
2. Vì sao Lean không thể phát biểu `#ℕ = #(ULift.{1} ℕ)` với hai vế như vậy?
3. Định lý nào của mục này dùng tiên đề chọn?
:::
