---
title: Đoán và kiểm tra
source: content/F4-formal-mathematics/06-lemma-search/01-srch-guess.md
source_hash: "5afd3af5"
translator: agent
reviewed_by: ""
---

Cách tìm nhanh nhất là một lời đoán tốt. Các quy ước đặt tên của Mục 5.5 tạo một tên từ một phát biểu, nên bạn có thể viết một tên, hỏi Lean xem nó có tồn tại không, và sửa nó theo câu trả lời. Mỗi lần thử tốn một giây.

## Một lời đoán, sai rồi đúng

Giả sử một chứng minh cần bất đẳng thức $\ln x \le x - 1$ với $x > 0$, là phần 4 của @prop:log-rules. Trong Lean hàm lôgarit là `Real.log`, nên bổ đề nằm trong không gian tên `Real`. Kết luận là `Real.log x ≤ x - 1`, và các từ của nó là `log`, `le`, `sub` và `one`. Vậy lời đoán đầu tiên là `Real.log_le_sub_one`.

```text
#check Real.log_le_sub_one
```

```text
error: Unknown constant `Real.log_le_sub_one`
```

Lời đoán đã bỏ sót giả thiết $0 < x$. Trong Lean, `Real.log x` có một giá trị với mọi số thực $x$: nó là $\ln |x|$ với $x \ne 0$, và là $0$ với $x = 0$. Tại $x = -1$ vế trái là $0$ và vế phải là $-2$, nên bất đẳng thức sai nếu không có giả thiết. Theo các quy ước, tên của bổ đề khi đó kết thúc bằng `_of_pos`.

```lean
#check Real.log_le_sub_one_of_pos
#check @Real.log_le_sub_one_of_pos
```

```text
Real.log_le_sub_one_of_pos {x : ℝ} (hx : 0 < x) : Real.log x ≤ x - 1
@Real.log_le_sub_one_of_pos : ∀ {x : ℝ}, 0 < x → Real.log x ≤ x - 1
```

Dạng thứ nhất in ra phát biểu cùng tên của các giả thiết. Dạng thứ hai, với `@`, in ra kiểu của hằng với mọi đối số của nó, kể cả đối số ẩn `x` trong dấu ngoặc nhọn. Bạn cần dạng thứ hai khi muốn tự tay cho các đối số ẩn, như trong `Real.log_le_sub_one_of_pos (x := 3) three_pos`.

## Các tên đi theo họ

Khi một tên tồn tại, các tên lân cận của nó cũng thường tồn tại, chỉ khác một từ. Bất đẳng thức chặt $\ln x < x - 1$ đúng với $x > 0$ và $x \ne 1$, và tên đi theo: `lt` thay cho `le`, và thêm một giả thiết.

```lean
#check Real.log_lt_sub_one_of_pos
```

```text
Real.log_lt_sub_one_of_pos {x : ℝ} (hx1 : 0 < x) (hx2 : x ≠ 1) : Real.log x < x - 1
```

Các giả thiết đi theo thứ tự của phát biểu, nên tên đọc là `_of_pos` và dừng ở đó: giả thiết thứ hai $x \ne 1$ không có trong tên. Nhiều tên bỏ đi các giả thiết đã rõ từ ngữ cảnh, như Mục 5.5 đã nói. Vậy một lời đoán thất bại có thể đúng trừ phần đuôi. Hãy thử tên không có phần `_of_` cuối cùng, và có phần đó.

## Trình soạn thảo giúp bạn

Trình soạn thảo cho thêm ba cách kiểm tra, mỗi cách nhanh hơn một dòng `#check`.

- **Tự động hoàn thành.** Gõ phần đầu của một tên, chẳng hạn `Real.log_le`, và trình soạn thảo hiện một danh sách các tên chứa các chữ này, mỗi tên kèm kiểu của nó. Nhấn mũi tên lên và xuống để đọc danh sách. Danh sách lấy từ các import của tệp, nên nó cho thấy đúng các tên bạn dùng được.
- **Rê chuột.** Đặt chuột lên một tên trong tệp. Một ô hiện ra cho thấy kiểu của nó và chuỗi tài liệu của nó, là lời chú thích mà các tác giả Mathlib viết phía trên nó.
- **Đi tới định nghĩa.** Nhấn F12 trên một tên, hoặc bấm vào nó trong khi giữ phím Ctrl. Trình soạn thảo mở tệp Mathlib khai báo tên đó, tại dòng khai báo. Các bổ đề nằm cạnh nó thường là những bổ đề bạn cần tiếp theo.

Cách kiểm tra thứ ba cũng cho bạn biết mô-đun. Hàm `F4.moduleOf` của Mục 5.2 cho cùng câu trả lời ngay trong tệp: `Mathlib.Analysis.SpecialFunctions.Log.Basic`. Tệp `Mathlib/Analysis/SpecialFunctions/Log/Basic.lean` chứa các sự kiện cơ bản về hàm lôgarit. Đọc nó một lần từ đầu đến cuối là một khoản đầu tư tốt khi bạn làm việc với lôgarit.

## Khi nào thôi đoán

Hãy đoán hai hoặc ba lần, không hơn. Lời đoán thứ tư chậm hơn `exact?`, là tactic thử mọi tên trong thư viện. Cũng hãy kiểm tra xem một lời đoán nói gì, chứ không chỉ kiểm tra rằng nó tồn tại: kiểu của các biến, các giả thiết, và chiều của bất đẳng thức. Lần nào cũng hãy đọc phát biểu.

::: check chk:srch-guess
1. Hãy đoán tên của bổ đề $e^{\ln x} = x$ với $x > 0$, và kiểm tra nó bằng `#check`.
2. Hãy tự tay cho đối số ẩn của `Real.log_le_sub_one_of_pos` để chứng minh $\ln 3 \le 2$, với `(x := 3)`.
3. Một lời đoán cho ra `Unknown constant`. Hãy nêu hai thay đổi của lời đoán mà bạn thử tiếp theo.
:::
