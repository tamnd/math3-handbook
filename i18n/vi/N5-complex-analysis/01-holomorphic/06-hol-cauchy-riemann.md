---
title: Các phương trình Cauchy-Riemann
source: content/N5-complex-analysis/01-holomorphic/06-hol-cauchy-riemann.md
source_hash: "4fc943f9"
translator: agent
reviewed_by: ""
---

Một hàm $f \colon U \to \mathbb{C}$ trên một tập mở $U \subseteq \mathbb{C}$ cũng là một ánh xạ từ một tập con của $\mathbb{R}^2$ vào $\mathbb{R}^2$. Ta viết $f = u + iv$ với các hàm thực $u = \operatorname{Re} f$ và $v = \operatorname{Im} f$ của $(x, y)$, trong đó $z = x + iy$. N2 cho ánh xạ này một [[total-derivative|đạo hàm toàn phần]] (@def:total-derivative), một ánh xạ tuyến tính của $\mathbb{R}^2$ với [[jacobian-matrix|ma trận Jacobi]]
$$ J = \begin{pmatrix} u_x & u_y \\ v_x & v_y \end{pmatrix} . $$
Mục này tìm xem đạo hàm thực nào là đạo hàm phức.

## Các phương trình

Theo @sec:hol-polar, phép nhân với $c = p + iq$ là ánh xạ tuyến tính của $\mathbb{R}^2$ có ma trận @eq:hol-rotation-matrix, ma trận này có các phần tử bằng nhau trên đường chéo và các phần tử đối nhau ngoài đường chéo. Một ánh xạ tuyến tính $\mathbb{R}^2 \to \mathbb{R}^2$ là phép nhân với một số phức khi và chỉ khi ma trận của nó có dạng này.

::: theorem thm:hol-cauchy-riemann (Các phương trình Cauchy-Riemann)
Cho $f = u + iv$ trên tập mở $U$, và $a \in U$. Khi đó $f$ khả vi phức tại $a$ khi và chỉ khi $f$ có đạo hàm toàn phần tại $a$ và các đạo hàm riêng của nó tại $a$ thỏa
$$ u_x = v_y, \qquad u_y = -v_x . $$ {#eq:hol-cauchy-riemann}
Khi đó $f'(a) = u_x + i v_x = v_y - i u_y$, và định thức Jacobi tại $a$ bằng $|f'(a)|^2$.
:::

::: proof
Đồng nhất $h = s + it$ với vectơ $(s, t)$. Giả sử $f'(a) = c = p + iq$ tồn tại. Theo @prop:hol-linear-approximation, $f(a + h) = f(a) + ch + o(|h|)$, và $h \mapsto ch$ là tuyến tính. Vậy $f$ có đạo hàm toàn phần $h \mapsto ch$ tại $a$, với ma trận @eq:hol-rotation-matrix. Theo @thm:jacobian-represents-derivative, các phần tử của ma trận là các đạo hàm riêng: $u_x = p = v_y$ và $v_x = q = -u_y$.

Ngược lại, giả sử đạo hàm toàn phần tồn tại và @eq:hol-cauchy-riemann đúng. Đặt $p = u_x(a)$ và $q = v_x(a)$. Khi đó ma trận Jacobi là $\begin{pmatrix} p & -q \\ q & p \end{pmatrix}$, nên đạo hàm toàn phần là $h \mapsto ch$ với $c = p + iq$. Theo định nghĩa của đạo hàm toàn phần, $|f(a + h) - f(a) - ch| / |h| \to 0$, và đó chính là @eq:hol-linear-approximation. Định thức bằng $p^2 + q^2 = |c|^2$.
:::

::: lean thm:hol-cauchy-riemann
:::

Các phương trình @eq:hol-cauchy-riemann là **các phương trình Cauchy-Riemann**. Chúng nói rằng đạo hàm thực là một phép quay và một phép co giãn. @fig:hol-small-square cho thấy điều này nghĩa là gì với một hình vuông nhỏ gần một điểm $z_0$: ảnh của nó qua $z^2$ gần với một hình vuông được quay một góc bằng một acgumen của $f'(z_0)$ và co giãn với hệ số $|f'(z_0)|$.

::: figure fig:hol-small-square {fig=n5-hol-small-square width=0.8}
(a) Hình vuông có các đỉnh $z_0 = 1 + 0.5i$, $z_0 + h$, $z_0 + h + ih$ và $z_0 + ih$, trong đó $h = 0.3$. (b) Ảnh của nó qua $f(z) = z^2$, và nét đứt là ảnh qua $z \mapsto f(z_0) + f'(z_0)(z - z_0)$. Ở đây $f'(z_0) = 2 + i$, với môđun $\sqrt 5 = 2.236$ và acgumen chính $\arctan \tfrac12 = 0.464$. Hai ảnh khác nhau một lượng $(z - z_0)^2$, nhiều nhất là $2h^2 = 0.18$ tại các đỉnh.
:::

Các phương trình tại một điểm chưa cho một đạo hàm phức: @thm:hol-cauchy-riemann còn đòi hỏi một đạo hàm toàn phần. Hàm $f(z) = \sqrt{|xy|}$ thỏa @eq:hol-cauchy-riemann tại $0$, vì cả bốn đạo hàm riêng đều triệt tiêu tại đó, nhưng nó không khả vi phức tại $0$ (@exr:hol-where-differentiable). Theo N2, khi các đạo hàm riêng liên tục thì đạo hàm toàn phần tự động có.

::: theorem thm:hol-cr-sufficient (Đạo hàm riêng liên tục và các phương trình)
Cho $f = u + iv$ trên tập mở $U$. Giả sử $u_x$, $u_y$, $v_x$ và $v_y$ tồn tại và liên tục trên $U$, và @eq:hol-cauchy-riemann đúng tại mỗi điểm của $U$. Khi đó $f$ khả vi phức tại mỗi điểm của $U$, và $f' = u_x + i v_x$ liên tục.
:::

::: proof
Một ánh xạ có các đạo hàm riêng liên tục thì có đạo hàm toàn phần tại mỗi điểm (@thm:c1-implies-differentiable). Áp dụng @thm:hol-cauchy-riemann tại mỗi điểm.
:::

::: lean thm:hol-cr-sufficient
:::

::: example ex:hol-exponential-cr (Một hàm mà Chương 2 gọi là hàm mũ)
Cho $f(x + iy) = e^x \cos y + i e^x \sin y$. Khi đó $u_x = e^x \cos y = v_y$ và $u_y = -e^x \sin y = -v_x$, và các đạo hàm riêng liên tục. Theo @thm:hol-cr-sufficient, $f$ khả vi phức trên $\mathbb{C}$ với $f' = u_x + i v_x = f$. Các hàm thực duy nhất thỏa $g' = g$ là các bội của $e^x$, và $f$ này là một hàm phức có cùng tính chất đó và $f(0) = 1$.
:::

## Các đạo hàm Wirtinger

Các phương trình có một dạng ngắn gọn theo các biến $z = x + iy$ và $\bar z = x - iy$. Vì $x = (z + \bar z)/2$ và $y = (z - \bar z)/2i$, quy tắc dây chuyền gợi ý các toán tử sau.

::: definition def:hol-wirtinger (Đạo hàm Wirtinger)
Với một hàm $f$ có các đạo hàm riêng $f_x$ và $f_y$, các **đạo hàm Wirtinger** là
$$ \frac{\partial f}{\partial z} = \frac12 \Big( \frac{\partial f}{\partial x} - i \frac{\partial f}{\partial y} \Big), \qquad \frac{\partial f}{\partial \bar z} = \frac12 \Big( \frac{\partial f}{\partial x} + i \frac{\partial f}{\partial y} \Big) . $$ {#eq:hol-wirtinger}
:::

::: lean def:hol-wirtinger
:::

Với $f = u + iv$, phần thực của $2\,\partial f / \partial \bar z$ là $u_x - v_y$ và phần ảo của nó là $u_y + v_x$. Vậy các phương trình Cauchy-Riemann là một phương trình phức duy nhất
$$ \frac{\partial f}{\partial \bar z} = 0 , $$
và khi đó $\partial f / \partial z = u_x + i v_x = f'$. Các toán tử này tuyến tính và thỏa quy tắc tích. Chúng cho $\partial z / \partial z = 1$, $\partial \bar z / \partial z = 0$, $\partial z / \partial \bar z = 0$ và $\partial \bar z / \partial \bar z = 1$. Vậy với một đa thức theo $z$ và $\bar z$, ta có thể lấy đạo hàm như thể $z$ và $\bar z$ là các biến độc lập. Chẳng hạn $|z|^2 = z \bar z$ có $\partial |z|^2 / \partial \bar z = z$, đạo hàm này chỉ triệt tiêu tại $0$. Với một hàm có các đạo hàm riêng cấp hai liên tục, $\frac{\partial}{\partial z} \frac{\partial}{\partial \bar z} = \frac14 \big( \frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} \big)$, nên [[laplacian|toán tử Laplace]] của N2 là $4 \partial^2 / \partial z \partial \bar z$.

::: check chk:hol-cauchy-riemann
1. Kiểm tra các phương trình Cauchy-Riemann cho $z^3$ bằng cách tính $u$ và $v$.
2. Tìm mọi số thực $a, b$ sao cho $x^2 + a y^2 + i b xy$ thỏa các phương trình trên $\mathbb{C}$.
3. Tính $\partial / \partial \bar z$ của $z^2 \bar z$, và tìm nơi hàm này khả vi phức.
:::
