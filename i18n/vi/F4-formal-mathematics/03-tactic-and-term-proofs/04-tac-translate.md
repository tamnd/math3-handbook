---
title: Từ dạng này sang dạng kia
source: content/F4-formal-mathematics/03-tactic-and-term-proofs/04-tac-translate.md
source_hash: "8e09ce08"
translator: agent
reviewed_by: ""
---

Một chứng minh bằng tactic dựng nên một hạng thức, và Lean có thể cho bạn xem hạng thức đó. Lean cũng có thể tìm trong thư viện một hạng thức đóng được một mục tiêu. Mục này dùng cả hai công cụ: `show_term` biến các tactic thành một hạng thức, và `exact?` tìm một hạng thức trong Mathlib.

## Hạng thức của một khối tactic

Tactic `show_term tac` chạy `tac` rồi in ra hạng thức mà `tac` đã dựng, dưới dạng một gợi ý "Try this". Khối có thể là một tactic hoặc nhiều dòng, thụt lề dưới `show_term`.

```lean
example (p q r : Prop) (hpq : p → q) (hqr : q → r) : p → r := by
  show_term
    intro hp
    apply hqr
    apply hpq
    exact hp
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := by
  show_term constructor <;> assumption
```

```text
Try this:
  [apply] exact fun hp => hqr (hpq hp)
Try this:
  [apply] exact ⟨hp, hq⟩
```

Hạng thức thứ nhất là hạng thức của @fig:tac-opening. Dòng thứ hai dùng bộ kết hợp `<;>` của Mục 3.6: nó chạy `assumption` trên mỗi mục tiêu mà `constructor` tạo ra. Việc tìm kiếm mà `assumption` làm không để lại dấu vết nào trong hạng thức, hạng thức đó là cặp `⟨hp, hq⟩`. Trong trình soạn thảo, một cú nhấp vào gợi ý sẽ đặt `exact ⟨hp, hq⟩` vào chỗ của dòng `show_term`.

Vậy hạng thức của một chứng minh bằng tactic có thể ngắn hơn nhiều so với quá trình tìm kiếm của nó, và dài hơn nhiều so với mã nguồn của nó. Một tactic như `simp` hay `linarith` tìm kiếm rồi viết ra các bước nó tìm được, và hạng thức của nó có thể dài. Hạng thức của `rw` dùng `Eq.mpr` và `congrArg`, mà Mục 3.5 sẽ giải thích. Hãy đọc những hạng thức như vậy để biết một tactic làm gì, nhưng đừng dán chúng vào tệp: tactic là mã nguồn rõ ràng hơn.

## Tìm trong thư viện

Phần lớn các mục tiêu nhỏ trong một chứng minh là những sự kiện Mathlib đã có. Tactic `exact?` tìm trong thư viện một hạng thức đóng được mục tiêu: một bổ đề, được áp dụng vào các giả thiết và các biến của mục tiêu. Tactic `apply?` còn trả về cả các bổ đề có kết luận khớp với mục tiêu nhưng để lại các mục tiêu mới.

```lean
example (n : ℕ) : n ≤ n + 1 := by
  exact?
example (a b : ℕ) : a + b = b + a := by
  exact?
example (x : ℝ) : 0 ≤ x ^ 2 := by
  apply?
```

```text
Try this:
  [apply] exact Nat.le_add_right n 1
Try this:
  [apply] exact Nat.add_comm a b
Try this:
  [apply] exact sq_nonneg x
```

Mỗi gợi ý nêu tên một bổ đề, và cái tên đó là đầu ra hữu ích. `Nat.le_add_right` nói rằng $n \le n + k$ với mọi $n$ và $k$. `sq_nonneg` nói rằng một bình phương trong một vành có thứ tự thì không âm. Hãy đặt gợi ý vào tệp ở chỗ của `exact?`. Một lần tìm kiếm tốn thời gian, và Lean sẽ tìm lại mỗi lần nó kiểm tra tệp.

Khi không tìm được gì, `exact?` báo lỗi. Điều này có thể có nghĩa là sự kiện không có trong Mathlib ở dạng này, hoặc mục tiêu sai, hoặc nó cần một giả thiết mà ngữ cảnh không có. F1, @sec:finding-lemmas đưa ra các cách khác để tìm một bổ đề: đoán tên của nó theo các quy tắc đặt tên, và các trang tìm kiếm của Mathlib.

## Một hạng thức giữa một chứng minh bằng tactic

Hai dạng trộn lẫn ở mỗi bước. Tactic `exact t` đóng mục tiêu bằng hạng thức `t`, và `refine t` dùng một hạng thức có các lỗ `?_`, mỗi lỗ trở thành một mục tiêu mới. Tactic `have h : A := t` thêm một sự kiện với một chứng minh bằng hạng thức, và `have h : A := by tac` thêm một sự kiện với một chứng minh bằng tactic. Vậy việc chọn giữa hạng thức và tactic được làm theo từng dòng, không phải một lần cho cả chứng minh.

```lean
example (p q r : Prop) (hp : p) (hqr : q ∧ r) : (p ∧ q) ∧ r := by
  refine ⟨⟨hp, ?_⟩, ?_⟩
  · exact hqr.1
  · exact hqr.2
```

Ở đây hạng thức `⟨⟨hp, ?_⟩, ?_⟩` cố định hình dạng của chứng minh và đưa ra phần đã biết. Hai lỗ là các mục tiêu `q` và `r`, theo thứ tự này, và mỗi mục tiêu được đóng bằng một phép chiếu. Một chứng minh tốt thường có dạng này: một hạng thức đưa ra dàn ý, và các tactic lấp những lỗ cần làm thêm.

::: check chk:tac-translate
1. `show_term` in ra `exact ⟨hp, hq⟩` cho `constructor <;> assumption`. Việc tìm kiếm của `assumption` đã đi đâu trong hạng thức?
2. Vì sao bạn đặt gợi ý của `exact?` vào tệp ở chỗ của `exact?`?
3. Mục tiêu là `p ∧ q ∧ r`, và `hq : q` là một giả thiết. Sau `refine ⟨?_, hq, ?_⟩`, những mục tiêu nào còn lại?
:::
