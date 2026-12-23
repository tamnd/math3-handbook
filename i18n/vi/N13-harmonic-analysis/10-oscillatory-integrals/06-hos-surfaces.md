---
title: "Các mặt có độ cong"
source: content/N13-harmonic-analysis/10-oscillatory-integrals/06-hos-surfaces.md
source_hash: "da1c6e5c"
translator: agent
reviewed_by: ""
---

## Độ đo trên một mặt

Cho $n \ge 2$. Một *siêu mặt* trơn trong $\mathbb{R}^n$ là một tập $S$ sao cho mỗi điểm của $S$ có một lân cận mở $W$ mà $S \cap W$, sau một phép quay của $\mathbb{R}^n$, là một đồ thị
$$ \{ (y, h(y)) : y \in V \} , \qquad V \subseteq \mathbb{R}^{n-1} \text{ là một hình cầu mở}, \quad h \colon V \to \mathbb{R} \text{ trơn} . $$ {#eq:hos-graph}

::: definition def:hos-surface-measure (Độ đo mặt) {lean="none: Mathlib has the sphere measure, but no surface measure on a graph"}
*Độ đo mặt* $\sigma$ trên đồ thị @eq:hos-graph là
$$ \sigma(E) = \int_{\{y \in V : (y, h(y)) \in E\}} \big( 1 + |\nabla h(y)|^2 \big)^{1/2} \, dy \qquad (E \text{ là một tập Borel}) . $$ {#eq:hos-surface-measure}
Độ đo mặt trên một siêu mặt $S$ là độ đo Borel trên $S$ được cho bởi công thức này trên mỗi mảnh của $S$ là đồ thị sau một phép quay.
:::

Một mảnh của $S$ có thể là đồ thị trên hai siêu phẳng, nên ta phải chứng minh rằng cả hai cho cùng một độ đo. Giả sử $X(y) = (y, h(y))$ và $\tilde X(z) = O^{\mathsf T} (z, \tilde h(z))$, với một ma trận trực giao $O$, mô tả cùng một mảnh. Khi đó $X = \tilde X \circ \tau$, trong đó $\tau(y)$ gồm $n - 1$ tọa độ đầu của $O X(y)$. Ánh xạ $\tau$ trơn, và ánh xạ ngược của nó cũng trơn vì cùng một lý do. Quy tắc dây chuyền cho $DX = (D\tilde X \circ \tau) \, D\tau$. Vì $DX^{\mathsf T} DX = 1 + \nabla h \, \nabla h^{\mathsf T}$ có định thức $1 + |\nabla h|^2$, ta được
$$ \big( 1 + |\nabla h(y)|^2 \big)^{1/2} = \big( 1 + |\nabla\tilde h(\tau(y))|^2 \big)^{1/2} \, |{\det D\tau(y)}| . $$
Bây giờ ta dùng @thm:cvar-change-of-variables. Với mặt cầu đơn vị $\sigma$ là độ đo của @def:cvar-surface-measure (câu hỏi 3 ở dưới).

Với một hàm trơn $\psi$ trên $S$ có giá compact, ta nghiên cứu biến đổi Fourier của độ đo $\mu = \psi\sigma$:
$$ \hat\mu(\xi) = \int_S e^{-2\pi i x \cdot \xi} \, \psi(x) \, d\sigma(x) . $$
Ở đây $\psi$ trơn nếu $\psi(y, h(y))$ trơn trên mỗi đồ thị. Trên một mảnh phẳng không có sự giảm. Nếu $S$ là siêu phẳng $x_n = 0$, thì $\hat\mu(0, \dots, 0, \xi_n) = \int \psi \, d\sigma$ với mỗi $\xi_n$.

## Độ cong

::: definition def:hos-curvature (Mặt có độ cong) {lean="none: Mathlib has no curvature of surfaces"}
Một siêu mặt $S$ có *độ cong Gauss khác không* tại điểm $(y, h(y))$ của đồ thị @eq:hos-graph nếu $\det D^2 h(y) \ne 0$.
:::

Điều này không phụ thuộc vào đồ thị. Gọi $\nu$ là một vectơ pháp tuyến đơn vị của $S$ tại $x_0 = X(y_0)$, vậy $\nu = \pm (1 + |\nabla h(y_0)|^2)^{-1/2} \, (-\nabla h(y_0), 1)$. Hàm $f(y) = \nu \cdot X(y)$ có một điểm tới hạn tại $y_0$, và $D^2 f(y_0) = \pm (1 + |\nabla h(y_0)|^2)^{-1/2} \, D^2 h(y_0)$. Với một đồ thị thứ hai có $X = \tilde X \circ \tau$ đặt $\tilde f = \nu \cdot \tilde X$. Khi đó $f = \tilde f \circ \tau$. Tại một điểm tới hạn, ma trận Hesse thay đổi theo $D^2 f = D\tau^{\mathsf T} \, D^2 \tilde f \, D\tau$, vì các số hạng chứa đạo hàm cấp một của $\tilde f$ bằng $0$. Vậy $D^2 f$ khả nghịch khi và chỉ khi $D^2 \tilde f$ khả nghịch.

Ở gần điểm thấp nhất, mặt cầu đơn vị là đồ thị của $h(y) = -\sqrt{1 - |y|^2}$ với $D^2 h(0) = 1$. Do tính đối xứng, mặt cầu có độ cong khác không ở mọi nơi. Mặt paraboloid $x_n = |y|^2$ có $D^2 h = 2$. Với một mặt trụ, $h$ không phụ thuộc vào một biến, nên $\det D^2 h = 0$.

## Sự giảm

::: theorem thm:hos-surface-decay (Sự giảm đối với các mặt có độ cong) {lean="none: new; Mathlib has no surface measures on graphs"}
Cho $S$ là một siêu mặt trơn trong $\mathbb{R}^n$ với $n \ge 2$, cho $\psi$ là một hàm trơn trên $S$ có giá compact, và đặt $\mu = \psi\sigma$.

1. Giả sử $S$ có độ cong Gauss khác không tại mỗi điểm của $\operatorname{supp} \psi$. Khi đó với mỗi đa chỉ số $\beta$ có một hằng số $C$ sao cho
$$ |\partial^\beta \hat\mu(\xi)| \le C \, (1 + |\xi|)^{-(n-1)/2} \qquad (\xi \in \mathbb{R}^n) . $$ {#eq:hos-surface-decay}
2. Cho $K$ là một tập compact các vectơ đơn vị, trong đó không có vectơ nào vuông góc với $S$ tại một điểm của $\operatorname{supp} \psi$. Khi đó với mỗi $N$ có một hằng số $C_N$ sao cho $|\hat\mu(\xi)| \le C_N (1 + |\xi|)^{-N}$ với mọi $\xi \ne 0$ có $\frac{\xi}{|\xi|} \in K$. Ở phần này độ cong có thể bằng $0$.
:::

Trên một đồ thị $\hat\mu(\xi)$ là một tích phân dao động theo $n - 1$ biến với tham số $2\pi |\xi|$. Các điểm tới hạn là những điểm mà tại đó $\xi$ vuông góc với $S$, và nhờ độ cong chúng không suy biến. Để có đồng thời mọi hướng của $\xi$, ta dùng các dạng đều của các định lý trên và tính compact.

::: proof
*Chuẩn bị.* Hàm $\partial^\beta \hat\mu$ là biến đổi của $(-2\pi i x)^\beta \psi\sigma$, và mật độ này trơn với cùng giá. Vậy ta có thể lấy $\beta = 0$. Vì $|\hat\mu| \le \int |\psi| \, d\sigma$, ta có thể giả sử $|\xi| \ge 1$. Ta phủ $\operatorname{supp} \psi$ bằng hữu hạn tập mở mà trên đó $S$ là một đồ thị sau một phép quay, và cắt $\psi$ theo @eq:hos-partition. Khi quay $S$ thì $\hat\mu$ cũng quay theo. Vậy ta có thể giả sử $S$ là đồ thị @eq:hos-graph.

Cho $\xi = |\xi| \, \omega$ với $\omega = (\omega', \omega_n)$, và cho $\lambda = 2\pi |\xi|$. Khi đó
$$ \hat\mu(\xi) = \int_V e^{i\lambda\varphi(y, \omega)} \, a(y) \, dy , \quad \varphi(y, \omega) = -\omega' \cdot y - \omega_n h(y) , \quad a(y) = \psi(y, h(y)) \, (1 + |\nabla h(y)|^2)^{1/2} . $$
Ở đây $a \in C_c^\infty(V)$, và $\nabla_y \varphi = -\omega' - \omega_n \nabla h(y)$. Vì các vectơ pháp tuyến tại $(y, h(y))$ là các bội của $(-\nabla h(y), 1)$, gradient này bằng $0$ khi và chỉ khi $\omega$ vuông góc với $S$ tại điểm đó.

*Phần 2.* Trên tập compact $\operatorname{supp} a \times K$ hàm liên tục $|\nabla_y \varphi|$ không có không điểm, nên nó ít nhất bằng một số $c > 0$. Các đạo hàm của $\varphi(\cdot, \omega)$ có các cận chung trên $\operatorname{supp} a$. Vậy @thm:hos-nonstationary cho cùng một hằng số với mọi $\omega \in K$.

*Phần 1 ở gần một điểm và một hướng.* Cho $y_0 \in \operatorname{supp} a$ và $|\omega_0| = 1$. Ta khẳng định rằng có các hình cầu mở $V_0 \ni y_0$ và $\Omega_0 \ni \omega_0$ sao cho với mỗi $b \in C_c^\infty(V_0)$ có một hằng số $C$ thỏa mãn
$$ \Big| \int e^{i\lambda\varphi(y, \omega)} \, b(y) \, dy \Big| \le C \lambda^{-(n-1)/2} \qquad \text{với mọi } \omega \in \Omega_0 \text{ và } \lambda \ge 1 . $$ {#eq:hos-one-direction}
Nếu $\nabla_y \varphi(y_0, \omega_0) \ne 0$, thì $|\nabla_y \varphi| \ge c > 0$ với mọi $(y, \omega)$ gần $(y_0, \omega_0)$, và @thm:hos-nonstationary cho một cận tốt hơn. Bây giờ cho $\nabla_y \varphi(y_0, \omega_0) = 0$, vậy $\omega_0' = -\omega_{0,n} \nabla h(y_0)$. Khi đó $\omega_{0,n} \ne 0$, vì nếu không thì $\omega_0 = 0$. Ma trận Hesse $D_y^2 \varphi = -\omega_{0,n} \, D^2 h(y_0)$ khả nghịch nhờ độ cong. Vậy phần 2 của @thm:hos-stationary-phase với tham số $\omega$ cho điều khẳng định.

*Phần 1 với mọi điểm và mọi hướng.* Cố định $\omega_0$. Các hình cầu $V_0$ của các điểm $y_0 \in \operatorname{supp} a$ phủ tập compact này, nên hữu hạn hình cầu trong số đó đã phủ nó. Ta cắt $a$ theo @eq:hos-partition thành các mảnh $b$ ứng với các hình cầu này. Giao $\Omega$ của hữu hạn hình cầu $\Omega_0$ là một lân cận của $\omega_0$. Tổng của các cận @eq:hos-one-direction cho $|\hat\mu(\xi)| \le C\lambda^{-(n-1)/2}$ với mọi hướng trong $\Omega$. Mặt cầu đơn vị compact, nên hữu hạn tập $\Omega$ phủ nó. Hằng số lớn nhất trong các hằng số của chúng dùng được cho mọi hướng.
:::

## Mặt cầu

Với mặt cầu đơn vị và $\psi = 1$ ta tìm số hạng chính. Do tính đối xứng, cho $\xi = |\xi| \, e_n$. Các vectơ pháp tuyến có phương này nằm tại các điểm $\pm e_n$ (@fig:hos-sphere). Ở gần $e_n$ pha là $-\sqrt{1 - |y|^2}$ với giá trị $-1$, ma trận Hesse $1$ và ký số $n - 1$. Theo phần 1 của @thm:hos-stationary-phase số hạng chính là $e^{-i\lambda} \, e^{i\pi(n-1)/4} \, (\frac{2\pi}{\lambda})^{(n-1)/2}$ với $\lambda = 2\pi|\xi|$. Điểm $-e_n$ cho liên hợp phức của số này, và phần còn lại của mặt cầu cho $O(\lambda^{-N})$ theo phần 2 của định lý vừa rồi. Vậy
$$ \hat\sigma(\xi) = 2 \, |\xi|^{-(n-1)/2} \cos\big( 2\pi|\xi| - \tfrac{\pi(n-1)}{4} \big) + O\big( |\xi|^{-(n+1)/2} \big) \qquad (|\xi| \ge 1) . $$ {#eq:hos-sphere}

::: figure fig:hos-sphere {fig=n13-hos-sphere width=0.95}
Trái: đường tròn đơn vị và một vectơ $\xi$. Hai chỏm (nét đậm) mà ở đó $\xi$ vuông góc với đường tròn cho số hạng chính. Phải: $\hat\sigma(\xi) = 2\pi J_0(2\pi|\xi|)$ theo $|\xi|$, nằm giữa các đường cong $\pm 2 |\xi|^{-1/2}$ (nét đứt).
:::

::: example ex:hos-sphere-three (Mặt cầu trong $\mathbb{R}^3$)
Phần của mặt cầu đơn vị trong $\mathbb{R}^3$ nằm giữa hai mặt phẳng $x_3 = s$ và $x_3 = t$ với $-1 \le s < t \le 1$ có diện tích $2\pi (t - s)$. Vậy
$$ \hat\sigma(\xi) = 2\pi \int_{-1}^1 e^{-2\pi i t |\xi|} \, dt = \frac{2 \sin(2\pi|\xi|)}{|\xi|} . $$ {#eq:hos-sphere-three}
Với $n = 3$ biểu thức này bằng đúng số hạng chính trong @eq:hos-sphere.
:::

Theo @eq:hos-sphere số mũ $\frac{n-1}{2}$ là số mũ tốt nhất đối với mặt cầu. Nếu độ cong bằng không tại một điểm, sự giảm có thể chậm hơn. Với đường cong $x_2 = x_1^3$ ở gần $0$, sự giảm là $|\xi|^{-1/3}$ (@exr:hos-cubic).

::: check chk:hos-surfaces
1. Với những hướng nào thì mặt paraboloid $x_n = |y|^2$ có một vectơ pháp tuyến? Phần 2 của @thm:hos-surface-decay nói gì về các hướng khác?
2. Tìm sự giảm của $\hat\sigma$ đối với mặt cầu bán kính $r$, và chỉ rõ sự phụ thuộc vào $r$.
3. Cho $E$ là một mảnh của mặt cầu đơn vị và là một đồ thị. Chứng minh rằng $\sigma(E)$ trong @eq:hos-surface-measure bằng $n$ lần thể tích của khối nón trên $E$ có đỉnh $0$.
:::
