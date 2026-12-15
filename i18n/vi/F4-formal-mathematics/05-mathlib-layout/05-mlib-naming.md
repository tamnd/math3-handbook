---
title: Các quy ước đặt tên
source: content/F4-formal-mathematics/05-mathlib-layout/05-mlib-naming.md
source_hash: "94b3ca29"
translator: agent
reviewed_by: ""
---

Không ai học thuộc được tên của 270 000 định lý. Nhưng trong Mathlib, tên của một định lý được tạo ra từ phát biểu của nó theo các quy tắc cố định, nên bạn thường đoán được một tên mà bạn chưa từng thấy, và đọc ra một phát biểu từ một tên. Các quy tắc này là các quy ước đặt tên.

::: definition def:mlib-naming-convention (Quy ước đặt tên) {lean="none: a rule for writers and reviewers, not a declaration"}
Các **quy ước đặt tên** của Mathlib là các quy tắc cho một khai báo tên của nó từ loại và phát biểu của nó. Một định lý nhận một tên dạng `snake_case` gồm các từ cho các ký hiệu trong kết luận của nó, đọc từ trái sang phải, tiếp theo là `_of_` và các từ cho các giả thiết của nó.
:::

## Kiểu chữ của một tên

Kiểu chữ hoa thường của một tên cho biết khai báo là loại gì.

- Các định lý, và mọi chứng minh của mệnh đề, có tên dạng `snake_case`: `mul_comm`, `le_of_lt`.
- Các kiểu, mệnh đề, cấu trúc và lớp có tên dạng `UpperCamelCase`: `Finset`, `LinearMap`, `Module`.
- Một hàm có kiểu chữ của thứ mà nó trả về. `Nat.Prime` trả về một mệnh đề, nên nó ở dạng `UpperCamelCase`. `Nat.succ` và `Finset.card` trả về các số, nên chúng ở dạng `lowerCamelCase`.
- Một tên dạng `UpperCamelCase` khi là một phần của tên định lý được viết ở dạng `lowerCamelCase`: `Nat.prime_def_lt` là một định lý về `Nat.Prime`.

## Ký hiệu thành từ

Trong tên của một định lý, mỗi ký hiệu của phát biểu trở thành một từ. Bảng cho các từ thường gặp.

| Ký hiệu | Từ | Ký hiệu | Từ | Ký hiệu | Từ |
| --- | --- | --- | --- | --- | --- |
| `+` | `add` | `≤` | `le` | `0` | `zero` |
| `*` | `mul` | `<` | `lt` | `1` | `one` |
| `-` (hai ngôi) | `sub` | `=` | `eq` | `⊆` | `subset` |
| `-` (một ngôi) | `neg` | `≠` | `ne` | `∣` | `dvd` |
| `/` | `div` | `¬` | `not` | `∈` | `mem` |
| `⁻¹` | `inv` | `↔` | `iff` | `∑` | `sum` |
| `^` | `pow` | `∧`, `∨` | `and`, `or` | `∘` | `comp` |

Một số sự kiện về $0$ có từ riêng: `pos` cho `0 < a`, `nonneg` cho `0 ≤ a`, `neg` cho `a < 0`, `nonpos` cho `a ≤ 0`, và `ne_zero` cho `a ≠ 0`. Mathlib phát biểu các sự kiện bằng `≤` và `<`, không bằng `≥` và `>`, nên một tên chứa `ge` hoặc `gt` là hiếm: `ne_of_gt` là một tên như thế, và giả thiết của nó là `b < a`. Các từ cho các luật thì ngắn: `comm`, `assoc`, `refl`, `symm`, `trans`, `antisymm`, `cancel`, `inj`.

Các từ đi theo thứ tự của các ký hiệu, nên `mul_add` nói về `a * (b + c)` còn `add_mul` nói về `(a + b) * c`. Với một đẳng thức, tên thường chỉ mô tả vế trái: `zero_add` là `0 + a = a`, và `two_mul` là `2 * n = n + n`.

## Kết luận và giả thiết

Tên nói kết luận trước. Các giả thiết đến sau `_of_`, theo thứ tự mà chúng xuất hiện. @fig:mlib-name-parts cắt hai tên thành các phần của chúng.

::: figure fig:mlib-name-parts {fig=f4-mlib-name-parts width=0.65}
Hai tên của Mathlib được cắt thành các từ. `Nat.succ_le_iff` nằm trong không gian tên `Nat`, và các từ của nó là các ký hiệu ở vế trái của nó, rồi tới `iff`. `le_of_lt` gọi kết luận của nó là `le`, rồi `of`, rồi giả thiết của nó là `lt`.
:::

Một định lý có phát biểu là một `↔` gọi tên vế trái của nó rồi `iff`, hoặc cả hai vế khi vế trái không đủ để phân biệt định lý. Nhiều tên lược đi các giả thiết đã rõ từ ngữ cảnh. Bảng này cho các tên tại phiên bản cố định cùng phát biểu của chúng, như `#check` in ra.

| Tên | Phát biểu | Cách đọc |
| ------------------------ | ---------------------------------- | ------------------------------------ |
| `le_of_lt` | `a < b → a ≤ b` | `le`, từ `lt` |
| `lt_of_le_of_lt` | `a ≤ b → b < c → a < c` | `lt`, từ `le` và `lt` |
| `mul_pos` | `0 < a → 0 < b → 0 < a * b` | `a * b` là dương |
| `sq_nonneg` | `0 ≤ a ^ 2` | một bình phương không âm |
| `ne_of_gt` | `b < a → a ≠ b` | `ne`, từ `gt` |
| `Nat.succ_le_iff` | `m.succ ≤ n ↔ m < n` | vế trái, rồi `iff` |
| `not_lt` | `¬a < b ↔ b ≤ a` | vế trái, rồi không gì nữa |
| `lt_iff_le_and_ne` | `a < b ↔ a ≤ b ∧ a ≠ b` | cả hai vế |
| `Nat.pos_of_ne_zero` | `n ≠ 0 → 0 < n` | `pos`, từ `ne_zero` |
| `Finset.card_le_card` | `s ⊆ t → s.card ≤ t.card` | chỉ kết luận |
| `Nat.Prime.two_le` | `Nat.Prime p → 2 ≤ p` | trong không gian tên của giả thiết |
| `Odd.add_odd` | `Odd a → Odd b → Even (a + b)` | trong không gian tên của giả thiết đầu tiên |

Hai dòng cuối cho thấy các tên được tạo cho ký hiệu dấu chấm: định lý nằm trong không gian tên của kiểu của giả thiết đầu tiên của nó, để `hp.two_le` hoạt động với `hp : p.Prime`, như trong Mục 5.4.

Với các quy tắc này, bạn có thể viết một chứng minh từ một phỏng đoán, và Lean cho bạn biết ngay nếu phỏng đoán sai:

```lean
example (a b : ℝ) (ha : 0 < a) (hb : 0 < b) : 0 < a * b := mul_pos ha hb
example (a : ℝ) : 0 ≤ a ^ 2 := sq_nonneg a
example (m n : ℕ) (h : m < n) : m.succ ≤ n := Nat.succ_le_iff.mpr h
example (a b : ℤ) (h : a < b) : a ≤ b := le_of_lt h
example (a b c : ℝ) (hc : 0 < c) (h : a * c ≤ b) : a ≤ b / c := (le_div_iff₀ hc).mpr h
```

## Trái, phải, dấu phẩy trên và chỉ số dưới

Khi hai định lý chỉ khác nhau ở phía của một hạng tử, các từ `left` và `right` cho biết phía nào. Hai luật giản ước của phép trừ:

```lean
#check add_sub_cancel_left
#check add_sub_cancel_right
```

```text
add_sub_cancel_left.{u_3} {G : Type u_3} [AddCommGroup G] (a b : G) : a + b - a = b
add_sub_cancel_right.{u_1} {G : Type u_1} [AddGroup G] (a b : G) : a + b - b = a
```

Từ đó chỉ hạng tử nào là một lựa chọn khác nhau từ họ định lý này sang họ định lý khác, và một lựa chọn có thể thay đổi. Cuối năm 2023, `add_le_add_left` phát biểu `b ≤ c → a + b ≤ a + c`, với hạng tử cố định `a` ở bên trái. Tại phiên bản cố định, nó phát biểu dạng kia:

```lean
#check add_le_add_left
```

```text
add_le_add_left.{u_1} {α : Type u_1} {b c : α} [Add α] [LE α] [i : AddRightMono α] (bc : b ≤ c) (a : α) :
  b + a ≤ c + a
```

Vì vậy hãy kiểm tra một tên có `left` hoặc `right` trước khi dùng nó. Dấu phẩy trên `'` đánh dấu một biến thể của một định lý có tên không có dấu phẩy trên, thường với các giả thiết khác hoặc một lớp yếu hơn. Chỉ số dưới `₀` đánh dấu một phiên bản cho một cấu trúc có phần tử không, như một trường hoặc một nhóm có phần tử không: `le_div_iff₀` cần `0 < c`, và nó được phát biểu cho mọi `GroupWithZero` có một thứ tự.

## Tìm một tên

Khi các quy tắc cho ra một tên không tồn tại, Lean báo `Unknown identifier`. Khi đó tactic `exact?` của Mục 1.6 tìm trong thư viện một định lý đóng được mục tiêu. Chương 6 trình bày cách tìm kiếm này và các cách khác: theo dạng của một phát biểu, và theo một phát biểu bằng lời.

::: check chk:mlib-naming
1. Hãy đoán tên của định lý `a * b = b * a`, và của định lý `0 ≤ a → 0 ≤ b → 0 ≤ a + b`.
2. Hãy đọc phát biểu của `Nat.lt_succ_iff`.
3. `div_self` nói gì, và nó phải có giả thiết nào?
:::
