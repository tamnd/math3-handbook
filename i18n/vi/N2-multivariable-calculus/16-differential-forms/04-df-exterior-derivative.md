---
title: Đạo hàm ngoài
source: content/N2-multivariable-calculus/16-differential-forms/04-df-exterior-derivative.md
source_hash: "5d29955c"
translator: agent
reviewed_by: ""
---

Vi phân $df$ của @eq:df-differential biến một hàm thành một 1-dạng. Đạo hàm ngoài mở rộng $d$ cho các dạng mọi bậc. Nó nâng bậc lên 1.

::: definition def:exterior-derivative (Đạo hàm ngoài)
Cho $\omega = \sum_I a_I \, dx_I$ là một $k$-dạng thuộc lớp $C^1$ trên $U$. **Đạo hàm ngoài** của nó là $(k + 1)$-dạng
$$ d\omega = \sum_I da_I \wedge dx_I = \sum_I \sum_{j=1}^{n} \frac{\partial a_I}{\partial x_j} \, dx_j \wedge dx_I . $$ {#eq:df-d}
Với $k = 0$, đây là vi phân $df$.
:::

::: lean def:exterior-derivative
:::

Vậy ta lấy đạo hàm các hệ số và giữ nguyên mỗi $dx_I$. Quy tắc này vẫn đúng khi các thừa số của $dx_I$ không theo thứ tự tăng, vì việc sắp xếp chúng làm $dx_I$ và $d(a_I \, dx_I)$ đổi cùng một dấu. Để các phát biểu ngắn gọn, từ đây trở đi các dạng và các ánh xạ của chương này là trơn, thuộc lớp $C^\infty$, khi ta không nêu tên lớp.

## Grad, rot và div

Trong $\mathbb{R}^3$, cho $f$ là một hàm và $\mathbf{F} = (P, Q, R)$ là một trường. Với một 1-dạng, @eq:df-d cho
$$ d(P \, dx + Q \, dy + R \, dz) = (P_y \, dy + P_z \, dz) \wedge dx + (Q_x \, dx + Q_z \, dz) \wedge dy + (R_x \, dx + R_y \, dy) \wedge dz , $$
vì các số hạng $P_x \, dx \wedge dx$, $Q_y \, dy \wedge dy$ và $R_z \, dz \wedge dz$ bằng 0. Gom các số hạng bằng @prop:df-wedge-rules. Với 2-dạng cho $\mathbf{F} \cdot (\mathbf{u} \times \mathbf{v})$ của @eq:df-two-form-flux, ta được ba công thức:
$$ \begin{aligned} df &= f_x \, dx + f_y \, dy + f_z \, dz , \\ d(P \, dx + Q \, dy + R \, dz) &= (R_y - Q_z) \, dy \wedge dz + (P_z - R_x) \, dz \wedge dx \\ &\quad + (Q_x - P_y) \, dx \wedge dy , \\ d(P \, dy \wedge dz + Q \, dz \wedge dx + R \, dx \wedge dy) &= (P_x + Q_y + R_z) \, dx \wedge dy \wedge dz . \end{aligned} $$ {#eq:df-grad-curl-div}
Ở dòng cuối, $dy \wedge dz \wedge dx$ và $dz \wedge dx \wedge dy$ bằng $dx \wedge dy \wedge dz$, vì một phép dịch vòng ba thừa số là hai lần đổi chỗ. Vậy đạo hàm ngoài của một hàm là dạng công của gradient của nó. Đạo hàm ngoài của dạng công của $\mathbf{F}$ là dạng thông lượng của $\operatorname{curl} \mathbf{F}$. Đạo hàm ngoài của dạng thông lượng của $\mathbf{F}$ là $\operatorname{div} \mathbf{F} \, dx \wedge dy \wedge dz$. @fig:df-forms-table cho thấy bảng đối chiếu này. Trong mặt phẳng, $d(P \, dx + Q \, dy) = (Q_x - P_y) \, dx \wedge dy$ là rot vô hướng của @def:scalar-curl.

::: figure fig:df-forms-table {fig=n2-forms-table width=1.0}
Các dạng mỗi bậc trên $\mathbb{R}^3$, ở hàng trên, và các hàm và trường tương ứng với chúng, ở hàng dưới. Đạo hàm ngoài $d$ ở hàng trên trở thành gradient, rot và độ phân kỳ ở hàng dưới. Một 1-dạng tương ứng với trường các hệ số của nó qua dạng công, và một 2-dạng tương ứng với trường của nó qua dạng thông lượng.
:::

## Hai quy tắc

::: proposition prop:df-d-product (Quy tắc tích) {lean="none: phát biểu dùng tích ngoài của các dạng vi phân, mà thư viện này chưa định nghĩa"}
Cho $\alpha$ là một $k$-dạng và $\beta$ là một $l$-dạng thuộc lớp $C^1$ trên $U$. Khi đó
$$ d(\alpha \wedge \beta) = d\alpha \wedge \beta + (-1)^k \, \alpha \wedge d\beta . $$ {#eq:df-d-product}
:::

::: proof
Cả hai vế đều tuyến tính theo $\alpha$ và theo $\beta$, nên ta xét $\alpha = f \, dx_I$ và $\beta = g \, dx_J$. Khi đó $\alpha \wedge \beta = fg \, dx_I \wedge dx_J$, và $d(fg) = g \, df + f \, dg$ cho
$$ d(\alpha \wedge \beta) = g \, df \wedge dx_I \wedge dx_J + f \, dg \wedge dx_I \wedge dx_J . $$
Số hạng thứ nhất là $(df \wedge dx_I) \wedge (g \, dx_J) = d\alpha \wedge \beta$. Ở số hạng thứ hai, chuyển 1-dạng $dg$ qua $k$ thừa số của $dx_I$; theo @prop:df-wedge-rules, việc này cho dấu $(-1)^k$, và số hạng trở thành $(-1)^k (f \, dx_I) \wedge (dg \wedge dx_J) = (-1)^k \alpha \wedge d\beta$.
:::

::: theorem thm:d-squared-zero ($d \circ d = 0$)
Cho $\omega$ là một $k$-dạng thuộc lớp $C^2$ trên $U$. Khi đó $d(d\omega) = 0$.
:::

::: proof
Do tính tuyến tính, xét $\omega = f \, dx_I$. Viết $f_j = \partial f / \partial x_j$ và $f_{jl} = \partial f_j / \partial x_l$. Khi đó $d\omega = \sum_j f_j \, dx_j \wedge dx_I$ và
$$ d(d\omega) = \sum_{j=1}^{n} \sum_{l=1}^{n} f_{jl} \, dx_l \wedge dx_j \wedge dx_I . $$
Các số hạng với $l = j$ bằng 0, vì $dx_j \wedge dx_j = 0$. Với $l \ne j$, các số hạng của $(j, l)$ và $(l, j)$ triệt tiêu nhau: $f_{jl} = f_{lj}$ theo định lý Schwarz (@thm:schwarz), và $dx_j \wedge dx_l = -dx_l \wedge dx_j$.
:::

::: lean thm:d-squared-zero
:::

Với @eq:df-grad-curl-div, định lý này áp dụng cho một hàm trong $\mathbb{R}^3$ nói rằng $\operatorname{curl} \nabla f = \mathbf{0}$, và áp dụng cho một 1-dạng nói rằng $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$. Đó là @prop:curl-grad-zero và @prop:div-curl-zero, hai trường hợp của một định lý với một chứng minh.

## Dạng đóng và dạng khớp

::: definition def:closed-form (Dạng đóng)
Một $k$-dạng $\omega$ trên $U$ là một **dạng đóng** nếu $d\omega = 0$.
:::

::: lean def:closed-form
:::

::: definition def:exact-form (Dạng khớp)
Cho $k \ge 1$. Một $k$-dạng $\omega$ trên $U$ là một **dạng khớp** nếu có một $(k - 1)$-dạng $\eta$ trên $U$ với $d\eta = \omega$.
:::

::: lean def:exact-form
:::

Theo @thm:d-squared-zero, mỗi dạng khớp đều đóng: nếu $\omega = d\eta$, thì $d\omega = d(d\eta) = 0$. Với một 1-dạng $\omega = \sum_i a_i \, dx_i$, @eq:df-d cho
$$ d\omega = \sum_{i < j} \Big( \frac{\partial a_j}{\partial x_i} - \frac{\partial a_i}{\partial x_j} \Big) \, dx_i \wedge dx_j . $$
Vậy $\omega$ đóng khi và chỉ khi trường $(a_1, \dots, a_n)$ của nó là một trường đóng (@def:closed-field), và $\omega$ khớp khi và chỉ khi trường đó bảo toàn (@def:conservative-field). Trong không gian, dạng thông lượng của $\mathbf{F}$ đóng khi $\operatorname{div} \mathbf{F} = 0$, và nó khớp khi $\mathbf{F}$ có một thế vectơ. Câu hỏi của Chương 12, khi nào một trường đóng là bảo toàn, trở thành câu hỏi khi nào một dạng đóng là khớp. @sec:df-poincare trả lời câu hỏi đó.

::: check chk:df-d
1. Tính $d(xy \, dz + z \, dx)$ trên $\mathbb{R}^3$.
2. Tính $d(x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy)$.
3. $\omega = yz \, dx + xz \, dy + xy \, dz$ có đóng không? Nó có khớp không?
:::
