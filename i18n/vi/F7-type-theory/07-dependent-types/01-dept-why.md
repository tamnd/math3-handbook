---
title: "Các kiểu phụ thuộc vào hạng thức"
source: content/F7-type-theory/07-dependent-types/01-dept-why.md
source_hash: "4824f6e9"
translator: agent
reviewed_by: ""
---

F4 đã gặp các họ kiểu trong Lean (@sec:typ-dependent): `Fin n` chứa các số nhỏ hơn `n`, `Vector α n` chứa các danh sách độ dài `n`, và một khẳng định `P n` cho một kiểu các chứng minh với mỗi `n`. Một hàm trả về một hạng thức của một họ như vậy có một kiểu hàm phụ thuộc (@def:typ-dependent-function-type): kiểu của kết quả nhắc tên đối số của nó.

```lean
#check @Vector.replicate
example : Vector Nat 3 := Vector.replicate 3 0
example (n : Nat) : Fin (n + 1) := 0
example : ∀ n : Nat, n + 0 = n := fun _ => rfl
```

```text
@Vector.replicate : {α : Type u_1} → (n : Nat) → α → Vector α n
```

Hệ F không có kiểu nào như vậy: một hạng thức như `3` không bao giờ xuất hiện bên trong các kiểu của nó.

Có ba điều thay đổi: có các hàm dựng kiểu mới Π (@sec:dept-pi) và Σ (@sec:dept-sigma), các hệ trước đó trở thành các đỉnh của một khối lập phương (@sec:dept-cube, @sec:dept-coc), và một bộ kiểm tra phải tính toán. Dòng cuối ở trên qua được bước kiểm tra kiểu vì `n + 0` tính ra `n`. @sec:dept-checking chỉ ra cách một bộ kiểm tra quyết định các đẳng thức như vậy, và @sec:dept-lean quay lại Lean.

Các ví dụ xuyên suốt trong các hệ hình thức dùng các hằng sau:

$$ \mathrm{Nat} : \mathrm{Type}, \quad \mathrm{zero} : \mathrm{Nat}, \quad \mathrm{succ} : \mathrm{Nat} \to \mathrm{Nat}, \quad \mathrm{Vec} : \mathrm{Nat} \to \mathrm{Type}, $$ {#eq:dept-signature}

$$ \mathrm{nil} : \mathrm{Vec}\,\mathrm{zero}, \qquad \mathrm{cons} : \Pi n{:}\mathrm{Nat}.\ \mathrm{Nat} \to \mathrm{Vec}\,n \to \mathrm{Vec}\,(\mathrm{succ}\,n). $$

Các vectơ chứa các số, và $\mathrm{cons}$ nhận độ dài của đuôi trước tiên. Hàm `Vectors` của `examples/F7/dept` khai báo các hằng này, cùng với định nghĩa $\mathrm{one} := \mathrm{succ}\,\mathrm{zero}$.

::: check chk:dept-why
1. Những kiểu nào sau đây phụ thuộc vào một hạng thức: `Nat → Nat`, `Fin 3`, `(n : Nat) → Fin (n + 1)`, `(α : Type) → α → α`?
2. Hãy viết kiểu của $\mathrm{cons}\,\mathrm{zero}$.
:::
