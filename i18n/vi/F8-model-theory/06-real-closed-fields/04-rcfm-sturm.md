---
title: "Định lý Sturm"
source: content/F8-model-theory/06-real-closed-fields/04-rcfm-sturm.md
source_hash: "a8e1b493"
translator: agent
reviewed_by: ""
---

Mục 6.1 đã đếm các nghiệm của $x^3 - 3x + 1$ bằng số lần đổi dấu. Mục này chứng minh rằng cách đếm ấy đúng trong mỗi trường đóng thực. Chứng minh dùng phép chia có dư, tính chất giá trị trung gian của @cor:rcfm-intermediate, và một phép tính tại một nghiệm.

## Dãy và phép đếm

Cho $K$ là một trường có đặc số $0$, và cho $p \in K[x]$ có bậc $\geq 1$. *Dãy Sturm* của $p$ là danh sách $p_0, p_1, \dots, p_k$ với
$$ p_0 = p , \qquad p_1 = p' , \qquad p_{i+1} = -(\text{đa thức dư khi chia } p_{i-1} \text{ cho } p_i) , $$
trong đó $p_k \neq 0$ là đa thức cuối cùng, khi đa thức dư tiếp theo bằng $0$. Các bậc giảm dần, nên danh sách là hữu hạn. Phép chia có dư chỉ dùng các phép toán của trường trên các hệ số. Vậy mọi $p_i$ đều có hệ số trong trường con của $K$ sinh bởi các hệ số của $p$.

Với $a$ trong một trường sắp thứ tự chứa $K$, gọi $V(a)$ là số lần đổi dấu trong danh sách $p_0(a), \dots, p_k(a)$, sau khi đã bỏ các đa thức có giá trị $0$.

::: theorem thm:rcfm-sturm (Định lý Sturm)
Cho $R$ là một trường đóng thực, cho $p \in R[x]$ có bậc $\geq 1$, và cho $a < b$ trong $R$ với $p(a) \neq 0$ và $p(b) \neq 0$. Khi đó số nghiệm phân biệt của $p$ trong khoảng $(a, b)$ là $V(a) - V(b)$.
:::

Đây là **định lý Sturm**. Định lý đếm mỗi nghiệm một lần, dù bội của nghiệm là bao nhiêu. Trước khi chứng minh, ta xem vai trò của đa thức cuối cùng.

::: example ex:rcfm-double-root (Một nghiệm kép)
Cho $p = x^3 - x^2 - x + 1 = (x - 1)^2 (x + 1)$. Dãy Sturm là
$$ p_0 = p , \qquad p_1 = 3x^2 - 2x - 1 , \qquad p_2 = \tfrac{8}{9} (x - 1) . $$
Tại $-2$, các giá trị là $-9, 15, -8/3$, nên $V(-2) = 2$. Tại $2$, các giá trị là $3, 7, 8/9$, nên $V(2) = 0$. Vậy $p$ có $2$ nghiệm phân biệt trong $(-2, 2)$, đó là $-1$ và $1$. Tại nghiệm kép $1$, cả ba đa thức của dãy đều bằng $0$. Đa thức cuối cùng $p_2$ là một ước chung lớn nhất của $p$ và $p'$, và nghiệm của $p_2$ là nghiệm bội của $p$.
:::

## Chứng minh

Đặt $g = p_k$. Từ $p_{i-1} = s_i p_i - p_{i+1}$ với các đa thức $s_i$, các ước chung của $p_{i-1}$ và $p_i$ chính là các ước chung của $p_i$ và $p_{i+1}$. Vậy $g$ là một ước chung lớn nhất của $p$ và $p'$, và $g$ chia hết mỗi $p_i$. Đặt $q_i = p_i / g$. Khi đó
$$ q_{i-1} = s_i q_i - q_{i+1} \quad (1 \leq i < k) , \qquad q_k = 1 . $$
Hai đa thức kề nhau $q_i$ và $q_{i+1}$ không có nghiệm chung. Thật vậy, theo phương trình trên, một nghiệm chung sẽ là nghiệm của $q_{i+2}$, rồi là nghiệm của mọi đa thức về sau, mà $q_k = 1$ thì không có nghiệm.

Vì $g$ chia hết $p$, ta có $g(a) \neq 0$ và $g(b) \neq 0$. Tại một điểm $c$ như vậy, danh sách $p_i(c) = g(c) q_i(c)$ là danh sách $q_i(c)$ nhân với cùng một phần tử $\neq 0$. Vậy $V(c) = W(c)$, trong đó $W(c)$ là số lần đổi dấu của danh sách $q_0(c), \dots, q_k(c)$ sau khi đã bỏ các số $0$. Ta chứng minh định lý cho $W$.

Các nghiệm của $q_0$ là các nghiệm của $p$, và chúng là các nghiệm đơn. Thật vậy, cho $r$ là một nghiệm của $p$ có bội $m \geq 1$, tức là $p = (x - r)^m u$ với $u(r) \neq 0$. Khi đó
$$ p' = (x - r)^{m-1} \bigl( m u + (x - r) u' \bigr) , $$
và $m u(r) \neq 0$ ở đặc số $0$. Vậy $(x - r)^{m-1}$ chia hết $g$ còn $(x - r)^m$ thì không, và $g = (x - r)^{m-1} w$ với $w(r) \neq 0$. Đặt $v = u / w$, đây là một đa thức vì $g$ chia hết $p$. Khi đó
$$ q_0 = (x - r) \, v , \qquad q_1 = \frac{m u + (x - r) u'}{w} , \qquad q_1(r) = m \, v(r) . \tag{*} $$
Vì $u(r) \neq 0$ và $w(r) \neq 0$, ta cũng có $v(r) \neq 0$, và $q_1(r)$ có dấu của $v(r)$, vì $m > 0$. Nói bằng lời, $(x - r) p' / p = (x - r) q_1 / q_0$ có giá trị $m > 0$ tại $r$.

Gọi $Z$ là tập hữu hạn gồm các nghiệm trong $[a, b]$ của mọi $q_i$, cùng với $a$ và $b$. Theo phần 3 của @cor:rcfm-intermediate, mỗi $q_i$ có dấu không đổi trên mỗi khoảng giữa hai điểm kề nhau của $Z$. Vậy $W$ là hằng trên các khoảng đó. Ta so sánh giá trị của $W$ tại một điểm $c \in Z$ với các giá trị của $W$ trên hai khoảng kề với $c$.

Giả sử $0 < i < k$ và $q_i(c) = 0$. Khi đó $q_{i-1}(c) \neq 0$ và $q_{i+1}(c) \neq 0$, và theo phương trình trên, $q_{i-1}(c) = -q_{i+1}(c)$. Trên các khoảng kề với $c$, các đa thức $q_{i-1}$ và $q_{i+1}$ giữ nguyên hai dấu trái nhau này. Vậy trên các khoảng ấy, ba đa thức cho đúng một lần đổi dấu, dù dấu của $q_i$ là gì. Tại $c$, số $0$ bị bỏ đi, và hai đa thức ở hai bên cũng cho một lần đổi dấu. Mọi cặp kề nhau khác đều $\neq 0$ tại $c$ và giữ nguyên dấu. Vậy các đa thức này không làm thay đổi $W$.

Còn phải xét $q_0$. Nếu $q_0(c) \neq 0$ thì $W$ có cùng giá trị tại $c$ và ở cả hai bên. Nếu $q_0(c) = 0$ thì $c$ là một nghiệm $r$ của $p$, và $c \neq a, b$. Theo $(*)$, dấu của $q_0(x)$ là dấu của $(x - r) \, q_1(x)$ trên cả hai khoảng kề với $c$, vì $v$ và $q_1$ giữ dấu của $v(r)$ trên các khoảng ấy. Vậy ở bên trái, $q_0, q_1$ cho một lần đổi dấu, còn ở bên phải thì không có lần nào. Do đó $W$ giảm đi đúng $1$ tại mỗi nghiệm của $p$, và là hằng ở những chỗ khác. Vậy $W(a) - W(b)$ là số nghiệm của $p$ trong $(a, b)$.

@fig:rcfm-sturm cho thấy $V$ đối với $x^3 - 3x + 1$.

::: figure fig:rcfm-sturm {fig=f8-rcfm-sturm width=0.86}
Số lần đổi dấu $V(x)$ trong dãy Sturm của $x^3 - 3x + 1$, với $x$ từ $-2.5$ đến $2.5$. Số này là $3$ ở bên trái, là $0$ ở bên phải, và giảm đi một tại mỗi nghiệm trong ba nghiệm, ở gần $-1.88$, $0.35$ và $1.53$. Một điểm đặc đánh dấu giá trị tại một nghiệm. Hình vẽ bỏ qua đồ thị của đa thức.
:::

## Cả đường thẳng và các trường con

Khi $\lvert x \rvert$ lớn, mỗi $p_i(x)$ có dấu của hạng tử cao nhất, theo @lem:rcfm-root-bound. Gọi $V(+\infty)$ là số lần đổi dấu trong danh sách các hệ số cao nhất của $p_0, \dots, p_k$. Với $V(-\infty)$, trước tiên ta nhân hệ số cao nhất của mỗi $p_i$ với $(-1)^{\deg p_i}$.

::: corollary cor:rcfm-sturm-line (Mọi nghiệm, và việc đếm nghiệm trên một trường con)
Cho $p \in R[x]$ có bậc $\geq 1$, trong đó $R$ là đóng thực.

1. Số nghiệm phân biệt của $p$ trong $R$ là $V(-\infty) - V(+\infty)$.
2. Cho $K \subseteq R$ là một trường con với thứ tự của $R$, và cho $p \in K[x]$. Cho $R'$ là một trường đóng thực khác chứa $K$ với cùng thứ tự trên $K$. Với $a < b$ trong $K$ sao cho $p(a) p(b) \neq 0$, số nghiệm của $p$ trong $(a, b)$ là như nhau trong $R$ và trong $R'$. Số tất cả các nghiệm cũng vậy.
:::

::: proof
1. Với mỗi $p_i$, chia cho hệ số cao nhất rồi lấy $M$ như trong @lem:rcfm-root-bound, và chọn số lớn nhất trong các số này. Với $x \geq M$, mọi $p_i(x)$ có dấu của hệ số cao nhất tương ứng, và với $x \leq -M$, chúng có các dấu dùng cho $V(-\infty)$. Vậy $V(M) = V(+\infty)$ và $V(-M) = V(-\infty)$, và mọi nghiệm của $p$ thuộc $(-M, M)$. Áp dụng @thm:rcfm-sturm.

2. Dãy Sturm của $p$ có các hệ số trong $K$, nên các số $p_i(a)$, $p_i(b)$ và các hệ số cao nhất cũng thuộc $K$. Dấu của các số này do thứ tự của $K$ quyết định. Vậy $V(a)$, $V(b)$, $V(\pm \infty)$ là như nhau trong $R$ và trong $R'$.
:::

Phần 2 nói rằng kết quả đếm không phụ thuộc vào trường đóng thực mà trong đó ta tìm nghiệm. Mục 6.5 dùng điều này để so sánh hai bao đóng thực. Với $x^3 - 3x + 1$, Mục 6.1 đã tìm được $V(-\infty) = 3$ và $V(+\infty) = 0$: có ba nghiệm trong mỗi trường đóng thực chứa $\mathbb{Q}$. Tập C1 có một phép đếm cùng loại cho các trị riêng của một ma trận ba đường chéo đối xứng (@thm:evc-sturm-count).

::: check chk:rcfm-sturm

1. Tìm dãy Sturm của $x^2 + bx + c$ và dùng phần 1 của @cor:rcfm-sturm-line để tính số nghiệm thực theo $b^2 - 4c$.
2. Cho $p = (x + 1)^2 (x - 1)$. Chỉ ra rằng $V(-1) = 0$ đối với dãy Sturm của $p$, và số $V(-2) - V(-1)$ không phải là số nghiệm trong $(-2, -1]$.
3. Đếm các nghiệm của $x^4 - 2$ trong $(0, 2)$ bằng dãy Sturm của đa thức này.
:::
