---
title: "Bài toán"
source: content/F5-computability/13-hilberts-tenth-problem/01-mrdp-problem.md
source_hash: "7b5795e1"
translator: agent
reviewed_by: ""
---

Mục này phát biểu bài toán của Hilbert, cố định miền chạy của các ẩn là $\mathbb{N}$, và định nghĩa các tập mà phương trình đa thức mô tả.

## Câu hỏi của Hilbert

Bài toán thứ mười trong số các bài toán mà Hilbert nêu ra ở Paris năm 1900 liên quan đến một phương trình Diophantus với số ẩn tùy ý và hệ số nguyên [@hilbert1902b]. Hilbert đòi hỏi “một quy trình theo đó có thể xác định bằng một số hữu hạn phép toán xem phương trình có giải được trong các số nguyên hữu tỉ hay không”. Nói theo cách của ta, ông muốn một thuật toán nhận vào một đa thức $p(x_1, \dots, x_k)$ với hệ số nguyên và quyết định xem $p = 0$ có nghiệm trong $\mathbb{Z}^k$ hay không. Hilbert chờ đợi một câu trả lời khẳng định, còn một câu trả lời phủ định thì cần đến khái niệm thuật toán của các Chương 1 đến 6.

Trong chương này, mọi đa thức đều có hệ số nguyên, và các ẩn chạy trên $\mathbb{N}$ trừ khi ta nói khác. Hai phiên bản của bài toán là tương đương. Phương trình $p = 0$ có nghiệm trong $\mathbb{Z}$ đúng khi tích của $2^k$ đa thức $p(\pm x_1, \dots, \pm x_k)$ có một không điểm trong $\mathbb{N}$. Ngược lại, $p = 0$ có nghiệm trong $\mathbb{N}$ đúng khi $p(y_1^2 + z_1^2 + u_1^2 + v_1^2, \dots) = 0$ có nghiệm trong $\mathbb{Z}$, vì các tổng của bốn bình phương chính là các số tự nhiên (@thm:sqs-four-squares). Vậy một phương pháp cho phiên bản này cho ta một phương pháp cho phiên bản kia.

## Các tập Diophantus

::: definition def:mrdp-diophantine (Tập Diophantus)
Một tập $S \subseteq \mathbb{N}^n$ là một **tập Diophantus** nếu có một đa thức $p(a_1, \dots, a_n, x_1, \dots, x_k)$ với hệ số nguyên sao cho với mọi $a \in \mathbb{N}^n$
$$ a \in S \iff p(a, x) = 0 \text{ for some } x \in \mathbb{N}^k . $$
Với $n \ge 2$ ta cũng nói quan hệ Diophantus. Các $a_i$ là các tham số và các $x_j$ là các ẩn.
:::

::: lean def:mrdp-diophantine
:::

Bốn ví dụ, với các ẩn trong $\mathbb{N}$:

1. $a$ là hợp số khi và chỉ khi $a = (x_1 + 2)(x_2 + 2)$ với $x_1, x_2$ nào đó.
2. $a \le b$ khi và chỉ khi $a + x_1 = b$, và $a < b$ khi và chỉ khi $a + x_1 + 1 = b$, với $x_1$ nào đó.
3. $a \mid b$ khi và chỉ khi $b = a x_1$ với $x_1$ nào đó.
4. $a$ không là số chính phương khi và chỉ khi $x_1^2 < a < (x_1 + 1)^2$ với $x_1$ nào đó, tức là $a = x_1^2 + x_2 + 1$ và $(x_1 + 1)^2 = a + x_3 + 1$ với $x_1, x_2, x_3$ nào đó.

Ví dụ cuối dùng hai phương trình. Trên $\mathbb{N}$, cũng như trên $\mathbb{Z}$, $p = 0$ và $q = 0$ cùng đúng đúng khi $p^2 + q^2 = 0$. @fig:mrdp-examples minh họa ví dụ đầu tiên.

::: figure fig:mrdp-examples {fig=f5-mrdp-examples width=1.0}
Các hợp số là các giá trị của $(x_1 + 2)(x_2 + 2)$. Bên trái: giá trị tại mỗi điểm $(x_1, x_2)$ với $x_1, x_2 \le 6$. Bên phải: các số đến $40$, với các giá trị tại các điểm có $x_1, x_2 \le 18$ được đánh dấu. Chúng chính là các hợp số, vì một hợp số không quá $40$ có một cặp thừa số mà cả hai thừa số đều từ $2$ đến $20$.
:::

::: proposition prop:mrdp-closure (Tính chất đóng)
1. Nếu $R, S \subseteq \mathbb{N}^n$ là Diophantus thì $R \cap S$ và $R \cup S$ cũng vậy.
2. Nếu $R \subseteq \mathbb{N}^{n + 1}$ là Diophantus thì phép chiếu của nó $\{ a : (a, y) \in R \text{ for some } y \}$ cũng vậy.
3. Nếu $R \subseteq \mathbb{N}^m$ là Diophantus và $q_1, \dots, q_m$ là các đa thức theo $a_1, \dots, a_n$ với hệ số tự nhiên thì $\{ a : (q_1(a), \dots, q_m(a)) \in R \}$ là Diophantus.
:::

::: proof
Cho $R$ được định nghĩa bởi $p(a, x) = 0$ và $S$ bởi $q(a, z) = 0$, với các ẩn rời nhau. Khi đó $p^2 + q^2 = 0$ định nghĩa $R \cap S$, vì một tổng các bình phương bằng $0$ chỉ khi mỗi bình phương đều như vậy, và $pq = 0$ định nghĩa $R \cup S$. Với phần 2, hãy biến $y$ thành một ẩn. Với phần 3, đặt $q_i(a)$ vào chỗ tham số thứ $i$ của $p$.
:::

::: lean prop:mrdp-closure
:::

Vậy một danh sách các phương trình và điều kiện như $a < b$ và $a \mid b$, nối với nhau bằng “và” và “hoặc”, với “tồn tại” đứng trước, định nghĩa một quan hệ Diophantus.

## Một phương trình bậc bốn

Bậc có thể được làm cho không quá $4$. Viết $p = p^+ - p^-$, với $p^+$ và $p^-$ có hệ số tự nhiên. Tính $p^+$ và $p^-$ từng bước bằng $+$ và $\cdot$, và cho mỗi giá trị trung gian một ẩn mới $u$, với một phương trình $u = v + w$, $u = v w$ hoặc $u = c$ có bậc không quá $2$. Thêm phương trình nói rằng hai ẩn cuối cùng bằng nhau. Các phương trình này cùng đúng đúng khi các ẩn mới nhận các giá trị dự định của chúng và $p = 0$. Tổng các bình phương của chúng có bậc không quá $4$.

::: check chk:mrdp-problem
1. Hãy viết tập các số chẵn và tập các số $a \equiv 1 \pmod 3$ dưới dạng tập Diophantus.
2. Hãy chứng tỏ rằng $\{ (a, b) : a \ne b \}$ là Diophantus.
3. Vì sao ví dụ đầu tiên dùng $x_1 + 2$ chứ không dùng $x_1$?
:::
