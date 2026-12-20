---
title: Đạo hàm riêng cấp hai và ma trận Hesse
source: content/N2-multivariable-calculus/06-higher-derivatives/01-hder-hessian.md
source_hash: "39c4871c"
translator: agent
reviewed_by: ""
---

Cho $U \subseteq \mathbb{R}^n$ mở và $f \colon U \to \mathbb{R}$. Nếu đạo hàm riêng $\partial_i f = \partial f / \partial x_i$ (@def:partial-derivative) tồn tại trên $U$, nó lại là một hàm trên $U$, và nó có thể có các đạo hàm riêng của chính nó. Ta viết
$$ \partial_j \partial_i f = \frac{\partial^2 f}{\partial x_j \, \partial x_i} = \frac{\partial}{\partial x_j} \Big( \frac{\partial f}{\partial x_i} \Big) $$ {#eq:hder-second-partial}
cho đạo hàm riêng theo $x_j$ của đạo hàm riêng theo $x_i$. Thứ tự là quan trọng trong ký hiệu: toán tử gần $f$ nhất tác động trước. Với hai biến ta cũng viết $f_x = \partial f / \partial x$ và $f_{xy} = (f_x)_y = \partial^2 f / \partial y \, \partial x$. Các đạo hàm riêng $\partial_j \partial_i f$ với $i \ne j$ là các **đạo hàm riêng hỗn hợp** của $f$.

::: example ex:hder-first-hessian (Tính tay các đạo hàm riêng cấp hai)
Cho $f(x, y) = x^3 y + y^2$. Khi đó $f_x = 3x^2 y$ và $f_y = x^3 + 2y$, và
$$ f_{xx} = 6xy, \qquad f_{xy} = 3x^2, \qquad f_{yx} = 3x^2, \qquad f_{yy} = 2 . $$
Hai đạo hàm riêng hỗn hợp bằng nhau. Tại $(1, 2)$ bốn số này là $12$, $3$, $3$ và $2$.
:::

$n^2$ đạo hàm riêng cấp hai tại một điểm lấp đầy một ma trận vuông.

::: definition def:hessian (Ma trận Hesse)
Cho $U \subseteq \mathbb{R}^n$ mở, $f \colon U \to \mathbb{R}$, và $\mathbf{a} \in U$. Giả sử các đạo hàm riêng $\partial_i f$ tồn tại gần $\mathbf{a}$ và mọi đạo hàm riêng cấp hai $\partial_j \partial_i f(\mathbf{a})$ tồn tại. **Ma trận Hesse** của $f$ tại $\mathbf{a}$ là ma trận cỡ $n \times n$
$$ H_f(\mathbf{a}) = \begin{bmatrix} \partial_1 \partial_1 f(\mathbf{a}) & \cdots & \partial_n \partial_1 f(\mathbf{a}) \\ \vdots & & \vdots \\ \partial_1 \partial_n f(\mathbf{a}) & \cdots & \partial_n \partial_n f(\mathbf{a}) \end{bmatrix} , $$
có phần tử ở hàng $i$ và cột $j$ là $\partial_j \partial_i f(\mathbf{a})$.
:::

::: lean def:hessian
:::

Hàng $i$ của $H_f(\mathbf{a})$ chứa các đạo hàm riêng của hàm $\partial_i f$, nên nó là gradient của $\partial_i f$ tại $\mathbf{a}$ viết thành một hàng. Vậy ma trận Hesse là ma trận Jacobi của gradient (@def:jacobian-matrix):
$$ H_f(\mathbf{a}) = J_{\nabla f}(\mathbf{a}) . $$ {#eq:hder-hessian-jacobian}
Khi $\nabla f$ khả vi tại $\mathbf{a}$, đạo hàm của nó là ánh xạ tuyến tính có ma trận $H_f(\mathbf{a})$ (@thm:jacobian-represents-derivative). Gradient cho biết $f$ thay đổi thế nào, còn ma trận Hesse cho biết gradient thay đổi thế nào.

::: example ex:hder-hessian-three (Một ma trận Hesse ba biến)
Cho $f(x, y, z) = xyz + x^2$. Khi đó $\nabla f = (yz + 2x, \ xz, \ xy)$, và ma trận Hesse là
$$ H_f(x, y, z) = \begin{bmatrix} 2 & z & y \\ z & 0 & x \\ y & x & 0 \end{bmatrix} . $$
Tại $(1, 1, 1)$ mọi phần tử của ma trận bằng 1 trừ đường chéo $2, 0, 0$. Nó đối xứng, như trong @ex:hder-first-hessian.
:::

::: example ex:hder-quadratic-hessian (Ma trận Hesse của một hàm bậc hai)
Cho $A$ là một ma trận đối xứng cỡ $n \times n$, $\mathbf{b} \in \mathbb{R}^n$, và $f(\mathbf{x}) = \tfrac12 \mathbf{x}^{\mathsf T} A \mathbf{x} + \mathbf{b} \cdot \mathbf{x}$. Theo tọa độ $f(\mathbf{x}) = \tfrac12 \sum_{k, l} a_{kl} x_k x_l + \sum_k b_k x_k$. Số hạng $a_{kl} x_k x_l$ đóng góp $a_{il} x_l$ vào $\partial_i f$ khi $k = i$, và $a_{ki} x_k$ khi $l = i$. Với $a_{ki} = a_{ik}$ điều này cho
$$ \partial_i f(\mathbf{x}) = \sum_{l} a_{il} x_l + b_i , \qquad \nabla f(\mathbf{x}) = A\mathbf{x} + \mathbf{b} , \qquad H_f(\mathbf{x}) = A . $$
Vậy ma trận Hesse của một hàm bậc hai là hằng, và nó là ma trận của dạng toàn phương (@def:quadratic-form). Hàm bậc hai $\tfrac12 \mathbf{x}^{\mathsf T} A \mathbf{x}$ là một cái bát, một cái chỏm hoặc một yên ngựa tùy theo dấu của các trị riêng của $A$, như @fig:hder-hessian-shapes cho thấy. @sec:hder-taylor chứng tỏ rằng gần một điểm, mỗi hàm thuộc lớp $C^2$ trông giống một hàm bậc hai, với ma trận Hesse của nó ở vị trí của $A$.
:::

Trong cả ba ví dụ, ma trận Hesse đối xứng: $\partial_j \partial_i f = \partial_i \partial_j f$. Đây không phải là ngẫu nhiên, và mục tiếp theo chứng minh điều này dưới một điều kiện liên tục. Không có điều kiện đó thì nó sai.

::: check chk:hder-hessian
1. Tìm ma trận Hesse của $f(x, y) = e^{x} \sin y$ tại $(0, \pi/2)$.
2. Cho $f(x, y) = x^2 y^3$. Tính $f_{xy}$ và $f_{yx}$ và kiểm tra rằng chúng bằng nhau.
:::
