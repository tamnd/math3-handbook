---
title: "Công thức Weitzenböck"
source: content/G8-riemannian-geometry/12-bochner-method/03-boch-weitzenbock.md
source_hash: "f6aeaeba"
translator: agent
reviewed_by: ""
---

Một dạng với $\Delta_H\omega = 0$ là đóng và đối đóng. Ta muốn nhiều hơn thế: dạng này phải song song. Để có điều đó, ta so sánh $\Delta_H$ với một toán tử có không gian null gồm các dạng song song.

## Toán tử Laplace thô

Cho $T$ là một trường tensor, chẳng hạn một trường vectơ hoặc một dạng. Đạo hàm hiệp biến cấp hai của nó là
$$ \nabla^2_{X,Y} T = \nabla_X \nabla_Y T - \nabla_{\nabla_X Y} T . $$ {#eq:boch-second}
Giá trị tại $p$ chỉ phụ thuộc vào $X_p$ và $Y_p$. Trong một khung song song tại $p$, ta có $\nabla^2_{e_i,e_j}T = \nabla_{e_i}\nabla_{e_j}T$ tại $p$. Vì $\nabla_X Y - \nabla_Y X = [X, Y]$, ta có
$$ \nabla^2_{X,Y} T - \nabla^2_{Y,X} T = R(X, Y) T . $$ {#eq:boch-commute}

::: definition def:boch-rough (Toán tử Laplace thô)
**Toán tử Laplace thô** là $\nabla^*\nabla T = -\sum_i \nabla^2_{e_i,e_i} T$, với một khung trực chuẩn bất kỳ.
:::

Trên các hàm, $\nabla^*\nabla f = -\Delta f$. Vậy trên các hàm, mọi toán tử này chỉ sai khác nhau về dấu (@fig:boch-signs).

::: figure fig:boch-signs {fig=g8-boch-signs width=0.8}
Hàm $f(\theta) = \cos\theta + \frac14 \cos 2\theta$ trên đường tròn đơn vị, với $\Delta f = f''$ và $\Delta_H f = \nabla^*\nabla f = -f''$. Tại điểm đạt giá trị lớn nhất $\theta = 0$, ta có $\Delta f = -2$ và $\Delta_H f = 2$.
:::

::: proposition prop:boch-rough (Bình phương của độ dài)
Với mỗi trường tensor $T$, đặt $|\nabla T|^2 = \sum_i |\nabla_{e_i} T|^2$, ta có
$$ \tfrac12 \Delta |T|^2 = |\nabla T|^2 - \langle \nabla^*\nabla T, T \rangle . $$ {#eq:boch-rough}
Nếu $M$ compact, thì $(\nabla^*\nabla T, T) = \int_M |\nabla T|^2 \, dV_g$. Vậy $\nabla^*\nabla T = 0$ khi và chỉ khi $T$ song song.
:::

::: proof
Trong một khung song song tại $p$, ta có $\frac12 \Delta|T|^2 = \sum_i e_i \langle \nabla_{e_i} T, T \rangle = \sum_i \langle \nabla_{e_i}\nabla_{e_i} T, T \rangle + \sum_i |\nabla_{e_i} T|^2$ tại $p$. Tích phân của vế trái của @eq:boch-rough bằng $0$ trên một đa tạp compact $M$.
:::

## Công thức cho các 1-dạng

Với một $1$-dạng $\omega$, gọi $\operatorname{Ric}(\omega)$ là $1$-dạng $Y \mapsto \operatorname{Ric}(\omega^\sharp, Y)$. Tương tự, với một trường $X$, gọi $\operatorname{Ric}(X)$ là trường với $\langle \operatorname{Ric}(X), Y \rangle = \operatorname{Ric}(X, Y)$.

::: theorem thm:boch-weitzenbock (Công thức Weitzenböck)
Với mỗi $1$-dạng $\omega$, ta có
$$ \Delta_H \omega = \nabla^*\nabla \omega + \operatorname{Ric}(\omega) . $$ {#eq:boch-weitzenbock}
:::

Đây là **công thức Weitzenböck**.

::: proof
Lấy một khung song song tại $p$. Ta tính tại $p$ và viết $\nabla^2_{ij} = \nabla^2_{e_i,e_j}$. Vì $\delta\omega = -\sum_i (\nabla_{e_i}\omega)(e_i)$, ta có
$$ (d\delta\omega)(e_j) = -\sum_i (\nabla^2_{ji} \omega)(e_i) . $$
Theo @lem:boch-d, $d\omega(X, Y) = (\nabla_X\omega)(Y) - (\nabla_Y\omega)(X)$. Vậy
$$ (\delta d\omega)(e_j) = -\sum_i (\nabla_{e_i} d\omega)(e_i, e_j) = -\sum_i (\nabla^2_{ii}\omega)(e_j) + \sum_i (\nabla^2_{ij}\omega)(e_i) . $$
Tổng thứ nhất ở vế phải là $(\nabla^*\nabla\omega)(e_j)$. Theo @eq:boch-commute, các số hạng còn lại cộng lại thành $\sum_i (R(e_i, e_j)\omega)(e_i)$. Theo @eq:boch-nabla-form, $(R(X, Y)\omega)(Z) = -\omega(R(X, Y)Z)$. Cùng với các tính đối xứng của @prop:rcur-symmetries, điều này cho
$$ -\sum_i \langle R(e_i, e_j) e_i, \omega^\sharp \rangle = \sum_i \langle R(e_i, e_j) \omega^\sharp, e_i \rangle = \operatorname{Ric}(e_j, \omega^\sharp) . $$ {#eq:boch-ricci-term}
:::

Để thử dấu, lấy $dz$ trên $S^2$. Ta có $\operatorname{Hess} z = -z g$, vì thu hẹp của một hàm tuyến tính lên $S^2$ có đạo hàm cấp hai bằng $-z$ dọc theo mỗi đường tròn lớn. Vậy $\nabla_X dz = -z \langle X, \cdot \rangle$, và $\nabla^*\nabla dz = \sum_i e_i(z) \, e^i = dz$. Theo @ex:lcc-sphere-curvature, $K = 1$, nên $\operatorname{Ric}(dz) = dz$. Tổng là $2 \, dz$, đúng như trong @eq:boch-dz.

Hai vế của @eq:boch-weitzenbock thuộc hai loại khác nhau. Vế trái bằng $0$ với các dạng điều hòa, và tôpô cung cấp các dạng này. Ở vế phải, $\nabla^*\nabla$ không bao giờ âm, và số hạng cuối là độ cong.

## Công thức Bochner

::: corollary cor:boch-formula (Công thức Bochner)
Với mỗi $1$-dạng $\omega$, ta có
$$ \tfrac12 \Delta|\omega|^2 = |\nabla\omega|^2 - \langle \Delta_H\omega, \omega \rangle + \operatorname{Ric}(\omega^\sharp, \omega^\sharp) . $$ {#eq:boch-formula}
:::

Đây là **công thức Bochner**. Nó suy ra từ @eq:boch-rough và @eq:boch-weitzenbock.

::: corollary cor:boch-functions (Công thức cho các hàm)
Với mỗi hàm $f$, trong đó $\nabla f = \operatorname{grad} f$, ta có
$$ \tfrac12 \Delta|\nabla f|^2 = |\operatorname{Hess} f|^2 + \langle \nabla f, \nabla \Delta f \rangle + \operatorname{Ric}(\nabla f, \nabla f) . $$ {#eq:boch-functions}
:::

::: proof
Đặt $\omega = df$ trong @eq:boch-formula. Khi đó $\omega^\sharp = \nabla f$, $\nabla df = \operatorname{Hess} f$, và $\Delta_H \, df = d\Delta_H f = -d\Delta f$.
:::

Trong $\mathbb{R}^n$, đây là quy tắc tích cùng với $\partial_i\partial_j = \partial_j\partial_i$. Trên $M$, việc đổi thứ tự hai đạo hàm làm xuất hiện thêm số hạng Ricci (@exr:boch-normal).

::: check chk:boch-weitzenbock
1. Kiểm tra @eq:boch-functions với $f = \frac12 |x|^2$ trong $\mathbb{R}^n$.
2. Công thức @eq:boch-weitzenbock nói gì trên một mặt hyperbolic, $K = -1$?
3. Một $1$-dạng điều hòa $\omega$ có độ dài không đổi trên một đa tạp với $\operatorname{Ric} \ge 0$. Chứng minh rằng nó song song.
:::
