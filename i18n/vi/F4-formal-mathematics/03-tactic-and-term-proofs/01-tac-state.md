---
title: Trạng thái tactic
source: content/F4-formal-mathematics/03-tactic-and-term-proofs/01-tac-state.md
source_hash: "8895b1fc"
translator: agent
reviewed_by: ""
---

Một chứng minh trong chế độ tactic bắt đầu bằng `by`, và sau `by` là một danh sách các tactic. Giữa hai tactic, Lean giữ một bản ghi về những gì còn phải chứng minh. Khung infoview hiển thị bản ghi này, và đó là thứ mà một tactic tác động lên. Mục này nói bản ghi đó là gì, và một danh sách tactic trở thành một hạng thức như thế nào.

## Mục tiêu và giả thiết

Đây là một chứng minh ngắn của $p \wedge q$ từ $p$ và $q$. Lệnh `trace_state` in trạng thái tại chỗ của nó, để bạn đọc được trạng thái trong phần thông báo cũng như trong khung infoview.

```lean
theorem F4.and_intro' (p q : Prop) (hp : p) (hq : q) : p ∧ q := by
  trace_state
  constructor
  trace_state
  · exact hp
  · exact hq
```

`trace_state` thứ nhất in một mục tiêu, và cái thứ hai in hai mục tiêu:

```text
p q : Prop
hp : p
hq : q
⊢ p ∧ q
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

Mỗi mục tiêu có hai phần. Phía trên ký hiệu `⊢` là các giả thiết: những tên mà chứng minh được dùng, mỗi tên với kiểu của nó. Các biến `p q : Prop` cũng là giả thiết theo nghĩa này, vì một giả thiết là một tên có kiểu, và một chứng minh là một hạng thức như mọi hạng thức khác. Phía dưới ký hiệu là đích, tức kiểu mà ta cần một hạng thức của nó. Một mục tiêu có thể có tên, như `case left`, do tactic tạo ra nó chọn.

::: definition def:tac-tactic-state (Trạng thái tactic) {lean="none: an object of the elaborator, not a declaration"}
Một **trạng thái tactic** là một danh sách các mục tiêu. Mỗi mục tiêu có một ngữ cảnh, là một danh sách các giả thiết $x_1 : A_1, \dots, x_n : A_n$, và một đích, là một kiểu $B$. Kiểu $A_i$ có thể dùng $x_1, \dots, x_{i-1}$, và $B$ có thể dùng tất cả chúng. *Đóng* một mục tiêu là đưa ra một hạng thức có kiểu $B$ trong ngữ cảnh của nó. Mục tiêu đầu tiên của danh sách là *mục tiêu chính*.
:::

Một tactic tác động lên mục tiêu chính. Nó có thể đóng mục tiêu đó, có thể biến nó thành một mục tiêu khác, hoặc có thể biến nó thành nhiều mục tiêu. Tactic `constructor` ở trên đã thay mục tiêu `p ∧ q` bằng hai mục tiêu `p` và `q`, và mỗi `exact` đóng một mục tiêu. Khi danh sách rỗng, khung infoview hiện "No goals", và chứng minh xong. @fig:tac-state-machine cho thấy các trạng thái của chứng minh này.

::: figure fig:tac-state-machine {fig=f4-tac-state-machine width=1.0}
Các trạng thái của chứng minh `F4.and_intro'`. Mỗi ô là một trạng thái, và mỗi mũi tên là một tactic. `constructor` biến một mục tiêu thành hai, với cùng các giả thiết trong mỗi mục tiêu, và mỗi `exact` đóng mục tiêu chính. Chứng minh kết thúc khi danh sách mục tiêu rỗng.
:::

## Mục tiêu là các lỗ trong một hạng thức

Một tactic làm nhiều hơn việc thay đổi các mục tiêu: nó viết một phần của một hạng thức. Ở đầu chứng minh, hạng thức là một ẩn duy nhất, viết là `?m`, có kiểu `p ∧ q`. Tactic `constructor` đặt hàm tạo `And.intro` vào chỗ của nó, với hai ẩn mới: `And.intro ?left ?right`. Hai mục tiêu mới là kiểu của hai ẩn này. Rồi `exact hp` đặt `hp` vào chỗ của `?left`, và `exact hq` đặt `hq` vào chỗ của `?right`.

Lean gọi các ẩn này là *biến meta* (metavariable), và viết chúng với một dấu chấm hỏi. Một mục tiêu của trạng thái tactic là một biến meta cùng với kiểu và ngữ cảnh của nó. Vậy trạng thái tactic là danh sách các lỗ còn lại trong một hạng thức chưa hoàn thành. Khi không còn lỗ nào, hạng thức hoàn thành, và Lean lưu nó làm chứng minh. Lệnh `#print` cho thấy nó:

```lean
#print F4.and_intro'
```

```text
theorem F4.and_intro' : ∀ (p q : Prop), p → q → p ∧ q :=
fun p q hp hq => ⟨hp, hq⟩
```

Hạng thức `⟨hp, hq⟩` là `And.intro hp hq` viết bằng ký hiệu ngoặc của Chương 2. Các đối số `p q hp hq` trở thành các biến của một `fun`, vì mệnh đề `∀ (p q : Prop), p → q → p ∧ q` là một kiểu hàm.

::: definition def:tac-proof-term (Hạng thức chứng minh) {lean="none: a term of Lean in a role, not a declaration"}
**Hạng thức chứng minh** của một định lý là hạng thức, không có biến meta nào, mà Lean lưu làm chứng minh của định lý. Kiểu của nó là phát biểu của định lý. Dù chứng minh được viết theo cách nào, hạng thức chứng minh là thứ mà Lean kiểm tra.
:::

::: definition def:tac-tactic-proof (Chứng minh bằng tactic) {lean="none: a form of Lean source, not a declaration"}
Một **chứng minh bằng tactic** của một mệnh đề $B$ là một danh sách các tactic sau `by`. Lean chạy nó trên trạng thái có một mục tiêu duy nhất $B$. Mỗi tactic thay đổi trạng thái và lấp một số lỗ của hạng thức chứng minh. Chứng minh hoàn tất khi trạng thái không còn mục tiêu nào, và khi đó hạng thức đã được lấp đầy là hạng thức chứng minh.
:::

Một chứng minh bằng tactic là một chương trình, và hạng thức chứng minh là đầu ra của nó. Bạn không cần thấy hạng thức để viết chứng minh, cũng như bạn không cần thấy mã máy của một chương trình. Nhưng hạng thức vẫn ở đó, và một số câu hỏi về một chứng minh là câu hỏi về hạng thức của nó: nó dài bao nhiêu, nó dùng những bổ đề nào, nó cần những tiên đề nào.

## Nhiều mục tiêu và dấu chấm tập trung

Khi một tactic tạo ra nhiều mục tiêu, tactic tiếp theo tác động lên mục tiêu đầu tiên trong số đó. Trong chứng minh `F4.and_intro'`, hai dòng `exact hp` và `exact hq` vẫn chạy được khi không có dấu chấm nào: dòng thứ nhất đóng `case left`, và sau đó `case right` là mục tiêu chính. Các dấu chấm làm cho cấu trúc hiện ra. Một dòng `· tac` *tập trung* vào mục tiêu chính: các tactic sau dấu chấm, ở mức thụt lề sâu hơn, chỉ thấy mục tiêu đó, và chúng phải đóng nó. Nếu chúng không đóng được, Lean báo lỗi tại dấu chấm.

Một chứng minh để lại một mục tiêu còn mở thì bị báo lỗi tại `by`. Ở đây `constructor` tạo ra hai mục tiêu, và chỉ một mục tiêu được đóng:

```text
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := by
  constructor
  exact hp
```

```text
error: unsolved goals
case right
p q : Prop
hp : p
hq : q
⊢ q
```

Lỗi liệt kê các mục tiêu còn lại, cùng tên của chúng. Với dấu chấm tập trung, mỗi phần của một chứng minh cho biết nó kết thúc ở đâu. Điều này giống như trong một chứng minh trên giấy chia trường hợp, nơi mỗi trường hợp kết thúc với kết luận riêng của nó. Mục 3.6 quay lại cách trình bày các chứng minh dài.

::: check chk:tac-state
1. Trong chứng minh `F4.and_intro'`, sau `constructor` có những biến meta nào, và kiểu của chúng là gì?
2. Một trạng thái có các mục tiêu `case left ⊢ p` và `case right ⊢ q`, và dòng tiếp theo là `exact hq`. Điều gì xảy ra?
3. Vì sao `p q : Prop` được liệt kê trong số các giả thiết của mục tiêu?
:::
