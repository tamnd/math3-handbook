---
title: "Một chiếc đồng hồ kỳ lạ"
source: content/F13-proof-theory/03-ordinal-notations/07-onot-pathological.md
source_hash: "d2dd83b9"
translator: agent
reviewed_by: ""
---

Chương 4 sẽ chỉ ra rằng nguyên lý giảm cho các mã chứng minh tính phi mâu thuẫn của $\mathsf{PA}$. Nghe như thể chính độ lớn của $\varepsilon_0$ làm nên việc này: một thứ tự tốt dài hơn là một nguyên lý mạnh hơn. Mục này chỉ ra rằng độ lớn không quyết định. Một chiếc đồng hồ đếm $0, 1, 2, \dots$ có kiểu vô hạn nhỏ nhất. Chúng tôi dựng một chiếc đồng hồ có kiểu này mà nguyên lý giảm cho nó cũng chứng minh tính phi mâu thuẫn của $\mathsf{PA}$.

## Cách dựng

Gọi $P(n)$ là công thức “không số nào từ $0$ đến $n$ là một chứng minh của một mâu thuẫn trong $\mathsf{PA}$”,
$$ P(n) \; = \; \forall q \le n \; \neg \mathrm{Prf}_{\mathsf{PA}} \bigl( q, \overline{\ulcorner \bot \urcorner} \bigr) . $$ {#eq:onot-good}
Một chương trình kiểm tra được $P(n)$, và $\mathrm{Con}_{\mathsf{PA}}$ tương đương với $\forall n \, P(n)$. Ta gọi $n$ là *tốt* nếu $P(n)$ đúng, và gọi $n$ là *xấu* nếu không. Nếu $n$ xấu thì mọi số lớn hơn đều xấu. Thứ tự mới $\sqsubset$ đếm lên chừng nào các số còn tốt, và nó đếm xuống khi các số xấu:
$$ n \sqsubset m \; \leftrightarrow \; \bigl( P(\max(n, m)) \wedge n < m \bigr) \vee \bigl( \neg P(\max(n, m)) \wedge m < n \bigr) . $$ {#eq:onot-strange}

@fig:onot-pathological cho thấy hai trường hợp. Nếu $\mathsf{PA}$ phi mâu thuẫn thì mọi số đều tốt, và $\sqsubset$ là thứ tự thông thường $<$. Nếu $\mathsf{PA}$ mâu thuẫn, gọi $k$ là số nhỏ nhất của một chứng minh của một mâu thuẫn. Khi đó $0, \dots, k - 1$ là các số tốt, còn $k, k + 1, \dots$ là các số xấu. Hai số tốt đứng theo thứ tự thông thường của chúng. Trong một cặp có một số xấu, số lớn hơn đứng trước. Vậy thứ tự này là
$$ \dots \sqsubset k + 2 \sqsubset k + 1 \sqsubset k \sqsubset 0 \sqsubset 1 \sqsubset \dots \sqsubset k - 1 . $$ {#eq:onot-strange-bad}

::: figure fig:onot-pathological {fig=f13-onot-pathological width=0.95}
Thứ tự kỳ lạ. Hàng thứ nhất cho thấy thứ tự này nếu $\mathsf{PA}$ phi mâu thuẫn: đó là thứ tự thông thường của các số. Hàng thứ hai cho thấy thứ tự này nếu một mâu thuẫn có chứng minh nhỏ nhất là $k$, ở đây $k = 4$ để vẽ hình. Các số tốt từ $0$ đến $3$ giữ thứ tự của chúng, còn các số xấu đứng trước chúng và giảm mãi mãi về bên trái.
:::

::: proposition prop:onot-pathological (Một thứ tự kỳ lạ có kiểu $\omega$) {lean="none: Mathlib không có phép số học hóa các chứng minh"}
Cho $\sqsubset$ là quan hệ trong @eq:onot-strange.

1. Quan hệ $\sqsubset$ là đệ quy nguyên thủy, và $\mathsf{PRA}$ chứng minh rằng nó là một thứ tự tuyến tính trên tất cả các số.
2. Nếu $\mathsf{PA}$ phi mâu thuẫn thì $n \sqsubset m$ tương đương với $n < m$ với mọi $n$ và $m$. Vậy $\sqsubset$ là một thứ tự tốt có kiểu $\omega$.
3. Đặt $f(x, i) = x + i$. Khi đó $\mathsf{PRA}$ chứng minh
$$ \forall x \, \exists i \; \neg \bigl( f(x, i + 1) \sqsubset f(x, i) \bigr) \rightarrow \mathrm{Con}_{\mathsf{PA}} . $$ {#eq:onot-strange-descent}
4. Lý thuyết $\mathsf{PRA}$ chứng minh rằng $P$ lũy tiến đối với $\sqsubset$. Vậy trên nền $\mathsf{PRA}$, quy nạp siêu hạn dọc theo $\sqsubset$ cho $P$ kéo theo $\mathrm{Con}_{\mathsf{PA}}$.

Nếu $\mathsf{PA}$ phi mâu thuẫn thì $\mathsf{PA}$ không chứng minh vế trái của @eq:onot-strange-descent, và cũng không chứng minh quy nạp siêu hạn dọc theo $\sqsubset$ cho $P$.
:::

::: proof

1. Hàm $\mathrm{Prf}_{\mathsf{PA}}$ là đệ quy nguyên thủy, và $P$ có thêm một lượng từ bị chặn. Vậy $P$ và $\sqsubset$ là đệ quy nguyên thủy. Bây giờ ta làm việc trong $\mathsf{PRA}$. Nếu $P(n)$ và $m \le n$ thì $P(m)$, nên mỗi số xấu lớn hơn mỗi số tốt. Ta khẳng định rằng $n \sqsubset m$ xảy ra đúng trong ba trường hợp sau: cả hai số đều tốt và $n < m$; số $n$ xấu và $m$ tốt; cả hai số đều xấu và $m < n$. Nếu cả hai đều tốt thì $\max(n, m)$ cũng tốt. Nếu có ít nhất một số xấu thì số lớn nhất xấu, và $n \sqsubset m$ có nghĩa là $m < n$. Nếu có đúng một số xấu thì đó là số lớn hơn, nên $m < n$ có nghĩa là $n$ là số xấu. Điều này chứng minh khẳng định. Trong mỗi trường hợp, đúng một trong ba khả năng $n \sqsubset m$, $n = m$ và $m \sqsubset n$ xảy ra. Giả sử $n \sqsubset m$ và $m \sqsubset l$. Nếu $n$ tốt thì $m$ tốt, khi đó $l$ tốt, và $n < m < l$. Nếu $n$ xấu và $l$ tốt thì $n \sqsubset l$. Nếu $n$ và $l$ xấu thì $m$ xấu, và $l < m < n$. Vậy $\sqsubset$ có tính bắc cầu.
2. Khi đó $P(n)$ đúng với mỗi $n$, và @eq:onot-strange rút gọn thành $n < m$.
3. Ta làm việc trong $\mathsf{PRA}$ và giả sử $\mathrm{Con}_{\mathsf{PA}}$ sai. Khi đó có một chứng minh $q$ của một mâu thuẫn. Mọi số $q + i$ đều xấu. Vậy $q + i + 1 \sqsubset q + i$ với mỗi $i$, và vế trái sai với $x = q$.
4. Ta làm việc trong $\mathsf{PRA}$. Giả sử $P(y)$ đúng với mọi $y \sqsubset x$. Nếu $x$ xấu thì $x + 1$ xấu và $x + 1 \sqsubset x$. Điều này mâu thuẫn với $P(x + 1)$. Vậy $P(x)$ đúng. Như thế nghĩa là $P$ lũy tiến. Khi đó quy nạp siêu hạn cho $P$ cho ta $P(x)$ với mọi $x$, và đây là $\mathrm{Con}_{\mathsf{PA}}$.

Với khẳng định cuối, giả sử $\mathsf{PA}$ chứng minh một trong hai câu ấy. Lý thuyết $\mathsf{PA}$ chứa $\mathsf{PRA}$, nên nó chứng minh $\mathrm{Con}_{\mathsf{PA}}$ theo phần 3 hoặc phần 4. Khi đó, theo @thm:hilp-second, nó mâu thuẫn.
:::

Dãy $q, q + 1, q + 2, \dots$ trong phần 3 là dãy của một chiếc máy biết đếm. Dãy này tăng theo thứ tự thông thường. Nếu có một mâu thuẫn thì dãy này giảm mãi mãi theo thứ tự kỳ lạ. Vậy mệnh đề “chiếc đồng hồ này không chạy lùi mãi mãi” che giấu một mệnh đề về các chứng minh.

## Điều gì làm cho các mã là tự nhiên?

Thứ tự kỳ lạ có kiểu $\omega$, và $\mathsf{PA}$ không chứng minh rằng nó là một thứ tự tốt, ngay cả đối với một dãy duy nhất. Vì vậy ta không thể nói “một lý thuyết chứng minh rằng $\omega$ là một thứ tự tốt” mà không nói thứ tự ấy được cho như thế nào. Một câu như “tính phi mâu thuẫn của $\mathsf{PA}$ cần một phép quy nạp có độ dài $\varepsilon_0$” chỉ đúng cho một thứ tự được cho theo một cách hợp lý.

Thế nào là hợp lý? Định nghĩa của $\sqsubset$ nói về các chứng minh trong $\mathsf{PA}$. Định nghĩa của các mã không nói về lý thuyết nào cả. Các mã còn có thêm những tính chất tốt:

- Phép so sánh, các tổng, lũy thừa và các dãy cơ bản là đệ quy nguyên thủy, và $\mathsf{PRA}$ chứng minh các luật của chúng (@prop:onot-arithmetization).
- Mỗi mã được dựng từ các mã nhỏ hơn bằng những phép toán có ý nghĩa đối với các số thứ tự, và giá trị của một mã đi theo cách dựng mã đó.
- Ta có thể thêm các ký hiệu cho những số thứ tự lớn hơn, như Chương 11 làm, và phép so sánh các mã cũ giữ nguyên.

Đây là một sự mô tả, không phải là một định nghĩa. Năm 1968, Kreisel bàn về câu hỏi những thứ tự tốt nào trên các số là tự nhiên [@kreisel1968]. Một bài tổng quan của Rathjen xem xét câu hỏi này với các ví dụ giống ví dụ trên [@rathjen1999]. Chưa có định nghĩa nào được mọi người đồng ý. Vì vậy không định lý nào của cuốn sách này nói “với mỗi thứ tự tự nhiên có kiểu $\varepsilon_0$”. Các định lý nói về các mã của @def:onot-code.

::: pitfall pit:onot-type (Kiểu không phải là nguyên lý)
Khẳng định “$T$ chứng minh quy nạp siêu hạn đến $\alpha$” là một mệnh đề về một mã $\alpha$ trong một hệ mã cố định. Nó không phải là một mệnh đề về một số thứ tự. Hai thứ tự có cùng kiểu có thể thật sự đẳng cấu trong khi $T$ không chứng minh điều đó. Với thứ tự kỳ lạ và thứ tự thông thường, một chứng minh trong $\mathsf{PA}$ cho sự đẳng cấu này sẽ cho ta một chứng minh của $\mathrm{Con}_{\mathsf{PA}}$.
:::

::: check chk:onot-pathological

1. Giả sử $4$ là chứng minh nhỏ nhất của một mâu thuẫn. Hãy sắp các số $0, 1, \dots, 7$ theo $\sqsubset$.
2. Vì sao $\mathsf{PRA}$ chứng minh được rằng $\sqsubset$ là một thứ tự tuyến tính, mặc dù nó không biết trường hợp nào trong hai trường hợp xảy ra?
3. Thay $\mathsf{PA}$ trong cách dựng này bằng lý thuyết tập hợp $\mathsf{ZFC}$. Nguyên lý giảm cho thứ tự mới kéo theo điều gì, và kiểu của thứ tự ấy là gì?
:::
