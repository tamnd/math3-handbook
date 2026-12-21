---
title: Bài tập
source: content/N4-ordinary-differential-equations/04-dependence/exercises.md
source_hash: "5e46b41c"
translator: agent
reviewed_by: ""
---

::: exercise exr:dep-gronwall-2u {level=1}
Cho $u$ liên tục trên $[0, 1]$ với $u(t) \le 1 + \int_0^t 2u(s) \, ds$. Chứng minh rằng $u(t) \le e^{2t}$. Tìm một hàm mà với nó dấu bằng xảy ra, và một hàm $u \ge 0$ thỏa giả thiết với $u(1) = 0$.
:::

::: exercise exr:dep-variational-square {level=1}
Viết phương trình biến phân của $x' = x^2$ dọc theo nghiệm với $x(0) = \xi$, giải nó, và so sánh kết quả với đạo hàm của $\varphi_t(\xi) = \xi/(1 - t\xi)$ theo $\xi$.
:::

::: exercise exr:dep-divergence {level=1}
Tính độ phân kỳ của mỗi trường, và xác định xem dòng của nó có bảo toàn diện tích không.

1. $x' = y$, $y' = -x^3$.
2. $x' = x - xy$, $y' = -y + xy$.
3. $x' = -x + y^2$, $y' = -2y$.
:::

::: exercise exr:dep-linear-lambda {level=2}
Xét $x' = -x$, $y' = \lambda y$ với $(x, y)(0) = (\xi, \eta)$. Tìm nghiệm, đạo hàm của nó theo $(\xi, \eta)$ và đạo hàm của nó theo $\lambda$. Kiểm tra rằng đạo hàm theo $\lambda$ là nghiệm của @eq:dep-parameter-variational.
:::

::: exercise exr:dep-initial-time {level=2}
Cho $\mathbf{f}$ thuộc lớp $C^1$, và cho $\mathbf{x}(t; t_0, \boldsymbol{\xi})$ là nghiệm với $\mathbf{x}(t_0) = \boldsymbol{\xi}$. Chứng minh rằng $\partial \mathbf{x} / \partial t_0 = -X(t)\, \mathbf{f}(t_0, \boldsymbol{\xi})$, trong đó $X$ là nghiệm của phương trình biến phân với $X(t_0) = I$. Kiểm tra công thức với $x' = tx$.
:::

::: exercise exr:dep-volume-rate {level=2}
Cho $\mathbf{f}$ thuộc lớp $C^1$ trên $W$, và cho $D$ như trong @prop:dep-volume. Chứng minh rằng $\frac{d}{dt} \operatorname{vol} \varphi_t(D) = \int_{\varphi_t(D)} \operatorname{div} \mathbf{f}$.
:::

::: exercise exr:dep-rk4-lipschitz {level=2}
Cho $\mathbf{f}$ thỏa một điều kiện Lipschitz theo $\mathbf{y}$ với hằng số $L$. Chứng minh rằng hàm số gia của phương pháp Runge-Kutta cổ điển thỏa một điều kiện Lipschitz với hằng số $\Lambda = L\big(1 + \tfrac12 hL + \tfrac16 h^2L^2 + \tfrac1{24} h^3L^3\big)$.
:::

::: exercise exr:dep-euler-local {level=2}
Với phương pháp Euler trên $y' = y$, $y(0) = 1$, hãy tìm chính xác sai số địa phương $\tau(t, h)$. Chứng minh rằng sai số toàn cục tại $t = 1$ với $h = 1/N$ là $e - (1 + h)^{1/h}$, và nó xấp xỉ $\tfrac12 e h$ với $h$ nhỏ. So sánh với @thm:dep-global-error.
:::

::: exercise exr:dep-heun-global {level=2}
Với phương pháp Heun trên $y' = -y$, $y(0) = 1$, trên $[0, 1]$: tìm $\boldsymbol{\Phi}$ và $\Lambda$, chứng minh rằng sai số địa phương không quá $\tfrac16 h^3$, và cho chặn của @thm:dep-global-error với $h = 0.1$. Tính sai số thật tại $t = 1$ với $h = 0.1$.
:::

::: exercise exr:dep-damped {level=2}
Với $x'' + cx' + kx = 0$, viết thành một hệ cho $(x, x')$, hãy tìm $\det D\varphi_t$. Một đĩa các trạng thái ban đầu có diện tích $1$ được dòng với $c = 0.5$ di chuyển. Diện tích của nó tại $t = 4$ là bao nhiêu? Câu trả lời có phụ thuộc vào $k$ không?
:::

::: exercise exr:dep-second-variation {level=2}
Cho $f$ thuộc lớp $C^2$ trên $\mathbb{R}$, cho $x(t; \xi)$ là nghiệm của $x' = f(x)$, $x(0) = \xi$, và đặt $X = \partial x/\partial \xi$. Chứng minh rằng $Y = \partial^2 x/\partial \xi^2$ là nghiệm của $Y' = f'(x) Y + f''(x) X^2$ với $Y(0) = 0$. Kiểm tra điều này với $f(x) = x^2$ bằng @exr:dep-variational-square.
:::

::: exercise exr:dep-order-compute {level=2 compute=true}
Dùng @alg:dep-order (hàm `Order`) để đo cấp của phương pháp Runge-Kutta cổ điển cho con lắc trên $[0, 10]$ từ $(1, 0)$, với $n = 50, 100, 200, 400$. Sau đó đo nó cho $y' = \sqrt{t}$, $y(0) = 0$ trên $[0, 1]$, và giải thích kết quả.
:::

::: exercise exr:dep-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng một hàm $f$ trên $[0, b]$ với $\lVert f(0) \rVert \le 1$ và $\lVert f'(x) \rVert \le 2 \lVert f(x) \rVert$ thỏa $\lVert f(x) \rVert \le e^{2x}$, từ `norm_le_gronwallBound_of_norm_deriv_right_le`. Sau đó chứng minh từ `discrete_gronwall` rằng $u_{n+1} \le (1 + h) u_n + C$ với $u_0 = 0$ cho $u_n \le nCe^{nh}$.
:::

::: lean exr:dep-lean
:::

::: exercise exr:dep-gronwall-zero {level=3}
Cho $u \ge 0$ liên tục trên $[a, b]$ với $u(t) \le \int_a^t \beta(s) u(s) \, ds$, trong đó $\beta \ge 0$ liên tục. Chứng minh rằng $u = 0$. Dùng điều này để đưa ra một chứng minh cho tính duy nhất nghiệm của $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ với $\mathbf{f}$ Lipschitz địa phương mà không dùng nguyên lý ánh xạ co.
:::

::: exercise exr:dep-abel {level=3}
Cho $y_1$ và $y_2$ là nghiệm của $y'' + p(t) y' + q(t) y = 0$ với $p$ và $q$ liên tục. Dùng @lem:dep-det để chứng minh rằng định thức Wronski $w = y_1 y_2' - y_1' y_2$ thỏa $w(t) = w(t_0) \exp\big(-\int_{t_0}^t p\big)$. Suy ra rằng $w$ hoặc không bao giờ bằng $0$ hoặc luôn bằng $0$.
:::

::: exercise exr:dep-variable-steps {level=3}
Cho một phương pháp cấp $p$ với các hằng số $C$ và $\Lambda$ của @thm:dep-global-error được dùng với các bước thay đổi $h_k = t_{k+1} - t_k \le h$, và với một điểm xuất phát chính xác. Chứng minh rằng $\lVert \mathbf{y}_k - \mathbf{x}(t_k) \rVert \le (C h^p / \Lambda)\big(e^{\Lambda(t_k - t_0)} - 1\big)$.
:::

::: exercise exr:dep-gronwall-paper {level=4 source=gronwall1919}
Ghi chú của Grönwall [@gronwall1919] dùng bổ đề sau. Nếu $z$ liên tục trên $[x_0, x_0 + h]$ và $0 \le z(x) \le \int_{x_0}^x \big( M z(s) + A \big) \, ds$ với các hằng số $M, A \ge 0$ thì $0 \le z(x) \le A h e^{Mh}$. Hãy suy ra bổ đề từ @cor:dep-gronwall-affine, và chứng minh rằng hệ quả cho một chặn tốt hơn. Sau đó giải thích một bổ đề như vậy chặn thương sai phân $\big(\mathbf{x}(t; \mu + \Delta\mu) - \mathbf{x}(t; \mu)\big)/\Delta\mu$ mà ghi chú nghiên cứu như thế nào.
:::

::: exercise exr:dep-order-three {level=4 source=hairer1993}
Một phương pháp với ba hệ số góc có $c = (0, \tfrac13, \tfrac23)$, $a_{21} = \tfrac13$, $a_{31} = 0$, $a_{32} = \tfrac23$ và $b = (\tfrac14, 0, \tfrac34)$. Dùng các điều kiện của @prop:dep-rk4-order và [@hairer1993, Section II.2], chứng minh rằng nó có cấp $3$ chứ không có cấp $4$. Sau đó áp dụng nó cho $y' = \lambda y$ và so sánh $R(z)$ với đa thức Taylor của $e^z$.
:::
