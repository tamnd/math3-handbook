---
title: "Liên kết: phương trình Hamilton-Jacobi"
source: content/P6-stochastic-calculus/10-stochastic-control/09-hjb-link-hamilton-jacobi.md
source_hash: "ca14682f"
translator: agent
reviewed_by: ""
---

Mục này nối chương này với phương trình Hamilton-Jacobi của N9 Chương 9. Không phần nào trong quyển này phụ thuộc vào nó.

## Công thức Hopf-Lax là một hàm giá trị {#sec:hjb-link-hopf-lax link=N9}

N9 Chương 9 giải $u_t + H(\nabla u) = 0$ với $u(x, 0) = g(x)$, cho một hàm $H$ lồi, siêu tuyến tính và có biến đổi Legendre $L$, bằng công thức Hopf-Lax $u(x, t) = \min_y \{ t L((x - y)/t) + g(y) \}$ (@thm:phj-hopf-lax). Công thức này là giá trị của một bài toán điều khiển không có nhiễu. Ta chứng minh điều đó với $H(p) = L(p) = \frac12 \lvert p \rvert^2$, khi mọi bước đều tường minh.

Lấy $\sigma = 0$, $b(x, u) = u$ với $U = \mathbb{R}^n$, chi phí tức thời $f(x, u) = \frac12 \lvert u \rvert^2$ và một chi phí cuối $g$ Lipschitz. Bây giờ một điều khiển là một hàm tất định $u$ thỏa mãn $\int_s^T \lvert u_r \rvert^2 \, dr < \infty$, và trạng thái là $X_r = x + \int_s^r u$. Cận dưới đúng trong @eq:hjb-hjb là $\inf_u (u \cdot p + \frac12 \lvert u \rvert^2) = -\frac12 \lvert p \rvert^2$, tại $u = -p$. Vậy phương trình là $\partial_s v - \frac12 \lvert \nabla v \rvert^2 = 0$, và $u(x, t) = v(T - t, x)$ là nghiệm của phương trình của N9 theo thời gian còn lại $t = T - s$.

Hàm giá trị chính là công thức Hopf-Lax. Với $t = T - s$ và $y = X_T$, bất đẳng thức Cauchy-Schwarz cho $\lvert y - x \rvert^2 = \lvert \int_s^T u \rvert^2 \le t \int_s^T \lvert u \rvert^2$, nên chi phí ít nhất bằng $\lvert x - y \rvert^2/(2t) + g(y)$. Điều khiển hằng số $u = (y - x)/t$ đạt cận này. Lấy cận dưới đúng theo $y$, ta được
$$ v(s, x) = \min_{y \in \mathbb{R}^n} \Big\{ \frac{\lvert x - y \rvert^2}{2 t} + g(y) \Big\} , $$
tức là giá trị nhỏ nhất của $t L((x - y)/t) + g(y)$ theo $y$. Các quỹ đạo tối ưu là các đường đặc trưng thẳng của N9.

## Giới hạn độ nhớt triệt tiêu {#sec:hjb-link-vanishing link=N9}

Bây giờ cộng nhiễu $\sqrt{\varepsilon} \, dB$ vào trạng thái. Phương trình trở thành $\partial_s v + \frac{\varepsilon}{2} \Delta v - \frac12 \lvert \nabla v \rvert^2 = 0$, có một số hạng cấp hai. Phép thế của Hopf [@hopf1950] và Cole [@cole1951], $v = -\varepsilon \log \psi$, làm mất bình phương của gradient: $\psi$ là nghiệm của phương trình truyền nhiệt ngược $\partial_s \psi + \frac{\varepsilon}{2} \Delta \psi = 0$ với $\psi(T, \cdot) = e^{-g/\varepsilon}$ (@exr:hjb-cole-hopf). Vậy
$$ v_\varepsilon(s, x) = -\varepsilon \log \mathbb{E} \exp\Big( -\frac{g(x + \sqrt{\varepsilon} \, B_t)}{\varepsilon} \Big) , \qquad t = T - s . $$ {#eq:hjb-cole-hopf}
Trung bình này là tích phân của $\exp(-(g(y) + \lvert y - x \rvert^2/(2t))/\varepsilon)$ theo $dy/(2 \pi \varepsilon t)^{n/2}$. Khi $\varepsilon \to 0$, phần chính của tích phân đến từ các điểm mà $g(y) + \lvert y - x \rvert^2/(2t)$ nhỏ nhất, và $v_\varepsilon$ dần tới công thức Hopf-Lax.

::: example ex:hjb-vanishing (Dữ kiện $\lvert y \rvert$)
Cho $n = 1$, $g(y) = \lvert y \rvert$ và $t = 1$. Tách trung bình tại $x + \sqrt{\varepsilon} B_1 = 0$ và đưa về bình phương đủ trong mỗi nửa, ta được
$$ v_\varepsilon(x) = -\frac12 - \varepsilon \log \Big[ e^{-x/\varepsilon} \, \Phi\Big( \frac{x - 1}{\sqrt{\varepsilon}} \Big) + e^{x/\varepsilon} \, \Phi\Big( -\frac{x + 1}{\sqrt{\varepsilon}} \Big) \Big] , $$
trong đó $\Phi$ là hàm phân phối chuẩn tắc. Công thức Hopf-Lax cho $x^2/2$ với $\lvert x \rvert \le 1$ và $\lvert x \rvert - \frac12$ với $\lvert x \rvert > 1$. Tại $x = 0$, $v_\varepsilon(0) = -\frac12 - \varepsilon \log (2 \Phi(-1/\sqrt{\varepsilon}))$ bằng $0.6479$, $0.1460$ và $0.0254$ với $\varepsilon = 1$, $0.1$ và $0.01$ (@fig:hjb-vanishing).
:::

::: figure fig:hjb-vanishing {fig=p6-hjb-vanishing width=0.75}
Hàm giá trị $v_\varepsilon$ của @ex:hjb-vanishing trên $[-2, 2]$ với $\varepsilon = 1$ (nét chấm), $0.1$ (nét đứt) và $0.01$ (nét gạch chấm), nằm trên nghiệm Hopf-Lax $\min_y \{ (x - y)^2/2 + \lvert y \rvert \}$ (nét liền). Khi $\varepsilon$ giảm, các đường cong hạ xuống nghiệm Hopf-Lax.
:::

Giới hạn của $v_\varepsilon$ là một nghiệm nhớt, theo kết quả của Crandall và Lions được dẫn trong @sec:hjb-viscosity. Định lý về tính duy nhất của N9 (@thm:phj-unique) chứng minh bằng một cách khác rằng công thức Hopf-Lax là nghiệm đúng. Vậy hai chương chọn ra cùng một nghiệm, một chương bằng tính nửa lõm và một chương bằng cách cho các hàm thử tiếp xúc.
