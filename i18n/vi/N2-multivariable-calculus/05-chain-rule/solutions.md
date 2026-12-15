---
title: Lời giải
source: content/N2-multivariable-calculus/05-chain-rule/solutions.md
source_hash: "0f24230b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:chain-rule
1. Từ $g(\boldsymbol{\gamma}(t)) = t \cdot t^2 = t^3$, đạo hàm tại 1 bằng 3. Với quy tắc dây chuyền, $\nabla g(x, y) = (y, x)$, nên $\nabla g(1, 1) = (1, 1)$, và $\boldsymbol{\gamma}'(1) = (1, 2)$. Tích vô hướng là $1 + 2 = 3$.
2. Công thức của $\mathbf{g}(\mathbf{b} + \mathbf{k})$ tại $\mathbf{k} = \mathbf{0}$ cho $\mathbf{s}(\mathbf{0}) = \mathbf{0}$, nên cả hai vế của cận đều bằng 0.
:::

::: answer chk:chain-matrices
1. $J_{\mathbf{f}}$ cỡ $2 \times 3$, $J_{\mathbf{g}}$ cỡ $4 \times 2$, và $J_{\mathbf{g} \circ \mathbf{f}}$ cỡ $4 \times 3$.
2. $J_{\mathbf{f}} = \begin{bmatrix} 2x & -2y \\ 2y & 2x \end{bmatrix}$, nên $\det J_{\mathbf{f}}(x, y) = 4(x^2 + y^2)$. Vì $\mathbf{f}(1, 1) = (0, 2)$, @eq:chain-det cho $\det J_{\mathbf{f} \circ \mathbf{f}}(1, 1) = \det J_{\mathbf{f}}(0, 2) \cdot \det J_{\mathbf{f}}(1, 1) = 16 \cdot 8 = 128$.
:::

::: answer chk:chain-classical
1. $\partial z / \partial s = y \cdot 2s + x \cdot 1 = 2s(s + t) + s^2$, bằng 5 tại $(1, 1)$. Tính trực tiếp, $z = s^3 + s^2 t$ và $\partial z / \partial s = 3s^2 + 2st = 5$.
2. Với $F = x^3 + y^3 - 9$, ta có $F_x = 3x^2 = 3$ và $F_y = 3y^2 = 12$ tại $(1, 2)$, nên hệ số góc là $-3/12 = -1/4$.
:::

::: answer chk:chain-mvt
1. $D\mathbf{f}(x, y)(h, k) = (h \cos x, \ -\tfrac12 k \sin y)$, và bình phương chuẩn của nó là $h^2 \cos^2 x + \tfrac14 k^2 \sin^2 y \le h^2 + k^2$. Vậy $\lVert D\mathbf{f}(x, y) \rVert \le 1$, và vì $\mathbb{R}^2$ lồi, @cor:chain-convex-lipschitz cho $\lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{y}) \rVert \le \lVert \mathbf{x} - \mathbf{y} \rVert$.
2. Các điểm $\mathbf{a}$ và $\mathbf{b}$ có cùng khoảng cách $r \approx 1.5008$ tới gốc tọa độ. Đi từ $\mathbf{a}$ dọc theo đường tròn bán kính $r$, ngược chiều kim đồng hồ, tới $\mathbf{b}$. Cung có góc $2\pi - 0.067$, nên độ dài của nó vào khoảng $1.5008 \times 6.217 \approx 9.33$.
:::

::: answer chk:chain-homogeneous
1. $f(tx, ty) = \sqrt{t^4(x^4 + y^4)} = t^2 f(x, y)$, nên bậc là 2. Tại $(1, 1)$, $f = \sqrt 2$ và $f_x = 2x^3 / \sqrt{x^4 + y^4} = \sqrt 2 = f_y$, nên $x f_x + y f_y = 2\sqrt 2 = 2f$.
2. Với $k = 0$, @eq:chain-euler trở thành $\mathbf{x} \cdot \nabla f(\mathbf{x}) = 0$. Đạo hàm của $f$ dọc theo tia đi qua $\mathbf{x}$ bằng 0, đúng như phải có với một hàm không đổi trên tia.
:::

::: answer chk:chain-coordinates
1. Với $(-1, \sqrt 3)$: $r = 2$ và $\theta = 2\pi/3$. Với $(0, 1, 1)$: $\rho = \sqrt 2$, $\cos\varphi = 1/\sqrt 2$ nên $\varphi = \pi/4$, và $\theta = \pi/2$.
2. $v = r\cos\theta$, nên $v_r = \cos\theta$ và $v_\theta = -r\sin\theta$. Khi đó $v_r^2 + v_\theta^2 / r^2 = \cos^2\theta + \sin^2\theta = 1 = \lVert (1, 0) \rVert^2 = \lVert \nabla u \rVert^2$.
:::

## Bài tập

::: solution exr:chain-practice
1. $\nabla f = (e^y, \ x e^y)$, $\boldsymbol{\gamma}(1) = (1, 1)$ và $\boldsymbol{\gamma}'(1) = (2, 3)$. Vậy $(f \circ \boldsymbol{\gamma})'(1) = 2e + 3e = 5e$. Tính trực tiếp, $f(\boldsymbol{\gamma}(t)) = t^2 e^{t^3}$, có đạo hàm $(2t + 3t^4) e^{t^3}$, bằng $5e$ tại $t = 1$.
2. $\mathbf{F}(1, 2) = (3, -1)$ và $J_g(3, -1) = \begin{bmatrix} 2u & -2v \end{bmatrix} = \begin{bmatrix} 6 & 2 \end{bmatrix}$. Với $J_{\mathbf{F}} = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, tích là $\begin{bmatrix} 8 & 4 \end{bmatrix}$. Tính trực tiếp, $g(\mathbf{F}(x, y)) = (x + y)^2 - (x - y)^2 = 4xy$, có gradient tại $(1, 2)$ là $(4y, 4x) = (8, 4)$.
:::

::: solution exr:chain-jacobian-practice
$\mathbf{f}(1, 1) = (1, 2)$. Các ma trận là
$$ J_{\mathbf{g}}(1, 2) J_{\mathbf{f}}(1, 1) = \begin{bmatrix} 1 & 1 \\ v & u \\ 0 & 2v \end{bmatrix} \begin{bmatrix} y & x \\ 2x & 1 \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 2 & 1 \\ 0 & 4 \end{bmatrix} \begin{bmatrix} 1 & 1 \\ 2 & 1 \end{bmatrix} = \begin{bmatrix} 3 & 2 \\ 4 & 3 \\ 8 & 4 \end{bmatrix} , $$
với các cỡ $3 \times 2$, $2 \times 2$ và $3 \times 2$. Để kiểm tra, $\mathbf{g}(\mathbf{f}(x, y)) = \big( xy + x^2 + y, \ x^3 y + x y^2, \ (x^2 + y)^2 \big)$, có các đạo hàm riêng tại $(1, 1)$ là $(3, 2)$, $(4, 3)$ và $(8, 4)$.
:::

::: solution exr:chain-tree-practice
Cây có $z$ ở trên cùng, $x$ và $y$ ở dưới nó, và $s$ và $t$ ở dưới mỗi biến $x$ và $y$. Tại $(s, t) = (0, \pi/2)$ ta có $x = 0$ và $y = \pi/2$, nên $z_x = e^x \sin y = 1$ và $z_y = e^x \cos y = 0$. Với $x_s = t$, $x_t = s$ và $y_s = y_t = 1$,
$$ \frac{\partial z}{\partial s} = 1 \cdot \frac{\pi}{2} + 0 \cdot 1 = \frac{\pi}{2}, \qquad \frac{\partial z}{\partial t} = 1 \cdot 0 + 0 \cdot 1 = 0 . $$
:::

::: solution exr:chain-homogeneous-practice
1. Bậc 3. $x(2xy) + y(x^2 - 12y^2) = 3x^2 y - 12 y^3 = 3f$.
2. Bậc 3. Gradient là $3(x^2 + y^2 + z^2)^{1/2} (x, y, z)$, và tích vô hướng của nó với $(x, y, z)$ là $3(x^2 + y^2 + z^2)^{3/2} = 3f$.
3. Bậc 0. $f_x = 2y/(x + y)^2$ và $f_y = -2x/(x + y)^2$, nên $x f_x + y f_y = 0$.
4. Không thuần nhất: trên trục $y$, $f(0, t) = t$ tăng như $t^1$, còn trên trục $x$, $f(t, 0) = t^2$ tăng như $t^2$.
:::

::: solution exr:chain-coordinates-practice
1. Tọa độ trụ: $r = \sqrt 2$, $\theta = \pi/4$, $z = \sqrt 2$. Tọa độ cầu: $\rho = \sqrt{1 + 1 + 2} = 2$, $\cos\varphi = \sqrt 2 / 2$ nên $\varphi = \pi/4$, và $\theta = \pi/4$.
2. $\big( 2 \sin\tfrac{\pi}{3} \cos\tfrac{\pi}{2}, \ 2 \sin\tfrac{\pi}{3} \sin\tfrac{\pi}{2}, \ 2 \cos\tfrac{\pi}{3} \big) = (0, \sqrt 3, 1)$.
3. Hàng cuối là $(0, 0, 1)$, nên định thức bằng $1 \cdot \det \begin{bmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{bmatrix} = r$.
:::

::: solution exr:chain-transport
1. Theo quy tắc dây chuyền, $u_t = -c F'(x - ct)$ và $u_x = F'(x - ct)$, nên $u_t + c u_x = 0$.
2. Theo quy tắc dây chuyền, $w_t = u_x(\xi + ct, t) \cdot c + u_t(\xi + ct, t) = 0$. Với $\xi$ cố định, hàm $t \mapsto w(\xi, t)$ có đạo hàm bằng không trên $\mathbb{R}$, nên nó không đổi theo @prop:zero-derivative-constant, và $w(\xi, t) = w(\xi, 0) = u(\xi, 0)$. Với $\xi = x - ct$ điều này trở thành $u(x, t) = u(x - ct, 0)$.
:::

::: solution exr:chain-polar-laplacian
1. Dưới dạng ma trận, $\begin{bmatrix} v_r & v_\theta \end{bmatrix} = \begin{bmatrix} u_x & u_y \end{bmatrix} J_{\mathbf{P}}$, nên $\begin{bmatrix} u_x & u_y \end{bmatrix} = \begin{bmatrix} v_r & v_\theta \end{bmatrix} J_{\mathbf{P}}^{-1}$ với
$$ J_{\mathbf{P}}^{-1} = \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta / r & \cos\theta / r \end{bmatrix} . $$
Hai cột cho hai công thức.
2. Đặt $W = \cos\theta \, v_r - \frac{\sin\theta}{r} v_\theta$, là hàm $u_x$ trong tọa độ cực. Khi đó $u_{xx} = \cos\theta \, W_r - \frac{\sin\theta}{r} W_\theta$, với
$$ W_r = \cos\theta \, v_{rr} + \frac{\sin\theta}{r^2} v_\theta - \frac{\sin\theta}{r} v_{\theta r}, \qquad W_\theta = -\sin\theta \, v_r + \cos\theta \, v_{r\theta} - \frac{\cos\theta}{r} v_\theta - \frac{\sin\theta}{r} v_{\theta\theta} . $$
Vậy
$$ u_{xx} = \cos^2\theta \, v_{rr} + \frac{\sin^2\theta}{r} v_r + \frac{\sin^2\theta}{r^2} v_{\theta\theta} + \frac{2 \sin\theta\cos\theta}{r^2} v_\theta - \frac{\sin\theta\cos\theta}{r} (v_{r\theta} + v_{\theta r}) . $$
Các bước tương tự với $u_y$ cho
$$ u_{yy} = \sin^2\theta \, v_{rr} + \frac{\cos^2\theta}{r} v_r + \frac{\cos^2\theta}{r^2} v_{\theta\theta} - \frac{2 \sin\theta\cos\theta}{r^2} v_\theta + \frac{\sin\theta\cos\theta}{r} (v_{r\theta} + v_{\theta r}) . $$
Trong tổng, các số hạng hỗn hợp triệt tiêu nhau, và $\cos^2\theta + \sin^2\theta = 1$ cho công thức.
3. Với $u = x^2 + y^2$, $v = r^2$ và vế phải là $2 + 2 + 0 = 4 = u_{xx} + u_{yy}$. Với $u = \ln(x^2 + y^2)$, $v = 2\ln r$ và vế phải là $-2/r^2 + 2/r^2 = 0$. Tính trực tiếp, $u_{xx} = 2(y^2 - x^2)/(x^2 + y^2)^2$ và $u_{yy} = 2(x^2 - y^2)/(x^2 + y^2)^2$, có tổng bằng 0.
:::

::: solution exr:chain-euler-second
Đặt $\varphi(t) = f(t\mathbf{x}) = t^k f(\mathbf{x})$. Theo @eq:chain-along-curve, $\varphi'(t) = \sum_i x_i \, \partial_i f(t\mathbf{x})$. Mỗi $\partial_i f$ có các đạo hàm riêng liên tục, nên nó khả vi (@thm:c1-implies-differentiable), và quy tắc dây chuyền một lần nữa cho $\varphi''(t) = \sum_i \sum_j x_i x_j \, \partial_j \partial_i f(t\mathbf{x})$. Mặt khác, $\varphi''(t) = k(k - 1) t^{k-2} f(\mathbf{x})$. Cho $t = 1$.

Với $f = x^3 - 3xy^2$: $f_{xx} = 6x$, $f_{xy} = f_{yx} = -6y$ và $f_{yy} = -6x$. Tại $(1, 1)$ tổng là $6 - 6 - 6 - 6 = -12$, và $k(k - 1) f = 6 \cdot (-2) = -12$.
:::

::: solution exr:chain-inverse-polar
1. Ma trận nghịch đảo có trong lời giải của @exr:chain-polar-laplacian. Các hàng của nó là gradient của $r$ và của $\theta$: $\partial r / \partial x = \cos\theta$, $\partial r / \partial y = \sin\theta$, $\partial \theta / \partial x = -\sin\theta / r$ và $\partial \theta / \partial y = \cos\theta / r$.
2. $r_x = x/r = \cos\theta$ và $r_y = y/r = \sin\theta$. Với $\theta = \arctan(y/x)$, $\theta_x = \dfrac{-y/x^2}{1 + y^2/x^2} = -\dfrac{y}{x^2 + y^2} = -\dfrac{\sin\theta}{r}$ và $\theta_y = \dfrac{x}{x^2 + y^2} = \dfrac{\cos\theta}{r}$.
3. $\partial x / \partial \theta = -r\sin\theta$, nên $1/(\partial x / \partial \theta) = -1/(r\sin\theta)$, khác với $\partial\theta / \partial x = -\sin\theta / r$ trừ khi $\sin^2\theta = 1$. Đạo hàm $\partial \theta / \partial x$ giữ $y$ cố định, còn $\partial x / \partial \theta$ giữ $r$ cố định: chúng mô tả các thay đổi dọc theo những đường cong khác nhau. Các ma trận Jacobi nghịch đảo được như một khối, không phải từng phần tử một.
:::

::: solution exr:chain-level-tangent
1. $\nabla f = (2x + y, \ x + 2y) = (3, 3)$ tại $(1, 1)$. Một vectơ tiếp xúc trực giao với nó, chẳng hạn $(1, -1)$.
2. Hệ số góc là $-f_x / f_y = -1$, và tiếp tuyến là $y - 1 = -(x - 1)$, tức là $x + y = 2$.
3. Tiếp tuyến thẳng đứng tại nơi $f_y = 0$ và $f_x \ne 0$. Từ $x + 2y = 0$ ta được $x = -2y$, và $f = 4y^2 - 2y^2 + y^2 = 3y^2 = 3$ cho $y = \pm 1$. Các điểm là $(-2, 1)$ và $(2, -1)$, tại đó $f_x = \mp 3 \ne 0$.
:::

::: solution exr:chain-little-o
1. $\lVert T\mathbf{r}(\mathbf{h}) \rVert / \lVert \mathbf{h} \rVert \le \lVert T \rVert \, \lVert \mathbf{r}(\mathbf{h}) \rVert / \lVert \mathbf{h} \rVert \to 0$, theo @eq:rn-operator-inequality.
2. Cho $\varepsilon > 0$, và chọn $\eta > 0$ sao cho $\lVert \mathbf{s}(\mathbf{k}) \rVert \le \varepsilon \lVert \mathbf{k} \rVert$ khi $\lVert \mathbf{k} \rVert < \eta$; điều này cũng đúng tại $\mathbf{k} = \mathbf{0}$. Nếu cận của $\mathbf{k}(\mathbf{h})$ đúng khi $\lVert \mathbf{h} \rVert < \delta_1$, thì với $\lVert \mathbf{h} \rVert < \min(\delta_1, \eta / C)$ ta có $\lVert \mathbf{k}(\mathbf{h}) \rVert < \eta$ và $\lVert \mathbf{s}(\mathbf{k}(\mathbf{h})) \rVert \le \varepsilon C \lVert \mathbf{h} \rVert$.
3. Tổng của hai hàm như vậy là $o(\lVert \mathbf{h} \rVert)$ theo bất đẳng thức tam giác. Với ký hiệu trong chứng minh của @thm:chain-rule-rn, $\mathbf{g}(\mathbf{f}(\mathbf{a} + \mathbf{h})) = \mathbf{g}(\mathbf{b}) + BA\mathbf{h} + B\mathbf{r}(\mathbf{h}) + \mathbf{s}(\mathbf{k}(\mathbf{h}))$. Số hạng $B\mathbf{r}(\mathbf{h})$ là $o(\lVert \mathbf{h} \rVert)$ theo phần 1. Vì $\lVert \mathbf{k}(\mathbf{h}) \rVert \le (\lVert A \rVert + 1) \lVert \mathbf{h} \rVert$ gần $\mathbf{0}$, số hạng $\mathbf{s}(\mathbf{k}(\mathbf{h}))$ là $o(\lVert \mathbf{h} \rVert)$ theo phần 2. Tổng của chúng là $o(\lVert \mathbf{h} \rVert)$, nên $BA$ là đạo hàm.
:::

::: solution exr:chain-mvt-curves
1. Đặt $\mathbf{v} = \mathbf{f}(b) - \mathbf{f}(a)$; nếu $\mathbf{v} = \mathbf{0}$ thì mọi $c$ đều thỏa mãn. Ngược lại, $\varphi(t) = \mathbf{v} \cdot \mathbf{f}(t)$ liên tục trên $[a, b]$ và khả vi trên $(a, b)$ với $\varphi' = \mathbf{v} \cdot \mathbf{f}'$. Theo @thm:mean-value có một $c$ với $\lVert \mathbf{v} \rVert^2 = \varphi(b) - \varphi(a) = \mathbf{v} \cdot \mathbf{f}'(c) (b - a) \le \lVert \mathbf{v} \rVert \, \lVert \mathbf{f}'(c) \rVert (b - a)$. Chia cho $\lVert \mathbf{v} \rVert$.
2. $\lVert \mathbf{f}(\pi) - \mathbf{f}(0) \rVert = \lVert (-2, 0) \rVert = 2$, trong khi $\lVert \mathbf{f}'(c) \rVert \pi = \pi > 2$ với mọi $c$.
3. $\lVert \mathbf{f}(1) - \mathbf{f}(0) \rVert = \sqrt 2$ và $\lVert \mathbf{f}'(c) \rVert = \sqrt{1 + 4c^2}$. Bất đẳng thức $\sqrt 2 \le \sqrt{1 + 4c^2}$ đúng khi $c \ge 1/2$, nên các số $c$ của phần 1 là các số trong $[1/2, 1)$.
:::

::: solution exr:chain-partial-x-zero
1. Nửa đường thẳng bị bỏ đi là giao của các tập đóng $\{x = 0\}$ và $\{y \ge 0\}$, nên nó đóng và $U$ mở. Mỗi điểm $(x, y)$ của $U$ với $y < 0$ được nối với $(0, -1)$ bởi một đoạn thẳng trên đó $y < 0$. Mỗi điểm với $x \ne 0$ được nối với $(x, -1)$ bởi một đoạn thẳng đứng trên đó $x \ne 0$, rồi nối tới $(0, -1)$. Vậy $U$ liên thông đường.
2. Gần một điểm với $x > 0$ và $y > 0$, $f = y^2$. Gần một điểm với $x < 0$, hoặc với $y < 0$, $f = 0$. Gần một điểm $(x, 0)$ với $x > 0$, $f(x, y) = \max(y, 0)^2$, hàm này khả vi với đạo hàm 0 tại $y = 0$, vì $\max(y, 0)^2 \le y^2$. Trong mọi trường hợp $f$ không phụ thuộc vào $x$ gần điểm đó, nên $\partial f / \partial x = 0$.
3. $f(1, 1) = 1$ và $f(-1, 1) = 0$.
4. Nếu $U$ cắt đường thẳng ở độ cao $y$ theo một khoảng, thì hàm $x \mapsto f(x, y)$ trên khoảng này có đạo hàm bằng không, nên nó không đổi theo @prop:zero-derivative-constant. Một tập lồi cắt mỗi đường thẳng theo một tập con lồi của đường thẳng, tức là một khoảng.
:::

::: solution exr:chain-homogeneous-linear
1. $f(\mathbf{0}) = f(2 \cdot \mathbf{0}) = 2 f(\mathbf{0})$, nên $f(\mathbf{0}) = 0$. Cho $\mathbf{x} \ne \mathbf{0}$ và $t > 0$. Khi đó $f(\mathbf{x}) = f(t\mathbf{x}) / t = \nabla f(\mathbf{0}) \cdot \mathbf{x} + r(t\mathbf{x}) / t$, trong đó $r$ là phần dư tại $\mathbf{0}$. Khi $t \to 0^+$, $|r(t\mathbf{x})| / t = \lVert \mathbf{x} \rVert \, |r(t\mathbf{x})| / \lVert t\mathbf{x} \rVert \to 0$, nên $f(\mathbf{x}) = \nabla f(\mathbf{0}) \cdot \mathbf{x}$.
2. $f(tx, ty) = t^3 x^3 / (t^2(x^2 + y^2)) = t f(x, y)$. Với một vectơ đơn vị $\mathbf{u} = (u_1, u_2)$, $f(t\mathbf{u})/t = f(\mathbf{u}) = u_1^3$ với $t > 0$, và cũng với $t < 0$ vì $f(-\mathbf{x}) = -f(\mathbf{x})$. Vậy đạo hàm theo hướng là $u_1^3$. Nếu $f$ khả vi tại gốc tọa độ, phần 1 sẽ cho $f(x, y) = f(1, 0) x + f(0, 1) y = x$. Nhưng $f(1, 1) = 1/2$.
:::

::: solution exr:chain-hadamard
1. $J_{\mathbf{F}} = e^x \begin{bmatrix} \cos y & -\sin y \\ \sin y & \cos y \end{bmatrix}$, có định thức $e^{2x}(\cos^2 y + \sin^2 y) = e^{2x}$. Nhưng $\mathbf{F}(0, 0) = \mathbf{F}(0, 2\pi) = (1, 0)$.
2. $D\mathbf{G}(\mathbf{x}) = D\mathbf{F}(\mathbf{x}) - I$ có chuẩn không quá $\tfrac12$, và $\mathbb{R}^n$ lồi, nên $\lVert \mathbf{G}(\mathbf{x}) - \mathbf{G}(\mathbf{y}) \rVert \le \tfrac12 \lVert \mathbf{x} - \mathbf{y} \rVert$. Khi đó $\mathbf{F}(\mathbf{x}) - \mathbf{F}(\mathbf{y}) = (\mathbf{x} - \mathbf{y}) + (\mathbf{G}(\mathbf{x}) - \mathbf{G}(\mathbf{y}))$, và bất đẳng thức tam giác đảo cho $\lVert \mathbf{F}(\mathbf{x}) - \mathbf{F}(\mathbf{y}) \rVert \ge \lVert \mathbf{x} - \mathbf{y} \rVert - \tfrac12 \lVert \mathbf{x} - \mathbf{y} \rVert$. Nếu $\mathbf{F}(\mathbf{x}) = \mathbf{F}(\mathbf{y})$ thì điều này buộc $\mathbf{x} = \mathbf{y}$.
3. $J_{\mathbf{F}}^{-1} = e^{-x} \begin{bmatrix} \cos y & \sin y \\ -\sin y & \cos y \end{bmatrix}$ bằng $e^{-x}$ nhân với một phép quay, nên chuẩn của nó là $e^{-x}$, không bị chặn khi $x \to -\infty$.
4. Cho $f \colon \mathbb{R} \to \mathbb{R}$ thuộc lớp $C^1$ với $f'(x) \ne 0$ và $|1/f'(x)| \le M$, tức là $|f'(x)| \ge 1/M$. Vì $f'$ liên tục và không bao giờ bằng 0, theo định lý giá trị trung gian nó có một dấu cố định; giả sử $f' \ge 1/M$. Khi đó $f$ tăng ngặt, nên là đơn ánh, và theo @thm:mean-value $f(x) \ge f(0) + x/M$ với $x > 0$ và $f(x) \le f(0) + x/M$ với $x < 0$. Vậy $f$ nhận những giá trị lớn tùy ý và nhỏ tùy ý, và theo định lý giá trị trung gian nó nhận mọi giá trị.
:::
