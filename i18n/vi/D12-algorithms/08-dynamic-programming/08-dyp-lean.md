---
title: "Hệ thức truy hồi trong Lean"
source: content/D12-algorithms/08-dynamic-programming/08-dyp-lean.md
source_hash: "7fb1ef6e"
translator: agent
reviewed_by: ""
---

## Số Fibonacci trong Mathlib {#sec:dyp-lean-link link=F4}

Mục này nối chương với F4, và phần còn lại của sách không phụ thuộc vào nó. Mathlib định nghĩa `Nat.fib` bằng một vòng lặp truyền một cặp số, gần giống như `FibTable`, và chứng minh hệ thức truy hồi `Nat.fib_add_two`. Đoạn mã viết lại phiên bản dùng cặp dưới tên `fibPair` và chứng minh rằng nó tính `Nat.fib`. Chứng minh là một phép quy nạp theo $n$, và bước quy nạp là hệ thức truy hồi.

```lean
def fibPair : ℕ → ℕ × ℕ
  | 0 => (0, 1)
  | n + 1 => ((fibPair n).2, (fibPair n).1 + (fibPair n).2)

def fastFib (n : ℕ) : ℕ := (fibPair n).1

theorem fibPair_eq (n : ℕ) : fibPair n = (Nat.fib n, Nat.fib (n + 1)) := by
  induction n with
  | zero => simp [fibPair]
  | succ n ih => simp [fibPair, ih, Nat.fib_add_two]

theorem fastFib_eq (n : ℕ) : fastFib n = Nat.fib n := by
  simp [fastFib, fibPair_eq]

#eval fastFib 90
-- 2880067194370816120
```

Định lý `fibPair_eq` là bất biến của vòng lặp trong @sec:dyp-subproblems: sau $n$ bước, cặp chứa $(F_n, F_{n+1})$. Mỗi lời gọi `fibPair` ở dòng thứ hai có cùng đối số $n$. Mã đã biên dịch tính cặp một lần cho mỗi $n$, nên `#eval fastFib 90` trả về ngay.

## Tam giác Pascal và số Catalan

Một hàng của tam giác Pascal là một bảng được tính từ hàng phía trên nó. Hàm `pascalRow` cộng hàng với chính nó khi dịch đi một vị trí. Ví dụ thứ nhất kiểm tra hàng 6 với `Nat.choose` bằng `decide`. Ví dụ thứ hai là hệ thức truy hồi `Nat.choose_succ_succ`, là quy tắc điền bảng này. Ví dụ thứ ba là hệ thức truy hồi `catalan_succ` của số Catalan, số này đếm các thứ tự nhân của một dãy ma trận trong @sec:dyp-chains.

```lean
def pascalRow : ℕ → List ℕ
  | 0 => [1]
  | n + 1 => List.zipWith (· + ·) (0 :: pascalRow n) (pascalRow n ++ [0])

#eval pascalRow 6
-- [1, 6, 15, 20, 15, 6, 1]

example : pascalRow 6 = (List.range 7).map (Nat.choose 6) := by decide

example (n k : ℕ) : (n + 1).choose (k + 1) = n.choose k + n.choose (k + 1) :=
  Nat.choose_succ_succ n k

example (n : ℕ) : catalan (n + 1) = ∑ i : Fin n.succ, catalan i * catalan (n - i) :=
  catalan_succ n

#eval (List.range 8).map catalan
-- [1, 1, 2, 5, 14, 42, 132, 429]
```

## Dãy con chung bằng vét cạn

Định nghĩa `lcsLength` đi theo đúng @def:dyp-lcs. Nó liệt kê cả $2^m$ dãy con của `xs` bằng `List.sublists`, giữ lại các dãy là dãy con của `ys`, và lấy độ dài lớn nhất. Đây là phép tìm kiếm theo hàm mũ mà @thm:dyp-lcs tránh được, nhưng với các từ có độ dài 7 thì nó đủ để kiểm tra ví dụ của @fig:dyp-lcs-table.

```lean
def lcsLength (xs ys : List Char) : ℕ :=
  ((xs.sublists.filter (fun s => decide (s.Sublist ys))).map List.length).foldr max 0

def x : List Char := ['A', 'L', 'G', 'E', 'B', 'R', 'A']
def y : List Char := ['L', 'I', 'B', 'R', 'A', 'R', 'Y']

#eval lcsLength x y
-- 4

example : ['L', 'B', 'R', 'A'].Sublist x ∧ ['L', 'B', 'R', 'A'].Sublist y := by decide

example : ∀ s ∈ x.sublists, s.Sublist y → s.length ≤ 4 := by decide +kernel

example (s : List Char) : s ∈ x.sublists ↔ s.Sublist x := List.mem_sublists
```

Mathlib viết `List.Sublist s x` cho “$s$ là một dãy con của $x$”, và `List.mem_sublists` nói rằng `x.sublists` liệt kê đúng các dãy này. Ví dụ thứ nhất cho thấy LBRA là dãy con chung của ALGEBRA và LIBRARY. Ví dụ thứ hai kiểm tra cả 128 dãy con của ALGEBRA và cho thấy không dãy nào dài hơn 4 là dãy con của LIBRARY. Vậy $\operatorname{lcs}(\text{ALGEBRA}, \text{LIBRARY}) = 4$, như trong @fig:dyp-lcs-table. Tùy chọn `decide +kernel` cho kernel đánh giá trực tiếp thủ tục quyết định, cách này nhanh hơn cho phép tìm kiếm này.
