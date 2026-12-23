---
title: Đạo hàm riêng và đạo hàm theo hướng
source: content/N2-multivariable-calculus/04-total-derivative/01-tot-partial.md
source_hash: "4eb3166c"
translator: agent
reviewed_by: ""
---

Trong chương này $U$ là một tập con mở của $\mathbb{R}^n$. Với mỗi điểm $\mathbf{a}$ của $U$ có một hình cầu $B(\mathbf{a}, r)$ nằm trong $U$, nên điểm $\mathbf{a} + t\mathbf{u}$ nằm trong $U$ với mọi vectơ $\mathbf{u}$ và mọi $|t|$ đủ nhỏ. Đây là lý do ta làm việc trên các tập mở: từ mỗi điểm của $U$ ta có thể di chuyển một chút theo mọi hướng mà vẫn ở trong $U$.

## Đạo hàm riêng

Lấy một hàm hai biến $f$ và cố định giá trị $b$ của biến thứ hai. Khi đó $x \mapsto f(x, b)$ là một hàm một biến, và nó có đạo hàm theo nghĩa của N1. Đạo hàm này là tốc độ thay đổi của $f$ khi $x$ thay đổi và $y$ giữ nguyên ở $b$.

::: definition def:partial-derivative (Đạo hàm riêng)
Cho $f \colon U \to \mathbb{R}$, cho $\mathbf{a} \in U$ và cho $1 \le i \le n$. **Đạo hàm riêng** của $f$ theo $x_i$ tại $\mathbf{a}$ là
$$ \partial_i f(\mathbf{a}) = \lim_{t \to 0} \frac{f(\mathbf{a} + t\mathbf{e}_i) - f(\mathbf{a})}{t} , $$ {#eq:tot-partial}
khi giới hạn tồn tại. Ta cũng viết $\frac{\partial f}{\partial x_i}(\mathbf{a})$, và với một hàm của $(x, y)$ ta viết $f_x$ và $f_y$ cho $\partial_1 f$ và $\partial_2 f$.
:::

::: lean def:partial-derivative
:::

Đặt $\varphi(t) = f(\mathbf{a} + t\mathbf{e}_i)$. Hàm một biến này thay đổi tọa độ thứ $i$ và giữ cố định các tọa độ khác, và @eq:tot-partial nói rằng $\partial_i f(\mathbf{a}) = \varphi'(0)$. Vậy mọi quy tắc của N1 đều áp dụng được. Để tính $\partial f / \partial x$, bạn coi $y$ và các biến khác là hằng số và lấy đạo hàm theo $x$.

::: example ex:tot-partial-examples (Tính đạo hàm riêng)
Cho $f(x, y) = x^2 y + \sin(xy)$. Với $y$ giữ không đổi, đạo hàm theo $x$ là
$$ f_x(x, y) = 2xy + y\cos(xy) , \qquad \text{và tương tự} \qquad f_y(x, y) = x^2 + x\cos(xy) . $$
Tại điểm $(1, \pi)$ ta được $f_x = 2\pi - \pi = \pi$ và $f_y = 1 - 1 = 0$.

Cho $g(x, y, z) = x e^{yz}$. Khi đó $\partial_1 g = e^{yz}$, $\partial_2 g = xz\,e^{yz}$ và $\partial_3 g = xy\,e^{yz}$.
:::

Mặt phẳng $y = b$ trong $\mathbb{R}^3$ cắt đồ thị $z = f(x, y)$ theo đường cong $z = f(x, b)$. Số $f_x(a, b)$ là hệ số góc của đường cong này tại $x = a$. Tương tự, mặt phẳng $x = a$ cắt đồ thị theo một đường cong có hệ số góc $f_y(a, b)$ tại $y = b$, như @fig:tot-partial-slices cho thấy.

::: figure fig:tot-partial-slices {fig=n2-partial-slices width=0.8}
Đồ thị của $f(x, y) = 1.8 - x^2/2 - 0.4\,y^2$ trên hình vuông $[-1, 1]^2$, bị cắt bởi các mặt phẳng $y = 0.5$ và $x = 0.6$. Hai đường cong giao tuyến gặp nhau tại điểm nằm trên $(0.6, 0.5)$. Các tiếp tuyến của chúng tại đó có hệ số góc $f_x(0.6, 0.5) = -0.6$ và $f_y(0.6, 0.5) = -0.4$.
:::

## Đạo hàm theo hướng

Các trục tọa độ không có gì đặc biệt. Ta có thể di chuyển từ $\mathbf{a}$ dọc theo một vectơ $\mathbf{u}$ bất kỳ và đo tốc độ thay đổi của $f$.

::: definition def:directional-derivative (Đạo hàm theo hướng)
Cho $f \colon U \to \mathbb{R}$, cho $\mathbf{a} \in U$ và cho $\mathbf{u} \in \mathbb{R}^n$. **Đạo hàm theo hướng** của $f$ tại $\mathbf{a}$ dọc theo $\mathbf{u}$ là
$$ D_{\mathbf{u}} f(\mathbf{a}) = \lim_{t \to 0} \frac{f(\mathbf{a} + t\mathbf{u}) - f(\mathbf{a})}{t} , $$ {#eq:tot-directional}
khi giới hạn tồn tại.
:::

::: lean def:directional-derivative
:::

Các đạo hàm riêng là các đạo hàm theo hướng dọc theo các vectơ cơ sở chính tắc: $\partial_i f(\mathbf{a}) = D_{\mathbf{e}_i} f(\mathbf{a})$. Khi $\mathbf{u}$ là một vectơ đơn vị, $D_{\mathbf{u}} f(\mathbf{a})$ là tốc độ thay đổi của $f$ trên một đơn vị khoảng cách theo hướng $\mathbf{u}$. Trên đồ thị của một hàm hai biến, nó là hệ số góc của đường cong mà mặt phẳng thẳng đứng qua $\mathbf{a}$ theo hướng $\mathbf{u}$ cắt ra từ đồ thị, như trong @fig:tot-directional.

::: figure fig:tot-directional {fig=n2-directional width=0.8}
Đồ thị của hàm $f$ trong @fig:tot-partial-slices, bị cắt bởi mặt phẳng thẳng đứng qua $\mathbf{a} = (-0.5, -0.4)$ theo hướng của vectơ đơn vị $\mathbf{u} = (0.8, 0.6)$. Đường cong giao tuyến là $t \mapsto f(\mathbf{a} + t\mathbf{u})$, và tiếp tuyến của nó tại $t = 0$ có hệ số góc $D_{\mathbf{u}} f(\mathbf{a}) = 0.592$.
:::

Một vectơ dài hơn cho một chuyển động nhanh hơn. Với một số $c \ne 0$ ta thay $s = ct$ và được
$$ \frac{f(\mathbf{a} + t c\mathbf{u}) - f(\mathbf{a})}{t} = c \, \frac{f(\mathbf{a} + s\mathbf{u}) - f(\mathbf{a})}{s} . $$
Vậy $D_{c\mathbf{u}} f(\mathbf{a}) = c \, D_{\mathbf{u}} f(\mathbf{a})$ khi vế phải tồn tại, và $D_{\mathbf{0}} f(\mathbf{a}) = 0$. Để có tốc độ trên một đơn vị khoảng cách, trước hết hãy chia $\mathbf{u}$ cho chuẩn của nó.

::: example ex:tot-directional-example (Một đạo hàm theo hướng từ định nghĩa)
Cho $f(x, y) = xy^2$, cho $\mathbf{a} = (1, 2)$ và cho $\mathbf{u} = (3/5, 4/5)$, một vectơ đơn vị. Khi đó
$$ \varphi(t) = f(\mathbf{a} + t\mathbf{u}) = \big(1 + \tfrac{3}{5}t\big)\big(2 + \tfrac{4}{5}t\big)^2 , \qquad \varphi'(0) = \tfrac{3}{5} \cdot 4 + 1 \cdot 2 \cdot 2 \cdot \tfrac{4}{5} = \tfrac{28}{5} . $$
Vậy $D_{\mathbf{u}} f(\mathbf{a}) = 28/5$. @sec:tot-gradient cho một cách nhanh hơn để có cùng con số này từ $f_x$ và $f_y$.
:::

## Ánh xạ với giá trị trong $\mathbb{R}^m$

Một ánh xạ $\mathbf{f} \colon U \to \mathbb{R}^m$ có $m$ hàm tọa độ, $\mathbf{f} = (f_1, \dots, f_m)$. Các đạo hàm riêng và đạo hàm theo hướng của nó được định nghĩa bằng cùng các giới hạn @eq:tot-partial và @eq:tot-directional, nay lấy trong $\mathbb{R}^m$. Một giới hạn trong $\mathbb{R}^m$ tồn tại khi và chỉ khi các giới hạn của các tọa độ tồn tại, theo @prop:top-sequential-criterion và @prop:coordinatewise-convergence. Vậy
$$ \partial_i \mathbf{f}(\mathbf{a}) = \big(\partial_i f_1(\mathbf{a}), \dots, \partial_i f_m(\mathbf{a})\big) , $$
và vế trái tồn tại đúng khi mỗi thành phần ở vế phải tồn tại. Với $n = 1$ đây là vận tốc của một đường cong trong Chương 3.

::: check chk:tot-partial
Cho $f(x, y) = e^x \cos y$. Hãy tính $f_x$ và $f_y$, và tính $D_{\mathbf{u}} f(0, 0)$ từ định nghĩa với vectơ đơn vị $\mathbf{u} = (\cos\theta, \sin\theta)$.
:::
