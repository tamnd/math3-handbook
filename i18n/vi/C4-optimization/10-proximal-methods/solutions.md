---
title: "Lời giải"
source: content/C4-optimization/10-proximal-methods/solutions.md
source_hash: "ad5e4dc5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:prox-subgradient
Ở đây $R = G = \sqrt5$, nên $\alpha_k = 1/\sqrt{k}$. Từ $x_0 = (2, 1)$ với $g_0 = (1, 2)$ ta được $x_1 = (1, -1)$ và $f(x_1) = 3$. Tại $x_1$ dưới gradient là $(1, -2)$ và $\alpha_2 = 0.70711$, nên $x_2 = (0.29289, 0.41421)$ và $f(x_2) = 1.12132$. Tại $x_2$ dưới gradient là $(1, 2)$ và $\alpha_3 = 0.57735$, nên $x_3 = (-0.28446, -0.74049)$ và $f(x_3) = 1.76544$. Các giá trị là $4$, $3$, $1.121$ và $1.765$: $f$ tăng lên ở bước $3$. Bình phương các khoảng cách tới $x^* = 0$ là $5$, $2$, $0.2574$ và $0.6292$, nên khoảng cách cũng tăng lên ở bước $3$. Trong @eq:prox-subgradient-one-step, khoảng cách chắc chắn giảm khi $f(x_{k-1}) - f^* > \alpha_k G^2/2$. Ở bước $1$, $4 > 2.5$, và ở bước $2$, $3 > 1.768$. Ở bước $3$, $f(x_2) = 1.121$ nằm dưới $\alpha_3 G^2/2 = 1.443$, nên bất đẳng thức cho phép sự tăng đó. Điểm $x_2$ đã gần $x^*$, và bước này quá dài đối với nó.
:::

::: answer chk:prox-operator
Với $v = -2$ và $\lambda = \frac12$, thử một điểm $p < 0$, nơi $f(p) = -p$ và $\partial f(p) = \{-1\}$. Điều kiện $(v - p)/\lambda = -1$ cho $p = v + \lambda = -1.5$, là số âm, nên $\operatorname{prox}_{\lambda f}(-2) = -1.5$. Phép thử: $(-2 + 1.5)/\frac12 = -1 \in \partial f(-1.5)$. Với chuẩn 1 và $\lambda = 1$, @prop:prox-soft-thresholding cho $S_1(1.5, -0.2, -4) = (0.5, 0, -3)$. Với $\frac12 \lVert x \rVert^2$, @eq:prox-quadratic với $A = I$ và $b = 0$ cho $v/(1 + \lambda) = (0.75, -0.1, -2)$. Chuẩn 1 dịch mỗi phần tử một lượng $1$ và đặt phần tử nhỏ về $0$; hàm bình phương chia mỗi phần tử cho $2$.
:::

::: answer chk:prox-moreau
Theo @eq:prox-soft, $\operatorname{prox}_f(3) = 2$ và $\operatorname{prox}_f(0.5) = 0$. Vậy $M_f(3) = \lvert 2 \rvert + \frac12 (3 - 2)^2 = 2.5$ và $M_f(0.5) = 0 + \frac12 \cdot 0.25 = 0.125$. Theo @eq:prox-envelope-gradient các đạo hàm là $3 - 2 = 1$ và $0.5 - 0 = 0.5$, khớp với @eq:prox-huber. Liên hợp của $\lvert x \rvert$ là hàm chỉ thị của $[-1, 1]$, có toán tử gần kề là phép chiếu lên $[-1, 1]$. Vậy @eq:prox-moreau-decomposition trở thành $3 = 2 + 1$ và $0.5 = 0 + 0.5$. Trong một biến, một ánh xạ là không giãn khi các độ dốc của nó nằm trong $[-1, 1]$, và không giãn chặt khi chúng nằm trong $[0, 1]$. Ánh xạ $2x$ có độ dốc $2$ và không thuộc loại nào. Ánh xạ $-x$ là không giãn nhưng không phải là không giãn chặt, vì độ dốc của nó là $-1$. Ánh xạ $\frac12 x$ là không giãn chặt.
:::

::: answer chk:prox-gradient
Ở đây $A^{\mathsf T} A = \operatorname{diag}(1, 4)$, nên $L = 4$, và $A^{\mathsf T} b = (3, 4)$, nên $\lambda_{\max} = 4$. Một bước của @eq:prox-ista là $x^+ = S_{1/4}\big( x - \frac14 A^{\mathsf T}(Ax - b) \big)$. Từ $x_0 = 0$ bước gradient cho $(\frac34, 1)$ và $x_1 = (0.5, 0.75)$. Từ $x_1$, $A^{\mathsf T}(Ax_1 - b) = (-2.5, -1)$, bước gradient cho $(1.125, 1)$, và $x_2 = (0.875, 0.75)$. Bài toán là tách được. Phần tử thứ nhất cực tiểu hóa $\frac12 (x - 3)^2 + \lvert x \rvert$, nên nó bằng $2$. Phần tử thứ hai cực tiểu hóa $\frac12 (2x - 2)^2 + \lvert x \rvert$, nên $4x - 4 + 1 = 0$ và nó bằng $0.75$. Ở phần tử thứ hai bước gradient cho $x - (4x - 4)/4 = 1$ từ mọi $x$, nên nó chính xác sau một bước. Ở phần tử thứ nhất, bước này cho $x + (3 - x)/4$, và với các giá trị dương thì $x^+ = \frac34 x + \frac12$. Vậy $x^+ - 2 = \frac34 (x - 2)$.
:::

::: answer chk:prox-fista
Với $t_0 = 1$, $t_1 = (1 + \sqrt5)/2 \approx 1.618$ và $t_2 = (1 + \sqrt{1 + 4 t_1^2})/2 \approx 2.1935$. Các hệ số động lượng là $(t_0 - 1)/t_1 = 0$ và $(t_1 - 1)/t_2 \approx 0.2818$. Với $A = I$, $L = 1$ và bước từ $y$ là $S_\lambda(y - (y - b)) = S_\lambda(b)$, chính là nghiệm $x^*$ theo @prop:prox-soft-thresholding. Vậy $x_1 = x^*$ từ mọi $x_0$. Vì $y_0 = x_0$ và hệ số động lượng đầu tiên bằng $0$, $y_1 = x_1 = x^*$. Mọi bước sau đó cho $x_{k+1} = S_\lambda(b) = x^*$, nên $x_{k+1} - x_k = 0$ và $y_{k+1} = x^*$.
:::

::: answer chk:prox-admm
Ở đây $f(x) = \frac12 (x - 3)^2$ và $g(z) = \lvert z \rvert$. Bước $x$ cực tiểu hóa $\frac12 (x - 3)^2 + \frac12 (x - z_k + u_k)^2$, nên $x_{k+1} = (3 + z_k - u_k)/2$. Bước $z$ là $z_{k+1} = S_1(x_{k+1} + u_k)$, và $u_{k+1} = u_k + x_{k+1} - z_{k+1}$. Bước 1: $x_1 = 1.5$, $z_1 = S_1(1.5) = 0.5$ và $u_1 = 1$. Bước 2: $x_2 = 1.25$, $z_2 = S_1(2.25) = 1.25$ và $u_2 = 1$. Bước 3: $x_3 = 1.625$, $z_3 = 1.625$ và $u_3 = 1$. Từ bước 2 trở đi, $u_k = 1$ và $z_k = x_k$, nên $x_{k+1} = 1 + x_k/2$ và $x_{k+1} - 2 = (x_k - 2)/2$: sai số giảm một nửa ở mỗi bước. Các giới hạn là $x = z = 2$ và $y = \rho u = 1$. Nghiệm của $\frac12 (x - 3)^2 + \lvert x \rvert$ là $2$ theo @eq:prox-soft, và $1 \in \partial \lvert z \rvert$ tại $z = 2$. Điều kiện $-B^{\mathsf T} y \in \partial g(z)$ với $B = -1$ nói cùng một điều.
:::

## Bài tập

::: solution exr:prox-abs-values
Theo @eq:prox-soft với $\lambda = 1$, các giá trị là $S_1(3) = 2$, $S_1(0.5) = 0$ và $S_1(-2) = -1$. Các phép thử theo @eq:prox-characterization: $3 - 2 = 1 \in \partial \lvert x \rvert (2) = \{1\}$; $0.5 - 0 = 0.5 \in \partial \lvert x \rvert (0) = [-1, 1]$; $-2 - (-1) = -1 \in \partial \lvert x \rvert (-1) = \{-1\}$.
:::

::: solution exr:prox-max-subgradient
Hai đường thẳng cắt nhau tại $x = 1$, nơi cả hai bằng $1$. Một số $g$ là dưới gradient tại $1$ khi $f(x) \ge 1 + g(x - 1)$ với mọi $x$. Với $x > 1$, $f(x) = 2x - 1$ và điều kiện là $2(x - 1) \ge g(x - 1)$, nên $g \le 2$. Với $x < 1$, $f(x) = x$ và điều kiện là $x - 1 \ge g(x - 1)$; chia cho $x - 1 < 0$ ta được $g \ge 1$. Vậy $\partial f(1) = [1, 2]$. Gần $0$ hàm này là $x$, khả vi, nên $\partial f(0) = \{1\}$. Gần $2$ nó là $2x - 1$, nên $\partial f(2) = \{2\}$. Không dưới vi phân nào chứa $0$, nên $f$ không có điểm cực tiểu theo @prop:cvxf-optimality-subgradient. Thật vậy $f(x) = x \to -\infty$ khi $x \to -\infty$.
:::

::: solution exr:prox-ista-identity
Với $A = I$ ta được $L = 1$, và bước gradient từ $x_0$ là $x_0 - (x_0 - b) = b$. Vậy $x_1 = S_\lambda(b) = (2, 0, -1)$ với mọi $x_0$. Bài toán lasso là $\sum_i \big( \frac12 (x_i - b_i)^2 + \lambda \lvert x_i \rvert \big)$, và điểm cực tiểu của nó là $\operatorname{prox}_{\lambda \lVert \cdot \rVert_1}(b) = S_\lambda(b)$ theo @prop:prox-soft-thresholding. Vậy một bước giải được bài toán. Trong một biến với $b = 3$ và $\lambda = 1$ nghiệm là $S_1(3) = 2$.
:::

::: solution exr:prox-ball-box
Theo @prop:prox-indicator-projection toán tử này là phép chiếu. Hình hộp là tích của các khoảng, và hàm chỉ thị của nó là tổng các hàm chỉ thị của các khoảng. Theo @prop:prox-separable phép chiếu tác động theo từng phần tử: $p_i = \max(l_i, \min(u_i, v_i))$. Với quả cầu, $p = v$ khi $\lVert v \rVert \le r$ và $p = r v / \lVert v \rVert$ trong trường hợp còn lại. Kiểm tra trường hợp thứ hai bằng @eq:prox-characterization. Dưới vi phân của $\iota_C$ tại $p$ với $\lVert p \rVert = r$ chứa $t p$ với mỗi $t \ge 0$: với $x \in C$, $\langle t p, x - p \rangle = t (\langle p, x \rangle - r^2) \le 0$ theo bất đẳng thức Cauchy-Schwarz. Ở đây $(v - p)/\lambda = \frac{1}{\lambda} (\lVert v \rVert / r - 1) p$ với một thừa số dương, nên điều kiện được thỏa mãn. Hàm $\lambda \iota_C$ bằng $\iota_C$ với mọi $\lambda > 0$, vì $\lambda \cdot 0 = 0$ và $\lambda \cdot \infty = \infty$. Vậy toán tử này không thể phụ thuộc vào $\lambda$.
:::

::: solution exr:prox-quadratic-forms
1. Ở đây $A = \mu I$ và $b = 0$ trong @eq:prox-quadratic, nên $\operatorname{prox}_{\lambda f}(v) = v / (1 + \lambda \mu)$.
2. Ở đây $f(x) = \frac12 x^{\mathsf T} A^{\mathsf T} A x - (A^{\mathsf T} b)^{\mathsf T} x + \frac12 \lVert b \rVert^2$. Hằng số không làm thay đổi điểm cực tiểu, và @eq:prox-quadratic cho $\operatorname{prox}_{\lambda f}(v) = (I + \lambda A^{\mathsf T} A)^{-1} (v + \lambda A^{\mathsf T} b)$. Ma trận $I + \lambda A^{\mathsf T} A$ không phụ thuộc vào $v$. Một phân tích Cholesky của nó cho mỗi giá trị về sau bằng hai lần giải hệ tam giác, tốn $O(n^2)$ thay vì $O(n^3)$. ADMM cho bài toán lasso dùng điều này.
3. Theo @eq:prox-characterization, $p$ là giá trị cần tìm khi $v - p \in \lambda (\partial \lvert p \rvert + \mu p)$, tức là $v - (1 + \lambda \mu) p \in \lambda \partial \lvert p \rvert$. Đặt $q = (1 + \lambda \mu) p$. Vì $\partial \lvert p \rvert = \partial \lvert q \rvert$, điều kiện trở thành $v - q \in \lambda \partial \lvert q \rvert$, nên $q = S_\lambda(v)$ và $p = S_\lambda(v)/(1 + \lambda \mu)$.
:::

::: solution exr:prox-envelope-interval
Đặt $h(x) = \lvert x \rvert + (x - v)^2/(2\lambda)$, là hàm lồi ngặt. Với $x > 0$, $h'(x) = 1 + (x - v)/\lambda$ triệt tiêu tại $x = v - \lambda$, là số dương khi $v > \lambda$, và tại đó $h = v - \lambda + \lambda/2 = v - \lambda/2$. Với $x < 0$, theo cùng cách, $x = v + \lambda$ khi $v < -\lambda$, với $h = -v - \lambda/2$. Nếu $\lvert v \rvert \le \lambda$, thì $h'(x) = 1 + (x - v)/\lambda > 0$ với $x > 0$ và $h'(x) = -1 + (x - v)/\lambda < 0$ với $x < 0$, nên điểm cực tiểu là $0$ và giá trị cực tiểu là $v^2/(2\lambda)$. Đây là @eq:prox-huber.

Theo @prop:prox-indicator-projection điểm cực tiểu trong @eq:prox-envelope là $P_C(v)$, nơi $\iota_C = 0$. Vậy $M_{\lambda \iota_C}(v) = \frac{1}{2\lambda} \lvert v - P_C(v) \rvert^2 = \frac{1}{2\lambda} \operatorname{dist}(v, C)^2$. Hàm này bằng $0$ trên $[-1, 1]$ và bằng $\frac{1}{2\lambda} (\lvert v \rvert - 1)^2$ ở bên ngoài. Theo @eq:prox-envelope-gradient đạo hàm là $(v - P_C(v))/\lambda$, tức là $0$ trên $[-1, 1]$ và $(v - \operatorname{sign}(v))/\lambda$ ở bên ngoài. Với $\lambda = 1$ và $\lvert v \rvert \le 1$, @eq:prox-huber cho $\frac12 v^2 + 0 = \frac12 v^2$. Với $\lvert v \rvert > 1$ nó cho $\lvert v \rvert - \frac12 + \frac12 (\lvert v \rvert - 1)^2 = \frac12 v^2$. Cặp hàm ở đây là $f = \lvert \cdot \rvert$ và $f^* = \iota_{[-1, 1]}$. @exr:prox-moreau-paper chứng minh đồng nhất thức $M_f + M_{f^*} = \frac12 \lVert v \rVert^2$ trong trường hợp tổng quát.
:::

::: solution exr:prox-lasso-orthonormal
Nếu $A^{\mathsf T} A = I$, thì $\lVert Ax - b \rVert^2 = \lVert x \rVert^2 - 2 \langle x, A^{\mathsf T} b \rangle + \lVert b \rVert^2 = \lVert x - A^{\mathsf T} b \rVert^2 + \lVert b \rVert^2 - \lVert A^{\mathsf T} b \rVert^2$. Vậy bài toán lasso có điểm cực tiểu $\operatorname{prox}_{\lambda \lVert \cdot \rVert_1}(A^{\mathsf T} b) = S_\lambda(A^{\mathsf T} b)$. Phần tử thứ $j$ của nó khác không đúng khi $\lvert a_j^{\mathsf T} b \rvert > \lambda$. Vậy $x = 0$ đúng khi $\lambda \ge \max_j \lvert a_j^{\mathsf T} b \rvert = \lambda_{\max}$, và khi $\lambda$ giảm, phần tử thứ $j$ đi vào tại $\lambda = \lvert a_j^{\mathsf T} b \rvert$, phần tử ứng với số lớn nhất đi vào trước. Trong @fig:prox-lasso-path phần tử đầu tiên là $x_6$, chỉ số mà tại đó $\lvert a_j^{\mathsf T} b \rvert = \lambda_{\max} = 0.3463747$. Trong trường hợp tổng quát, điều kiện tối ưu $A^{\mathsf T}(b - Ax) \in \lambda \partial \lVert x \rVert_1$ (@prop:cvxf-optimality-subgradient) chỉ cho phép $x_j \ne 0$ khi $\lvert a_j^{\mathsf T} (b - Ax) \rvert = \lambda$. Với $x$ nhỏ, vế trái gần $\lvert a_j^{\mathsf T} b \rvert$, đại lượng nằm dưới $\lambda$ với mọi $j$ khác khi $\lambda$ gần $\lambda_{\max}$. Các phần tử về sau đi vào theo một thứ tự khác với thứ tự của các số $\lvert a_j^{\mathsf T} b \rvert$, vì $Ax$ làm thay đổi các tương quan.

Với $A$ tổng quát: hàm $\frac12 \lVert Ax - b \rVert^2$ khả vi và $\lambda \lVert x \rVert_1$ hữu hạn, nên theo @prop:cvxf-subdifferential-rules và @prop:cvxf-optimality-subgradient một điểm $x$ giải bài toán lasso đúng khi $A^{\mathsf T}(b - Ax) \in \lambda \partial \lVert x \rVert_1$. Tại $x = 0$ dưới vi phân $\partial \lVert 0 \rVert_1$ là hình hộp $[-1, 1]^n$. Vậy $0$ là một nghiệm đúng khi mọi phần tử của $A^{\mathsf T} b$ nằm trong $[-\lambda, \lambda]$, tức là khi $\lVert A^{\mathsf T} b \rVert_\infty \le \lambda$.
:::

::: solution exr:prox-interval-firm
Đặt $P(x) = \max(a, \min(b, x))$. Các ánh xạ $x \mapsto \min(b, x)$ và $x \mapsto \max(a, x)$ không giảm, và mỗi ánh xạ thay đổi nhiều nhất $\lvert x - y \rvert$ giữa $x$ và $y$. Vậy với $x > y$ hàm hợp thỏa mãn $0 \le P(x) - P(y) \le x - y$. Nhân với $P(x) - P(y) \ge 0$: $(P(x) - P(y))^2 \le (P(x) - P(y))(x - y)$, chính là @eq:prox-firmly. Trường hợp $x < y$ suy ra do tính đối xứng. Theo @eq:prox-firmly-sum ánh xạ $I - P$ cũng không giãn chặt. Các độ dốc của nó là $1$ bên ngoài $[a, b]$ và $0$ bên trong, và cả hai đều nằm trong $[0, 1]$.
:::

::: solution exr:prox-l1-decomposition
Theo @def:cvxf-conjugate, $f^*(y) = \sup_x \sum_i (y_i x_i - \lvert x_i \rvert)$. Nếu $\lvert y_i \rvert \le 1$ với mọi $i$, mỗi số hạng nhiều nhất bằng $0$, và $x = 0$ cho $0$, nên $f^*(y) = 0$. Nếu $\lvert y_i \rvert > 1$, lấy $x_i = t \operatorname{sign}(y_i)$ và các phần tử khác bằng $0$: giá trị $t (\lvert y_i \rvert - 1)$ tiến tới $\infty$. Vậy $f^*$ là hàm chỉ thị của hình hộp $\lVert y \rVert_\infty \le 1$, có toán tử gần kề là phép chiếu theo @prop:prox-indicator-projection. Theo từng phần tử, @eq:prox-moreau-decomposition trở thành $v_i = S_1(v_i) + \max(-1, \min(1, v_i))$: với $v_i > 1$ nó là $(v_i - 1) + 1$, với $\lvert v_i \rvert \le 1$ nó là $0 + v_i$, và với $v_i < -1$ nó là $(v_i + 1) - 1$. Co giãn: $S_\lambda(v) = \lambda S_1(v/\lambda)$, nên $v - S_\lambda(v) = \lambda \big( v/\lambda - S_1(v/\lambda) \big)$, tức là $\lambda$ nhân với phép chiếu của $v/\lambda$ lên hình hộp đơn vị, cũng là phép chiếu của $v$ lên hình hộp bán kính $\lambda$.
:::

::: solution exr:prox-subgradient-rate-proof
Gọi $x^*$ là một điểm cực tiểu. Bước @eq:prox-subgradient-one-step đúng với mỗi $j \ge 1$, với $\lVert g_{j-1} \rVert \le G$:
$$ \lVert x_j - x^* \rVert^2 \le \lVert x_{j-1} - x^* \rVert^2 - 2 \alpha_j \big( f(x_{j-1}) - f^* \big) + \alpha_j^2 G^2 . $$
Cộng các bất đẳng thức này với $j = 1, \dots, k$. Các khoảng cách triệt tiêu trong tổng:
$$ \lVert x_k - x^* \rVert^2 \le \lVert x_0 - x^* \rVert^2 - 2 \sum_{j=1}^k \alpha_j \big( f(x_{j-1}) - f^* \big) + G^2 \sum_{j=1}^k \alpha_j^2 . $$
Vế trái ít nhất bằng $0$ và $\lVert x_0 - x^* \rVert^2 \le R^2$, nên $2 \sum_j \alpha_j (f(x_{j-1}) - f^*) \le R^2 + G^2 \sum_j \alpha_j^2$. Mỗi $f(x_{j-1}) - f^*$ với $1 \le j \le k$ ít nhất bằng $m_k = \min_{0 \le i \le k} f(x_i) - f^*$, và các $\alpha_j$ đều dương, nên $2 m_k \sum_j \alpha_j \le R^2 + G^2 \sum_j \alpha_j^2$. Chia cho $2 \sum_j \alpha_j$ để được @eq:prox-subgradient-rate.

Với bước cố định $\alpha_j = R/(G\sqrt{k})$, tử số là $R^2 + G^2 k R^2/(G^2 k) = 2R^2$ và mẫu số là $2k R/(G \sqrt{k}) = 2R\sqrt{k}/G$. Thương là $RG/\sqrt{k}$. Với $\alpha_j = R/(G\sqrt{j})$, tử số là $R^2 (1 + \sum_{j=1}^k 1/j)$. Vì $1/j \le \int_{j-1}^j dt/t$ với $j \ge 2$, $\sum_{j=1}^k 1/j \le 1 + \ln k$, và tử số nhiều nhất bằng $R^2 (2 + \ln k)$. Mỗi $1/\sqrt{j}$ ít nhất bằng $1/\sqrt{k}$, nên $\sum_{j=1}^k 1/\sqrt{j} \ge \sqrt{k}$ và mẫu số ít nhất bằng $2 R \sqrt{k}/G$. Thương nhiều nhất bằng $RG (2 + \ln k)/(2\sqrt{k})$.
:::

::: solution exr:prox-firmly-nonexpansive-proof
Cho $x, y \in \mathbb{R}^n$, $p = \operatorname{prox}_{\lambda f}(x)$ và $q = \operatorname{prox}_{\lambda f}(y)$. Cả hai điểm đều nằm trong $\operatorname{dom} f$, vì chúng cực tiểu hóa các hàm có giá trị hữu hạn tại một điểm nào đó. Theo @prop:prox-characterization, $(x - p)/\lambda \in \partial f(p)$ và $(y - q)/\lambda \in \partial f(q)$. Bất đẳng thức dưới gradient của @def:cvxf-subgradient cho
$$ f(q) \ge f(p) + \frac{1}{\lambda} \langle x - p, q - p \rangle , \qquad f(p) \ge f(q) + \frac{1}{\lambda} \langle y - q, p - q \rangle . $$
Các giá trị $f(p)$ và $f(q)$ hữu hạn. Cộng hai bất đẳng thức và nhân với $\lambda > 0$:
$$ 0 \ge \langle x - p, q - p \rangle + \langle y - q, p - q \rangle = - \langle (x - y) - (p - q), p - q \rangle . $$
Vậy $\langle x - y, p - q \rangle \ge \lVert p - q \rVert^2$, chính là @eq:prox-firmly. Theo bất đẳng thức Cauchy-Schwarz, $\lVert p - q \rVert^2 \le \lVert x - y \rVert \lVert p - q \rVert$, và ta được $\lVert p - q \rVert \le \lVert x - y \rVert$ sau khi chia cho $\lVert p - q \rVert$ khi $p \ne q$.
:::

::: solution exr:prox-moreau-smooth-proof
Theo @prop:prox-well-defined giá trị cực tiểu trong @eq:prox-envelope tồn tại với mỗi $v$, nên $M = M_{\lambda f}$ có giá trị hữu hạn. Viết $T = \operatorname{prox}_{\lambda f}$.

*Tính lồi.* Hàm $\phi(x, v) = f(x) + \frac{1}{2\lambda} \lVert x - v \rVert^2$ lồi theo $(x, v)$: $f(x)$ lồi, và $\lVert x - v \rVert^2$ là một hàm lồi của một ánh xạ tuyến tính của $(x, v)$. Theo @prop:cvxf-partial-min giá trị cực tiểu của nó theo $x$, chính là $M$, là hàm lồi.

*Gradient.* Cho $v, w \in \mathbb{R}^n$, $p = T(v)$, $q = T(w)$, $g = (v - p)/\lambda$ và $h = (w - q)/\lambda$. Điểm $p$ là một ứng viên trong định nghĩa của $M(w)$, nên
$$ M(w) \le f(p) + \frac{1}{2\lambda} \lVert (p - v) + (v - w) \rVert^2 = M(v) + \langle g, w - v \rangle + \frac{1}{2\lambda} \lVert w - v \rVert^2 . $$
Theo cùng cách, khi đổi chỗ $v$ và $w$, $M(v) \le M(w) + \langle h, v - w \rangle + \frac{1}{2\lambda} \lVert w - v \rVert^2$. Vậy
$$ M(w) \ge M(v) + \langle g, w - v \rangle + \langle h - g, w - v \rangle - \frac{1}{2\lambda} \lVert w - v \rVert^2 . $$
Theo @thm:prox-firmly-nonexpansive và @eq:prox-firmly-sum, ánh xạ $I - T$ không giãn chặt, nên $\langle (w - q) - (v - p), w - v \rangle \ge 0$, tức là $\langle h - g, w - v \rangle \ge 0$. Kết hợp lại,
$$ \big\lvert M(w) - M(v) - \langle g, w - v \rangle \big\rvert \le \frac{1}{2\lambda} \lVert w - v \rVert^2 . $$
Vế phải chia cho $\lVert w - v \rVert$ tiến về $0$ khi $w \to v$. Vậy $M$ khả vi tại $v$ với $\nabla M(v) = g$, chính là @eq:prox-envelope-gradient.

*Hằng số.* $\lVert \nabla M(v) - \nabla M(w) \rVert = \frac{1}{\lambda} \lVert (v - T v) - (w - T w) \rVert \le \frac{1}{\lambda} \lVert v - w \rVert$, vì $I - T$ không giãn.

*Các điểm cực tiểu.* $M$ lồi và khả vi, nên $v$ cực tiểu hóa $M$ đúng khi $\nabla M(v) = 0$ (@prop:cvxf-optimality-subgradient), tức là khi $T v = v$. Theo @prop:prox-fixed-points điều này xảy ra đúng khi $v$ cực tiểu hóa $f$. Về các giá trị: lựa chọn $x = v$ cho $M(v) \le f(v)$, và $M(v) = f(Tv) + \frac{1}{2\lambda} \lVert Tv - v \rVert^2 \ge f(Tv) \ge \inf f$. Vậy $\inf M = \inf f$. Tại một điểm cực tiểu $v$ của $f$, $Tv = v$ và $M(v) = f(v) = f^*$.
:::

::: solution exr:prox-gradient-rate-proof
Viết $d_j = x_{j+1} - x_j$. Áp dụng @eq:prox-basic với $y = x_j$, sao cho $y^+ = x_{j+1}$.

*Các giá trị không tăng.* Với $x = x_j$, tích trong bằng không và $F(x_j) - F(x_{j+1}) \ge \frac{L}{2} \lVert d_j \rVert^2 \ge 0$.

*Tốc độ.* Với $x = x^*$,
$$ F^* - F(x_{j+1}) \ge \frac{L}{2} \lVert d_j \rVert^2 + L \langle d_j, x_j - x^* \rangle = \frac{L}{2} \big( \lVert x_{j+1} - x^* \rVert^2 - \lVert x_j - x^* \rVert^2 \big) , $$
vì $\lVert d_j + (x_j - x^*) \rVert^2 = \lVert d_j \rVert^2 + 2 \langle d_j, x_j - x^* \rangle + \lVert x_j - x^* \rVert^2$. Vậy $F(x_{j+1}) - F^* \le \frac{L}{2} ( \lVert x_j - x^* \rVert^2 - \lVert x_{j+1} - x^* \rVert^2 )$. Cộng lại với $j = 0, \dots, k - 1$. Các vế phải triệt tiêu trong tổng, và tổng của chúng nhiều nhất bằng $\frac{L}{2} \lVert x_0 - x^* \rVert^2$. Ở vế trái, mỗi $F(x_j) - F^*$ với $1 \le j \le k$ ít nhất bằng $F(x_k) - F^*$, vì các giá trị không tăng. Vậy $k (F(x_k) - F^*) \le \frac{L}{2} \lVert x_0 - x^* \rVert^2$, chính là @eq:prox-gradient-rate.

*Tính lồi mạnh.* Bây giờ @eq:prox-basic đúng với số hạng thêm $\frac{\mu}{2} \lVert x - y \rVert^2$ ở vế phải. Với $x = x^*$ và $y = x_j$,
$$ F^* - F(x_{j+1}) \ge \frac{L}{2} \big( \lVert x_{j+1} - x^* \rVert^2 - \lVert x_j - x^* \rVert^2 \big) + \frac{\mu}{2} \lVert x_j - x^* \rVert^2 . $$
Vế trái nhiều nhất bằng $0$. Vậy $L \lVert x_{j+1} - x^* \rVert^2 \le (L - \mu) \lVert x_j - x^* \rVert^2$, và $k$ bước như vậy cho cận với $(1 - \mu/L)^k$.
:::

::: solution exr:prox-moreau-paper
1. $\iota_K^*(y) = \sup_{x \in K} \langle y, x \rangle$. Nếu $y \in K^\circ$, mọi số hạng nhiều nhất bằng $0$ và $x = 0$ cho $0$. Nếu $\langle y, x \rangle > 0$ với một $x \in K$ nào đó, các điểm $t x \in K$ cho các giá trị tiến tới $\infty$. Vậy $\iota_K^* = \iota_{K^\circ}$, và theo @prop:prox-indicator-projection, @eq:prox-moreau-decomposition trở thành $v = P_K(v) + P_{K^\circ}(v)$. Đặt $p = P_K(v)$ và $q = v - p = P_{K^\circ}(v)$. Điều kiện góc tù @eq:cvxs-obtuse tại $p$, với các điểm $0$ và $2p$ của $K$, cho $\langle q, -p \rangle \le 0$ và $\langle q, p \rangle \le 0$. Vậy $\langle p, q \rangle = 0$.
2. Đặt $p = \operatorname{prox}_f(v)$ và $q = v - p = \operatorname{prox}_{f^*}(v)$. Theo @eq:prox-characterization, $q \in \partial f(p)$, nên bất đẳng thức Fenchel-Young @eq:cvxf-fenchel-young xảy ra dấu bằng: $f(p) + f^*(q) = \langle p, q \rangle$. Khi đó $M_f(v) + M_{f^*}(v) = f(p) + \frac12 \lVert q \rVert^2 + f^*(q) + \frac12 \lVert p \rVert^2 = \frac12 \lVert p + q \rVert^2 = \frac12 \lVert v \rVert^2$. Bước $f^*(q) + \frac12 \lVert v - q \rVert^2 = M_{f^*}(v)$ dùng việc $q = \operatorname{prox}_{f^*}(v)$.
3. Với $K = \{ x : x \ge 0 \}$ nón cực là $\{ y : y \le 0 \}$. Phân tích là $v = \max(v, 0) + \min(v, 0)$ theo từng phần tử, phần dương và phần âm, và hai phần này trực giao với nhau.
:::

::: solution exr:prox-point-paper
1. Bước này là @eq:prox-gradient với $F = f$, phần trơn bằng $0$ và $L = 1/\lambda_j$, nên @eq:prox-basic đúng với $L = 1/\lambda_j$. Như trong @exr:prox-gradient-rate-proof, $x = x_j$ cho thấy $f(x_{j+1}) \le f(x_j)$, và $x = x^*$ cho $\lambda_j (f(x_{j+1}) - f^*) \le \frac12 (\lVert x_j - x^* \rVert^2 - \lVert x_{j+1} - x^* \rVert^2)$. Cộng lại với $j < k$ và dùng $f(x_k) \le f(x_{j+1})$: $(\sum_{j<k} \lambda_j)(f(x_k) - f^*) \le \frac12 \lVert x_0 - x^* \rVert^2$. Vậy phương pháp hội tụ mỗi khi $\sum_j \lambda_j = \infty$, với các bước bất kỳ, lớn hay nhỏ.
2. Đặt $\hat x_{k+1} = \operatorname{prox}_{\lambda_k f}(x_k)$. Điểm cực tiểu $x^*$ là một điểm bất động của toán tử (@prop:prox-fixed-points), và toán tử này không giãn (@thm:prox-firmly-nonexpansive). Vậy $\lVert x_{k+1} - x^* \rVert \le \lVert x_{k+1} - \hat x_{k+1} \rVert + \lVert \hat x_{k+1} - x^* \rVert \le \varepsilon_k + \lVert x_k - x^* \rVert$. Bằng quy nạp $\lVert x_k - x^* \rVert \le \lVert x_0 - x^* \rVert + \sum_j \varepsilon_j$. Rockafellar đã chứng minh rằng các điểm lặp cũng hội tụ.
3. Phương pháp nhân tử của Chương 9. Một bước gần kề trên hàm đối ngẫu theo nhân tử $y$ là một phép cực tiểu hóa hàm Lagrange tăng cường theo $x$, tiếp theo là cập nhật $y$ thêm $\rho$ nhân với phần dư. Rockafellar đã trình bày chi tiết điều này trong một bài báo thứ hai cùng năm.
:::

::: solution exr:prox-lasso-counts
Với $\lambda = 0.1 \lambda_{\max}$, ISTA cần $602$ bước, ISTA với tìm kiếm quay lui cần $423$ (nó kết thúc với ước lượng $L = 2$), FISTA cần $139$ và FISTA với khởi động lại cần $80$ (`TestLassoCounts`). Với $0.05 \lambda_{\max}$ số bước của ISTA, FISTA và FISTA với khởi động lại là $880$, $155$ và $97$. Với $0.2 \lambda_{\max}$ chúng là $193$, $80$ và $58$. Ở đây một $\lambda$ lớn hơn làm mọi phương pháp nhanh hơn. Gần nghiệm, các phương pháp hội tụ tuyến tính với tốc độ do các cột của $A$ trên giá quyết định. Trong một phép tính với cùng dữ liệu, các giá có $23$, $25$ và $20$ phần tử, và trị riêng nhỏ nhất của $A_S^{\mathsf T} A_S$ trên giá $S$ là $0.030$, $0.028$ và $0.058$. Vậy trường hợp $0.2$ có điều kiện tốt nhất. Trường hợp $0.05$ chậm hơn $0.1$ với điều kiện tương tự, vì các điểm lặp cần nhiều bước hơn để tìm ra giá. FISTA với khởi động lại nhanh nhất trong cả ba trường hợp.
:::

::: solution exr:prox-consensus-rho
Cả hai phần dư giảm xuống dưới $10^{-6}$ sau $413$, $46$ và $109$ bước với $\rho = 0.1$, $1$ và $10$, và giới hạn $z$ khớp với nghiệm bình phương tối thiểu của $50$ phương trình xếp chồng tới sai số $10^{-12}$ (`TestConsensus`). Với $\rho = 0.1$ phần dư gốc là phần dư lớn hơn ở mọi bước từ bước $5$ tới cuối: hàm phạt yếu, các bản sao $x_i$ khớp với dữ liệu riêng của chúng, và chúng đồng thuận chậm. Với $\rho = 10$ phần dư đối ngẫu là phần dư lớn hơn ở tất cả các bước này: các bản sao đồng thuận ngay, nhưng $z$ di chuyển chậm về phía nghiệm khớp với dữ liệu. Lựa chọn $\rho = 1$ giữ hai phần dư cân bằng.
:::

::: solution exr:prox-lean-projicc
`Set.coe_projIcc` viết phép chiếu dưới dạng $\max(a, \min(b, x))$, và `abs_le` biến mục tiêu thành hai cận tuyến tính. Tách theo thứ tự của $x$ và $y$ để bỏ giá trị tuyệt đối ở vế phải. Sau đó mở `max` và `min` và để `linarith` đóng từng trường hợp.

```lean
import Mathlib

theorem prox_projIcc_nonexpansive (a b : ℝ) (h : a ≤ b) (x y : ℝ) :
    |(Set.projIcc a b h x : ℝ) - Set.projIcc a b h y| ≤ |x - y| := by
  rw [Set.coe_projIcc, Set.coe_projIcc, abs_le]
  rcases le_total x y with hxy | hxy <;>
  [rw [abs_of_nonpos (by linarith)]; rw [abs_of_nonneg (by linarith)]] <;>
  constructor <;> simp only [max_def, min_def] <;> split_ifs <;> linarith
```

Mathlib có sự kiện này dưới tên `Set.abs_projIcc_sub_projIcc`, và `LipschitzWith.projIcc` phát biểu nó như một cận Lipschitz với hằng số $1$.
:::
