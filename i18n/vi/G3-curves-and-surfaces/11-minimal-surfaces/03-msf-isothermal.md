---
title: "Tọa độ đẳng nhiệt"
source: content/G3-curves-and-surfaces/11-minimal-surfaces/03-msf-isothermal.md
source_hash: "161310ab"
translator: agent
reviewed_by: ""
---

Trong tọa độ đẳng nhiệt, độ cong trung bình là một toán tử Laplace. Mục này chứng minh rằng một mặt trong tọa độ đẳng nhiệt là cực tiểu khi và chỉ khi ba hàm tọa độ của nó là điều hòa. Nó chứng minh rằng mọi mặt cực tiểu có tọa độ đẳng nhiệt, trường hợp của @thm:ffm-isothermal-existence mà Chương 4 để ngỏ, và suy ra rằng không có mặt compact nào là cực tiểu.

## Toán tử Laplace của bản đồ

Cho $\mathbf{x}$ có tọa độ đẳng nhiệt (@def:ffm-isothermal), với $E = G = \lambda^2$ và $F = 0$, trong đó $\lambda > 0$. Với một ánh xạ $\mathbf{x}$ vào $\mathbb{R}^3$ ta viết $\Delta\mathbf{x} = \mathbf{x}_{uu} + \mathbf{x}_{vv}$, [[laplacian|toán tử Laplace]] của từng tọa độ.

::: theorem thm:msf-harmonic (Mặt cực tiểu và hàm điều hòa)
Cho $\mathbf{x} \colon U \to \mathbb{R}^3$ là một tham số hóa với tọa độ đẳng nhiệt, $E = G = \lambda^2$ và $F = 0$. Khi đó
$$ \mathbf{x}_{uu} + \mathbf{x}_{vv} = 2\lambda^2 H N . $$ {#eq:msf-laplace}
Vậy $\mathbf{x}$ là cực tiểu khi và chỉ khi ba hàm tọa độ của nó là [[harmonic-function|điều hòa]].
:::

::: proof
Lấy đạo hàm $\langle \mathbf{x}_u, \mathbf{x}_u \rangle = \langle \mathbf{x}_v, \mathbf{x}_v \rangle$ theo $u$, và $\langle \mathbf{x}_u, \mathbf{x}_v \rangle = 0$ theo $v$:
$$ \langle \mathbf{x}_{uu}, \mathbf{x}_u \rangle = \langle \mathbf{x}_{uv}, \mathbf{x}_v \rangle , \qquad \langle \mathbf{x}_{uv}, \mathbf{x}_v \rangle + \langle \mathbf{x}_u, \mathbf{x}_{vv} \rangle = 0 . $$
Gộp lại chúng cho $\langle \mathbf{x}_{uu} + \mathbf{x}_{vv}, \mathbf{x}_u \rangle = 0$. Tương tự $\langle \mathbf{x}_{uu} + \mathbf{x}_{vv}, \mathbf{x}_v \rangle = 0$. Vậy $\Delta\mathbf{x}$ là một bội của $N$, và bội đó là $\langle \Delta\mathbf{x}, N \rangle = e + g$. Với $E = G = \lambda^2$ và $F = 0$, @eq:msf-mean nói rằng $H = (e + g)/(2\lambda^2)$. Điều này cho @eq:msf-laplace. Vì $\lambda \ne 0$, ta có $H = 0$ khi và chỉ khi $\Delta\mathbf{x} = \mathbf{0}$.
:::

::: lean thm:msf-harmonic
:::

Định lý cho một chứng minh thứ hai rằng mặt Enneper là cực tiểu: các tọa độ $u - u^3/3 + uv^2$, $v - v^3/3 + vu^2$ và $u^2 - v^2$ của nó là điều hòa. Nó cũng cho phần thứ hai của câu chuyện về @prop:ffm-helicoid-catenoid.

::: example ex:msf-family (Họ của mặt dây xích và mặt đinh ốc)
Các mặt $\mathbf{x}_t = \cos t \, \mathbf{c} + \sin t \, \mathbf{h}$ của @eq:ffm-family có $E = G = \cosh^2 v$ và $F = 0$, nên chúng đẳng nhiệt. Các tọa độ của mặt đinh ốc là điều hòa:
$$ \Delta(\sinh v\sin u) = -\sinh v\sin u + \sinh v\sin u = 0 , \qquad \Delta(-\sinh v\cos u) = 0 , \qquad \Delta u = 0 . $$
Các tọa độ của mặt dây xích $\mathbf{c}$ cũng điều hòa (@exr:msf-catenoid-harmonic), vì mặt dây xích là cực tiểu. Vậy các tọa độ của mỗi $\mathbf{x}_t$ là điều hòa, và theo @thm:msf-harmonic mỗi mặt của họ là cực tiểu. Nguồn gốc của họ này nằm trong @sec:msf-weierstrass.
:::

## Tọa độ đẳng nhiệt trên một mặt cực tiểu

Chương 4 phát biểu @thm:ffm-isothermal-existence mà không chứng minh. Với một mặt cực tiểu, chứng minh là tường minh: các tọa độ mới đến từ hai hàm thế của các trường mà phương trình mặt cực tiểu làm cho trở thành đóng.

::: theorem thm:msf-isothermal (Tọa độ đẳng nhiệt trên mặt cực tiểu)
Mọi điểm của một mặt cực tiểu nằm trong ảnh của một tham số hóa với tọa độ đẳng nhiệt.
:::

::: proof
**Bước 1: một đồ thị.** Cho $\mathbf{p} \in S$. Một phép quay của $\mathbb{R}^3$ giữ nguyên $H$ và tọa độ đẳng nhiệt. Vậy theo @prop:rsf-local-graph ta có thể lấy một lân cận của $\mathbf{p}$ trong $S$ là đồ thị của một hàm trơn $h$ trên một đĩa mở $B$. Viết $p = h_x$, $q = h_y$, $W = \sqrt{1 + p^2 + q^2}$, và gọi $M$ là vế trái của @eq:msf-minimal-equation, sao cho $M = 0$ trên $B$ theo @prop:msf-minimal-equation.

**Bước 2: hai trường đóng.** Với $r = h_{xx}$, $s = h_{xy}$ và $t = h_{yy}$, quy tắc dây chuyền cho
$$ \frac{\partial}{\partial y} \frac{1 + p^2}{W} - \frac{\partial}{\partial x} \frac{pq}{W} = \frac{ps - qr}{W} - \frac{(1 + p^2)(ps + qt) - pq(pr + qs)}{W^3} = -\frac{qM}{W^3} . $$ {#eq:msf-closed}
Với đẳng thức thứ hai, nhân ra $(ps - qr)(1 + p^2 + q^2)$ và gom các số hạng. Tương tự
$$ \frac{\partial}{\partial y} \frac{pq}{W} - \frac{\partial}{\partial x} \frac{1 + q^2}{W} = \frac{pM}{W^3} . $$
Vì $M = 0$, các trường $\big( (1 + p^2)/W, \, pq/W \big)$ và $\big( pq/W, \, (1 + q^2)/W \big)$ là đóng trên đĩa $B$. Theo @thm:poincare-lemma chúng có các hàm thế $F_1$ và $F_2$:
$$ \nabla F_1 = \Big( \frac{1 + p^2}{W}, \ \frac{pq}{W} \Big) , \qquad \nabla F_2 = \Big( \frac{pq}{W}, \ \frac{1 + q^2}{W} \Big) . $$

**Bước 3: các tọa độ mới.** Đặt $\boldsymbol{\psi}(x, y) = (x + F_1, \ y + F_2)$. Bản đồ đồ thị $\mathbf{y}(x, y) = (x, y, h)$ có ma trận của dạng cơ bản thứ nhất
$$ g = \begin{pmatrix} 1 + p^2 & pq \\ pq & 1 + q^2 \end{pmatrix} , \qquad \det g = W^2 , \qquad \operatorname{tr} g = 2 + p^2 + q^2 , $$
và Bước 2 nói rằng $D\boldsymbol{\psi} = I + g/W$. Định thức của nó là $2 + (2 + p^2 + q^2)/W > 0$. Theo @thm:inverse-function, $\boldsymbol{\psi}$ ánh xạ một lân cận $B'$ của điểm nằm dưới $\mathbf{p}$ một đối một lên một tập mở $V$, với ánh xạ ngược trơn.

**Bước 4: dạng cơ bản thứ nhất.** Bản đồ $\mathbf{z} = \mathbf{y} \circ \boldsymbol{\psi}^{-1}$ trên $V$ có ma trận $P^{\mathsf T} g P$ với $P = (D\boldsymbol{\psi})^{-1}$, theo @eq:ffm-change. Các ma trận $g$ và $D\boldsymbol{\psi} = (W I + g)/W$ đối xứng và giao hoán, nên ma trận này bằng $W^2 g \, (WI + g)^{-2}$. Theo định lý Cayley-Hamilton, $g^2 = (\operatorname{tr} g) \, g - W^2 I$, nên
$$ (WI + g)^2 = W^2 I + 2Wg + g^2 = (2W + \operatorname{tr} g) \, g . $$
Do đó $W^2 g \, (WI + g)^{-2} = \dfrac{W^2}{2W + \operatorname{tr} g} \, I$. Vậy $\mathbf{z}$ có $E = G = W^2/(2W + 2 + p^2 + q^2)$ và $F = 0$.
:::

Với mặt dây xích và mặt đinh ốc, các bản đồ đẳng nhiệt là tường minh. Chứng minh có ý nghĩa với các mặt cho dưới dạng đồ thị, như mặt Scherk, và với định lý tiếp theo.

## Không có mặt cực tiểu compact

::: theorem thm:msf-no-compact (Không có mặt cực tiểu compact)
Không có mặt cực tiểu compact nào trong $\mathbb{R}^3$.
:::

::: proof
Giả sử $S$ compact và cực tiểu. Hàm liên tục $\lVert \mathbf{p} \rVert^2$ trên $S$ đạt giá trị lớn nhất tại một điểm $\mathbf{p}_0$ nào đó. Theo @thm:msf-isothermal có một bản đồ đẳng nhiệt $\mathbf{x} \colon V \to S$ với $\mathbf{x}(w_0) = \mathbf{p}_0$. Hàm $\ell = \langle \mathbf{x}, \mathbf{x} \rangle$ trên $V$ có một cực đại địa phương tại $w_0$. Theo @thm:msf-harmonic, $\Delta\mathbf{x} = \mathbf{0}$, nên
$$ \Delta \ell = 2\lVert \mathbf{x}_u \rVert^2 + 2\lVert \mathbf{x}_v \rVert^2 + 2\langle \mathbf{x}, \Delta\mathbf{x} \rangle = 4\lambda^2 > 0 . $$
Điều này mâu thuẫn với @prop:hder-no-interior-max.
:::

Chương 6 đã cho một chứng minh khác (@cor:gcv-no-compact-minimal): một mặt compact có một điểm eliptic, nơi $K > 0$, nhưng một mặt cực tiểu có $K \le 0$ (@prop:msf-nonpositive). Chứng minh ở trên cho thấy nhiều hơn. Một mảnh của một mặt cực tiểu không thể chạm một mặt cầu từ bên trong, nên một mảnh compact có một đường cong biên nằm trong quả cầu nhỏ nhất tâm tại gốc tọa độ chứa biên của nó.

::: check chk:msf-isothermal
1. Tìm $\Delta\mathbf{x}$ cho bản đồ mặt cầu của @eq:rsf-stereo-inverse, và so sánh với @eq:msf-laplace.
2. Trong Bước 3 của chứng minh của @thm:msf-isothermal, tìm $\boldsymbol{\psi}$ khi $h$ là hằng số.
3. Vì sao chứng minh của @thm:msf-no-compact không áp dụng được cho mặt cầu?
:::
