---
title: Các hệ thống số trong Lean
source: content/F1-proofs/11-n-to-q/07-numbers-in-lean.md
source_hash: "8bafad73"
translator: agent
reviewed_by: ""
---

Mục này xây dựng một bản sao của các số tự nhiên trong Lean, định nghĩa phép cộng trên nó bằng đệ quy, và chứng minh hai quy tắc của @sec:nat-arithmetic. Sau đó mục này cho thấy Mathlib lưu trữ các số hữu tỉ như thế nào, rồi phát biểu và chứng minh lỗ hổng của @prop:rationals-gap. Cũng như ở @sec:cardinality-in-lean, bạn có thể đọc mục này mà không cần chạy Lean. Mọi đoạn mã đều đã được kiểm tra bằng Lean 4 và Mathlib.

## Một hệ Peano dưới dạng kiểu quy nạp

Lean có các số tự nhiên của riêng nó, kiểu `ℕ` của @sec:induction-in-lean. Để thấy các tiên đề hoạt động, ta tạo một bản sao của kiểu này dưới một tên mới, và không dùng gì mà Lean biết về `ℕ`:

```lean
inductive MyNat where
  | zero : MyNat
  | succ (n : MyNat) : MyNat
  deriving Repr
```

Từ `inductive` nói rằng các phần tử của `MyNat` đúng là những phần tử mà hai dòng kia xây dựng: `zero`, và `succ n` với mỗi phần tử `n`. Vậy các phần tử là `zero`, `succ zero`, `succ (succ zero)`, và cứ thế. Dòng `deriving Repr` cho phép Lean in ra các phần tử.

Kiểu `MyNat` với phần tử đầu `zero` và bước `succ` là một hệ Peano (@def:peano-system), và Lean chứng minh ba tiên đề từ định nghĩa. Hai hàm tạo khác nhau cho các phần tử khác nhau, nên `succ n ≠ zero`: đây là tiên đề 2. Mỗi hàm tạo là đơn ánh, và Lean đặt tên bổ đề này là `MyNat.succ.inj`: đây là tiên đề 1. Và Lean tạo ra một nguyên lý quy nạp `MyNat.rec`, mà tactic `induction` dùng đến: đây là tiên đề 3. Trong Lean, các tiên đề không phải là giả định. Chúng đi kèm với định nghĩa của kiểu.

## Định nghĩa bằng đệ quy

Định lý đệ quy (@thm:recursion-theorem) cũng có sẵn. Một hàm trên `MyNat` có thể được định nghĩa bằng một dòng cho `zero` và một dòng cho `succ n` có dùng giá trị tại `n`. Sau đây là phép cộng, với hai quy tắc của @eq:nq-add:

```lean
namespace MyNat

def add : MyNat → MyNat → MyNat
  | m, zero => m
  | m, succ n => succ (add m n)

def toNat : MyNat → Nat
  | zero => 0
  | succ n => toNat n + 1

#eval add (succ (succ zero)) (succ zero)
-- MyNat.succ (MyNat.succ (MyNat.succ (MyNat.zero)))
#eval toNat (add (succ (succ zero)) (succ zero))   -- 3
```

Dòng `namespace MyNat` đặt các tên theo sau vào dưới `MyNat`, nên `add` có tên đầy đủ là `MyNat.add`, và nó không trùng với phép cộng của chính Lean. Hàm `toNat` biến một phần tử của `MyNat` thành một số thông thường, để ta đọc được kết quả: $2 + 1 = 3$. Lean kiểm tra rằng mỗi lời gọi đệ quy đều trên một đối số nhỏ hơn, ở đây là `n` thay vì `succ n`. Sau đó nó biến hai dòng thành một lần dùng `MyNat.rec`, đóng vai trò của định lý đệ quy.

## Chứng minh bằng quy nạp

Các quy tắc của @eq:nq-add đúng theo định nghĩa, nên Lean chứng minh chúng bằng `rfl`, tactic kiểm tra rằng hai vế tính ra cùng một thứ. Các quy tắc của @lem:nq-add-left và @prop:nat-add-comm cần đến quy nạp:

```lean
theorem add_zero (m : MyNat) : add m zero = m := rfl

theorem add_succ (m n : MyNat) : add m (succ n) = succ (add m n) := rfl

theorem zero_add (n : MyNat) : add zero n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [add_succ, ih]

theorem succ_add (m n : MyNat) : add (succ m) n = succ (add m n) := by
  induction n with
  | zero => rfl
  | succ k ih => rw [add_succ, ih, add_succ]

theorem add_comm (m n : MyNat) : add m n = add n m := by
  induction n with
  | zero => rw [add_zero, zero_add]
  | succ k ih => rw [add_succ, succ_add, ih]
```

Mỗi chứng minh chính là chứng minh trong bài. Tactic `induction n with` tách mục tiêu thành bước cơ sở `zero` và bước `succ k`, trong đó `ih` là giả thiết quy nạp cho `k`. Tactic `rw` viết lại mục tiêu bằng một đẳng thức, từ trái sang phải. Trong `zero_add`, bước quy nạp có mục tiêu `add zero (succ k) = succ k`. Phép viết lại bằng `add_succ` biến nó thành `succ (add zero k) = succ k`, và phép viết lại bằng `ih : add zero k = k` biến nó thành `succ k = succ k`, mục tiêu mà `rw` tự đóng lại. Trong `add_comm`, bước quy nạp dùng @eq:nq-add, phần 2 của @lem:nq-add-left và giả thiết quy nạp, theo thứ tự của chứng minh @prop:nat-add-comm.

Phép nhân làm theo cùng cách, với các quy tắc của @eq:nq-mul:

```lean
def mul : MyNat → MyNat → MyNat
  | _, zero => zero
  | m, succ n => add (mul m n) m

theorem zero_mul (n : MyNat) : mul zero n = zero := by
  induction n with
  | zero => rfl
  | succ k ih =>
    show add (mul zero k) zero = zero
    rw [ih]
    rfl

end MyNat
```

Dòng `show` viết mục tiêu dưới dạng mà định nghĩa của `mul` cho ra, để phép viết lại bằng `ih` tìm được `mul zero k`. Các bài tập tiếp tục với tính kết hợp, quy tắc $s(m) \cdot n = mn + n$, và luật giản ước. Natural Number Game chứng minh mọi quy tắc của @sec:nat-arithmetic theo cách này, từng màn một [@buzzard2023].

## Các số hữu tỉ trong Mathlib

Mathlib không xây dựng `ℚ` như một tập thương. Thay vào đó, nó dùng @prop:nq-lowest-terms: một số hữu tỉ là một cấu trúc gồm một tử số `num : ℤ`, một mẫu số `den : ℕ`, một chứng minh rằng `den ≠ 0`, và một chứng minh rằng `num` và `den` không có thừa số chung. Mỗi lớp các cặp của @def:rat-pair có đúng một đại diện như vậy, nên hai cách mô tả cho cùng các số. Dạng tối giản làm cho việc kiểm tra đẳng thức trở nên dễ: hai số hữu tỉ bằng nhau khi tử số của chúng bằng nhau và mẫu số của chúng bằng nhau. Cái giá phải trả là mỗi phép toán phải rút gọn kết quả của nó:

```lean
#eval (1 : ℚ) / 3 + 1 / 6      -- 1 / 2
#eval ((6 : ℚ) / 8).num        -- 3
#eval ((6 : ℚ) / 8).den        -- 4

example : (2 : ℚ) / 4 = 1 / 2 := by norm_num
```

Tactic `norm_num` tính toán với các số cụ thể và chứng minh đẳng thức. Mathlib thì xây dựng các số thực như một tập thương: một số thực là một lớp các dãy Cauchy các số hữu tỉ, như ở @sec:reals-preview.

## Lỗ hổng trong Lean

Sau đây là @prop:rationals-gap trong Lean. Mệnh đề `IsLUB S b` nói rằng `b` là một cận trên nhỏ nhất của tập `S`. Định lý thứ nhất là @thm:no-rational-square-two, lấy từ `irrational_sqrt_two` của Mathlib.

```lean
theorem no_rat_sq_two (q : ℚ) : q * q ≠ 2 := by
  intro h
  apply irrational_sqrt_two
  refine ⟨|q|, ?_⟩
  have h2 : (q : ℝ) * q = 2 := by exact_mod_cast h
  rw [Rat.cast_abs, ← Real.sqrt_mul_self_eq_abs, h2]

theorem rationals_gap : ¬ ∃ b : ℚ, IsLUB {q : ℚ | q * q < 2} b := by
  rintro ⟨b, hub, hlub⟩
  have h1 : (1 : ℚ) ≤ b := hub (show (1 : ℚ) * 1 < 2 by norm_num)
  have hb : 0 < b := by linarith
  rcases lt_trichotomy (b * b) 2 with h | h | h
  · -- b is in the set, and 4b/(b^2+2) is a larger element
    have hd : 0 < b * b + 2 := by positivity
    have hp : 4 * b / (b * b + 2) * (4 * b / (b * b + 2)) < 2 := by
      rw [div_mul_div_comm, div_lt_iff₀ (by positivity)]
      nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr h)]
    have hle := hub hp
    rw [div_le_iff₀ hd] at hle
    nlinarith [mul_pos hb (sub_pos.mpr h)]
  · exact no_rat_sq_two b h
  · -- (b^2+2)/(2b) is a smaller upper bound
    have hc0 : 0 < (b * b + 2) / (2 * b) := by positivity
    have hc2 : 2 < (b * b + 2) / (2 * b) * ((b * b + 2) / (2 * b)) := by
      rw [div_mul_div_comm, lt_div_iff₀ (by positivity)]
      nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr h)]
    have hc : (b * b + 2) / (2 * b) ∈ upperBounds {q : ℚ | q * q < 2} := by
      intro q hq
      simp only [Set.mem_ofPred_eq] at hq
      by_contra hqc
      push Not at hqc
      have := mul_lt_mul'' hqc hqc hc0.le hc0.le
      linarith
    have hbc := hlub hc
    rw [le_div_iff₀ (by positivity)] at hbc
    nlinarith
```

Chứng minh `no_rat_sq_two` biến một số hữu tỉ $q$ với $q^2 = 2$ thành mệnh đề $\sqrt2 = \lvert q \rvert$ là số hữu tỉ, điều mà Mathlib bác bỏ. Chứng minh `rationals_gap` đi theo chứng minh trong bài. Nó giả sử có một cận trên nhỏ nhất `b`, với `hub` nói rằng `b` là một cận trên và `hlub` nói rằng nó là cận trên nhỏ nhất. Vì $1$ thuộc tập nên $b \geq 1 > 0$. Tactic `rcases lt_trichotomy` tách thành ba trường hợp $b^2 < 2$, $b^2 = 2$ và $b^2 > 2$.

- Nếu $b^2 < 2$ thì số $\frac{4b}{b^2 + 2}$ của phần 2 thuộc tập, nên nó nhỏ hơn hoặc bằng $b$, và `nlinarith` tìm ra mâu thuẫn với $b^2 < 2$.
- Trường hợp $b^2 = 2$ bị loại trừ bởi `no_rat_sq_two`.
- Nếu $b^2 > 2$ thì số $c = N(b) = \frac{b^2 + 2}{2b}$ của phần 3 là một cận trên, nên $b \leq c$ theo `hlub`, và `nlinarith` tìm ra mâu thuẫn với $c < b$.

Các tactic `positivity`, `linarith` và `nlinarith` chứng minh các bước đại số: `positivity` chứng minh rằng một biểu thức là dương, `linarith` kết hợp các bất đẳng thức tuyến tính, và `nlinarith` còn nhân các giả thiết với nhau. Bổ đề `div_lt_iff₀` và các bổ đề cùng họ khử mẫu số. Phần việc mà bài làm bằng tay với @eq:nq-newton thì các tactic làm bằng tìm kiếm.

::: check chk:nq-lean
1. Bổ đề `MyNat.succ.inj` biểu diễn tiên đề nào trong ba tiên đề Peano?
2. Trong chứng minh `succ_add`, mục tiêu ở bước `succ k` trước lần viết lại đầu tiên là gì?
3. `#eval ((10 : ℚ) / (-4)).den` in ra gì, và vì sao kết quả không phải là $-4$?
:::
