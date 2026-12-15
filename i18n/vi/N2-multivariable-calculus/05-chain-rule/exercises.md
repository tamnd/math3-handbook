---
title: Bài tập
source: content/N2-multivariable-calculus/05-chain-rule/exercises.md
source_hash: "d816686a"
translator: agent
reviewed_by: ""
---

::: exercise exr:chain-practice {level=1}
1. Cho $f(x, y) = x e^y$ và $\boldsymbol{\gamma}(t) = (t^2, t^3)$. Tìm $(f \circ \boldsymbol{\gamma})'(1)$ bằng @eq:chain-along-curve, và kiểm tra lại từ công thức của $f(\boldsymbol{\gamma}(t))$.
2. Cho $\mathbf{F}(x, y) = (x + y, \ x - y)$ và $g(u, v) = u^2 - v^2$. Tìm $\nabla(g \circ \mathbf{F})(1, 2)$ bằng @thm:jacobian-product, và kiểm tra lại từ công thức của $g(\mathbf{F}(x, y))$.
:::

::: exercise exr:chain-jacobian-practice {level=1}
Cho $\mathbf{f}(x, y) = (xy, \ x^2 + y)$ và $\mathbf{g}(u, v) = (u + v, \ uv, \ v^2)$. Tìm $J_{\mathbf{g} \circ \mathbf{f}}(1, 1)$ dưới dạng tích của hai ma trận. Cho biết cỡ của mỗi ma trận.
:::

::: exercise exr:chain-tree-practice {level=1}
Cho $z = e^x \sin y$ với $x = st$ và $y = s + t$. Vẽ cây các biến, và tìm $\partial z / \partial s$ và $\partial z / \partial t$ tại $(s, t) = (0, \pi/2)$.
:::

::: exercise exr:chain-homogeneous-practice {level=1}
Xác định hàm nào thuần nhất, và thuần nhất bậc mấy. Với các hàm thuần nhất, kiểm tra @eq:chain-euler.

1. $x^2 y - 4y^3$ trên $\mathbb{R}^2$.
2. $(x^2 + y^2 + z^2)^{3/2}$ trên $\mathbb{R}^3$.
3. $(x - y)/(x + y)$ trên nửa mặt phẳng $x + y > 0$.
4. $x^2 + y$ trên $\mathbb{R}^2$.
:::

::: exercise exr:chain-coordinates-practice {level=1}
1. Tìm tọa độ trụ và tọa độ cầu của điểm $(1, 1, \sqrt 2)$.
2. Tìm điểm có tọa độ cầu $\rho = 2$, $\varphi = \pi/3$, $\theta = \pi/2$.
3. Tính $\det J_{\mathbf{C}}$ trong @eq:chain-cylindrical bằng cách khai triển theo hàng cuối.
:::

::: exercise exr:chain-transport {level=2}
Cho $c$ là một số. Phương trình truyền tải là $\dfrac{\partial u}{\partial t} + c \, \dfrac{\partial u}{\partial x} = 0$ cho một hàm $u(x, t)$ trên $\mathbb{R}^2$.

1. Cho $F \colon \mathbb{R} \to \mathbb{R}$ khả vi. Chứng minh rằng $u(x, t) = F(x - ct)$ là nghiệm của phương trình.
2. Cho $u$ là một nghiệm khả vi, và đặt $w(\xi, t) = u(\xi + ct, t)$. Chứng minh rằng $\partial w / \partial t = 0$, và suy ra $u(x, t) = u(x - ct, 0)$. Vậy mỗi nghiệm là một sóng có hình dạng cố định di chuyển với tốc độ $c$.
:::

::: exercise exr:chain-polar-laplacian {level=2}
Cho $u(x, y)$ có các đạo hàm riêng cấp hai liên tục trên $\mathbb{R}^2 \setminus \{\mathbf{0}\}$ (các đạo hàm riêng của các đạo hàm riêng của nó, được nghiên cứu trong Chương 6), và đặt $v(r, \theta) = u(r\cos\theta, r\sin\theta)$.

1. Giải @eq:chain-polar-partials theo $u_x$ và $u_y$: chứng minh rằng $u_x = \cos\theta \, v_r - \frac{\sin\theta}{r} v_\theta$ và $u_y = \sin\theta \, v_r + \frac{\cos\theta}{r} v_\theta$.
2. Áp dụng công thức thứ nhất cho $u_x$ thay cho $u$, và công thức thứ hai cho $u_y$, rồi suy ra
$$ \frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} = \frac{\partial^2 v}{\partial r^2} + \frac{1}{r} \frac{\partial v}{\partial r} + \frac{1}{r^2} \frac{\partial^2 v}{\partial \theta^2} . $$
3. Kiểm tra công thức với $u = x^2 + y^2$ và với $u = \ln(x^2 + y^2)$.
:::

::: exercise exr:chain-euler-second {level=2}
Cho $f$ thuần nhất bậc $k$ trên một nón mở, với các đạo hàm riêng cấp hai liên tục. Áp dụng @eq:chain-euler cho hàm $\mathbf{x} \mapsto \mathbf{x} \cdot \nabla f(\mathbf{x})$, hoặc lấy đạo hàm hai lần $f(t\mathbf{x}) = t^k f(\mathbf{x})$ theo $t$, và chứng minh rằng
$$ \sum_{i=1}^{n} \sum_{j=1}^{n} x_i x_j \frac{\partial^2 f}{\partial x_i \partial x_j}(\mathbf{x}) = k(k - 1) f(\mathbf{x}) . $$
Kiểm tra đẳng thức với $f(x, y) = x^3 - 3xy^2$ tại $(1, 1)$.
:::

::: exercise exr:chain-inverse-polar {level=2}
Trên nửa mặt phẳng bên phải $x > 0$, tọa độ cực là $r = \sqrt{x^2 + y^2}$ và $\theta = \arctan(y/x)$.

1. Tìm ma trận nghịch đảo của ma trận @eq:chain-polar-jacobian, và đọc ra $\partial r / \partial x$, $\partial r / \partial y$, $\partial \theta / \partial x$ và $\partial \theta / \partial y$ như các hàm của $r$ và $\theta$.
2. Kiểm tra bốn kết quả bằng cách lấy đạo hàm các công thức của $r$ và $\theta$.
3. Lưu ý rằng $\partial r / \partial x = \cos\theta$ trong khi $\partial x / \partial r$ cũng bằng $\cos\theta$, nhưng $\partial \theta / \partial x \ne 1 / (\partial x / \partial \theta)$. Giải thích vì sao không thể nghịch đảo từng đạo hàm riêng một.
:::

::: exercise exr:chain-level-tangent {level=2}
Cho $f(x, y) = x^2 + xy + y^2$.

1. Tìm $\nabla f(1, 1)$ và một vectơ tiếp xúc của đường mức $f = 3$ tại $(1, 1)$, bằng @prop:chain-gradient-level-set.
2. Tìm hệ số góc $dy/dx$ của đường mức tại $(1, 1)$ bằng @eq:chain-implicit, và viết phương trình tiếp tuyến của nó.
3. Tại những điểm nào của đường mức $f = 3$ tiếp tuyến thẳng đứng?
:::

::: exercise exr:chain-little-o {level=3}
Viết $\mathbf{r}(\mathbf{h}) = o(\lVert \mathbf{h} \rVert)$ nếu $\lVert \mathbf{r}(\mathbf{h}) \rVert / \lVert \mathbf{h} \rVert \to 0$ khi $\mathbf{h} \to \mathbf{0}$, như trong N1 (@def:little-o-at-point).

1. Cho $T$ tuyến tính. Chứng minh rằng $T\mathbf{r}(\mathbf{h}) = o(\lVert \mathbf{h} \rVert)$ nếu $\mathbf{r}(\mathbf{h}) = o(\lVert \mathbf{h} \rVert)$.
2. Cho $\mathbf{s}(\mathbf{k}) = o(\lVert \mathbf{k} \rVert)$ với $\mathbf{s}(\mathbf{0}) = \mathbf{0}$, và cho $\mathbf{k}(\mathbf{h})$ thỏa mãn $\lVert \mathbf{k}(\mathbf{h}) \rVert \le C \lVert \mathbf{h} \rVert$ gần $\mathbf{0}$. Chứng minh rằng $\mathbf{s}(\mathbf{k}(\mathbf{h})) = o(\lVert \mathbf{h} \rVert)$.
3. Chứng minh rằng tổng của hai hàm $o(\lVert \mathbf{h} \rVert)$ là $o(\lVert \mathbf{h} \rVert)$, và viết chứng minh của @thm:chain-rule-rn trong vài dòng bằng các phần 1 và 2.
:::

::: exercise exr:chain-mvt-curves {level=3}
Cho $\mathbf{f} \colon [a, b] \to \mathbb{R}^m$ liên tục, và khả vi trên $(a, b)$.

1. Chứng minh rằng có một $c \in (a, b)$ với $\lVert \mathbf{f}(b) - \mathbf{f}(a) \rVert \le \lVert \mathbf{f}'(c) \rVert \, (b - a)$.
2. Với $\mathbf{f}(t) = (\cos t, \sin t)$ trên $[0, \pi]$, chứng minh rằng bất đẳng thức của phần 1 là ngặt với mọi $c$.
3. Với $\mathbf{f}(t) = (t, t^2)$ trên $[0, 1]$, tìm mọi $c$ mà phần 1 đúng.
:::

::: exercise exr:chain-partial-x-zero {level=3}
Cho $U = \mathbb{R}^2 \setminus \{(0, y) : y \ge 0\}$, mặt phẳng bỏ đi một nửa đường thẳng. Cho $f(x, y) = y^2$ nếu $x > 0$ và $y > 0$, và $f(x, y) = 0$ tại các điểm khác của $U$.

1. Chứng minh rằng $U$ mở và liên thông đường.
2. Chứng minh rằng $f$ khả vi trên $U$, với $\partial f / \partial x = 0$ tại mọi điểm của $U$.
3. Chứng tỏ rằng $f(1, 1) \ne f(-1, 1)$. Vậy $f$ không phải là một hàm chỉ của $y$, mặc dù $\partial f / \partial x = 0$ trên một tập mở liên thông đường.
4. Chứng minh rằng nếu $U$ lồi, hoặc nếu $U$ cắt mỗi đường thẳng nằm ngang theo một khoảng, thì $\partial f / \partial x = 0$ trên $U$ thực sự kéo theo $f(x, y)$ chỉ phụ thuộc vào $y$.
:::

::: exercise exr:chain-homogeneous-linear {level=3}
1. Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ thuần nhất bậc 1. Chứng tỏ rằng $f(\mathbf{0}) = 0$. Chứng minh rằng nếu $f$ khả vi tại $\mathbf{0}$ thì $f(\mathbf{x}) = \nabla f(\mathbf{0}) \cdot \mathbf{x}$ với mọi $\mathbf{x}$, nên $f$ tuyến tính.
2. Cho $f(x, y) = x^3 / (x^2 + y^2)$ với $(x, y) \ne (0, 0)$ và $f(0, 0) = 0$. Chứng tỏ rằng $f$ thuần nhất bậc 1 và có đạo hàm theo mọi hướng tại gốc tọa độ, và suy ra từ phần 1 rằng $f$ không khả vi tại gốc tọa độ.
:::

::: exercise exr:chain-hadamard {level=4 source=hadamard1906}
Một ánh xạ có ma trận Jacobi khả nghịch tại mọi điểm chưa chắc là đơn ánh. Hadamard đã tìm ra một điều kiện làm cho nó là một song ánh.

1. Cho $\mathbf{F}(x, y) = (e^x \cos y, \ e^x \sin y)$. Chứng tỏ rằng $\det J_{\mathbf{F}}(x, y) = e^{2x} > 0$ với mọi $(x, y)$, và $\mathbf{F}$ không phải là đơn ánh.
2. Cho $\mathbf{F} \colon \mathbb{R}^n \to \mathbb{R}^n$ khả vi với $\lVert D\mathbf{F}(\mathbf{x}) - I \rVert \le \tfrac12$ với mọi $\mathbf{x}$. Áp dụng @cor:chain-convex-lipschitz cho $\mathbf{G}(\mathbf{x}) = \mathbf{F}(\mathbf{x}) - \mathbf{x}$, và chứng minh rằng $\lVert \mathbf{F}(\mathbf{x}) - \mathbf{F}(\mathbf{y}) \rVert \ge \tfrac12 \lVert \mathbf{x} - \mathbf{y} \rVert$. Suy ra $\mathbf{F}$ là đơn ánh.
3. Định lý Hadamard nói rằng: nếu $\mathbf{F} \colon \mathbb{R}^n \to \mathbb{R}^n$ thuộc lớp $C^1$, $J_{\mathbf{F}}(\mathbf{x})$ khả nghịch với mọi $\mathbf{x}$, và $\lVert J_{\mathbf{F}}(\mathbf{x})^{-1} \rVert \le M$ với mọi $\mathbf{x}$, thì $\mathbf{F}$ là một song ánh của $\mathbb{R}^n$. Chứng tỏ rằng ánh xạ của phần 1 không thỏa mãn cận này.
4. Chứng minh định lý Hadamard với $n = 1$.
:::

## Cùng trao đổi

- Quy tắc dây chuyền hợp các ánh xạ tuyến tính theo cùng thứ tự như chính các ánh xạ. Vì sao trong tích ma trận $J_{\mathbf{g}} J_{\mathbf{f}}$ thì $J_{\mathbf{f}}$ đứng bên phải?
- Ký hiệu cổ điển $\partial z / \partial x$ gọi tên một đại lượng, không phải một hàm. Khi nào điều này có ích, và khi nào nó che giấu việc biến nào được giữ cố định?
- Định lý giá trị trung bình đúng dưới dạng đẳng thức cho các hàm thực và chỉ dưới dạng bất đẳng thức cho các ánh xạ vào $\mathbb{R}^2$. Điều gì trong chứng minh của N1 dùng đến thứ tự của các số thực?
- Đồng nhất thức Euler liên hệ một tính chất dọc theo các tia (tính thuần nhất) với một tính chất tại mỗi điểm (một phương trình vi phân). Bạn có nghĩ ra những tính chất khác mà một hàm có trên toàn bộ một tập vì đạo hàm của nó thỏa mãn một điều kiện tại mỗi điểm không?
