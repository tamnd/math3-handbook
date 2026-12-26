---
title: Tập hữu hạn
source: content/F4-formal-mathematics/08-sets-functions-quotients/04-sfq-finite.md
source_hash: "fdd3e842"
translator: agent
reviewed_by: ""
---

Một hạng thức của `Set α` là một vị từ, và Lean không đếm được các phần tử của một vị từ. Để đếm và để tính tổng, Mathlib dùng một khái niệm tập hợp thứ hai: một tập hữu hạn được cho bởi các phần tử của nó. Mục này giới thiệu khái niệm đó, lớp kiểu của các kiểu hữu hạn, và nguyên lý chuồng bồ câu của F1, @cor:card-pigeonhole.

## Tập hữu hạn tường minh

::: definition def:sfq-finset (Tập hữu hạn tường minh) {lean="none: the structure Finset of Mathlib, printed below"}
Với một kiểu `α`, một **tập hữu hạn tường minh** `s : Finset α` là một đa tập các phần tử của `α` không có phần tử nào xuất hiện hai lần. Một đa tập là một danh sách khi không kể tới thứ tự của các mục.
:::

```lean
#print Finset
#print Multiset
```

```text
structure Finset.{u_3} (α : Type u_3) : Type u_3
number of parameters: 1
fields:
  Finset.val : Multiset α
  Finset.nodup : self.val.Nodup
constructor:
  Finset.mk.{u_3} {α : Type u_3} (val : Multiset α) (nodup : val.Nodup) : Finset α
def Multiset.{u} : Type u → Type u :=
fun α => Quotient (List.isSetoid α)
```

Vậy một tập hữu hạn tường minh được xây dựng qua hai bước. Một danh sách như `[3, 1, 4]` có thứ tự. Kiểu `Multiset α` là một thương của các danh sách: hai danh sách cho cùng một đa tập khi danh sách này là một hoán vị của danh sách kia. Mục 8.6 giải thích các thương. Khi đó một tập hữu hạn tường minh là một đa tập kèm một chứng minh rằng nó không lặp lại. @fig:sfq-finset cho thấy hai bước đó.

::: figure fig:sfq-finset {fig=f4-sfq-finset width=1.0}
Từ các danh sách tới một tập hữu hạn tường minh. Các danh sách `[3, 1, 4]`, `[1, 4, 3]` và `[4, 3, 1]` là hoán vị của nhau, nên chúng cho một đa tập và một tập hữu hạn tường minh `{3, 1, 4}`. Danh sách `[3, 1, 3]` lặp lại một mục và không cho tập hữu hạn tường minh nào. Phía dưới: một tổng trên tập hữu hạn tường minh là một phép gấp qua bất kỳ danh sách nào trong số đó, và mọi thứ tự đều cho 8.
:::

Một tập hữu hạn tường minh là dữ liệu, nên Lean tính toán được với nó:

```lean
#eval ({1, 2, 2, 3} : Finset ℕ)
#eval ({1, 2, 2, 3} : Finset ℕ).card
#eval Finset.range 5
#eval ∑ i ∈ Finset.range 5, i
#eval (Finset.range 10).filter (fun n => n % 3 = 0)
```

```text
{1, 2, 3}
3
{0, 1, 2, 3, 4}
10
{0, 3, 6, 9}
```

Ký hiệu `{1, 2, 2, 3}` chèn các phần tử từng cái một, và số `2` thứ hai không thay đổi gì. `Finset.range n` chứa `0`, ..., `n - 1`. Tổng `∑ i ∈ s, f i` là một phép gấp `+` qua các phần tử, và kết quả không phụ thuộc vào thứ tự vì `+` có tính kết hợp và giao hoán. Sự bằng nhau của các tập hữu hạn tường minh quyết định được khi sự bằng nhau trong `α` quyết định được:

```lean
example : ({1, 2, 3} : Finset ℕ) = {3, 2, 1} := by decide
example : (2 : ℕ) ∈ ({1, 2, 3} : Finset ℕ) := by decide
```

## Tổng bằng quy nạp

Bổ đề `Finset.sum_range_succ` tách số hạng cuối ra khỏi một tổng trên `range (n + 1)`. Với nó, phép quy nạp chứng minh các công thức tính tổng, như ở F1, Chương 7. Đây là tổng $0 + 1 + \dots + n$ ở một dạng không có phép chia:

```lean
open Finset in
theorem F4.gauss (n : ℕ) : 2 * ∑ i ∈ range (n + 1), i = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, mul_add, ih]
    ring
```

Phép viết lại biến mục tiêu thành `n * (n + 1) + 2 * (n + 1) = (n + 1) * (n + 1 + 1)`, và `ring` chứng minh nó. Thừa số 2 giữ cho phát biểu trong `ℕ` không có phép chia, nơi `/` làm tròn xuống.

## Kiểu hữu hạn và tập hữu hạn

Một kiểu có hữu hạn hạng thức là một thể hiện của lớp `Fintype`. Thể hiện đó giữ một tập hữu hạn tường minh `Finset.univ` gồm mọi hạng thức, kèm một chứng minh rằng mỗi hạng thức thuộc nó. Khi đó `Fintype.card α` là kích thước của tập hữu hạn tường minh đó:

```lean
#eval (Finset.univ : Finset Bool)
example : Fintype.card Bool = 2 := rfl
example (n : ℕ) : Fintype.card (Fin n) = n := Fintype.card_fin n
```

```text
{true, false}
```

Với một hạng thức `s : Set α`, phát biểu `s.Finite` nói rằng `s` có hữu hạn phần tử, mà không liệt kê chúng. Một chứng minh của `s.Finite` cho một tập hữu hạn tường minh qua `Set.Finite.toFinset`, rồi cho kích thước:

```lean
example : (Set.finite_lt_nat 10).toFinset = Finset.range 10 := by
  ext
  simp
example : (Set.finite_lt_nat 10).toFinset.card = 10 := by simp
example : (Set.univ : Set ℕ).Infinite := Set.infinite_univ
```

Vậy Mathlib có ba khái niệm mà F1 gọi là tập hữu hạn: một tập hữu hạn tường minh, là dữ liệu; một kiểu hữu hạn, là một lớp có dữ liệu; và một tập hợp kèm một chứng minh của `Set.Finite`. Hãy dùng tập hữu hạn tường minh để tính toán và tính tổng, và dùng `Set.Finite` cho một phát biểu về một tập hợp vốn đã là một vị từ. @def:finite-set của F1 nói rằng một tập hợp là hữu hạn khi nó song ánh với $\{1, \dots, n\}$; trong Mathlib, cùng sự kiện đó cho một kiểu là một `Equiv` với `Fin n`.

## Nguyên lý chuồng bồ câu

::: proposition prop:sfq-pigeonhole (Nguyên lý chuồng bồ câu cho tập hữu hạn tường minh)
Cho `s : Finset α` và `t : Finset β` với `t.card < s.card`, và cho `f : α → β` gửi mỗi phần tử của `s` vào `t`. Khi đó có `x ≠ y` trong `s` với `f x = f y`.
:::

::: proof
Nếu `f` là đơn ánh trên `s`, thì ảnh của `s` sẽ có `s.card` phần tử, tất cả đều thuộc `t`, nên `s.card ≤ t.card`. Đây là @cor:card-pigeonhole của F1. Trong Mathlib, phát biểu này là `Finset.exists_ne_map_eq_of_card_lt_of_maps_to`. ∎
:::

::: lean prop:sfq-pigeonhole
:::

Đây là một ứng dụng cho các số dư. Trong năm số tự nhiên, có hai số có cùng số dư modulo 4, vì chỉ có bốn số dư:

```lean
open Finset in
example (s : Finset ℕ) (hs : s.card = 5) :
    ∃ x ∈ s, ∃ y ∈ s, x ≠ y ∧ x % 4 = y % 4 := by
  have hc : (range 4).card < s.card := by simp [hs]
  have hmap : ∀ a ∈ s, a % 4 ∈ range 4 := by
    intro a _
    exact mem_range.2 (Nat.mod_lt a (by norm_num))
  exact exists_ne_map_eq_of_card_lt_of_maps_to hc hmap
```

Chứng minh đưa ra hai sự kiện mà bổ đề cần: tập hữu hạn tường minh các chuồng, `range 4`, nhỏ hơn `s`, và mỗi phần tử của `s` đi vào một chuồng. Với các kiểu hữu hạn, có dạng `Fintype.exists_ne_map_eq_of_card_lt`. Nó không cần tập hữu hạn tường minh nào, vì chính các kiểu là những con bồ câu và những cái chuồng:

```lean
example (f : Fin 5 → Fin 4) : ∃ x y, x ≠ y ∧ f x = f y :=
  Fintype.exists_ne_map_eq_of_card_lt f (by simp)
```

::: check chk:sfq-finite
1. `#eval ({3, 1, 3} : Finset ℕ).card` in ra gì, và vì sao?
2. Vì sao tổng trên một tập hữu hạn tường minh xác định tốt, dù tập hữu hạn tường minh không có thứ tự?
3. Trong `Finset ℕ`, `Fintype ℕ` và `Set.Finite s`, cái nào là dữ liệu, và cái nào là một mệnh đề?
:::
