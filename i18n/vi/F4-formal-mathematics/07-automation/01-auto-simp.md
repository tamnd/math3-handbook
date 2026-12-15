---
title: simp
source: content/F4-formal-mathematics/07-automation/01-auto-simp.md
source_hash: "bcf1c50e"
translator: agent
reviewed_by: ""
---

Tactic `simp` là tactic bạn sẽ dùng nhiều nhất. Nó viết lại mục tiêu bằng nhiều bổ đề cùng lúc, lặp đi lặp lại, cho tới khi không bổ đề nào áp dụng được nữa. Mục này nói nó dùng những bổ đề nào, nó tính ra gì, và nó có thể sai ở đâu.

## Viết lại cho tới khi không còn gì thay đổi

Chương 3 đã dùng `rw [h]`: nó tìm vế trái của phương trình `h` trong mục tiêu và thay nó bằng vế phải, một lần. `simp` làm cùng việc đó với một tập lớn các bổ đề, và nó không dừng lại sau một bước. Đây là một mục tiêu trên các số tự nhiên:

```lean
example (a b : ℕ) : (a + 0) * 1 + 0 * b = a := by simp?
```

Dấu chấm hỏi yêu cầu `simp` in ra các bổ đề mà nó đã dùng:

```text
Try this:
  [apply] simp only [add_zero, mul_one, zero_mul]
```

@fig:auto-simp-rewrite cho thấy các bước. `simp` duyệt biểu thức từ trong ra ngoài. Nó viết lại `a + 0` thành `a` bằng `add_zero`, rồi `a * 1` thành `a` bằng `mul_one`, rồi `0 * b` thành `0` bằng `zero_mul`, rồi `a + 0` mới thành `a` bằng `add_zero` một lần nữa. Mục tiêu bây giờ là `a = a`, và `simp` viết lại nó thành `True` rồi đóng nó.

::: figure fig:auto-simp-rewrite {fig=f4-auto-simp-rewrite width=0.6}
Các bước của `simp` trên `(a + 0) * 1 + 0 * b = a`. Mỗi mũi tên là một lần viết lại, ghi tên bổ đề của nó. Phần được viết lại có màu. Bước cuối biến một phương trình có hai vế bằng nhau thành `True`, rồi mục tiêu được đóng.
:::

Các bổ đề đến từ một tập mà Mathlib xây dựng dần dần: một bổ đề được đánh dấu bằng thuộc tính `@[simp]` sẽ gia nhập tập đó.

::: definition def:auto-simp-set (Tập simp) {lean="none: a table of the elaborator, not a mathematical object"}
**Tập simp** là tập các bổ đề mà `simp` dùng khi không được cho một danh sách nào. Mỗi bổ đề là một phương trình `l = r` hoặc một phép tương đương `P ↔ Q`, và `simp` dùng nó từ trái sang phải. Một bổ đề có phát biểu là một mệnh đề `P` không phải phương trình được dùng dưới dạng `P = True`. Một bổ đề gia nhập tập simp khi nó được khai báo với thuộc tính `@[simp]`.
:::

::: definition def:auto-normal-form (Dạng chuẩn tắc) {lean="none: a property of an expression with respect to a set of rules"}
Cho $R$ là một tập các quy tắc viết lại. Một biểu thức ở **dạng chuẩn tắc** đối với $R$ khi không quy tắc nào của $R$ áp dụng được cho bất kỳ phần nào của nó. Một dạng chuẩn tắc của một biểu thức $e$ là một biểu thức ở dạng chuẩn tắc mà $e$ viết lại được thành nó sau hữu hạn bước.
:::

Vậy `simp` tính một dạng chuẩn tắc của mục tiêu đối với tập simp, nếu nó làm được. Khi mục tiêu trở thành `True`, mục tiêu được đóng. Khi hai vế của một phương trình có cùng dạng chuẩn tắc, phương trình cũng trở thành `True`. Khi mục tiêu thay đổi nhưng không trở thành `True`, `simp` để lại mục tiêu mới cho bạn. Khi không có gì thay đổi, `simp` thất bại với lỗi `simp made no progress`.

Mỗi lần viết lại đi kèm một chứng minh: bổ đề, được áp dụng ở đúng chỗ. `simp` ghép các chứng minh này thành một hạng thức chứng minh của mục tiêu, và nhân kiểm tra hạng thức đó. Vậy một chứng minh bằng `simp` cũng an toàn như một chứng minh bằng `rw`, vì cùng lý do như ở Mục 6.2.

## Những gì simp để lại

`simp` thường thay đổi một mục tiêu mà không đóng nó. Ở đây tập simp biến $a + 1 \le b + 1$ thành $a \le b$, nhưng nó không nhìn vào các giả thiết:

```lean
example (a b : ℕ) (h : a ≤ b) : a + 1 ≤ b + 1 := by
  simp only [add_le_add_iff_right]
  exact h
```

Có ba cách để `simp` dùng `h`. Đưa nó vào như một quy tắc, `simp [h]`, và `simp` viết lại `a ≤ b` thành `True`. Viết `simpa using h`, lệnh này rút gọn mục tiêu và `h` theo cùng một cách rồi đóng mục tiêu bằng `h`. Hoặc rút gọn chính `h` bằng `simp at h`. Dạng cuối thường gặp khi một giả thiết có nội dung đúng nhưng ở một dạng xấu:

```lean
example (x : ℝ) (h : 2 * x + 0 = 6 * 1) : x = 3 := by
  simp only [add_zero, mul_one] at h
  linarith
```

Một số bổ đề của tập simp có giả thiết. Khi đó `simp` chỉ dùng bổ đề khi nó chứng minh được các giả thiết, cũng bằng cách rút gọn. Với $x / x = 1$ trên các số thực, `simp` cần $x \ne 0$. Với `simp [hx]` mục tiêu được đóng; với `simp` trơn, Lean cho thấy mục tiêu còn lại:

```text
x : ℝ
⊢ ¬x = 0
```

## simp only và simp?

Tập simp của Mathlib chứa hàng nghìn bổ đề, và nó lớn lên mỗi tuần. Một chứng minh bằng `simp` chạy được hôm nay có thể gãy sau một lần cập nhật Mathlib, khi một bổ đề mới viết lại mục tiêu thành một dạng khác. Một chứng minh bằng `simp only [add_zero, mul_one, zero_mul]` chỉ dùng các bổ đề được liệt kê, nên nó không phụ thuộc vào tập simp. Nó cũng nhanh hơn.

Cách làm việc thông thường là thế này. Viết `simp` và thấy rằng nó đóng mục tiêu. Rồi viết `simp?`, và thay lời gọi bằng dòng mà nó in ra. Chỉ dùng `simp` trơn ở cuối một nhánh của chứng minh, nơi nó đóng mục tiêu. Mục 7.6 quay lại điểm này.

## Các bổ đề simp của riêng bạn

Một bổ đề là một bổ đề simp tốt khi vế phải của nó đơn giản hơn vế trái, để mỗi lần viết lại đưa mục tiêu tới gần một dạng chuẩn tắc hơn. Ở đây một định nghĩa được cho một bổ đề mở nó ra:

```lean
def F4.double (n : ℕ) : ℕ := n + n

@[simp] theorem F4.double_eq (n : ℕ) : F4.double n = 2 * n := by
  unfold F4.double
  omega

example (n : ℕ) : F4.double n + F4.double 0 = 2 * n := by
  simp only [F4.double_eq, mul_zero, add_zero]
```

Với `simp?` ở dòng cuối, Lean đã in ra đúng dòng `simp only [F4.double_eq, mul_zero, add_zero]`. Mathlib theo một quy ước mà nó gọi là dạng chuẩn tắc simp. Với mỗi khái niệm, nó chọn một dạng làm dạng chuẩn, và các bổ đề simp viết lại các dạng khác thành dạng đó. Chẳng hạn, `¬ (a = b)` là dạng chuẩn tắc, và `a ≠ b` được viết lại thành nó. Đó là lý do mục tiêu ở trên được in ra là `¬x = 0`.

## Các vòng lặp

Một tập quy tắc có thể viết lại mãi mãi. Đây là hai bổ đề viết lại qua lại:

```lean
def F4.f (n : ℕ) : ℕ := n
def F4.g (n : ℕ) : ℕ := n
theorem F4.f_eq (n : ℕ) : F4.f n = F4.g n := rfl
theorem F4.g_eq (n : ℕ) : F4.g n = F4.f n := rfl
```

Cả hai bổ đề đều đúng, nhưng cùng nhau chúng không có dạng chuẩn tắc: `F4.f n` trở thành `F4.g n`, rồi lại trở thành `F4.f n` (@fig:auto-simp-loop). Lời gọi `simp [F4.f_eq, F4.g_eq]` trên mục tiêu `F4.f n = n` cho hai cảnh báo và một lỗi:

```text
warning: Possibly looping simp theorem: `F4.f_eq`

Note: Possibly caused by: `F4.g_eq`

Hint: You can disable a simp theorem from the default simp set by passing `- theoremName` to `simp`.
error: Tactic `simp` failed with a nested error:
maximum recursion depth has been reached
use `set_option maxRecDepth <num>` to increase limit
use `set_option diagnostics true` to get diagnostic information
```

(Cảnh báo cho `F4.g_eq` giống hệt, với hai tên đổi chỗ cho nhau.) Cách chữa là giữ một chiều. Hãy chọn dạng bạn muốn làm dạng chuẩn, và chỉ đưa vào bổ đề viết lại thành dạng đó. Đừng bao giờ gắn thẻ `@[simp]` cho cả hai chiều. Nếu một bổ đề của tập simp gây ra vòng lặp, hãy loại nó khỏi một lời gọi bằng `simp [-F4.g_eq]`.

::: figure fig:auto-simp-loop {fig=f4-auto-simp-loop width=0.7}
Hai bổ đề viết lại qua lại. Riêng mỗi bổ đề đều có dạng chuẩn tắc, nhưng cùng nhau chúng tạo thành một chu trình, và `simp` dừng lại ở giới hạn đệ quy của nó.
:::

Tính giao hoán có vẻ tạo ra một vòng lặp chỉ với một bổ đề: `add_comm` viết lại `a + b` thành `b + a`, rồi ngược lại. `simp` xử lý những bổ đề như vậy, những bổ đề chỉ hoán vị các biến, theo một cách đặc biệt. Nó chỉ dùng chúng khi kết quả nhỏ hơn hạng thức trước đó, theo một thứ tự cố định trên các hạng thức. Vậy `a + b` được viết lại thành `b + a` hoặc không, nhưng không bao giờ ngược lại. Với `add_comm` và `add_left_comm`, cả hai vế của một phương trình giữa các tổng có cùng thứ tự:

```lean
example (a b c : ℕ) : a + b + c = c + b + a := by
  simp only [add_comm, add_left_comm]
example (a b c : ℕ) : a + b + c = c + b + a := by ac_rfl
```

Không có hai bổ đề này, `simp` thất bại ở đây với `simp made no progress`, vì tập simp không chứa chúng. Tactic `ac_rfl` chứng minh các phương trình chỉ cần tính kết hợp và tính giao hoán, còn `ring` của Mục 7.3 làm được nhiều hơn.

::: check chk:auto-simp
1. `simp` làm gì với mục tiêu khi nó đi tới một dạng chuẩn tắc không phải là `True`?
2. Vì sao `@[simp] theorem foo (n : ℕ) : 2 * n = F4.double n` là một bổ đề simp tồi, khi `F4.double_eq` ở trên nằm trong tập simp?
3. Bạn viết `simp` ở giữa một chứng minh, và chứng minh gãy sau một lần cập nhật Mathlib. Lẽ ra bạn nên viết gì?
:::
