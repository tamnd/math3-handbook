---
title: Làm quen với Lean
source: content/F1-proofs/01-statements/06-lean.md
source_hash: "3d24b017"
translator: agent
reviewed_by: ""
---

Một chứng minh được viết cho một người đọc, người kiểm tra từng bước. Máy tính cũng kiểm tra được chứng minh, nếu ta viết chúng bằng một ngôn ngữ mà nó đọc được. Lean là một ngôn ngữ như vậy và cũng là một chương trình như vậy [@demoura2021]. Các nhà toán học dùng nó cùng với một thư viện lớn gồm toán học đã được kiểm tra, gọi là Mathlib [@mathlib2026]. Cuốn sách này đưa ra một số chứng minh bằng Lean bên cạnh các chứng minh bằng lời. Trong mục này, bạn học cách đọc hình dạng của một dòng Lean. Bạn không cần cài đặt gì: trình soạn thảo trên web ở live.lean-lang.org chạy Lean trong trình duyệt, và bạn có thể gõ các ví dụ ở đó.

## Mệnh đề và chứng minh

Sau đây là một dòng Lean đầu tiên.

```lean
theorem two_plus_two : 2 + 2 = 4 := rfl
```

Dòng này có bốn phần, được đánh dấu trên một dòng dài hơn ở @fig:stmt-lean-anatomy. Từ `theorem` mở đầu một khẳng định. Tiếp theo là một tên, `two_plus_two`, để các dòng sau có thể dùng kết quả này. Sau dấu hai chấm là mệnh đề, `2 + 2 = 4`. Sau `:=` là chứng minh. Ở đây chứng minh là `rfl`, viết tắt của “reflexivity” (tính phản xạ): hai vế của đẳng thức tính ra cùng một số, và Lean kiểm tra điều này bằng cách tính. Khi Lean chấp nhận dòng này, nó không hiện thông báo nào. Nếu mệnh đề sai, chứng minh thất bại:

```lean
example : 2 + 2 = 5 := rfl
```

Lean đáp lại dòng này bằng một thông báo lỗi, nói rằng `rfl` không chứng minh `2 + 2 = 5`. Từ `example` đưa ra một khẳng định không có tên. Lean chỉ chấp nhận một dòng khi chứng minh chứng minh đúng mệnh đề đó, và nó không chấp nhận chứng minh nào của một mệnh đề sai.

::: figure fig:stmt-lean-anatomy {fig=f1-lean-anatomy width=1}
Các phần của một dòng Lean: từ khóa, tên của kết quả, các giả thiết cùng tên của chúng, mệnh đề sau dấu hai chấm, và chứng minh sau `:=`.
:::

## Các phép nối trong Lean

Trong Lean, một mệnh đề có kiểu `Prop`, viết tắt của “proposition” (mệnh đề). Các phép nối của chương này có các ký hiệu trong bảng dưới đây. Trong trình soạn thảo trên web, bạn gõ một ký hiệu bằng một dấu gạch chéo ngược và một từ: `\and` cho `∧`, `\or` cho `∨`, `\not` cho `¬`, `\to` cho `→` và `\iff` cho `↔`.

| Trong sách này | Trong Lean | Cách gõ |
| --- | --- | --- |
| $\neg p$ | `¬p` | `\not` |
| $p \wedge q$ | `p ∧ q` | `\and` |
| $p \vee q$ | `p ∨ q` | `\or` |
| $p \Rightarrow q$ | `p → q` | `\to` |
| $p \Leftrightarrow q$ | `p ↔ q` | `\iff` |

Lean viết phép kéo theo bằng một mũi tên mảnh. Một chứng minh của $p \wedge q$ là một cặp: một chứng minh của $p$ và một chứng minh của $q$. Nếu `h` là một chứng minh của `p ∧ q`, thì `h.1` là một chứng minh của `p` và `h.2` là một chứng minh của `q`. Ta dựng một cặp bằng dấu ngoặc nhọn. Vậy dòng sau chứng minh rằng $p \wedge q$ kéo theo $q \wedge p$:

```lean
theorem swap_parts (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩
```

Hãy đọc nó từ trái sang phải. Cho `p` và `q` là các mệnh đề. Giả sử `h` là một chứng minh của `p ∧ q`. Khi đó `q ∧ p` đúng, và chứng minh là cặp gồm `h.2`, một chứng minh của `q`, và `h.1`, một chứng minh của `p`. Các phần trong dấu ngoặc tròn trước dấu hai chấm là các giả thiết, mỗi giả thiết có một tên.

Một chứng minh của $p \Rightarrow q$ hoạt động như một cái máy: đưa vào một chứng minh của $p$, nó trả ra một chứng minh của $q$. Để dùng cái máy, hãy viết nó trước dữ liệu vào của nó. Vậy modus ponens, ở @prop:stmt-argument-forms, chỉ là một dòng:

```lean
theorem mp_example (p q : Prop) (hp : p) (hpq : p → q) : q := hpq hp
```

Modus tollens cần thêm một bước. Trong Lean, một chứng minh của `¬q` là một cái máy biến một chứng minh của `q` thành một mâu thuẫn. Để chứng minh `¬p`, ta dựng một cái máy nhận một chứng minh `hp` của `p` và đưa `hpq hp`, một chứng minh của `q`, vào `hnq`:

```lean
theorem mt_example (p q : Prop) (hpq : p → q) (hnq : ¬q) : ¬p :=
  fun hp => hnq (hpq hp)
```

Từ `fun` dựng một cái máy: `fun hp => ...` nghĩa là “cho `hp`, trả về ...”. Đừng lo nếu lúc này dòng này trông lạ. Chương 3 viết chứng minh bằng Lean từng bước một, với mục tiêu hiện ra ở mỗi bước.

## Các luật từ thư viện

Mathlib có các luật của @sec:equivalence dưới những cái tên. Luật De Morgan thứ hai là `not_or`, và luật thứ nhất là `not_and_or`. Luật bài trung là `Classical.em`. Một chứng minh có thể dùng một luật qua tên của nó:

```lean
example (p q : Prop) : ¬(p ∨ q) ↔ ¬p ∧ ¬q := not_or

example (p : Prop) : p ∨ ¬p := Classical.em p
```

Chữ “classical” (cổ điển) là dấu hiệu của một lựa chọn. Các bảng chân trị của ta giả định rằng mỗi mệnh đề đều đúng hoặc sai, và vì thế $p \vee \neg p$ là một hằng đúng. Một số nhà logic học không giả định điều này, và Lean tách các chứng minh dùng nó khỏi các chứng minh khác. Mọi phần toán học trong cuốn sách này đều là cổ điển, như phần lớn toán học đang được dùng.

Lean kiểm tra một chứng minh, nhưng nó không cho bạn biết vì sao một mệnh đề đúng. Chứng minh bằng lời đưa ra lý do, và đó là phần của cuốn sách mà bạn phải đọc. Các dòng Lean cho thấy chứng minh bằng lời không để lại lỗ hổng nào, và chúng cho thấy hình dạng của lập luận dưới một dạng ngắn gọn.

::: check chk:stmt-lean
1. Trong dòng `theorem mp_example (p q : Prop) (hp : p) (hpq : p → q) : q := hpq hp`, đâu là tên, các giả thiết, mệnh đề và chứng minh?
2. Hãy viết bằng các ký hiệu của cuốn sách này mệnh đề mà dòng `example (p q : Prop) (h : p ∧ q) : p := h.1` chứng minh.
3. Lean có chấp nhận `example : 3 + 4 = 7 := rfl` không? Còn `example : 3 + 4 = 8 := rfl` thì sao?
:::
