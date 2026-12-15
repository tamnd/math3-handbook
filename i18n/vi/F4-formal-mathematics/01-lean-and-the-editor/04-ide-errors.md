---
title: Các lỗi và cách đọc chúng
source: content/F4-formal-mathematics/01-lean-and-the-editor/04-ide-errors.md
source_hash: "ac984219"
translator: agent
reviewed_by: ""
---

Bạn sẽ gặp nhiều thông báo lỗi, và phần lớn chúng hữu ích. Một thông báo lỗi nói Lean dừng ở đâu, nó chờ đợi gì và nó tìm thấy gì. Mục này đọc bốn loại lỗi hay gặp nhất, rồi đến một từ biến một lỗi thành một cảnh báo: `sorry`.

## Các thông báo nằm ở đâu

Trình soạn thảo đánh dấu một vấn đề bằng một đường lượn sóng dưới mã: đỏ cho một lỗi, vàng cho một cảnh báo, xanh lam cho thông tin như kết quả của `#eval`. Hãy đặt con trỏ lên dòng đó, và khung infoview cho thấy toàn bộ thông báo dưới tiêu đề “Messages”. Danh sách “Problems” của VS Code (Ctrl+Shift+M, hay Cmd+Shift+M trên máy Mac) gom mọi thông báo của mọi tệp đang mở.

Hai quy tắc làm các thông báo dễ hiểu hơn nhiều.

- Hãy sửa lỗi đầu tiên của tệp trước. Khi một định nghĩa có lỗi, Lean vẫn thêm nó vào, với một chỗ hổng thay cho phần hỏng. Một phát biểu dùng nó khi đó có thể thất bại theo một cách kỳ lạ. Lỗi đầu tiên là lỗi duy nhất mà bạn có thể tin là nói về chính dòng của nó.
- Hãy đọc toàn bộ thông báo, rồi đọc mục tiêu. Nhiều thông báo kết thúc bằng mục tiêu tại điểm thất bại. Hãy so sánh nó với mục tiêu mà bạn đã chờ đợi.

## Bốn loại lỗi

@fig:ide-error-kinds cho thấy bốn tệp ngắn, mỗi tệp có một lỗi, và thông báo bên cạnh dòng gây ra lỗi.

::: figure fig:ide-error-kinds {fig=f4-ide-error-kinds width=1.0}
Bốn loại lỗi. Phần hỏng của mỗi dòng được tô màu và gạch chân, và thông báo của Lean ở bên phải nó. (a) Không khớp kiểu. (b) Định danh không xác định. (c) Một tactic thất bại. (d) Các mục tiêu chưa giải xong. Các thông báo được cắt chỉ còn những dòng đầu.
:::

*Không khớp kiểu.* Mỗi hạng thức có một kiểu, và mỗi chỗ trong một phát biểu chờ đợi một kiểu. Tệp thứ nhất đưa `h`, một chứng minh của `0 < x`, vào chỗ chờ đợi một chứng minh của `0 ≤ x`. Thông báo đầy đủ nói Lean nhận được gì và nó chờ đợi gì: `h` có kiểu `0 < x`, nhưng được chờ đợi có kiểu `0 ≤ x`.

Với bạn, `0 < x` cho ngay `0 ≤ x`. Với Lean chúng là hai phát biểu khác nhau, và một bước đi từ phát biểu này sang phát biểu kia cần một bổ đề. Cách sửa là `h.le`. Dấu chấm cho bổ đề `LT.lt.le`, bổ đề biến một chứng minh của `a < b` thành một chứng minh của `a ≤ b`.

```lean
example (x : ℝ) (h : 0 < x) : 0 ≤ x := h.le
```

*Định danh không xác định.* Lean không biết một tên. Nguyên nhân thường gặp là một tên viết sai chính tả, như `add_com` thay cho `add_comm`. Các nguyên nhân khác là một tên nằm trong một không gian tên chưa được mở, một tệp chưa được nhập, và một tên của một phiên bản Mathlib cũ hơn.

Cách sửa là dùng đúng tên. Nếu bạn không biết tên đó, @sec:ide-help và Chương 6 nói cách tìm nó.

```lean
example (a b : ℕ) : a + b = b + a := add_comm a b
```

*Một tactic thất bại.* Một tactic có thể thất bại khi nó không làm được việc của mình. Ở đây `rw [h2]` phải đặt `3` vào chỗ của `b`, nhưng không có `b` nào trong đích `a = 3`.

Thông báo nêu tên tactic, nói nó đã tìm gì, rồi cho thấy toàn bộ mục tiêu tại điểm thất bại.

```text
Tactic `rewrite` failed: Did not find an occurrence of the pattern
  b
in the target expression
  a = 3

a b : ℕ
h : a = b
h2 : b = 3
⊢ a = 3
```

Mục tiêu cho thấy cách sửa. Đích có `a`, và `h` biến `a` thành `b`. Vậy hãy viết lại bằng `h` trước, rồi bằng `h2`.

```lean
example (a b : ℕ) (h : a = b) (h2 : b = 3) : a = 3 := by
  rw [h, h2]
```

*Các mục tiêu chưa giải xong.* Mọi tactic đều chạy được, nhưng chứng minh kết thúc trong khi một mục tiêu vẫn còn mở. Lean đặt đường đỏ dưới từ `by` và liệt kê các mục tiêu còn lại. Ở đây `constructor` đã tạo ra hai mục tiêu, và `exact hp` chỉ đóng mục tiêu thứ nhất.

```text
unsolved goals
case right
p q : Prop
hp : p
hq : q
⊢ q
```

Cách sửa là một chứng minh của mục tiêu còn lại. Với các dấu chấm của @sec:ide-infoview, mỗi mục tiêu có các dòng riêng của nó, và một trường hợp bị thiếu dễ thấy.

```lean
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := by
  constructor
  · exact hp
  · exact hq
```

::: pitfall pit:ide-false-claim (Một tactic thất bại không có nghĩa là khẳng định sai, và ngược lại)
Một tactic tự động thất bại chỉ cho bạn biết rằng nó không tìm ra chứng minh. Khẳng định có thể đúng, và tactic quá yếu. Khẳng định cũng có thể sai, và khi đó không tactic nào chứng minh được nó. Tệp dưới đây yêu cầu `nlinarith` chứng minh rằng $x < y$ cho $x^2 < y^2$ với các số thực.

```text
example (x y : ℝ) (h : x < y) : x ^ 2 < y ^ 2 := by
  nlinarith
```

```text
linarith failed to find a contradiction
x y : ℝ
h : x < y
a✝ : y ^ 2 ≤ x ^ 2
⊢ False
failed
```

Thông báo cho thấy tactic đã làm việc thế nào. Nó thêm phủ định của đích làm một giả thiết, và cố suy ra `False`. Tên `a✝` có dấu thánh giá là một tên do Lean tạo ra mà bạn không dùng được. Tactic thất bại vì khẳng định sai: $x = -3$ và $y = 1$ là một phản ví dụ, “trường hợp bị bỏ sót” của F1. Khi một tactic tự động thất bại, hãy thử khẳng định với các số nhỏ trước khi bạn tìm một tactic tốt hơn.
:::

## Để lại một chỗ hổng bằng sorry

Một chứng minh dài được viết theo từng phần. Trong khi bạn làm một phần, bạn muốn Lean tạm chấp nhận các phần khác. Từ `sorry` làm điều đó.

::: definition def:ide-sorry (sorry) {lean="none: sorry is a word of the language; it elaborates to the axiom sorryAx"}
Một **chỗ trống sorry** là từ `sorry` viết vào chỗ của một chứng minh hay của một hạng thức. Lean chấp nhận nó như một chứng minh của bất kỳ phát biểu nào và như một hạng thức của bất kỳ kiểu nào, và Lean đưa ra một cảnh báo tại mỗi khai báo chứa nó.
:::

Dưới đây, chứng minh rằng $n < 2^n$ được để lại cho sau. Định lý thứ hai dùng định lý thứ nhất.

```lean
theorem later (n : ℕ) : n < 2 ^ n := by
  sorry

theorem uses_later : 3 < 2 ^ 3 := later 3

#print axioms later
#print axioms uses_later
```

Lean chấp nhận tệp. Nó đưa ra một cảnh báo, tại tên `later`, và mỗi dòng trong hai dòng `#print axioms` cho một câu trả lời.

```text
warning: declaration uses `sorry`
'later' depends on axioms: [propext, sorryAx]
'uses_later' depends on axioms: [propext, sorryAx]
```

Không có cảnh báo nào tại `uses_later`, dù chứng minh của nó không tốt hơn chứng minh của `later`. Đây là lý do của `#print axioms`. Lệnh này lần theo mọi tên mà một chứng minh dùng, và các tên mà những tên đó dùng, cho tới tận các tiên đề. Tiên đề `propext` là một trong ba tiên đề của Mathlib, và Chương 3 nói nó phát biểu điều gì. Tiên đề `sorryAx` là dấu vết của `sorry`.

::: proposition prop:ide-sorry-warning (`#print axioms` tìm ra sorry)
Giả sử một khai báo chứa `sorry`. Khi đó Lean chấp nhận tệp, với một cảnh báo tại khai báo đó. Với mỗi khai báo có chứng minh dùng nó, trực tiếp hay qua các khai báo khác, `#print axioms` liệt kê `sorryAx`.
:::

::: proof
Lean đọc từ `sorry` như một hạng thức tạo từ hằng `sorryAx`, với kiểu được chờ đợi. Hằng này được khai báo là một tiên đề: với mỗi kiểu `α` nó cho một hạng thức của `α`. Vậy hạng thức có `sorry` trong đó có đúng kiểu, và Lean chấp nhận khai báo. Khi thêm một khai báo mà chính hạng thức của nó chứa `sorryAx` đến từ từ `sorry`, Lean đưa ra cảnh báo. Một khai báo dùng `later` chỉ chứa tên `later`, nên nó không bị cảnh báo. Lệnh `#print axioms d` gom các hằng trong hạng thức của `d`, rồi các hằng trong hạng thức của chúng, và cứ thế. Nó liệt kê những hằng là tiên đề. Vì `later` có `sorryAx` trong hạng thức của nó, mỗi khai báo dẫn tới `later` đều có `sorryAx` trong danh sách của nó.
:::

Khi tìm ra chứng minh, hãy đặt nó vào chỗ của `sorry`. Mathlib có bổ đề `Nat.lt_two_pow_self` cho phát biểu này.

```lean
theorem later_done (n : ℕ) : n < 2 ^ n := Nat.lt_two_pow_self

#print axioms later_done
```

Bây giờ Lean trả lời `'later_done' depends on axioms: [propext]`, và tiên đề `sorryAx` đã biến mất. Một tệp mà bạn nộp, hay đi vào Mathlib, không có `sorry`, và `#print axioms` của định lý chính của nó không liệt kê `sorryAx`. Mỗi định lý của cuốn sách này có một chứng minh Lean đều qua được phép thử này.

::: check chk:ide-errors
1. Mỗi dòng sau gây ra loại lỗi nào? (i) `example : (2 : ℕ) ≤ 3 := Nat.le_refl 3`. (ii) `example (a : ℕ) : a + 0 = a := add_zeroo a`. (iii) `example (p q : Prop) (hp : p) : p ∨ q := by left`.
2. Một tệp có lỗi ở các dòng 12, 30 và 31. Bạn xem lỗi nào trước, và vì sao?
3. Một định lý `main` không có cảnh báo, nhưng `#print axioms main` liệt kê `sorryAx`. Điều này cho bạn biết gì, và bạn tìm nguyên nhân thế nào?
:::
