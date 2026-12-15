---
title: Bài tập
source: content/F4-formal-mathematics/01-lean-and-the-editor/exercises.md
source_hash: "97f2c337"
translator: agent
reviewed_by: ""
---

::: exercise exr:ide-first-run {level=1 lean=true}
Hãy cài Lean, VS Code và một dự án với Mathlib, như trong @sec:ide-install, hoặc mở trình soạn thảo web. Hãy gõ tệp dưới đây, đặt con trỏ lên từng dòng, và ghi lại những gì khung infoview cho thấy.

```lean
#eval 2 + 2
#eval 2 ^ 100
#check 2 ^ 100
#eval "Lean" ++ " " ++ "4"
```

Vì sao câu trả lời cho `2 ^ 100` là chính xác, dù nó có 31 chữ số?
:::

::: exercise exr:ide-type-symbols {level=1 lean=true}
Hãy gõ ba dòng dưới đây bằng các chữ viết tắt của @fig:ide-unicode. Bạn cần mười hai ký hiệu không có trên bàn phím. Hãy tra hai chữ cái Hy Lạp bằng cách rê chuột, hoặc đoán chúng từ tên của chúng.

```lean
#check fun (f : ℝ → ℝ) (a : ℝ) ↦ ∀ ε > 0, ∃ δ > 0, ∀ x, |x - a| < δ → |f x - f a| < ε
#check ∀ s t : Set ℕ, s ∩ t ⊆ s ∪ t
#check fun (x : ℝ) ↦ x⁻¹
```

Sau đó hãy viết dòng đầu tiên bằng lời, như một phát biểu về hàm $f$ và điểm $a$.
:::

::: exercise exr:ide-predict {level=1 lean=true}
Hãy đoán mỗi dòng in ra gì. Sau đó chạy các dòng và so sánh.

```lean
#eval (7 : ℕ) / 2
#eval (7 : ℚ) / 2
#eval (7 : ℤ) % 3
#eval (-7 : ℤ) % 3
#eval (2 : ℕ) - 3 + 3
#check (1 : ℚ) < 2
```

Với mỗi dòng mà bạn đoán sai, hãy nói quy tắc nào của Lean mà bạn chưa biết.
:::

::: exercise exr:ide-goal-steps {level=1 lean=true}
Hãy ghi lại trên giấy mục tiêu sau mỗi dòng của chứng minh dưới đây. Sau đó gõ chứng minh và kiểm tra từng mục tiêu trong khung infoview.

```lean
example (a b c : ℕ) (h1 : a ∣ b) (h2 : b ∣ c) : a ∣ c := by
  obtain ⟨k, hk⟩ := h1
  obtain ⟨l, hl⟩ := h2
  use k * l
  rw [hl, hk]
  ring
```

Trong Mathlib, `a ∣ b` nói rằng có một `c` với `b = a * c`.
:::

::: exercise exr:ide-fix-five {level=2 lean=true}
Mỗi tệp dưới đây có một lỗi, và thông báo của Lean nằm dưới dòng gạch ngang. Hãy nêu tên loại lỗi, và sửa tệp với sự giúp đỡ của thông báo, trước khi bạn chạy nó.

1. Một hạng thức chứng minh.

   ```text
   example (a b : ℝ) (hab : a < b) : a ≤ b := hab
   ---
   Type mismatch
     hab
   has type
     a < b
   but is expected to have type
     a ≤ b
   ```

2. Một bổ đề.

   ```text
   example (a b c : ℕ) : a * (b + c) = a * b + a * c := mul_add_distrib a b c
   ---
   Unknown identifier `mul_add_distrib`
   ```

3. Một phép viết lại.

   ```text
   example (x : ℕ) (h : x + 0 = 5) : x = 5 := by
     rw [h]
   ---
   Tactic `rewrite` failed: Did not find an occurrence of the pattern
     x + 0
   in the target expression
     x = 5
   ```

4. Hai mục tiêu.

   ```text
   example (p q : Prop) (hp : p) (hq : q) : q ∧ p := by
     constructor
     exact hq
   ---
   unsolved goals
   case right
   p q : Prop
   hp : p
   hq : q
   ⊢ p
   ```

5. Một bình phương.

   ```text
   example (x : ℝ) (hx : 2 ≤ x) : 4 ≤ x ^ 2 := by
     linarith
   ---
   linarith failed to find a contradiction
   x : ℝ
   hx : 2 ≤ x
   a✝ : x ^ 2 < 4
   ⊢ False
   failed
   ```
:::

::: exercise exr:ide-sorry-hunt {level=2 lean=true}
Tệp dưới đây có một `sorry`. Trước khi chạy nó, hãy nói những định lý nào bị cảnh báo và những định lý nào có `sorryAx` trong câu trả lời của `#print axioms`. Sau đó chạy nó, và thay `sorry` bằng một chứng minh.

```lean
theorem t1 (n : ℕ) : n ≤ n * n := by
  sorry

theorem t2 (n : ℕ) : n ≤ n * n + 1 := le_trans (t1 n) (Nat.le_succ _)

theorem t3 (n : ℕ) : 0 ≤ n := Nat.zero_le n

theorem t4 : 5 ≤ 5 * 5 + 1 := t2 5

#print axioms t2
#print axioms t3
#print axioms t4
```
:::

::: exercise exr:ide-bullets {level=2 lean=true}
Chứng minh dưới đây đúng, nhưng khó thấy dòng nào chứng minh phần nào. Hãy viết lại nó với một dấu chấm `·` cho mỗi mục tiêu, để hình dạng của chứng minh cho thấy ba phần. Hãy kiểm tra rằng Lean vẫn chấp nhận nó.

```lean
example (p q r : Prop) (hp : p) (hq : q) (hr : r) : p ∧ (q ∧ r) := by
  constructor
  exact hp
  constructor
  exact hq
  exact hr
```
:::

::: exercise exr:ide-mwe {level=2 lean=true}
Tệp dưới đây thất bại ở dòng cuối của nó. Hãy tạo một ví dụ tối thiểu chạy được cho chỗ thất bại: một tệp tối đa bốn dòng cho thấy cùng loại lỗi, không có định nghĩa nào của riêng bạn. Sau đó hãy tìm một tactic của @sec:ide-errors chứng minh được phát biểu.

```text
import Mathlib

def u (n : ℕ) : ℕ := 3 * n + 1

theorem u_pos (n : ℕ) : 0 < u n := by
  unfold u
  omega

theorem u_le_sq (n : ℕ) : u n ≤ u n ^ 2 := by
  linarith
```
:::

::: exercise exr:ide-read-docs {level=2 lean=true}
Hãy chạy ba dòng dưới đây, và viết phát biểu của mỗi bổ đề bằng lời. Sau đó tìm bổ đề thứ nhất trong tài liệu của Mathlib, và nêu tên tệp chứa nó.

```lean
#check @Finset.sum_range_succ
#check @Nat.lt_two_pow_self
#check @Nat.lt_add_one_of_le
```
:::

::: exercise exr:ide-project {level=3 lean=true}
Hãy tạo một dự án Lake của riêng bạn với Mathlib, ở phiên bản của cuốn sách này: đổi `lakefile.toml` và `lean-toolchain` nếu chúng nêu tên một phiên bản khác, và chạy `lake update` và `lake exe cache get`. Hãy thêm hai tệp.

1. `MyProject/Odd.lean` chứa định nghĩa `oddSum` và định lý `oddSum_eq` của @sec:ide-file.
2. `MyProject/OddUse.lean` nhập `MyProject.Odd` và chứng minh `oddSum 100 = 10000` bằng `oddSum_eq`, không bằng tính toán.

Hãy nhập cả hai tệp trong `MyProject.lean`, và chạy `lake build`. Điều gì xảy ra khi `Odd.lean` cũng nhập `MyProject.OddUse`?
:::

::: exercise exr:ide-twice-sum {level=3 lean=true}
Hãy chứng minh trong Lean rằng hai lần tổng $0 + 1 + \dots + n$ bằng $n(n + 1)$. Hãy dùng chứng minh của `oddSum_eq` làm mẫu, và đọc mục tiêu sau mỗi dòng.

```lean
example (n : ℕ) : 2 * ∑ i ∈ Finset.range (n + 1), i = n * (n + 1) := by
  sorry
```

Vì sao phát biểu được viết với thừa số 2, mà không viết như một phép chia cho 2?
:::

::: exercise exr:ide-source {level=3 lean=true}
Hãy mở mã nguồn của bổ đề `Finset.sum_range_succ` từ dự án của bạn bằng một cú nhấp vào tên của nó (khi giữ Ctrl hay Cmd). Nó nằm trong tệp nào của Mathlib? Dòng mà trình soạn thảo cho thấy nói về tích, không phải về tổng. Hãy đọc dòng phía trên nó, và đoán vì sao. Định lý nào đứng ngay trước nó? Hãy đọc chuỗi tài liệu ở đầu tệp, và nói trong một câu tệp đó nói về gì.
:::

::: exercise exr:ide-release-notes {level=4 source=demoura2021}
Lean có ghi chú phát hành cho mỗi phiên bản, trong tài liệu tham khảo ngôn ngữ của nó ở `lean-lang.org`. Hãy chọn hai phiên bản Lean cách nhau vài tháng. Hãy đọc ghi chú của mỗi phiên bản nằm giữa chúng, và liệt kê các thay đổi có thể làm hỏng một tệp trước đó chạy được: một tên bị đổi, một tactic giờ hoạt động khác đi, một tùy chọn đã đổi giá trị mặc định. Với mỗi thay đổi, hãy nói người dùng phát hiện thế nào rằng một tệp bị ảnh hưởng, và tệp được sửa thế nào. Vì sao một trợ lý chứng minh không thể giữ mãi mọi tên cũ và mọi cách hoạt động cũ?
:::
