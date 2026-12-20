---
title: Dạng cổ điển của quy tắc dây chuyền
source: content/N2-multivariable-calculus/05-chain-rule/03-chain-classical.md
source_hash: "184ca6f9"
translator: agent
reviewed_by: ""
---

Sách vật lý và kỹ thuật viết quy tắc dây chuyền với tên các đại lượng thay cho tên các ánh xạ. Cho $z = f(x, y)$, trong đó $x = x(s, t)$ và $y = y(s, t)$ phụ thuộc vào hai biến khác. Khi đó $z$ cũng phụ thuộc vào $s$ và $t$, và @eq:chain-entries trở thành
$$ \frac{\partial z}{\partial s} = \frac{\partial z}{\partial x} \frac{\partial x}{\partial s} + \frac{\partial z}{\partial y} \frac{\partial y}{\partial s}, \qquad \frac{\partial z}{\partial t} = \frac{\partial z}{\partial x} \frac{\partial x}{\partial t} + \frac{\partial z}{\partial y} \frac{\partial y}{\partial t} . $$ {#eq:chain-classical}
Ở đây $\partial z / \partial x$ có nghĩa là $\frac{\partial f}{\partial x}$ tại điểm $(x(s, t), y(s, t))$, và $\partial z / \partial s$ có nghĩa là đạo hàm riêng của hàm $(s, t) \mapsto f(x(s, t), y(s, t))$. Cây trong @fig:chain-tree cho một quy tắc để nhớ @eq:chain-classical: để tìm $\partial z / \partial s$, đi theo mỗi đường từ $z$ xuống $s$, nhân các đạo hàm dọc theo đường đó, và cộng các tích trên mọi đường.

::: figure fig:chain-tree {fig=n2-chain-tree width=0.55}
Cây các biến cho $z = f(x, y)$ với $x = x(s, t)$ và $y = y(s, t)$. Mỗi cạnh mang đạo hàm riêng của biến phía trên theo biến phía dưới. Hai đường từ $z$ tới $s$, được tô màu, cho hai số hạng của $\partial z / \partial s$ trong @eq:chain-classical.
:::

::: example ex:chain-classical-example (Cây với các con số)
Cho $z = x^2 y$ với $x = s + t$ và $y = st$, tại $(s, t) = (1, 2)$, ở đó $x = 3$ và $y = 2$. Khi đó $\partial z / \partial x = 2xy = 12$, $\partial z / \partial y = x^2 = 9$, $\partial x / \partial s = 1$ và $\partial y / \partial s = t = 2$. Hai đường cho
$$ \frac{\partial z}{\partial s} = 12 \cdot 1 + 9 \cdot 2 = 30 . $$
Để kiểm tra, $z = (s + t)^2 st$, nên $\partial z / \partial s = 2(s + t) st + (s + t)^2 t = 12 + 18 = 30$.
:::

Ký hiệu cổ điển ngắn gọn, nhưng nó có thể gây hiểu lầm. Cho $w = f(x, t)$ với $x = x(t)$, sao cho $w$ phụ thuộc vào $t$ theo hai cách: trực tiếp, và thông qua $x$. Cây có hai đường từ $w$ tới $t$, và
$$ \frac{dw}{dt} = \frac{\partial f}{\partial x} \frac{dx}{dt} + \frac{\partial f}{\partial t} . $$
Hai ký hiệu $dw/dt$ và $\partial f / \partial t$ có nghĩa khác nhau. Với $f(x, t) = xt$ và $x = t$, hàm $t \mapsto w$ là $t^2$, với $dw/dt = 2t$, trong khi $\partial f / \partial t = x = t$. Khi một công thức không rõ ràng, hãy viết các ánh xạ cùng với các đối số của chúng, như trong @eq:chain-entries.

## Đạo hàm dọc theo đường cong

Ứng dụng phổ biến nhất của quy tắc dây chuyền là @eq:chain-along-curve: tốc độ thay đổi của $f$ dọc theo một đường cong $\boldsymbol{\gamma}$ là tích vô hướng của gradient với vận tốc.

::: example ex:chain-ellipse-circle (Một hàm trên đường tròn đơn vị)
Cho $f(x, y) = x^2 + 2y^2$ và $\boldsymbol{\gamma}(t) = (\cos t, \sin t)$. Khi đó $\varphi(t) = f(\boldsymbol{\gamma}(t)) = \cos^2 t + 2 \sin^2 t = 1 + \sin^2 t$, và $\varphi'(t) = 2 \sin t \cos t$. Tại $t = \pi/4$ giá trị này bằng 1. Với quy tắc dây chuyền, điểm là $\boldsymbol{\gamma}(\pi/4) = (\tfrac{\sqrt 2}{2}, \tfrac{\sqrt 2}{2})$, gradient tại đó là $\nabla f = (2x, 4y) = (\sqrt 2, 2\sqrt 2)$, và vận tốc là $\boldsymbol{\gamma}'(\pi/4) = (-\tfrac{\sqrt 2}{2}, \tfrac{\sqrt 2}{2})$. Tích vô hướng của chúng là $-1 + 2 = 1$. @fig:chain-curve, ở đầu chương, cho thấy cả hai cách nhìn.
:::

Nếu đường cong nằm trong một tập mức của $f$ thì $f \circ \boldsymbol{\gamma}$ không đổi và đạo hàm của nó bằng 0. Điều này chứng minh khẳng định của Chương 4 rằng gradient trực giao với các tập mức.

::: proposition prop:chain-gradient-level-set (Gradient trực giao với các tập mức)
Cho $f \colon U \to \mathbb{R}$ khả vi, và cho $\boldsymbol{\gamma} \colon I \to U$ là một đường cong khả vi với $f(\boldsymbol{\gamma}(t)) = c$ với mọi $t \in I$. Khi đó $\nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) = 0$ với mọi $t \in I$.
:::

::: proof
Hàm $t \mapsto f(\boldsymbol{\gamma}(t))$ không đổi, nên đạo hàm của nó bằng 0. Theo @eq:chain-along-curve đạo hàm này là $\nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)$.
:::

::: lean prop:chain-gradient-level-set
:::

Trong @fig:chain-curve (a) các gradient của $f$ chỉ cắt ngang các elip, và vận tốc của một đường cong chạy dọc theo một elip sẽ trực giao với chúng. Chương 8 chứng minh rằng gần một điểm mà $\nabla f \ne \mathbf{0}$, một tập mức trong mặt phẳng là một đường cong, nên những đường cong như vậy tồn tại.

## Đạo hàm hàm ẩn

Giải tích ở trường phổ thông tìm hệ số góc của đường tròn $x^2 + y^2 = 1$ bằng cách lấy đạo hàm phương trình: $2x + 2y y' = 0$, nên $y' = -x/y$. Quy tắc dây chuyền giải thích quy tắc này. Cho $F \colon U \to \mathbb{R}$ khả vi trên một tập mở $U \subseteq \mathbb{R}^2$, và cho $y = \phi(x)$ là một hàm khả vi trên một khoảng với $F(x, \phi(x)) = 0$. Đường cong $\boldsymbol{\gamma}(x) = (x, \phi(x))$ có vận tốc $(1, \phi'(x))$, và đạo hàm của $F(\boldsymbol{\gamma}(x)) = 0$ là
$$ \frac{\partial F}{\partial x} + \frac{\partial F}{\partial y} \, \phi'(x) = 0, \qquad \text{nên} \qquad \phi'(x) = -\frac{\partial F / \partial x}{\partial F / \partial y} $$ {#eq:chain-implicit}
tại mỗi điểm mà $\partial F / \partial y \ne 0$, với các đạo hàm riêng tại $(x, \phi(x))$. Với $F = x^2 + y^2 - 1$ ta được $-2x/(2y) = -x/y$. Quy tắc này giả thiết rằng $\phi$ tồn tại và khả vi. Định lý hàm ẩn của Chương 8 chứng minh điều này gần mỗi điểm mà $\partial F / \partial y \ne 0$.

::: check chk:chain-classical
1. Cho $z = xy$ với $x = s^2$ và $y = s + t$. Tìm $\partial z / \partial s$ bằng cây, và kiểm tra tại $(s, t) = (1, 1)$.
2. Tìm hệ số góc của đường cong $x^3 + y^3 = 9$ tại điểm $(1, 2)$ bằng @eq:chain-implicit.
:::
