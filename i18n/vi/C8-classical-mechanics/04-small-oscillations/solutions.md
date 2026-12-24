---
title: "Lời giải"
source: content/C8-classical-mechanics/04-small-oscillations/solutions.md
source_hash: "3a8c234c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sosc-opening
1. Ở đây $U = \frac14(q^2 - 1)^2$ và $U' = q(q^2 - 1)$, nên các vị trí cân bằng là $0$, $1$ và $-1$. Ta có $U'' = 3q^2 - 1$. Tại $\pm1$ nó bằng $2$, nên đây là các cực tiểu ngặt và ổn định. Tại $0$ nó bằng $-1$, nên $0$ không ổn định theo @prop:sosc-maximum-unstable.
2. Không. Thế năng không đổi trên mặt bàn, nên cực tiểu không ngặt. Một cú đẩy nhỏ cho $q = a + bt$, và quả bóng rời mọi lân cận bị chặn. Ma sát sẽ làm nó dừng lại, nhưng một hệ tự nhiên không có ma sát.
3. Ở đây $p = v$, nên $V = qv$. Phương trình là $q'' = \sin q$, nên $\dot{V} = v^2 + q\sin q$. Biểu thức này dương với $\lvert q\rvert < \pi$ và $(q, v) \ne (0, 0)$.
:::

::: answer chk:sosc-linearization
1. $T = \frac12m(1 + 4k^2x^2)x'^2$ và $U = mgkx^2$. Vậy $T_0 = m$ và $U_0 = 2mgk$, và tần số là $\sqrt{U_0/T_0} = \sqrt{2gk}$.
2. Theo @eq:sosc-congruence cả hai số nhận cùng một thừa số $J^2$ khi tọa độ thay đổi, nên thương $U_0/T_0$ giữ nguyên.
3. Không biết gì. Ở đây $U_0 = 0$, và @pit:sosc-flat cho một hệ ổn định và một hệ không ổn định với $L_2$ này.
:::

::: answer chk:sosc-normal-modes
1. $(2 - \lambda)^2 - 1 = 0$ cho $\lambda_1 = 1$ với hình dạng $(1, -1)$ và $\lambda_2 = 3$ với hình dạng $(1, 1)$.
2. $q(t) = (a + bt)s_1 + A\cos(2t - \delta)\,s_2$ với các số $a$, $b$, $A$, $\delta$. Chuyển động tuần hoàn khi và chỉ khi $b = 0$.
3. Các ma trận đối xứng, nên $s_j \cdot U_0s_k = s_k \cdot U_0s_j$. Vế trái là $\lambda_k\,s_j \cdot T_0s_k$, và vế phải là $\lambda_j\,s_k \cdot T_0s_j = \lambda_j\,s_j \cdot T_0s_k$. Vậy $(\lambda_k - \lambda_j)\,s_j \cdot T_0s_k = 0$, và thừa số thứ nhất khác $0$.
:::

::: answer chk:sosc-examples
1. Tính theo giây tần số là $0.765367\sqrt{g/\ell}$. Vậy chu kỳ là $2\pi/(0.765367\sqrt{9.81}) \approx 2.62$ s.
2. Không. Điểm xuất phát $(A, A)$ là một bội của hình dạng thứ nhất, nên chỉ dao động chuẩn thứ nhất chuyển động. Cả hai con lắc dao động với biên độ không đổi $A$, và lò xo không bao giờ bị giãn.
3. $U_2 = \frac12k\sum(q_{j+1} - q_j)^2$ chỉ bằng $0$ nếu mọi hiệu bằng $0$. Khi đó mọi $q_j$ bằng $q_0 = 0$. Vậy $U_0$ xác định dương, và mọi nghiệm đều dương.
:::

::: answer chk:sosc-rayleigh
1. $R(1, 1) = (2 + 1)/(2 + 1 + 1 + 1) = \frac35$, nên $\nu_1 \le \sqrt{3/5} = 0.774597$. Giá trị đúng là $0.765367$.
2. Lò xo mới giữa các khối lượng $i$ và $j$ cộng $k'(q_i - q_j)^2$ vào $q \cdot U_0q$. Dạng này nửa xác định dương, nên theo @prop:sosc-stiffer không tần số nào giảm. Một dao động chuẩn với $q_i = q_j$ giữ nguyên tần số của nó.
3. Không số nào. Với $q_1 = 0$ phương trình là $(2 - r\lambda)(1 - \lambda) - 1 = r\lambda^2 - (2 + r)\lambda + 1 = 0$. Vế trái là $1$ tại $\lambda = 0$, là $-1$ tại $\lambda = 1$, và là $1$ tại $\lambda = 1 + \frac2r = \frac{11}{3}$.
:::

::: answer chk:sosc-forced
1. $f_1 = \sqrt2$ và $f_2 = 0$. Vậy cộng hưởng duy nhất là tại $\Omega = 1$. Dao động chuẩn thứ hai không chịu ảnh hưởng của lực.
2. Hình dạng thứ nhất là $s_1 = (1, 1, 1)/\sqrt{2 + r}$, nên $f_1 = 1/\sqrt{2 + r}$. Phương trình $y_1'' = f_1\cos\Omega t$ cho $y_1 = -f_1\cos(\Omega t)/\Omega^2 + a + bt$. Đáp ứng với lực là một chuyển động bị chặn của cả phân tử với mỗi $\Omega > 0$. Phần $a + bt$ đến từ điểm xuất phát.
3. Theo @eq:sosc-amplitude biên độ là $1/\sqrt{(1 - \Omega^2)^2 + 0.01\,\Omega^2}$. Tại $\Omega = 1$ nó bằng $10$. Gần $\Omega = 0$ nó gần $1$.
:::

::: answer chk:sosc-parametric
1. Các nghiệm với các điểm xuất phát $(1, 0)$ và $(0, 1)$ là $\cos\nu t$ và $\sin(\nu t)/\nu$. Vậy
$$ M = \begin{pmatrix} \cos\nu\tau & \sin(\nu\tau)/\nu \\ -\nu\sin\nu\tau & \cos\nu\tau \end{pmatrix} , \qquad \det M = \cos^2\nu\tau + \sin^2\nu\tau = 1 . $$
2. Với nửa chu kỳ, $1.5$ s. Hệ số phải thay đổi với tần số gấp đôi tần số của cái đu.
3. Ước lượng là $\Omega = \sqrt{2g\ell}/d = \sqrt{2 \cdot 9.81 \cdot 0.2}/0.003 \approx 660$ radian mỗi giây. Đây là $660 \cdot 60/(2\pi) \approx 6300$ vòng mỗi phút. Ở đây $d/\ell = 0.015$ nhỏ, nên điều kiện giới hạn là một ước lượng tốt cho phương trình tuyến tính.
:::

## Lời giải

::: solution exr:sosc-two-masses
Thế năng là $\frac12k\bigl( q_1^2 + (q_2 - q_1)^2 + q_2^2 \bigr)$. Vậy $T_0 = mI$ và $U_0 = k\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$. Với $\mu = m\lambda/k$ phương trình là $(2 - \mu)^2 - 1 = 0$, nên $\mu = 1$ hoặc $\mu = 3$.

Các tần số chuẩn là $\sqrt{k/m}$ với hình dạng $(1, 1)$ và $\sqrt{3k/m}$ với hình dạng $(1, -1)$. Trong dao động chuẩn thứ nhất lò xo ở giữa giữ nguyên độ dài. Trong dao động chuẩn thứ hai các khối lượng chuyển động ngược nhau.
:::

::: solution exr:sosc-free-chain
Đây là @ex:sosc-co2 với $r = 1$. Theo đơn vị $k/m$ các nghiệm là $0$, $1$ và $1 + 2 = 3$. Các hình dạng là $(1, 1, 1)$, $(1, 0, -1)$ và $(1, -2, 1)$.

Kiểm tra hình dạng cuối: $U_0(1, -2, 1) = (3, -6, 3) = 3\,(1, -2, 1)$. Dao động không là $(1, 1, 1)$, một chuyển động của cả chuỗi dọc theo đường thẳng.
:::

::: solution exr:sosc-peak
Theo @eq:sosc-amplitude biên độ là $1/\sqrt{(1 - \Omega^2)^2 + 0.01\,\Omega^2}$. Nó cho

| $\Omega$ | $0.9$ | $1$ | $1.1$ | $2$ |
| --- | --- | --- | --- | --- |
| biên độ | $4.76$ | $10$ | $4.22$ | $0.333$ |

Biên độ lớn nhất là tại $\Omega = \sqrt{1 - 0.005} = 0.997497$. Ở đó $(1 - \Omega^2)^2 = 0.000025$ và $0.01\,\Omega^2 = 0.00995$, nên biên độ là $1/\sqrt{0.009975} = 10.0125$. Đỉnh nằm hơi lệch về bên trái của $1$ và cao hơn $10$ một chút.
:::

::: solution exr:sosc-well
$U = \frac12q^2 + \frac1q$ và $U' = q - \frac{1}{q^2}$, chỉ bằng $0$ trên $q > 0$ tại $q = 1$. Ở đó $U'' = 1 + \frac{2}{q^3} = 3 > 0$. Vậy $1$ là một cực tiểu ngặt, và nó ổn định theo @thm:sosc-lagrange-dirichlet. Với $T_0 = 1$ và $U_0 = 3$ tần số là $\sqrt3$.
:::

::: solution exr:sosc-equilibria
Một đường cong hằng $q(t) = p$ có $q' = 0$ và $q'' = 0$. Khi đó vế trái của @eq:lagm-natural-equations bằng $0$. Vậy đường cong là một chuyển động khi và chỉ khi $\partial U/\partial q^i(p) = 0$ với mọi $i$, tức là khi $dU(p) = 0$.

Trong một bản đồ trường là $Z(q, v) = (v, a(q, v))$, trong đó $a(q, v)$ là nghiệm của @eq:lagm-natural-equations theo các gia tốc. Nếu $Z(q, v) = 0$, thì $v = 0$, và $a(q, 0) = 0$. Với $v = 0$ các phương trình nói rằng $\sum_jg_{ij}(q)\,a^j(q, 0) = -\partial U/\partial q^i(q)$. Ma trận $(g_{ij})$ khả nghịch, nên $a(q, 0) = 0$ khi và chỉ khi $dU(q) = 0$.
:::

::: solution exr:sosc-double
Gần $(0, 0)$ ta đặt $\cos\Delta = 1$ và $\sin\theta_i = \theta_i$, và bỏ các số hạng có $\sin\Delta\,\theta_i'^2$, là các số hạng bậc ba. Các phương trình trở thành $2\theta_1'' + \theta_2'' = -2\theta_1$ và $\theta_1'' + \theta_2'' = -\theta_2$. Đây là các ma trận @eq:sosc-double-matrices, và $\lambda^2 - 4\lambda + 2 = 0$ cho $\nu^2 = 2 \mp \sqrt2$.

Tại $(0, \pi)$ đặt $\theta_2 = \pi + \phi$. Bây giờ $\cos\Delta = -1$ và $\sin\theta_2 = -\phi$ đến bậc nhất. Các phương trình trở thành $2\theta_1'' - \phi'' = -2\theta_1$ và $-\theta_1'' + \phi'' = \phi$, nên
$$ T_0 = \begin{pmatrix} 2 & -1 \\ -1 & 1 \end{pmatrix} , \qquad U_0 = \begin{pmatrix} 2 & 0 \\ 0 & -1 \end{pmatrix} , \qquad \det(U_0 - \lambda T_0) = (2 - 2\lambda)(-1 - \lambda) - \lambda^2 = \lambda^2 - 2 . $$
Các nghiệm là $\lambda = \pm\sqrt2$. Với $s = (u, w)$ hàng thứ hai nói rằng $-w = \lambda(w - u)$, nên $w/u = \lambda/(1 + \lambda)$. Tỉ số này là $2 - \sqrt2$ với $\sqrt2$ và là $2 + \sqrt2$ với $-\sqrt2$.

Cho $\kappa = 2^{1/4}$. Mọi chuyển động của hệ tuyến tính hóa là $A\cos(\kappa t - \delta)\,(1, 2 - \sqrt2) + (ae^{\kappa t} + be^{-\kappa t})\,(1, 2 + \sqrt2)$. Một phần là một dao động chuẩn. Phần kia tăng với mỗi điểm xuất phát có $a \ne 0$.
:::

::: solution exr:sosc-beat-period
Biên độ của con lắc thứ nhất tại thời điểm $t$ là $A\lvert\cos\frac12(\nu_2 - \nu_1)t\rvert$. Một sự đổi dấu của thừa số chậm không thay đổi việc con lắc đu xa đến đâu. Hàm $\lvert\cos x\rvert$ có chu kỳ $\pi$, nên biên độ có chu kỳ $T$ với $\frac12(\nu_2 - \nu_1)T = \pi$, tức là $T = 2\pi/(\nu_2 - \nu_1)$. Điều này cũng đúng với $\lvert\sin x\rvert$ và con lắc thứ hai.

Vì $\nu_2^2 - \nu_1^2 = 2\eta$, ta có $\nu_2 - \nu_1 = 2\eta/(\nu_1 + \nu_2)$. Vậy $T = \pi(\nu_1 + \nu_2)/\eta$. Khi $\eta \to 0$, $\nu_2$ tiến đến $\nu_1 = \sqrt{g/\ell}$, và thương của $T$ và $2\pi\sqrt{g/\ell}/\eta$ tiến đến $1$. Với $g/\ell = 1$ và $\eta = 0.1$ hai giá trị là $65.83$ và $62.83$.
:::

::: solution exr:sosc-co2-modes
Với $s = (u_1, u_2, u_3)$ các phương trình $U_0s = \lambda T_0s$ là
$$ (1 - \lambda)u_1 = u_2 , \qquad (2 - r\lambda)u_2 = u_1 + u_3 , \qquad (1 - \lambda)u_3 = u_2 . $$
Phương trình thứ nhất và thứ ba cho $(1 - \lambda)(u_1 - u_3) = 0$.

Nếu $\lambda = 1$, thì $u_2 = 0$ và $u_3 = -u_1$. Đây là hình dạng $(1, 0, -1)$.

Nếu $\lambda \ne 1$, thì $u_1 = u_3$, và nó khác $0$, vì nếu không thì $s = 0$. Lấy $u_1 = 1$. Khi đó $u_2 = 1 - \lambda$ và $(2 - r\lambda)(1 - \lambda) = 2$, tức là $\lambda(r\lambda - r - 2) = 0$. Nghiệm $\lambda = 0$ có hình dạng $(1, 1, 1)$, và $\lambda = 1 + \frac2r$ có hình dạng $(1, -\frac2r, 1)$.

Khi $r \to \infty$, hai dao động đầu giữ nguyên. Nghiệm thứ ba tiến đến $1$ và hình dạng của nó tiến đến $(1, 0, 1)$. Vậy nguyên tử nặng ở giữa dần đứng yên, và mỗi nguyên tử ngoài dao động trên lò xo của nó như trên một bức tường, với tần số $1$.
:::

::: solution exr:sosc-stiffer
1. Cho $R'$ là thương ứng với $(T_0, U_0')$. Với mỗi $x \ne 0$ ta có $x \cdot U_0'x \ge x \cdot U_0x$, nên $R'(x) \ge R(x)$. Khi đó với mỗi không gian con $S$ giá trị lớn nhất của $R'$ trên $S$ ít nhất bằng giá trị lớn nhất của $R$ trên $S$. Lấy giá trị nhỏ nhất trên mọi $S$ có số chiều $k$. Theo @eq:sosc-minmax, $\lambda_k' \ge \lambda_k$.

2. Ma trận $T_0'$ xác định dương, là tổng của một ma trận xác định dương và một ma trận nửa xác định dương. Với $x \ne 0$ ta có $x \cdot T_0'x \ge x \cdot T_0x > 0$ và $x \cdot U_0x \ge 0$, nên $R'(x) \le R(x)$. Lại theo @eq:sosc-minmax ta có $\lambda_k' \le \lambda_k$.

Với ví dụ, lấy $U_0 = -1$, $T_0 = 1$ và $T_0' = 2$. Khi đó $\lambda_1 = -1$ và $\lambda_1' = -\frac12 > \lambda_1$.
:::

::: solution exr:sosc-two-forms
Cho $e = (e_1, e_2)$ và $f = (f_1, f_2)$ là một cơ sở trong đó cả hai dạng là dạng chéo. Các ma trận của hai dạng là $\frac12\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ và $\frac12\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Dạng chéo có nghĩa là các tích của $e$ và $f$ theo cả hai dạng bằng $0$:
$$ e_1f_1 - e_2f_2 = 0 , \qquad e_2f_1 + e_1f_2 = 0 . $$
Đây là hai phương trình tuyến tính cho $(f_1, f_2)$ với định thức $e_1^2 + e_2^2 > 0$. Vậy $f = 0$, điều không thể có với một vectơ cơ sở. Không dạng nào xác định dương, nên @thm:sosc-normal-modes không áp dụng được.
:::

::: solution exr:sosc-normal-modes
Ma trận $T_0$ xác định dương, nên $T_0 = CC^{\mathsf T}$ với một ma trận khả nghịch $C$. Ma trận $A = C^{-1}U_0C^{-\mathsf T}$ đối xứng, vì $U_0$ đối xứng. Theo @thm:spectral-real có các trị riêng thực $\lambda_1 \le \dots \le \lambda_n$ và một cơ sở trực chuẩn $x_1, \dots, x_n$ với $Ax_k = \lambda_kx_k$. Đặt $s_k = C^{-\mathsf T}x_k$. Các cột này là một cơ sở, vì $C^{-\mathsf T}$ khả nghịch.

Ta kiểm tra @eq:sosc-orthogonal. Trước hết $s_j \cdot T_0s_k = (C^{\mathsf T}s_j) \cdot (C^{\mathsf T}s_k) = x_j \cdot x_k$, bằng $1$ khi $j = k$ và bằng $0$ nếu không. Ngoài ra $U_0 = CAC^{\mathsf T}$, nên $U_0s_k = CAx_k = \lambda_kCx_k = \lambda_kCC^{\mathsf T}s_k = \lambda_kT_0s_k$.

Các nghiệm: $U_0 - \lambda T_0 = C(A - \lambda I)C^{\mathsf T}$, nên $\det(U_0 - \lambda T_0) = (\det C)^2\det(A - \lambda I)$. Các nghiệm của vế trái là các trị riêng của $A$ kể cả bội.

Cho $q = \sum_ky_ks_k$. Khi đó $q' \cdot T_0q' = \sum_{j,k}y_j'y_k'\,s_j \cdot T_0s_k = \sum_k(y_k')^2$, và $q \cdot U_0q = \sum_{j,k}y_jy_k\lambda_k\,s_j \cdot T_0s_k = \sum_k\lambda_ky_k^2$. Đây là @eq:sosc-diagonal. Phương trình $T_0q'' + U_0q = 0$ trở thành $\sum_k(y_k'' + \lambda_ky_k)\,T_0s_k = 0$. Các cột $T_0s_k$ độc lập tuyến tính, nên mỗi ngoặc bằng $0$.

Nếu $U_0$ xác định dương, thì $\lambda_k = s_k \cdot U_0s_k > 0$.
:::

::: solution exr:sosc-lagrange-dirichlet
Lấy một bản đồ quanh $p$ và một lân cận mở $W$ của $p$ trong đó với $U(q) > U(p)$ với mọi $q \in W$, $q \ne p$. Lân cận này tồn tại vì $p$ là một cực tiểu địa phương ngặt. Theo @prop:sosc-equilibria điểm $(p, 0)$ là một điểm cân bằng của $Z$, vì một cực tiểu địa phương là một điểm tới hạn. Trên tập mở $W \times \mathbb{R}^n$ cho $V = E - U(p)$, như trong @eq:sosc-lyapunov. Ta kiểm tra hai điều kiện của @def:lyap-function.

1. $V(p, 0) = 0$. Cho $(q, v) \ne (p, 0)$. Nếu $q \ne p$, thì $U(q) - U(p) > 0$ và $T \ge 0$. Nếu $q = p$, thì $v \ne 0$ và $T(p, v) > 0$, vì động năng xác định dương. Vậy $V(q, v) > 0$.
2. Năng lượng không đổi dọc theo mỗi chuyển động (@thm:lagm-energy), nên $\dot{V} = 0 \le 0$.

Vậy $V$ là một hàm Lyapunov tại $(p, 0)$, và theo @thm:lyap-stability điểm cân bằng ổn định.

Tính ngặt của cực tiểu được dùng trong điều kiện 1. Nếu $U(q) = U(p)$ với các điểm $q \ne p$ gần $p$ tùy ý, thì $V(q, 0) = 0$ ở đó, và điều kiện sai. Một lân cận là đủ, vì định nghĩa của một hàm Lyapunov đòi hỏi một tập mở quanh điểm cân bằng chứ không phải cả không gian. Khi đó định lý giữ một chuyển động có điểm xuất phát gần $(p, 0)$ ở trong một hình cầu nhỏ với mọi $t \ge 0$.
:::

::: solution exr:sosc-chain
Cho $\theta = j\pi/(n + 1)$ và $u_i = \sin i\theta$ với $i = 0, \dots, n + 1$. Khi đó $u_0 = 0$ và $u_{n+1} = \sin j\pi = 0$, như hai đầu cố định đòi hỏi. Với $1 \le i \le n$ công thức $\sin(i - 1)\theta + \sin(i + 1)\theta = 2\cos\theta\sin i\theta$ cho
$$ k(-u_{i-1} + 2u_i - u_{i+1}) = 2k(1 - \cos\theta)\,u_i = 4k\sin^2\tfrac{\theta}{2}\;u_i . $$
Vậy cột $s = (u_1, \dots, u_n)$ thỏa mãn $U_0s = \lambda\,ms$ với $\lambda = 4\frac km\sin^2\frac{\theta}{2}$. Nó khác $0$, vì $u_1 = \sin\theta > 0$ với $0 < \theta < \pi$. Căn bậc hai của $\lambda$ là @eq:sosc-chain-frequencies.

Với $j = 1, \dots, n$ các góc $\theta/2$ khác nhau và nằm trong $(0, \frac{\pi}{2})$, nơi hàm sin tăng. Vậy ta có $n$ nghiệm khác nhau. Đa thức @eq:sosc-secular có bậc $n$, nên đây là tất cả các nghiệm.

Hai hình dạng ứng với các nghiệm khác nhau, nên $s_j \cdot T_0s_k = 0$ với $j \ne k$, theo câu hỏi thứ ba của @chk:sosc-normal-modes. Ở đây $T_0 = mI$, nên $s_j \cdot s_k = 0$.
:::

::: solution exr:sosc-interlace
Chọn một cơ sở của $H$. Trong đó các hạn chế của $T_2$ và $U_2$ có các ma trận đối xứng cỡ $n - 1$, và ma trận thứ nhất xác định dương. Vậy @thm:sosc-normal-modes và @prop:sosc-minmax đúng trên $H$, và thương ở đó là hạn chế của $R$. Cho $s_1', \dots, s_{n-1}' \in H$ là các hình dạng trên $H$.

Công thức thứ nhất trên $H$ nói rằng $\lambda_k'$ là giá trị nhỏ nhất của $\max_SR$ trên các $S \subseteq H$ có số chiều $k$. Đây là một số trong các không gian con của $\mathbb{R}^n$ có số chiều $k$, nên $\lambda_k' \ge \lambda_k$. Công thức thứ hai trên $H$ có các không gian con có số chiều $(n - 1) - k + 1 = n - k$. Vậy $\lambda_k'$ là giá trị lớn nhất của $\min_SR$ trên các $S \subseteq H$ có số chiều $n - k$. Trên mọi $S \subseteq \mathbb{R}^n$ có số chiều $n - k = n - (k + 1) + 1$ giá trị lớn nhất là $\lambda_{k+1}$. Vậy $\lambda_k' \le \lambda_{k+1}$.

Cho $s_k \in H$. Từ $U_0s_k = \lambda_kT_0s_k$ ta được $h \cdot U_0s_k = \lambda_k\,h \cdot T_0s_k$ với mọi $h \in H$. Đây là phương trình của một dao động chuẩn cho các dạng hạn chế, với hình dạng $s_k$ và cùng $\lambda_k$.

Bây giờ cho các $\lambda_i$ đều khác nhau, và giả sử $\lambda_k' = \lambda_k$. Bao tuyến tính của $s_1', \dots, s_k'$ có số chiều $k$, và bao tuyến tính của $s_k, \dots, s_n$ có số chiều $n - k + 1$. Tổng là $n + 1$, nên chúng có một vectơ chung $x \ne 0$. Khi đó $R(x) \le \lambda_k' = \lambda_k$. Viết $x = \sum_{i \ge k}y_is_i$. Khi đó $R(x)$ là một trung bình của các số $\lambda_i$, $i \ge k$, với các trọng số $y_i^2$. Nó nhiều nhất bằng số nhỏ nhất trong chúng chỉ khi $y_i = 0$ với $i > k$. Vậy $x$ là một bội của $s_k$, và $s_k \in H$.

Giả sử $\lambda_k' = \lambda_{k+1}$. Bao tuyến tính của $s_k', \dots, s_{n-1}'$ có số chiều $n - k$, và bao tuyến tính của $s_1, \dots, s_{k+1}$ có số chiều $k + 1$. Một vectơ chung $x \ne 0$ có $R(x) \ge \lambda_{k+1}$, và nó là một trung bình của $\lambda_1, \dots, \lambda_{k+1}$. Vậy $x$ là một bội của $s_{k+1}$, và $s_{k+1} \in H$. Nếu không hình dạng nào nằm trong $H$, thì cả hai đẳng thức đều không thể xảy ra.
:::

::: solution exr:sosc-rayleigh1877
1. Với $u = 2\lvert x\rvert/l$ hai tích phân là
$$ \int y^2\,dx = l\int_0^1(1 - u^n)^2\,du = l\Bigl( 1 - \frac{2}{n + 1} + \frac{1}{2n + 1} \Bigr) = \frac{2n^2\,l}{(n + 1)(2n + 1)} , $$
$$ \int y_x^2\,dx = l \cdot \frac{4n^2}{l^2}\int_0^1u^{2n-2}\,du = \frac{4n^2}{(2n - 1)\,l} . $$
Bình phương của tần số là $F\int y_x^2\,dx$ chia cho $\rho\int y^2\,dx$, chính là công thức cần chứng minh.

2. Cho $h(n) = 2(2n^2 + 3n + 1)/(2n - 1)$. Tử số của $h'$ là $2$ nhân với $(4n + 3)(2n - 1) - 2(2n^2 + 3n + 1) = 4n^2 - 4n - 5$. Với $n \ge 1$ nó đổi dấu từ âm sang dương tại $n = \frac12(1 + \sqrt6) = 1.72474$, nên cực tiểu ở đó. Tại $n$ này thương của các đạo hàm cho $h = 2(4n + 3)/2 = 4n + 3 = 5 + 2\sqrt6 = 9.8990$. Các thừa số khi $n = 1$ và $n = 2$ là $12$ và $10$, và $\pi^2 = 9.8696$. Mọi phỏng đoán đều quá cao, và phỏng đoán tốt nhất cao hơn $0.3$ phần trăm.

3. Cho $y$ liên tục với đạo hàm liên tục từng khúc, và $y(\pm l/2) = 0$. Đặt $c(x) = \cos(\pi x/l)$ và $y = cw$ trên $(-l/2, l/2)$. Khi đó $y' = cw' + c'w$, và vì $c'' = -(\pi/l)^2c$,
$$ (y')^2 = c^2(w')^2 + \bigl( cc'w^2 \bigr)' - cc''w^2 = c^2(w')^2 + \bigl( cc'w^2 \bigr)' + \Bigl( \frac{\pi}{l} \Bigr)^2y^2 . $$
Ta có $cc'w^2 = -\frac{\pi}{l}\tan\frac{\pi x}{l}\;y^2$. Gần một đầu, $\lvert y\rvert$ nhiều nhất bằng một hằng số nhân với khoảng cách đến đầu đó, và hàm tang nhiều nhất bằng một hằng số chia cho khoảng cách này. Vậy $cc'w^2 \to 0$ tại cả hai đầu. Lấy tích phân trên $[-l/2 + \delta, l/2 - \delta]$ và cho $\delta \to 0$. Kết quả là $\int(y')^2\,dx \ge (\pi/l)^2\int y^2\,dx$. Vậy thừa số ít nhất bằng $\pi^2$, và nó bằng $\pi^2$ với $y = \cos(\pi x/l)$.
:::

::: solution exr:sosc-kapitza1951
1. Lấy tích phân $\xi'' = \frac{d\,\Omega^2}{\ell}\cos\Omega t\,\sin\bar{q}$ hai lần với $\bar{q}$ cố định. Nghiệm tuần hoàn có trung bình $0$ là $\xi = -\frac d\ell\cos\Omega t\,\sin\bar{q}$. Nó nhỏ khi $d/\ell$ nhỏ.

2. Đặt $\sin q \approx \sin\bar{q} + \xi\cos\bar{q}$ vào phương trình. Các trung bình của $\cos\Omega t$ và của $\xi$ bằng $0$, và trung bình của $\cos^2\Omega t$ là $\frac12$. Vậy trung bình của $-\frac g\ell(\sin\bar{q} + \xi\cos\bar{q})$ là $-\frac g\ell\sin\bar{q}$, và trung bình của $\frac{d\,\Omega^2}{\ell}\cos\Omega t\,(\sin\bar{q} + \xi\cos\bar{q})$ là $-\frac{d^2\Omega^2}{2\ell^2}\sin\bar{q}\cos\bar{q}$. Tổng là phương trình cho $\bar{q}$.

3. Thế năng là
$$ V(\bar{q}) = -\frac g\ell\cos\bar{q} + \frac{d^2\Omega^2}{4\ell^2}\sin^2\bar{q} , \qquad V'(\bar{q}) = \sin\bar{q}\,\Bigl( \frac g\ell + \frac{d^2\Omega^2}{2\ell^2}\cos\bar{q} \Bigr) . $$
Các vị trí cân bằng là $0$, $\pi$ và, nếu $d^2\Omega^2 > 2g\ell$, các góc với $\cos\bar{q} = -2g\ell/(d^2\Omega^2)$. Đạo hàm bậc hai là $V'' = \frac g\ell\cos\bar{q} + \frac{d^2\Omega^2}{2\ell^2}\cos2\bar{q}$. Tại $0$ nó dương, nên vị trí thấp nhất ổn định.

Tại $\pi$ nó là $\frac{d^2\Omega^2}{2\ell^2} - \frac g\ell$. Vậy vị trí thẳng đứng hướng lên ổn định khi $d^2\Omega^2 > 2g\ell$, và không ổn định khi $d^2\Omega^2 < 2g\ell$. Khi $d^2\Omega^2 = 2g\ell$ ta có $V' = \frac g\ell\sin\bar{q}\,(1 + \cos\bar{q})$. Nó dương trước $\pi$ và âm sau đó, nên $\pi$ là một cực đại ngặt và không ổn định. Đây là điều kiện của @prop:sosc-kapitza. Tại các góc ở giữa, đặt $B = \frac{d^2\Omega^2}{2\ell^2}$. Khi đó $\frac g\ell = -B\cos\bar{q}$ và $V'' = B(-\cos^2\bar{q} + 2\cos^2\bar{q} - 1) = -B\sin^2\bar{q} < 0$, nên các vị trí cân bằng này không ổn định.

Chúng là các đỉnh của hai thành giếng quanh $\pi$. Cho $\psi$ là góc với $\cos\psi = 2g\ell/(d^2\Omega^2)$ và $0 < \psi < \frac\pi2$. Một thanh xuất phát từ trạng thái nghỉ trong chuyển động chậm, với độ nghiêng nhỏ hơn $\psi$ so với vị trí thẳng đứng, dao động quanh vị trí này. Với độ nghiêng lớn hơn nó đổ.

4. Hai bước chưa được chứng minh. Ta đã bỏ các số hạng nhỏ hơn trong phương trình cho $\xi$, và ta đã thay các số hạng nhanh bằng trung bình của chúng trên một chu kỳ. Để làm cho điều này chính xác, phải chặn hiệu giữa $q$ và $\bar{q}$ trên những khoảng thời gian dài. Chương 11 xét câu hỏi này.
:::

::: solution exr:sosc-compute
Gọi `Inverted(0.1, w, 2000)` cho $21$ tốc độ. Bảng cho thấy mỗi tốc độ thứ hai cho đến $14$, rồi các tốc độ quanh ngưỡng và tốc độ cuối.

| $\Omega$ | $10$ | $11$ | $12$ | $13$ | $14$ | $14.5$ | $15$ | $20$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\operatorname{tr}M$ | $2.206$ | $2.134$ | $2.080$ | $2.038$ | $2.005$ | $1.991$ | $1.979$ | $1.901$ |

Tốc độ đầu tiên có $\lvert\operatorname{tr}M\rvert < 2$ là $14.5$. Công thức đến từ @eq:sosc-kapitza-trace, vì $\kappa\alpha^2 = g/(\ell\Omega^2) = 1/\Omega^2$. Nó cho $2.197$ tại $\Omega = 10$, $2.004$ tại $14$, $1.990$ tại $14.5$ và $1.901$ tại $20$. Vậy nó thấp hơn khoảng $0.008$ tại $\Omega = 10$, và gần hơn nhiều ở gần ngưỡng.
:::

::: solution exr:sosc-lean
Khẳng định thứ nhất là một bổ đề của Mathlib. Với khẳng định thứ hai, lấy tích vô hướng của $U_0x = \lambda T_0x$ với $x$. Khi đó $\lambda\,(x \cdot T_0x) = x \cdot U_0x > 0$ và $x \cdot T_0x > 0$, nên $\lambda > 0$.

```lean
import Mathlib.Analysis.Matrix.PosDef

open Matrix

example {n : Type*} [Fintype n] [DecidableEq n] (A : Matrix n n ℝ) (hA : A.PosDef) (i : n) :
    0 < hA.isHermitian.eigenvalues i :=
  hA.eigenvalues_pos i

example {n : Type*} [Fintype n] (T U : Matrix n n ℝ) (hT : T.PosDef) (hU : U.PosDef)
    (x : n → ℝ) (hx : x ≠ 0) (c : ℝ) (h : U *ᵥ x = c • (T *ᵥ x)) : 0 < c := by
  have h1 := hU.dotProduct_mulVec_pos hx
  have h2 := hT.dotProduct_mulVec_pos hx
  rw [h, dotProduct_smul, smul_eq_mul] at h1
  exact pos_of_mul_pos_left h1 h2.le
```
:::
