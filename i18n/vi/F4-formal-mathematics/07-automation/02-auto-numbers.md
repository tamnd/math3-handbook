---
title: Các số
source: content/F4-formal-mathematics/07-automation/02-auto-numbers.md
source_hash: "9546be96"
translator: agent
reviewed_by: ""
---

Một chứng minh trên giấy nói “vì $2^{10} = 1024$” hay “vì 97 là số nguyên tố” rồi đi tiếp. Trong Lean, một chữ số như `1024` là một hạng thức như mọi hạng thức khác, và một phương trình giữa các chữ số cần một chứng minh. Mục này đưa ra các tactic tính ra những chứng minh như vậy, và `omega`, tactic quyết định số học tuyến tính trên các số nguyên.

## norm_num

Tactic `norm_num` tính giá trị các biểu thức được dựng từ các chữ số bằng các phép toán số học, trong bất kỳ kiểu nào mà chúng có nghĩa:

```lean
example : (2 : ℝ) ^ 10 = 1024 := by norm_num
example : (3 : ℚ) / 4 + 1 / 4 = 1 := by norm_num
example : (17 : ℤ) ∣ 289 := by norm_num
example : Nat.Prime 97 := by norm_num
example : ¬ Nat.Prime 91 := by norm_num
```

Nó chứng minh mỗi bước tính toán bằng một bổ đề, và nó tính với các chữ số theo cách máy lưu chúng, chứ không như các phần tử kế tiếp của số không. Nhân có các phép toán dựng sẵn nhanh trên các chữ số này, nên việc kiểm tra chứng minh cũng nhanh. Mathlib thêm các phần mở rộng cho nhiều hàm hơn. Với `Nat.Prime`, phần mở rộng tính ước nhỏ nhất lớn hơn 1 của số đó, kèm một chứng minh. Số đó là số nguyên tố khi ước này chính là số đó. Với $91 = 7 \cdot 13$, ước đó là 7. Với phần mở rộng này, `norm_num` đã chứng minh được 1 000 003 là số nguyên tố trên máy chủ của cuốn sách này, trong giới hạn 1000 heartbeat, thước đo khối lượng công việc ở Mục 7.6.

`norm_num` cũng chạy `simp` với tập simp, nên nó đóng được nhiều mục tiêu trộn lẫn chữ số và biến, như `x + 0 * 3 = x`. Hãy dùng `norm_num [h]` để cho nó thêm bổ đề, như với `simp`.

## decide

Mục 4.7 đã gặp lớp `Decidable`. Một thể hiện của `Decidable p` là một thuật toán trả về một chứng minh của `p` hoặc một chứng minh của `¬ p`. Tactic `decide` chạy thuật toán này trong nhân. Khi câu trả lời là “đúng”, chứng minh của `p` là kết quả:

```lean
example : 2 ^ 10 = 1024 := by decide
example : ∀ n < 10, n * n < 100 := by decide
example : Nat.Prime 97 := by decide
```

Mục tiêu thứ hai lượng hóa trên một khoảng bị chặn, và thể hiện kiểm tra lần lượt mười trường hợp. Nhân tính toán bằng cách mở các định nghĩa, việc này chậm, và `decide` dừng lại ở một giới hạn. Với `Nat.Prime 1009`, nó thất bại với `maximum recursion depth has been reached`. Biến thể `decide +kernel` bỏ qua lần tính giá trị đầu tiên của bộ elaborator và hỏi thẳng nhân; nó đã chứng minh được `Nat.Prime 1009` mà không vướng giới hạn. Với các số lớn, `norm_num` là công cụ tốt hơn.

`decide` cần một mục tiêu không có biến tự do, và một thể hiện quyết định được. Một mục tiêu có một biến tự do kiểu `ℝ` không có cả hai thứ đó:

```text
example (x : ℝ) : x ^ 2 = 4 → x = 2 := by decide
error: Expected type must not contain free variables
  x ^ 2 = 4 → x = 2
```

Hai tactic này cho thấy hai ý tưởng của tự động hóa. `norm_num` dựng một chứng minh từng bước từ các bổ đề. `decide` chạy một thuật toán mà tính đúng đắn của nó là một định lý, và nhân tin vào kết quả vì nó có định lý đó. Định nghĩa sau bao quát ý tưởng thứ hai.

::: definition def:auto-decision-procedure (Thủ tục quyết định) {lean="none: a notion about algorithms and classes of statements, not one declaration"}
Một **thủ tục quyết định** cho một lớp phát biểu là một thuật toán nhận một phát biểu của lớp, dừng lại sau hữu hạn bước, và trả lời “đúng” khi và chỉ khi phát biểu đó đúng. Trong Lean, một thủ tục quyết định là một tactic cũng trả về một chứng minh khi nó trả lời “đúng”.
:::

## omega

Tactic `omega` quyết định số học tuyến tính trên `ℕ` và `ℤ`. Các mục tiêu và giả thiết của nó là các phương trình, bất đẳng thức và quan hệ chia hết cho hằng số, giữa các biểu thức tuyến tính theo các biến nguyên. Một biểu thức tuyến tính là một tổng của các hằng số nhân với các biến. `omega` cũng biết `/` và `%` cho một hằng số, và phép trừ của `ℕ`, phép trừ này dừng lại ở số không:

```lean
example (n : ℕ) (h : n % 2 = 1) : (n + 1) % 2 = 0 := by omega
example (a b : ℕ) (h : a ≤ b) : b - a + a = b := by omega
example (a b : ℕ) (h : a - b = 3) : a = b + 3 := by omega
example (x y : ℤ) (h1 : 2 * x + 3 * y = 7) (h2 : x - y = 1) : x = 2 := by omega
example (x : ℤ) (h : 3 * x = 5) : False := by omega
```

Mục tiêu cuối sai trên `ℚ`, nơi $x = 5/3$, nhưng đúng trên `ℤ`, và `omega` biết sự khác biệt đó. Với một phép trừ `b - a` trong `ℕ`, `omega` tách thành các trường hợp $a \le b$ và $b < a$, trong đó `b - a` là $b - a$ hoặc $0$.

Khi `omega` thất bại, nó in ra các giá trị của biến thỏa mãn các giả thiết mà nó đọc được nhưng không thỏa mãn mục tiêu. Mỗi tích của hai biến, hay hạng thức khác không tuyến tính, là một nguyên tử đối với `omega`: một biến mới mà nó không biết gì về nó. Ở đây nó đọc `a * b` như một nguyên tử như vậy:

```text
example (a b : ℕ) (h : a * b = 6) : a ≤ 6 := by omega
error: omega could not prove the goal:
a possible counterexample may satisfy the constraints
  c ≥ 7
where
 c := ↑a
```

Trên `ℝ`, `omega` không đọc được gì cả và nói `No usable constraints found`. Với các số thực, hãy dùng `linarith` của Mục 7.4.

Số học tuyến tính trên các số nguyên có một thủ tục quyết định. Đây là một định lý cũ của logic.

::: proposition prop:auto-presburger (Presburger) {lean="none: a theorem about a first-order theory; its proof by quantifier elimination belongs to F8"}
Có một thủ tục quyết định cho các phát biểu bậc nhất về các số nguyên được dựng từ các biến, các hằng số $0$ và $1$, phép cộng, thứ tự $<$ và các phép nối logic cùng các lượng từ. Không được phép nhân hai biến với nhau.
:::

Presburger chứng minh điều này năm 1929 bằng cách khử các lượng từ, từng cái một [@presburger1929]. Khi có phép nhân, không tồn tại thủ tục quyết định nào, theo định lý bất toàn mà F2 phát biểu và F5 chứng minh. `omega` xử lý các phát biểu không có lượng từ bên trong, là loại thường gặp trong các chứng minh. Mục 7.6 cho thấy `omega` của Lean hiện chưa quyết định được ngay cả tất cả các phát biểu này.

## Ép kiểu

Số `n : ℕ` và số `(n : ℤ)` là hai hạng thức khác nhau. Số thứ hai là phép ép kiểu của `n` sang `ℤ`, được viết là `↑n` khi hiển thị mục tiêu. Một chứng minh thường đi qua lại giữa `ℕ`, `ℤ`, `ℚ` và `ℝ`, và các phép ép kiểu cản đường các tactic khác. Tactic `push_cast` đẩy các phép ép kiểu vào trong bằng các bổ đề như `Nat.cast_add`, để phép ép kiểu nằm trên các biến:

```lean
example (n : ℕ) : ((n + 1 : ℕ) : ℤ) = (n : ℤ) + 1 := by push_cast; ring
```

Tactic `norm_cast` đẩy chúng ra ngoài, còn `exact_mod_cast h` đóng một mục tiêu bằng một giả thiết `h` chỉ khác nó ở các phép ép kiểu:

```lean
example (a b : ℕ) (h : (a : ℤ) + 2 = b) : a + 2 = b := by exact_mod_cast h
example (a b : ℕ) (h : a + 2 = b) : (a : ℝ) + 2 = b := by exact_mod_cast h
```

Một phép ép kiểu từ `ℕ` sang `ℤ` giữ nguyên phép cộng và phép nhân. Phép trừ thì khác: `((5 - 7 : ℕ) : ℤ)` là $0$, chứ không phải $-2$. Vậy `push_cast` chỉ đẩy một phép ép kiểu vào trong `a - b` khi nó chứng minh được $b \le a$. Hãy cho nó giả thiết đó, hoặc dùng `omega`, tactic biết quy tắc của phép trừ các số tự nhiên:

```lean
example (a b : ℕ) (h : b ≤ a) : ((a - b : ℕ) : ℤ) = (a : ℤ) - (b : ℤ) := by push_cast [h]; ring
example (a b : ℕ) (h : b ≤ a) : ((a - b : ℕ) : ℤ) = (a : ℤ) - (b : ℤ) := by omega
```

Không có `[h]`, `push_cast` để nguyên phép ép kiểu trên `a - b`, và khi đó `ring` thất bại trên mục tiêu `↑(a - b) = ↑a - ↑b`.

::: check chk:auto-numbers
1. Vì sao `decide` chứng minh được `Nat.Prime 97` nhưng dừng lại ở `Nat.Prime 1009`, trong khi `norm_num` chứng minh được cả hai?
2. `omega` có chứng minh được `∀ x : ℤ, 2 * x ≠ 1` không? Nó có chứng minh được `(x : ℤ) * x ≥ 0` không? Vì sao?
3. `((a - b : ℕ) : ℤ) = (a : ℤ) - (b : ℤ)` có đúng với mọi `a b : ℕ` không?
:::
