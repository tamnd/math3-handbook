---
title: Một tệp Lean
source: content/F4-formal-mathematics/01-lean-and-the-editor/02-ide-file.md
source_hash: "2c002adc"
translator: agent
reviewed_by: ""
---

Một tệp Lean là một tệp văn bản có tên kết thúc bằng `.lean`. Lean đọc nó từ trên xuống dưới, mỗi lần một lệnh. Mỗi lệnh có thể dùng những gì các lệnh phía trên nó đã tạo ra, và không dùng gì phía dưới nó. Mục này đi qua một tệp ngắn, từng lệnh một.

## Lệnh nhập và chú thích

Một tệp bắt đầu bằng các lệnh nhập của nó. Dòng `import Mathlib` làm cho toàn bộ Mathlib dùng được, và các đoạn mã của cuốn sách này bắt đầu bằng dòng đó. Một lệnh nhập phải đứng trước mọi lệnh khác của tệp.

```lean
import Mathlib

-- A comment runs to the end of the line.
/- A block comment
   can take many lines. -/

/-- The sum of the first `n` odd numbers. -/
def oddSum (n : ℕ) : ℕ := ∑ i ∈ Finset.range n, (2 * i + 1)
```

Lean không đọc chú thích. Một chú thích bắt đầu bằng `/--` thì khác: nó là một chuỗi tài liệu, và nó thuộc về khai báo ngay bên dưới. Khi bạn giữ chuột trên tên `oddSum` ở bất kỳ đâu trong tệp, trình soạn thảo hiển thị chuỗi tài liệu cùng với kiểu. Mathlib cho mỗi định nghĩa một chuỗi tài liệu, và tài liệu của @sec:ide-help được tạo từ các chuỗi đó.

Lệnh `def` tạo một định nghĩa. Ở đây `oddSum` là một hàm từ `ℕ` đến `ℕ`. Giá trị của nó tại `n` là tổng của $2i + 1$ trên các số $i$ trong `Finset.range n`, tức là tập $\{0, 1, \dots, n - 1\}$. Vậy `oddSum n` là $1 + 3 + \dots + (2n - 1)$, tổng của $n$ số lẻ đầu tiên.

## Đặt câu hỏi cho Lean

Bốn lệnh bắt đầu bằng `#`. Chúng không thêm gì vào tệp. Chúng hỏi Lean một câu, và câu trả lời hiện trong khung infoview khi con trỏ ở trên dòng đó.

- `#check e` in ra kiểu của `e`.
- `#eval e` tính giá trị của `e` và in nó ra.
- `#print n` in ra định nghĩa của tên `n`.
- `#print axioms n` in ra các tiên đề mà `n` phụ thuộc vào (@sec:ide-errors).

Bên dưới định nghĩa, hãy viết các dòng dưới đây. Trước khi đọc các câu trả lời tiếp theo, hãy đoán từng câu.

```lean
#check oddSum
#eval oddSum 10
#check (2 : ℝ)
#check 2 + 2 = 4
#eval (7 : ℤ) - 10
#eval (7 : ℕ) - 10
```

Lean trả lời bằng một dòng cho mỗi lệnh, như sau.

```text
oddSum (n : ℕ) : ℕ
100
2 : ℝ
2 + 2 = 4 : Prop
-3
0
```

Dòng đầu tiên nói rằng `oddSum` nhận một số tự nhiên `n` và cho một số tự nhiên. Dòng thứ hai là $1 + 3 + \dots + 19 = 100$. Ở dòng thứ ba, ký hiệu `(2 : ℝ)` yêu cầu số 2 như một số thực, và kiểu `ℝ` được trả lại. Dòng thứ tư có một điều bất ngờ: `2 + 2 = 4` ở đây không đúng cũng không sai, nó có một kiểu, `Prop`. Một phát biểu là một đối tượng của Lean có kiểu `Prop`, kiểu của các mệnh đề. Chương 2 làm cho ý tưởng này chính xác.

Hai dòng cuối cho thấy một sự kiện mà bạn đã gặp trong F1, @sec:what-lean-checks. Trong `ℤ`, $7 - 10 = -3$. Trong `ℕ` không có $-3$, và Lean định nghĩa $7 - 10$ là $0$. Hai số `7` trông giống nhau, nhưng chúng có kiểu khác nhau, nên phép trừ là một hàm khác. Hãy luôn biết kiểu của một số mà bạn trừ hay chia.

## Phát biểu và chứng minh

Các lệnh `example` và `theorem` đều phát biểu một sự kiện và chứng minh nó. Một `theorem` có tên, và các lệnh sau có thể dùng nó theo tên. Một `example` không có tên. Hãy dùng `example` để thử một ý tưởng và `theorem` cho một sự kiện mà bạn cần dùng lại.

```lean
example : oddSum 4 = 16 := by decide

theorem oddSum_eq (n : ℕ) : oddSum n = n ^ 2 := by
  induction n with
  | zero => simp [oddSum]
  | succ k ih =>
    rw [oddSum, Finset.sum_range_succ, ← oddSum, ih]
    ring
```

Hình thức lần nào cũng như nhau: tên (nếu có), các biến trong ngoặc tròn, một dấu hai chấm, phát biểu, rồi `:=` và chứng minh. Một chứng minh bắt đầu bằng `by` là một danh sách các tactic, như trong F1. Chứng minh thứ nhất là một tactic, `decide`, tactic này tính cả hai vế. Chứng minh thứ hai là phép quy nạp của Chương 7 của F1, từng dòng một. Ở bước quy nạp, `Finset.sum_range_succ` tách số hạng cuối ra khỏi tổng, `← oddSum` gộp phần còn lại trở về `oddSum k`, và `ih` thay nó bằng `k ^ 2`. Sau đó `ring` chứng minh $k^2 + (2k + 1) = (k + 1)^2$.

Lean kiểm tra mỗi chứng minh khi nó đọc chứng minh đó. Nếu chứng minh sai, tên `oddSum_eq` vẫn được tạo, nhưng kèm một lỗi (@sec:ide-errors). Bây giờ hãy hỏi Lean về các kết quả.

```lean
#check oddSum_eq
#check @Nat.add_comm
#print oddSum
```

Các câu trả lời ở dưới đây. Hai dòng đầu là các phát biểu, còn dòng cuối là định nghĩa như Lean lưu nó, với `fun n =>` cho “hàm đưa `n` tới”.

```text
oddSum_eq (n : ℕ) : oddSum n = n ^ 2
Nat.add_comm : ∀ (n m : ℕ), n + m = m + n
def oddSum : ℕ → ℕ :=
fun n => ∑ i ∈ Finset.range n, (2 * i + 1)
```

Dấu `@` trước một tên yêu cầu `#check` hiển thị phát biểu đầy đủ, với mỗi biến sau `∀`. Tên `Nat.add_comm` gồm hai phần: `Nat` là một không gian tên, và `add_comm` là tên bên trong nó. Chương 5 nói các tên của Mathlib được tạo ra như thế nào.

## Gõ các ký hiệu

Các tệp Lean dùng nhiều ký hiệu không có trên bàn phím: `ℕ`, `→`, `∀`, `≤`. Trong VS Code và trong trình soạn thảo web, bạn gõ một dấu gạch chéo ngược và một từ ngắn, và trình soạn thảo đặt ký hiệu vào chỗ của chúng khi bạn gõ một dấu cách. Vậy `\N` cho `ℕ`, và `\to` cho `→`. @fig:ide-unicode liệt kê hai mươi ký hiệu mà cuốn sách này dùng nhiều nhất.

::: figure fig:ide-unicode {fig=f4-ide-unicode width=1.0}
Hai mươi ký hiệu của Lean và các chữ viết tắt để gõ chúng, chia thành bốn nhóm. Hãy gõ dấu gạch chéo ngược, các chữ cái rồi một dấu cách. Một số ký hiệu có nhiều hơn một chữ viết tắt; bảng cho một chữ viết tắt dễ nhớ.
:::

Bạn không phải học thuộc bảng. Hãy giữ chuột trên một ký hiệu trong một tệp, và trình soạn thảo cho thấy cách gõ nó. Một số ký hiệu cũng có một dạng bằng chữ thường: `->` cho `→`, `<=` cho `≤`, và `=>` cho `↦` sau `fun`. Chính Mathlib dùng các ký hiệu, và cuốn sách này cũng vậy.

::: example ex:ide-ascii (Cùng một phát biểu ở hai dạng)
Hai dòng dưới đây phát biểu cùng một sự kiện, một lần với ký hiệu và một lần với chữ thường cho mũi tên và thứ tự. Lean đọc hai dòng theo cùng một cách.

```lean
example (f : ℕ → ℕ) (h : ∀ n, f n ≤ f (n + 1)) : f 0 ≤ f 1 := h 0
example (f : ℕ -> ℕ) (h : ∀ n, f n <= f (n + 1)) : f 0 <= f 1 := h 0
```

Chứng minh `h 0` không phải là một chứng minh bằng tactic. Nó áp dụng giả thiết `h`, giả thiết đúng với mỗi `n`, cho số `0`. Chương 2 giải thích vì sao đây là một chứng minh.
:::

::: check chk:ide-file
1. `#eval (3 : ℕ) - 5 + 5` in ra gì, và `#eval (3 : ℤ) - 5 + 5` in ra gì?
2. Những lệnh nào của mục này thêm một tên vào tệp, và những lệnh nào chỉ đặt một câu hỏi?
3. Bạn gõ `∀ x ∈ s, x ≤ 3` như thế nào?
:::
