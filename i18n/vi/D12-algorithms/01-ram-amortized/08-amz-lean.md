---
title: "Chi phí trong Lean"
source: content/D12-algorithms/01-ram-amortized/08-amz-lean.md
source_hash: "12bb25eb"
translator: agent
reviewed_by: ""
---

Lean không biết máy RAM theo từ, và Mathlib không có khái niệm thời gian chạy của một chương trình. Cách làm thường dùng là viết số bước dưới dạng một hàm đặt cạnh thuật toán, và chứng minh các tính chất của hàm đó. Mục này làm như vậy cho thuật toán Euclid và cho bộ đếm nhị phân, rồi kiểm tra tổng các lần sao chép của mảng động. Các đoạn mã biên dịch được với Lean 4.36.0 và Mathlib. Phương pháp thế năng và các cận của chương này không có trong Mathlib.

## Một bộ đếm bước

Hàm `euclidSteps a b` đếm số lượt của vòng lặp trong @alg:euclid. Nó gọi chính nó trên $(b, a \bmod b)$, như vòng lặp làm. Lean chỉ chấp nhận phép đệ quy khi có một độ đo giảm ở mỗi lần gọi, và đây là biến thiên của @prop:amz-euclid-variant. Dòng `termination_by b` gọi tên biến thiên, và `decreasing_by` chứng minh rằng $a \bmod b < b$ khi $b \neq 0$.

```lean
/-- The number of passes of Euclid's loop on `(a, b)`. -/
def euclidSteps (a b : ℕ) : ℕ :=
  if h : b = 0 then 0 else 1 + euclidSteps b (a % b)
termination_by b
decreasing_by exact Nat.mod_lt a (Nat.pos_of_ne_zero h)

#eval euclidSteps 89 55   -- 9

theorem euclidSteps_le (a b : ℕ) : euclidSteps a b ≤ b := by
  induction b using Nat.strong_induction_on generalizing a with
  | _ b ih =>
    rw [euclidSteps]
    split_ifs with h
    · omega
    · have hr := Nat.mod_lt a (Nat.pos_of_ne_zero h)
      have := ih (a % b) hr b
      omega
```

Cặp (89, 55) gồm hai số Fibonacci liên tiếp cần 9 lượt. Định lý là cận thứ nhất của @prop:amz-euclid-variant, nhiều nhất $b$ lượt, được chứng minh bằng quy nạp mạnh (@thm:strong-induction) theo $b$. Chiến thuật `rw [euclidSteps]` mở một bước của định nghĩa, và `split_ifs` cho hai trường hợp $b = 0$ và $b \neq 0$. Trong trường hợp thứ hai, giả thiết quy nạp tại $a \bmod b < b$ cho nhiều nhất $a \bmod b$ lượt sau lượt đầu tiên, và `omega` cộng thêm 1. Cận $2 \lfloor \log_2 b \rfloor + 2$ cần @prop:div-euclid-halving và một phép quy nạp theo từng hai lượt một.

## Bộ đếm

Bộ đếm là một danh sách các bit, bit thấp nhất đứng đầu. Hàm `incr` trả về danh sách mới và số bit bị lật, và `run n` trả về các bit sau $n$ phép tăng cùng tổng số lần lật.

```lean
/-- One increment of a binary counter, lowest bit first.
It returns the new bits and the number of bits flipped. -/
def incr : List Bool → List Bool × ℕ
  | [] => ([true], 1)
  | false :: bs => (true :: bs, 1)
  | true :: bs => (false :: (incr bs).1, (incr bs).2 + 1)

/-- The bits after `n` increments from zero, and the total number of flips. -/
def run : ℕ → List Bool × ℕ
  | 0 => ([], 0)
  | n + 1 => ((incr (run n).1).1, (run n).2 + (incr (run n).1).2)

#eval run 16   -- ([false, false, false, false, true], 31)

example : ∀ n < 65, (run n).2 + (run n).1.count true = 2 * n := by decide
```

Kết quả cho biết 16 phép tăng để lại các bit 10000 và lật 31 bit, như trong @fig:amz-counter. Dòng cuối là @thm:amz-counter dưới dạng $\text{flips} + s(n) = 2n$, trong đó `count true` là số chữ số một $s(n)$. Chiến thuật `decide` tính giá trị của mệnh đề với mỗi $n < 65$ và như vậy kiểm tra 65 trường hợp. Đây là một phép thử, không phải một chứng minh cho mọi $n$. Một chứng minh cho mọi $n$ sẽ đi theo lập luận thế năng của @ex:amz-counter-potential, với số chữ số một làm $\Phi$.

## Lôgarit và các lần sao chép của mảng

Mathlib có hai lôgarit cơ số hai trên các số tự nhiên. `Nat.log 2 n` là $\lfloor \log_2 n \rfloor$, và `Nat.clog 2 n` là $\lceil \log_2 n \rceil$. Chứng minh của @thm:amz-dynamic-array cộng các lần sao chép $1 + 2 + \dots + 2^j$ với $2^j \le n - 1$, và đoạn mã tiếp theo kiểm tra rằng tổng này nhỏ hơn $2n$.

```lean
/-- 1 + 2 + 4 + ⋯ + 2^(k-1) = 2^k - 1. -/
theorem sum_pow_two (k : ℕ) : ∑ j ∈ Finset.range k, 2 ^ j + 1 = 2 ^ k := by
  induction k with
  | zero => simp
  | succ k ih => rw [Finset.sum_range_succ, pow_succ]; omega

/-- The doubling array copies 2^j items for each 2^j ≤ n - 1: fewer than 2n in all. -/
theorem copies_lt (n : ℕ) (hn : 2 ≤ n) :
    ∑ j ∈ Finset.range (Nat.log 2 (n - 1) + 1), 2 ^ j < 2 * n := by
  have h1 : ∑ j ∈ Finset.range (Nat.log 2 (n - 1) + 1), 2 ^ j < 2 ^ (Nat.log 2 (n - 1) + 1) :=
    Nat.geomSum_lt le_rfl (fun k hk => Finset.mem_range.mp hk)
  have h2 : 2 ^ Nat.log 2 (n - 1) ≤ n - 1 := Nat.pow_log_le_self 2 (by omega)
  rw [pow_succ] at h1
  omega

example (n : ℕ) : n < 2 ^ (Nat.log 2 n + 1) := Nat.lt_pow_succ_log_self (by norm_num) n
example (n : ℕ) : n ≤ 2 ^ Nat.clog 2 n := Nat.le_pow_clog (by norm_num) n

#eval (Nat.log 2 1000, Nat.clog 2 1000)   -- (9, 10)
```

Định lý thứ nhất là tổng cấp số nhân, chứng minh bằng quy nạp với `Finset.sum_range_succ`. Định lý thứ hai không dùng nó. Nó dùng cận `Nat.geomSum_lt`, nói rằng một tổng các lũy thừa phân biệt $2^j$ với $j < k$ nhỏ hơn $2^k$, và sự kiện `Nat.pow_log_le_self` rằng $2^{\lfloor \log_2 m \rfloor} \le m$. Sau đó `omega` hoàn tất, vì $2^{j+1} = 2 \cdot 2^j \le 2(n - 1)$ với $j$ lớn nhất. Hai ví dụ là các định nghĩa của phần nguyên dưới và phần nguyên trên theo cách nói của Mathlib, và dòng cuối cho thấy $2^9 \le 1000 \le 2^{10}$.
