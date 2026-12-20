---
title: Định lý hàm ẩn
source: content/N3-real-analysis/11-banach-derivatives/07-bder-implicit.md
source_hash: "f44b36db"
translator: agent
reviewed_by: ""
---

Một phương trình $F(x, y) = 0$ với một tham số $x$ thường có một nghiệm $y$ chuyển động theo $x$. Định lý hàm ẩn cho biết khi nào các nghiệm gần một nghiệm đã biết tạo thành đồ thị của một ánh xạ lớp $C^1$ $y = g(x)$. Trong mục này $X$, $Y$ và $Z$ là các không gian Banach, và $X \times Y$ có chuẩn $\max(\lVert x \rVert, \lVert y \rVert)$, làm cho nó thành một không gian Banach.

## Đạo hàm riêng

Cho $W \subseteq X \times Y$ mở, và cho $F \colon W \to Z$. Các [đạo hàm riêng]{.idx} của $F$ tại $(x, y)$ là đạo hàm của các ánh xạ $x' \mapsto F(x', y)$ và $y' \mapsto F(x, y')$ tại $x$ và tại $y$. Ta viết chúng là $D_1 F(x, y) \in L(X, Z)$ và $D_2 F(x, y) \in L(Y, Z)$. Nếu $F$ khả vi tại $(x, y)$, thì quy tắc dây chuyền với các ánh xạ $h \mapsto (x + h, y)$ và $k \mapsto (x, y + k)$ cho
$$ DF(x, y)(h, k) = D_1 F(x, y) h + D_2 F(x, y) k . $$ {#eq:bder-partials}
Nếu $F$ thuộc lớp $C^1$, thì $D_1 F$ và $D_2 F$ liên tục trên $W$.

## Định lý

::: theorem thm:bder-implicit-function (Định lý hàm ẩn)
Cho $W \subseteq X \times Y$ mở, cho $F \colon W \to Z$ là một ánh xạ lớp $C^1$, và cho $(a, b) \in W$ với $F(a, b) = 0$. Cho $D_2 F(a, b) \in L(Y, Z)$ khả nghịch. Khi đó có các tập mở $U_0 \ni a$ trong $X$ và $W_0 \ni (a, b)$ trong $X \times Y$, và một ánh xạ lớp $C^1$ $g \colon U_0 \to Y$ với $g(a) = b$, sao cho với $(x, y) \in W_0$
$$ F(x, y) = 0 \iff x \in U_0 \text{ và } y = g(x) . $$
Đạo hàm của $g$ là
$$ Dg(x) = -D_2 F(x, g(x))^{-1} D_1 F(x, g(x)) . $$ {#eq:bder-implicit-derivative}
:::

::: proof
Đặt $\Phi(x, y) = (x, F(x, y))$ từ $W$ vào $X \times Z$. Ánh xạ này thuộc lớp $C^1$, và theo @eq:bder-partials
$$ D\Phi(a, b)(h, k) = \big( h, \; D_1 F(a, b) h + D_2 F(a, b) k \big) . $$
Ánh xạ này có nghịch đảo bị chặn $(u, w) \mapsto \big( u, \; D_2 F(a, b)^{-1}(w - D_1 F(a, b) u) \big)$. Theo @thm:bder-inverse-function, $\Phi$ có một nghịch đảo địa phương $\Psi \colon V_0 \to W_0$ tại $(a, b)$, trong đó $V_0$ là một tập mở chứa $\Phi(a, b) = (a, 0)$. Ánh xạ $\Phi$ giữ nguyên tọa độ thứ nhất, nên $\Psi$ cũng vậy: $\Psi(x, z) = (x, \psi(x, z))$ với một ánh xạ lớp $C^1$ $\psi$.

Đặt $U_0 = \{ x \in X : (x, 0) \in V_0 \}$. Tập này mở, chứa $a$, và ta đặt $g(x) = \psi(x, 0)$. Khi đó $g$ thuộc lớp $C^1$ và $g(a) = b$. Với $(x, y) \in W_0$, $F(x, y) = 0$ có nghĩa là $\Phi(x, y) = (x, 0)$. Vì $\Phi$ là một song ánh từ $W_0$ lên $V_0$ với ánh xạ ngược $\Psi$, điều này đúng khi và chỉ khi $(x, 0) \in V_0$ và $(x, y) = \Psi(x, 0)$, tức là khi $x \in U_0$ và $y = g(x)$.

Tập các toán tử khả nghịch là mở (@prop:bder-inverse-operators), và $x \mapsto D_2 F(x, g(x))$ liên tục. Vậy, sau khi thu nhỏ $U_0$, $D_2 F(x, g(x))$ khả nghịch với $x \in U_0$. Quy tắc dây chuyền áp dụng cho $F(x, g(x)) = 0$ cho $D_1 F(x, g(x)) + D_2 F(x, g(x)) \, Dg(x) = 0$, đó chính là @eq:bder-implicit-derivative.
:::

::: lean thm:bder-implicit-function
:::

Công thức cho $Dg$ là điều ta nhận được khi lấy đạo hàm $F(x, g(x)) = 0$ và giải ra $Dg$. Định lý bảo đảm rằng $g$ tồn tại và thuộc lớp $C^1$, nên phép tính đó là hợp lệ. Với đường tròn đơn vị $F(x, y) = x^2 + y^2 - 1$, công thức cho $g'(x) = -x/y$. @fig:bder-implicit cho thấy hai trường hợp của giả thiết.

::: figure fig:bder-implicit {fig=n3-bder-implicit width=0.5}
Đường tròn $x^2 + y^2 = 1$. Trong hình hộp tô bóng quanh $(0.6, 0.8)$, nơi $D_2 F = 2y = 1.6$, đường tròn là đồ thị của $g(x) = \sqrt{1 - x^2}$ với $g'(0.6) = -0.75$. Trong mỗi hình hộp quanh $(1, 0)$, nét đứt, nơi $D_2 F = 0$, đường tròn có hai điểm phía trên mỗi $x < 1$ và không có điểm nào phía trên $x > 1$.
:::

## Nghiệm của đa thức

::: example ex:bder-polynomial-roots (Các nghiệm chuyển động trơn)
Cho $p_c(x) = x^n + c_{n-1} x^{n-1} + \cdots + c_1 x + c_0$ với các hệ số $c = (c_0, \dots, c_{n-1}) \in \mathbb{R}^n$, và đặt $F(c, x) = p_c(x)$. Cho $x_0$ là một nghiệm đơn của $p_{c^0}$, nên $p_{c^0}'(x_0) \ne 0$. Khi đó $D_2 F(c^0, x_0) = p_{c^0}'(x_0)$ khả nghịch. Theo @thm:bder-implicit-function, với $c$ gần $c^0$, đa thức $p_c$ có đúng một nghiệm $x(c)$ gần $x_0$, và $x(c)$ là một hàm lớp $C^1$ của $c$ với
$$ \frac{\partial x}{\partial c_j} = -\frac{x^j}{p_c'(x)} . $$
@fig:bder-roots-move cho thấy các nghiệm của $x^3 - 3x + c$ như các hàm của một hệ số $c$, với $dx/dc = -1/(3x^2 - 3)$.
:::

::: figure fig:bder-roots-move {fig=n3-bder-roots-move width=0.6}
Các nghiệm thực của $x^3 - 3x + c = 0$, tức là đường cong $c = 3x - x^3$ vẽ với $c$ nằm ngang. Với $|c| < 2$ có ba nghiệm đơn, mỗi nghiệm là một hàm lớp $C^1$ của $c$. Tại $c = 1$ chúng là $-1.879$, $0.347$ và $1.532$. Tại $c = \pm 2$, hai nghiệm gặp nhau thành một nghiệm kép, đạo hàm $3x^2 - 3$ bằng không, và tiếp tuyến thẳng đứng.
:::

Cùng lập luận đó dùng được cho các nghiệm phức của đa thức phức, với $\mathbb{C} = \mathbb{R}^2$. Một nghiệm đơn chuyển động trơn, còn một nghiệm kép có thể tách thành hai nghiệm với tốc độ vô hạn, như tại $c = \pm 2$.

## Một tham số trong phương trình tích phân

Đặt $G(x, s) = s(1 - x)$ với $s \le x$ và $G(x, s) = x(1 - s)$ với $s \ge x$, và đặt $(K v)(x) = \int_0^1 G(x, s) v(s) \, ds$ trên $C[0, 1]$. Với mỗi $v \in C[0, 1]$, hàm $u = K v$ là nghiệm của $-u'' = v$ với $u(0) = u(1) = 0$. Toán tử $K$ bị chặn, với $\lVert K \rVert = \max_x \int_0^1 G(x, s) \, ds = \max_x x(1 - x)/2 = 1/8$.

::: example ex:bder-integral-equation (Một nhánh nghiệm)
Xét bài toán biên $-u'' = \lambda e^u$, $u(0) = u(1) = 0$, với một tham số $\lambda \in \mathbb{R}$. Dưới dạng tích phân, nó là $F(\lambda, u) = 0$, trong đó
$$ F(\lambda, u) = u - \lambda K(e^u) $$
từ $\mathbb{R} \times C[0, 1]$ vào $C[0, 1]$. Ánh xạ $u \mapsto e^u$ thuộc lớp $C^1$ theo @prop:bder-superposition, nên $F$ thuộc lớp $C^1$, với $D_2 F(\lambda, u) k = k - \lambda K(e^u k)$. Tại $(0, 0)$ ta có $F = 0$ và $D_2 F(0, 0) = I$. Theo @thm:bder-implicit-function, có một nhánh nghiệm lớp $C^1$ $\lambda \mapsto u_\lambda$ với $|\lambda|$ nhỏ, với $u_0 = 0$. Theo @eq:bder-implicit-derivative, vận tốc của nó tại $0$ là
$$ \frac{d u_\lambda}{d\lambda} \Big|_{\lambda = 0} = -I^{-1} \big( -K(e^0) \big) = K 1 = \frac{x (1 - x)}{2} . $$
Với $\lambda = 1$, phỏng đoán bậc nhất $u_1 \approx x(1 - x)/2$ có giá trị lớn nhất $0.125$, và nghiệm tìm được trong @sec:bder-newton có giá trị lớn nhất $0.1405$.
:::

Nhánh tiếp tục chừng nào $D_2 F(\lambda, u_\lambda)$ còn khả nghịch. Nó dừng tại $\lambda \approx 3.5138$, nơi nhánh quay ngược lại. Với $0 < \lambda < 3.5138$ bài toán có hai nghiệm, và với $\lambda > 3.5138$ nó không có nghiệm nào. Với $\lambda = 1$, nguyên lý ánh xạ co tìm trực tiếp nghiệm dưới (@exr:bder-bratu-contraction).

::: check chk:bder-implicit
1. Đặt $F(x, y) = y^3 + y - x$ trên $\mathbb{R}^2$. Chứng minh rằng các nghiệm tạo thành đồ thị của một hàm lớp $C^1$ $y = g(x)$ trên toàn bộ $\mathbb{R}$, và tính $g'(0)$.
2. @thm:bder-implicit-function không áp dụng được ở đâu đối với $F(x, y) = y^2 - x^3$ tại điểm $(0, 0)$? Tập nghiệm gần $(0, 0)$ có phải là một đồ thị trên trục $x$ không?
3. Tính $dx/dc$ tại $c = 1$ cho nghiệm $x = 0.347$ của $x^3 - 3x + c$.
:::
