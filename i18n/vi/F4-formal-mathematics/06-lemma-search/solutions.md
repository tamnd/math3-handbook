---
title: Lời giải
source: content/F4-formal-mathematics/06-lemma-search/solutions.md
source_hash: "30b83b29"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:srch-guess
1. Hàm được áp dụng sau cùng đứng đầu trong tên, nên $e^{\ln x} = x$ là `Real.exp_log`. Giả thiết $0 < x$ của nó không có trong tên.

```text
Real.exp_log {x : ℝ} (hx : 0 < x) : Real.exp (Real.log x) = x
```

2. Bổ đề cho $\ln 3 \le 3 - 1$, và `linarith` tính $3 - 1 = 2$.

```lean
example : Real.log 3 ≤ 2 := by
  have h := Real.log_le_sub_one_of_pos (x := 3) three_pos
  linarith
```

3. Đổi `le` thành `lt` hoặc ngược lại, và thêm hoặc bỏ một đuôi như `_of_pos`. Cũng hãy kiểm tra không gian tên: thử tên có tiền tố `Real.` và không có nó.
:::

::: answer chk:srch-library-search
1. Bổ đề `Nat.lt_two_pow_self` phát biểu $n < 2^n$ với mọi $n$, không có giả thiết nào. Kết luận của nó hợp nhất với mục tiêu, và không còn mục tiêu mới nào, nên việc tìm kiếm đóng mục tiêu mà không cần `h`.
2. `apply?` chỉ kiểm tra rằng kết luận của bổ đề hợp nhất với mục tiêu. Nó không kiểm tra rằng các mục tiêu mới là đúng, nên một gợi ý có thể để lại một mục tiêu sai như `1 < 1`.
3. Các heuristic chọn những hạng thức mà việc tìm kiếm thử. Hạng thức mà nó giữ lại đi qua hạt nhân như mọi hạng thức khác, nên một hạng thức sai bị bác bỏ. Một chứng minh do `exact?` tìm ra cũng đáng tin như một chứng minh bạn tự gõ.
:::

::: answer chk:srch-pattern
1. Truy vấn `Real.sqrt (?x ^ 2) = |?x|` tìm ra `Real.sqrt_sq_eq_abs`, kết quả khớp duy nhất trong 8 khai báo có các hằng này (vào ngày 2026-12-15).
2. Có. Mỗi `_` là một chỗ trống riêng, nên mẫu cũng khớp với $\ln a \le b - 1$ với $a \ne b$. Hai chỗ trống `?x` phải nhận cùng một hạng thức. Vào ngày 2026-12-15 cả hai truy vấn tìm ra cùng một bổ đề duy nhất, vì Mathlib không có bổ đề nào ở dạng rộng hơn.
3. Dịch vụ chạy một Mathlib mới hơn phiên bản cố định của dự án bạn, nên bổ đề có thể mới hoặc đã đổi tên. Hoặc tệp của bạn không nhập mô đun của bổ đề, mô đun mà Loogle hiện dưới tên của nó.
:::

::: answer chk:srch-words
1. Công cụ so sánh nghĩa của truy vấn với các phát biểu không hình thức mà một mô hình ngôn ngữ đã viết cho mỗi bổ đề. Tên của bổ đề không tham gia vào phép so sánh này.
2. Tệp mở `namespace Real` trước bổ đề, nên bổ đề nhận tiền tố `Real.` trong tên đầy đủ của nó. Tài liệu hiện các tên đầy đủ.
3. Các tactic `exact?`, `apply?` và `rw?` trong trình soạn thảo của bạn, và một lệnh `grep` trên mã nguồn của Mathlib trong thư mục `.lake/packages/mathlib` của dự án. Cả hai đều chạy trên máy của bạn.
:::

::: answer chk:srch-missing
1. Đồng nhất thức chỉ dùng các lũy thừa của một phần tử $x$, và chúng giao hoán với nhau trong mọi vành. Vậy phần toán không cần luật giao hoán. Chứng minh thì cần: `nlinarith` chỉ làm việc trong các vành giao hoán, và với `[Ring α]` nó thất bại ở phiên bản cố định với `linarith failed to find a contradiction`. Một phiên bản cho `Ring` cần một chứng minh viết tay.
2. Theo các quy ước, tên là `sq_add_one_pos`. Ở phiên bản cố định, `#check sq_add_one_pos` cho `Unknown identifier`, và vào ngày 2026-12-15 truy vấn Loogle `⊢ 0 < _ ^ 2 + 1` không tìm ra kết quả khớp nào trong 447 khai báo. Tactic `positivity` chứng minh được sự kiện này.
3. Các tệp định nghĩa `nlinarith` nhập các tệp thấp về thứ tự và về vành. Nếu một tệp thấp nhập `nlinarith`, đồ thị nhập sẽ có một chu trình, và Lean bác bỏ chu trình.
:::

::: answer chk:srch-worked
1. Phép hợp nhất không làm đại số. Trong `Real.log ?y < ?y - 1` vế trái cho `?y := 1 + x`, và khi đó vế phải là hạng thức `1 + x - 1`, không phải hạng thức `x`. Trong mục tiêu thứ hai vế phải là `1 + x - 1` đúng như được viết, nên hai hạng thức giống nhau.
2. Nó dùng giả thiết `h3 : Real.log (1 + x) < 1 + x - 1`. Nó coi `Real.log (1 + x)` là một ẩn, và $1 + x - 1 = x$ là số học tuyến tính.
3. Nó phát biểu $\ln(1 + x) \le x$, với `≤` chứ không phải `<`. Mục tiêu cần bất đẳng thức chặt. Hơn nữa, phiên bản cố định không có nó.
:::

## Bài tập

::: solution exr:srch-exact-ten
Mỗi `exact?` in ra một dòng trên máy chủ, và các dòng này thay cho nó.

```lean
example (a b : ℝ) : |a * b| = |a| * |b| := abs_mul a b
example (a : ℝ) : a ≤ |a| := le_abs_self a
example (x : ℝ) : 0 < Real.exp x := Real.exp_pos x
example (a b : ℝ) (h : a < b) : Real.exp a < Real.exp b := Real.exp_lt_exp.mpr h
example (x : ℝ) : 0 ≤ Real.sqrt x := Real.sqrt_nonneg x
example : Real.log 1 = 0 := Real.log_one
example (n : ℕ) : n < n + 1 := lt_add_one n
example (m n : ℕ) : Nat.gcd m n ∣ m := Nat.gcd_dvd_left m n
example (s t : Finset ℕ) (h : s ⊆ t) : s.card ≤ t.card := Finset.card_le_card h
example (a b : ℝ) : min a b ≤ a := Std.min_le_left
```

Đáp án của (j) nằm trong không gian tên `Std` của thư viện lõi, không phải trong Mathlib. Việc tìm kiếm thử mọi tên đã được nhập.
:::

::: solution exr:srch-loogle-five
Vào ngày 2026-12-15 dịch vụ cho các đáp án sau.

| Sự kiện | Truy vấn | Bước thứ nhất | Tên |
| --- | --- | --- | --- |
| (a) | `Real.exp (_ + _) = _` | 40 | `Real.exp_add` |
| (b) | `Real.log ?a < Real.log ?b ↔ _` | 25 | `Real.log_lt_log_iff` |
| (c) | `Nat.Prime ?p → ?p ∣ _ * _ → _` | 35 | `Nat.Prime.dvd_or_dvd` |
| (d) | `|?a - ?b| = |?b - ?a|` | 118 | `abs_sub_comm` |
| (e) | `?a ∣ ?b → 0 < ?b → ?a ≤ ?b` | 60 | `Nat.le_of_dvd`, `Int.le_of_dvd` |

Trong (b) bổ đề có các giả thiết $0 < x$ và $0 < y$, và mẫu không nhắc tới chúng. Trong (e) mẫu tìm ra bổ đề ngay cả khi các giả thiết đến theo thứ tự khác, vì Loogle khớp một giả thiết ở bất kỳ đâu trong phát biểu.
:::

::: solution exr:srch-guess-family
```lean
#check Real.add_one_lt_exp
#check Real.exp_pos
#check Real.exp_le_exp
#check Real.exp_lt_exp
```

```text
Real.add_one_lt_exp {x : ℝ} (hx : x ≠ 0) : x + 1 < Real.exp x
Real.exp_pos (x : ℝ) : 0 < Real.exp x
Real.exp_le_exp {x y : ℝ} : Real.exp x ≤ Real.exp y ↔ x ≤ y
Real.exp_lt_exp {x y : ℝ} : Real.exp x < Real.exp y ↔ x < y
```

Trong (a) dạng chặt thêm `lt` và giữ giả thiết ngoài tên. Trong (c) và (d) `↔` mang tên của vế trái của nó.
:::

::: solution exr:srch-rw-choose
Trên máy chủ, `rw?` in ra như sau:

```text
Try this:
  [apply] rw [NonUnitalNormedCommRing.mul_comm]
  -- no goals
```

Bổ đề là luật giao hoán cho các vành định chuẩn. Nó áp dụng được vì $\mathbb{R}$ là một vành như vậy, nhưng chuẩn không liên quan gì tới mục tiêu. Luật tổng quát `mul_comm` làm cùng phép viết lại:

```lean
example (a b c : ℝ) : (a + b) * c = c * (a + b) := by rw [mul_comm]
```

Phép viết lại biến vế trái thành `c * (a + b)`, và `rw` sau đó đóng mục tiêu bằng `rfl`.
:::

::: solution exr:srch-f1-steps
Việc tìm kiếm `exact?` tìm ra bốn trong năm bổ đề. Trên mục tiêu thứ hai nó thất bại, vì sự kiện cần một bước số học sau `Nat.factorial_pos`.

```lean
open Nat

example (n : ℕ) : 0 < n ! := factorial_pos n
example (n : ℕ) : n ! + 1 ≠ 1 := by have := factorial_pos n; omega
example (m : ℕ) (h : m ≠ 1) : (Nat.minFac m).Prime := Nat.minFac_prime h
example (m : ℕ) : Nat.minFac m ∣ m := Nat.minFac_dvd m
example (p n : ℕ) (hp : 0 < p) (h : p ≤ n) : p ∣ n ! := dvd_factorial hp h
```

Với mục tiêu thứ ba `exact?` in ra `Nat.minFac_prime_iff.mpr h`. Tên `Nat.minFac_prime` suy ra được từ các quy ước và ngắn hơn.
:::

::: solution exr:srch-missing-style
Ở phiên bản cố định, `exact?` trên mục tiêu báo rằng nó không đóng được mục tiêu. Vào ngày 2026-12-15 truy vấn Loogle `⊢ 0 < _ ^ 2 + _ + 1` không tìm ra kết quả khớp nào trong 447 khai báo. Tổng các bình phương là $2(x^2 + x + 1) = (x + 1)^2 + x^2 + 1$, và `nlinarith` tìm ra nó từ hai gợi ý.

```lean
example (x : ℝ) : 0 < x ^ 2 + x + 1 := by
  nlinarith [sq_nonneg (x + 1), sq_nonneg x]

namespace F4

/-- In a strictly ordered commutative ring, `x ^ 2 + x + 1` is positive. -/
theorem sq_add_self_add_one_pos {α : Type*} [CommRing α] [LinearOrder α]
    [IsStrictOrderedRing α] (x : α) : 0 < x ^ 2 + x + 1 := by
  nlinarith [sq_nonneg (x + 1), sq_nonneg x]

end F4
```

Tên đọc kết luận từ trái sang phải, như với `F4.sq_sub_self_add_one_pos` của Mục 6.5.
:::

::: solution exr:srch-apply-read
Mười gợi ý đầu tiên trên máy chủ để lại các mục tiêu sau, với `a < b`:

| | Gợi ý | Mục tiêu còn lại | Đúng? |
| --- | --- | --- | --- |
| 1 | `Nat.add_lt_add` | `a ^ 2 < b ^ 2`, `1 < 1` | không |
| 2 | `Nat.add_lt_add_right` | `a ^ 2 < b ^ 2` | có |
| 3 | `Nat.add_lt_add_iff_right.mpr` | `a ^ 2 < b ^ 2` | có |
| 4 | `Nat.add_lt_add_of_lt_of_le` | `a ^ 2 < b ^ 2`, `1 ≤ 1` | có |
| 5 | `Nat.add_lt_add_of_le_of_lt` | `a ^ 2 ≤ b ^ 2`, `1 < 1` | không |
| 6 | `Nat.add_lt_of_lt_sub` | `a ^ 2 < b ^ 2 + 1 - 1` | có |
| 7 | `Nat.add_lt_of_lt_sub'` | `1 < b ^ 2 + 1 - a ^ 2` | có |
| 8 | `Nat.lt_sub_iff_add_lt.mp` | `a ^ 2 < b ^ 2 + 1 - 1` | có |
| 9 | `Nat.add_lt_iff_lt_sub_right.mpr` | `a ^ 2 < b ^ 2 + 1 - 1` | có |
| 10 | `Nat.lt_sub_iff_add_lt'.mp` | `1 < b ^ 2 + 1 - a ^ 2` | có |

Các gợi ý 1 và 5 để lại mục tiêu sai `1 < 1`. Gợi ý 2 để lại mục tiêu đúng dễ nhất.

```lean
example (a b : ℕ) (h : a < b) : a ^ 2 + 1 < b ^ 2 + 1 := by
  refine Nat.add_lt_add_right ?_ 1
  exact Nat.pow_lt_pow_left h two_ne_zero
```
:::

::: solution exr:srch-worked-exp
Với $1 + x > 0$ trong ngữ cảnh và giả thiết $1 + x < e^x$, `exact?` in ra `exact (Real.log_lt_iff_lt_exp h1).mpr h`. Bổ đề phát biểu $\ln a < b \leftrightarrow a < e^b$ với $a > 0$.

```lean
example {x : ℝ} (hx : -1 < x) (h0 : x ≠ 0) : Real.log (1 + x) < x := by
  have h1 : 0 < 1 + x := by linarith
  have h := Real.add_one_lt_exp h0
  exact (Real.log_lt_iff_lt_exp h1).mpr (by linarith)
```

Chứng minh có ba bước, so với năm bước ở Mục 6.6, vì $x \ne 0$ đã là giả thiết của `Real.add_one_lt_exp`. Lệnh `linarith` biến $x + 1 < e^x$ thành $1 + x < e^x$.
:::

::: solution exr:srch-unify
(a) `?a := a`, `?b := b`, `?c := c`.

(b) `?a := x`.

(c) Không có. Vế trái của mục tiêu là một tổng còn vế trái của kết luận là một tích. Khi đổi chỗ hai vế, mục tiêu là `2 * x = x + x`, và `?a := x`.

(d) `?a := x`, `?b := y`.

(e) Không có. Các vế trái cho `?y := 1 + x`, và khi đó `?y - 1` là hạng thức `1 + x - 1`, không phải hạng thức `x`.

Việc tìm kiếm đóng được (a), (b) và (d), và (c) khi đổi chỗ, nếu ngữ cảnh có các giả thiết mà mỗi bổ đề cần. Nó không đóng được (e).
:::

::: solution exr:srch-words-translate
```lean
example {α β γ : Type*} (f : β → γ) (g : α → β) (hf : Function.Injective f)
    (hg : Function.Injective g) : Function.Injective (f ∘ g) :=
  Function.Injective.comp hf hg
example (p m n : ℕ) (hp : p.Prime) : p ∣ m * n ↔ p ∣ m ∨ p ∣ n :=
  Nat.Prime.dvd_mul hp
example (x : ℝ) : Real.sqrt (x ^ 2) = |x| := Real.sqrt_sq_eq_abs x
example (f g : ℝ → ℝ) (hf : Continuous f) (hg : Continuous g) :
    Continuous (fun x => f x + g x) :=
  Continuous.fun_add hf hg
```

Cả bốn tên đều đến từ `exact?`. Trong (d) dạng `fun x => f x + g x` cho tên `Continuous.fun_add`. Bổ đề `Continuous.add` phát biểu cùng sự kiện cho `f + g`.
:::

::: solution exr:srch-a1-fact
Truy vấn đầu tiên, `Function.Injective ⇑?f ↔ Function.Surjective ⇑?f`, cho lỗi `cannot coerce to function ?f`: mẫu không nói `?f` là gì. Truy vấn theo hằng, `LinearMap, Function.Injective, Function.Surjective, FiniteDimensional`, tìm ra 10 khai báo vào ngày 2026-12-15, và khai báo thứ hai trong số đó là sự kiện cần tìm. Việc tìm kiếm `exact?` trên phát biểu tìm ra cùng bổ đề đó.

```lean
example {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (f : V →ₗ[K] V) : Function.Injective f ↔ Function.Surjective f :=
  LinearMap.injective_iff_surjective
```

Bổ đề chỉ đòi hỏi một vành chia `K`, nên nó tổng quát hơn phát biểu của A1.
:::

::: solution exr:srch-time-imports
Lệnh `#f4time` dưới đây đo thời gian của một lệnh bên trong tiến trình. Ta đặt nó vào một tệp với ba lần tìm kiếm, mỗi lần nhập một kiểu.

```text
import Mathlib.Order.Basic
open Lean Elab Command in
elab "#f4time " c:command : command => do
  let t0 ← IO.monoMsNow
  elabCommand c
  let t1 ← IO.monoMsNow
  logInfo m!"{t1 - t0} ms"

#f4time example (a b c : ℕ) (h : a ≤ b) : a + c ≤ b + c := by exact?
#f4time example (a b : ℕ) (h : a < b) : a ≤ b := by exact?
#f4time example (a b : ℕ) : a + b = b + a := by exact?
```

Trên máy chủ, khi đang tải nặng, ba lần tìm kiếm mất các khoảng thời gian sau:

| Lệnh nhập | Lần tìm kiếm thứ nhất | Thứ hai | Thứ ba |
| --- | --- | --- | --- |
| `Mathlib.Order.Basic` | 4.7 s | 0.08 s | 0.15 s |
| `Mathlib` | 120.9 s | 0.37 s | 2.6 s |

Lần tìm kiếm thứ nhất dựng cây của bước 1 từ mọi khai báo đã nhập, và một tham chiếu toàn cục của tiến trình giữ cây đó. Các lần tìm kiếm sau dùng cùng cây, nên chúng chỉ trả giá cho các bước 2 và 3. Lần tìm kiếm thứ ba của tệp thứ hai tốn nhiều hơn lần thứ hai. Một nguyên nhân có thể là nhiều bổ đề của Mathlib có kết luận dạng `_ + _ = _ + _`, và việc tìm kiếm thử từng bổ đề đó, cả khi đổi chỗ hai vế.
:::

::: solution exr:srch-generalize
Việc tìm kiếm trên $\mathbb{R}$ in ra `two_mul_le_add_sq a b`. Chứng minh chỉ cần $(a - b)^2 \ge 0$ và các luật của vành, nên nó dùng được trong một vành giao hoán có thứ tự chặt.

```lean
theorem F4.two_mul_le_add_sq {α : Type*} [CommRing α] [LinearOrder α]
    [IsStrictOrderedRing α] (a b : α) : 2 * a * b ≤ a ^ 2 + b ^ 2 := by
  nlinarith [sq_nonneg (a - b)]

#check two_mul_le_add_sq
```

```text
two_mul_le_add_sq.{u} {R : Type u} [CommSemiring R] [LinearOrder R] [ExistsAddOfLE R] [MulPosStrictMono R]
  [AddLeftReflectLE R] [AddLeftMono R] (a b : R) : 2 * a * b ≤ a ^ 2 + b ^ 2
```

Mathlib có bổ đề dưới cùng tên, không có tiền tố `F4`. Các lớp của nó yếu hơn của ta: một nửa vành giao hoán, nên không có phép lấy số đối, và vài lớp thứ tự. Vì vậy nó cũng đúng trong $\mathbb{N}$, nơi chứng minh của ta thất bại, vì $a - b$ ở đó không phải là hiệu. Chứng minh của Mathlib không dùng được $(a - b)^2$. Một phiên bản tổng quát tốn công hơn, và đây là lý do thư viện phát biểu nó một lần, cho mọi kiểu này.
:::

::: solution exr:srch-discrimination-tree
Việc tìm kiếm mở kiểu của mỗi khai báo đã nhập bằng `forallTelescope`, để các giả thiết trở thành biến cục bộ, và chỉ giữ lại kết luận. Hàm `InitEntry.fromExpr` biến kết luận thành một danh sách nhãn: hằng đứng đầu cùng số đối số của nó, rồi các nhãn của các đối số theo thứ tự. Mỗi biến hoặc ẩn trở thành nhãn `*`, nhãn khớp với mọi hạng thức. Cây được dựng lười: nó được dựng thành các tác vụ gồm 6500 khai báo khi lần tìm kiếm đầu tiên cần đến, và một tham chiếu toàn cục của tiến trình giữ nó cho các lần tìm kiếm sau.

Một bổ đề có kết luận chỉ là `?p` có một nhãn duy nhất `*`, và một đẳng thức với ba ẩn có các nhãn `Eq * * *`. Một bổ đề như vậy sẽ là ứng viên cho mọi mục tiêu. Mã nguồn bỏ hai dạng này ra khỏi cây. Nó giữ chúng trong một danh sách riêng và chỉ thử chúng khi lượt đầu không tìm ra gì.

Một bổ đề có kết luận là một `↔` đi vào cây ba lần. Nó đi vào một lần ở dạng nguyên gốc, cho các mục tiêu là một `↔`, và một lần với mỗi `Iff.mp` và `Iff.mpr`, cho các mục tiêu là một vế của nó. Đáp án khi đó hiện `.mp` hoặc `.mpr`, như trong `Real.exp_lt_exp.mpr h` của @exr:srch-exact-ten. Việc tìm kiếm cũng bỏ qua các tên lỗi thời và các tên của lập trình meta.
:::

::: solution exr:srch-history
Bài báo nói rằng các biến thể của `tidy` và `simp` trong Lean 3 có thể liệt kê kịch bản và các bổ đề mà chúng đã dùng. Vết này nhanh hơn và ít mong manh hơn việc tìm kiếm, nên lời gọi có thể tự thay thế chính nó trong tệp [@mathlib2020].

Trong Lean 4 đây là quy tắc cho mọi tactic tìm kiếm. Tactic `exact?` in ra một dòng `exact`, và `apply?` in ra một dòng `refine` cùng các mục tiêu còn lại. Tactic `simp?` in ra một lời gọi `simp only` với danh sách các bổ đề nó đã dùng:

```lean
example (a b : ℝ) : (a + b) * 0 + a = a := by simp?
```

```text
Try this:
  [apply] simp only [mul_zero, zero_add]
```

Cái lợi giống như trong Lean 3: dòng được in ra tốn ít công kiểm tra, và nó không phụ thuộc vào việc tìm kiếm. Một thay đổi sau này của thư viện không thể khiến việc tìm kiếm chọn một bổ đề khác trong tệp của bạn. Giới hạn là dòng đó gắn với các tên của thư viện. Khi một bổ đề bị đổi tên hoặc trở nên lỗi thời, dòng đó hỏng, trong khi lời gọi `simp` có thể vẫn chạy được. Hơn nữa, một danh sách `simp only` có thể dài và khó đọc. Mathlib giữ `simp` không có danh sách ở bước cuối của một chứng minh, và yêu cầu `simp only` ở những chỗ khác, để một thay đổi của tập các bổ đề simp làm hỏng ít chứng minh hơn.
:::
