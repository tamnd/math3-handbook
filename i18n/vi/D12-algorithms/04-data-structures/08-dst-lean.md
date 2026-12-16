---
title: "Cấu trúc dữ liệu trong Lean"
source: content/D12-algorithms/04-data-structures/08-dst-lean.md
source_hash: "a0b22b64"
translator: agent
reviewed_by: ""
---

## Ánh xạ trong Lean {#sec:dst-lean-link link=F4}

Mục này nối chương với F4, và phần còn lại của sách không phụ thuộc vào nó. Thư viện chuẩn của Lean có một bảng băm và một cây tìm kiếm cân bằng, cùng các bổ đề về việc các thao tác của chúng làm gì. `Std.HashMap α β` là một từ điển từ các khóa kiểu `α` tới các giá trị kiểu `β`, được lưu trong một bảng băm. `Std.TreeMap α β` là một từ điển được lưu trong một cây tìm kiếm cân bằng, được sắp thứ tự theo một phép so sánh các khóa.

```lean
def ages : Std.HashMap String ℕ :=
  ((∅ : Std.HashMap String ℕ).insert "ada" 36).insert "alan" 41 |>.insert "ada" 37

#eval ages["ada"]?    -- some 37
#eval ages["kurt"]?   -- none
#eval ages.size       -- 2

example (m : Std.HashMap String ℕ) (a b : String) (v : ℕ) (h : a ≠ b) :
    (m.insert a v)[b]? = m[b]? := by
  rw [Std.HashMap.getElem?_insert]
  simp [h]

def years : Std.TreeMap ℕ String :=
  Std.TreeMap.ofList [(1962, "AVL"), (1972, "B-tree"), (1959, "Dijkstra"), (1978, "red-black")]

#eval years.toList
-- [(1959, "Dijkstra"), (1962, "AVL"), (1972, "B-tree"), (1978, "red-black")]
#eval years.minKey?   -- some 1959
```

Ánh xạ `ages` nhận ba lần chèn, và lần chèn thứ hai của `"ada"` thay giá trị 36, như Insert của @def:dst-dictionary làm. Phép tra `m[k]?` là Search: nó cho `some v` hoặc `none`. Bổ đề thư viện `Std.HashMap.getElem?_insert` nói rằng `(m.insert k v)[a]?` là `some v` nếu `k == a`, và là `m[a]?` trong trường hợp ngược lại. `example` dùng nó cho hai khóa khác nhau: một lần chèn không thay đổi giá trị tại một khóa khác. Ánh xạ cây liệt kê các cặp của nó theo thứ tự của các khóa, như @prop:dst-inorder dự đoán, và nó tìm ra khóa nhỏ nhất.

## Đống

Thư viện Batteries, thư viện mà Mathlib dùng, có một đống max nhị phân trong một mảng và các đống nhị thức của @sec:dst-priority-queues:

```lean
#eval #[5, 2, 8, 1, 9, 3].heapSort   -- #[1, 2, 3, 5, 8, 9]

def h1 : Batteries.BinaryHeap ℕ := #[5, 2, 8, 1, 9, 3].toBinaryHeap
#eval h1.max                -- some 9
#eval h1.popMax.max         -- some 8
#eval (h1.insert 11).max    -- some 11
#eval h1.size               -- 6

def b1 : Batteries.BinomialHeap ℕ (· ≤ ·) :=
  Batteries.BinomialHeap.ofList (· ≤ ·) [12, 7, 25, 15, 28, 33, 41]
def b2 : Batteries.BinomialHeap ℕ (· ≤ ·) :=
  Batteries.BinomialHeap.ofList (· ≤ ·) [18, 3, 37, 10, 8, 29]
#eval (b1.merge b2).head?   -- some 3
#eval (b1.merge b2).size    -- 13
#eval ((b1.merge b2).deleteMin.map fun p => p.2.head?)   -- some (some 7)
#eval (b1.merge b2).toList
-- [3, 7, 8, 10, 12, 15, 18, 25, 28, 29, 33, 37, 41]
```

`Array.heapSort` sắp xếp một mảng bằng một đống. `Batteries.BinaryHeap` là một đống max với `insert`, `max` và `popMax`, phép bỏ khóa lớn nhất. `Batteries.BinomialHeap` nhận thứ tự `le` làm tham số, nên với `≤` nó là một đống min. Hai đống `b1` và `b2` chứa các khóa của @fig:dst-binomial-heap. `merge` là Union, `head?` là Min, và `deleteMin` là ExtractMin, phép trả về khóa nhỏ nhất và phần còn lại của đống. Sau khi bỏ 3, khóa nhỏ nhất là 7. Đây là các phép tính trên một đầu vào. Batteries không có kiểu đống nhị phân nào với DecreaseKey, và thư viện không phát biểu cận nào về số bước của các thao tác này.

## Cận Fibonacci của cây AVL

Chứng minh của @thm:dst-avl-height có một phần số học, phần ta có thể kiểm tra trong Lean. Hàm `minAVL h` là kích thước nhỏ nhất $N(h)$ của một cây AVL có chiều cao $h$, được định nghĩa bằng hệ thức truy hồi của @sec:dst-avl:

```lean
def minAVL : ℕ → ℕ
  | 0 => 1
  | 1 => 2
  | h + 2 => minAVL (h + 1) + minAVL h + 1

#eval (List.range 10).map minAVL   -- [1, 2, 4, 7, 12, 20, 33, 54, 88, 143]

theorem minAVL_add_one : ∀ h, minAVL h + 1 = Nat.fib (h + 3)
  | 0 => rfl
  | 1 => rfl
  | h + 2 => by
    have h1 : minAVL (h + 1) + 1 = Nat.fib (h + 4) := minAVL_add_one (h + 1)
    have h0 : minAVL h + 1 = Nat.fib (h + 3) := minAVL_add_one h
    have e : Nat.fib (h + 5) = Nat.fib (h + 3) + Nat.fib (h + 4) := Nat.fib_add_two
    show minAVL (h + 1) + minAVL h + 1 + 1 = Nat.fib (h + 5)
    omega

theorem gold_pow_le_fib : ∀ n, Real.goldenRatio ^ n ≤ Nat.fib (n + 2)
  | 0 => by simp
  | 1 => by
    have h3 : Nat.fib 3 = 2 := by decide
    rw [h3]
    have := Real.goldenRatio_lt_two
    simp only [pow_one, Nat.cast_ofNat]
    linarith
  | n + 2 => by
    have h1 : Real.goldenRatio ^ (n + 1) ≤ Nat.fib (n + 3) := gold_pow_le_fib (n + 1)
    have h0 : Real.goldenRatio ^ n ≤ Nat.fib (n + 2) := gold_pow_le_fib n
    have e : Nat.fib (n + 4) = Nat.fib (n + 2) + Nat.fib (n + 3) := Nat.fib_add_two
    have s : Real.goldenRatio ^ (n + 2) =
        Real.goldenRatio ^ (n + 1) + Real.goldenRatio ^ n := by
      rw [pow_add, Real.goldenRatio_sq]; ring
    show Real.goldenRatio ^ (n + 2) ≤ ((Nat.fib (n + 4) : ℕ) : ℝ)
    rw [e, s]
    push_cast
    linarith

theorem avl_size (h n : ℕ) (hn : minAVL h ≤ n) : Real.goldenRatio ^ (h + 1) ≤ n + 1 := by
  have a : Real.goldenRatio ^ (h + 1) ≤ Nat.fib (h + 3) := gold_pow_le_fib (h + 1)
  have b : (minAVL h : ℝ) + 1 = Nat.fib (h + 3) := by exact_mod_cast minAVL_add_one h
  have c : (minAVL h : ℝ) ≤ n := by exact_mod_cast hn
  linarith
```

Định lý `minAVL_add_one` là khẳng định thứ nhất của @thm:dst-avl-height, $N(h) + 1 = F_{h+3}$. Chứng minh của nó đi theo phép đệ quy của `minAVL`. Hai trường hợp $h = 0$ và $h = 1$ đúng bằng tính toán, và bước quy nạp dùng định lý với $h + 1$ và $h$, bổ đề thư viện `Nat.fib_add_two`, $F_{k+2} = F_k + F_{k+1}$, và `omega` cho phần số học tuyến tính. Định lý `gold_pow_le_fib` thay công thức Binet bằng cận $\phi^n \le F_{n+2}$. Bước quy nạp của nó dùng `Real.goldenRatio_sq`, $\phi^2 = \phi + 1$, để $\phi^{n+2} = \phi^{n+1} + \phi^n$, và cộng hai cận với $n + 1$ và $n$. Trường hợp $n = 1$ dùng `Real.goldenRatio_lt_two`. Định lý `avl_size` ghép hai định lý lại: một cây có chiều cao $h$ với $n \ge N(h)$ nút có $\phi^{h+1} \le n + 1$, tức là $h \le \log_\phi(n + 1) - 1 < 1.441 \log_2(n + 1)$.

Hàm `minAVL` và ba định lý là mới và không có trong thư viện. Chúng chỉ chứng minh phần số học. Mathlib không có cây AVL, nên khẳng định rằng một cây AVL nhỏ nhất có chiều cao $h$ có $N(h)$ nút không được phát biểu trong Lean. Các cận về chiều cao của cây đỏ đen cũng vậy, và các cận của băm trong @thm:dst-chaining, @thm:dst-universal và @thm:dst-open-addressing cũng vậy. Một chứng minh Lean cho chúng sẽ là công việc mới.
