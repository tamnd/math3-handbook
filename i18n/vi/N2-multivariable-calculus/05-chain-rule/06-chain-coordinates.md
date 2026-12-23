---
title: Tọa độ cực, tọa độ trụ và tọa độ cầu
source: content/N2-multivariable-calculus/05-chain-rule/06-chain-coordinates.md
source_hash: "32ef2620"
translator: agent
reviewed_by: ""
---

Màn hình radar cho vị trí của một máy bay bằng khoảng cách $r$ và góc phương vị $\theta$ của nó, chứ không bằng $x$ và $y$. Hai cách mô tả được liên hệ bởi một ánh xạ, và quy tắc dây chuyền biến các đạo hàm trong cách mô tả này thành các đạo hàm trong cách mô tả kia.

::: definition def:polar-map (Tọa độ cực)
Ánh xạ tọa độ cực là $\mathbf{P} \colon (0, \infty) \times \mathbb{R} \to \mathbb{R}^2$,
$$ \mathbf{P}(r, \theta) = (r \cos\theta, \ r \sin\theta) . $$
Các số $r$ và $\theta$ với $(x, y) = \mathbf{P}(r, \theta)$ là **tọa độ cực** của điểm $(x, y)$.
:::

::: lean def:polar-map
:::

Mỗi điểm khác gốc tọa độ có tọa độ cực $r = \sqrt{x^2 + y^2}$ và một góc $\theta$, duy nhất sai khác một bội của $2\pi$. Trên dải $(0, \infty) \times (-\pi, \pi)$, ánh xạ $\mathbf{P}$ là một song ánh lên mặt phẳng bỏ đi nửa đường thẳng $\{(x, 0) : x \le 0\}$. Ma trận Jacobi và định thức của nó là
$$ J_{\mathbf{P}}(r, \theta) = \begin{bmatrix} \cos\theta & -r \sin\theta \\ \sin\theta & r \cos\theta \end{bmatrix}, \qquad \det J_{\mathbf{P}}(r, \theta) = r \cos^2\theta + r \sin^2\theta = r . $$ {#eq:chain-polar-jacobian}
Các cột là vận tốc của các đường tọa độ: cột thứ nhất, $(\cos\theta, \sin\theta)$, là vectơ đơn vị dọc theo tia, và cột thứ hai, $r(-\sin\theta, \cos\theta)$, là vận tốc dọc theo đường tròn bán kính $r$. Hai cột trực giao, có độ dài 1 và $r$. Vậy $\mathbf{P}$ biến một hình chữ nhật nhỏ với các cạnh $\Delta r$ và $\Delta\theta$ thành một mảnh cong của một hình vành khăn, gần với một hình chữ nhật có các cạnh $\Delta r$ và $r \, \Delta\theta$. Diện tích của nó vào khoảng $r \, \Delta r \, \Delta\theta$, như @fig:chain-polar-grid cho thấy. Chương 11 xây dựng phép đổi biến trong tích phân kép dựa trên thừa số $r$ này.

::: figure fig:chain-polar-grid {fig=n2-polar-grid width=0.95}
Ánh xạ tọa độ cực. (a) Một lưới của hình chữ nhật $0.5 \le r \le 2$, $0 \le \theta \le \pi/2$ trong mặt phẳng $(r, \theta)$, với một ô nhỏ được tô đậm. (b) Ảnh của nó qua $\mathbf{P}$: các tia và các phần tư đường tròn. Ô được tô đậm biến thành một mảnh của hình vành khăn với các cạnh $\Delta r$ và khoảng $r \, \Delta\theta$, nên các ô xa gốc tọa độ có ảnh lớn hơn. Thừa số là $\det J_{\mathbf{P}} = r$.
:::

## Đạo hàm trong tọa độ cực

Cho $u(x, y)$ khả vi, và cho $v(r, \theta) = u(r\cos\theta, r\sin\theta)$ là cùng hàm đó trong tọa độ cực. Theo @eq:chain-classical,
$$ \frac{\partial v}{\partial r} = \cos\theta \, \frac{\partial u}{\partial x} + \sin\theta \, \frac{\partial u}{\partial y}, \qquad \frac{\partial v}{\partial \theta} = -r\sin\theta \, \frac{\partial u}{\partial x} + r\cos\theta \, \frac{\partial u}{\partial y} . $$ {#eq:chain-polar-partials}
Dưới dạng ma trận, đây là $\begin{bmatrix} v_r & v_\theta \end{bmatrix} = \begin{bmatrix} u_x & u_y \end{bmatrix} J_{\mathbf{P}}$. Công thức thứ nhất nói rằng $\partial v / \partial r$ là đạo hàm của $u$ theo hướng đơn vị $(\cos\theta, \sin\theta)$ dọc theo tia. Công thức thứ hai nói rằng $\frac{1}{r} \partial v / \partial \theta$ là đạo hàm của $u$ theo hướng đơn vị trực giao $(-\sin\theta, \cos\theta)$. Hai vectơ đơn vị này lập thành một cơ sở trực chuẩn, nên tổng bình phương hai thành phần của $\nabla u$ bằng bình phương độ dài của nó:
$$ \lVert \nabla u \rVert^2 = \Big( \frac{\partial v}{\partial r} \Big)^2 + \frac{1}{r^2} \Big( \frac{\partial v}{\partial \theta} \Big)^2 . $$ {#eq:chain-polar-gradient}
Với $u = x^2 + y^2$ ta được $v = r^2$, $v_r = 2r$, $v_\theta = 0$, và $\lVert \nabla u \rVert^2 = 4r^2 = 4(x^2 + y^2)$, như một phép tính trực tiếp xác nhận. Với $u = y/x$ trên $x > 0$ ta được $v = \tan\theta$, chỉ phụ thuộc vào $\theta$, và $\lVert \nabla u \rVert^2 = \sec^4\theta / r^2$.

## Tọa độ trụ

Trong không gian, giữ nguyên $z$ và dùng tọa độ cực trong mặt phẳng $(x, y)$. Ánh xạ tọa độ trụ là
$$ \mathbf{C}(r, \theta, z) = (r\cos\theta, \ r\sin\theta, \ z), \qquad J_{\mathbf{C}} = \begin{bmatrix} \cos\theta & -r\sin\theta & 0 \\ \sin\theta & r\cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad \det J_{\mathbf{C}} = r . $$ {#eq:chain-cylindrical}
Các số $(r, \theta, z)$ là **tọa độ trụ** của điểm. Các tập $r = \text{const}$ là các mặt trụ quanh trục $z$, và đó là nguồn gốc của tên gọi; xem @fig:chain-cylindrical-coordinates.

::: figure fig:chain-cylindrical-coordinates {fig=n2-cylindrical-coordinates width=0.6}
Tọa độ trụ của một điểm $\mathbf{p}$ trong không gian. Điểm nằm trên mặt trụ bán kính $r$ quanh trục $z$, ở độ cao $z$, và hình chiếu của nó trên mặt phẳng $(x, y)$ có góc cực $\theta$.
:::

## Tọa độ cầu

Một điểm trên Trái Đất được cho bởi vĩ độ và kinh độ của nó. Trong toán học, ta đo góc từ cực bắc thay vì từ xích đạo.

::: definition def:spherical-map (Tọa độ cầu)
Ánh xạ tọa độ cầu là $\mathbf{S} \colon (0, \infty) \times (0, \pi) \times \mathbb{R} \to \mathbb{R}^3$,
$$ \mathbf{S}(\rho, \varphi, \theta) = (\rho \sin\varphi \cos\theta, \ \rho \sin\varphi \sin\theta, \ \rho \cos\varphi) . $$
Các số $(\rho, \varphi, \theta)$ là **tọa độ cầu** của điểm $\mathbf{S}(\rho, \varphi, \theta)$: $\rho$ là khoảng cách từ điểm đó tới gốc tọa độ và $\varphi$ là góc của nó tính từ nửa trục $z$ dương. Góc $\theta$ là góc cực của hình chiếu của nó trên mặt phẳng $(x, y)$.
:::

::: lean def:spherical-map
:::

@fig:chain-spherical-coordinates cho thấy ba tọa độ. Sách vật lý thường đổi chỗ tên $\varphi$ và $\theta$, nên hãy kiểm tra quy ước của mỗi cuốn sách. Ma trận Jacobi của $\mathbf{S}$ là
$$ J_{\mathbf{S}} = \begin{bmatrix} \sin\varphi\cos\theta & \rho\cos\varphi\cos\theta & -\rho\sin\varphi\sin\theta \\ \sin\varphi\sin\theta & \rho\cos\varphi\sin\theta & \rho\sin\varphi\cos\theta \\ \cos\varphi & -\rho\sin\varphi & 0 \end{bmatrix} . $$

::: figure fig:chain-spherical-coordinates {fig=n2-spherical-coordinates width=0.6}
Tọa độ cầu của một điểm $\mathbf{p}$. Đoạn thẳng từ gốc tọa độ tới $\mathbf{p}$ có độ dài $\rho$ và tạo với trục $z$ góc $\varphi$. Hình chiếu của nó trên mặt phẳng $(x, y)$ có độ dài $\rho\sin\varphi$ và góc cực $\theta$, và độ cao của $\mathbf{p}$ là $\rho\cos\varphi$.
:::

Ta có thể khai triển định thức của $J_{\mathbf{S}}$ theo hàng cuối của nó. Quy tắc dây chuyền cho một cách ngắn hơn. Điểm $\mathbf{S}(\rho, \varphi, \theta)$ có tọa độ trụ $r = \rho\sin\varphi$, cùng $\theta$, và $z = \rho\cos\varphi$. Vậy $\mathbf{S} = \mathbf{C} \circ \mathbf{Q}$, với $\mathbf{Q}(\rho, \varphi, \theta) = (\rho\sin\varphi, \ \theta, \ \rho\cos\varphi)$ theo thứ tự $(r, \theta, z)$.

::: proposition prop:chain-spherical-determinant (Định thức của ánh xạ tọa độ cầu)
$\det J_{\mathbf{S}}(\rho, \varphi, \theta) = \rho^2 \sin\varphi$.
:::

::: proof
Ma trận Jacobi của $\mathbf{Q}$ là
$$ J_{\mathbf{Q}} = \begin{bmatrix} \sin\varphi & \rho\cos\varphi & 0 \\ 0 & 0 & 1 \\ \cos\varphi & -\rho\sin\varphi & 0 \end{bmatrix} . $$
Khai triển theo hàng thứ hai: phần tử khác 0 duy nhất là số 1 ở hàng 2 và cột 3, với dấu $(-1)^{2+3} = -1$, nên
$$ \det J_{\mathbf{Q}} = -\det \begin{bmatrix} \sin\varphi & \rho\cos\varphi \\ \cos\varphi & -\rho\sin\varphi \end{bmatrix} = -(-\rho\sin^2\varphi - \rho\cos^2\varphi) = \rho . $$
Theo @eq:chain-det và @eq:chain-cylindrical, $\det J_{\mathbf{S}} = \det J_{\mathbf{C}}(\mathbf{Q}) \cdot \det J_{\mathbf{Q}} = \rho\sin\varphi \cdot \rho$.
:::

::: lean prop:chain-spherical-determinant
:::

Thừa số $\rho^2\sin\varphi$ có một hình ảnh. Một hình hộp nhỏ với các cạnh $\Delta\rho$, $\Delta\varphi$ và $\Delta\theta$ biến thành một mảnh của một lớp vỏ cầu với các cạnh khoảng $\Delta\rho$, $\rho\,\Delta\varphi$ dọc theo một kinh tuyến, và $\rho\sin\varphi\,\Delta\theta$ dọc theo một vĩ tuyến. Vĩ tuyến đó có bán kính $\rho\sin\varphi$. Tích của ba cạnh là $\rho^2\sin\varphi \, \Delta\rho \, \Delta\varphi \, \Delta\theta$.

::: check chk:chain-coordinates
1. Tìm tọa độ cực của $(-1, \sqrt 3)$ và tọa độ cầu của $(0, 1, 1)$.
2. Cho $u(x, y) = x$. Tìm $v(r, \theta)$ và kiểm tra @eq:chain-polar-gradient.
:::
