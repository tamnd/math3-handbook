---
title: Khi bổ đề không có ở đó
source: content/F4-formal-mathematics/06-lemma-search/05-srch-missing.md
source_hash: "f0899050"
translator: agent
reviewed_by: ""
---

Mathlib lớn, nhưng nó không có mọi sự kiện. Một lần tìm kiếm thất bại có thể có nghĩa là bổ đề có ở đó dưới một dạng khác, hoặc là nó hoàn toàn không có ở đó. Mục này xử lý trường hợp thứ hai bằng một ví dụ: chứng minh sự kiện, làm cho nó tổng quát, đặt tên cho nó, và đặt nó vào đúng chỗ.

## Một sự kiện còn thiếu

Một chứng minh về đa thức $x^2 - x + 1$ cần sự kiện rằng nó dương với mọi số thực $x$. Các cách tìm kiếm của các mục trước đều thất bại.

```text
example (x : ℝ) : 0 < x ^ 2 - x + 1 := by exact?
```

```text
error: `exact?` could not close the goal. Try `apply?` to see partial suggestions.
```

Trên Loogle, truy vấn `⊢ 0 < _ ^ 2 - _ + 1` không tìm ra khai báo nào trong 143 khai báo dùng các hằng này, và `⊢ 0 < ?x * ?x - ?x + 1` không tìm ra khai báo nào trong 200 khai báo. Sự kiện này quá đặc biệt để là một bổ đề của Mathlib. Mathlib có các sự kiện tổng quát suy ra nó, và chờ bạn kết hợp chúng.

## Chứng minh nó

Trước hết hãy tìm một chứng minh trên giấy. Đa thức này là một tổng các bình phương cộng một số dương:
$$
2(x^2 - x + 1) = (x - 1)^2 + x^2 + 1 .
$$
Cả hai bình phương đều không âm, nên vế phải ít nhất là $1$. Trong Lean, tactic `nlinarith` của Chương 7 nhân và cộng các giả thiết để tìm ra một tổng như vậy. Các gợi ý trong dấu ngoặc vuông là hai bình phương:

```lean
example (x : ℝ) : 0 < x ^ 2 - x + 1 := by
  nlinarith [sq_nonneg (x - 1), sq_nonneg x]
```

Chứng minh này đóng mục tiêu. Nếu sự kiện chỉ cần một lần, chứng minh có thể để là một `have` bên trong chứng minh lớn hơn, như F1 đã khuyên. Nếu nó còn được cần đến nữa, hãy biến nó thành một bổ đề.

## Làm cho nó tổng quát

Trước khi phát biểu bổ đề, hãy hỏi chứng minh đã dùng những tính chất nào của $\mathbb{R}$. Đồng nhất thức đúng trong mọi vành giao hoán. Phần còn lại cần một thứ tự trong đó các bình phương không âm và $0 < 1$. Vậy sự kiện đúng trong mọi vành giao hoán có một thứ tự chặt tương thích với các phép toán, mà trong Mathlib là lớp `IsStrictOrderedRing` đặt trên `CommRing` và `LinearOrder` (Chương 4). @fig:srch-generalize cho thấy sự kiện đặc biệt và sự kiện tổng quát.

```lean
theorem F4.sq_sub_self_add_one_pos {α : Type*} [CommRing α] [LinearOrder α]
    [IsStrictOrderedRing α] (x : α) : 0 < x ^ 2 - x + 1 := by
  nlinarith [sq_nonneg (x - 1), sq_nonneg x]

example (x : ℝ) : 0 < x ^ 2 - x + 1 := F4.sq_sub_self_add_one_pos x
example (n : ℤ) : 0 < n ^ 2 - n + 1 := F4.sq_sub_self_add_one_pos n
example (q : ℚ) : 0 < q ^ 2 - q + 1 := F4.sq_sub_self_add_one_pos q
```

::: figure fig:srch-generalize {fig=f4-srch-generalize width=0.9}
Một sự kiện đặc biệt và bổ đề tổng quát cho ra nó. Chứng minh của sự kiện đặc biệt chỉ dùng các luật của một vành giao hoán và một thứ tự trong đó các bình phương không âm, nên bổ đề được phát biểu cho mọi kiểu $\alpha$ có các lớp này. Khi đó các thể hiện cho $\mathbb{Z}$, $\mathbb{Q}$ và $\mathbb{R}$ cho ra sự kiện với mỗi kiểu đó mà không tốn gì.
:::

Bổ đề tổng quát không tốn thêm gì để chứng minh, và nó cho ra sự kiện cả với các số nguyên và các số hữu tỉ. Đây là quy tắc của Mục 5.6: phát biểu mỗi sự kiện một lần, ở dạng tổng quát nhất của nó. Đừng đi xa hơn mức chứng minh cho phép. Sự kiện này sai trong $\mathbb{Z}/3$, nơi $x = 2$ cho $4 - 2 + 1 = 3 = 0$, và vành đó không có thứ tự nào thuộc lớp này.

## Đặt tên cho nó

Hãy đặt tên cho bổ đề theo các quy ước của Mục 5.5. Kết luận là `0 < x ^ 2 - x + 1`. Một kết luận `0 < a` cho từ `pos` ở cuối, như trong `add_pos` và `Real.exp_pos`. Hạng thức đọc là `sq`, `sub`, `self` (lại chính biến đó), `add` và `one`. Vậy tên là `sq_sub_self_add_one_pos`. Trong dự án của bạn, nó nằm trong không gian tên của riêng bạn, ở đây là `F4`, để nó không thể trùng với một tên mà Mathlib thêm vào sau này.

Sau đó hãy tìm thêm một lần nữa với tên này. Một tên theo đúng các quy ước là tên mà Mathlib sẽ đặt, nên `#check sq_sub_self_add_one_pos` cho bạn biết một phiên bản Mathlib mới hơn đã thêm nó chưa. Ở phiên bản cố định, lệnh này báo `Unknown constant`.

## Đặt nó vào đúng chỗ

Trong một dự án của riêng bạn, hãy đặt bổ đề vào một tệp bổ đề mà tệp chính import, hoặc đặt nó phía trên chứng minh dùng nó. Hãy cho nó một chuỗi tài liệu nói nó phát biểu điều gì.

Để thêm nó vào Mathlib, hãy tìm tệp thấp nhất mà ở đó nó có nghĩa, theo Mục 5.6. Bổ đề `sq_nonneg` nằm trong `Mathlib.Algebra.Order.Ring.Unbundled.Basic`, nên một tệp gần đó là chỗ thích hợp. Một tệp thấp như vậy không import `nlinarith`. Vậy chứng minh ở đó phải dùng chính các bổ đề, và những người duyệt cũng sẽ hỏi liệu sự kiện có đáng là một bổ đề hay không. Với một sự kiện đặc biệt như thế này, câu trả lời thường là không, và chứng minh ở lại trong dự án của bạn. @exr:srch-missing-style đề nghị bạn viết đầy đủ một bổ đề như vậy.

::: check chk:srch-missing
1. Vì sao bổ đề được phát biểu với `[CommRing α]` mà không phải với `[Ring α]`? Đồng nhất thức có cần luật giao hoán không?
2. Hãy nêu tên theo các quy ước của sự kiện $0 < x^2 + 1$, và kiểm tra xem Mathlib có nó không.
3. Vì sao một bổ đề trong một tệp thấp của Mathlib phải được chứng minh không dùng `nlinarith`?
:::
