---
title: Mệnh đề quyết định được
source: content/F4-formal-mathematics/04-structures-and-classes/07-cls-decidable.md
source_hash: "cb8a91ab"
translator: agent
reviewed_by: ""
---

Một chương trình có thể rẽ nhánh theo một giá trị Boolean, nhưng không theo một mệnh đề. Trong Lean, `Prop` và `Bool` là hai kiểu khác nhau: một mệnh đề là một kiểu của các chứng minh, còn một Boolean là một trong hai giá trị. Thế nhưng bạn vẫn viết `if n % 2 = 0 then ... else ...`, với một mệnh đề sau `if`. Mục này cho thấy lớp làm cho điều đó hoạt động, và điều gì xảy ra khi không có thể hiện nào.

## Lớp Decidable

```lean
#check @ite
#print Decidable
```

```text
@ite : {α : Sort u_1} → (c : Prop) → [h : Decidable c] → α → α → α
class Decidable (p : Prop) : Type
number of parameters: 1
fields:
  Decidable.decide : Bool
  Decidable.reflects_decide : (decide p).Reflects p
constructor:
  Decidable.intro {p : Prop} (decide : Bool) (reflects_decide : decide.Reflects p) : Decidable p
```

Hàm `ite` là `if` của Lean. Điều kiện `c` của nó là một mệnh đề, và nó nhận một thể hiện của `Decidable c`. Thể hiện đó chứa một Boolean `decide`, và một chứng minh rằng Boolean đó phản ánh `p`: nó là `true` khi `p` đúng và `false` khi `p` sai. Lệnh `if` rẽ nhánh theo Boolean đó.

::: definition def:cls-decidable (Mệnh đề quyết định được) {lean="none: the class Decidable of the core library"}
Một mệnh đề $p$ là **quyết định được** khi có một thể hiện của `Decidable p`: một Boolean, cùng một chứng minh rằng Boolean đó là `true` đúng khi $p$ đúng. Một vị từ là quyết định được khi mỗi giá trị của nó là quyết định được.
:::

Thư viện lõi và Mathlib có các thể hiện cho những mệnh đề mà một chương trình có thể kiểm tra. Đẳng thức và thứ tự của các số tự nhiên là quyết định được, và các phép nối của các mệnh đề quyết định được cũng vậy:

```lean
#synth DecidableEq ℕ
#print instDecidableEqNat
#check @instDecidableAnd
#synth Decidable (3 < 5 ∧ 2 ∣ 8)
#synth Decidable (Nat.Prime 97)
```

```text
instDecidableEqNat
@[instance_reducible] def instDecidableEqNat : DecidableEq ℕ :=
Nat.decEq
@instDecidableAnd : {p q : Prop} → [dp : Decidable p] → [dq : Decidable q] → Decidable (p ∧ q)
instDecidableAnd
Nat.decidablePrime 97
```

`Nat.decEq` là hàm so sánh hai số tự nhiên, và `instDecidableAnd` tạo một quyết định cho $p \land q$ từ các quyết định cho $p$ và $q$. Tìm kiếm thể hiện dựng quyết định cho một mệnh đề phức hợp từ các quy tắc này, như nó đã dựng môđun ở Mục 4.4. @fig:cls-decidable cho thấy con đường từ một mệnh đề tới một Boolean.

::: figure fig:cls-decidable {fig=f4-cls-decidable width=1.0}
Từ một mệnh đề tới một Boolean. Tìm kiếm thể hiện cho một thể hiện của `Decidable p`, có trường `decide` là một Boolean, và trường thứ hai liên kết Boolean đó với `p`. Một lệnh `if` rẽ nhánh theo Boolean; tactic `decide` kiểm tra rằng nó là `true` và nhận được một chứng minh của `p`. Với `∀ x : ℝ, x = x` phép tìm kiếm thất bại, và không bước nào thực hiện được.
:::

Hàm `decide` biến một mệnh đề quyết định được thành một Boolean, và `#eval` tự làm việc đó:

```lean
#eval (10 : ℕ) ∣ 30
#eval decide ((7 : ℕ) < 3)
#eval decide (∃ n, n < 5 ∧ n * n = 9)
#eval decide (∀ n < 20, n * n ≠ 50)
def F4.parity (n : ℕ) : String := if n % 2 = 0 then "even" else "odd"
#eval F4.parity 7
```

```text
true
false
true
true
"odd"
```

Dòng thứ ba và thứ tư có lượng từ. Một lượng từ chạy trên mọi số tự nhiên nói chung không quyết định được, nhưng một lượng từ có cận thì quyết định được: thể hiện kiểm tra từng $n$ dưới cận.

## Tactic decide

Tactic `decide` chứng minh một mệnh đề quyết định được bằng cách tính toán. Nó tính Boolean của thể hiện, và nếu Boolean là `true`, trường `reflects_decide` cho một chứng minh. Với `show_term`, Lean in ra hạng thức mà tactic đã tạo:

```lean
example : Nat.Prime 97 := by show_term decide
```

```text
Try this:
  [apply] exact of_decide_eq_true (id (Eq.refl true))
```

Chứng minh là `Eq.refl true`, một chứng minh rằng `true = true`. Nhân kiểm tra chấp nhận nó là một chứng minh của `decide (Nat.Prime 97) = true`, vì hai vế bằng nhau nhờ tính toán. Bổ đề `of_decide_eq_true` khi đó cho `Nat.Prime 97`. Vậy chính nhân kiểm tra chạy phép thử tính nguyên tố, với các phép chia thử của `Nat.decidablePrime`. Điều này an toàn, vì nhân kiểm tra kiểm tra từng bước. Nó chậm với các số lớn; Chương 3 đã gặp `native_decide`, tactic chạy mã đã biên dịch thay cho nhân kiểm tra và thêm một tiên đề.

## Không có quyết định

Đẳng thức của các số thực không quyết định được bằng một chương trình. Trong Mathlib một số thực là một lớp các dãy Cauchy số hữu tỉ. Không chương trình nào kiểm tra được hai dãy như vậy có cùng giới hạn hay không, vì nó sẽ phải xem vô hạn số hạng. Vậy phép tìm kiếm thể hiện thất bại:

```text
#eval ∀ x : ℝ, x = x
```

```text
error: failed to synthesize
  Decidable (∀ (x : ℝ), x = x)

Hint: Additional diagnostic information may be available using the `set_option diagnostics true` command.
```

Dù vậy, Mathlib phát biểu rằng mỗi mệnh đề đều quyết định được, nhờ logic cổ điển:

```lean
#check @Classical.propDecidable
```

```text
Classical.propDecidable : (a : Prop) → Decidable a
```

Thể hiện này dùng tiên đề chọn. Nó cho một giá trị của `Decidable p` không chứa chương trình nào: Boolean tồn tại, nhưng không gì tính được nó. Mathlib tạo `Real.decidableEq` từ đó, nên một định nghĩa theo trường hợp trên các số thực vẫn qua được kiểm tra kiểu, nhưng không chạy được:

```text
def F4.f (x : ℝ) : ℕ := if x = 0 then 0 else 1
```

```text
error: failed to compile definition, consider marking it as 'noncomputable' because it depends on 'Real.decidableEq', which is 'noncomputable'
```

```lean
noncomputable def F4.g (x : ℝ) : ℕ := if x = 0 then 0 else 1
#check F4.g
```

```text
F4.g (x : ℝ) : ℕ
```

Từ `noncomputable` báo cho Lean không tạo mã cho `F4.g`. Định nghĩa vẫn là một hàm, và bạn có thể chứng minh các sự kiện về nó, như `F4.g 0 = 0`. Phần lớn giải tích của Mathlib là không tính được theo cách này. Các mệnh đề quyết định được là phần của toán học nơi chứng minh và tính toán gặp nhau, và tactic `decide` hoạt động ở đó.

::: check chk:cls-decidable
1. Hai trường của một thể hiện của `Decidable p` là gì?
2. Vì sao `#eval decide (∀ n < 20, n * n ≠ 50)` chạy được, còn một lượng từ trên toàn bộ `ℕ` thì không?
3. Vì sao `def F4.f (x : ℝ) : ℕ := if x = 0 then 0 else 1` thất bại, và `noncomputable` thay đổi điều gì?
:::
