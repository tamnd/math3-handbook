---
title: Chứng minh có cấu trúc
source: content/F4-formal-mathematics/03-tactic-and-term-proofs/06-tac-structure.md
source_hash: "719ceeb7"
translator: agent
reviewed_by: ""
---

Một chứng minh mười dòng có thể đọc như một danh sách. Một chứng minh năm mươi dòng cần một cấu trúc: người đọc phải thấy những sự kiện nào được chứng minh, theo thứ tự nào, và mỗi trường hợp kết thúc ở đâu. Lean có các công cụ cho việc này, và đó cũng là những công cụ một chứng minh trên giấy dùng: các bước có tên, sự quy giản mục tiêu, và các trường hợp. Mục này trình bày chúng, cùng các quy tắc trình bày mà Mathlib tuân theo.

## Các bước có tên: have và suffices

Tactic `have h : A := by tac` chứng minh sự kiện `A` và thêm nó vào ngữ cảnh với tên `h`. Đây là bước "trước hết ta chứng minh $A$" của một chứng minh trên giấy. Tactic `suffices h : A by tac` đi theo chiều ngược lại: nó nói rằng `A` là đủ, và khối `tac` chứng minh mục tiêu từ `h : A`. Sau đó, mục tiêu là `A`.

```lean
example (n : ℕ) (h : 3 ≤ n) : 9 ≤ n ^ 2 := by
  suffices h' : 3 * 3 ≤ n * n by
    rw [sq]
    exact h'
  exact Nat.mul_le_mul h h
```

Khối thứ nhất cho thấy $3 \cdot 3 \le n \cdot n$ là đủ, vì $n^2 = n \cdot n$ và $3 \cdot 3$ tính ra $9$. Dòng cuối chứng minh mục tiêu đã quy giản bằng cách nhân hai bất đẳng thức. Trên giấy, đây là "chỉ cần chứng minh $9 \le n \cdot n$, và điều này suy ra từ $3 \le n$". Hãy dùng `suffices` khi sự quy giản là ý tưởng của chứng minh, và `have` khi một sự kiện là ý tưởng đó.

Cả hai tactic dựng nên cùng một loại hạng thức: một chứng minh của `A`, và một chứng minh của mục tiêu trong đó `h` là tên của chứng minh kia. Chúng khác nhau ở thứ tự bạn viết hai phần.

## Nhiều mục tiêu cùng lúc

Các mục tiêu do một tactic tạo ra thường cần cùng một chứng minh. Hai công cụ giúp tránh lặp lại. `all_goals tac` chạy `tac` trên mỗi mục tiêu. Bộ kết hợp `t <;> s` chạy `t`, rồi chạy `s` trên mỗi mục tiêu mà `t` tạo ra.

```lean
example (p q r : Prop) (hp : p) (hq : q) (hr : r) : (p ∧ q) ∧ r := by
  refine ⟨⟨?_, ?_⟩, ?_⟩
  all_goals assumption
example (p q r : Prop) (hp : p) (hq : q) (hr : r) : (p ∧ q) ∧ r := by
  refine ⟨⟨?_, ?_⟩, ?_⟩ <;> assumption
```

Sau `refine` có ba mục tiêu, mà Lean đặt tên theo tactic đã tạo ra chúng:

```text
case refine_1
p q r : Prop
hp : p
hq : q
hr : r
⊢ p

case refine_2
p q r : Prop
hp : p
hq : q
hr : r
⊢ q

case refine_3
p q r : Prop
hp : p
hq : q
hr : r
⊢ r
```

Tactic `assumption` đóng một mục tiêu bằng một giả thiết cùng kiểu, nên nó đóng cả ba. Tactic `any_goals tac` giống `all_goals`, nhưng nó thành công khi `tac` chạy được trên ít nhất một mục tiêu. Hãy dùng các công cụ này khi các mục tiêu giống nhau. Khi mỗi mục tiêu cần chứng minh riêng, một dấu chấm tập trung cho mỗi mục tiêu sẽ rõ hơn.

## Các trường hợp theo tên

Tactic `case name => tac` tập trung vào mục tiêu có tên `name`, dù nó ở đâu trong danh sách. Với `induction` và `cases`, các tên là tên của các hàm tạo:

```lean
example (n : ℕ) : 0 + n = n := by
  induction n
  case zero => rfl
  case succ k ih => rw [Nat.add_succ, ih]
```

Dòng `case succ k ih =>` cũng đặt tên các biến của trường hợp: `k` của `k + 1` và giả thiết quy nạp `ih : 0 + k = k`. Nếu không đặt tên, Lean cho chúng những cái tên bạn không dùng được trong chứng minh, hiển thị với một dấu thập trong khung infoview. Dạng `induction n with` cùng các dòng `| zero => ...` và `| succ k ih => ...`, như trong @sec:tac-basic, làm cùng việc đó.

## Cây các mục tiêu

Một chứng minh quy nạp tạo nên một cây: mục tiêu ở gốc, và bên dưới là các mục tiêu mà mỗi tactic để lại. Đây là công thức $2 \sum_{i=0}^{n} i = n(n+1)$ của F1, Chương 7:

```lean
theorem F4.sum_id (n : ℕ) : 2 * ∑ i ∈ Finset.range (n + 1), i = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, mul_add, ih]
    ring
```

@fig:tac-goal-tree cho thấy các mục tiêu. Trong trường hợp `succ`, `Finset.sum_range_succ` đưa số hạng cuối ra khỏi tổng, `mul_add` phân phối thừa số $2$ cho hai phần, và `ih` thay $2 \sum_{i=0}^{k} i$ bằng $k(k + 1)$. Mục tiêu còn lại là một đồng nhất thức đa thức, và `ring` chứng minh nó.

::: figure fig:tac-goal-tree {fig=f4-tac-goal-tree width=1.0}
Các mục tiêu của chứng minh `F4.sum_id`, với `Finset.range` viết thành `range`. Tactic `induction` tách mục tiêu thành các trường hợp `zero` và `succ`, và trường hợp `succ` có giả thiết `ih`. Mỗi đường đi kết thúc ở một ô không còn mục tiêu. Văn bản chứng minh liệt kê các tactic của cây này theo thứ tự đi từ trái sang phải.
:::

## Một chứng minh dài hơn

Đây là bổ đề của F1, bước đầu tiên của chứng minh rằng $\sqrt 2$ là số vô tỉ: nếu $n^2$ chẵn thì $n$ chẵn.

```lean
theorem F4.even_of_sq_even (n : ℤ) (h : Even (n ^ 2)) : Even n := by
  by_contra hn
  have hodd : Odd n := Int.not_even_iff_odd.mp hn
  obtain ⟨k, rfl⟩ := hodd
  have hsq : ¬Even ((2 * k + 1) ^ 2) := by
    rw [Int.not_even_iff_odd]
    exact ⟨2 * k ^ 2 + 2 * k, by ring⟩
  exact hsq h
```

Chứng minh có hình dạng của chứng minh trên giấy. Giả sử $n$ không chẵn. Khi đó $n$ lẻ, nên $n = 2k + 1$. Mẫu `rfl` trong `obtain` đặt $2k + 1$ vào chỗ của $n$ ở mọi nơi, nên `h` trở thành một mệnh đề về $(2k + 1)^2$. Tiếp theo, $(2k + 1)^2 = 2(2k^2 + 2k) + 1$ là số lẻ, nên nó không chẵn. Điều này mâu thuẫn với `h`.

Mỗi `have` phát biểu một sự kiện cùng tên và kiểu của nó, nên người đọc có thể theo dõi chứng minh mà không cần khung infoview. Chứng minh của `hsq` được thụt lề bên dưới nó, và người đọc có thể bỏ qua.

## Các quy tắc trình bày

Mathlib giữ một phong cách cho các chứng minh, và các quy tắc của nó làm một chứng minh dài dễ đọc hơn:

- Mỗi dòng một tactic, trừ các tactic ngắn được nối bằng `<;>` hoặc `;`.
- Một dấu chấm tập trung `·` cho mỗi mục tiêu khi một tactic tạo ra nhiều mục tiêu, và chứng minh của mỗi mục tiêu thụt lề dưới dấu chấm của nó.
- Một tên cho mỗi giả thiết mà chứng minh dùng về sau, đặt tại chỗ nó xuất hiện: trong `intro`, `obtain`, `case` hoặc `have`.
- Một `have` cùng kiểu của nó cho mỗi sự kiện mà người đọc cần biết, và `suffices` khi một sự quy giản mục tiêu là ý tưởng.
- Không để lại `show_term` hay `exact?` trong một chứng minh đã xong.

Một chứng minh theo các quy tắc này dài hơn một chứng minh không theo, vài dòng. Nhưng mỗi dòng nói một điều, và khung infoview chỉ cần để kiểm tra một bước, không phải để tìm hiểu chứng minh làm gì.

::: check chk:tac-structure
1. Hãy viết lại chứng minh bằng `suffices` ở trên với `have` ở chỗ của `suffices`.
2. `constructor <;> assumption` và `constructor; assumption` khác nhau thế nào?
3. Trong chứng minh `F4.even_of_sq_even`, `h` là gì sau `obtain ⟨k, rfl⟩ := hodd`?
:::
