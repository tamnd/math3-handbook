---
title: Tìm một bổ đề
source: content/F1-proofs/12-lean-proofs/05-finding-lemmas.md
source_hash: "211ae7a9"
translator: agent
reviewed_by: ""
---

Mathlib có vài trăm nghìn định lý. Một chứng minh mười dòng trong Lean thường dùng năm định lý trong số đó, và phần khó là tìm ra chúng. Mục này đưa ra bốn cách: đoán tên, hỏi Lean bằng `exact?` và `apply?`, đọc tài liệu, và tìm theo dạng của mệnh đề. @fig:mathlib-search cho thấy đường đi từ một mệnh đề đến một bổ đề.

::: figure fig:mathlib-search {fig=f1-mathlib-search width=1.0}
Từ một mệnh đề đến một bổ đề của Mathlib. Hãy bắt đầu từ mệnh đề mà bạn cần. Đoán tên của nó theo các quy tắc đặt tên và thử điều đoán bằng `#check`. Nếu đoán sai, hãy hỏi `exact?` trong chứng minh. Nếu cách đó thất bại, hãy tìm trong tài liệu theo từ khóa hoặc theo dạng của mệnh đề, rồi thử bổ đề mà bạn tìm thấy.
:::

## Tên của các bổ đề

Mathlib đặt tên một bổ đề theo mệnh đề của nó. Tên liệt kê các ký hiệu chính của kết luận, từ trái sang phải, bằng chữ, rồi đến từ `of` và các giả thiết. Một số từ cho các ký hiệu:

| Ký hiệu | Từ | Ký hiệu | Từ |
| --- | --- | --- | --- |
| $+$ | `add` | $\leq$ | `le` |
| $\cdot$ | `mul` | $<$ | `lt` |
| $-$ (hai ngôi) | `sub` | $\mid$ | `dvd` |
| $-$ (một ngôi) | `neg` | $0$, $1$ | `zero`, `one` |
| $/$ | `div` | $x^n$ | `pow` |
| $\lvert x \rvert$ | `abs` | $\neq$ | `ne` |

Vậy `Nat.le_of_dvd` nói: với các số tự nhiên, $\leq$ suy ra từ $\mid$. Phát biểu của nó là `0 < n → m ∣ n → m ≤ n`, đó là phần 4 của @prop:divides-rules cho $\mathbb{N}$. Bổ đề `add_comm` nói $a + b = b + a$, `mul_pos` nói rằng tích của các số dương là số dương, và `Nat.Prime.two_le` nói rằng một số nguyên tố ít nhất bằng 2. Phần đầu của một tên, như `Nat.` hay `Int.`, là không gian tên: kiểu mà bổ đề nói về. Một tên có dấu chấm sau một kiểu, như `Nat.Prime.two_le`, có thể được dùng với ký pháp dấu chấm: nếu `hp : p.Prime` thì `hp.two_le` là một chứng minh của `2 ≤ p`.

Tên có thể thay đổi. Mathlib đổi tên các bổ đề khi tìm được một tên tốt hơn, và giữ tên cũ trong vài tháng như một bí danh lỗi thời, kèm một cảnh báo. Nếu một tên trong cuốn sách này gây ra cảnh báo như vậy, cảnh báo đó cho biết tên mới.

## Thử một điều đoán

Lệnh `#check` in ra phát biểu của một tên. Nếu tên không tồn tại, Lean sẽ báo như vậy.

```lean
#check Nat.Prime.two_le
#check @Nat.le_of_dvd
#check @Nat.exists_infinite_primes
```

Lean in ra:

```text
Nat.Prime.two_le {p : ℕ} : Nat.Prime p → 2 ≤ p
@Nat.le_of_dvd : ∀ {m n : ℕ}, 0 < n → m ∣ n → m ≤ n
Nat.exists_infinite_primes : ∀ (n : ℕ), ∃ p, n ≤ p ∧ Nat.Prime p
```

Ký hiệu `@` cho thấy mọi đối số, kể cả những đối số trong dấu ngoặc nhọn, mà Lean tự tìm khi bổ đề được dùng. Dòng cuối là dạng của Mathlib cho tính vô hạn của các số nguyên tố: với mỗi $n$ có một số nguyên tố $p$ với $n \leq p$.

## exact? và apply?

Tactic `exact?` tìm trong Mathlib một bổ đề đóng được mục tiêu với các giả thiết trong ngữ cảnh. Khi tìm thấy, nó in ra các chữ `Try this:` rồi đến dòng cần dùng.

```lean
example (p : ℕ) (hp : p.Prime) : 2 ≤ p := by exact?
example (a b : ℕ) (h : a ∣ b) (hb : 0 < b) : a ≤ b := by exact?
example (x y : ℝ) : |x + y| ≤ |x| + |y| := by exact?
```

Với ba mục tiêu này, Lean in ra:

```text
Try this:
  [apply] exact Nat.Prime.two_le hp
Try this:
  [apply] exact Nat.le_of_dvd hb h
Try this:
  [apply] exact abs_add_le x y
```

Dấu `[apply]` là một nút trong trình soạn thảo: bấm vào nó sẽ đặt dòng đó vào tệp. Khi đặt các bổ đề vào chỗ của `exact?`, các dòng trở thành:

```lean
example (p : ℕ) (hp : p.Prime) : 2 ≤ p := by exact Nat.Prime.two_le hp
example (a b : ℕ) (h : a ∣ b) (hb : 0 < b) : a ≤ b := by exact Nat.le_of_dvd hb h
example (x y : ℝ) : |x + y| ≤ |x| + |y| := by exact abs_add_le x y
```

Hãy chép dòng được gợi ý vào chỗ của `exact?`. Việc tìm kiếm đọc toàn bộ Mathlib, nên nó có thể mất một phút hoặc hơn, và lâu hơn nhiều trên một máy tính chậm. Khi bạn biết tên, `exact` cùng với tên chạy ngay lập tức. Nó chỉ tìm thấy một bổ đề khi mục tiêu đúng là một trường hợp của kết luận của bổ đề đó. Nếu nó thất bại, hãy thay đổi mục tiêu: chứng minh một mệnh đề tổng quát hơn, hoặc tách mục tiêu thành các phần bằng `constructor` hay `have`.

Tactic `apply?` tìm các bổ đề có kết luận khớp với mục tiêu, và liệt kê chúng cùng với các mục tiêu mà mỗi bổ đề để lại. Hãy dùng nó khi không có bổ đề nào đóng được mục tiêu ngay.

## Tài liệu

Tài liệu của Mathlib là một trang web có một trang cho mỗi tệp của Mathlib và một ô tìm kiếm theo tên [@mathlib2026]. Mỗi trang liệt kê các định nghĩa và định lý của tệp cùng với phát biểu của chúng. Để tìm một bổ đề về số nguyên tố, hãy mở tệp về số nguyên tố và đọc danh sách các tên. Việc này cũng cho bạn biết Mathlib đã có những gì, và điều đó giúp ích cho lần sau.

Hai công cụ tìm kiếm tìm bổ đề theo dạng của mệnh đề. Loogle nhận một mẫu, như `_ ∣ _ → _ ≤ _`, và liệt kê các bổ đề có phát biểu chứa mẫu đó. LeanSearch nhận một mệnh đề bằng tiếng Anh thông thường, như “a divisor of a positive number is at most the number” (một ước của một số dương không lớn hơn số đó). Cả hai đều cho một tên, và bạn thử tên đó bằng `#check`.

## Khi không có bổ đề

Đôi khi sự kiện bạn cần không có trong Mathlib, hoặc có nhưng ở một dạng không khớp. Khi đó hãy tự chứng minh nó, dưới dạng một `have` trong chứng minh hoặc một `theorem` riêng đứng trước chứng minh. Một định lý riêng tốt hơn khi sự kiện có ý nghĩa riêng của nó, vì khi đó bạn dùng lại được nó. Đây cũng là quy tắc như trên giấy: một chứng minh dài dễ đọc hơn khi nó được cắt thành các bổ đề.

::: check chk:lp-find
1. Hãy đoán tên của bổ đề $a \cdot b = b \cdot a$, và tên của bổ đề “$a < b$ kéo theo $a \leq b$”.
2. Bổ đề `Nat.succ_le_of_lt` nói gì?
3. `exact?` thất bại với mục tiêu của bạn. Hãy nêu ba việc bạn có thể làm tiếp theo.
:::
