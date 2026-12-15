---
title: Đẳng thức và phép viết lại
source: content/F4-formal-mathematics/03-tactic-and-term-proofs/05-tac-rewrite.md
source_hash: "8af8cef7"
translator: agent
reviewed_by: ""
---

Phần lớn các bước của một phép tính thay một hạng thức bằng một hạng thức bằng nó. Trong Lean, các bước này là các phép viết lại, và `rw` là tactic bạn dùng nhiều nhất. Mục này mở nó ra: nó cho thấy đẳng thức là một kiểu quy nạp của Chương 2, và một phép viết lại là một lần dùng hàm khử của kiểu đó.

## Kiểu Eq

Mệnh đề `a = b` là kiểu `Eq a b`. Lean định nghĩa nó như một kiểu quy nạp với một hàm tạo:

```lean
#print Eq
```

```text
inductive Eq.{u_1} : {α : Sort u_1} → α → α → Prop
number of parameters: 2
constructors:
Eq.refl : ∀ {α : Sort u_1} (a : α), a = a
```

Hàm tạo duy nhất `Eq.refl a` chứng minh `a = a`, và không gì khác. Vậy cách duy nhất để dựng một chứng minh của một phương trình là `rfl`, sai khác phép tính của @sec:typ-defeq: `rfl : 2 + 2 = 4` qua được kiểm tra vì `2 + 2` tính ra `4`. Mọi chứng minh khác của một phương trình, bằng một bổ đề hay bằng `ring`, rốt cuộc là một hạng thức dựng từ `rfl` và hàm khử.

Hàm khử nói cách dùng một chứng minh của `a = b`. Bằng lời: nếu một tính chất đúng với `a`, và `a = b`, thì nó đúng với `b`. Đây là quy tắc mà F1 gọi là phép thế các đại lượng bằng nhau. Lean có nó ở nhiều dạng. Dạng mà `rw` dùng là `Eq.mpr`, cùng với `congrArg`:

```lean
#check @Eq.mpr
#check @congrArg
```

```text
@Eq.mpr : {α β : Sort u_1} → α = β → β → α
@congrArg : ∀ {α : Sort u_1} {β : Sort u_2} {a₁ a₂ : α} (f : α → β), a₁ = a₂ → f a₁ = f a₂
```

`congrArg f h` biến `h : a₁ = a₂` thành `f a₁ = f a₂`: đầu vào bằng nhau cho đầu ra bằng nhau. `Eq.mpr` nhận một phương trình giữa hai kiểu `α = β` và biến một hạng thức của `β` thành một hạng thức của `α`. Khi `α` và `β` là các mệnh đề, nó biến một chứng minh của mệnh đề mới thành một chứng minh của mệnh đề cũ.

## rw dựng nên gì

Lấy mục tiêu `a + 1 = b + 1` với `h : a = b`. Tactic `rw [h]` thay mỗi `a` trong mục tiêu bằng `b`. Khi đó mục tiêu là `b + 1 = b + 1`, và `rw` đóng nó bằng `rfl`, điều mà nó thử sau mỗi phép viết lại. `show_term` cho thấy hạng thức:

```lean
example (a b : ℕ) (h : a = b) : a + 1 = b + 1 := by
  show_term rw [h]
```

```text
Try this:
  [apply] exact Eq.mpr (id (congrArg (fun _a => _a + 1 = b + 1) h)) (Eq.refl (b + 1))
```

Hãy đọc hạng thức từ trong ra. Hàm `fun _a => _a + 1 = b + 1` là mục tiêu với một lỗ ở chỗ của `a`; đó là *motive* của phép viết lại. `congrArg` áp dụng nó vào `h`, cho một chứng minh của `(a + 1 = b + 1) = (b + 1 = b + 1)`. `id` không thay đổi gì. Rồi `Eq.mpr` biến chứng minh `Eq.refl (b + 1)` của mục tiêu mới thành một chứng minh của mục tiêu cũ. @fig:tac-rewrite cho thấy các bước.

::: figure fig:tac-rewrite {fig=f4-tac-rewrite width=1.0}
`rw [h]` làm gì với `h : a = b`. Mục tiêu được biến thành một motive bằng cách trừu tượng hóa `a`, và motive áp dụng vào `b` là mục tiêu mới, mà `rfl` đóng lại. Trong hạng thức, `congrArg` của motive và `h` là một phương trình giữa mục tiêu cũ và mục tiêu mới. Rồi `Eq.mpr` biến một chứng minh của mục tiêu mới thành một chứng minh của mục tiêu cũ.
:::

::: proposition prop:tac-rw-is-eq-rec (Một phép viết lại là một phép áp dụng hàm khử của Eq) {lean="none: a fact about the terms that a tactic builds; the show_term run above shows one case"}
Cho `h : a = b`, và cho mục tiêu là `P a`, trong đó `P` là mục tiêu với mỗi `a` được trừu tượng hóa. Khi đó `rw [h]` đổi mục tiêu thành `P b`, và hạng thức mà nó đặt vào chỗ của mục tiêu cũ là `Eq.mpr (congrArg P h) ?new`, trong đó `?new : P b` là mục tiêu mới. Với `rw [← h]`, vai trò của `a` và `b` đổi chỗ cho nhau.
:::

::: proof
`congrArg P h` có kiểu `P a = P b`, và `Eq.mpr` với phương trình này biến một hạng thức của `P b` thành một hạng thức của `P a`. Vậy hạng thức có kiểu của mục tiêu cũ, và lỗ duy nhất của nó là mục tiêu mới. Bản thân `Eq.mpr` được định nghĩa bằng `▸`, và hình tam giác thay cho một phép áp dụng hàm đệ quy nguyên thủy `Eq.rec` của kiểu quy nạp `Eq`. Với `rw [← h]`, tactic dùng phương trình `h.symm : b = a` ở chỗ của `h`.
:::

Bạn có thể tự tay viết cùng hạng thức đó. Khi motive `P` được cho như một biến, hạng thức không cần `id`:

```lean
theorem F4.rw_term (P : ℕ → Prop) (a b : ℕ) (h : a = b) (hb : P b) : P a :=
  Eq.mpr (congrArg P h) hb
```

Một danh sách các phép viết lại là một chuỗi các hạng thức như vậy, mỗi hạng thức cho một phương trình. Mũi tên `←` dùng một phương trình từ phải sang trái:

```lean
example (a b c : ℕ) (h1 : a = b) (h2 : c = b) : a = c := by
  rw [h1, ← h2]
```

Sau `rw [h1]`, mục tiêu là `b = c`. Sau `rw [← h2]`, mỗi `b` được thay bằng `c`, nên mục tiêu là `c = c`, và `rfl` đóng nó. Một phép viết lại thất bại khi vế trái của phương trình không xuất hiện trong mục tiêu. Nó cũng viết lại mọi chỗ vế trái xuất hiện, có thể nhiều chỗ hơn bạn muốn. `nth_rw` và `conv` chọn các chỗ, khi điều này quan trọng.

## Hàm bằng nhau và tập hợp bằng nhau

Hai hàm bằng nhau khi chúng trùng nhau tại mọi điểm. Đây là quy tắc *tính ngoại diên của hàm*, và tactic `funext x` áp dụng nó: nó đổi mục tiêu `f = g` thành `f x = g x` với một biến mới `x`.

```lean
example : (fun x : ℕ => x + 0) = (fun x => x) := by
  funext x
  rfl
```

Trong Lean 4, tính ngoại diên của hàm là một định lý, `funext`. Nó được chứng minh từ tiên đề `Quot.sound` của Mục 3.7. Trong lý thuyết kiểu của Chương 2 không có tiên đề nào, nó không chứng minh được.

Với tập hợp, tactic `ext x` làm cùng việc đó: hai tập hợp bằng nhau khi chúng có cùng các phần tử. Nó biến `A = B` thành `x ∈ A ↔ x ∈ B`, đó là chứng minh của F1 theo kiểu "mỗi phần tử của tập này là một phần tử của tập kia".

```lean
example (A B : Set ℕ) : A ∩ B = B ∩ A := by
  ext x
  constructor
  · rintro ⟨ha, hb⟩
    exact ⟨hb, ha⟩
  · rintro ⟨hb, ha⟩
    exact ⟨ha, hb⟩
```

Sau `ext x`, mục tiêu là:

```text
A B : Set ℕ
x : ℕ
⊢ x ∈ A ∩ B ↔ x ∈ B ∩ A
```

Tactic `rintro` là `intro` theo sau bởi `rcases` trên giả thiết mới: `x ∈ A ∩ B` là một cặp, nên mẫu `⟨ha, hb⟩` đặt tên hai phần của nó. Tactic `ext` dùng được cho mọi kiểu có một bổ đề ngoại diên trong Mathlib: hàm, tập hợp, cặp, ma trận, ánh xạ tuyến tính.

Tactic `congr` đi theo chiều ngược lại. Nó biến mục tiêu `f x = f y` thành `x = y`, nhờ `congrArg`. Với một số đi kèm, nó đi xuống chừng ấy tầng:

```lean
example (f : ℕ → ℕ) (a b : ℕ) (h : a = b) : f (a + 1) = f (b + 1) := by
  congr 1
  rw [h]
```

Sau `congr 1`, mục tiêu là `a + 1 = b + 1`. Một `congr` không kèm số đi xa hơn, tới `a = b`, và đóng nó bằng giả thiết `h`. Hãy cẩn thận với `congr` khi các hàm không giống nhau: từ `f x = g y` nó tạo ra các mục tiêu `f = g` và `x = y`, và mục tiêu thứ nhất có thể sai dù phương trình đúng.

## Chuỗi với calc

Một phép tính trên giấy là một chuỗi $a = b \le c = d$, với một lý do cho mỗi bước. Trong Lean, cùng chuỗi đó là một khối `calc`. Mỗi dòng cho hạng thức tiếp theo, quan hệ, và một chứng minh của bước đó:

```lean
example (a b : ℝ) : 2 * a * b ≤ a ^ 2 + b ^ 2 := by
  calc 2 * a * b = 2 * a * b + 0 := by ring
    _ ≤ 2 * a * b + (a - b) ^ 2 := by gcongr; positivity
    _ = a ^ 2 + b ^ 2 := by ring
```

Dấu `_` ở đầu một dòng thay cho vế phải của dòng trước. Lean nối các bước bằng các bổ đề bắc cầu của mỗi cặp quan hệ: `=` rồi `≤` cho `≤`, `≤` rồi `<` cho `<`. @fig:tac-calc-chain cho thấy chuỗi đó. Bước giữa dùng `gcongr`, tactic này đưa $2ab + 0 \le 2ab + (a - b)^2$ về $0 \le (a - b)^2$, và `positivity` chứng minh rằng một bình phương thì không âm.

::: figure fig:tac-calc-chain {fig=f4-tac-calc-chain width=1.0}
Chứng minh bằng `calc` của $2ab \le a^2 + b^2$. Mỗi dòng có một quan hệ, một hạng thức và chứng minh của nó. Bước đầu và bước cuối là các phương trình chứng minh bằng `ring`, và bước giữa là một bất đẳng thức. Một `≤` giữa các phương trình làm cả chuỗi thành một `≤`.
:::

Một bước cũng có thể là một hạng thức. Trong chứng minh tiếp theo, hai bước là các bổ đề của Mathlib, được áp dụng vào các giả thiết:

```lean
example (a b : ℝ) (hab : 0 ≤ a) (h : a ≤ b) : a * a ≤ b * b :=
  calc a * a ≤ b * a := mul_le_mul_of_nonneg_right h hab
    _ ≤ b * b := mul_le_mul_of_nonneg_left h (hab.trans h)
```

Bước thứ nhất nhân `a ≤ b` ở bên phải với `a ≥ 0`, và bước thứ hai nhân nó ở bên trái với `b ≥ 0`, trong đó `hab.trans h : 0 ≤ b` đến từ tính bắc cầu. Một khối `calc` là một hạng thức, nên chứng minh này không có `by`. Đây là dạng chứng minh gần nhất với một phép tính trên giấy.

::: check chk:tac-rewrite
1. Mục tiêu là `f (a + a) = f (2 * a)`, và `h : a + a = 2 * a`. Motive của `rw [h]` là gì, và mục tiêu mới là gì?
2. Vì sao `rw [h]` với `h : x = y` thất bại trên mục tiêu `y + 1 = 3`? `rw [← h]` sẽ cho gì?
3. Chuỗi `a < b`, `b = c`, `c ≤ d` chứng minh quan hệ nào?
:::
