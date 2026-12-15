---
title: Lớp kiểu
source: content/F4-formal-mathematics/04-structures-and-classes/03-cls-classes.md
source_hash: "739ca7d5"
translator: agent
reviewed_by: ""
---

Bạn viết `a + b` cho số tự nhiên, số nguyên, số thực, vectơ và ma trận, và mỗi lần phép cộng là một hàm khác. Lean chọn đúng hàm từ kiểu của `a` và `b`. Cơ chế đó là lớp kiểu: một cấu trúc mà Lean tự tìm các giá trị của nó.

## Lớp và thể hiện

```lean
namespace F4
class Double (α : Type) where
  double : α → α
instance : Double ℕ where
  double n := 2 * n
instance : Double String where
  double s := s ++ s
#eval Double.double 21
#eval Double.double "ab"
end F4
```

```text
42
"abab"
```

::: definition def:cls-type-class (Lớp kiểu) {lean="none: a command of Lean that declares a structure"}
Một **lớp kiểu** là một cấu trúc được khai báo bằng `class` thay cho `structure`. Các phép chiếu của nó nhận giá trị của cấu trúc làm một đối số thể hiện, viết trong dấu ngoặc vuông, mà Lean tự điền.
:::

::: definition def:cls-instance (Thể hiện) {lean="none: a command of Lean that declares a value"}
Một **thể hiện** của một lớp `C` là một giá trị có kiểu `C α` được khai báo bằng `instance`. Lean giữ các thể hiện trong một bảng, và tìm trong bảng để điền mỗi đối số thể hiện.
:::

Phép chiếu `Double.double` nhận giá trị của lớp làm một đối số trong dấu ngoặc vuông:

```lean
namespace F4
#check @Double.double
def quad {α : Type} [Double α] (a : α) : α := Double.double (Double.double a)
#eval quad 5
end F4
```

```text
@Double.double : {α : Type} → [self : Double α] → α → α
20
```

Một hàm như `quad` dùng được cho mỗi kiểu có một thể hiện. Đối số `[Double α]` nói rằng: người gọi không đưa nó, và Lean tìm nó. Với `quad 5`, Lean thấy `α` là `ℕ`, và nó tìm một giá trị của `Double ℕ` trong bảng. Khi không có, nó báo lỗi:

```text
error: failed to synthesize instance of type class
  Double Float

Hint: Type class instance resolution failures can be inspected with the `set_option trace.Meta.synthInstance true` command.
```

Một lớp cũng có thể chứa chứng minh. Hầu hết các lớp của Mathlib chứa các phép toán và các tiên đề về chúng, như các cấu trúc của Mục 4.1. Thay đổi duy nhất so với một cấu trúc là Lean tìm giá trị.

## Ký hiệu thông qua lớp

Dấu `+` của Lean là ký hiệu cho một hàm của một lớp. Với `pp.notation false` Lean cho thấy hàm đó, và với `pp.explicit true` nó cho thấy các thể hiện:

```lean
set_option pp.notation false in
#check fun a b : ℕ => a + b
set_option pp.explicit true in
#check fun a b : ℕ => a + b
```

```text
fun a b => HAdd.hAdd a b : Nat → Nat → Nat
fun a b => @HAdd.hAdd Nat Nat Nat (@instHAdd Nat instAddNat) a b : Nat → Nat → Nat
```

@fig:cls-notation đi theo `a + b` xuống tới phép cộng các số tự nhiên. `HAdd α β γ` là lớp của một phép cộng một `α` với một `β` cho kết quả trong `γ`; nó cho phép cộng hai kiểu khác nhau, như một điểm với một vectơ. Thể hiện `instHAdd` tạo một `HAdd α α α` từ một `Add α`, và `instAddNat` là `Add ℕ` của thư viện lõi, có trường là hàm `Nat.add` của Chương 2.

::: figure fig:cls-notation {fig=f4-cls-notation width=1.0}
Con đường từ `a + b` tới `Nat.add a b`. Ký hiệu cho `HAdd.hAdd a b`. Phép tìm kiếm thể hiện điền đối số của `HAdd ℕ ℕ ℕ` bằng `instHAdd`, thể hiện này cần một `Add ℕ`, và bảng cho `instAddNat`. Mở các thể hiện ra ta được hàm của Chương 2.
:::

Vậy bạn cho kiểu của mình một dấu `+` bằng một thể hiện của `Add`. Đây là thể hiện cho các điểm của Mục 4.1:

```lean
namespace F4
structure Point where
  x : ℝ
  y : ℝ
instance : Add Point where
  add p q := ⟨p.x + q.x, p.y + q.y⟩
instance : Zero Point where
  zero := ⟨0, 0⟩
example (p q : Point) : (p + q).x = p.x + q.x := rfl
end F4
```

Chứng minh là `rfl`: `p + q` mở qua các thể hiện thành hàm tạo vô danh, và phép chiếu `x` của nó là `p.x + q.x`.

## Chữ số và thể hiện mặc định

Một chữ số cũng là ký hiệu. `(2 : ℝ)` là `OfNat.ofNat 2`, với một thể hiện của lớp `OfNat ℝ 2`:

```lean
set_option pp.explicit true in
#check (2 : ℝ)
```

```text
@OfNat.ofNat Real (nat_lit 2) (@instOfNatAtLeastTwo Real (nat_lit 2) Real.instNatCast ⋯) : Real
```

Khi không có gì cố định kiểu của một chữ số, Lean dùng một thể hiện mặc định, và mặc định cho chữ số là `ℕ`:

```lean
#check 2
#check 2 + 2
#check fun n => n + 1
#check (1 : ℝ) + 2
```

```text
2 : ℕ
2 + 2 : ℕ
fun n => n + 1 : ℕ → ℕ
1 + 2 : ℝ
```

Ở dòng cuối, kiểu của `1` đã được cố định, và `2` nhận cùng kiểu đó thông qua `HAdd`. Một chữ số không có kiểu là nguyên nhân thường gặp của những bất ngờ. Trong phát biểu dưới đây, các số là số tự nhiên, và phát biểu đúng, vì phép trừ trên `ℕ` dừng ở `0`:

```lean
example : 2 - 3 = 0 := rfl
```

::: check chk:cls-classes
1. Trong `def quad {α : Type} [Double α] (a : α)`, người gọi đưa những đối số nào, và Lean tìm những đối số nào?
2. Lean báo gì cho `#eval F4.quad (1.5 : Float)`, và vì sao?
3. Kiểu của `x` trong `fun x => x * 3 + 1` là gì, nếu không có gì khác cố định nó?
:::
