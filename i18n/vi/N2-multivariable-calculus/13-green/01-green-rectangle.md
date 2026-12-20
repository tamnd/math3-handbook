---
title: Định lý Green cho hình chữ nhật
source: content/N2-multivariable-calculus/13-green/01-green-rectangle.md
source_hash: "36011d03"
translator: agent
reviewed_by: ""
---

Trong chương này, một trường vectơ trong mặt phẳng là một ánh xạ $\mathbf{F} = (P, Q)$ từ một tập mở $U \subseteq \mathbb{R}^2$ vào $\mathbb{R}^2$. Ta nhắc lại tích phân đường của Chương 12. Nếu $\boldsymbol{\gamma}(t) = (x(t), y(t))$ với $a \le t \le b$ là một đường cong $C^1$ từng khúc trong $U$ và $\mathbf{F}$ liên tục, thì
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}} P \, dx + Q \, dy = \int_a^b \big( P(\boldsymbol{\gamma}(t)) \, x'(t) + Q(\boldsymbol{\gamma}(t)) \, y'(t) \big) \, dt . $$ {#eq:green-line-integral}
Theo @thm:line-integral-reparametrization, số này không đổi qua một phép tham số hóa lại giữ chiều, và nó đổi dấu khi ta chạy đường cong theo chiều ngược lại. Một đường cong gồm nhiều khúc có tích phân bằng tổng các tích phân trên các khúc. Ta cũng viết $\int_{\boldsymbol{\gamma}} P \, dx$ cho tích phân với $Q = 0$, và $\int_{\boldsymbol{\gamma}} Q \, dy$ cho tích phân với $P = 0$.

## Định hướng của biên

Biên của một khoảng $[a, b]$ là cặp điểm $a$ và $b$, và định lý cơ bản của giải tích gán cho chúng các dấu $+$ và $-$. Biên của một miền của mặt phẳng là một đường cong, và dấu trở thành một chiều trên đường cong.

::: definition def:positively-oriented-boundary (Biên định hướng dương)
Cho $D \subseteq \mathbb{R}^2$ là một tập đóng và bị chặn có biên là hợp của hữu hạn đường cong đóng $C^1$ từng khúc không cắt nhau. Một chiều trên mỗi đường cong này là một **biên định hướng dương** của $D$ nếu $D$ nằm bên trái của mỗi đường cong. Nghĩa là, tại mỗi điểm $\mathbf{p}$ của một đường cong mà tại đó vận tốc $\mathbf{v}$ của nó tồn tại và khác $\mathbf{0}$, các điểm $\mathbf{p} + s(-v_2, v_1)$ nằm trong $D$ với mọi $s > 0$ đủ nhỏ. Ta viết $\partial D$ cho biên với chiều này, và $\int_{\partial D}$ cho tổng các tích phân đường trên các đường cong của nó.
:::

Vectơ $(-v_2, v_1)$ là $\mathbf{v}$ quay một phần tư vòng ngược chiều kim đồng hồ. Vậy nếu bạn đi dọc theo một biên định hướng dương, miền nằm ở phía tay trái của bạn. Với một hình tròn, điều này nghĩa là đường tròn chạy ngược chiều kim đồng hồ. Với một hình vành khăn, đường tròn ngoài chạy ngược chiều kim đồng hồ và đường tròn trong chạy theo chiều kim đồng hồ, như ta thấy trong @sec:green-pieces.

Với hình chữ nhật $R = [a, b] \times [c, d]$, biên định hướng dương có bốn cạnh:

1. cạnh dưới từ $(a, c)$ đến $(b, c)$;
2. cạnh phải từ $(b, c)$ đến $(b, d)$;
3. cạnh trên từ $(b, d)$ đến $(a, d)$;
4. cạnh trái từ $(a, d)$ đến $(a, c)$.

## Rot vô hướng

::: definition def:scalar-curl (Rot vô hướng)
Cho $\mathbf{F} = (P, Q)$ là một trường vectơ thuộc lớp $C^1$ trên một tập mở $U \subseteq \mathbb{R}^2$. **Rot vô hướng** của $\mathbf{F}$ là hàm
$$ \operatorname{curl} \mathbf{F} = \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \quad \text{trên } U . $$
:::

Với $\mathbf{F} = (-y, x)$, ta được $\operatorname{curl} \mathbf{F} = 1 - (-1) = 2$. Trường này quay quanh gốc tọa độ ngược chiều kim đồng hồ. Với một trường gradient $\mathbf{F} = \nabla f$ với $f$ thuộc lớp $C^2$, ta được $\operatorname{curl} \mathbf{F} = f_{yx} - f_{xy} = 0$ theo tính đối xứng của các đạo hàm cấp hai. Trong @sec:green-flux, ta thấy rằng rot vô hướng đo mức độ trường quay quanh mỗi điểm.

## Định lý cho hình chữ nhật

::: theorem thm:green-rectangle (Định lý Green cho hình chữ nhật)
Cho $R = [a, b] \times [c, d]$, cho $U$ là một tập mở chứa $R$, và cho $\mathbf{F} = (P, Q)$ là một trường vectơ thuộc lớp $C^1$ trên $U$. Khi đó
$$ \int_{\partial R} P \, dx + Q \, dy = \iint_R \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dA . $$ {#eq:green-formula}
:::

::: lean thm:green-rectangle
:::

Công thức @eq:green-formula là **định lý Green**. Ở đây ta chứng minh nó cho một hình chữ nhật và mở rộng nó cho các miền khác trong các mục tiếp theo. @fig:green-rectangle cho thấy bốn cạnh và ý tưởng của chứng minh.

::: proof
Ta chứng minh hai công thức
$$ \int_{\partial R} P \, dx = -\iint_R \frac{\partial P}{\partial y} \, dA , \qquad \int_{\partial R} Q \, dy = \iint_R \frac{\partial Q}{\partial x} \, dA , $$ {#eq:green-two-halves}
rồi cộng chúng lại.

Với công thức thứ nhất, ta tính tích phân đường theo từng cạnh. Trên cạnh phải và cạnh trái, $x$ không đổi, nên $x'(t) = 0$ và tích phân của $P \, dx$ bằng 0. Cạnh dưới là $t \mapsto (t, c)$ với $a \le t \le b$, nên nó cho $\int_a^b P(t, c) \, dt$. Cạnh trên chạy từ $(b, d)$ đến $(a, d)$, là đường ngược của $t \mapsto (t, d)$, nên nó cho $-\int_a^b P(t, d) \, dt$. Do đó
$$ \int_{\partial R} P \, dx = -\int_a^b \big( P(x, d) - P(x, c) \big) \, dx . $$
Với mỗi $x$ cố định, hàm $y \mapsto P(x, y)$ có đạo hàm liên tục $\partial P / \partial y$ trên $[c, d]$. Vậy theo định lý cơ bản của giải tích (@thm:ftc-second), $P(x, d) - P(x, c) = \int_c^d \partial P / \partial y \, (x, y) \, dy$. Hàm $\partial P / \partial y$ liên tục trên $R$, nên định lý Fubini (@thm:fubini-box) biến tích phân lặp thành tích phân kép:
$$ \int_{\partial R} P \, dx = -\int_a^b \int_c^d \frac{\partial P}{\partial y}(x, y) \, dy \, dx = -\iint_R \frac{\partial P}{\partial y} \, dA . $$

Với công thức thứ hai, các vai trò đổi chỗ. Trên cạnh dưới và cạnh trên, $y$ không đổi, nên $Q \, dy$ cho 0. Cạnh phải cho $\int_c^d Q(b, y) \, dy$, và cạnh trái chạy xuống dưới và cho $-\int_c^d Q(a, y) \, dy$. Với định lý cơ bản theo $x$ và định lý Fubini theo thứ tự kia,
$$ \int_{\partial R} Q \, dy = \int_c^d \big( Q(b, y) - Q(a, y) \big) \, dy = \int_c^d \int_a^b \frac{\partial Q}{\partial x}(x, y) \, dx \, dy = \iint_R \frac{\partial Q}{\partial x} \, dA . $$
Hai dấu khác nhau vì cạnh dưới, nơi $y$ nhỏ, chạy theo chiều $x$ tăng, còn cạnh phải, nơi $x$ lớn, chạy theo chiều $y$ tăng.
:::

::: figure fig:green-rectangle {fig=n2-green-rectangle width=0.75}
Hình chữ nhật $R = [a, b] \times [c, d]$ và biên định hướng dương của nó, với một mũi tên trên mỗi cạnh. Một dải đứng tại $x$ gặp cạnh dưới tại $(x, c)$ và cạnh trên tại $(x, d)$. Dọc theo dải, định lý cơ bản cho $P(x, d) - P(x, c) = \int_c^d P_y(x, y) \, dy$.
:::

Chứng minh cần $\mathbf{F}$ thuộc lớp $C^1$ trên một tập mở chứa $R$. Khi đó các đạo hàm riêng cũng tồn tại trên các cạnh của $R$, và chúng liên tục trên $R$, nên các tích phân của chúng tồn tại.

::: example ex:green-rectangle-check (Hai vế của công thức)
Cho $R = [0, 2] \times [0, 1]$ và $\mathbf{F} = (y^2, 3xy)$. Khi đó $\operatorname{curl} \mathbf{F} = 3y - 2y = y$, và
$$ \iint_R y \, dA = \int_0^2 \int_0^1 y \, dy \, dx = 2 \cdot \tfrac{1}{2} = 1 . $$
Bây giờ đến tích phân đường. Trên cạnh dưới $y = 0$, nên $P = 0$ và $dy = 0$, và cạnh này cho 0. Cạnh phải là $(2, t)$ với $0 \le t \le 1$ và cho $\int_0^1 Q(2, t) \, dt = \int_0^1 6t \, dt = 3$. Cạnh trên chạy từ $(2, 1)$ đến $(0, 1)$ với $y = 1$, nên nó cho $\int_2^0 1 \, dx = -2$. Trên cạnh trái $x = 0$, nên $Q = 0$ và $dx = 0$. Tổng là $0 + 3 - 2 + 0 = 1$, đúng như định lý Green nói.
:::

::: example ex:green-rotation-field (Trường quay)
Cho $\mathbf{F} = (-y, x)$, sao cho $\operatorname{curl} \mathbf{F} = 2$. Với mỗi hình chữ nhật $R$, định lý Green cho
$$ \int_{\partial R} -y \, dx + x \, dy = 2 \operatorname{area}(R) . $$
Tích phân đường của trường quay quanh một hình chữ nhật bằng hai lần diện tích. Trong @sec:green-area, ta dùng điều này để tính diện tích.
:::

::: check chk:green-rectangle
1. Tính $\int_{\partial R} x y \, dx + x^2 \, dy$ với $R = [0, 1] \times [0, 3]$ bằng định lý Green.
2. Viết biên định hướng dương của $[-1, 1] \times [0, 2]$ thành bốn đoạn thẳng, mỗi đoạn với điểm đầu và điểm cuối của nó.
:::
