---
title: Quy tắc dây chuyền dưới dạng ma trận
source: content/N2-multivariable-calculus/05-chain-rule/02-chain-matrices.md
source_hash: "cfb63cf5"
translator: agent
reviewed_by: ""
---

A1 đã chứng minh rằng ma trận của hợp các ánh xạ tuyến tính là tích các ma trận của chúng (@thm:composition-matrix). Cùng với quy tắc dây chuyền, điều này trở thành một quy tắc cho các ma trận Jacobi.

::: theorem thm:jacobian-product (Ma trận Jacobi của một hàm hợp)
Với các giả thiết của @thm:chain-rule-rn,
$$ J_{\mathbf{g} \circ \mathbf{f}}(\mathbf{a}) = J_{\mathbf{g}}(\mathbf{f}(\mathbf{a})) \, J_{\mathbf{f}}(\mathbf{a}) . $$
Theo các phần tử, với $i = 1, \dots, p$ và $j = 1, \dots, n$,
$$ \frac{\partial (g_i \circ \mathbf{f})}{\partial x_j}(\mathbf{a}) = \sum_{k=1}^{m} \frac{\partial g_i}{\partial y_k}(\mathbf{f}(\mathbf{a})) \, \frac{\partial f_k}{\partial x_j}(\mathbf{a}) . $$ {#eq:chain-entries}
:::

::: proof
Theo @thm:jacobian-represents-derivative, $J_{\mathbf{f}}(\mathbf{a})$ là ma trận của $D\mathbf{f}(\mathbf{a})$, và điều tương tự đúng cho $\mathbf{g}$ tại $\mathbf{f}(\mathbf{a})$ và cho $\mathbf{g} \circ \mathbf{f}$ tại $\mathbf{a}$. Theo @thm:chain-rule-rn, $D(\mathbf{g} \circ \mathbf{f})(\mathbf{a})$ là hợp $D\mathbf{g}(\mathbf{f}(\mathbf{a})) \circ D\mathbf{f}(\mathbf{a})$, và theo @thm:composition-matrix ma trận của nó là tích của hai ma trận. Công thức @eq:chain-entries là quy tắc tính phần tử ở hàng $i$ và cột $j$ của một tích (@def:matrix-product).
:::

::: lean thm:jacobian-product
:::

Các cỡ khớp nhau: $J_{\mathbf{g}}$ cỡ $p \times m$ và $J_{\mathbf{f}}$ cỡ $m \times n$, nên tích có cỡ $p \times n$, đúng cỡ ma trận Jacobi của một ánh xạ từ $\mathbb{R}^n$ vào $\mathbb{R}^p$. Chỉ số $k$ của tổng chạy qua các biến trung gian, là $m$ tọa độ của $\mathbb{R}^m$.

::: example ex:chain-matrix-example (Tích của một ma trận $2 \times 3$ và một ma trận $3 \times 2$)
Cho $\mathbf{f}(s, t) = (st, \ s + t, \ t^2)$ từ $\mathbb{R}^2$ vào $\mathbb{R}^3$, và $\mathbf{g}(x, y, z) = (xz, \ x + y^2)$ từ $\mathbb{R}^3$ vào $\mathbb{R}^2$. Tại $(s, t) = (1, 2)$ ta có $\mathbf{f}(1, 2) = (2, 3, 4)$ và
$$ J_{\mathbf{g}}(2, 3, 4) J_{\mathbf{f}}(1, 2) = \begin{bmatrix} z & 0 & x \\ 1 & 2y & 0 \end{bmatrix} \begin{bmatrix} t & s \\ 1 & 1 \\ 0 & 2t \end{bmatrix} = \begin{bmatrix} 4 & 0 & 2 \\ 1 & 6 & 0 \end{bmatrix} \begin{bmatrix} 2 & 1 \\ 1 & 1 \\ 0 & 4 \end{bmatrix} = \begin{bmatrix} 8 & 12 \\ 8 & 7 \end{bmatrix} . $$
Để kiểm tra, $\mathbf{g}(\mathbf{f}(s, t)) = \big( st^3, \ st + (s + t)^2 \big)$. Các đạo hàm riêng của nó tại $(1, 2)$ là $t^3 = 8$ và $3st^2 = 12$ ở hàng thứ nhất, và $t + 2(s + t) = 8$ và $s + 2(s + t) = 7$ ở hàng thứ hai.
:::

## Ba trường hợp đặc biệt

*Một hàm dọc theo một đường cong.* Cho $\boldsymbol{\gamma} \colon I \to U$ là một đường cong khả vi trên một khoảng mở $I$ và $f \colon U \to \mathbb{R}$ khả vi. Khi đó $J_{\boldsymbol{\gamma}}(t)$ là cột $\boldsymbol{\gamma}'(t)$, vận tốc của @def:cur-velocity, và $J_f$ là hàng $\nabla f^{\mathsf T}$. Tích của chúng là một số:
$$ (f \circ \boldsymbol{\gamma})'(t) = \nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) = \sum_{k=1}^{n} \frac{\partial f}{\partial x_k}(\boldsymbol{\gamma}(t)) \, \gamma_k'(t) . $$ {#eq:chain-along-curve}
@sec:chain-classical vẽ công thức này và dùng nó cho các tập mức.

*Định thức.* Với $n = m = p$ các ma trận Jacobi là ma trận vuông. Định thức của một tích là tích các định thức (@thm:det-product), nên
$$ \det J_{\mathbf{g} \circ \mathbf{f}}(\mathbf{a}) = \det J_{\mathbf{g}}(\mathbf{f}(\mathbf{a})) \, \det J_{\mathbf{f}}(\mathbf{a}) . $$ {#eq:chain-det}
A1 hiểu $|\det A|$ là hệ số mà $A$ nhân vào diện tích và thể tích (@thm:det-volume). Gần $\mathbf{a}$, ánh xạ $\mathbf{f}$ gần với ánh xạ tuyến tính $D\mathbf{f}(\mathbf{a})$, nên nó nhân các diện tích nhỏ với khoảng $|\det J_{\mathbf{f}}(\mathbf{a})|$. Khi đó @eq:chain-det nói rằng các hệ số của hai ánh xạ nhân với nhau. @sec:chain-coordinates dùng @eq:chain-det để tìm định thức của ánh xạ tọa độ cầu, và Chương 11 biến hệ số này thành phép đổi biến trong tích phân.

*Ánh xạ ngược.* Cho $\mathbf{f} \colon U \to V$ là một song ánh giữa các tập mở của $\mathbb{R}^n$, khả vi tại $\mathbf{a}$, và giả sử ánh xạ ngược $\mathbf{f}^{-1}$ của nó khả vi tại $\mathbf{b} = \mathbf{f}(\mathbf{a})$. Hợp $\mathbf{f}^{-1} \circ \mathbf{f}$ là ánh xạ đồng nhất của $U$, có ma trận Jacobi là ma trận đơn vị $I$. Vậy @thm:jacobian-product cho
$$ J_{\mathbf{f}^{-1}}(\mathbf{b}) \, J_{\mathbf{f}}(\mathbf{a}) = I . $$
Do đó $J_{\mathbf{f}}(\mathbf{a})$ khả nghịch, và $J_{\mathbf{f}^{-1}}(\mathbf{b}) = J_{\mathbf{f}}(\mathbf{a})^{-1}$ (@def:inverse-matrix). Với một biến đây là quy tắc $(f^{-1})'(b) = 1/f'(a)$. Lập luận này giả thiết rằng $\mathbf{f}^{-1}$ khả vi. Chương 8 chứng minh rằng điều này đúng gần $\mathbf{a}$ khi $\mathbf{f}$ thuộc lớp $C^1$ và $\det J_{\mathbf{f}}(\mathbf{a}) \ne 0$.

::: example ex:chain-affine (Ánh xạ affine)
Cho $\mathbf{f}(\mathbf{x}) = A\mathbf{x} + \mathbf{c}$ với một ma trận $A$ cỡ $m \times n$. Khi đó $\mathbf{f}(\mathbf{a} + \mathbf{h}) = \mathbf{f}(\mathbf{a}) + A\mathbf{h}$ với phần dư $\mathbf{0}$, nên $J_{\mathbf{f}}(\mathbf{a}) = A$ tại mọi điểm. Với $g \colon \mathbb{R}^m \to \mathbb{R}$, hàm $g(A\mathbf{x} + \mathbf{c})$ có gradient $A^{\mathsf T} \nabla g(A\mathbf{x} + \mathbf{c})$, là chuyển vị của hàng $\nabla g^{\mathsf T} A$. Chẳng hạn, $\nabla \big( \sin(2x + 3y) \big) = \cos(2x + 3y) \, (2, 3)$.
:::

::: check chk:chain-matrices
1. Cho $\mathbf{f} \colon \mathbb{R}^3 \to \mathbb{R}^2$ và $\mathbf{g} \colon \mathbb{R}^2 \to \mathbb{R}^4$. Các ma trận $J_{\mathbf{f}}$, $J_{\mathbf{g}}$ và $J_{\mathbf{g} \circ \mathbf{f}}$ có cỡ bao nhiêu?
2. Cho $\mathbf{f}(x, y) = (x^2 - y^2, \ 2xy)$. Tìm $\det J_{\mathbf{f}}(x, y)$, rồi tìm $\det J_{\mathbf{f} \circ \mathbf{f}}(1, 1)$ bằng @eq:chain-det.
:::
