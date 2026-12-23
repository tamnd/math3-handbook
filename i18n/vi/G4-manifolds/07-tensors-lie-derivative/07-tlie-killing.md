---
title: Trường Killing
source: content/G4-manifolds/07-tensors-lie-derivative/07-tlie-killing.md
source_hash: "87277eb6"
translator: agent
reviewed_by: ""
---

Các phép đẳng cự của một đa tạp Riemann hợp thành một dòng thì có một trường làm vận tốc. Các trường này là các trường Killing. Mục này tìm tất cả các trường Killing trên mặt phẳng, trên mặt cầu tròn và trên hai xuyến của @sec:tlie-metrics. Số lượng và các móc của chúng mô tả tính đối xứng của mỗi mêtric.

## Phương trình Killing

::: definition def:tlie-killing (Trường Killing) {lean="none: định nghĩa dùng đạo hàm Lie, mà thư viện này chưa định nghĩa"}
Một **trường Killing** trên một đa tạp Riemann $(M, g)$ là một trường vectơ trơn $X$ với $\mathcal{L}_X g = 0$.
:::

Theo @thm:tlie-invariance, $X$ là một trường Killing khi và chỉ khi mỗi ánh xạ $\theta_t$ của dòng của nó là một phép đẳng cự từ miền xác định của nó lên ảnh của nó. Trong một bản đồ, @eq:tlie-lie-2-tensor biến định nghĩa thành phương trình Killing, một hệ tuyến tính các phương trình đạo hàm riêng cho các thành phần $X^k$:
$$ \sum_k \Big( X^k \, \frac{\partial g_{ij}}{\partial x^k} + g_{kj} \, \frac{\partial X^k}{\partial x^i} + g_{ik} \, \frac{\partial X^k}{\partial x^j} \Big) = 0 \qquad \text{với mọi } i, j . $$ {#eq:tlie-killing-equation}
Phương trình tuyến tính theo $X$, nên các trường Killing tạo thành một không gian vectơ. @exr:tlie-killing-bracket cho thấy móc của hai trường Killing là một trường Killing, nên chúng tạo thành một đại số Lie.

Với mêtric Euclid $\bar{g} = \sum_i (dx^i)^2$, các thành phần $g_{ij} = \delta_{ij}$ là hằng, và phương trình trở thành
$$ \frac{\partial X^j}{\partial x^i} + \frac{\partial X^i}{\partial x^j} = 0 \qquad \text{với mọi } i, j . $$ {#eq:tlie-killing-euclid}
Vậy ma trận $DX$ phản đối xứng tại mỗi điểm.

::: proposition prop:tlie-killing-plane (Các trường Killing của không gian Euclid) {lean="none: phát biểu dùng đạo hàm Lie, mà thư viện này chưa định nghĩa"}
Cho $U \subseteq \mathbb{R}^n$ là một tập mở liên thông với mêtric Euclid. Các trường Killing trên $U$ là các trường $X(\mathbf{x}) = A\mathbf{x} + \mathbf{b}$, với $A$ là một ma trận phản đối xứng cỡ $n \times n$ và $\mathbf{b} \in \mathbb{R}^n$ là một vectơ. Chúng tạo thành một đại số Lie có số chiều $n(n + 1)/2$.
:::

::: proof
Nếu $X = A\mathbf{x} + \mathbf{b}$ thì $DX = A$, và @eq:tlie-killing-euclid nói rằng $A + A^{\mathsf T} = 0$. Ngược lại, cho $X$ là một trường Killing và đặt $T_{ijk} = \partial_i \partial_j X^k$. Khi đó $T_{ijk} = T_{jik}$, vì các đạo hàm riêng hỗn hợp bằng nhau. Lấy đạo hàm $\partial_i$ của @eq:tlie-killing-euclid ta được $T_{ijk} = -T_{ikj}$. Dùng lần lượt hai quy tắc này:
$$ T_{ijk} = -T_{ikj} = -T_{kij} = T_{kji} = T_{jki} = -T_{jik} = -T_{ijk} . $$
Vậy $T = 0$, và mỗi phần tử của $DX$ có đạo hàm $0$ trên $U$. Vì $U$ liên thông, $DX$ là một ma trận hằng $A$, và ma trận này phản đối xứng. Khi đó $X - A\mathbf{x}$ có đạo hàm $0$, nên nó là một hằng $\mathbf{b}$. Các ma trận phản đối xứng có số chiều $n(n - 1)/2$, và $n(n - 1)/2 + n = n(n + 1)/2$.
:::

Dòng của $A\mathbf{x}$ là $\mathbf{x} \mapsto e^{tA}\mathbf{x}$, và $e^{tA}$ là một ma trận trực giao vì $(e^{tA})^{\mathsf T} = e^{-tA}$. Dòng của $\mathbf{b}$ là phép tịnh tiến theo $t\mathbf{b}$. Vậy các trường Killing của $\mathbb{R}^n$ là vận tốc của các phép quay và các phép tịnh tiến. Với $n = 2$, không gian này có số chiều $3$, với cơ sở $\partial_x$, $\partial_y$ và $-y \, \partial_x + x \, \partial_y$.

## Mặt cầu tròn

Trường quay $V_{\mathbf{a}}(\mathbf{x}) = \mathbf{a} \times \mathbf{x}$ của Chương 5 tiếp xúc với $S^2$. Dòng của nó gồm các phép quay quanh trục $\mathbf{a}$, và đó là các phép đẳng cự của mêtric tròn theo @ex:tlie-sphere-isometries. Vậy mỗi $V_{\mathbf{a}}$ là một trường Killing trên $S^2$, theo @thm:tlie-invariance. @fig:tlie-killing-sphere cho thấy ba trường $L_x$, $L_y$ và $L_z$. Định lý tiếp theo nói rằng không có trường Killing nào khác.

::: theorem thm:tlie-killing-sphere (Các trường Killing của mặt cầu tròn) {lean="none: phát biểu dùng đạo hàm Lie, mà thư viện này chưa định nghĩa"}
Các trường Killing của $S^2$ với mêtric tròn chính là các trường $V_{\mathbf{a}}$ với $\mathbf{a} \in \mathbb{R}^3$. Chúng tạo thành một đại số Lie có số chiều $3$, với móc $[V_{\mathbf{a}}, V_{\mathbf{b}}] = -V_{\mathbf{a} \times \mathbf{b}}$.
:::

::: proof
Cho $X$ là một trường Killing trên $S^2$. Vì $S^2$ compact, dòng $\theta$ của nó được xác định trên $\mathbb{R} \times S^2$, theo @thm:vff-compact-complete. Mỗi $\theta_t$ là một phép đẳng cự, theo @thm:tlie-invariance.

Ánh xạ $\Phi(r, \mathbf{p}) = r\mathbf{p}$ là một vi phôi từ $(0, \infty) \times S^2$ lên $\mathbb{R}^3 \setminus \{\mathbf{0}\}$, với ánh xạ ngược $\mathbf{x} \mapsto (|\mathbf{x}|, \mathbf{x}/|\mathbf{x}|)$. Vi phân của nó là $d\Phi(s, \mathbf{v}) = s\mathbf{p} + r\mathbf{v}$ với $\mathbf{v} \in T_{\mathbf{p}}S^2$, và $\mathbf{v} \perp \mathbf{p}$. Vậy $|s\mathbf{p} + r\mathbf{v}|^2 = s^2 + r^2|\mathbf{v}|^2$, tức là
$$ \Phi^* \bar{g} = dr^2 + r^2 g . $$
Đặt $\Psi_t(r, \mathbf{p}) = (r, \theta_t(\mathbf{p}))$. Khi đó $\Psi_t^*(dr^2 + r^2 g) = dr^2 + r^2 \, \theta_t^* g = dr^2 + r^2 g$. Vậy các ánh xạ $\Phi \circ \Psi_t \circ \Phi^{-1}$, gửi $r\mathbf{p}$ đến $r\theta_t(\mathbf{p})$, là các phép đẳng cự của $\bar{g}$ trên $\mathbb{R}^3 \setminus \{\mathbf{0}\}$. Chúng tạo thành dòng của trường $\tilde{X}(r\mathbf{p}) = r X(\mathbf{p})$, do đó trường này là một trường Killing của $\bar{g}$.

Tập $\mathbb{R}^3 \setminus \{\mathbf{0}\}$ liên thông, nên @prop:tlie-killing-plane cho $\tilde{X}(\mathbf{x}) = A\mathbf{x} + \mathbf{b}$ với $A$ phản đối xứng. Theo định nghĩa, $\tilde{X}(2\mathbf{x}) = 2\tilde{X}(\mathbf{x})$, nên $2A\mathbf{x} + \mathbf{b} = 2A\mathbf{x} + 2\mathbf{b}$, và $\mathbf{b} = \mathbf{0}$. Mỗi ma trận phản đối xứng cỡ $3 \times 3$ có dạng $A\mathbf{x} = \mathbf{a} \times \mathbf{x}$ với một vectơ $\mathbf{a}$ duy nhất. Vậy $X(\mathbf{p}) = \tilde{X}(\mathbf{p}) = \mathbf{a} \times \mathbf{p}$ trên $S^2$. Ánh xạ $\mathbf{a} \mapsto V_{\mathbf{a}}$ tuyến tính và đơn ánh, và @prop:vff-rotation-brackets cho móc.
:::

::: figure fig:tlie-killing-sphere {fig=g4-tlie-killing-sphere width=1.0}
Ba trường Killing $L_x$, $L_y$ và $L_z$ của mặt cầu tròn. Mỗi trường quay mặt cầu quanh một trục, và nó bằng $0$ tại hai điểm mà trục cắt mặt cầu. Mọi trường Killing của $S^2$ là một tổ hợp tuyến tính của ba trường này.
:::

Đại số Lie của @thm:tlie-killing-sphere là đại số Lie của nhóm quay $\mathrm{SO}(3)$, mà Chương 12 sẽ nghiên cứu. Mặt cầu có nhiều đối xứng nhất có thể đối với một mặt: @exr:tlie-killing cho thấy các trường Killing của một $n$-đa tạp liên thông tạo thành một không gian có số chiều không quá $n(n + 1)/2$, là số chiều ứng với $\mathbb{R}^n$. Với $n = 2$, cận này bằng $3$.

## Hai xuyến

Hai mêtric trên xuyến của @sec:tlie-metrics có các đại số Killing với kích thước khác nhau. @fig:tlie-killing-torus cho thấy các trường Killing của chúng.

::: example ex:tlie-killing-tori (Các trường Killing của hai xuyến)
Cho $u$ và $v$ là các tọa độ góc trên xuyến $T^2$.

1. Trên xuyến dẹt, với $g = du^2 + dv^2$, các trường Killing là các trường $c_1 \, \partial_u + c_2 \, \partial_v$ với các hằng số $c_1$ và $c_2$. Chúng tạo thành một không gian có số chiều $2$.
2. Trên xuyến tròn xoay, với $g = (a + b\cos v)^2 \, du^2 + b^2 \, dv^2$ và $a > b > 0$, các trường Killing là các trường $c \, \partial_u$. Chúng tạo thành một không gian có số chiều $1$.
:::

::: proof
1. Các trường $\partial_u$ và $\partial_v$ có các thành phần hằng, và $g$ cũng vậy. Theo @eq:tlie-killing-equation, chúng là các trường Killing. Ngược lại, các thành phần của một trường Killing $X$ trong các tọa độ $(u, v)$ là các hàm trơn trên $\mathbb{R}^2$ tuần hoàn với chu kỳ $2\pi$ theo mỗi biến. Chúng thỏa mãn @eq:tlie-killing-euclid trên $\mathbb{R}^2$, nên $X = A\mathbf{x} + \mathbf{b}$ theo @prop:tlie-killing-plane. Tính tuần hoàn cho $A(2\pi\mathbf{e}_i) = \mathbf{0}$ với $i = 1, 2$, nên $A = 0$.
2. Các thành phần của $g$ không phụ thuộc vào $u$, nên $\partial_u$ là một trường Killing, theo @eq:tlie-killing-equation. Ngược lại, cho $X$ là một trường Killing. Dòng của nó gồm các phép đẳng cự của mặt trong $\mathbb{R}^3$. Theo Theorema Egregium (@thm:egr-theorema-egregium), chúng giữ nguyên độ cong Gauss $K = \cos v/(b(a + b\cos v))$. Vậy $XK = 0$. Đạo hàm là $dK/dv = -a\sin v/(b(a + b\cos v)^2)$, nên $XK = X^v \, dK/dv$, và $X^v = 0$ tại những chỗ $\sin v \ne 0$. Theo tính liên tục, $X^v = 0$ ở mọi nơi, và $X = f \, \partial_u$. Bây giờ @eq:tlie-killing-equation cho $2(a + b\cos v)^2 \, \partial_u f = 0$ với $(i, j) = (u, u)$, và $(a + b\cos v)^2 \, \partial_v f = 0$ với $(i, j) = (u, v)$. Vậy $f$ là hằng.
:::

::: figure fig:tlie-killing-torus {fig=g4-tlie-killing-torus width=1.0}
Các trường Killing trên hai xuyến. (a) Xuyến dẹt, vẽ thành một hình vuông với các cạnh đối diện được dán lại: các trường hằng $\partial_u$ và $\partial_v$ là các trường Killing. (b) Xuyến tròn xoay: trường $\partial_u$ quay xuyến quanh trục của nó, và đó là trường Killing duy nhất, sai khác một hệ số hằng.
:::

Các dòng của xuyến dẹt di chuyển mỗi điểm theo hai hướng độc lập. Các dòng của xuyến tròn xoay chỉ quay nó quanh trục, và chúng giữ nguyên mỗi đường tròn $v = \text{const}$. Điều này phù hợp với độ cong: $K$ âm trên đường tròn trong $v = \pi$ và dương trên đường tròn ngoài $v = 0$. Các số chiều $3$, $2$ và $1$ của các đại số Killing của mặt cầu và hai xuyến không thay đổi qua các phép đẳng cự. Điều này cho một chứng minh thứ hai rằng hai mêtric trên xuyến không đẳng cự với nhau, điều mà @exr:tlie-tori-not-isometric chứng minh bằng độ cong.

::: check chk:tlie-killing
1. Những trường nào trong các trường $\partial_x$, $x \, \partial_x$, $-y \, \partial_x + x \, \partial_y$ và $y \, \partial_x + x \, \partial_y$ là trường Killing của $dx^2 + dy^2$ trên $\mathbb{R}^2$?
2. Những trường Killing nào của $S^2$ tròn bằng $0$ tại cực bắc $(0, 0, 1)$?
3. Không gian các trường Killing của $\mathbb{R}^4$ có số chiều bằng bao nhiêu?
:::
