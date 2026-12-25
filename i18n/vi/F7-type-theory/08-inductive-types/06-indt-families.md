---
title: "Các họ quy nạp và các cấu trúc"
source: content/F7-type-theory/08-inductive-types/06-indt-families.md
source_hash: "935e06fe"
translator: agent
reviewed_by: ""
---

Một vectơ ghi độ dài của nó trong kiểu của nó: `Vec α 3` là kiểu của các danh sách có độ dài 3, và `cons` đưa một vectơ trong `Vec α n` tới một vectơ trong `Vec α (n + 1)`. Các kiểu `Vec α n` với mọi `n` được khai báo cùng một lúc, với độ dài là một chỉ số.

::: definition def:indt-family (Họ quy nạp)
Một **họ quy nạp** là một khai báo `inductive T (p⃗ : P⃗) : (ı⃗ : I⃗) → Sort u` mà các hàm tạo trả về $T\,\vec{p}\,\vec{e}$ với các hạng thức chỉ số $\vec{e}$ có thể khác nhau từ hàm tạo này sang hàm tạo khác. Các tham số $\vec{p}$ giống nhau trong mọi hàm tạo và trong mọi đối số đệ quy. Các chỉ số $\vec{\imath}$ có thể nhận giá trị bất kỳ ở đó, và $T$ không xuất hiện trong chúng.
:::

::: lean def:indt-family
:::

Một tham số được cố định cho toàn bộ khai báo, còn một chỉ số là một phần của cái mà các hàm tạo dựng nên: trong `Vec α n` kiểu `α` là một tham số và `n` là một chỉ số. @def:indt-positive đã cho phép các chỉ số, và công thức của @def:indt-recursor thay đổi ở hai chỗ. Động cơ nhận các chỉ số, $\mathrm{motive} : (\vec{\imath} : \vec{I}) \to T\,\vec{p}\,\vec{\imath} \to \mathrm{Sort}\,v$, và mỗi trường hợp kết thúc bằng $\mathrm{motive}\,\vec{e}\,(c\,\vec{a})$, với các chỉ số mà hàm tạo cho. Với `Vec`, trường hợp của `cons` là `(a : α) → {n : Nat} → (v : Vec α n) → motive n v → motive (n + 1) (Vec.cons a v)`, cả trong chương trình lẫn trong `#check @Vec.rec`. @fig:indt-families vẽ họ này.

::: figure fig:indt-families {fig=f7-indt-families width=1.0}
`Vec α n` như một họ các kiểu trên ℕ. Phía trên mỗi số $n$ là kiểu `Vec α n`; `nil` rơi vào `Vec α 0`, và `cons a` đưa mỗi kiểu tới kiểu nằm trên số tiếp theo.
:::

Ngoài `Vec`, chương này dùng hai họ. `Fin n` chứa các số nhỏ hơn `n`: `zero` nằm trong `Fin (n + 1)`, và `succ` đưa `Fin n` tới `Fin (n + 1)`, nên `Fin 0` rỗng. Vị từ chẵn `Ev n` là một họ các mệnh đề, với một chứng minh của `Ev 0` và một bước từ `Ev n` tới `Ev (n + 2)`. `Vector` của chính Lean là một cấu trúc trên các mảng, và `Even n` của Mathlib được định nghĩa là `∃ r, n = r + r`, nên chương này tự khai báo các họ của mình:

```lean
inductive Vec (α : Type) : Nat → Type where
  | nil : Vec α 0
  | cons (a : α) {n : Nat} (v : Vec α n) : Vec α (n + 1)
def Vec.head {α : Type} {n : Nat} : Vec α (n + 1) → α
  | .cons a _ => a

inductive Fin' : Nat → Type where
  | zero {n : Nat} : Fin' (n + 1)
  | succ {n : Nat} (i : Fin' n) : Fin' (n + 1)
example : Fin' 0 → False := fun i => nomatch i

inductive Ev : Nat → Prop where
  | zero : Ev 0
  | add_two (n : Nat) (h : Ev n) : Ev (n + 2)
example : Ev 4 := .add_two 2 (.add_two 0 .zero)
theorem not_ev_one : ¬ Ev 1 := fun h => nomatch h
```

Hàm `Vec.head` không có trường hợp cho `nil`, vì `nil` có chỉ số `0` còn đối số có chỉ số `n + 1`. Các chứng minh bằng `nomatch` hoạt động theo cùng cách: không hàm tạo nào của `Fin'` cho chỉ số 0, và không hàm tạo nào của `Ev` cho chỉ số 1. Đằng sau mỗi chứng minh là hàm đệ quy nguyên thủy với một động cơ không thỏa mãn tại chỉ số không thể có: `Ev.rec` với động cơ `fun k _ => k ≠ 1` cần $0 \ne 1$ cho `zero` và $n + 2 \ne 1$ cho `add_two n h`. Hàm đệ quy nguyên thủy của `Ev` vào `Prop` chính là phép quy nạp theo quy tắc của logic.

## Các cấu trúc

Một cấu trúc là một kiểu quy nạp có một hàm tạo và không có đối số đệ quy, mà các đối số là các trường.

::: proposition prop:indt-projection (Các phép chiếu) {lean="none: thư viện này chỉ có trường hợp hai thành phần, chưa có số thành phần tổng quát"}
Cho `S` có một hàm tạo $\mathrm{mk} : (a_1 : A_1) \to \cdots \to (a_m : A_m) \to S$ không có đối số đệ quy. Lần lượt với $j = 1, \dots, m$, định nghĩa
$$ \mathrm{proj}_j = \lambda s.\,S.\mathrm{rec}\,(\lambda a_1 \cdots a_m.\,a_j)\,s : (s : S) \to A_j[a_1 := \mathrm{proj}_1\,s, \dots, a_{j-1} := \mathrm{proj}_{j-1}\,s], $$
với động cơ $\lambda s.\,A_j[a_i := \mathrm{proj}_i\,s]$. Khi đó định nghĩa có kiểu, $\mathrm{proj}_j\,(\mathrm{mk}\,\vec{a}) \to_\iota a_j$, và $\mathrm{mk}\,(\mathrm{proj}_1\,s) \cdots (\mathrm{proj}_m\,s) = s$ với mọi $s : S$.
:::

::: proof
Bằng quy nạp theo $j$. Trường hợp $\lambda \vec{a}.\,a_j$ có kiểu $(\vec{a} : \vec{A}) \to A_j$, còn hàm đệ quy nguyên thủy đòi $(\vec{a} : \vec{A}) \to A_j[a_i := \mathrm{proj}_i\,(\mathrm{mk}\,\vec{a})]$. Với $i < j$, bước trước cho $\mathrm{proj}_i\,(\mathrm{mk}\,\vec{a}) \to_\iota a_i$, nên hai kiểu bằng nhau theo định nghĩa và $\mathrm{proj}_j$ có kiểu của nó. Bước ι của nó là $S.\mathrm{rec}\,(\lambda \vec{a}.\,a_j)\,(\mathrm{mk}\,\vec{a}) \to (\lambda \vec{a}.\,a_j)\,\vec{a} \to_\beta a_j$. Với khẳng định cuối, ta dùng hàm đệ quy nguyên thủy vào các mệnh đề với động cơ $\lambda s.\,\mathrm{mk}\,(\mathrm{proj}_1\,s) \cdots (\mathrm{proj}_m\,s) = s$. Tại $s = \mathrm{mk}\,\vec{a}$, vế trái rút gọn về $\mathrm{mk}\,\vec{a}$ bằng các bước ι, nên trường hợp này là một chứng minh của $\mathrm{mk}\,\vec{a} = \mathrm{mk}\,\vec{a}$ bằng tính phản xạ.
:::

Các kiểu cấu trúc của F4 ([[structure-type|kiểu cấu trúc]]) chính là các kiểu này. Lean làm cho các phép chiếu thành nguyên thủy: `#print Point.x` cho thấy `fun self => self.1`, và nhân rút gọn `(Point.mk x y).1` về `x`, như bước ι ở trên. Khẳng định cuối của @prop:indt-projection đúng trong Lean theo định nghĩa, một quy tắc gọi là quy tắc eta cho các cấu trúc:

```lean
structure Point where
  x : Nat
  y : Nat
example (p : Point) : Point.mk p.x p.y = p := rfl
```
