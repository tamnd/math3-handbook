---
title: Bài tập
source: content/N7-functional-analysis/02-hilbert-spaces/exercises.md
source_hash: "95eb9376"
translator: agent
reviewed_by: ""
---

::: exercise exr:hilb-dist-x2 {level=1}
Trong $L^2[0, 1]$:

1. Tìm hình chiếu của $x^2$ lên các hàm hằng, và khoảng cách từ $x^2$ đến các hàm hằng.
2. Tìm hình chiếu của $x^2$ lên các đường thẳng $a + b x$ bằng hệ phương trình chuẩn của @sec:hilb-projection, và khoảng cách từ $x^2$ đến các đường thẳng đó.
:::

::: exercise exr:hilb-exp-line {level=1}
Trong $L^2[0, 1]$, tìm hình chiếu $p$ của $e^x$ lên các đường thẳng $a + b x$, và $\lVert e^x - p \rVert$. So sánh với sai số $\lVert e^x - (1 + x) \rVert$ của đa thức Taylor tại $0$.
:::

::: exercise exr:hilb-riesz-x {level=1}
1. Trên $L^2[0, 1]$, đặt $\ell(f) = \int_0^1 f(x) \, x \, dx$. Tìm vectơ $g$ của $\ell$ theo nghĩa của @thm:hilb-riesz-frechet, và $\lVert \ell \rVert$.
2. Trên $H_0^1$, đặt $\ell(v) = \int_0^1 x v(x) \, dx$. Tìm vectơ $u$ của $\ell$, và $\lVert \ell \rVert$. Kiểm tra rằng $u = K f$ với $f(t) = t$, với nhân của @sec:hilb-riesz.
:::

::: exercise exr:hilb-legendre-p3 {level=1}
Chạy thêm một bước của @alg:hilb-gram-schmidt từ $v_0 = 1$, $v_1 = x$ và $v_2 = x^2 - \frac13$, và tìm $v_3$ và $\lVert v_3 \rVert^2$. Sau đó tìm $P_3 = v_3 / v_3(1)$.
:::

::: exercise exr:hilb-dense-perp {level=2}
1. Chứng minh rằng các đa thức $p$ với $p(0) = 0$ trù mật trong $L^2[0, 1]$. Dùng @prop:hilb-perp-perp và @prop:hilb-legendre, chuyển sang $[0, 1]$.
2. Chứng minh rằng chúng không trù mật trong $C[0, 1]$ với chuẩn sup.
:::

::: exercise exr:hilb-basel-four {level=2}
Tìm các hệ số Fourier của $x^2$ trên $[-\pi, \pi]$ với tích trong của @thm:hilb-trig-complete. Dùng đẳng thức Parseval để chứng minh rằng $\sum_{n \ge 1} 1/n^4 = \pi^4/90$.
:::

::: exercise exr:hilb-even-odd {level=2}
Trong $L^2[-1, 1]$, cho $E$ là tập các hàm chẵn và $O$ là tập các hàm lẻ.

1. Chứng minh rằng $E$ đóng và $E^\perp = O$.
2. Chứng minh rằng $P_E f(x) = \frac12 \big( f(x) + f(-x) \big)$.
3. Tìm khoảng cách từ $e^x$ đến $E$.
:::

::: exercise exr:hilb-weak-minus {level=2}
Nghiệm yếu $u \in H_0^1$ của $-u'' = f$, $u(0) = u(1) = 0$, là hàm $u$ sao cho $\langle u, v \rangle = \int_0^1 f v$ với mọi $v \in H_0^1$.

1. Cho $f = 1$. Tìm nghiệm yếu $u$ và $u(\frac12)$.
2. Cho $f = \mathbf{1}_{[0, 1/2]}$. Tìm nghiệm yếu $u$ và $u(\frac12)$. Hàm $u$ có đạo hàm cấp hai tại $\frac12$ không?
:::

::: exercise exr:hilb-projection-char {level=2}
1. Cho $Q$ là một ánh xạ tuyến tính bị chặn trên một không gian Hilbert $H$ với $Q^2 = Q$ và $\langle Q x, y \rangle = \langle x, Q y \rangle$ với mọi $x, y$. Chứng minh rằng ảnh $M$ của $Q$ đóng và $Q = P_M$.
2. Trên $\mathbb{R}^2$, đặt $Q(a, b) = (a + b, 0)$. Chứng minh rằng $Q^2 = Q$, tìm chuẩn của $Q$, và chứng minh rằng $Q$ không phải là một phép chiếu trực giao.
:::

::: exercise exr:hilb-perp-perp {level=2}
Chứng minh @prop:hilb-perp-perp. Áp dụng @thm:hilb-decomposition cho bao đóng $N$ của $M$, và trước hết chứng minh rằng $N^\perp = M^\perp$.
:::

::: exercise exr:hilb-galerkin-two {level=2}
Giải $-u'' + u = 1$, $u(0) = u(1) = 0$ bằng @alg:hilb-galerkin với $n = 2$ bằng tay. So sánh các giá trị tại nút với $u(\frac13) \approx 0.100836$.
:::

::: exercise exr:hilb-cosine {level=3}
1. Chứng minh rằng $1$ và các hàm $\sqrt2 \cos n \pi x$, $n \ge 1$, tạo thành một hệ trực chuẩn đầy đủ của $L^2[0, 1]$. Thác triển $f$ thành một hàm chẵn trên $[-1, 1]$, và dùng @thm:hilb-trig-complete.
2. Chứng minh theo cùng cách rằng các hàm $\sqrt2 \sin n \pi x$, $n \ge 1$, tạo thành một hệ trực chuẩn đầy đủ của $L^2[0, 1]$.
:::

::: exercise exr:hilb-separable-converse {level=3}
1. Chứng minh rằng mọi họ trực chuẩn trong một không gian Hilbert khả li là đếm được.
2. Chứng minh rằng các hàm $s_n(x) = \sqrt2 \sin(n \pi x) / (n \pi)$, $n \ge 1$, tạo thành một hệ trực chuẩn đầy đủ của $H_0^1$. Dùng @exr:hilb-cosine.
:::

::: exercise exr:hilb-lax-milgram-second {level=3}
1. Dùng @exr:hilb-separable-converse để chứng minh rằng $\int_0^1 u^2 \le \pi^{-2} \lVert u \rVert^2$ với $u \in H_0^1$, với dấu bằng khi $u = \sin \pi x$.
2. Cho $c < \pi^2$. Chứng minh rằng $a_c(u, v) = \int_0^1 (u' v' - c u v)$ là một dạng song tuyến tính cưỡng bức trên $H_0^1$, và rằng $-u'' - c u = f$, $u(0) = u(1) = 0$ có đúng một nghiệm yếu với mỗi $f \in L^2[0, 1]$.
:::

::: exercise exr:hilb-lax-milgram-proof {level=3}
Chứng minh đầy đủ @thm:hilb-lax-milgram. Chứng minh rằng $A$ tuyến tính với $\lVert A u \rVert \le C \lVert u \rVert$, và khai triển $\lVert z - \rho A z \rVert^2$.
:::

::: exercise exr:hilb-separable {level=3}
Chứng minh @thm:hilb-separable.
:::

::: exercise exr:hilb-trig-complete {level=3}
Chứng minh đầy đủ @thm:hilb-trig-complete, theo hướng của phác thảo trong bài.
:::

::: exercise exr:hilb-haar-complete {level=3}
Chứng minh @prop:hilb-haar-complete. Trước hết chứng minh rằng $P_{V_n} f$ lấy các giá trị trung bình của $f$, rồi chứng minh rằng hợp của các $V_n$ trù mật.
:::

::: exercise exr:hilb-haar-step {level=3}
Cho $0 < a < 1$ và $f = \mathbf{1}_{[0, a)}$ trong $L^2[0, 1]$.

1. Chứng minh rằng $\lVert f - P_{V_n} f \rVert^2 \le 2^{-n}/4$, với $P_{V_n}$ như trong @prop:hilb-haar-complete.
2. Chứng minh rằng chỉ có hữu hạn hệ số Haar của $f$ khác không khi và chỉ khi $a$ là một số hữu tỉ nhị phân $m/2^n$. Tìm các hệ số với $a = \frac13$ ở mức $j$.
:::

::: exercise exr:hilb-hilbert-forms {level=4 source=hilbert1906}
Hilbert [@hilbert1906] đã nghiên cứu các dạng song tuyến tính với vô hạn biến. Cho $(b_{jk})_{j, k \ge 1}$ là các số thực và $M \ge 0$ sao cho
$$ \Big| \sum_{j, k \le n} b_{jk} x_j y_k \Big| \le M \lVert x \rVert \lVert y \rVert \qquad \text{với mọi } n \text{ và mọi } x, y \in \ell^2 . $$

1. Chứng minh rằng mỗi hàng $(b_{jk})_{k \ge 1}$ nằm trong $\ell^2$, với chuẩn không vượt quá $M$.
2. Chứng minh rằng $B(x, y) = \lim_n \sum_{j, k \le n} b_{jk} x_j y_k$ tồn tại với mọi $x, y \in \ell^2$, và $|B(x, y)| \le M \lVert x \rVert \lVert y \rVert$.
3. Chứng minh rằng có đúng một ánh xạ tuyến tính bị chặn $A$ trên $\ell^2$ sao cho $B(x, y) = \langle A x, y \rangle$, và $(A x)_k = \sum_j b_{jk} x_j$.
:::

::: exercise exr:hilb-gram-determinants {level=4 source=schmidt1908}
Gram [@gram1883] đã viết phương pháp bình phương tối thiểu cho các hàm bằng định thức. Schmidt [@schmidt1908] dùng cùng các khoảng cách đó cho hình học của $\ell^2$, nơi bao tuyến tính của vô hạn vectơ không nhất thiết đóng. Cho $\Gamma(u_1, \dots, u_n)$ là định thức của ma trận Gram của $u_1, \dots, u_n$ trong một không gian tích trong.

1. Chứng minh rằng $\operatorname{dist}(x, \operatorname{span}\{u_1, \dots, u_n\})^2 = \Gamma(u_1, \dots, u_n, x) / \Gamma(u_1, \dots, u_n)$ với $u_1, \dots, u_n$ độc lập tuyến tính.
2. Suy ra rằng các vectơ $v_n$ của quá trình Gram-Schmidt không chia có $\lVert v_n \rVert^2 = \Gamma(u_1, \dots, u_n) / \Gamma(u_1, \dots, u_{n-1})$.
3. Kiểm tra phần 2 cho $1, x, x^2$ trong $L^2[-1, 1]$.
4. Cho $u_1, u_2, \dots$ độc lập tuyến tính trong một không gian Hilbert $H$, và cho $M$ là bao đóng của bao tuyến tính của chúng. Với $x \in H$, cho $p_n$ là hình chiếu của $x$ lên $\operatorname{span}\{u_1, \dots, u_n\}$, và $d_n = \lVert x - p_n \rVert$. Chứng minh rằng $\lVert p_m - p_n \rVert^2 = d_n^2 - d_m^2$ với $m > n$. Suy ra $p_n \to P_M x$, và $d_n^2 = \Gamma(u_1, \dots, u_n, x) / \Gamma(u_1, \dots, u_n)$ giảm về $\operatorname{dist}(x, M)^2$.
:::

::: exercise exr:hilb-legendre-errors {level=2 compute=true}
Dùng gói của @alg:hilb-best và @alg:hilb-gram-schmidt, hoặc mã chính xác của riêng bạn.

1. Chạy Gram-Schmidt trên $1, x, \dots, x^{10}$ trong $L^2[-1, 1]$ với phân số chính xác, và tìm các đa thức Legendre $P_n = v_n / v_n(1)$ với $n \le 10$. Kiểm tra rằng $256 P_{10}$ có hệ số nguyên, và $P_{10}$ trực giao với $x^8$.
2. Tìm các hệ số $a_n$ của $|x|$ theo $P_n$ và các sai số $\lVert |x| - p_n \rVert^2$ với $n = 0, 2, \dots, 20$, dưới dạng phân số chính xác. Đối chiếu sai số với $n = 10$ với phép thử của @alg:hilb-best. Các sai số giảm nhanh đến mức nào?
:::

::: exercise exr:hilb-lean {level=1 lean=true}
Trong Lean với Mathlib, cho `E` là một không gian tích trong thực. Chứng minh đẳng thức hình bình hành `‖x + y‖ ^ 2 + ‖x - y‖ ^ 2 = 2 * (‖x‖ ^ 2 + ‖y‖ ^ 2)` với `x y : E`.
:::

::: lean exr:hilb-lean
:::
