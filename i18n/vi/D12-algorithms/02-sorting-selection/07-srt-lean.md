---
title: "Sắp xếp trong Lean"
source: content/D12-algorithms/02-sorting-selection/07-srt-lean.md
source_hash: "a32a77b1"
translator: agent
reviewed_by: ""
---

## Danh sách đã sắp xếp trong Lean {#sec:srt-lean-link link=F4}

Mục này nối chương với F4, và phần còn lại của cuốn sách không phụ thuộc vào nó. Thư viện của Lean có sắp xếp chèn và sắp xếp trộn trên danh sách, cùng các chứng minh rằng chúng đúng. Một phép sắp xếp đúng khi kết quả của nó đã được sắp xếp và là một hoán vị của đầu vào, và Lean phát biểu cả hai phần. Quan hệ `l₁.Perm l₂` nói rằng danh sách `l₁` là một hoán vị của `l₂`. Quan hệ `l.Pairwise (· ≤ ·)` nói rằng mỗi phần tử của `l` không lớn hơn mọi phần tử đứng sau nó, và `l.SortedLE` nói cùng điều đó cho sắp xếp trộn.

```lean
#eval [5, 2, 4, 6, 1, 3].insertionSort (· ≤ ·)   -- [1, 2, 3, 4, 5, 6]
#eval [5, 2, 4, 6, 1, 3].mergeSort               -- [1, 2, 3, 4, 5, 6]

example (l : List ℕ) : (l.insertionSort (· ≤ ·)).Perm l :=
  List.perm_insertionSort _ l

example (l : List ℕ) : (l.insertionSort (· ≤ ·)).Pairwise (· ≤ ·) :=
  List.pairwise_insertionSort _ l

example (l : List ℕ) : l.mergeSort.Perm l :=
  List.mergeSort_perm l _

example (l : List ℕ) : l.mergeSort.SortedLE :=
  List.sortedLE_mergeSort
```

Các tên `List.perm_insertionSort`, `List.pairwise_insertionSort`, `List.mergeSort_perm` và `List.sortedLE_mergeSort` là các định lý của thư viện. Chúng chứng minh @prop:asy-insertion-correct và @thm:merge-sort-correct của D1 cho danh sách các số tự nhiên. Hàm `List.mergeSort` nhận thứ tự dưới dạng một hàm Boolean, với `≤` là mặc định. Định lý thư viện `List.pair_sublist_mergeSort` nói rằng nó ổn định: nếu `a` đứng trước `b` trong đầu vào và `a ≤ b` thì `a` đứng trước `b` trong kết quả.

## Nghịch thế

Thư viện không nói gì về số phép so sánh. Ta có thể tự định nghĩa số nghịch thế của @def:srt-inversion và chứng minh một sự kiện đầu tiên về nó:

```lean
def inversions : List ℕ → ℕ
  | [] => 0
  | x :: xs => (xs.filter (· < x)).length + inversions xs

#eval inversions [5, 2, 4, 6, 1, 3]   -- 9

theorem inversions_eq_zero (l : List ℕ) (h : l.Pairwise (· ≤ ·)) :
    inversions l = 0 := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
    rw [List.pairwise_cons] at h
    have hf : xs.filter (· < x) = [] := by
      rw [List.filter_eq_nil_iff]
      intro y hy
      have := h.1 y hy
      simp only [decide_eq_true_eq, not_lt]
      exact this
    simp [inversions, hf, ih h.2]

#eval ((List.range 4).permutations.map inversions).sum   -- 72
```

Định nghĩa đếm, với phần tử đầu `x` của danh sách, các phần tử đứng sau nhỏ hơn `x`, và cộng thêm số đếm cho phần đuôi. Định lý nói rằng một danh sách đã sắp xếp không có nghịch thế nào. Trong bước quy nạp, `List.pairwise_cons` tách giả thiết thành sự kiện `x` không lớn hơn mỗi phần tử đứng sau và sự kiện phần đuôi đã được sắp xếp. Vậy không phần tử đứng sau nào nhỏ hơn `x`, và phép lọc cho danh sách rỗng. Dòng cuối cộng số nghịch thế của $4! = 24$ hoán vị của $0, 1, 2, 3$. Tổng 72 bằng $24 \cdot 4 \cdot 3/4$, như @prop:srt-insertion-inversions và giá trị trung bình của nó dự đoán. Dòng này là một phép tính cho một giá trị $n$, không phải một chứng minh.

## Cây quyết định

Cận dưới của @sec:srt-lower-bound dựa trên một sự kiện về cây: một cây nhị phân có chiều cao $h$ có nhiều nhất $2^h$ lá. Ta định nghĩa cây nhị phân như một kiểu quy nạp và chứng minh sự kiện này. Một phương pháp sắp xếp $n$ khóa cho một cây có ít nhất $n!$ lá, nên chiều cao của nó ít nhất là $\log_2 n!$:

```lean
inductive DTree
  | leaf : DTree
  | node : DTree → DTree → DTree

namespace DTree

def leaves : DTree → ℕ
  | leaf => 1
  | node l r => l.leaves + r.leaves

def height : DTree → ℕ
  | leaf => 0
  | node l r => max l.height r.height + 1

theorem leaves_le (t : DTree) : t.leaves ≤ 2 ^ t.height := by
  induction t with
  | leaf => simp [leaves, height]
  | node l r ihl ihr =>
    have hl : 2 ^ l.height ≤ 2 ^ max l.height r.height :=
      Nat.pow_le_pow_right (by norm_num) (le_max_left _ _)
    have hr : 2 ^ r.height ≤ 2 ^ max l.height r.height :=
      Nat.pow_le_pow_right (by norm_num) (le_max_right _ _)
    simp only [leaves, height, pow_succ]
    omega

theorem factorial_le (t : DTree) (n : ℕ) (h : n.factorial ≤ t.leaves) :
    n.factorial ≤ 2 ^ t.height :=
  h.trans t.leaves_le

end DTree

example : ¬ (Nat.factorial 5 ≤ 2 ^ 6) := by decide

#eval (List.range 13).map fun n => Nat.clog 2 n.factorial
-- [0, 0, 1, 3, 5, 7, 10, 13, 16, 19, 22, 26, 29]
```

Trong bước quy nạp của `leaves_le`, hai cây con có nhiều nhất $2^{h_l}$ và $2^{h_r}$ lá, và cả hai lũy thừa đều không vượt quá $2^{\max(h_l, h_r)}$. Sau đó chiến thuật `omega` cộng hai cận. `example` kiểm tra rằng 6 phép so sánh không thể sắp xếp 5 khóa, vì $5! = 120 > 64$. `Nat.clog 2 m` là $\lceil \log_2 m \rceil$, và dòng cuối cho các cận dưới $\lceil \log_2 n! \rceil$ của @sec:srt-lower-bound với $n \le 12$.

Kiểu `DTree` không chứa khóa nào và không chứa phép so sánh nào. Để chứng minh @thm:comparison-lower-bound trong Lean, ta sẽ định nghĩa một phương pháp so sánh là một cây mà các nút giữ các cặp vị trí, và chứng minh rằng các lá của nó phải cho các câu trả lời khác nhau với các hoán vị khác nhau. Thư viện không phát biểu các cận của chương này về số phép so sánh, nên một chứng minh Lean cho chúng sẽ là công việc mới. Các hàm `inversions` và `DTree` ở trên cũng là mới, và chúng không có trong thư viện.
