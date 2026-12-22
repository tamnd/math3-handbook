---
title: Bài toán nội suy
source: content/C1-numerical-analysis/03-interpolation/01-itp-problem.md
source_hash: "5bc4143d"
translator: agent
reviewed_by: ""
---

Một bảng cho $\sin x$ tại $x = 0, 0.5, 1, 1.5$, và ta muốn biết $\sin 0.7$. Đa thức bậc ba đi qua bốn điểm cho $0.64329$, so với $\sin 0.7 = 0.64422$. Các bảng kiểu này là ứng dụng đầu tiên của phép nội suy. Ngày nay nội suy là nền tảng của cầu phương (Chương 6), của các phương pháp cho phương trình vi phân (Chương 11) và của cách biểu diễn hàm số trong máy tính.

## Hệ Vandermonde

Cho $x_0, \dots, x_n$ là các số thực phân biệt, gọi là các nút, và cho $f_0, \dots, f_n$ là các giá trị. Ta tìm một đa thức $p$ bậc không quá $n$ với
$$ p(x_i) = f_i \qquad (i = 0, \dots, n) . $$ {#eq:itp-problem}
Theo S17, đa thức nội suy này tồn tại và duy nhất (@thm:rft-interpolation). Viết $\mathcal{P}_n$ cho tập các đa thức bậc không quá $n$. Với $p(x) = a_0 + a_1 x + \dots + a_n x^n$, các điều kiện @eq:itp-problem là một hệ tuyến tính cho các hệ số.

::: definition def:itp-vandermonde (Ma trận Vandermonde)
**Ma trận Vandermonde** của các nút $x_0, \dots, x_n$ là ma trận $V$ cỡ $(n + 1) \times (n + 1)$ với các phần tử $V_{ij} = x_i^{j}$, $i, j = 0, \dots, n$:
$$ V = \begin{pmatrix} 1 & x_0 & x_0^2 & \cdots & x_0^n \\ \vdots & \vdots & \vdots & & \vdots \\ 1 & x_n & x_n^2 & \cdots & x_n^n \end{pmatrix} , \qquad V \mathbf{a} = \mathbf{f} . $$ {#eq:itp-vandermonde}
:::

::: lean def:itp-vandermonde
:::

::: proposition prop:itp-vandermonde-det (Định thức Vandermonde)
$$ \det V = \prod_{0 \le i < j \le n} (x_j - x_i) . $$
Vậy $V$ khả nghịch khi và chỉ khi các nút phân biệt, và khi đó @eq:itp-problem có đúng một nghiệm trong $\mathcal{P}_n$.
:::

::: proof
Quy nạp theo $n$; với $n = 0$ cả hai vế đều bằng $1$. Thay $x_n$ bằng một biến $t$ ở hàng cuối. Khai triển theo hàng này cho thấy $D(t) = \det V$ là một đa thức theo $t$ bậc không quá $n$, và hệ số của $t^n$ là định thức Vandermonde của $x_0, \dots, x_{n - 1}$. Với $t = x_i$, $i < n$, hai hàng bằng nhau, nên $D(x_i) = 0$. Do đó $D(t) = c \prod_{i < n} (t - x_i)$ với $c$ là hệ số của $t^n$, và giả thiết quy nạp cho $c = \prod_{0 \le i < j \le n - 1} (x_j - x_i)$. Thay $t = x_n$.
:::

::: lean prop:itp-vandermonde-det
:::

::: example ex:itp-four-points (Một đa thức bậc ba từ hệ Vandermonde)
Với các nút $-1, 0, 1, 2$ và các giá trị $2, 1, 2, 7$, hệ là
$$ \begin{pmatrix} 1 & -1 & 1 & -1 \\ 1 & 0 & 0 & 0 \\ 1 & 1 & 1 & 1 \\ 1 & 2 & 4 & 8 \end{pmatrix} \mathbf{a} = \begin{pmatrix} 2 \\ 1 \\ 2 \\ 7 \end{pmatrix} . $$
Hàng thứ hai cho $a_0 = 1$. Hàng thứ nhất và thứ ba cho $a_2 = 1$ và $a_1 + a_3 = 0$, và hàng cuối cho $2 a_1 + 8 a_3 = 2$. Vậy $a_3 = 1/3$, $a_1 = -1/3$ và $p(x) = 1 - x/3 + x^2 + x^3/3$. Định thức là $1 \cdot 2 \cdot 3 \cdot 1 \cdot 2 \cdot 1 = 12$.
:::

Một phản ví dụ: với năm điểm dữ liệu và một đa thức bậc ba, hệ @eq:itp-vandermonde có năm hàng và bốn cột. Nói chung nó vô nghiệm, và đường khớp tốt nhất theo nghĩa bình phương tối thiểu (A1) không đi qua các điểm. Phép nội suy đòi hỏi số hệ số bằng số điều kiện.

## Cơ sở Lagrange

[[lagrange-basis|Cơ sở Lagrange]] của A2 giải @eq:itp-problem mà không cần một hệ. Với các nút $x_0, \dots, x_n$, đặt
$$ \ell_j(x) = \prod_{k \ne j} \frac{x - x_k}{x_j - x_k} \qquad (j = 0, \dots, n) . $$ {#eq:itp-lagrange}
Khi đó $\ell_j(x_i) = 1$ nếu $i = j$ và bằng $0$ trong các trường hợp khác, nên
$$ p(x) = \sum_{j = 0}^{n} f_j \, \ell_j(x) $$ {#eq:itp-lagrange-form}
giải bài toán. Trong cơ sở này, ma trận của @eq:itp-problem là ma trận đơn vị. @fig:itp-lagrange-basis cho thấy sáu đa thức cơ sở của các nút $0, 1, \dots, 5$.

::: figure fig:itp-lagrange-basis {fig=c1-itp-lagrange-basis width=0.9}
Các đa thức cơ sở Lagrange $\ell_0, \dots, \ell_5$ của các nút $0, 1, \dots, 5$, với $\ell_2$ có màu nhấn. Mỗi đa thức bằng $1$ tại nút của nó và bằng $0$ tại các nút khác. Gần hai đầu khoảng, chúng dao động từ $-0.86$ đến $1.26$; @sec:itp-runge đo độ dao động này.
:::

Áp dụng cho $f = 1$, @eq:itp-lagrange-form cho $\sum_j \ell_j(x) = 1$ với mọi $x$, vì hằng số $1$ là đa thức nội suy của chính nó. @sec:itp-barycentric dùng đồng nhất thức này.

## Cơ sở đơn thức có điều kiện xấu

Tính duy nhất nói rằng ba cách mô tả cùng một đa thức. Trong máy tính, chúng không như nhau. Các cột $x^{j}$ của @eq:itp-vandermonde trên $[0, 1]$ ngày càng giống nhau khi $j$ tăng, nên ma trận gần với một ma trận suy biến. @fig:itp-vandermonde cho thấy số điều kiện $\kappa_2(V)$ của nó, tăng theo cấp số nhân theo $n$.

::: figure fig:itp-vandermonde {fig=c1-itp-vandermonde width=0.9}
Số điều kiện $\kappa_2(V)$ của ma trận Vandermonde theo $n$, trên thang lũy thừa của mười, với $n + 1$ nút cách đều của $[0, 1]$, của $[-1, 1]$ (đường nét đứt) và với các điểm Chebyshev của @sec:itp-runge (màu nhấn). Mỗi đường cong tăng theo cấp số nhân. Đường cong của $[0, 1]$ vượt $10^{14}$ tại $n = 17$.
:::

Theo A1, một bộ giải ổn định ngược của $V \mathbf{a} = \mathbf{f}$ mất khoảng $\log_{10} \kappa_2(V)$ chữ số trong $\mathbf{a}$. Với $u = 2^{-53}$ (Chương 1) và 20 nút cách đều trong $[0, 1]$, không còn lại chữ số nào. Bản thân phép nội suy không có điều kiện xấu: @sec:itp-runge chỉ ra rằng trên các điểm tốt, các giá trị của $p$ phụ thuộc tốt vào dữ liệu. Lỗi nằm ở cơ sở.

::: pitfall pit:itp-monomial
Đừng tính một đa thức nội suy bằng cách giải hệ Vandermonde rồi tính giá trị $\sum a_j x^{j}$. Hãy dùng công thức trọng tâm hoặc dạng Newton của hai mục tiếp theo.
:::

::: check chk:itp-problem
1. Tính $\det V$ với các nút $0, 1, 3$.
2. Viết $\ell_1$ với các nút $0, 1, 3$, và kiểm tra rằng $\ell_1(0) = \ell_1(3) = 0$.
3. Vì sao đa thức nội suy bậc không quá $n$ qua $n + 1$ điểm của đồ thị một đa thức $q \in \mathcal{P}_n$ lại bằng $q$?
:::
