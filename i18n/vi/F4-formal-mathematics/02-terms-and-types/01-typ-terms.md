---
title: Hạng thức và kiểu của chúng
source: content/F4-formal-mathematics/02-terms-and-types/01-typ-terms.md
source_hash: "334af8e3"
translator: agent
reviewed_by: ""
---

Trong lý thuyết tập hợp, một đối tượng có thể là phần tử của nhiều tập: số 3 nằm trong $\mathbb{N}$, trong $\mathbb{Z}$, trong $\mathbb{R}$ và trong $\{1, 2, 3\}$. Lean làm việc theo cách khác. Mỗi đối tượng có đúng một kiểu, được cố định khi đối tượng được viết ra, và Lean biết kiểu đó mà không cần chứng minh. Mục này nói điều đó có nghĩa là gì, và Lean tìm ra kiểu như thế nào.

## Hạng thức và kiểu

Một biểu thức của Lean là một hạng thức. Số, hàm, mệnh đề, chứng minh và kiểu đều là hạng thức.

::: definition def:typ-typed-term (Hạng thức có kiểu) {lean="none: typing is a judgement of the system, not a declaration"}
Một **hạng thức có kiểu** là một hạng thức $t$ cùng với kiểu $T$ của nó, viết là $t : T$ và đọc là “$t$ có kiểu $T$”. Trong Lean mỗi hạng thức có đúng một kiểu. Lean tính kiểu đó từ hạng thức và từ ngữ cảnh, và nó từ chối một hạng thức mà nó không gán được kiểu.
:::

Lệnh `#check` in ra một hạng thức và kiểu của nó.

```lean
#check 3
#check (3 : ℝ)
#check true
#check "three"
#check [1, 2, 3]
#check (1, true)
#check ℕ
#check 2 + 2 = 4
```

```text
3 : ℕ
3 : ℝ
Bool.true : Bool
"three" : String
[1, 2, 3] : List ℕ
(1, true) : ℕ × Bool
ℕ : Type
2 + 2 = 4 : Prop
```

Mỗi dòng là một phán đoán $t : T$. Kiểu `List ℕ` là kiểu của các danh sách số tự nhiên, còn `ℕ × Bool` là kiểu của các cặp có thành phần thứ nhất trong `ℕ` và thành phần thứ hai trong `Bool`. Hai dòng cần một lời giải thích. Kiểu `ℕ` tự nó là một hạng thức, có kiểu `Type`; @sec:typ-universes nói `Type` là gì. Mệnh đề `2 + 2 = 4` là một hạng thức có kiểu `Prop`, kiểu của các mệnh đề; @sec:typ-propositions nói các hạng thức của nó là gì.

Một kiểu không phải là một tập hợp. Bạn không thể hỏi `3` có nằm trong `ℝ` hay không: phán đoán `3 : ℕ` là một sự kiện về cách hạng thức được viết, không phải một mệnh đề mà Lean chứng minh. Vì vậy không có hạng thức `3 ∈ ℕ` nào để chứng minh. Một *tập hợp* trong Mathlib là một thứ khác, một vị từ trên một kiểu: `{n : ℕ | n < 5}` có kiểu `Set ℕ`, và `3 ∈ {n : ℕ | n < 5}` là một mệnh đề có chứng minh. Chương 8 quay lại với tập hợp.

## Chữ số

Hạng thức `3` đứng riêng có kiểu `ℕ`. Hạng thức `(3 : ℝ)` có kiểu `ℝ`. Chúng là hai hạng thức khác nhau, và Lean lưu chúng theo những cách khác nhau. Khi Lean đọc một chữ số, nó tìm kiểu mà vị trí đó đòi hỏi, và nếu không có, nó lấy `ℕ`.

```lean
#check (2 : ℕ) + 3
#check (2 : ℝ) + 3
#check 2 + (3 : ℤ)
#eval (7 : ℕ) / 2
#eval (7 : ℚ) / 2
```

```text
2 + 3 : ℕ
2 + 3 : ℝ
2 + 3 : ℤ
3
7 / 2
```

Tổng `2 + 3` có một kiểu, nên cả hai chữ số nhận kiểu của chữ số đã được cố định. Ở dòng thứ hai, Lean biến `3` thành một số thực. Ở dòng thứ ba, `2` bên trái trở thành một số nguyên, dù Lean gặp nó trước: Lean thu thập những gì nó biết về cả hạng thức trước khi cố định các kiểu. Phép chia cho thấy vì sao kiểu quan trọng: trong `ℕ`, $7 / 2$ là $3$, còn trong `ℚ` nó là phân số $7/2$. Lean không tính toán với `ℝ` bằng `#eval`, vì một số thực không phải là dữ liệu mà máy tính lưu được.

Đằng sau chữ số là một hàm. Một chữ số `n` của một kiểu `α` là hạng thức `OfNat.ofNat n`, mà kiểu đó có được từ một *thể hiện* (instance) của `OfNat`. Chương 4 nói thể hiện là gì. Lúc này chỉ cần biết rằng `ℕ`, `ℤ`, `ℚ`, `ℝ` và `ℂ` mỗi kiểu có chữ số riêng của nó.

## Phép ép kiểu

Trong Lean một số tự nhiên không phải là một số thực, vì mỗi hạng thức có một kiểu. Khi một số tự nhiên đứng ở chỗ cần một số thực, Lean chèn vào một hàm gửi nó sang `ℝ`. Hàm này là một *phép ép kiểu* (coercion), và Lean in nó ra thành một mũi tên `↑`.

```lean
example (n : ℕ) (x : ℝ) : ℝ := n + x
#check fun (n : ℕ) (x : ℝ) => n + x
```

```text
fun n x => ↑n + x : ℕ → ℝ → ℝ
```

Mũi tên `↑n` là ảnh của `n` trong `ℝ`. Phần lớn thời gian bạn không thấy nó, nhưng nó làm thay đổi chứng minh: một sự kiện về `n` trong `ℕ` chưa phải là một sự kiện về `↑n` trong `ℝ` cho tới khi một bổ đề chuyển nó sang. Tactic `push_cast` đẩy các mũi tên xuống các biến, còn `norm_cast` dùng các sự kiện ở cả hai phía. Chương 7 cho thấy cả hai.

::: example ex:typ-sub (Cùng một phép trừ trong hai kiểu)
Trong `ℕ` không có $-1$, và Lean định nghĩa $a - b$ bằng $0$ khi $a < b$. Vì vậy khẳng định $(n - 1) + 1 = n$ sai với $n = 0$ trong `ℕ`, và đúng với mọi số nguyên.

```lean
example : ((0 : ℕ) - 1) + 1 = 1 := rfl
example (n : ℤ) : (n - 1) + 1 = n := by ring
```

Dòng đầu nói rằng trong `ℕ`, $(0 - 1) + 1 = 1$, không phải $0$. Tactic `ring` chứng minh dòng thứ hai cho mọi số nguyên. Nó không chứng minh khẳng định cho `ℕ`, vì khẳng định sai ở đó. Một chứng minh về phép trừ trong `ℕ` cần giả thiết $1 \le n$, và một tactic như `omega` biết quy tắc của `ℕ`.

```lean
example (n : ℕ) (h : 1 ≤ n) : (n - 1) + 1 = n := by omega
```
:::

::: check chk:typ-terms
1. Lean trả lời gì với `#check (1 : ℚ) / 3` và với `#check [(1 : ℝ), 2]`?
2. Vì sao `3 ∈ ℕ` không phải là một mệnh đề trong Lean, còn `3 ∈ {n : ℕ | n < 5}` thì là?
3. Trong `example (a b : ℕ) (h : a < b) : (a : ℤ) - b < 0`, Lean đặt một phép ép kiểu ở đâu?
:::
