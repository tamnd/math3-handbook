---
title: Bài tập
source: content/F4-formal-mathematics/05-mathlib-layout/exercises.md
source_hash: "aa62da3b"
translator: agent
reviewed_by: ""
---

::: exercise exr:mlib-guess-ten {level=1 lean=true}
Hãy đoán tên của mười sự kiện sau từ các quy ước của Mục 5.5, rồi kiểm tra mỗi phỏng đoán bằng `#check`: $a + b = b + a$; $a \cdot (b \cdot c) = (a \cdot b) \cdot c$; $a + 0 = a$; $a \cdot 0 = 0$; $a - a = 0$; $a < b \to b < c \to a < c$; $a \le b \to b \le a \to a = b$; $0 \le |a|$; $0 < a \to 0 < b \to 0 < a + b$; $\neg (a < a)$.
:::

::: exercise exr:mlib-find-files {level=1 lean=true}
Với hàm `F4.moduleOf` của Mục 5.2, hãy tìm các mô-đun khai báo `Finset.card`, `Real.sqrt`, `Matrix.det`, `Nat.gcd` và `ZMod`. Với mỗi cái, hãy nói thư mục cấp trên cùng có phải là thư mục bạn chờ đợi hay không.
:::

::: exercise exr:mlib-read-header {level=1}
Đây là phần đầu của một tệp theo phong cách của Mathlib.

```text
module

public import Mathlib.Algebra.Order.Ring.Lemmas
public import Mathlib.Data.Nat.Prime.Defs
import Mathlib.Tactic.NormNum

/-!
# Primes are at least two
-/
```

(a) Tệp này import những tệp nào? (b) Một tệp `B` import tệp này và không import gì khác. `B` dùng được tệp nào trong ba tệp? (c) Độ sâu của tệp này là bao nhiêu nếu ba tệp được import có độ sâu 40, 30 và 55?
:::

::: exercise exr:mlib-dot-read {level=1 lean=true}
Cho `h : a ≤ b` và `h' : b ≤ c` với các số thực, và cho `hp : p.Prime` với một số tự nhiên `p`. Hãy nói mỗi hạng thức thay cho cái gì, rồi kiểm tra bằng `#check`: `h.trans h'`, `h.antisymm`, `hp.two_le`, `hp.pos`, `p.succ`.
:::

::: exercise exr:mlib-names-to-statements {level=2 lean=true}
Hãy viết phát biểu của năm định lý này từ tên của chúng, rồi so sánh với `#check`: `mul_self_nonneg`, `Nat.lt_succ_iff`, `neg_add_cancel`, `abs_sub_comm`, `Nat.le_of_lt_succ`.
:::

::: exercise exr:mlib-import-chain {level=2 lean=true}
Tệp `Mathlib.LinearAlgebra.Dimension.Finrank` import `Mathlib.Order.Basic` qua các tệp khác. Hãy tìm một chuỗi import từ tệp thứ nhất tới tệp thứ hai bằng cách đọc các phần đầu tệp. Chuỗi của bạn dài bao nhiêu, và độ dài nhỏ nhất mà độ sâu của hai tệp cho phép là bao nhiêu?
:::

::: exercise exr:mlib-namespace-file {level=2 lean=true}
Hãy viết một tệp với một không gian tên `F4.Seq` định nghĩa `/-- The sum of the first n odd numbers. -/ def oddSum : ℕ → ℕ` bằng đệ quy, và chứng minh `oddSum n = n ^ 2` thành một định lý `oddSum_eq_sq`. Hãy dùng định lý này bên ngoài không gian tên hai lần: một lần với tên đầy đủ của nó, và một lần sau `open F4.Seq in`.
:::

::: exercise exr:mlib-section-variables {level=2 lean=true}
Hãy phát biểu ba sự kiện về một thứ tự tuyến tính trong một section với `variable {α : Type*} [LinearOrder α] (a b c : α)`: `min a b ≤ a`, `min a b = min b a`, và `max a b ≤ c ↔ a ≤ c ∧ b ≤ c`. Hãy chứng minh mỗi sự kiện bằng một định lý của Mathlib. Sau đó dùng `#check` cho mỗi định lý sau khi kết thúc section, và nói mỗi định lý đã nhận những biến nào.
:::

::: exercise exr:mlib-lint-repair {level=2 lean=true}
Tệp này có bốn lỗi mà `#lint` hoặc các linter của Lean tìm ra. Hãy tìm chúng, và sửa tệp để `#lint` qua được.

```text
namespace F4

def sq (n : ℕ) : ℕ := n * n

theorem sq_pos (n : ℕ) (h : 0 < n) (m : ℕ) : 0 < sq n := by
  unfold sq
  exact Nat.mul_pos h h

@[simp] theorem sq_add_zero (n : ℕ) : sq (n + 0) = n * n := rfl

theorem sq_le (n : ℕ) (h : 1 ≤ n) : n ≤ sq n := Nat.le_mul_self n

end F4
```
:::

::: exercise exr:mlib-folder-count {level=3 compute=true}
Hãy chạy `examples/F4/mathlibstats` trên một bản checkout của Mathlib, và đếm số tệp và số dòng của `NumberTheory`. Sau đó đếm các dòng bắt đầu bằng `theorem` hoặc `lemma` trong mỗi thư mục cấp trên cùng, và cho năm thư mục có nhiều định lý nhất trên mỗi nghìn dòng. Vì sao đây không phải là số định lý?
:::

::: exercise exr:mlib-rename {level=3 lean=true}
Các định lý này đúng, nhưng tên của chúng vi phạm các quy ước của Mục 5.5. Hãy cho mỗi định lý một tên mà Mathlib sẽ đặt, và kiểm tra bằng `#check` xem Mathlib đã có nó chưa.

```text
theorem positive_product (a b : ℝ) (ha : 0 < a) (hb : 0 < b) : 0 < a * b := mul_pos ha hb
theorem SquareNonneg (a : ℝ) : 0 ≤ a * a := mul_self_nonneg a
theorem le_from_lt (a b : ℕ) (h : a < b) : a ≤ b := le_of_lt h
theorem two_times (n : ℕ) : n + n = 2 * n := (two_mul n).symm
theorem prime_ge_2 (p : ℕ) (hp : p.Prime) : 2 ≤ p := hp.two_le
```
:::

::: exercise exr:mlib-reverse-closure {level=3 compute=true}
Hãy thêm vào `examples/F4/mathlibstats` một hàm đếm, với một tệp $b$, các tệp import $b$ trực tiếp hoặc qua các tệp khác. Hãy kiểm thử nó trên `tiny` (Mục 5.3), rồi trên `Mathlib.Order.Basic` và `Mathlib.LinearAlgebra.FiniteDimensional.Lemmas` tại phiên bản cố định; văn bản cho 7933 và 1673. Vì sao một thay đổi ở một tệp có số đếm lớn tốn kém hơn một thay đổi ở một tệp có độ sâu lớn?
:::

::: exercise exr:mlib-depth-proof {level=3}
Cho $G$ là một đồ thị có hướng hữu hạn không có chu trình. (a) Chứng minh rằng $G$ có một đỉnh không có cạnh đi ra. (b) Chứng minh rằng các đỉnh của $G$ có thể được liệt kê sao cho mỗi cạnh đi từ một đỉnh đứng sau tới một đỉnh đứng trước. (c) Hãy giải thích @alg:mlib-count có thể cho một danh sách như thế ra sao, và vì sao đây là một thứ tự mà theo đó các tệp có thể được biên dịch.
:::

::: exercise exr:mlib-one-library {level=4 source=mathlib2020}
Hãy đọc bài báo năm 2020 về Mathlib, về cộng đồng và thiết kế của nó. Hãy viết một trang với hai lý do cho một thư viện duy nhất thay vì một lõi với các dự án riêng rẽ, và hai cái giá của nó. Hãy dùng các số đếm của chương này làm bằng chứng.
:::

::: exercise exr:mlib-port {level=4 source=baanen2025}
Hãy đọc phần kể về việc chuyển từ Lean 3 sang Lean 4 trong bài báo năm 2025 về việc bảo trì Mathlib. Hãy nói vì sao việc chuyển đổi đi theo thứ tự của đồ thị import, và @fig:mlib-import-depth nói gì về thời gian nó đã tốn. Hãy nêu một thay đổi của các quy ước đặt tên đi kèm với Lean 4.
:::
