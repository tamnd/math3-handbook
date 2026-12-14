---
title: Chữ trong câu hỏi
source: content/S11-expressions-and-equations/12-how-many-solutions/04-letters-in-the-question.md
source_hash: "3fb9bce7"
translator: agent
reviewed_by: ""
---

Một lớp nhận bài tập “giải $ax = 6$”. Một bạn lấy $a = 2$ và tìm được $x = 3$. Một bạn khác lấy $a = 3$ và tìm được $x = 2$. Bạn thứ ba lấy $a = 0$ và thấy phương trình vô nghiệm. Ở đây chữ $a$ không phải là ẩn. Nó thay cho một số được cố định trước khi ta giải, và mỗi giá trị của $a$ cho một phương trình khác. @fig:how-param-lines vẽ vài phương trình như vậy trên cùng một đồ thị. Nghiệm là hoành độ $x$ của điểm mà đường thẳng $y = ax$ cắt đường thẳng $y = 6$.

::: figure fig:how-param-lines {fig=s11-how-param-lines width=0.6}
Các đường thẳng $y = ax$ với $a = -2$, $1$, $2$ và $3$ cắt đường thẳng $y = 6$ tại $x = \frac{6}{a}$. Với $a = 0$, đường thẳng $y = 0x$ là trục $x$, không bao giờ cắt $y = 6$.
:::

## Một chữ được cố định

::: definition def:how-parameter (Tham số) {lean="none: a word for a use of letters, not a statement"}
**Tham số** là một chữ trong phương trình thay cho một số cố định, mà ta không giải để tìm nó. Mỗi giá trị của tham số cho một phương trình. [[unknown|Ẩn]] là chữ mà ta giải để tìm.
:::

Trong $ax = 6$, chữ $a$ là tham số và $x$ là ẩn. Giải một phương trình có tham số là cho biết tập nghiệm với mọi giá trị của tham số. Định lý của @sec:the-form-ax-equals-b cho bạn biết cần nhìn vào đâu: vào những giá trị làm hệ số của $x$ bằng $0$.

::: example ex:how-ax-six (Phương trình ax = 6)
Bước 1: tìm các giá trị đặc biệt. Hệ số của $x$ là $a$. Nó chỉ bằng $0$ khi $a = 0$.

Bước 2: trường hợp $a \ne 0$. Theo phần (a) của định lý, nghiệm duy nhất là $x = \frac{6}{a}$.

Bước 3: trường hợp $a = 0$. Phương trình là $0x = 6$. Theo phần (b), phương trình vô nghiệm.
:::

@fig:how-param-table liệt kê các nghiệm với một vài giá trị của tham số. Hình cũng liệt kê một phương trình thứ hai, $(k - 2)x = k - 2$, với tham số $k$.

::: figure fig:how-param-table {fig=s11-how-param-table width=0.75}
Trên: nghiệm của $ax = 6$ với $a = -3$ đến $3$. Cột đóng khung $a = 0$ không có nghiệm. Dưới: nghiệm của $(k - 2)x = k - 2$ với $k = 0$ đến $4$. Ở cột đóng khung $k = 2$, mọi số đều là nghiệm.
:::

::: example ex:how-k-minus-two (Phương trình (k - 2)x = k - 2)
Bước 1: tìm các giá trị đặc biệt. Hệ số của $x$ là $k - 2$. Nó chỉ bằng $0$ khi $k = 2$.

Bước 2: trường hợp $k \ne 2$. Khi đó $k - 2 \ne 0$, nên bạn được chia cho nó. Nghiệm duy nhất là $x = \frac{k - 2}{k - 2} = 1$.

Bước 3: trường hợp $k = 2$. Phương trình là $0x = 0$, một hằng đẳng thức. Mọi số đều là nghiệm.
:::

Vậy với phương trình này, đáp số có hai trường hợp: một nghiệm $x = 1$ với mọi $k \ne 2$, và mọi số đều là nghiệm khi $k = 2$.

## Cách giải một phương trình có tham số

::: example ex:how-m-plan (Tham số ở cả hai vế)
Giải $mx + 4 = 2x + m$ với ẩn $x$, theo mọi giá trị của tham số $m$.

$$
\begin{aligned} mx + 4 &= 2x + m && \text{phương trình} \\ mx - 2x + 4 &= m && \text{Bước 1: bớt } 2x \text{ ở cả hai vế} \\ (m - 2)x &= m - 4 && \text{Bước 2: bớt } 4 \text{ ở cả hai vế, đặt nhân tử chung } x \end{aligned}
$$

Bước 3: trường hợp $m \ne 2$. Nghiệm duy nhất là $x = \frac{m - 4}{m - 2}$. Ví dụ, $m = 6$ cho $x = \frac{2}{4} = \frac{1}{2}$. Thử lại: $6 \cdot \frac{1}{2} + 4 = 7$ và $2 \cdot \frac{1}{2} + 6 = 7$.

Bước 4: trường hợp $m = 2$. Phương trình là $0x = -2$, nên vô nghiệm.
:::

Cách giải gồm bốn bước. Đưa phương trình về dạng $ax = b$, trong đó $a$ và $b$ là những biểu thức của tham số. Tìm các giá trị của tham số làm $a$ bằng $0$. Với các giá trị khác, chia cho $a$. Với mỗi giá trị đặc biệt, hãy xem $b$ và dùng phần (b) hoặc phần (c) của định lý.

::: example ex:how-not-parameter (Không phải ví dụ: cùng một chữ nhưng là ẩn)
Hãy đặt một câu hỏi mới về $ax = 6$: với $a$ nào thì $x = 2$ là một nghiệm? Lúc này $x$ được cố định bằng $2$, và bạn giải $2a = 6$ để tìm $a$. Đáp số là $a = 3$. Trong câu hỏi này, $a$ là ẩn chứ không phải tham số. Một chữ là tham số hay là ẩn là do câu hỏi, không phải do tên của nó.
:::

::: pitfall pit:how-divide-by-parameter (Đừng chia cho một tham số có thể bằng 0)
Từ $(k - 2)x = k - 2$, một bạn chia cho $k - 2$ và viết “$x = 1$” với mọi $k$. Cách làm này bỏ sót trường hợp $k = 2$, khi phép chia là chia cho $0$ và mọi số đều là nghiệm. Trước khi chia cho một biểu thức của tham số, hãy tìm các giá trị làm nó bằng $0$.
:::

::: pitfall pit:how-every-case (Trả lời cho mọi giá trị)
Đáp số “$x = \frac{6}{a}$” chưa đầy đủ cho $ax = 6$, vì nó không nói gì về $a = 0$. Hãy viết đáp số thành một danh sách các trường hợp bao gồm mọi giá trị của tham số, như trong @ex:how-ax-six.
:::

::: check chk:how-parameter
1. Giải $px = 10$ theo mọi giá trị của tham số $p$.
2. Với giá trị nào của $t$ thì $(t + 1)x = 3$ vô nghiệm?
3. Giải $(c - 5)x = 2c - 10$ theo mọi giá trị của $c$.
4. Trong $bx = 12$, với $b$ nào thì $x = 4$ là nghiệm?
:::
