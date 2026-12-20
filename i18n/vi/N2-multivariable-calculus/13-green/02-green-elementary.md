---
title: Miền sơ cấp
source: content/N2-multivariable-calculus/13-green/02-green-elementary.md
source_hash: "162b22d3"
translator: agent
reviewed_by: ""
---

Hình chữ nhật là miền đơn giản nhất, nhưng một hình tròn, một tam giác và phần lớn các miền đáng quan tâm không phải là hình chữ nhật. Trong Chương 10, ta đã lấy tích phân trên các miền nằm giữa hai đồ thị, hoặc đồ thị trên trục $x$ hoặc đồ thị trên trục $y$. Chứng minh của mục trước dùng được cho một miền thuộc cả hai loại.

::: definition def:elementary-region (Miền sơ cấp)
Một tập $D \subseteq \mathbb{R}^2$ là một **miền sơ cấp** nếu nó có ba tính chất dưới đây.

1. $D = \{ (x, y) : a \le x \le b, \ \varphi_1(x) \le y \le \varphi_2(x) \}$ với các hàm liên tục $\varphi_1 \le \varphi_2$ trên $[a, b]$.
2. $D = \{ (x, y) : c \le y \le d, \ \psi_1(y) \le x \le \psi_2(y) \}$ với các hàm liên tục $\psi_1 \le \psi_2$ trên $[c, d]$.
3. Biên của $D$ là một đường cong đóng $C^1$ từng khúc.
:::

::: lean def:elementary-region
:::

Một hình tròn, một tam giác, một hình chữ nhật và miền nằm giữa đồ thị của $y = x^2$ và $y = x$ với $0 \le x \le 1$ là các miền sơ cấp. @fig:green-elementary cho thấy miền cuối cùng được mô tả theo cả hai cách. Một hình vành khăn không phải là miền sơ cấp, vì một đường thẳng đứng đi qua lỗ của nó cắt nó theo hai đoạn thẳng.

::: figure fig:green-elementary {fig=n2-green-elementary width=0.95}
Miền $D$ nằm giữa $y = x^2$ và $y = x$ với $0 \le x \le 1$, được mô tả theo hai cách. Ở bên trái, nó là miền nằm giữa đồ thị của $\varphi_1(x) = x^2$ và $\varphi_2(x) = x$, được cắt bởi các dải đứng. Ở bên phải, nó là miền nằm giữa đồ thị của $\psi_1(y) = y$ và $\psi_2(y) = \sqrt{y}$ trên trục $y$, được cắt bởi các dải ngang. Trong cả hai hình, biên chạy ngược chiều kim đồng hồ.
:::

::: theorem thm:green-elementary (Định lý Green cho miền sơ cấp)
Cho $D$ là một miền sơ cấp, cho $U$ là một tập mở chứa $D$, và cho $\mathbf{F} = (P, Q)$ là một trường vectơ thuộc lớp $C^1$ trên $U$. Khi đó
$$ \int_{\partial D} P \, dx + Q \, dy = \iint_D \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dA . $$
:::

::: proof
Như với hình chữ nhật, ta chứng minh hai công thức của @eq:green-two-halves với $D$ thay cho $R$.

Ta dùng cách mô tả thứ nhất của $D$ cho tích phân của $P \, dx$. Biên định hướng dương gồm bốn khúc. Trước hết là đồ thị $C_1$ của $\varphi_1$ từ trái sang phải và đoạn thẳng $C_2$ trên đường thẳng $x = b$ đi lên. Rồi đến đồ thị $C_3$ của $\varphi_2$ từ phải sang trái và đoạn thẳng $C_4$ trên đường thẳng $x = a$ đi xuống. Một đoạn thẳng có thể chỉ là một điểm, như tại cả hai đầu trong @fig:green-elementary, và khi đó nó không đóng góp gì. Trên $C_2$ và $C_4$, tọa độ $x$ không đổi, nên chúng cho 0.

Cho $(x(t), y(t))$ với $\alpha \le t \le \beta$ là một phép tham số hóa $C^1$ từng khúc của $C_1$, với $x(\alpha) = a$ và $x(\beta) = b$. Các điểm nằm trên đồ thị của $\varphi_1$, nên $y(t) = \varphi_1(x(t))$. Hàm $g(u) = P(u, \varphi_1(u))$ liên tục trên $[a, b]$. Quy tắc đổi biến của N1 (@thm:substitution), áp dụng trên mỗi khúc mà ở đó phép tham số hóa thuộc lớp $C^1$, cho
$$ \int_{C_1} P \, dx = \int_\alpha^\beta g(x(t)) \, x'(t) \, dt = \int_a^b P(u, \varphi_1(u)) \, du . $$
Tương tự, $C_3$ chạy từ $u = b$ đến $u = a$ và cho $-\int_a^b P(u, \varphi_2(u)) \, du$. Với mỗi $u$, định lý cơ bản của giải tích theo $y$ cho $P(u, \varphi_2(u)) - P(u, \varphi_1(u)) = \int_{\varphi_1(u)}^{\varphi_2(u)} \partial P / \partial y \, (u, y) \, dy$. Vậy theo định lý Fubini cho một miền (@thm:fubini-region)
$$ \int_{\partial D} P \, dx = -\int_a^b \int_{\varphi_1(u)}^{\varphi_2(u)} \frac{\partial P}{\partial y}(u, y) \, dy \, du = -\iint_D \frac{\partial P}{\partial y} \, dA . $$

Với tích phân của $Q \, dy$, ta dùng cách mô tả thứ hai. Bây giờ biên gồm đồ thị của $\psi_2$ đi lên, một đoạn thẳng nằm ngang tại $y = d$, đồ thị của $\psi_1$ đi xuống và một đoạn thẳng nằm ngang tại $y = c$. Đây là cùng một đường cong đóng với cùng chiều, chỉ được cắt thành các khúc khác, nên tích phân đường không đổi. Các đoạn thẳng nằm ngang cho 0 với $\int Q \, dy$, và phép tính ở trên với $x$ và $y$ đổi chỗ cho
$$ \int_{\partial D} Q \, dy = \int_c^d \big( Q(\psi_2(v), v) - Q(\psi_1(v), v) \big) \, dv = \iint_D \frac{\partial Q}{\partial x} \, dA . $$
Tổng của hai công thức là định lý.
:::

Điều kiện thứ ba của @def:elementary-region làm cho tích phân đường trên $\partial D$ tồn tại. Chứng minh chỉ dùng tính liên tục của $\varphi_1$ và $\varphi_2$, chứ không dùng đạo hàm của chúng. Điều này quan trọng với một hình tròn: nửa đường tròn dưới là đồ thị của $-\sqrt{r^2 - x^2}$, hàm này không có đạo hàm tại $x = \pm r$, nhưng bản thân đường tròn là một đường cong $C^1$.

::: example ex:green-parabola-region (Một miền nằm giữa hai đồ thị)
Cho $D$ là miền của @fig:green-elementary và $\mathbf{F} = (xy, x^2)$. Khi đó $\operatorname{curl} \mathbf{F} = 2x - x = x$, và
$$ \iint_D x \, dA = \int_0^1 \int_{x^2}^{x} x \, dy \, dx = \int_0^1 (x^2 - x^3) \, dx = \frac{1}{3} - \frac{1}{4} = \frac{1}{12} . $$
Để kiểm tra, ta tính tích phân đường. Trên đường cong dưới $(t, t^2)$ với $0 \le t \le 1$, ta có $dx = dt$ và $dy = 2t \, dt$, nên nó cho $\int_0^1 (t^3 + 2t^3) \, dt = 3/4$. Đường cong trên là $(t, t)$, chạy từ $t = 1$ đến $t = 0$. Nó cho $\int_1^0 (t^2 + t^2) \, dt = -2/3$. Tổng là $3/4 - 2/3 = 1/12$.
:::

::: example ex:green-triangle (Một tích phân đường quanh một tam giác)
Cho $T$ là tam giác có các đỉnh $(0, 0)$, $(1, 0)$ và $(0, 1)$, với biên ngược chiều kim đồng hồ. Để tính trực tiếp $\int_{\partial T} (x + y^2) \, dx + (3x + \sin y) \, dy$, ta cần ba tích phân. Theo định lý Green, nó bằng
$$ \iint_T (3 - 2y) \, dA = 3 \cdot \frac{1}{2} - 2 \int_0^1 \int_0^{1 - x} y \, dy \, dx = \frac{3}{2} - \int_0^1 (1 - x)^2 \, dx = \frac{3}{2} - \frac{1}{3} = \frac{7}{6} . $$
Số hạng $\sin y$ không có tác dụng gì, vì đạo hàm riêng của nó theo $x$ bằng 0.
:::

::: check chk:green-elementary
1. Mô tả hình tròn đóng bán kính 2 quanh gốc tọa độ theo hai cách của @def:elementary-region.
2. Dùng định lý Green để tính $\int_{\partial D} y^3 \, dx - x^3 \, dy$ với hình tròn đơn vị $D$.
:::
