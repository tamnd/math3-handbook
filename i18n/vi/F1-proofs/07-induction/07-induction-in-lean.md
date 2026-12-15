---
title: Quy nạp trong Lean
source: content/F1-proofs/07-induction/07-induction-in-lean.md
source_hash: "3ce4d55d"
translator: agent
reviewed_by: ""
---

Mục này viết hai chứng minh của chương bằng Lean: tổng Gauss và tổng các số lẻ. Cũng như ở @sec:functions-in-lean, bạn không cần chạy Lean để đọc mục này. Mục đích là để bạn thấy bước cơ sở và bước quy nạp dưới một dạng mà máy kiểm tra được. Bạn cũng học hình dạng của hai mục tiêu mà Lean đưa ra cho bạn.

## Các số tự nhiên trong Lean

Lean định nghĩa các số tự nhiên như ở @def:natural-numbers, bằng số không và số liền sau:

```lean
inductive Nat where
  | zero : Nat
  | succ (n : Nat) : Nat
```

Định nghĩa này nói: một số tự nhiên hoặc là `zero`, hoặc là `succ n` với một số tự nhiên `n` nào đó, và không có số nào khác. Lean viết `ℕ` cho `Nat`, `0` cho `zero` và `n + 1` cho `succ n`. Cụm từ “không có số nào khác” chính là tiên đề quy nạp. Từ định nghĩa này, Lean tự tạo ra một nguyên lý quy nạp, `Nat.rec`, và nó chấp nhận các định nghĩa bằng đệ quy trên `ℕ`.

## Một tổng định nghĩa bằng đệ quy

Sau đây là tổng $0 + 1 + \dots + n$, được định nghĩa bằng đệ quy như ở @def:sum-notation:

```lean
def sumTo : ℕ → ℕ
  | 0 => 0
  | n + 1 => sumTo n + (n + 1)

#eval sumTo 100   -- 5050
```

Hai dòng bắt đầu bằng `|` là hai đẳng thức của phép đệ quy: giá trị tại 0, và giá trị tại $n + 1$ tính từ giá trị tại $n$. Lean kiểm tra rằng mỗi lời gọi `sumTo` ở vế phải đều tại một số nhỏ hơn, nên định nghĩa xác định đúng một hàm, như @prop:recursion-unique nói. Lệnh `#eval` tính ra giá trị 5050 trong câu chuyện ở @sec:induction-proofs.

## Tactic induction

Bây giờ đến tổng Gauss, @prop:gauss-sum, cho hàm này. Ta phát biểu nó không có phép chia, dưới dạng $2 \cdot \operatorname{sumTo}(n) = n(n + 1)$, vì phép chia trong `ℕ` làm tròn xuống:

```lean
theorem two_mul_sumTo (n : ℕ) : 2 * sumTo n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    rw [sumTo, mul_add, ih]
    ring
```

Tactic `induction n` áp dụng @thm:induction cho mục tiêu. Nó để lại hai mục tiêu, mỗi mục tiêu ứng với một dòng của định nghĩa `ℕ`.

- Mục tiêu `zero` là bước cơ sở: `2 * sumTo 0 = 0 * (0 + 1)`. Cả hai vế đều tính ra 0, và `rfl` (viết tắt của “reflexivity”, tính phản xạ) kiểm tra rằng chúng bằng nhau bằng cách tính chúng.
- Mục tiêu `succ k ih` là bước quy nạp. Lean cho nó một số `k` và giả thiết quy nạp `ih : 2 * sumTo k = k * (k + 1)`. Mục tiêu là `2 * sumTo (k + 1) = (k + 1) * (k + 1 + 1)`.

Các tên `k` và `ih` sau `succ` là do ta chọn. Chúng đóng vai trò của câu “cho $k \in \mathbb{N}$, và giả sử $P(k)$” trong khuôn mẫu ở @sec:induction-proofs.

Trong bước quy nạp, `rw [sumTo]` viết lại `sumTo (k + 1)` theo đẳng thức thứ hai của định nghĩa, nên mục tiêu trở thành `2 * (sumTo k + (k + 1)) = ...`. Sau đó `mul_add` nhân phá ngoặc, thành `2 * sumTo k + 2 * (k + 1)`. Bây giờ `rw [ih]` dùng giả thiết quy nạp, và thay `2 * sumTo k` bằng `k * (k + 1)`. Phần còn lại là đẳng thức
$$ k(k + 1) + 2(k + 1) = (k + 1)(k + 2) , $$
và đó là đại số phổ thông. Tactic `ring` chứng minh các đẳng thức suy ra từ các quy tắc của một vành giao hoán, và nó đóng mục tiêu. Đây là chuỗi bước của chứng minh @prop:gauss-sum. Tổng đến $k + 1$ bằng tổng đến $k$ cộng thêm một số hạng, giả thiết quy nạp thay thế tổng đến $k$, và đại số làm nốt phần còn lại.

## Tổng trong Mathlib

Mathlib viết tổng $\sum_{i=0}^{n-1} f(i)$ là `∑ i ∈ Finset.range n, f i`. Ở đây `Finset.range n` là tập hữu hạn $\{0, 1, \dots, n - 1\}$, có $n$ phần tử. Bổ đề `Finset.sum_range_succ` là quy tắc đệ quy của @def:sum-notation:
$$ \sum_{i=0}^{n} f(i) = \left( \sum_{i=0}^{n-1} f(i) \right) + f(n) . $$
Với bổ đề này, chứng minh tổng Gauss cho tổng của Mathlib có cùng hình dạng:

```lean
theorem gauss_sum (n : ℕ) :
    2 * (∑ i ∈ Finset.range (n + 1), i) = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, mul_add, ih]
    ring
```

Bây giờ bước cơ sở là `2 * (∑ i ∈ Finset.range 1, i) = 0 * (0 + 1)`, và tactic `simp` rút gọn cả hai vế về 0. Tổng các số lẻ, @ex:ind-odd-sum, là cùng chứng minh đó với một số hạng khác:

```lean
theorem odd_sum (n : ℕ) :
    ∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2 := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    ring
```

Ở đây tổng có $n$ số hạng, $1 + 3 + \dots + (2n - 1)$, nên mệnh đề không cần dịch chỉ số đi một. Trong bước quy nạp, sau hai lần viết lại, mục tiêu là $k^2 + (2k + 1) = (k + 1)^2$, và `ring` chứng minh nó.

Mathlib có nhiều kết quả của chương này dưới các tên riêng. Tổng Gauss là `Finset.sum_range_id_mul_two`, dưới dạng $(\sum_{i < n} i) \cdot 2 = n(n - 1)$; tổng cấp số nhân @prop:finite-geometric-sum là `geom_sum_eq`; định lý nhị thức là `add_pow`. Giai thừa, các số Fibonacci và các hệ số nhị thức là `Nat.factorial`, `Nat.fib` và `Nat.choose`. Mathlib định nghĩa `Nat.choose` bằng quy tắc Pascal, như @def:binomial-coefficient làm, và quy tắc Pascal là bổ đề `Nat.choose_succ_succ`. Quy nạp từ một số bắt đầu $m$, như ở @cor:ind-start-at-m, là `Nat.le_induction`, và quy nạp mạnh là `Nat.strong_induction_on`. Phần tử nhỏ nhất của @thm:well-ordering, cho một tính chất mà một số tự nhiên nào đó có, là `Nat.find`.

::: check chk:ind-lean
1. Hai mục tiêu mà `induction n` để lại cho mệnh đề `P n` là gì?
2. Trong chứng minh `two_mul_sumTo`, mục tiêu nói gì sau `rw [sumTo, mul_add, ih]`?
3. Vì sao mệnh đề của `two_mul_sumTo` dùng $2 \cdot \operatorname{sumTo}(n)$ chứ không dùng $\operatorname{sumTo}(n) = n(n + 1)/2$?
:::
