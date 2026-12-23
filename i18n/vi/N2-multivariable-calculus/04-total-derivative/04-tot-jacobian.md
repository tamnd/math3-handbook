---
title: Ma trận Jacobi
source: content/N2-multivariable-calculus/04-total-derivative/04-tot-jacobian.md
source_hash: "7c403cb9"
translator: agent
reviewed_by: ""
---

Đạo hàm toàn phần $D\mathbf{f}(\mathbf{a})$ là một ánh xạ tuyến tính từ $\mathbb{R}^n$ vào $\mathbb{R}^m$. Theo @thm:matrix-of-map nó có một ma trận cỡ $m \times n$, mà các cột là các ảnh $D\mathbf{f}(\mathbf{a})\mathbf{e}_j$ của các vectơ cơ sở chính tắc. Theo @prop:tot-directional-linear các cột này là các đạo hàm riêng $\partial_j \mathbf{f}(\mathbf{a})$. Vậy các đạo hàm riêng cho ma trận của đạo hàm.

::: definition def:jacobian-matrix (Ma trận Jacobi)
Cho $\mathbf{f} = (f_1, \dots, f_m) \colon U \to \mathbb{R}^m$ có mọi đạo hàm riêng tại $\mathbf{a} \in U$. **Ma trận Jacobi** của $\mathbf{f}$ tại $\mathbf{a}$ là ma trận cỡ $m \times n$
$$ J_{\mathbf{f}}(\mathbf{a}) = \begin{pmatrix} \partial_1 f_1(\mathbf{a}) & \cdots & \partial_n f_1(\mathbf{a}) \\ \vdots & & \vdots \\ \partial_1 f_m(\mathbf{a}) & \cdots & \partial_n f_m(\mathbf{a}) \end{pmatrix} . $$ {#eq:tot-jacobian}
:::

::: lean def:jacobian-matrix
:::

Phần tử ở hàng $i$ và cột $j$ là $\partial_j f_i(\mathbf{a})$. Hàng $i$ chứa các đạo hàm riêng của tọa độ $f_i$, và cột $j$ là vectơ $\partial_j \mathbf{f}(\mathbf{a})$. Với $m = n$ định thức của $J_{\mathbf{f}}(\mathbf{a})$ là định thức Jacobi, đo cách $\mathbf{f}$ thay đổi diện tích và thể tích gần $\mathbf{a}$. Chương 11 dùng nó để đổi biến trong tích phân.

::: theorem thm:jacobian-represents-derivative (Ma trận Jacobi biểu diễn đạo hàm)
Cho $\mathbf{f} \colon U \to \mathbb{R}^m$ khả vi tại $\mathbf{a}$. Khi đó mọi đạo hàm riêng của $\mathbf{f}$ tồn tại tại $\mathbf{a}$, và
$$ D\mathbf{f}(\mathbf{a})\mathbf{h} = J_{\mathbf{f}}(\mathbf{a})\mathbf{h} \qquad \text{với mọi } \mathbf{h} \in \mathbb{R}^n . $$ {#eq:tot-jacobian-derivative}
:::

::: proof
Theo @prop:tot-directional-linear đạo hàm riêng $\partial_j \mathbf{f}(\mathbf{a})$ tồn tại và bằng $D\mathbf{f}(\mathbf{a})\mathbf{e}_j$. Các tọa độ của nó là các số $\partial_j f_i(\mathbf{a})$, nên nó là cột $j$ của $J_{\mathbf{f}}(\mathbf{a})$. Theo @thm:matrix-of-map, ma trận có các cột $D\mathbf{f}(\mathbf{a})\mathbf{e}_j$ là ma trận của $D\mathbf{f}(\mathbf{a})$.
:::

::: lean thm:jacobian-represents-derivative
:::

Vậy với một ánh xạ khả vi, ta tính đạo hàm bằng các đạo hàm riêng, là các đạo hàm theo một biến. Theo tọa độ, @eq:tot-jacobian-derivative nói rằng
$$ \mathbf{f}(\mathbf{a} + \mathbf{h}) \approx \mathbf{f}(\mathbf{a}) + J_{\mathbf{f}}(\mathbf{a})\mathbf{h} , \qquad f_i(\mathbf{a} + \mathbf{h}) \approx f_i(\mathbf{a}) + \sum_{j=1}^n \partial_j f_i(\mathbf{a}) \, h_j , $$
với một sai số nhỏ so với $\lVert \mathbf{h} \rVert$.

::: pitfall pit:tot-jacobian-exists (Có ma trận Jacobi chưa làm cho ánh xạ khả vi)
@thm:jacobian-represents-derivative chỉ đi theo một chiều. Hàm $f$ của @ex:tot-bad-function có ma trận Jacobi $(0 \;\; 0)$ tại gốc tọa độ, và nó không khả vi tại đó. Trước khi dùng $J_{\mathbf{f}}(\mathbf{a})$ làm đạo hàm, hãy kiểm tra rằng $\mathbf{f}$ khả vi tại $\mathbf{a}$. @sec:tot-c1 cho cách kiểm tra thông thường.
:::

::: example ex:tot-jacobian-examples (Các ma trận Jacobi)
1. Với $\mathbf{f}(x, y, z) = (xyz, \; x^2 + z)$ ta được ma trận cỡ $2 \times 3$
$$ J_{\mathbf{f}}(x, y, z) = \begin{pmatrix} yz & xz & xy \\ 2x & 0 & 1 \end{pmatrix} . $$
2. Với một hàm $f \colon U \to \mathbb{R}$ ma trận Jacobi là một hàng, $J_f(\mathbf{a}) = \big(\partial_1 f(\mathbf{a}) \;\; \cdots \;\; \partial_n f(\mathbf{a})\big)$. Với $f(x, y) = xy$ nó là $(y \;\; x)$, khớp với @ex:tot-derivative-examples.
3. Với một đường cong $\boldsymbol{\gamma} \colon I \to \mathbb{R}^m$ ta có $n = 1$, và ma trận Jacobi là cột $\boldsymbol{\gamma}'(t)$ của Chương 3. Với $n = m = 1$ nó là ma trận cỡ $1 \times 1$ $(f'(a))$ của N1.
4. Với ánh xạ $\mathbf{f}(\mathbf{x}) = A\mathbf{x} + \mathbf{b}$ ma trận Jacobi bằng $A$ tại mọi điểm.
:::

::: example ex:tot-polar-jacobian (Tọa độ cực)
Ánh xạ $\mathbf{P}(r, \theta) = (r\cos\theta, \; r\sin\theta)$ đưa tọa độ cực tới điểm của mặt phẳng. Ma trận Jacobi của nó là
$$ J_{\mathbf{P}}(r, \theta) = \begin{pmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{pmatrix} , \qquad \det J_{\mathbf{P}}(r, \theta) = r . $$
Cột thứ nhất là vectơ đơn vị chĩa ra xa gốc tọa độ, và cột thứ hai là $r$ lần vectơ đơn vị quay ngược chiều kim đồng hồ. @thm:c1-implies-differentiable cho thấy $\mathbf{P}$ khả vi, nên $D\mathbf{P}(r, \theta)$ là ma trận này.

@fig:tot-jacobian-grid cho thấy điều này có nghĩa là gì. Một hình vuông nhỏ $[r, r + \delta] \times [\theta, \theta + \delta]$ trong mặt phẳng $(r, \theta)$ biến thành một mảnh của một hình vành khăn. Mảnh này gần với hình bình hành mà $J_{\mathbf{P}}(r, \theta)$ tạo ra từ hình vuông, và diện tích của nó gần bằng $r\delta^2$.
:::

::: figure fig:tot-jacobian-grid {fig=n2-jacobian-grid width=0.9}
(a) Một lưới các hình vuông cạnh $\delta = 0.15$ trong mặt phẳng $(r, \theta)$, với hình vuông tại $(r, \theta) = (1, 0.6)$ được đánh dấu. (b) Ảnh của các đường lưới qua $\mathbf{P}$, là các đường tròn và các tia. Hình vuông được đánh dấu biến thành mảnh tô đậm của một hình vành khăn. Hình bình hành nét đứt là $\mathbf{P}(1, 0.6) + J_{\mathbf{P}}(1, 0.6)\,[0, \delta]^2$. Diện tích của mảnh là $0.0242$, và diện tích của hình bình hành là $r\delta^2 = 0.0225$.
:::

::: check chk:tot-jacobian
Tìm ma trận Jacobi của $\mathbf{f}(x, y) = (x + y, \; xy, \; e^x)$ tại điểm $(0, 1)$.
:::
