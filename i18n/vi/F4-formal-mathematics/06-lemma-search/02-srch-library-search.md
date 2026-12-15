---
title: exact?, apply? và rw?
source: content/F4-formal-mathematics/06-lemma-search/02-srch-library-search.md
source_hash: "4fec6d65"
translator: agent
reviewed_by: ""
---

Khi một lời đoán thất bại, hãy để Lean tìm. Các tactic `exact?`, `apply?` và `rw?` lần lượt thử các khai báo của thư viện với mục tiêu. Mục này nói chúng tìm gì, chúng in ra gì và chúng tốn bao nhiêu.

## exact? in ra gì

Hãy viết `exact?` vào chỗ của một bước chứng minh. Đây là bốn mục tiêu. Ba mục tiêu đầu cho các câu trả lời sau trên máy chủ của cuốn sách này.

```lean
example (a b c : ℝ) (h : a ≤ b) : a + c ≤ b + c := by exact?
example (p : ℕ) (hp : p.Prime) (h2 : p ≠ 2) : Odd p := by exact?
example (x : ℝ) (hx : 0 < x) (h1 : x ≠ 1) : Real.log x < x - 1 := by exact?
```

```text
Try this:
  [apply] exact add_le_add_left h c
Try this:
  [apply] exact Nat.Prime.odd_of_ne_two hp h2
Try this:
  [apply] exact Real.log_lt_sub_one_of_pos hx h1
```

Mục tiêu thứ tư cho một câu trả lời và một cảnh báo:

```text
example (n : ℕ) (h : 2 ≤ n) : n < 2 ^ n := by exact?
```

```text
Try this:
  [apply] exact Nat.lt_two_pow_self
warning: Variable name `h` is not explicitly referenced.
```

@fig:srch-exact-output cho thấy câu trả lời thứ nhất như trình soạn thảo hiển thị. Mỗi câu trả lời là một dòng của chứng minh. Hãy bấm vào nó, hoặc chép nó, vào chỗ của `exact?`. Câu trả lời cuối cùng không dùng giả thiết `h`: việc tìm kiếm đã tìm ra một bổ đề mạnh hơn, $n < 2^n$ với mọi $n$, và khi đó linter cho các biến không dùng đến cảnh báo rằng `h` là không cần thiết.

::: figure fig:srch-exact-output {fig=f4-srch-exact-output width=0.9}
Trình soạn thảo và khung infoview sau `exact?`. Mục tiêu nằm trong khung infoview, ứng với vị trí con trỏ. Sau thông báo `Try this:` là dòng chứng minh mà việc tìm kiếm tìm ra, và một cú bấm vào `[apply]` đặt dòng này vào tệp thay cho `exact?`.
:::

::: definition def:srch-library-search (Tìm kiếm thư viện) {lean="none: a procedure of the elaborator, not a declaration"}
Một **tìm kiếm thư viện** cho một mục tiêu $G$ với các giả thiết $\Gamma$ thử mỗi khai báo $c$ trong phạm vi có kiểu dạng $\forall x_1 \ldots x_n, C$. Nó thay các biến $x_i$ bằng các ẩn và thử hợp nhất $C$ với $G$. Khi việc này thành công, nó thử đóng mỗi giả thiết còn lại của $c$ từ $\Gamma$. Tactic `exact?` thành công khi một khai báo đóng được tất cả các giả thiết đó, còn `apply?` liệt kê các khai báo có kết luận hợp nhất được với $G$.
:::

## Việc tìm kiếm hoạt động thế nào

Thử từng định lý trong 270 000 định lý của Mathlib, mỗi lần với một phép hợp nhất đầy đủ, sẽ mất hàng giờ. Việc tìm kiếm trong mã nguồn Lean [@lean2026librarysearch] làm điều đó trong ba bước.

1. **Chỉ mục.** Ở lần gọi đầu tiên trong một tiến trình, việc tìm kiếm đọc kết luận của mỗi khai báo được import và đặt nó vào một cây được đánh chỉ mục theo các ký hiệu đầu của kết luận, gọi là cây phân biệt. Một bổ đề có `↔` được đưa vào ba lần: một lần như nó vốn có, và một lần cho mỗi chiều. Các tên lỗi thời bị bỏ ra.
2. **Các ứng viên.** Các ký hiệu đầu của mục tiêu chọn ra từ cây các khai báo có kết luận có thể khớp. Với `a + c ≤ b + c`, đó là các bổ đề có kết luận dạng `_ + _ ≤ _ + _`, `_ ≤ _`, và vài dạng nữa. Có hàng trăm ứng viên, không phải hàng trăm nghìn.
3. **Phép thử.** Với mỗi ứng viên, việc tìm kiếm hợp nhất kết luận với mục tiêu, như trong @fig:srch-unify. Các mục tiêu mới là các giả thiết của bổ đề. Việc tìm kiếm đóng chúng từ ngữ cảnh, bằng cách lại áp dụng các bổ đề tới độ sâu 6. Nó cũng thử mục tiêu với hai vế đổi chỗ cho nhau.

::: figure fig:srch-unify {fig=f4-srch-unify width=1.0}
Kết luận của `add_le_add_left` được hợp nhất với mục tiêu `a + c ≤ b + c`. Các ẩn `?b`, `?c` và `?a` của bổ đề nhận các giá trị `a`, `b` và `c` của mục tiêu. Giả thiết của bổ đề trở thành mục tiêu mới `a ≤ b`, và giả thiết `h` đóng mục tiêu này.
:::

Các bước này giải thích `exact?` làm được gì và không làm được gì. Nó tìm một bổ đề có kết luận là mục tiêu, sai khác ở giá trị của các ẩn. Nó không kết hợp hai bổ đề ngang hàng nhau, nó không viết lại mục tiêu, và nó không tách mục tiêu. Vậy nó thất bại trên một mục tiêu cần hai bước:

```text
example (a b : ℕ) (h : a < b) : a ^ 2 + 1 < b ^ 2 + 1 := by exact?
```

```text
error: `exact?` could not close the goal. Try `apply?` to see partial suggestions.
```

Với `exact? using h`, việc tìm kiếm chỉ giữ lại các câu trả lời có dùng `h`. Điều này có ích khi một bổ đề mạnh hơn đóng mục tiêu theo một cách mà bạn không muốn.

## apply? và rw?

Tactic `apply?` in ra các ứng viên của bước 3 hợp nhất được với mục tiêu, kể cả khi các giả thiết của chúng vẫn còn mở. Trên mục tiêu ở trên, nó in ra 388 gợi ý trên máy chủ. Hai gợi ý đầu tiên là:

```text
Try this:
  [apply] refine Nat.add_lt_add ?_ ?_
  -- Remaining subgoals:
  -- ⊢ a ^ 2 < b ^ 2
  -- ⊢ 1 < 1
Try this:
  [apply] refine Nat.add_lt_add_right ?_ 1
  -- Remaining subgoals:
  -- ⊢ a ^ 2 < b ^ 2
```

Gợi ý thứ nhất để lại mục tiêu `1 < 1`, là một mục tiêu sai. Việc tìm kiếm không kiểm tra xem các mục tiêu mới có chứng minh được không. Hãy đọc các mục tiêu còn lại của mỗi gợi ý, và chọn một gợi ý có các mục tiêu đúng và dễ hơn. Gợi ý thứ hai là tốt, và sau đó `Nat.pow_lt_pow_left h two_ne_zero` đóng `a ^ 2 < b ^ 2`.

Tactic `rw?` tìm một đẳng thức hoặc một `↔` có vế trái hoặc vế phải xuất hiện trong mục tiêu, và in ra các phép viết lại cùng mục tiêu sau mỗi phép.

```lean
example (a b : ℕ) : a * (b + 1) = a * b + a := by rw?
```

```text
Try this:
  [apply] rw [Nat.mul_add_one]
  -- no goals
```

Nhưng `rw?` thử mỗi hạng thức con của mục tiêu, kể cả một hạng thức nhỏ như số `1`. Trên mục tiêu `Real.log (1 + x) = Real.log (x + 1)`, các câu trả lời đầu tiên là `rw [Real.ext_cauchy_iff]`, biến cả hai vế thành các dãy Cauchy, và `rw [MonCat.one_of]`, viết lại `1` bằng một hằng của lý thuyết phạm trù. Bước bạn cần, `rw [add_comm]`, ngắn hơn bất kỳ câu trả lời nào trong số đó. Việc tìm kiếm thử mọi tên. Nó không biết tên nào là tự nhiên.

## Vì sao câu trả lời an toàn

Việc tìm kiếm chạy như một chương trình bên ngoài hạt nhân, và nó dùng các heuristic và một giới hạn thời gian. Điều này không làm chứng minh kém an toàn hơn.

::: proposition prop:srch-exact-question (Việc tìm kiếm không đòi hỏi thêm sự tin cậy) {lean="none: a statement about the tactic, not about a mathematical object"}
Nếu `exact?` đóng một mục tiêu, thì hạng thức chứng minh mà nó dựng là một hạng thức có kiểu là mục tiêu, và hạt nhân kiểm tra nó như kiểm tra mọi hạng thức khác. Một câu trả lời sai của việc tìm kiếm bị hạt nhân bác bỏ.
:::

::: proof
Việc tìm kiếm dựng một hạng thức $c\,t_1 \ldots t_n$ từ một khai báo $c$ và các hạng thức $t_i$ cho các đối số của nó, rồi gán nó cho mục tiêu, như tactic `exact` làm. Ở cuối khai báo, hạt nhân kiểm tra toàn bộ hạng thức với kiểu đã phát biểu (@def:tac-proof-kernel). Việc tìm kiếm là một chương trình đề xuất một hạng thức. Nó không thể thay đổi việc kiểm tra hạng thức.
:::

Vậy một lỗi trong việc tìm kiếm chỉ có thể làm nó thất bại hoặc làm nó chậm. Đây là lý do dòng được in ra là thứ đúng đắn để giữ lại: nó là một chứng minh hoàn toàn không phụ thuộc vào việc tìm kiếm.

## Một lần tìm kiếm tốn bao nhiêu

Lần `exact?` đầu tiên trong một tiến trình dựng chỉ mục của bước 1, và thời gian của nó tăng theo số khai báo được import. @fig:srch-cost cho thời gian trên máy chủ với mục tiêu `a + c ≤ b + c` trên `ℕ`, với các import có sáu kích thước.

::: figure fig:srch-cost {fig=f4-srch-cost width=0.85}
Thời gian kiểm tra một tệp trên máy chủ, theo số mô-đun mà tệp import. Chấm rỗng: tệp chỉ có import. Chấm đặc: cùng tệp đó với một `exact?` trên `a + c ≤ b + c`. Mỗi chấm là lần chạy nhanh hơn trong hai lần chạy.
:::

Với `import Mathlib.Order.Basic`, 1509 mô-đun, việc tìm kiếm thêm 5 giây vào một tệp vốn mất 6 giây. Với `import Mathlib`, 11 125 mô-đun, nó thêm 73 giây vào 25 giây. Máy chủ chạy các việc khác cùng lúc, nên hai lần chạy cùng một tệp có thể chênh nhau gấp đôi, nhưng xu hướng thì rõ ràng. Một lần tìm kiếm sau đó trong cùng tệp dùng cây của lần đầu. Trong các lần chạy của chúng tôi, nó mất từ 0.08 tới 2.6 giây (@exr:srch-time-imports).

Đừng để `exact?` trong một tệp đã hoàn chỉnh. Dòng mà nó in ra không tốn gì để kiểm tra, và nó không thay đổi khi thư viện lớn lên.

::: check chk:srch-library-search
1. Vì sao `exact?` tìm ra `Nat.lt_two_pow_self` cho mục tiêu `n < 2 ^ n` với giả thiết `2 ≤ n`?
2. `apply?` gợi ý một bổ đề để lại mục tiêu `1 < 1`. Điều này cho bạn biết gì về những gì `apply?` kiểm tra?
3. Một người bạn nói rằng `exact?` dùng các heuristic, nên các chứng minh của nó kém tin cậy hơn. Hãy trả lời bằng @prop:srch-exact-question.
:::
