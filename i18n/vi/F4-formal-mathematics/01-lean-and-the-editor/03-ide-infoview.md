---
title: Khung infoview
source: content/F4-formal-mathematics/01-lean-and-the-editor/03-ide-infoview.md
source_hash: "7bfcd57e"
translator: agent
reviewed_by: ""
---

Khi viết một chứng minh trên giấy, bạn giữ trong đầu những gì bạn biết và những gì còn phải chứng minh. Lean giữ điều này trong một danh sách, và cho bạn xem danh sách đó tại mỗi điểm của chứng minh. **Khung infoview** là khung của trình soạn thảo cho thấy những gì Lean biết tại con trỏ. Nó cho thấy trạng thái của chứng minh, các câu trả lời cho `#check` và `#eval`, và các thông báo cho dòng đó. Bạn đã gặp nó trong F1, @sec:paper-to-lean. Mục này đọc nó một cách cẩn thận.

## Mục tiêu

Thứ chính trong khung infoview là mục tiêu. F1 đã mô tả nó bằng lời. Đây là định nghĩa.

::: definition def:ide-goal (Mục tiêu) {lean="none: a goal is a state of the elaborator, printed in the infoview, not a declaration"}
Một **mục tiêu** là một phát biểu còn phải chứng minh, cùng với ngữ cảnh của nó. Ngữ cảnh là một danh sách các tên, mỗi tên có một kiểu. Một tên có kiểu là một loại đối tượng, như `ℕ` hay `Set ℝ`, là một biến. Một tên có kiểu là một phát biểu là một giả thiết: một sự kiện mà bạn được dùng. Phát biểu còn phải chứng minh là đích. Lean in một mục tiêu dưới dạng ngữ cảnh của nó, mỗi dòng một mục, rồi đến ký hiệu `⊢` (dấu chữ T ngang) và đích.
:::

Một tactic tác động lên mục tiêu đầu tiên. Nó đóng mục tiêu lại, hoặc thay mục tiêu bằng các mục tiêu mới. Một chứng minh ở chế độ tactic hoàn tất khi không còn mục tiêu nào. Các từ “mục tiêu” và “đích” thường được dùng cho cùng một thứ, phát biểu sau `⊢`. Cuốn sách này nói “mục tiêu” cho toàn bộ trạng thái của @def:ide-goal và “đích” cho phát biểu sau dấu chữ T ngang.

@fig:ide-goal-anatomy cho thấy một mục tiêu với các phần được gọi tên. Đó là mục tiêu của @fig:ide-opening, sau dòng `use a + b`.

::: figure fig:ide-goal-anatomy {fig=f4-ide-goal-anatomy width=1.0}
Một mục tiêu với các phần của nó. Dòng đầu tiên nêu tên trường hợp. Tiếp đến là các biến `m`, `n`, `a` và `b`, có kiểu `ℕ`, và các giả thiết `ha` và `hb`, là các phương trình. Dòng có dấu chữ T ngang `⊢` chứa đích. Dấu ngoặc nhọn bên phải nói những gì bạn được dùng và những gì bạn phải chứng minh.
:::

Ba điều nhỏ trong hình giúp bạn đọc một mục tiêu nhanh.

- Các tên cùng kiểu chung một dòng: `m n a : ℕ` thay cho ba dòng `m : ℕ`, `n : ℕ` và `a : ℕ`.
- Thứ tự của ngữ cảnh là thứ tự mà các tên đi vào. Ở đây `a` và `ha` đến từ một tactic, còn `b` và `hb` từ tactic tiếp theo.
- Dòng đầu tiên, `case h`, là tên của mục tiêu. Lean đặt tên cho các mục tiêu khi một tactic tạo ra nhiều hơn một mục tiêu, hay khi nó điền vào một phần của một phát biểu. Bạn chỉ cần tên khi bạn chọn một mục tiêu theo tên của nó.

## Mục tiêu sau mỗi dòng

Chứng minh dưới đây là chứng minh của @fig:ide-opening. Hãy gõ nó và lần lượt đặt con trỏ ở cuối mỗi dòng.

```lean
example (m n : ℕ) (hm : Even m) (hn : Even n) : Even (m + n) := by
  obtain ⟨a, ha⟩ := hm
  obtain ⟨b, hb⟩ := hn
  use a + b
  rw [ha, hb]
  ring
```

Ở cuối dòng đầu tiên, sau `by`, khung infoview cho thấy mục tiêu trước tactic đầu tiên. Các biến `m` và `n` và các giả thiết `hm : Even m` và `hn : Even n` nằm trong ngữ cảnh, và đích là `Even (m + n)`. Trong Mathlib, `Even m` nói rằng có một `r` với `m = r + r`. Tactic `obtain ⟨a, ha⟩ := hm` tách điều này ra, như `rcases` đã làm trong F1. Nó bỏ `hm` đi và đặt vào chỗ đó một số `a` và phương trình `ha`.

```text
m n : ℕ
hn : Even n
a : ℕ
ha : m = a + a
⊢ Even (m + n)
```

@fig:ide-goal-steps cho thấy phần còn lại. Mỗi hàng là một dòng của chứng minh, và bên phải nó là phần của mục tiêu mà dòng đó đã thay đổi.

::: figure fig:ide-goal-steps {fig=f4-ide-goal-steps width=1.0}
Một chứng minh, với mục tiêu sau mỗi dòng. Mỗi dòng `obtain` trong hai dòng đặt một số và một phương trình vào ngữ cảnh. Dòng `use a + b` cho nhân chứng, và đích trở thành một phương trình. Dòng `rw [ha, hb]` đặt `a + a` vào chỗ của `m` và `b + b` vào chỗ của `n`. Dòng `ring` đóng mục tiêu, và không còn mục tiêu nào.
:::

Hãy đọc hình từ trên xuống, và nói từng bước bằng lời. “Đặt $m = a + a$ và $n = b + b$. Ta lấy $a + b$ làm nhân chứng, nên ta phải chứng minh $m + n = (a + b) + (a + b)$. Theo $a$ và $b$, điều này là $(a + a) + (b + b) = (a + b) + (a + b)$, đúng theo đại số.” Đây là chứng minh trên giấy, và khung infoview đã cho thấy từng bước của nó.

## Một mục tiêu chứa một sự kiện mới

Tactic `have` thêm một sự kiện vào ngữ cảnh, kèm chứng minh riêng của nó. Mục tiêu vẫn như cũ, nhưng ngữ cảnh của nó lớn hơn.

```lean
example (x : ℝ) (h : 0 < x) : 0 < x ^ 2 + x := by
  have h2 : 0 < x ^ 2 := by positivity
  linarith
```

Sau dòng `have`, khung infoview cho thấy giả thiết mới `h2`.

```text
x : ℝ
h : 0 < x
h2 : 0 < x ^ 2
⊢ 0 < x ^ 2 + x
```

Bây giờ đích suy ra từ `h` và `h2` bằng cách cộng chúng lại, và `linarith` tìm ra điều này. Tactic `positivity` chứng minh rằng một biểu thức là dương (hay không âm) từ dạng của nó: ở đây, bình phương của một số khác không. Chương 7 nói thêm về cả hai tactic.

## Nhiều mục tiêu

Một số tactic tạo ra hai mục tiêu hay nhiều hơn. Tactic `constructor` tách một mục tiêu `p ∧ q` thành một mục tiêu cho `p` và một mục tiêu cho `q`. Khi đó khung infoview cho thấy tất cả chúng, và một tactic tác động lên mục tiêu đầu tiên.

```lean
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := by
  constructor
  · exact hp
  · exact hq
```

Sau `constructor`, khung infoview cho thấy hai mục tiêu, với các tên `left` và `right`.

```text
case left
p q : Prop
hp : p
hq : q
⊢ p

case right
p q : Prop
hp : p
hq : q
⊢ q
```

Dấu chấm `·` (gõ `\.`) bắt đầu chứng minh của một mục tiêu. Các dòng sau dấu chấm, thụt vào, phải đóng hoàn toàn mục tiêu đó, và Lean báo lỗi nếu chúng không làm được. Hãy dùng một dấu chấm cho mỗi mục tiêu khi một tactic tạo ra nhiều hơn một mục tiêu. Khi đó hình dạng của chứng minh cho thấy các trường hợp, như các chữ “Trong trường hợp thứ nhất” làm trên giấy.

## Kiểu được chờ đợi và thông tin khi rê chuột

Khung infoview cho thấy nhiều hơn các mục tiêu. Khi con trỏ ở bên trong một hạng thức, khung infoview cho thấy kiểu được chờ đợi: kiểu mà một hạng thức ở chỗ đó phải có. Một cách tốt để thấy nó là viết `_` vào chỗ của một phần của một hạng thức. Khi đó Lean cho bạn biết chỗ trống phải là gì.

```text
example (x : ℝ) (h : 0 < x) : 0 ≤ x := le_of_lt _
```

Bổ đề `le_of_lt` biến một chứng minh của `a < b` thành một chứng minh của `a ≤ b`. Vậy chỗ trống phải là một chứng minh của `0 < x`, và thông báo lỗi nói đúng như vậy: nó không điền được chỗ trống, và nó cho thấy mục tiêu của chỗ trống.

```text
don't know how to synthesize placeholder for argument `hab`
context:
x : ℝ
h : 0 < x
⊢ 0 < x
```

Bây giờ `h` điền vào chỗ trống, và `le_of_lt h` là một chứng minh.

Thông tin khi rê chuột là sự trợ giúp khác luôn có sẵn. Hãy giữ chuột trên một tên, một tactic hay một ký hiệu, và một khung nhỏ cho thấy nó là gì. Với một tên, khung cho thấy kiểu và chuỗi tài liệu, với một tactic là chuỗi tài liệu, và với một ký hiệu là chữ viết tắt. Một cú nhấp vào một tên khi giữ Ctrl (Cmd trên máy Mac) mở tệp nơi tên đó được định nghĩa. Cùng nhau, khung infoview và thông tin khi rê chuột trả lời phần lớn các câu hỏi dạng “đây là gì?”.

::: check chk:ide-infoview
1. Trong mục tiêu `x y : ℝ`, `hx : 0 < x`, `hxy : x < y`, `⊢ 0 < y`, những tên nào là biến và những tên nào là giả thiết? Đích là gì?
2. Sau `obtain ⟨a, ha⟩ := hm` trong chứng minh ở trên, giả thiết `hm` không còn trong ngữ cảnh. Vì sao chứng minh không cần nó?
3. Một mục tiêu là `⊢ p ∧ q ∧ r`. Có bao nhiêu mục tiêu sau một lần `constructor`, và đích của chúng là gì?
:::
