---
title: "Union-find trong Lean"
source: content/D12-algorithms/05-union-find/08-dsu-lean.md
source_hash: "46460b40"
translator: agent
reviewed_by: ""
---

## Các tập rời nhau và hàm Ackermann trong Lean {#sec:dsu-lean-link link=F4}

Mục này nối chương với F4, và phần còn lại của sách không phụ thuộc vào nó. Thư viện Batteries có một rừng các tập rời nhau với hợp theo hạng và nén đường đi, và Mathlib có một dạng của hàm Ackermann. Các đoạn mã bên dưới biên dịch thành một tệp với phần đầu `import Mathlib` và `set_option autoImplicit false`, trên Lean 4.36.0. Các cận $O(m \log^{*} n)$ và $O(m \, \alpha(n))$ không có trong các thư viện.

## Cấu trúc của Batteries

`Batteries.UnionFind` giữ một mảng các nút, mỗi nút có một nút cha và một hạng. Cấu trúc cũng giữ hai chứng minh: mỗi nút cha là một chỉ số của mảng, và mỗi hạng nhỏ hơn hạng của nút cha. Chứng minh thứ hai là tính chất 1 của @prop:dsu-rank-properties. Các thao tác có các kiểu sau:

```lean
UnionFind.union : (self : UnionFind) → Fin self.size → Fin self.size → UnionFind
UnionFind.find : (self : UnionFind) → Fin self.size → (s : UnionFind) × { _root // s.size = self.size }
UnionFind.Equiv : UnionFind → ℕ → ℕ → Prop
```

Các đối số kiểu `Fin self.size` là các chỉ số đi kèm một chứng minh rằng chúng nằm trong phạm vi. Một lần tìm trả về một cấu trúc mới, cấu trúc cũ sau khi nén đường đi, cùng với gốc. Ở đây Lean không có trạng thái thay đổi được, nên mỗi thao tác trả về cấu trúc đã thay đổi. Quan hệ `Equiv u a b` nói rằng `a` và `b` có cùng gốc. Đó là quan hệ tương đương có các lớp là các tập.

```lean
open Batteries

/-- Six sets {0}, {1}, ..., {5}. -/
def six : UnionFind := (List.replicate 6 ()).foldl (fun u _ => u.push) {}

/-- The unions of {0, 1}, {2, 3} and then {1, 3}. -/
def joined : UnionFind := ((six.union! 0 1).union! 2 3).union! 1 3

#eval (joined.rootD 0, joined.rootD 3, joined.rootD 4)          -- (3, 3, 4)
#eval ((joined.checkEquivD 0 3).2, (joined.checkEquivD 0 4).2)  -- (true, false)
#eval (joined.rank 0, joined.rank 1, joined.rank 2)             -- (0, 1, 0)

/-- After `union x y`, the elements `x` and `y` are equivalent. -/
example (u : UnionFind) (x y : Fin u.size) : (u.union x y).Equiv x y :=
  UnionFind.equiv_union.2 (Or.inr (Or.inl ⟨UnionFind.Equiv.rfl, UnionFind.Equiv.rfl⟩))

/-- Ranks grow from a node to its parent. -/
example (u : UnionFind) (i : ℕ) (h : u.parent i ≠ i) : u.rank i < u.rank (u.parent i) :=
  UnionFind.rank_lt h
```

`push` thêm một tập mới gồm một phần tử, và `union!` nhận các số tự nhiên và kiểm tra phạm vi khi chạy. Kết quả cho thấy 0 và 3 có gốc 3, và 4 vẫn ở trong một tập riêng của nó. `rootD` đi theo các nút cha mà không thay đổi gì, và `checkEquivD` so sánh hai gốc. Bổ đề `equiv_union` mô tả quan hệ sau một lần hợp: `a` và `b` tương đương khi chúng đã tương đương từ trước, hoặc khi một phần tử tương đương với `x` và phần tử kia tương đương với `y`.

## Hàm Ackermann

Đoạn mã tiếp theo định nghĩa $A_k(j)$ như trong @def:dsu-ackermann. Ký hiệu `f^[i]` là hàm lặp thứ $i$ của `f`. Nó chứng minh các công thức cho $A_1$ và $A_2$ của @prop:dsu-ackermann-values, và tính $\alpha(n)$ cho các giá trị của @sec:dsu-ackermann.

```lean
/-- Ackermann's function in the form of the chapter. -/
def A : ℕ → ℕ → ℕ
  | 0, j => j + 1
  | k + 1, j => (A k)^[j + 1] j

theorem A_zero : A 0 = Nat.succ := funext fun _ => rfl

theorem A_one (j : ℕ) : A 1 j = 2 * j + 1 := by
  rw [A, A_zero, Nat.succ_iterate]; omega

theorem A_one_iterate (i j : ℕ) : (A 1)^[i] j + 1 = 2 ^ i * (j + 1) := by
  induction i with
  | zero => simp
  | succ i ih => rw [Function.iterate_succ_apply', A_one, pow_succ, mul_comm (2 ^ i) 2, mul_assoc, ← ih]; ring

theorem A_two (j : ℕ) : A 2 j + 1 = 2 ^ (j + 1) * (j + 1) := by
  rw [A]; exact A_one_iterate (j + 1) j

#eval (List.range 4).map (fun k => A k 1)   -- [2, 3, 7, 2047]

/-- The inverse α(n), the least k with n ≤ A k 1; it gives 4 for all n ≤ A 4 1. -/
def alpha (n : ℕ) : ℕ := ((List.range 4).find? (fun k => n ≤ A k 1)).getD 4

#eval [1, 2, 3, 4, 7, 8, 2047, 2048].map alpha   -- [0, 0, 1, 2, 2, 3, 3, 4]
```

`Nat.succ_iterate` nói rằng $j + 1$ áp dụng $i$ lần cho $j + i$. Chứng minh của `A_one_iterate` là phép quy nạp của @prop:dsu-ackermann-values, với đẳng thức $A_1^{(i)}(j) + 1 = 2^i(j + 1)$ tránh được phép trừ. Hàm `alpha` không tính $A_4(1)$, giá trị mà không máy tính nào có thể chứa.

## Hàm của Mathlib

`ack` của Mathlib có hai đối số: `ack 0 n = n + 1`, `ack (m + 1) 0 = ack m 1` và `ack (m + 1) (n + 1) = ack m (ack (m + 1) n)`. Các hàng của nó tăng giống các hàng của $A_k$, với các giá trị khác.

```lean
#check (ack_three : ∀ n, ack 3 n = 2 ^ (n + 3) - 3)
#check (ack_strictMono_left : ∀ n, StrictMono fun m => ack m n)
#check (not_primrec₂_ack : ¬Primrec₂ ack)
#eval (ack 3 5, ack 4 0)   -- (253, 13)
```

`ack_three` cho hàng 3 ở dạng đóng, và `ack_strictMono_left` nói rằng mỗi cột tăng thực sự theo hàng, giống tính chất 2 của @prop:dsu-ackermann-values với $j \ge 1$. `not_primrec₂_ack` là định lý của @sec:dsu-ackermann: `ack` không phải là một hàm đệ quy nguyên thủy hai đối số. Chứng minh của nó trong Mathlib chỉ ra rằng mỗi hàm đệ quy nguyên thủy nằm bên dưới một hàng nào đó của `ack`.
