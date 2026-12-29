---
title: "Đối ngẫu Toland"
source: content/C17-convex-analysis/04-fenchel-rockafellar/08-frdl-toland.md
source_hash: "d4ffe41e"
translator: agent
reviewed_by: ""
---

Nhiều bài toán không lồi cực tiểu hóa một hiệu $f - g$ của hai hàm lồi. Lấy $f(x) = \frac14 x^4$ và $g(x) = \frac12 x^2$ trên $\mathbb{R}$. Hiệu này có hai điểm cực tiểu $x = \pm 1$, một cực đại địa phương tại $0$, và giá trị nhỏ nhất $-\frac14$. Các hàm liên hợp là $f^*(y) = \frac34 \lvert y \rvert^{4/3}$ và $g^*(y) = \frac12 y^2$, và $g^* - f^*$ có giá trị nhỏ nhất $\frac12 - \frac34 = -\frac14$ tại $y = \pm 1$. Hai giá trị trùng nhau, với $f$ và $g$ đổi chỗ cho nhau. Ta không cần điều kiện chính quy nào, và $f$ không nhất thiết lồi.

## Định lý

Các hiệu có thể có dạng $\infty - \infty$. Trong mục này, một tổng trong $[-\infty, \infty]$ bằng $+\infty$ nếu có một số hạng bằng $+\infty$; nếu không, nó bằng $-\infty$ nếu có một số hạng bằng $-\infty$; nếu không nữa, nó là tổng thông thường. Vậy $\infty - \infty = +\infty$. Phép cộng này giao hoán và kết hợp.

Chứng minh cần một quy tắc. Cho $a \in [-\infty, \infty]$ và cho $(t_i)_{i \in I}$ là một họ khác rỗng trong $[-\infty, \infty]$. Khi đó
$$ a + \inf_{i \in I} t_i = \inf_{i \in I} (a + t_i) . $$ {#eq:frdl-upper-inf}
Nếu $a = +\infty$, cả hai vế đều bằng $+\infty$. Nếu $a$ là số thực, thì $t \mapsto a + t$ là một song ánh tăng của $[-\infty, \infty]$, nên nó giao hoán với infimum. Nếu $a = -\infty$, thì $a + t_i$ bằng $+\infty$ khi $t_i = +\infty$ và bằng $-\infty$ trong trường hợp khác, nên cả hai vế bằng $+\infty$ khi mọi $t_i$ đều bằng giá trị đó, và bằng $-\infty$ trong trường hợp khác.

::: theorem thm:frdl-toland (Đối ngẫu Toland) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $(X, Y)$ là một cặp đối ngẫu, cho $f \colon X \to [-\infty, \infty]$ là một hàm bất kỳ, và cho $g \in \Gamma_0(X)$. Khi đó
$$ \inf_{x \in X} \big( f(x) - g(x) \big) = \inf_{y \in Y} \big( g^*(y) - f^*(y) \big) . $$ {#eq:frdl-toland}
:::

::: proof
Theo định lý Fenchel-Moreau (@thm:lcvf-fenchel-moreau), $g = g^{**}$. Vậy với mỗi $x \in X$,
$$ -g(x) = -\sup_{y \in Y} \big( \langle x, y \rangle - g^*(y) \big) = \inf_{y \in Y} \big( g^*(y) - \langle x, y \rangle \big) . $$
Theo @eq:frdl-upper-inf với $a = f(x)$, và vì phép cộng giao hoán và kết hợp, $f(x) - g(x) = \inf_{y \in Y} \big( g^*(y) + f(x) - \langle x, y \rangle \big)$. Lấy infimum theo $x$, và đổi chỗ hai infimum. Với $y$ cố định, @eq:frdl-upper-inf với $a = g^*(y)$ cho
$$ \inf_{x \in X} \big( g^*(y) + f(x) - \langle x, y \rangle \big) = g^*(y) + \inf_{x \in X} \big( f(x) - \langle x, y \rangle \big) = g^*(y) - f^*(y) . $$
Bây giờ lấy infimum theo $y$.
:::

Tên gọi **đối ngẫu Toland** chỉ @eq:frdl-toland [@toland1978]. Chứng minh không dùng tính chất nào của $f$, và về $g$ chỉ dùng $g = g^{**}$. Vậy công thức cũng đúng với $g \equiv \pm\infty$. Với $f = g \equiv +\infty$, cả $f - g$ và $g^* - f^* = (-\infty) - (-\infty)$ đều bằng $+\infty$.

Một hàm $f$ không lồi cũng được phép. Cho $f = \iota_{\{-1, 1\}}$ và $g(x) = \frac12 x^2$ trên $\mathbb{R}$. Vế trái của @eq:frdl-toland là $-\frac12$. Các hàm liên hợp là $f^*(y) = \lvert y \rvert$ và $g^*(y) = \frac12 y^2$, và $\frac12 y^2 - \lvert y \rvert$ có giá trị nhỏ nhất $-\frac12$ tại $y = \pm 1$.

## Khi $g$ không đóng

Tính lồi của $g$ là chưa đủ. Cho $g(0) = 1$, $g = 0$ trên $(0, \infty)$ và $g = +\infty$ trên $(-\infty, 0)$; hàm này lồi nhưng không nửa liên tục dưới tại $0$. Cho $f = \iota_{\{0\}}$. Vế trái của @eq:frdl-toland là $f(0) - g(0) = -1$. Bây giờ $f^* \equiv 0$, và $g^*(y) = \sup_{x > 0} x y$ bằng $0$ với $y \le 0$ và bằng $+\infty$ với $y > 0$. Vậy vế phải là $0$. Chứng minh không còn đúng ở bước $g = g^{**}$: ở đây $g^{**}(0) = 0$.

## Hai ứng dụng

Trị riêng lớn nhất. Cho $M$ là một ma trận đối xứng xác định dương với trị riêng lớn nhất $\lambda_{\max}$. Cho $f(x) = \frac12 x^{\mathsf T} M^{-1} x$ và cho $g$ là chuẩn Euclid trên $\mathbb{R}^n$. Khi đó $f^*(y) = \frac12 y^{\mathsf T} M y$ và $g^* = \iota_B$, với $B$ là hình cầu đơn vị đóng. Vậy @eq:frdl-toland cho
$$ \inf_{x \in \mathbb{R}^n} \Big( \frac12 x^{\mathsf T} M^{-1} x - \lVert x \rVert \Big) = -\frac12 \max_{\lVert y \rVert \le 1} y^{\mathsf T} M y = -\frac12 \lambda_{\max} . $$
Phép thế $x = M w$ biến vế trái thành $\inf_w \big( \frac12 w^{\mathsf T} M w - \lVert M w \rVert \big)$. Với $M = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ ta có $\lambda_{\max} = 3$. Tại $w = (1, 1)/\sqrt 2$, vế trái là $\frac32 - 3 = -\frac32$, đúng bằng giá trị của cả hai bài toán.

Giá trị lớn nhất của một hàm lồi. Cho $B$ là hình cầu đơn vị đóng của một không gian định chuẩn $X$, ghép cặp với $X^*$, và $g \in \Gamma_0(X)$. Hàm liên hợp của $\iota_B$ là chuẩn đối ngẫu $\lVert \cdot \rVert_*$. Với $f = \iota_B$, @eq:frdl-toland cho $-\sup_B g = \inf_{y} \big( g^*(y) - \lVert y \rVert_* \big)$, tức là
$$ \sup_{x \in B} g(x) = \sup_{y \in X^*} \big( \lVert y \rVert_* - g^*(y) \big) . $$ {#eq:frdl-convex-max}
Cực đại hóa một hàm lồi trên một hình cầu là một bài toán khó trong trường hợp tổng quát; công thức biến nó thành bài toán cực đại hóa một hiệu của hai hàm lồi trên không gian đối ngẫu.

::: check chk:frdl-toland
Cho $f(x) = \lvert x \rvert$ và $g(x) = x^2$ trên $\mathbb{R}$. (a) Tính cả hai vế của @eq:frdl-toland. (b) Bước nào của chứng minh dùng việc $g$ nửa liên tục dưới?
:::
