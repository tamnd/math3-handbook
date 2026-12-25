---
title: "Thể tích"
source: content/G8-riemannian-geometry/05-jacobi-fields/06-jac-volume.md
source_hash: "500cab07"
translator: agent
reviewed_by: ""
---

Cho $n \ge 2$, và cho $\gamma \colon [0, b] \to M$ là một đường trắc địa có tốc độ đơn vị từ $p$. Các cột của ma trận $A$ trong @eq:jac-matrix là một cơ sở của không gian các trường Jacobi triệt tiêu tại $p$ và vuông góc với $\gamma'$, và
$$ A'' + R_\gamma A = 0 , \qquad A(0) = 0 , \quad A'(0) = 1 , $$ {#eq:jac-matrix-equation}
trong đó $R_\gamma$ cũng chỉ ma trận của nó trên $\gamma'^\perp$ trong khung $E_1, \dots, E_{n-1}$.

## Ý nghĩa của định thức

::: definition def:jac-density (Mật độ thể tích)
Hàm $\theta(t) = \det A(t)$ là **mật độ thể tích trong tọa độ cực trắc địa** dọc theo $\gamma$. Với đường trắc địa có $\gamma'(0) = \xi$, ta viết $\theta(t, \xi)$.
:::

Hàm này không phụ thuộc vào khung, vì một khung khác đổi $A$ thành $BAB^{-1}$ với một ma trận trực giao hằng $B$. Giả sử $\exp_p$ là một vi phôi từ $B_\rho(0)$ lên ảnh $B_\rho(p)$ của nó, và đặt $\Phi(r, \xi) = \exp_p(r\xi)$ như trong @prop:jac-constant. Theo @eq:jac-polar, $d\Phi$ biến cơ sở trực chuẩn $\partial_r, E_1(0), \dots, E_{n-1}(0)$ thành $\gamma'(r), J_1(r), \dots, J_{n-1}(r)$. Các vectơ này sinh ra một hình hộp có thể tích $|\det A(r)|$. Vậy với mỗi hàm liên tục $F$ có giá compact trong $B_\rho(p)$
$$ \int_{B_\rho(p)} F \, dV_g = \int_{S^{n-1}} \int_0^\rho F(\exp_p(r\xi)) \, \theta(r, \xi) \, dr \, d\xi . $$ {#eq:jac-polar-volume}
Ở đây $d\xi$ là độ đo của mặt cầu đơn vị trong $T_pM$, và $\theta > 0$ với $0 < r < \rho$ theo mệnh đề tiếp theo.

::: example ex:jac-densities (Các không gian mô hình có số chiều 3)
Với độ cong hằng $k$, ta có $A = \mathrm{sn}_k(t) \cdot 1$, nên $\theta = \mathrm{sn}_k(t)^{n-1}$. Với $n = 3$, đó là $\sin^2 r$ trên $S^3$, $r^2$ trên $\mathbb{R}^3$ và $\sinh^2 r$ trên $\mathbb{H}^3$. Hình cầu bán kính $r$ trong $S^3$ có thể tích $4\pi \int_0^r \sin^2 s \, ds = 2\pi(r - \sin r \cos r)$, như trong @ex:rcur-balls.
:::

## Phương trình độ cong xuyên tâm

::: proposition prop:jac-radial (Ma trận $A'A^{-1}$)
Giả sử trên $\gamma$ không có điểm liên hợp nào của $p$ với $0 < t < t_1$. Trên khoảng này, $\det A > 0$, và ma trận $U = A' A^{-1}$ đối xứng và thỏa mãn
$$ U' + U^2 + R_\gamma = 0 . $$ {#eq:jac-radial}
Khi $t \to 0$, ta có $U = \frac{1}{t} \cdot 1 - \frac{t}{3} R_\gamma(0) + O(t^2)$.
:::

::: proof
Với $t > 0$ nhỏ, ta có $\det A(t) = t^{n-1}(1 + O(t)) > 0$. Định thức này không có không điểm nào trong $(0, t_1)$, nên nó luôn dương. Nhân $A'^{\mathsf{T}} A = A^{\mathsf{T}} A'$ (@eq:jac-lagrange) từ bên trái với $(A^{-1})^{\mathsf{T}}$ và từ bên phải với $A^{-1}$. Kết quả là $U^{\mathsf{T}} = U$. Đạo hàm của $A^{-1}$ là $-A^{-1} A' A^{-1}$, nên
$$ U' = A'' A^{-1} - A' A^{-1} A' A^{-1} = -R_\gamma - U^2 . $$
Như trong @prop:jac-taylor, $A = t - \frac{t^3}{6} R_\gamma(0) + O(t^4)$ và $A' = 1 - \frac{t^2}{2} R_\gamma(0) + O(t^3)$. Vậy $U = \frac{1}{t} \big( 1 - \frac{t^2}{2} R_\gamma(0) \big) \big( 1 + \frac{t^2}{6} R_\gamma(0) \big) + O(t^2)$.
:::

Ta gọi @eq:jac-radial là **phương trình độ cong xuyên tâm**. Ma trận $U$ mô tả hình dạng của các mặt cầu quanh $p$. Gọi $X = \partial_r$ là trường đơn vị dọc theo các tia của một hình cầu chuẩn tắc. Một vectơ $J(t)$ tiếp xúc với mặt cầu bán kính $t$ đến từ một họ tia $f(s, t)$, và $\nabla_J X = D_s \partial_t f = J' = UJ$. Vậy $U = -S_X$ theo ký hiệu của @def:rcur-second-form. Trong $\mathbb{R}^n$, nó là $\frac{1}{t}$, tức là độ cong của mặt cầu bán kính $t$.

## Một bất đẳng thức với độ cong Ricci

::: proposition prop:jac-volume-density (Tính lõm của mật độ)
Cho $n \ge 2$, và giả sử trên $\gamma$ không có điểm liên hợp nào của $p$ với $0 < t < t_1$. Trên khoảng này
$$ \big( \theta^{1/(n-1)} \big)'' \le -\frac{\operatorname{Ric}(\gamma', \gamma')}{n - 1} \, \theta^{1/(n-1)} . $$ {#eq:jac-density-inequality}
Đẳng thức xảy ra tại $t$ khi và chỉ khi $U(t)$ là một bội của ma trận đơn vị.
:::

::: proof
Theo @prop:jac-radial, $\theta > 0$ và $U$ đối xứng. Đạo hàm của một định thức cho $\theta' = \theta \operatorname{tr}(A'A^{-1}) = \theta \, h$ với $h = \operatorname{tr} U$. Vết của @eq:jac-radial là
$$ h' = -\operatorname{tr} U^2 - \operatorname{Ric}(\gamma', \gamma') , $$ {#eq:jac-trace}
vì $\operatorname{tr} R_\gamma = \sum_a \langle R(E_a, \gamma')\gamma', E_a \rangle = \operatorname{Ric}(\gamma', \gamma')$. Gọi $\mu_1, \dots, \mu_{n-1}$ là các trị riêng của ma trận đối xứng $U$. Theo bất đẳng thức Cauchy-Schwarz
$$ h^2 = \Big( \sum_a \mu_a \Big)^2 \le (n - 1) \sum_a \mu_a^2 = (n-1) \operatorname{tr} U^2 , $$
với đẳng thức khi và chỉ khi mọi $\mu_a$ bằng nhau. Đặt $\varphi = \theta^{1/(n-1)}$. Khi đó $\varphi' = \frac{h}{n-1} \varphi$ và
$$ \varphi'' = \frac{\varphi}{n-1} \Big( h' + \frac{h^2}{n-1} \Big) \le \frac{\varphi}{n-1} \big( h' + \operatorname{tr} U^2 \big) = -\frac{\operatorname{Ric}(\gamma', \gamma')}{n-1} \, \varphi . $$
:::

Trong các không gian có độ cong hằng, $\varphi = \mathrm{sn}_k$ và đẳng thức xảy ra. Nếu $\operatorname{Ric} \ge 0$, thì $\varphi$ lõm cho đến điểm liên hợp đầu tiên. Với $\mathbb{H}^n$, điều này không đúng, vì $\sinh$ lồi. Sau điểm liên hợp đầu tiên, $\theta$ có thể âm.

::: example ex:jac-product-density (Các tia trong $S^2 \times \mathbb{R}$)
Cho $\gamma' = s \, e + c \, \partial_z$ với một vectơ đơn vị $e$ tiếp xúc với $S^2$, $s > 0$ và $s^2 + c^2 = 1$. Cho $E_1 \perp e$ tiếp xúc với $S^2$, và $E_2 = c \, e - s \, \partial_z$. Theo @eq:rcur-product, $R_\gamma E_1 = s^2 E_1$ và $R_\gamma E_2 = 0$. Vậy các trường Jacobi là $\frac{\sin st}{s} E_1$ và $t E_2$, và
$$ \theta(t) = \frac{t \sin st}{s} , \qquad \operatorname{Ric}(\gamma', \gamma') = s^2 . $$ {#eq:jac-product-density}
Điểm liên hợp đầu tiên ở $t = \frac{\pi}{s}$. Cho đến điểm này, $\varphi = \theta^{1/2}$ lõm, và nó nằm dưới nghiệm $\mathrm{sn}_{s^2/2}$ của phương trình với dấu đẳng thức, như trong lời giải của @exr:jac-hundred (@fig:jac-density).
:::

::: figure fig:jac-density {fig=g8-jac-density width=1.0}
Hàm $\theta^{1/2}$ dọc theo các tia của $S^2 \times \mathbb{R}$, với (a) $s = 1$ và (b) $s = \frac{1}{2}$, cho đến điểm liên hợp đầu tiên $\frac{\pi}{s}$. Hàm này lõm. Đường cong nét đứt là $\mathrm{sn}_{s^2/2}$, nghiệm có đẳng thức trong @eq:jac-density-inequality.
:::

::: check chk:jac-volume
1. Tính $U$ và $\theta$ trên một mặt cầu bán kính $a$ có số chiều $n$.
2. Cho $\operatorname{Ric} \ge 0$. Chứng minh rằng $\theta(t) \le t^{n-1}$ cho đến điểm liên hợp đầu tiên.
3. Chứng minh của @eq:jac-density-inequality dùng tính đối xứng của $U$ ở đâu?
:::
