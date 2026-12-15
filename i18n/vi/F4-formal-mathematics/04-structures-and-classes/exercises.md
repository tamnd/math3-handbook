---
title: Bài tập
source: content/F4-formal-mathematics/04-structures-and-classes/exercises.md
source_hash: "ecc00246"
translator: agent
reviewed_by: ""
---

::: exercise exr:cls-point-frac {level=1 lean=true}
(a) Định nghĩa một cấu trúc `F4.Interval` cho các khoảng đóng của $\mathbb{R}$: hai trường thực `lo` và `hi`, và một chứng minh rằng `lo ≤ hi`. Dựng khoảng $[0, 1]$. Định nghĩa độ dài `hi - lo` của một khoảng, và chứng minh rằng nó không bao giờ âm.

(b) Định nghĩa một cấu trúc `F4.PFrac` cho các phân số dương: hai số tự nhiên `num` và `den`, cùng các chứng minh rằng cả hai đều dương. Viết phân số $3/4$ theo ba cách của Mục 4.1.
:::

::: exercise exr:cls-add-zero {level=1 lean=true}
Định nghĩa một cấu trúc `F4.IVec` cho các vectơ của mặt phẳng với tọa độ nguyên `x` và `y`, với `deriving Repr`. Cho nó các thể hiện của `Add` và `Zero`, và tính tổng của $(1, 2)$ và $(3, 4)$ bằng `#eval`. Sau đó chứng minh `v + 0 = v` và `v + w = w + v` với mọi vectơ.
:::

::: exercise exr:cls-synth-five {level=1 lean=true}
Chạy `#synth` trên `Mul ℤ`, `LinearOrder ℝ`, `CommRing ℤ`, `Fintype Bool` và `DecidableEq String`. Với mỗi thể hiện, hãy nói nó cho gì, và gọi tên một tactic hoặc một lệnh của cuốn sách này cần đến nó.
:::

::: exercise exr:cls-read-print {level=1}
Đây là kết quả của `#print Monoid`.

```text
class Monoid.{u_2} (M : Type u_2) : Type u_2
number of parameters: 1
parents:
  Monoid.toOne : One M
  Monoid.toMul : Mul M
  Monoid.toSemigroup : Semigroup M
  Monoid.toMulOneClass : MulOneClass M
  Monoid.toNPow : NPow M
fields:
  One.one : M
  Mul.mul : M → M → M
  Semigroup.mul_assoc : ∀ (a b c : M), a * b * c = a * (b * c)
  MulOneClass.one_mul : ∀ (a : M), 1 * a = a
  MulOneClass.mul_one : ∀ (a : M), a * 1 = a
  NPow.npow : ℕ → M → M :=
    npowRecAuto
  Monoid.npow_zero : ∀ (x : M), x ^ 0 = 1 := by
    intros; rfl
  Monoid.npow_succ : ∀ (n : ℕ) (x : M), x ^ (n + 1) = x ^ n * x := by
    intros; rfl
constructor:
  Monoid.mk.{u_2} {M : Type u_2} [toOne : One M] [toMul : Mul M] (mul_assoc : ∀ (a b c : M), a * b * c = a * (b * c))
    (one_mul : ∀ (a : M), 1 * a = a) (mul_one : ∀ (a : M), a * 1 = a) [toNPow : NPow M]
    (npow_zero : ∀ (x : M), x ^ 0 = 1 := by intros; rfl)
    (npow_succ : ∀ (n : ℕ) (x : M), x ^ (n + 1) = x ^ n * x := by intros; rfl) : Monoid M
field notation resolution order:
  Monoid, One, Mul, Semigroup, MulOneClass, NPow, MulOne
```

(a) Những trường nào là dữ liệu, và những trường nào là chứng minh? (b) Những trường nào có giá trị mặc định, và giá trị đó là gì? (c) Bạn phải đưa những đối số nào cho `Monoid.mk` khi tạo một thể hiện từ một `One M` và một `Mul M`? (d) Vì sao lũy thừa $x^n$ là một trường, trong khi nó có thể được định nghĩa từ phép nhân?
:::

::: exercise exr:cls-subtype {level=1 lean=true}
Định nghĩa một hàm `F4.double : ℕ → {k : ℕ // Even k}` gửi $n$ tới $2n$, và tính giá trị của `F4.double 21`. Sau đó giải thích vì sao `def F4.bad : {k : ℕ // Even k} := ⟨3, by decide⟩` bị từ chối.
:::

::: exercise exr:cls-complex {level=2 lean=true}
Định nghĩa một cấu trúc `F4.Complex'` với hai trường thực `re` và `im`, và thuộc tính `@[ext]`. Cho nó các thể hiện của `Zero`, `One`, `Add`, `Neg` và `Mul`, với phép nhân $(a + bi)(c + di) = (ac - bd) + (ad + bc)i$. Định nghĩa `i` và chứng minh `i * i = -1`.
:::

::: exercise exr:cls-zmod5 {level=2 lean=true}
Định nghĩa `F4.Z5` là một cấu trúc với một trường `val : Fin 5`, với `deriving DecidableEq, Fintype`. Lấy phép cộng của `Fin 5` làm phép nhân của `Z5`, với phần tử đơn vị `⟨0⟩` và nghịch đảo `⟨-a.val⟩`. Cho một thể hiện của `Group Z5` bằng `Group.ofLeftAxioms`, và chứng minh ba tiên đề bằng `decide`. Vì sao `decide` dùng được ở đây?
:::

::: exercise exr:cls-push-cast {level=2 lean=true}
Chứng minh với mỗi `n : ℕ`, bằng `push_cast`:

```lean
example (n : ℕ) : (n : ℝ) * 2 = ((2 * n : ℕ) : ℝ) := sorry
example (n : ℕ) : (((n + 1) ^ 2 : ℕ) : ℝ) = (n : ℝ) ^ 2 + 2 * n + 1 := sorry
```

Sau đó nói vì sao cùng phương pháp đó thất bại với `((n - 1 : ℕ) : ℝ) = n - 1`.
:::

::: exercise exr:cls-decidable-pred {level=2 lean=true}
Định nghĩa `F4.IsSmall (n : ℕ) : Prop := n < 10`. Hạng thức `(List.range 15).filter F4.IsSmall` lúc đầu bị từ chối. Hãy cho một thể hiện của `DecidablePred F4.IsSmall` bằng `inferInstanceAs`, để phép lọc chạy được, và chứng minh `F4.IsSmall 7` bằng `decide`.
:::

::: exercise exr:cls-coefun {level=2 lean=true}
Định nghĩa một cấu trúc `F4.Affine` với hai trường thực `a` và `b`, cho ánh xạ $x \mapsto ax + b$. Cho một thể hiện của `CoeFun`, để `f 3` có nghĩa với `f : F4.Affine`, và chứng minh rằng ánh xạ với $a = 2$ và $b = 1$ gửi $3$ tới $7$. Cho thấy phép ép kiểu bằng `pp.coercions false`.
:::

::: exercise exr:cls-search-fails {level=2 compute=true}
Phép tìm kiếm của `examples/F4/instances` giữ một bảng các mục tiêu đã giải, nhưng không giữ bảng các mục tiêu thất bại, nên nó thử `Ring ℕ` hai lần khi tìm `AddCommMonoid ℕ`. Hãy thêm một bảng các mục tiêu thất bại. Bây giờ phép tìm kiếm cho `AddCommMonoid ℕ` thử bao nhiêu quy tắc? Bảng các thất bại có thể cho một câu trả lời sai khi bảng quy tắc có một chu trình không?
:::

::: exercise exr:cls-monoid-class {level=3 lean=true}
Định nghĩa một lớp `F4.MonoidC` với một phép toán `op`, một phần tử đơn vị `e`, và ba tiên đề của một vị nhóm. Cho một thể hiện cho `List β`, với `List.append` và danh sách rỗng. Sau đó chứng minh một lần, cho mỗi kiểu có một thể hiện, rằng phần tử đơn vị là duy nhất: nếu `op f a = a` với mỗi `a`, thì `f = e`. Áp dụng bổ đề cho các danh sách số tự nhiên.
:::

::: exercise exr:cls-module-q2 {level=3 lean=true}
Dựng một giá trị của `Module ℚ (Fin 2 → ℚ)` từ các trường của lớp, với phép nhân vô hướng `fun i => c * v i`. Sau đó so sánh nó với thể hiện của Mathlib: hai giá trị có bằng nhau theo `rfl` không? Điều này cho bạn biết gì về thể hiện của Mathlib?
:::

::: exercise exr:cls-diamond {level=3 lean=true}
Kiểu `ℤ` nhận một thể hiện của `Module ℤ ℤ` theo hai cách: từ nhóm cộng của nó, bằng `AddCommGroup.toIntModule`, và từ vành của nó, bằng `Semiring.toModule`. Chứng minh rằng hai thể hiện khớp nhau theo `rfl`. Sau đó tìm một lý do vì sao chúng phải khớp nhau với mỗi nhóm cộng, không cần tính toán.
:::

::: exercise exr:cls-bundled {level=3 lean=true}
Chứng minh hai lần rằng tổng của hai ánh xạ tuyến tính của `ℝ` là tuyến tính. Ở dạng không đóng gói, `f g : ℝ → ℝ` với `IsLinearMap ℝ f` và `IsLinearMap ℝ g`, chứng minh `IsLinearMap ℝ (fun x => f x + g x)`. Ở dạng đóng gói, `f g : ℝ →ₗ[ℝ] ℝ`, viết tổng và chứng minh `(f + g) x = f x + g x`. Dạng nào cần nhiều công sức hơn, và công sức đó đã đi đâu?
:::

::: exercise exr:cls-forgetful {level=4 lean=true source=affeldt2020}
Lớp `AddMonoid` có một trường `nsmul : ℕ → M → M` cho bội $n \cdot x$, với giá trị mặc định cộng $x$ với chính nó $n$ lần. Giải thích vì sao Mathlib đặt hàm này vào lớp, lấy hình thoi của `Module ℕ ℤ` làm ví dụ. Dùng bổ đề `nsmul_eq_mul`, và sự kiện rằng `Module ℕ ℤ` chỉ có một giá trị. Bài báo của Affeldt và các cộng sự gọi mẫu hình này là thừa kế quên.
:::

::: exercise exr:cls-outparam {level=4 lean=true source=avigad2024tpil}
Định nghĩa một lớp `F4.Container (C : Type) (E : outParam Type)` với một trường `elems : C → List E`, cho một thể hiện cho `String` với các phần tử `Char`, và tính `F4.Container.elems "abc"`. Sau đó bỏ `outParam` và tính lại. Giải thích sự khác biệt, và liên hệ với đối số thứ ba của `HAdd`, vốn cũng là một `outParam`.
:::
