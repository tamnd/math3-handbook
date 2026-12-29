---
title: "Giải thức và xấp xỉ Yosida"
source: content/C17-convex-analysis/05-monotone-operators/03-mxmn-resolvents.md
source_hash: "d0c361e1"
translator: agent
reviewed_by: ""
---

Trong @sec:mxmn-opening, bước ẩn cho phép quay là ánh xạ $(I + \lambda A)^{-1}$, và nó co các khoảng cách lại. Điều này có đúng với mọi $A$ đơn điệu không, và những ánh xạ nào xuất hiện theo cách này? Mục này trả lời cả hai câu hỏi. Sau đó, nó làm trơn một toán tử cực đại thành một ánh xạ Lipschitz.

## Giải thức

::: definition def:mxmn-resolvent (Giải thức) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A \colon H \rightrightarrows H$ và $\lambda > 0$. **Giải thức** của $A$ là toán tử $J_{\lambda A} = (I + \lambda A)^{-1}$, với đồ thị
$$ \operatorname{gra} J_{\lambda A} = \{ (x + \lambda u, x) : (x, u) \in \operatorname{gra} A \} . $$
*Giải thức phản xạ* là $R_{\lambda A} = 2 J_{\lambda A} - I$. Ta viết $J_A$ và $R_A$ khi $\lambda = 1$.
:::

Vậy $p \in J_{\lambda A} x$ có nghĩa là $x - p \in \lambda A p$. C4 định nghĩa các ánh xạ không giãn chặt trên $\mathbb{R}^n$ trong @def:prox-firmly-nonexpansive. Ta dùng cùng khái niệm đó trên $H$. Một ánh xạ $T \colon D \to H$ với $D \subseteq H$ là [[firmly-nonexpansive-map|không giãn chặt]] khi $\lVert T x - T y \rVert^2 \le \langle T x - T y, x - y \rangle$ với mọi $x, y \in D$. Đặt $p = T x - T y$ và $q = (x - y) - p$. Khi đó $\lVert x - y \rVert^2 = \lVert p \rVert^2 + 2 \langle p, q \rangle + \lVert q \rVert^2$ và $\langle p, x - y \rangle - \lVert p \rVert^2 = \langle p, q \rangle$. Vậy điều kiện này tương đương với mỗi điều kiện trong
$$ \lVert T x - T y \rVert^2 + \lVert (I - T) x - (I - T) y \rVert^2 \le \lVert x - y \rVert^2 , \qquad \lVert (2T - I) x - (2T - I) y \rVert \le \lVert x - y \rVert , $$ {#eq:mxmn-firm}
vì $\lVert p - q \rVert^2 = \lVert x - y \rVert^2 - 4 \langle p, q \rangle$. Một ánh xạ không giãn chặt là $1$-Lipschitz.

::: theorem thm:mxmn-resolvent (Các giải thức là không giãn chặt) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A \colon H \rightrightarrows H$ và $\lambda > 0$.

1. $A$ đơn điệu khi và chỉ khi $J_{\lambda A}$ đơn trị trên miền hữu hiệu của nó và không giãn chặt trên miền đó.
2. $A$ đơn điệu cực đại khi và chỉ khi, thêm vào đó, $\operatorname{dom} J_{\lambda A} = H$.
3. Mỗi ánh xạ không giãn chặt $T \colon H \to H$ bằng $J_A$ với đúng một toán tử đơn điệu cực đại $A$, đó là $A = T^{-1} - I$, với $\operatorname{gra} A = \{ (T x, x - T x) : x \in H \}$.
:::

::: proof
(1) Cho $(x, u), (y, v) \in \operatorname{gra} A$, và đặt $a = x + \lambda u$ và $b = y + \lambda v$. Vậy $x \in J_{\lambda A} a$ và $y \in J_{\lambda A} b$, và mọi cặp trong $\operatorname{gra} J_{\lambda A}$ đều có dạng này. Khi đó
$$ \langle x - y, (a - x) - (b - y) \rangle = \lambda \langle x - y, u - v \rangle . $$ {#eq:mxmn-resolvent-identity}
Nếu $A$ đơn điệu, thì vế trái không nhỏ hơn $0$, tức là $\lVert x - y \rVert^2 \le \langle x - y, a - b \rangle$. Với $a = b$, điều này cho $x = y$, nên $J_{\lambda A}$ đơn trị, và nó không giãn chặt. Ngược lại, nếu $J_{\lambda A}$ không giãn chặt, thì vế trái của @eq:mxmn-resolvent-identity không nhỏ hơn $0$, nên $A$ đơn điệu.

(2) $\operatorname{dom} J_{\lambda A} = \operatorname{ran}(I + \lambda A)$. Toán tử $\lambda A$ đơn điệu cực đại khi và chỉ khi $A$ đơn điệu cực đại, nên (2) là @thm:mxmn-minty áp dụng cho $\lambda A$.

(3) Cho $T$ không giãn chặt trên $H$, và cho $A$ có đồ thị $\{ (T x, x - T x) \}$. Khi đó $(I + A)(T x) \ni x$, nên $J_A x \ni T x$, và $\operatorname{gra} J_A = \{ (x, T x) \}$. Theo (1) áp dụng cho $J_A = T$, $A$ đơn điệu, và theo (2) nó cực đại. Nếu $J_B = T$ với một toán tử $B$ khác, thì $\operatorname{gra} B = \{ (p, x - p) : p = J_B x \}$ là cùng một tập.
:::

Vậy các toán tử đơn điệu cực đại trên $H$ và các ánh xạ không giãn chặt trên $H$ tương ứng một-một với nhau. Ánh xạ $(x, u) \mapsto (x + u, x)$ biến đồ thị này thành đồ thị kia. Ánh xạ $(x, u) \mapsto (x + u, x - u)$ bằng $\sqrt 2$ nhân với một phép đẳng cự tuyến tính của $H \times H$. Nó biến $\operatorname{gra} A$ thành đồ thị của $R_A$, một ánh xạ không giãn theo @eq:mxmn-firm. @fig:mxmn-graph cho thấy hai đồ thị đối với một toán tử trên $\mathbb{R}$.

::: figure fig:mxmn-graph {fig=c17-mxmn-graph width=0.9}
Bên trái: đồ thị của toán tử đơn điệu cực đại $A$ trên $\mathbb{R}$ với $A x = \{ x - 1 \}$ khi $x < 0$, $A 0 = [-1, 1]$ và $A x = \{ x + 1 \}$ khi $x > 0$. Bên phải: đồ thị của $J_A$, lấy từ các cặp $(x + u, x)$. Đoạn thẳng đứng trở thành phần nằm ngang của $J_A$ trên $[-1, 1]$, và độ dốc $1$ trở thành độ dốc $\frac12$.
:::

::: example ex:mxmn-rotation-resolvent (Phép quay)
Cho $A(x_1, x_2) = (-x_2, x_1)$ trên $\mathbb{R}^2$. Khi đó $I + \lambda A$ có ma trận với các hàng $(1, -\lambda)$ và $(\lambda, 1)$, và định thức $1 + \lambda^2$. Vậy $J_{\lambda A} x = (x_1 + \lambda x_2, x_2 - \lambda x_1)/(1 + \lambda^2)$, như trong @eq:mxmn-rotation-resolvent. Ta có $\lVert J_{\lambda A} x \rVert = \lVert x \rVert / \sqrt{1 + \lambda^2}$. Ngoài ra $\langle J_{\lambda A} x, x \rangle = \lVert x \rVert^2 / (1 + \lambda^2) = \lVert J_{\lambda A} x \rVert^2$, và $J_{\lambda A}$ tuyến tính, nên bất đẳng thức không giãn chặt là một đẳng thức với mọi $x, y$.
:::

::: example ex:mxmn-derivative (Đạo hàm với một điều kiện biên)
Cho $H = L^2(0, 1)$, $D = \{ u : u \text{ liên tục tuyệt đối trên } [0, 1], \ u' \in L^2, \ u(0) = 0 \}$ và $A u = u'$ trên $D$. Với $u \in D$, hàm $u^2$ liên tục tuyệt đối với $(u^2)' = 2 u u'$, nên @thm:ldiff-ftc cho $\langle A u, u \rangle = \int_0^1 u u' = \frac12 u(1)^2 \ge 0$. Vì $A$ tuyến tính, $A$ đơn điệu. Để giải $u + \lambda u' = f$ với $u(0) = 0$ và $f \in L^2$, đặt
$$ u(x) = \frac{1}{\lambda} \int_0^x e^{-(x - s)/\lambda} f(s) \, ds . $$
Khi đó $u = e^{-x/\lambda} F(x)/\lambda$ với $F(x) = \int_0^x e^{s/\lambda} f(s) \, ds$. Hàm $F$ liên tục tuyệt đối với $F' = e^{x/\lambda} f$ hầu khắp nơi theo @thm:ldiff-ftc, nên $u$ liên tục tuyệt đối với $u(0) = 0$ và $\lambda u' = -u + f$. Do đó $u' \in L^2$, $u \in D$, và $\operatorname{ran}(I + \lambda A) = H$. Theo @thm:mxmn-minty, $A$ đơn điệu cực đại, và $J_{\lambda A} f = u$. Khi thiếu điều kiện $u(0) = 0$, toán tử này không đơn điệu: hàm $u = 1 - x$ cho $\langle u', u \rangle = -\frac12$.
:::

Hàm dấu không có đoạn thẳng đứng cho thấy rằng phần (2) cần tính cực đại. Với nó, $I + A$ không nhận giá trị nào trong $[-1, 1]$, nên $J_A$ chỉ xác định ngoài $[-1, 1]$, và ở đó $J_A x = x - \operatorname{sign}(x)$.

## Xấp xỉ Yosida

Với $x \in \operatorname{dom} A$ và $A$ cực đại, tập $A x$ khác rỗng, đóng và lồi theo @prop:mxmn-closed-graph. Theo @thm:lsp-projection, nó có một phần tử duy nhất có chuẩn nhỏ nhất, và ta gọi phần tử đó là $A^0 x$.

::: definition def:mxmn-yosida (Xấp xỉ Yosida) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A$ đơn điệu cực đại và $\lambda > 0$. **Xấp xỉ Yosida** của $A$ là ánh xạ $A_\lambda = (I - J_{\lambda A})/\lambda$ từ $H$ vào $H$.
:::

::: proposition prop:mxmn-yosida (Các tính chất của xấp xỉ Yosida) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A$ đơn điệu cực đại, $\lambda > 0$ và $x, y \in H$.

1. $A_\lambda x \in A(J_{\lambda A} x)$.
2. $\langle A_\lambda x - A_\lambda y, x - y \rangle \ge \lambda \lVert A_\lambda x - A_\lambda y \rVert^2$. Vậy $A_\lambda$ đơn điệu và $(1/\lambda)$-Lipschitz.
3. $\lVert A_\lambda x \rVert \le \lVert u \rVert$ với mọi $u \in A x$. Vậy $\lVert A_\lambda x \rVert \le \lVert A^0 x \rVert$ với $x \in \operatorname{dom} A$.
:::

::: proof
Viết $p = J_{\lambda A} x$ và $q = J_{\lambda A} y$. (1) Theo định nghĩa, $x - p \in \lambda A p$, tức là $A_\lambda x \in A p$.

(2) Ánh xạ $I - J_{\lambda A}$ không giãn chặt theo @eq:mxmn-firm, vì dạng thứ nhất của @eq:mxmn-firm đối xứng theo $T$ và $I - T$. Vậy $\lVert \lambda (A_\lambda x - A_\lambda y) \rVert^2 \le \langle \lambda (A_\lambda x - A_\lambda y), x - y \rangle$. Chia cho $\lambda$. Khi đó bất đẳng thức Cauchy-Schwarz cho $\lambda \lVert A_\lambda x - A_\lambda y \rVert \le \lVert x - y \rVert$.

(3) Cho $u \in A x$. Tính đơn điệu trên các cặp $(p, A_\lambda x)$ và $(x, u)$ cho $\langle p - x, A_\lambda x - u \rangle \ge 0$. Vì $p - x = -\lambda A_\lambda x$, điều này có nghĩa là $\lambda \lVert A_\lambda x \rVert^2 \le \lambda \langle A_\lambda x, u \rangle \le \lambda \lVert A_\lambda x \rVert \lVert u \rVert$.
:::

Với $x \notin \operatorname{dom} A$, phần (3) không cho gì, và định lý sau đây chứng tỏ rằng khi đó $\lVert A_\lambda x \rVert$ tăng không bị chặn.

::: example ex:mxmn-yosida-sign (Hàm dấu)
Cho $A = \partial \lvert \cdot \rvert$ trên $\mathbb{R}$. Phương trình $x \in p + \lambda A p$ có nghiệm $p = x - \lambda$ khi $x > \lambda$, $p = 0$ khi $\lvert x \rvert \le \lambda$, và $p = x + \lambda$ khi $x < -\lambda$. Vậy $J_{\lambda A}$ là [[soft-thresholding|ngưỡng mềm]] của @prop:prox-soft-thresholding, và $A_\lambda x = \max(-1, \min(1, x / \lambda))$. Khi $\lambda \downarrow 0$, $A_\lambda x \to \operatorname{sign}(x)$ với $x \ne 0$, và $A_\lambda 0 = 0 = A^0 0$. Với phép quay, $A_\lambda x = (x - J_{\lambda A} x)/\lambda = (\lambda x + A x)/(1 + \lambda^2)$, và biểu thức này dần tới $A x$. @fig:mxmn-yosida cho thấy $A_\lambda$ với ba giá trị của $\lambda$.
:::

::: figure fig:mxmn-yosida {fig=c17-mxmn-yosida width=0.75}
Đồ thị của $\partial \lvert \cdot \rvert$ (màu đen, với đoạn thẳng đứng tại $0$) và của các xấp xỉ Yosida $A_\lambda x = \max(-1, \min(1, x/\lambda))$ của nó với $\lambda = 1, 0.5, 0.25$. Mỗi $A_\lambda$ là $(1/\lambda)$-Lipschitz, và các đồ thị này tiến gần tới đồ thị của $A$ khi $\lambda$ giảm.
:::

::: theorem thm:mxmn-yosida-limit (Giới hạn khi tham số dần tới không) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A$ đơn điệu cực đại, và cho $C$ là bao lồi đóng của $\operatorname{dom} A$.

1. Với $x \in \operatorname{dom} A$, $A_\lambda x \to A^0 x$ theo chuẩn khi $\lambda \downarrow 0$.
2. Với $x \notin \operatorname{dom} A$, $\lVert A_\lambda x \rVert \to \infty$ khi $\lambda \downarrow 0$.
3. Với mọi $x \in H$, $J_{\lambda A} x \to P_C x$ khi $\lambda \downarrow 0$. Nói riêng, bao đóng của $\operatorname{dom} A$ bằng $C$, nên nó lồi.
:::

::: proof
(1) Cho $x \in \operatorname{dom} A$ và $\lambda_n \downarrow 0$. Đặt $v_n = A_{\lambda_n} x$. Theo @prop:mxmn-yosida, $\lVert v_n \rVert \le \lVert A^0 x \rVert$, nên $\lVert J_{\lambda_n A} x - x \rVert = \lambda_n \lVert v_n \rVert \to 0$. Lấy một dãy con với $v_{n_k} \rightharpoonup v$, theo @thm:wtop-reflexive-ball (mọi không gian Hilbert đều phản xạ, @sec:refl-reflexive). Các cặp $(J_{\lambda_{n_k} A} x, v_{n_k})$ nằm trong $\operatorname{gra} A$, các tọa độ thứ nhất dần tới $x$ theo chuẩn, và @prop:mxmn-closed-graph cho $v \in A x$. Chuẩn là nửa liên tục dưới yếu (@prop:lcvf-weak-lsc), nên $\lVert v \rVert \le \liminf \lVert v_{n_k} \rVert \le \lVert A^0 x \rVert$. Vì phần tử có chuẩn nhỏ nhất là duy nhất, $v = A^0 x$. Mọi dãy con của $(v_n)$ đều có một dãy con hội tụ yếu tới $A^0 x$, nên $v_n \rightharpoonup A^0 x$. Bây giờ
$$ \lVert v_n - A^0 x \rVert^2 = \lVert v_n \rVert^2 - 2 \langle v_n, A^0 x \rangle + \lVert A^0 x \rVert^2 \le 2 \lVert A^0 x \rVert^2 - 2 \langle v_n, A^0 x \rangle \to 0 . $$

(2) Nếu $\lVert A_{\lambda_n} x \rVert \le M$ dọc theo một dãy $\lambda_n \downarrow 0$ nào đó, thì lập luận của (1) cho một điểm tụ yếu $v$ với $v \in A x$. Vậy $x \in \operatorname{dom} A$.

(3) Cố định $x$, viết $p = J_{\lambda A} x$, và cho $(a, b) \in \operatorname{gra} A$. Tính đơn điệu trên $(p, (x - p)/\lambda)$ và $(a, b)$ cho $\langle p - a, x - p - \lambda b \rangle \ge 0$. Viết lại bất đẳng thức này thành
$$ \lVert p \rVert^2 \le \langle p - a, x \rangle + \langle a, p \rangle - \lambda \langle p - a, b \rangle . $$ {#eq:mxmn-yosida-three}
Cũng bất đẳng thức đó cho $\lVert p - a \rVert^2 \le \langle p - a, x - a - \lambda b \rangle$, nên $\lVert p - a \rVert \le \lVert x - a \rVert + \lambda \lVert b \rVert$. Do đó $p$ bị chặn với $\lambda \le 1$. Cho $\lambda_n \downarrow 0$, đặt $p_n = J_{\lambda_n A} x$, và với $a \in H$ định nghĩa
$$ \varphi_n(a) = \lVert p_n \rVert^2 - \langle p_n, x \rangle - \langle a, p_n \rangle + \langle a, x \rangle . $$ {#eq:mxmn-yosida-phi}
Số hạng cuối của @eq:mxmn-yosida-three dần tới $0$, nên $\limsup_n \varphi_n(a) \le 0$ với $a \in \operatorname{dom} A$. Mỗi $\varphi_n$ là afin, nên tập các $a$ với $\limsup_n \varphi_n(a) \le 0$ là lồi. Với $K = \sup_n \lVert p_n \rVert + \lVert x \rVert$, mỗi $\varphi_n$ là $K$-Lipschitz, nên tập này đóng. Do đó $\limsup_n \varphi_n(a) \le 0$ với mọi $a \in C$.

Chuyển sang một dãy con với $p_n \rightharpoonup q$, theo @thm:wtop-reflexive-ball. Mỗi $p_n$ nằm trong $\operatorname{dom} A \subseteq C$, và $C$ đóng yếu theo @thm:wtop-mazur, nên $q \in C$. Khai triển bình phương:
$$ \lVert p_n - q \rVert^2 = \varphi_n(q) + \langle p_n - q, x - q \rangle . $$
Số hạng cuối dần tới $0$, và $\limsup_n \varphi_n(q) \le 0$. Vậy $p_n \to q$ theo chuẩn. Khi đó $\varphi_n(a) \to \lVert q \rVert^2 - \langle q, x \rangle - \langle a, q \rangle + \langle a, x \rangle = \langle x - q, a - q \rangle$, nên $\langle x - q, a - q \rangle \le 0$ với mọi $a \in C$. Theo @thm:lsp-projection, $q = P_C x$. Mọi dãy $\lambda_n \downarrow 0$ đều có một dãy con mà dọc theo nó $J_{\lambda_n A} x \to P_C x$, nên $J_{\lambda A} x \to P_C x$. Với $x \in C$, điều này cho thấy $x$ là giới hạn theo chuẩn của các điểm thuộc $\operatorname{dom} A$. Vậy $C$ được chứa trong bao đóng của $\operatorname{dom} A$, và bao đóng này được chứa trong $C$.
:::

Khi thiếu tính cực đại, bao đóng của miền hữu hiệu có thể không lồi. Trên $\mathbb{R}$, toán tử với $\operatorname{gra} A = \{ (0, 0), (1, 0) \}$ đơn điệu và không cực đại, và $\operatorname{dom} A = \{ 0, 1 \}$. Mọi mở rộng cực đại đều có miền hữu hiệu mà bao đóng là một khoảng chứa $[0, 1]$.

::: check chk:mxmn-resolvents
1. Với $A = N_C$ và $C$ khác rỗng, đóng và lồi, $J_{\lambda A}$ là gì? $A_\lambda x$ là gì?
2. Cho $A x = \{ 2 x \}$ trên $\mathbb{R}$. Tính $J_{\lambda A}$ và $A_\lambda$, và kiểm tra phần (2) của @prop:mxmn-yosida.
3. Trong @ex:mxmn-derivative, tính $J_{\lambda A} f$ với $f \equiv 1$.
:::
