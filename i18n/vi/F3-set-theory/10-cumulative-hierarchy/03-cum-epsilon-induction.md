---
title: Quy nạp theo ∈ và đệ quy theo ∈
source: content/F3-set-theory/10-cumulative-hierarchy/03-cum-epsilon-induction.md
source_hash: "4ab0dc9a"
translator: agent
reviewed_by: ""
---

Quy nạp trên $\omega$ chứng minh một phát biểu cho mỗi số tự nhiên từ trường hợp của các số nhỏ hơn. Tiên đề chính quy cho cùng nguyên lý đó với mọi tập, với $\in$ thay cho $<$.

::: theorem thm:cum-epsilon-induction (Quy nạp theo ∈)
Cho $\varphi(x)$ là một công thức, có thể có tham số. Giả sử rằng với mỗi tập $x$, nếu $\varphi(y)$ đúng với mỗi $y \in x$ thì $\varphi(x)$ đúng. Khi đó $\varphi(x)$ đúng với mỗi tập $x$.
:::

::: proof
Giả sử $\varphi(x)$ sai với một $x$ nào đó. Trong các tập mà $\varphi$ sai, chọn một tập có hạng nhỏ nhất, theo @thm:cum-foundation-hierarchy và thứ tự tốt của các số thứ tự; gọi nó là $x$. Mỗi $y \in x$ có hạng nhỏ hơn theo @prop:cum-rank-properties, nên $\varphi(y)$ đúng. Theo giả thiết, $\varphi(x)$ đúng, và đó là một mâu thuẫn.
:::

::: lean thm:cum-epsilon-induction
:::

Nguyên lý này là **quy nạp theo ∈**. Bạn cũng có thể chứng minh nó bằng bao đóng bắc cầu thay cho hạng: áp dụng tiên đề chính quy cho tập các phần tử của $\operatorname{TC}(\{x\})$ mà $\varphi$ sai. Đây là một ứng dụng đầu tiên.

::: example ex:cum-no-cycles (Không có chu trình thuộc)
Không có tập $x$ nào có $x \in x$. Đặt $\varphi(x)$ nói rằng $x \notin x$. Giả sử $\varphi(y)$ đúng với mỗi $y \in x$. Nếu $x \in x$ thì $y = x$ là một phần tử của $x$ với $y \in y$, mâu thuẫn với $\varphi(y)$. Vậy $\varphi(x)$ đúng, và $\varphi$ đúng với mọi tập theo @thm:cum-epsilon-induction. Cùng lập luận đó với $\varphi(x)$ nói rằng “không có $y$ nào với $x \in y \in x$” loại trừ các chu trình độ dài 2. @thm:zfc-no-self-member đã chứng minh sự kiện đầu tiên trực tiếp từ tiên đề chính quy.
:::

Đệ quy đi theo quy nạp, như trong Chương 4. Quan hệ $\in$ trên lớp $V$ là bị chặn dưới tốt (@prop:tfr-epsilon-well-founded), và các phần tử của một tập tạo thành một tập. Vậy @thm:tfr-recursion-wf áp dụng được cho nó.

*Đệ quy theo ∈.* Cho $G$ là một hàm lớp trên $V$. Khi đó có đúng một hàm lớp $F$ trên $V$ với
$$
F(x) = G(F \restriction x) \quad \text{với mỗi tập } x ,
$$ {#eq:cum-epsilon-recursion}
trong đó $F \restriction x = \{(y, F(y)) : y \in x\}$. Cả sự tồn tại lẫn tính duy nhất đều suy ra từ @thm:tfr-recursion-wf cho quan hệ $\in$, và tính duy nhất cũng suy ra từ quy nạp theo $\in$.

Hạng là một phép đệ quy như thế. Theo @prop:cum-rank-properties, phần 3, hạng thỏa @eq:cum-epsilon-recursion với $G(f) = \sup\{f(y) + 1 : y \in \operatorname{dom} f\}$. Các sách khác lấy điều này làm định nghĩa của hạng, và khi đó @prop:cum-rank-properties, phần 1 trở thành một định lý. Bao đóng bắc cầu cũng là một phép đệ quy:
$$
\operatorname{TC}(x) = x \cup \bigcup \{\operatorname{TC}(y) : y \in x\} .
$$ {#eq:cum-tc-recursion}
Cả hai vế là các tập bắc cầu chứa $x$, và mỗi vế được chứa trong mỗi tập bắc cầu chứa $x$. Vậy chúng bằng nhau, và các phép kiểm thử của Mục 10.2 kiểm tra @eq:cum-tc-recursion trên các mã nhỏ hơn $16384$. Phép co Mostowski của @thm:tfr-mostowski, $\pi(x) = \{\pi(y) : y \mathrel{R} x\}$, là một phép đệ quy cùng loại trên một quan hệ bị chặn dưới tốt $R$.

::: check chk:cum-epsilon-induction
1. Đặt $\varphi(x)$ nói rằng $x$ nằm trong một tầng $V_\alpha$ nào đó. Chứng minh rằng $\varphi$ thỏa giả thiết của @thm:cum-epsilon-induction mà không dùng tiên đề chính quy. Bước đó dùng tiên đề nào?
2. Định nghĩa, bằng đệ quy theo $\in$, một hàm $F$ với $F(x) = 0$ khi $x = \emptyset$ và $F(x) = \sup\{F(y) : y \in x\} + 1$ trong các trường hợp còn lại. $F$ có phải là hạng không?
:::
