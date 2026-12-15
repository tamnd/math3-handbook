---
title: Những gì tự động hóa không làm
source: content/F4-formal-mathematics/07-automation/06-auto-limits.md
source_hash: "3e755510"
translator: agent
reviewed_by: ""
---

Mỗi tactic của chương này giải một lớp bài toán, và mỗi tactic có một giới hạn. Một số giới hạn đến từ toán học: không chương trình nào quyết định được mọi mệnh đề. Những giới hạn khác đến từ thời gian và từ cách các chứng minh thay đổi khi Mathlib thay đổi. Mục này cho thấy các giới hạn, và việc cần làm ở mỗi giới hạn.

## Không tactic nào quyết định được mọi thứ

Các lớp của Mục 7.2 đến 7.4 quyết định được: các phương trình của vành giao hoán, số học tuyến tính trên các trường sắp thứ tự, số học Presburger. Số học có phép nhân thì không, và logic bậc nhất nói chung cũng không. Vì vậy không tactic nào chứng minh được mọi mệnh đề đúng, và các tactic tìm kiếm của Mục 7.5 phải dừng ở đâu đó. Khi chúng dừng, mệnh đề vẫn có thể đúng.

Một tactic cũng có thể không đầy đủ ngay trong lớp của chính nó. Tài liệu của `omega` tại phiên bản cố định nói rằng nó “chưa phải là một thủ tục quyết định đầy đủ (không có các bóng ”tối“ hay ”xám“)”. Đây là một hệ cho thấy khoảng trống đó. Nó xuất hiện trong tài liệu của `grind`:

```text
example (x y : ℤ) (h1 : 27 ≤ 11 * x + 13 * y) (h2 : 11 * x + 13 * y ≤ 45)
    (h3 : -10 ≤ 7 * x - 9 * y) (h4 : 7 * x - 9 * y ≤ 4) : False := by omega
error: omega could not prove the goal:
a possible counterexample may satisfy the constraints
  -10 ≤ 7*a - 9*b ≤ 4
  27 ≤ 11*a + 13*b ≤ 45
where
 a := x
 b := y
```

Hệ có nghiệm hữu tỉ $x = y = 3/2$, nên `linarith` cũng thất bại, trên `ℤ` và trên `ℚ`. Nhưng nó không có nghiệm nguyên. Phép khử của Mục 7.4 tính bóng thực: hình chiếu của tập các nghiệm hữu tỉ. Trên các số nguyên, một điểm của bóng thực không nhất thiết nâng lên được thành một điểm nguyên. Bóng tối của phép kiểm tra Omega của Pugh [@pugh1991] là một tập nhỏ hơn mà các điểm nguyên của nó luôn nâng lên được. Khi bóng tối không có điểm nguyên nào còn bóng thực thì có, phép kiểm tra Omega tìm kiếm phần còn lại, tức bóng xám. `omega` của Lean dừng trước các bước này và báo một phản ví dụ có thể có. `grind` chứng minh được mục tiêu:

```lean
example (x y : ℤ) (h1 : 27 ≤ 11 * x + 13 * y) (h2 : 11 * x + 13 * y ≤ 45)
    (h3 : -10 ≤ 7 * x - 9 * y) (h4 : 7 * x - 9 * y ≤ 4) : False := by grind
```

## Các nguyên tử

Phần lớn các thất bại trong thực tế có một nguyên nhân đơn giản hơn: tactic coi một phần của mục tiêu là một nguyên tử. Với `linarith`, `Real.log x` là một nguyên tử, nên nó không chứng minh được $\ln x \le x - 1$. Đưa cho nó bổ đề, và nó chứng minh được:

```lean
example (x : ℝ) (h : 0 < x) : Real.log x ≤ x - 1 := by
  have := Real.log_le_sub_one_of_pos h
  linarith
```

Với `omega`, `2 ^ n` là một nguyên tử, nên nó không chứng minh được $2n \le 2^n$ với $n \ge 2$. Ở đây phép quy nạp cho bước mà `omega` thiếu:

```lean
example (n : ℕ) (h : 2 ≤ n) : 2 * n ≤ 2 ^ n := by
  induction n, h using Nat.le_induction with
  | base => norm_num
  | succ k hk ih => rw [pow_succ]; omega
```

Trong bước quy nạp, mục tiêu là $2(k + 1) \le 2^k \cdot 2$ với giả thiết $2k \le 2^k$. Với `omega`, điều này tuyến tính theo nguyên tử $2^k$, và nó suy ra được. Hãy đọc thông báo lỗi của một tactic thất bại để tìm các nguyên tử của nó: `omega` liệt kê chúng sau `where`, còn `linarith` cho thấy các giả thiết mà nó đã dùng.

## Thời gian

Một tactic chạy quá lâu sẽ dừng ở một giới hạn. Lean đếm công việc elaboration bằng heartbeat, một thước đo bộ nhớ được cấp phát. Số đếm như nhau trên mọi máy, nên một chứng minh qua được trên một máy thì qua được trên mọi máy. Tùy chọn `maxHeartbeats` đặt giới hạn cho mỗi khai báo, tính bằng nghìn; mặc định là 200 000. Với một giới hạn nhỏ, `ring` dừng trên $(a + b + c)^8$:

```text
set_option maxHeartbeats 200 in
example (a b c : ℝ) : (a + b + c) ^ 8 = (c + b + a) ^ 8 := by ring
error: (deterministic) timeout at `«Mathlib.Tactic.Ring.Common.evalMulProd»`, maximum number of heartbeats (200) has been reached

Note: Use `set_option maxHeartbeats <num>` to set the limit.

Hint: Additional diagnostic information may be available using the `set_option diagnostics true` command.
```

@fig:auto-timing cho thấy thời gian của bốn tactic trên bốn họ mục tiêu có kích thước $n$ tăng dần, đo trên máy chủ của cuốn sách này. `ring` chứng minh $(a + b + c)^n = (c + b + a)^n$; dạng chuẩn tắc có $(n + 1)(n + 2)/2$ đơn thức, và các hệ số của chúng cũng tăng. `linarith` chứng minh $x_0 < x_n$ từ dãy $x_0 < x_1 < \dots < x_n$, `omega` chứng minh $x_0 + n \le x_n$ từ cùng dãy đó trên `ℤ`, và `grind` lại chứng minh mục tiêu thứ nhất.

::: figure fig:auto-timing {fig=f4-auto-timing width=0.9}
Thời gian của bốn tactic trên các mục tiêu kích thước $n$, theo thang logarit, lấy giá trị nhỏ nhất trong ba lần chạy. `ring` khai triển $(a + b + c)^n$, và thời gian của nó tăng khoảng 70 lần từ $n = 2$ đến $n = 16$. Ba tactic còn lại chứng minh một dãy $n$ bất đẳng thức, và thời gian của chúng đều dưới một phần tư giây.
:::

Thời gian của `ring` tăng theo kích thước của dạng chuẩn tắc, và tại $n = 16$ nó cần 10 giây. Một chứng minh mất vài giây cho một bước là một lời cảnh báo. Thường thì một bài toán nhỏ hơn sẽ giúp được: ở đây, `congr 1` đưa mục tiêu về $a + b + c = c + b + a$, và `ring` chứng minh điều đó ngay lập tức. Nếu một bước chậm, hãy tìm xem tactic nào chậm, và đưa cho nó một bài toán nhỏ hơn.

## Chứng minh dễ vỡ

Một chứng minh là dễ vỡ khi một thay đổi nhỏ ở chỗ khác làm hỏng nó. Tự động hóa gây ra hai kiểu dễ vỡ.

Kiểu thứ nhất là một lời gọi `simp` ở giữa một chứng minh. Mục tiêu mà `simp` để lại phụ thuộc vào tập simp, và tập simp thay đổi cùng Mathlib. Bước tiếp theo, được viết cho mục tiêu cũ, khi đó thất bại. Mathlib có một linter cho những lời gọi như vậy, và quy tắc của nó là quy tắc của Mục 7.1: ở giữa một chứng minh, hãy dùng `simp only [...]`, lấy từ `simp?`, hoặc `simpa`, tactic phải đóng mục tiêu. Điều tương tự đúng với `aesop?` và `grind?`, mà các kịch bản của chúng không phụ thuộc vào những tập quy tắc hay thay đổi.

Kiểu thứ hai là một bước chạy được nhờ may mắn, như `linarith` với nhiều giả thiết trong ngữ cảnh, khi nó tìm được một chứng chỉ mà bạn không biết. Khi một giả thiết bị đổi tên hoặc bị xóa, bước đó hỏng, và thông báo không nói vì sao. Hãy gọi tên các sự kiện quan trọng, với `linarith [h1, h2]` hoặc `linarith only [h1, h2]`, và chứng minh sẽ nói rõ nó dùng những gì.

## Khi nào nên viết các bước

Tự động hóa tốt nhất cho các bước thường lệ, nơi người đọc chứng minh trên giấy cũng nói “bằng tính toán”. Hãy tự viết các bước khi:

- bước đó là ý tưởng của chứng minh. Một chứng minh mà bước chính là `nlinarith [sq_nonneg (a - b), sq_nonneg (a + b)]` giấu ý tưởng trong các gợi ý;
- tactic chậm, như ở trên;
- tactic thất bại, và thất bại đó cho thấy một sự kiện còn thiếu. Hãy chứng minh sự kiện đó thành một bổ đề, như ở Mục 6.5, rồi gọi tactic cùng với nó;
- chứng minh cần vẫn chạy được sau lần cập nhật Mathlib tiếp theo.

Một chứng minh tốt trong Lean đọc giống một chứng minh tốt trên giấy: các bước chính được viết ra, còn các bước thường lệ được để cho `simp`, `ring`, `linarith` và các bạn của chúng.

::: check chk:auto-limits
1. Một tactic thất bại trên mục tiêu của bạn. Hãy nêu ba lý do khác nhau, và nói cách bạn tìm ra lý do nào đúng.
2. Vì sao giới hạn thời gian được đếm bằng heartbeat mà không bằng giây?
3. Viết lại chứng minh `by simp; exact h` của `a + 0 = b`, với `h : a = b`, sao cho nó không phụ thuộc vào tập simp.
:::
