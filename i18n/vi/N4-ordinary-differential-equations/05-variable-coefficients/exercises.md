---
title: Bài tập
source: content/N4-ordinary-differential-equations/05-variable-coefficients/exercises.md
source_hash: "efb7811d"
translator: agent
reviewed_by: ""
---

::: exercise exr:lvar-check-fundamental {level=1}
Chứng minh rằng $X(t) = \begin{bmatrix} t & t^2 \\ 1 & 2t \end{bmatrix}$ là một ma trận cơ bản của $\mathbf{x}' = \begin{bmatrix} 0 & 1 \\ -2/t^2 & 2/t \end{bmatrix} \mathbf{x}$ trên $(0, \infty)$. Tìm $\Phi(t, 1)$, và kiểm tra công thức Abel cho $\det X$.
:::

::: exercise exr:lvar-wronskian-exp {level=1}
Tính định thức Wronski $W(e^t, e^{2t})$. Tìm một phương trình hệ số hằng $y'' + p y' + q y = 0$ có hai nghiệm này, và kiểm tra @eq:lvar-abel-two cho nó.
:::

::: exercise exr:lvar-euler-cauchy-solve {level=1}
Tìm một hệ nghiệm cơ bản của $t^2 y'' - 3t y' + 13 y = 0$ trên $(0, \infty)$, và nghiệm với $y(1) = 0$ và $y'(1) = 3$. Nghiệm này có bao nhiêu không điểm trong $(0, 1]$?
:::

::: exercise exr:lvar-intervals {level=1}
Trên những khoảng nào thì @thm:lvar-global cho các nghiệm trên toàn khoảng?

1. $(1 - t^2) y'' - 2t y' + 6 y = 0$. Chứng minh rằng $y = 3t^2 - 1$ là một nghiệm trên toàn bộ $\mathbb{R}$.
2. $x' = (\tan t) \, x$. Tìm mọi nghiệm, và chứng minh rằng không nghiệm nào ngoài $0$ kéo dài được qua $t = \pi/2$.
:::

::: exercise exr:lvar-reduction {level=2}
Hàm $y_1 = t^2$ là nghiệm của $t^2 y'' - 2y = 0$ trên $(0, \infty)$. Tìm một nghiệm thứ hai bằng @prop:lvar-reduction, và so sánh với @prop:lvar-euler-cauchy. Sau đó giải $t^2 y'' - 2y = t^3$ với $y(1) = y'(1) = 0$ bằng @eq:lvar-green.
:::

::: exercise exr:lvar-sec {level=2}
Giải $y'' + y = \sec t$ trên $(-\pi/2, \pi/2)$ với $y(0) = y'(0) = 0$ bằng phương pháp biến thiên hằng số. Điều gì xảy ra với $y$ và $y'$ khi $t \to \pi/2$?
:::

::: exercise exr:lvar-constant-multipliers {level=2}
1. Một ma trận hằng $A$ có mọi chu kỳ $T > 0$. Tìm ma trận đơn đạo và các nhân tử của nó ứng với chu kỳ $T$.
2. Cho $a \colon \mathbb{R} \to \mathbb{R}$ liên tục với chu kỳ $T$, và đặt $\bar a = \frac1T \int_0^T a$. Tìm nhân tử của $x' = a(t) x$, và các thừa số $P(t)$ và $B$ của @thm:lvar-floquet.
:::

::: exercise exr:lvar-step-hill {level=2}
Cho $Q(t) = \omega_1^2$ với $0 \le t < T/2$ và $Q(t) = \omega_2^2$ với $T/2 \le t < T$, được mở rộng tuần hoàn với chu kỳ $T$, trong đó $\omega_1, \omega_2 > 0$. Hàm $Q$ này không liên tục, nhưng hàm $y$ thuộc lớp $C^1$ là nghiệm của $y'' + Q y = 0$ trên mỗi khúc có dáng điệu như trong @sec:lvar-hill. Chứng minh rằng
$$ \Delta = 2 \cos\theta_1 \cos\theta_2 - \Big( \frac{\omega_1}{\omega_2} + \frac{\omega_2}{\omega_1} \Big) \sin\theta_1 \sin\theta_2 , \qquad \theta_j = \frac{\omega_j T}{2} . $$
Lấy $\omega_1 = 1$, $\omega_2 = 3$ và $T = \pi$. Chứng minh rằng có các nghiệm không bị chặn, mặc dù $Q \ge 1$ ở mọi nơi.
:::

::: exercise exr:lvar-scalar-multiple {level=2}
Cho $A(t) A(s) = A(s) A(t)$ với mọi $s, t \in J$, và đặt $B(t) = \int_s^t A(r) \, dr$ với một $s$ cố định.

1. Chứng minh rằng $B(t)$ giao hoán với $A(t)$, và $\frac{d}{dt} e^{B(t)} = A(t) e^{B(t)}$. Suy ra $\Phi(t, s) = e^{B(t)}$.
2. Áp dụng điều này cho $A(t) = a(t) C$ với một hàm liên tục $a$ và một ma trận hằng $C$.
:::

::: exercise exr:lvar-adjoint {level=2}
Chứng minh rằng $\partial_s \Phi(t, s) = -\Phi(t, s) A(s)$. Chứng minh rằng nếu $X$ là một ma trận cơ bản của @eq:lvar-homogeneous thì $(X^{-1})^{\mathsf T}$ là một ma trận cơ bản của hệ liên hợp $\mathbf{y}' = -A(t)^{\mathsf T} \mathbf{y}$, và $\mathbf{y}(t) \cdot \mathbf{x}(t)$ là hằng số với các nghiệm $\mathbf{x}$ và $\mathbf{y}$ của hai hệ.
:::

::: exercise exr:lvar-mathieu-compute {level=2 compute=true}
Tính $\Delta$ cho phương trình Mathieu với $a = 1$ và $q = 0.05, 0.1, 0.2, 0.3, 0.5$, bằng `HillTrace` hoặc một bộ giải Runge-Kutta bất kỳ. Tìm nhân tử lớn hơn $\rho$ và phần thực $\frac1\pi \ln |\rho|$ của số mũ của nó, và so sánh với $q/2$. Sau đó tìm hai giá trị của $a$ gần $1$ với $\Delta = -2$ khi $q = 0.1$ bằng phương pháp chia đôi.
:::

::: exercise exr:lvar-lean {level=2 lean=true}
Chứng minh trong Lean rằng $\det \begin{bmatrix} e^t & e^{2t} \\ e^t & 2e^{2t} \end{bmatrix} = e^{3t}$ với mọi $t$ thực, tức là định thức Wronski của @exr:lvar-wronskian-exp.
:::

::: lean exr:lvar-lean
:::

::: exercise exr:lvar-normal-form {level=3}
Cho $p$ thuộc lớp $C^1$. Chứng minh rằng phép thế $y = u \exp\big(-\frac12 \int p\big)$ biến $y'' + p y' + q y = 0$ thành
$$ u'' + \Big( q - \frac{p'}{2} - \frac{p^2}{4} \Big) u = 0 . $$
Áp dụng nó cho phương trình Bessel $t^2 y'' + t y' + (t^2 - \nu^2) y = 0$ trên $(0, \infty)$, và tìm mọi nghiệm với $\nu = \frac12$.
:::

::: exercise exr:lvar-abel-direct {level=3}
1. Cho $y_1$, $y_2$ là nghiệm của $y'' + p y' + q y = 0$. Bằng cách lấy đạo hàm, chứng minh rằng $W = y_1 y_2' - y_1' y_2$ thỏa mãn $W' = -pW$, và suy ra @eq:lvar-abel-two mà không dùng ma trận.
2. Cho $y_1, \dots, y_n$ là nghiệm của @eq:lvar-order-n với $g = 0$. Lấy đạo hàm định thức Wronski theo từng hàng, và chứng minh rằng $W' = -p_{n-1} W$.
:::

::: exercise exr:lvar-lyapunov-change {level=3}
Cho $\Phi(t) = P(t) e^{tB}$ như trong @thm:lvar-floquet.

1. Chứng minh rằng $\mathbf{y} = P(t)^{-1}\mathbf{x}$ biến @eq:lvar-homogeneous thành $\mathbf{y}' = B\mathbf{y}$, và $P' = AP - PB$.
2. Ngược lại, cho $Q$ thuộc lớp $C^1$ với chu kỳ $T$ và khả nghịch tại mỗi $t$, và giả sử $\mathbf{x} = Q(t)\mathbf{y}$ biến @eq:lvar-homogeneous thành $\mathbf{y}' = C\mathbf{y}$ với một ma trận hằng $C$. Chứng minh rằng $e^{TC}$ đồng dạng với $M$.
:::

::: exercise exr:lvar-multiplier-product {level=3}
Cho $p$ và $q$ liên tục với chu kỳ $T$.

1. Chứng minh rằng các nhân tử của $y'' + p y' + q y = 0$ có tích bằng $\exp\big(-\int_0^T p\big)$. Suy ra nếu $\int_0^T p < 0$ thì phương trình có một nghiệm không bị chặn.
2. Chứng minh rằng $y = e^{-\gamma t} u$ biến phương trình Mathieu có cản $y'' + 2\gamma y' + (a - 2q \cos 2t) y = 0$ thành phương trình Mathieu cho $u$ với $a - \gamma^2$ thay cho $a$. Biểu diễn các nhân tử của phương trình có cản qua các nhân tử của phương trình Mathieu, và tìm điều kiện để mọi nghiệm dần tới $0$.
:::

::: exercise exr:lvar-floquet-paper {level=4 source=floquet1883}
Floquet xét một phương trình đơn cấp $n$ có các hệ số với chu kỳ $T$, và phép thế tuyến tính mà một chu kỳ tác động lên một hệ nghiệm cơ bản.

1. Chứng minh rằng với mỗi nghiệm $\rho$ của $\det(M - \rho I) = 0$, có một nghiệm với $y(t + T) = \rho \, y(t)$, và nếu $n$ nghiệm đó phân biệt thì mọi nghiệm là tổng của $n$ nghiệm như vậy.
2. Cho $\rho = e^{\mu T}$ là một nghiệm kép chỉ có một vectơ riêng. Chứng minh rằng có các nghiệm $y_1$, $y_2$ với $y_1(t + T) = \rho y_1(t)$ và $y_2(t + T) = \rho y_2(t) + y_1(t)$, và $y_1 = e^{\mu t} p_1(t)$ và $y_2 = e^{\mu t} \big( p_2(t) + \frac{t}{\rho T} p_1(t) \big)$ với các hàm $p_1$, $p_2$ có chu kỳ $T$.
:::

::: exercise exr:lvar-hill-paper {level=4 source=hill1886}
Hill viết hệ số của $y'' + Q y = 0$ dưới dạng một chuỗi Fourier $Q(t) = \sum_k \theta_k e^{2kit}$ với $\theta_{-k} = \theta_k$, và ông tìm một nghiệm $y = \sum_j b_j e^{i(c + 2j)t}$.

1. Chứng minh rằng một nghiệm hình thức phải thỏa mãn $(c + 2j)^2 b_j = \sum_k \theta_{j-k} b_k$ với mọi số nguyên $j$. Hệ vô hạn các phương trình tuyến tính này có một nghiệm khác không chỉ khi một định thức vô hạn triệt tiêu.
2. Với phương trình Mathieu, $\theta_0 = a$, $\theta_{\pm 1} = -q$ và $\theta_k = 0$ trong mọi trường hợp còn lại. Lấy $c = 1$, chỉ giữ các ẩn $b_{-1}$ và $b_0$, và chứng minh rằng hệ bị cắt cụt có một nghiệm khác không đúng khi $a = 1 \pm q$. So sánh với các giá trị của @exr:lvar-mathieu-compute, và giải thích vì sao $c = 1$ thuộc về biên của lưỡi không ổn định.
:::
