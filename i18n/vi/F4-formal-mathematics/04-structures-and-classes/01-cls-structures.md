---
title: Cấu trúc
source: content/F4-formal-mathematics/04-structures-and-classes/01-cls-structures.md
source_hash: "b937350e"
translator: agent
reviewed_by: ""
---

Một điểm của mặt phẳng là hai số thực. Một phân số là một số nguyên, một số tự nhiên, và một chứng minh rằng số tự nhiên đó khác không. Trong Lean, mỗi thứ này là một cấu trúc: một kiểu quy nạp có một hàm tạo, các đối số của hàm tạo có tên.

## Trường, hàm tạo và phép chiếu

```lean
namespace F4
structure Point where
  x : ℝ
  y : ℝ
#check Point.mk
#check Point.x
end F4
```

```text
F4.Point.mk (x y : ℝ) : Point
F4.Point.x (self : Point) : ℝ
```

::: definition def:cls-structure (Cấu trúc) {lean="none: a command of Lean that declares an inductive type"}
Một **cấu trúc** là một kiểu quy nạp có một hàm tạo. Các đối số của hàm tạo là các trường của cấu trúc, và mỗi trường có một tên và một kiểu. Với mỗi trường, Lean định nghĩa một phép chiếu: một hàm từ cấu trúc tới kiểu của trường.
:::

Lean tạo hàm tạo `F4.Point.mk` và một phép chiếu cho mỗi trường, `F4.Point.x` và `F4.Point.y`. Có ba cách viết một điểm: bằng hàm tạo, bằng dấu ngoặc nhọn, hoặc bằng tên các trường. Với ký hiệu dấu chấm, `p.x` là `Point.x p`.

```lean
namespace F4
def p₀ : Point := Point.mk 1 2
def p₁ : Point := ⟨3, -1⟩
def p₂ : Point := { x := 0, y := 5 }
example : p₀.x = 1 := rfl
example (p : Point) : p = ⟨p.x, p.y⟩ := rfl
end F4
```

Dòng cuối đúng bằng `rfl`. Một điểm chính là điểm mà các phép chiếu của nó trả lại: đây là quy tắc eta của cấu trúc, và nhân kiểm tra dùng nó như một đẳng thức định nghĩa. Với thuộc tính `@[ext]`, Lean còn chứng minh rằng hai cấu trúc có các trường bằng nhau thì bằng nhau, và tactic `ext` dùng bổ đề này.

```lean
namespace F4
@[ext] structure Vec2 where
  x : ℝ
  y : ℝ
#check Vec2.ext
end F4
```

```text
F4.Vec2.ext {x y : Vec2} : x.x = y.x → x.y = y.y → x = y
```

## Chứng minh trong các trường

Một trường có thể có kiểu nằm trong `Prop`. Khi đó mỗi giá trị của cấu trúc mang theo một chứng minh, và bạn không thể dựng một giá trị mà không có chứng minh đó.

```lean
namespace F4
structure Frac where
  num : ℤ
  den : ℕ
  den_pos : 0 < den
#print Frac
def half : Frac := ⟨1, 2, by norm_num⟩
end F4
```

```text
structure F4.Frac : Type
number of parameters: 0
fields:
  F4.Frac.num : ℤ
  F4.Frac.den : ℕ
  F4.Frac.den_pos : 0 < self.den
constructor:
  F4.Frac.mk (num : ℤ) (den : ℕ) (den_pos : 0 < den) : Frac
```

Kiểu của trường thứ ba phụ thuộc vào trường thứ hai: `self.den` là trường `den` của chính giá trị đó. Vậy một cấu trúc là một cặp phụ thuộc có tên, như trong Chương 2. @fig:cls-structure-box vẽ `F4.Frac` bên cạnh các số hữu tỉ của Lean, mà `#print Rat` cho thấy hai trường dữ liệu và hai chứng minh:

```text
structure Rat : Type
number of parameters: 0
fields:
  Rat.num : ℤ
  Rat.den : ℕ :=
    1
  Rat.den_nz : self.den ≠ 0 := by
    decide
  Rat.reduced : self.num.natAbs.Coprime self.den := by
    decide
constructor:
  Rat.mk' (num : ℤ) (den : ℕ) (den_nz : den ≠ 0 := by decide) (reduced : num.natAbs.Coprime den := by decide) : ℚ
```

::: figure fig:cls-structure-box {fig=f4-cls-structure-box width=0.85}
Hai cấu trúc vẽ thành các hộp trường. Dữ liệu nằm trên đường kẻ, và các chứng minh nằm dưới. Trong `Rat`, trường `den` có giá trị mặc định `1`, và hai chứng minh có mặc định `by decide`, mà Lean chạy khi bạn bỏ chúng đi.
:::

Một giá trị của `Rat` là một phân số tối giản, nên hai số hữu tỉ bằng nhau có các trường bằng nhau. Đây là lý do Mathlib đặt chứng minh `reduced` vào cấu trúc: khi đó đẳng thức của các số hữu tỉ là đẳng thức của các trường, điều mà một chương trình có thể kiểm tra. Các chứng minh không chiếm chỗ khi chạy, vì Lean xóa các hạng thức của mệnh đề khi biên dịch.

## Mở rộng một cấu trúc

Một cấu trúc có thể mở rộng một cấu trúc khác. Nó nhận các trường của cấu trúc cha, và Lean thêm một phép chiếu tới cấu trúc cha.

```lean
namespace F4
structure Point3 extends Point where
  z : ℝ
def q : Point3 := { x := 1, y := 2, z := 3 }
#check q.x
#check q.toPoint
end F4
```

```text
q.x : ℝ
q.toPoint : Point
```

Một cấu trúc có thể mở rộng hai cấu trúc cha có chung một trường. Khi đó trường đó xuất hiện một lần. @fig:cls-extends cho thấy trường hợp mà Mathlib gặp đầu tiên: một vị nhóm là một nửa nhóm, với một phép nhân kết hợp, và nó có một phần tử đơn vị cho cùng phép nhân đó.

```lean
namespace F4
structure Semigroup' (α : Type) where
  mul : α → α → α
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
structure Unital' (α : Type) where
  mul : α → α → α
  one : α
  one_mul : ∀ a, mul one a = a
  mul_one : ∀ a, mul a one = a
structure Monoid' (α : Type) extends Semigroup' α, Unital' α
#print Monoid'
end F4
```

```text
structure F4.Monoid' (α : Type) : Type
number of parameters: 1
parents:
  F4.Monoid'.toSemigroup' : Semigroup' α
  F4.Monoid'.toUnital' : Unital' α
fields:
  F4.Semigroup'.mul : α → α → α
  F4.Semigroup'.mul_assoc : ∀ (a b c : α), self.mul (self.mul a b) c = self.mul a (self.mul b c)
  F4.Unital'.one : α
  F4.Unital'.one_mul : ∀ (a : α), self.mul self.one a = a
  F4.Unital'.mul_one : ∀ (a : α), self.mul a self.one = a
constructor:
  F4.Monoid'.mk {α : Type} (toSemigroup' : Semigroup' α) (one : α) (one_mul : ∀ (a : α), toSemigroup'.mul one a = a)
    (mul_one : ∀ (a : α), toSemigroup'.mul a one = a) : Monoid' α
field notation resolution order:
  F4.Monoid', F4.Semigroup', F4.Unital'
```

::: figure fig:cls-extends {fig=f4-cls-extends width=0.9}
`Monoid'` mở rộng `Semigroup'` và `Unital'`. Trường `mul` nằm trong cả hai cấu trúc cha, và nó xuất hiện một lần trong `Monoid'`. Hàm tạo nhận toàn bộ một `Semigroup'`, và các trường của `Unital'` không nằm trong đó.
:::

Hai cấu trúc cha không được đối xử như nhau. Cấu trúc cha thứ nhất là một trường của hàm tạo, nên `toSemigroup'` là một phép chiếu. Cấu trúc cha thứ hai chồng lên cấu trúc cha thứ nhất, nên Lean lưu các trường còn lại của nó, và định nghĩa `toUnital'` như một hàm dựng một `Unital'` từ chúng. Các chứng minh `one_mul` và `mul_one` nói về `mul` của cấu trúc cha thứ nhất. Điều này quan trọng ở Mục 4.4, nơi hai con đường tới cùng một cấu trúc phải cho cùng một giá trị.

::: check chk:cls-structures
1. Viết điểm $(2, 3)$ của `F4.Point` theo ba cách của mục này.
2. Vì sao `example : (⟨1, 2⟩ : F4.Point).y = 2 := rfl` đúng?
3. Bạn có thể dựng một giá trị của `F4.Frac` với `den := 0` không? Điều gì ngăn bạn?
:::
