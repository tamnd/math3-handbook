---
title: "Phân số hội tụ qua các ma trận"
source: content/N16-ergodic-theory/06-continued-fraction-digits/02-gkm-convergents.md
source_hash: "cde80b37"
translator: agent
reviewed_by: ""
---

Các số có $n$ chữ số đầu tiên cho trước tạo thành một khoảng. Mục này tìm các đầu mút của nó, độ dài của nó và tác động của $G^n$ trên nó. Các tích ma trận cho những chứng minh ngắn.

Theo @eq:gkm-map, điểm $x$ có chữ số đầu tiên $a$ và có $Gx = t$ là $\frac{1}{a + t}$. Viết một ánh xạ như vậy của $t$ thành một ma trận có các hàng $(0, 1)$ và $(1, a)$. Ở đây một ma trận có các hàng $(\alpha, \beta)$ và $(\gamma, \delta)$ ứng với $t \mapsto \frac{\alpha t + \beta}{\gamma t + \delta}$. Các tích ma trận ứng với các phép hợp thành. Với các chữ số $a_1, \dots, a_n$ đặt
$$ \begin{pmatrix} 0 & 1 \\ 1 & a_1 \end{pmatrix} \begin{pmatrix} 0 & 1 \\ 1 & a_2 \end{pmatrix} \cdots \begin{pmatrix} 0 & 1 \\ 1 & a_n \end{pmatrix} = \begin{pmatrix} p_{n-1} & p_n \\ q_{n-1} & q_n \end{pmatrix} . $$ {#eq:gkm-matrix}
Với $n = 0$ đây là ma trận đơn vị: $p_{-1} = 1$, $q_{-1} = 0$, $p_0 = 0$ và $q_0 = 1$. Thêm một nhân tử ở bên phải cho ta
$$ p_n = a_n p_{n-1} + p_{n-2} , \qquad q_n = a_n q_{n-1} + q_{n-2} . $$ {#eq:gkm-recurrence}
Tích này ứng với $n$ ánh xạ lần lượt nối tiếp nhau, và $t = 0$ cho $\frac{p_n}{q_n} = [0; a_1, \dots, a_n]$. Đây là phân số hội tụ thứ $n$ của $x$.

::: proposition prop:gkm-convergents (Phân số hội tụ)
Cho $x \in X$ và $n \ge 0$.

1. Ta có $p_{n-1} q_n - p_n q_{n-1} = (-1)^n$, nên $\frac{p_n}{q_n}$ tối giản.
2. Ta có $x = \dfrac{p_n + p_{n-1} \, G^n x}{q_n + q_{n-1} \, G^n x}$.
3. Với $n \ge 1$ ta có $q_n \ge F_{n+1}$, $p_n \ge F_n$ và $p_n(x) = q_{n-1}(Gx)$.
4. Dấu của $x - \frac{p_n}{q_n}$ là $(-1)^n$, và
$$ \frac{1}{(a_{n+1} + 2) \, q_n^2} \le \frac{1}{q_n (q_n + q_{n+1})} < \Big\lvert x - \frac{p_n}{q_n} \Big\rvert < \frac{1}{q_n q_{n+1}} \le \frac{1}{a_{n+1} q_n^2} . $$ {#eq:gkm-error}
:::

::: proof
1. Mỗi nhân tử trong @eq:gkm-matrix có định thức $-1$, và định thức của một tích là tích của các định thức. Mỗi ước chung của $p_n$ và $q_n$ đều là ước của $(-1)^n$.
2. Áp dụng $n$ ánh xạ này cho $t = G^n x$. Đây là @eq:gkm-expansion.
3. Ta có $q_1 = a_1 \ge 1 = F_2$ và $q_0 = F_1$, còn $p_1 = 1 = F_1$ và $p_2 = a_2 \ge F_2$. Vậy @eq:gkm-recurrence cho hai cận này bằng quy nạp. Trong @eq:gkm-matrix các nhân tử sau nhân tử đầu tiên cho ma trận của $Gx$ với $n - 1$ chữ số. Nhân tử đầu tiên chép hàng thứ hai của ma trận ấy vào hàng thứ nhất. Vậy $p_n(x) = q_{n-1}(Gx)$.
4. Đặt $t = G^n x$ và $t' = G^{n+1}x$. Khi đó $\frac1t = a_{n+1} + t'$ với $0 < t' < 1$. Theo phần 2 và phần 1 ta có
$$ x - \frac{p_n}{q_n} = \frac{(p_{n-1} q_n - p_n q_{n-1}) \, t}{q_n (q_n + q_{n-1} t)} = \frac{(-1)^n}{q_n \big( \frac{q_n}{t} + q_{n-1} \big)} = \frac{(-1)^n}{q_n (q_{n+1} + q_n t')} . $$
Điều này cho dấu và hai cận bên trong. Các cận bên ngoài suy ra từ $a_{n+1} q_n \le q_{n+1} \le (a_{n+1} + 1) q_n$.
:::

Chứng minh của phần 1 và của hai cận trong phần 3 chỉ dùng các chữ số. Vậy các điều này đúng với mỗi từ $a_1, \dots, a_n$ gồm các số nguyên dương.

## Khoảng của các chữ số đầu tiên

::: definition def:gkm-cylinder (Khoảng hạng n)
Cho $w = (a_1, \dots, a_n)$ là một từ gồm các số nguyên dương. Khoảng $I(w)$ của nó, một *khoảng hạng* $n$, là tập các $x \in (0, 1)$ có $n$ chữ số đầu tiên tồn tại và bằng $a_1, \dots, a_n$. Với $x \in X$ ta viết $I_n(x)$ cho khoảng hạng $n$ chứa $x$. Theo quy ước, khoảng hạng $0$ duy nhất là $[0, 1)$.
:::

Đặt $\psi_w(t) = \dfrac{p_n + p_{n-1} t}{q_n + q_{n-1} t}$ với $0 \le t \le 1$. Đây là nhánh ngược của $G^n$ ứng với từ $w$.

::: proposition prop:gkm-cylinder (Khoảng của n chữ số)
Cho $w = (a_1, \dots, a_n)$ với $n \ge 1$.

1. Ánh xạ $\psi_w$ là một song ánh từ $(0, 1)$ lên phần trong của $I(w)$, và $G^n(\psi_w(t)) = t$. Nó tăng với $n$ chẵn và giảm với $n$ lẻ, với
$$ \psi_w'(t) = \frac{(-1)^n}{(q_n + q_{n-1} t)^2} . $$ {#eq:gkm-derivative}
2. Các đầu mút của $I(w)$ là $\frac{p_n}{q_n}$ và $\frac{p_n + p_{n-1}}{q_n + q_{n-1}}$. Đầu mút thứ nhất là đầu mút trái khi và chỉ khi $n$ chẵn. Nó thuộc $I(w)$ khi và chỉ khi $a_n \ge 2$. Đầu mút thứ hai không bao giờ thuộc $I(w)$.
3. Độ dài là
$$ m(I(w)) = \frac{1}{q_n (q_n + q_{n-1})} , \qquad \text{nên} \qquad \frac{1}{2 q_n^2} \le m(I(w)) \le \frac{1}{q_n^2} . $$ {#eq:gkm-length}
:::

::: proof
Cho $0 < t < 1$. Điểm $\frac{1}{a_n + t}$ nằm trong $(0, 1)$, chữ số đầu tiên của nó là $a_n$, và $G$ đưa nó tới $t$. Lặp lại điều này với $a_{n-1}, \dots, a_1$. Vậy $\psi_w(t)$ nằm trong $I(w)$ và $G^n(\psi_w(t)) = t$. Theo cùng cách đó $\psi_w(0) \in I(w)$ nếu $a_n \ge 2$. Ngược lại, cho $x \in I(w)$ và $t = G^n x \in [0, 1)$. Khi đó $x = \frac{1}{a_1 + Gx}$ và cứ thế tiếp tục, nên $x = \psi_w(t)$. Nếu $a_n = 1$ thì $t \ne 0$, vì $t = 0$ cho $G^{n-1}x = \frac{1}{a_n} = 1$, và giá trị này không thuộc $[0, 1)$.

Đạo hàm của $\psi_w$ có tử số $p_{n-1} q_n - p_n q_{n-1} = (-1)^n$, và điều này cho @eq:gkm-derivative. Vậy $\psi_w$ đơn điệu, và $I(w)$ là $\psi_w((0, 1))$, có hoặc không có đầu mút $\psi_w(0) = \frac{p_n}{q_n}$. Đầu mút kia là $\psi_w(1)$. Hiệu của hai đầu mút có tử số $p_{n-1} q_n - p_n q_{n-1}$ và mẫu số $q_n (q_n + q_{n-1})$. Cuối cùng, $0 \le q_{n-1} \le q_n$.
:::

::: proposition prop:gkm-expansion (Số và dãy)
Mỗi $x \in X$ là giới hạn của các phân số hội tụ $\frac{p_n}{q_n}$ của nó. Mỗi dãy $a_1, a_2, \dots$ các số nguyên dương là dãy các chữ số của đúng một $x \in X$.
:::

::: proof
Theo @eq:gkm-error $\lvert x - \frac{p_n}{q_n} \rvert < \frac{1}{q_n q_{n+1}} \le \frac{1}{F_{n+1} F_{n+2}} \to 0$. Các phân số hội tụ chỉ phụ thuộc vào các chữ số, nên hai số của $X$ có cùng các chữ số thì bằng nhau.

Bây giờ cho trước một dãy. Các khoảng $\psi_{(a_1, \dots, a_n)}([0, 1])$ đóng và lồng nhau, và độ dài của chúng dần tới $0$ theo @eq:gkm-length. Vậy chúng có đúng một điểm chung $x$. Gọi $y$ là điểm ứng với dãy $a_2, a_3, \dots$ và $z$ là điểm ứng với $a_3, a_4, \dots$ Khi đó $x = \frac{1}{a_1 + y}$ và $y = \frac{1}{a_2 + z}$ với $0 \le y, z \le 1$. Vậy $y > 0$, và theo cùng cách đó $z > 0$. Điều này cho $y < 1$. Vậy $a_1$ là chữ số đầu tiên của $x$, và $Gx = y$. Ta lặp lại điều này với $y$. Vậy $x$ có các chữ số $a_1, a_2, \dots$ Các chữ số này không dừng lại, và $x$ là số vô tỉ.
:::

::: example ex:gkm-interval (Các chữ số 1 và 2)
Với $w = (1, 2)$ ta có $p_1 = 1$, $q_1 = 1$, $p_2 = 2$, $q_2 = 3$. Vậy $I(1, 2) = \big[ \frac23, \frac34 \big)$, với độ dài $\frac{1}{3 \cdot 4} = \frac{1}{12}$. Với $w = (1, 1)$ ta có $p_2 = 1$ và $q_2 = 2$, và $I(1, 1) = \big( \frac12, \frac23 \big)$. Đầu mút $\frac12$ không thuộc khoảng này, vì chữ số duy nhất của nó là $2$.
:::

@fig:gkm-cylinders cho thấy các khoảng hạng $1$ và hạng $2$.

::: figure fig:gkm-cylinders {fig=n16-gkm-cylinders width=0.95}
Các khoảng $I(a_1)$ hạng $1$ và, ở bên dưới, các khoảng $I(a_1, a_2)$ hạng $2$. Ở hạng $1$ chữ số tăng từ phải sang trái, và bên trong mỗi khoảng chữ số thứ hai tăng từ trái sang phải.
:::

Hai khoảng bất kỳ trong các khoảng của mọi hạng thì lồng nhau hoặc rời nhau. Vậy cùng với $\emptyset$ chúng tạo thành một π-hệ. Theo @eq:gkm-length và @prop:gkm-convergents một khoảng hạng $n$ có độ dài nhiều nhất $F_{n+1}^{-2}$, và số này dần tới $0$. Nếu $U$ là một tập mở, thì mỗi $x \in U \cap X$ là một điểm trong của mọi $I_n(x)$, nên có một $n$ đầu tiên với $I_n(x) \subseteq U$. Các khoảng đầu tiên này rời nhau và có số lượng đếm được, và
$$ U \cap X = \bigcup_j \big( I(w_j) \cap X \big) . $$ {#eq:gkm-open}
Vậy các khoảng của mọi hạng sinh ra các tập Borel của $X$.

::: check chk:gkm-convergents
1. Tính $p_n$ và $q_n$ với các chữ số $7, 15, 1$. Bạn được phân số quen thuộc nào sau khi cộng thêm $3$?
2. Tìm $I(2, 1)$ và độ dài của nó. Khoảng này có chứa đầu mút nào của nó không?
:::
