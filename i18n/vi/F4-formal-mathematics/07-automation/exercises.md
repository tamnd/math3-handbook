---
title: Bài tập
source: content/F4-formal-mathematics/07-automation/exercises.md
source_hash: "8a7c0ada"
translator: agent
reviewed_by: ""
---

::: exercise exr:auto-one-tactic {level=1 lean=true}
Chứng minh mỗi mục tiêu bằng một tactic của chương này. Với mỗi mục tiêu, hãy nói bạn đã chọn tactic nào và vì sao.

```text
example (x : ℝ) : (x + 1) ^ 2 = x ^ 2 + 2 * x + 1 := sorry
example : (7 : ℝ) / 2 - 1 / 2 = 3 := sorry
example (n : ℕ) (h : n % 4 = 3) : n % 2 = 1 := sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := sorry
example (x : ℝ) : 0 < Real.exp x + x ^ 2 := sorry
example (p q : Prop) : p ∧ q → q ∧ p := sorry
example : Continuous (fun x : ℝ => Real.exp x * x) := sorry
example : Nat.Prime 101 := sorry
example (x : ℝ) (hx : x ≠ 0) : 1 / x * x = 1 := sorry
example (a b c : ℝ) (h : a ≤ b) : a + c ≤ b + c := sorry
```
:::

::: exercise exr:auto-simp-question {level=1 lean=true}
Trước khi chạy `simp?` trên các mục tiêu này, hãy đoán xem nó sẽ in ra những bổ đề nào. Rồi chạy nó và so sánh. Các biến là số tự nhiên, `xs` là một danh sách số tự nhiên và `s` là một tập hợp.

```text
example (xs : List ℕ) : xs ++ [] = xs := by simp?
example (a : ℕ) : (a * 1 + 0) ^ 1 = a := by simp?
example (n : ℕ) : 0 < n + 1 := by simp?
example {α : Type*} (s : Set α) : s ∩ s = s := by simp?
example (a b : ℕ) : ¬ (a ≠ b) ↔ a = b := by simp?
```
:::

::: exercise exr:auto-which-tactic {level=2 lean=true}
Với mỗi mục tiêu, hãy nói tactic nào trong `ring`, `linarith`, `omega` và `positivity` chứng minh được nó, kèm lý do cho mỗi câu trả lời. Rồi kiểm tra câu trả lời của bạn trong Lean. Với mục tiêu mà không tactic nào trong số đó chứng minh được, hãy tìm một tactic chứng minh được nó.

```text
(a b : ℝ) : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2
(x y : ℝ) (h : x ≤ y) : 2 * x ≤ x + y
(n : ℕ) : n - 3 ≤ n
(x y : ℝ) : 0 ≤ x ^ 2 + y ^ 2
(n : ℤ) : n % 2 = 0 ∨ n % 2 = 1
(x : ℤ) (h : x < 3) : x ≤ 2
(n : ℕ) : 0 < 2 ^ n
(a : ℝ) : a / 2 + a / 2 = a
(x : ℝ) : 0 ≤ x ^ 2 - 2 * x + 1
(n : ℕ) : n * 0 + 5 = 5
```
:::

::: exercise exr:auto-simp-lemma {level=2 lean=true}
Định nghĩa `F4.triple (n : ℕ) : ℕ := 3 * n`. Phát biểu và chứng minh bổ đề `F4.triple_add` rằng `F4.triple (a + b) = F4.triple a + F4.triple b`, và đánh dấu nó bằng `@[simp]`. Rồi chứng minh `F4.triple (a + b + c) = F4.triple a + F4.triple b + F4.triple c` bằng `simp`, và đọc dòng mà `simp?` in ra. Vì sao chiều này của bổ đề là chiều đúng cho `simp`, và điều gì sẽ hỏng với chiều kia trong cùng tập simp?
:::

::: exercise exr:auto-linear-combination {level=2 lean=true}
Tìm các hệ số và chứng minh mỗi mục tiêu bằng `linear_combination`. (a) Từ $x + 2y = 5$ và $3x - y = 1$, chứng minh $x = 1$. (b) Từ $a = b + 1$ và $b^2 = 4$, chứng minh $a^2 - 2a + 1 = 4$. Trong (b) có một hệ số không phải là một số.
:::

::: exercise exr:auto-casts {level=2 lean=true}
Chứng minh mỗi mệnh đề với `n : ℕ`. (a) `((n * (n + 1) : ℕ) : ℝ) = (n : ℝ) ^ 2 + n`. (b) `((n - 1 : ℕ) : ℤ) = (n : ℤ) - 1` với giả thiết `1 ≤ n`, một lần bằng `push_cast` và một lần bằng `omega`. (c) Chứng tỏ rằng (b) sai khi không có giả thiết. (d) Từ `h : ((n : ℝ) - 1) ^ 2 = 0`, chứng minh `n = 1`.
:::

::: exercise exr:auto-gcongr {level=2 lean=true}
Chứng minh bằng `gcongr`: (a) $x^3 + 1 \le y^3 + 1$ từ $0 \le x$ và $x \le y$; (b) $1/c \le 1/b$ từ $0 < b$ và $b \le c$; (c) $e^x \le e^y$ từ $x \le y$. Trong (b), hãy bỏ giả thiết $0 < b$ và đọc mục tiêu mà `gcongr` để lại. Mệnh đề có còn đúng khi không có giả thiết đó không?
:::

::: exercise exr:auto-congruence-by-hand {level=2 lean=true}
Cho $f : \mathbb{N} \to \mathbb{N}$ với $f(f(f(a))) = a$ và $f(f(f(f(f(a))))) = a$. Chứng minh $f(a) = a$ trên giấy, chỉ với quy tắc rằng các đối số bằng nhau cho các giá trị bằng nhau. Rồi chứng minh nó bằng `grind`, và một lần nữa bằng hai lần viết lại.
:::

::: exercise exr:auto-farkas-two {level=3 lean=true}
(a) Tìm các hệ số không âm cho một mâu thuẫn $c \le 0$ với $c > 0$ từ $2x \ge 3$ và $x \le 1$. (b) Làm tương tự cho $x + y \ge 4$, $x - y \le 0$ và $y \le 1$. (c) Khử $y$ khỏi hệ (b) bằng phương pháp của Fourier và Motzkin, bằng tay, và thấy mâu thuẫn theo $x$. Kiểm tra (a) và (b) bằng `linarith`.
:::

::: exercise exr:auto-simp-loop {level=3 lean=true}
Bổ đề `add_comm` viết lại `a + b` thành `b + a`, nên có vẻ nó làm `simp [add_comm]` lặp vô hạn. Kiểm tra rằng `simp [add_comm]` chứng minh được `a + b = b + a` cho các số tự nhiên, và giải thích vì sao nó dừng. Rồi giải thích vì sao điều này không giúp được với `F4.f_eq` và `F4.g_eq` của Mục 7.1, và chứng minh `F4.f n = n` bằng `simp` cùng một tập bổ đề không lặp vô hạn.
:::

::: exercise exr:auto-omega-linarith {level=3 lean=true}
Thử cả `omega` và `linarith` trên mỗi mục tiêu cho các số tự nhiên $a, b$: (a) $a \le (a - b) + b$; (b) $(a - b) + b = a$ với giả thiết $b \le a$; (c) $a - (a - b) = \min(a, b)$. Giải thích các kết quả từ những gì mỗi tactic biết về phép trừ các số tự nhiên. Bổ đề nào của Mathlib chứng minh (b) trong một bước?
:::

::: exercise exr:auto-ringnf-compute {level=3 compute=true}
Với chương trình `examples/F4/ringnf` của Mục 7.3, hãy tính số đơn thức và tổng các hệ số của dạng chuẩn tắc của $(x_1 + \dots + x_k)^n$ với $1 \le k \le 4$ và $1 \le n \le 6$. Đoán các công thức, và chứng minh chúng. Chúng nói gì về thời gian của `ring` trên $(a + b + c)^n$ ở @fig:auto-timing?
:::

::: exercise exr:auto-fm-compute {level=3 compute=true}
Lấy hệ của Mục 7.6: $27 \le 11x + 13y \le 45$ và $-10 \le 7x - 9y \le 4$. Khử $y$ bằng phương pháp của Fourier và Motzkin, với chương trình `examples/F4/fm` hoặc bằng tay, và tìm khoảng của $x$ cho các nghiệm hữu tỉ. Rồi kiểm tra mỗi số nguyên $x$ trong khoảng này xem có một số nguyên $y$ không. Điều này cho thấy gì, và vì sao `linarith` không thể tìm ra nó?
:::

::: exercise exr:auto-nlinarith-hints {level=3 lean=true}
Chứng minh mỗi bất đẳng thức cho các số thực bằng `nlinarith` với càng ít gợi ý càng tốt. Viết ra đồng nhất thức đứng sau mỗi gợi ý. (a) $ab \le ((a + b)/2)^2$. (b) $ab + bc + ca \le a^2 + b^2 + c^2$. (c) $a^3 + b^3 \ge a^2 b + a b^2$ với $a, b \ge 0$. Kiểm tra rằng (b) thất bại khi không có gợi ý.
:::

::: exercise exr:auto-aesop-rule {level=3 lean=true}
Định nghĩa các số lẻ như một vị từ quy nạp:

```lean
inductive F4.Od : ℕ → Prop
  | one : F4.Od 1
  | step (n : ℕ) : F4.Od n → F4.Od (n + 2)
```

Chứng tỏ rằng `aesop` không chứng minh được `F4.Od 5`, và đọc thông báo của nó. Làm cho nó thành công bằng mệnh đề `(add safe constructors F4.Od)`, và đọc kịch bản mà `aesop?` in ra. Vì sao một hàm tạo của vị từ này là một quy tắc an toàn?
:::

::: exercise exr:auto-omega-shadows {level=4 source=pugh1991}
Đọc phần mô tả bóng tối và bóng xám trong bài báo của Pugh. Với một cận dưới $l \le a y$ và một cận trên $b y \le u$ với $a, b > 0$, bóng thực có bất đẳng thức $b l \le a u$, và bóng tối có $a u - b l \ge (a - 1)(b - 1)$. Tính cả hai bóng cho hệ của @exr:auto-fm-compute. Giải thích vì sao hệ này cần bóng xám, và vì sao `omega` của Lean tại phiên bản cố định của cuốn sách này thất bại trên nó.
:::

::: exercise exr:auto-grind-congruence {level=4 source=nelson1980}
Đọc thuật toán bao đóng đồng dư của Nelson và Oppen. Chạy nó bằng tay trên @exr:auto-congruence-by-hand: liệt kê các hạng thức, bắt đầu với một lớp cho mỗi hạng thức, và viết ra các lớp sau mỗi lần gộp. Rồi chứng minh rằng thuật toán đúng đắn: mỗi phương trình giữa hai hạng thức của cùng một lớp suy ra được từ các giả thiết bằng tính phản xạ, tính đối xứng, tính bắc cầu và tính đồng dư.
:::
