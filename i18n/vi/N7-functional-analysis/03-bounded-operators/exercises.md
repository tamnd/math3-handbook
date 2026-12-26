---
title: Bài tập
source: content/N7-functional-analysis/03-bounded-operators/exercises.md
source_hash: "9dcdb0b9"
translator: agent
reviewed_by: ""
---

::: exercise exr:bop-mult-square {level=1}
Cho $g(x) = x^2$. Tìm $\lVert M_g \rVert$ trên $L^2[0, 1]$, và chứng minh rằng không có $f \ne 0$ nào đạt được nó. Tìm $\lVert M_g f \rVert / \lVert f \rVert$ với $f = 1$ và với $f = \sqrt{n} \, \mathbb{1}_{[1 - 1/n, 1]}$.
:::

::: exercise exr:bop-volterra-small {level=1}
Tính $V^2 1$, $V^3 1$ và $V^2 x$. Tìm $\lVert V^3 1 \rVert$ trong $L^2[0, 1]$, và so sánh nó với cận $\lVert V^3 \rVert \le 1/3!$ của @prop:bop-volterra-powers.
:::

::: exercise exr:bop-functional-norm {level=1}
Tìm độ đo và chuẩn của phiếm hàm $u \mapsto u(0) + u(1) - 2 \int_0^1 u(x) \, dx$ trên $C[0, 1]$. Chuẩn có đạt được không? Tìm một $u$ với $\lVert u \rVert_\infty = 1$ cho giá trị lớn hơn $3.9$.
:::

::: exercise exr:bop-matrix-norm {level=1}
Cho $A$ có các hàng $(1, 2)$ và $(0, 1)$. Tìm $\lVert A \rVert$ trên $\mathbb{R}^2$ với chuẩn Euclid. Sau đó tìm chuẩn của $A$ với chuẩn max và với chuẩn $\lVert \cdot \rVert_1$ trên $\mathbb{R}^2$, nhờ các tổng hàng và các tổng cột.
:::

::: exercise exr:bop-dual-c {level=2}
Cho $c$ là không gian các dãy hội tụ với chuẩn sup, và cho $\lim x$ là giới hạn của $x \in c$.

1. Với $a = (a_0, a_1, a_2, \ldots) \in \ell^1$, đặt $f_a(x) = a_0 \lim x + \sum_{k \ge 1} a_k x_k$. Chứng minh rằng $\lVert f_a \rVert = \sum_{k \ge 0} |a_k|$.
2. Chứng minh rằng mỗi $f \in c^*$ là $f_a$ với đúng một $a$. Viết $x = (\lim x) \mathbf{1} + y$ với $y \in c_0$, trong đó $\mathbf{1} = (1, 1, \ldots)$.
3. Vậy $c^* \cong \ell^1 \cong c_0^*$, trong khi $c$ và $c_0$ không đẳng cự (@prop:bsp-c-c0). Điều này nói gì về việc khôi phục một không gian từ đối ngẫu của nó?
:::

::: exercise exr:bop-resolvent-lambda {level=2}
Chứng minh bằng quy nạp rằng $\sum_{n = 1}^N \lambda^n V^n$ có nhân $\sum_{n = 1}^N \lambda^n (x - y)^{n-1}/(n - 1)!$ trên $y < x$. Sau đó giải $f - 2 V f = x$ bằng @thm:bop-volterra-inverse, và kiểm tra đáp số bằng phương trình vi phân cho $F = V f$.
:::

::: exercise exr:bop-schur-hilbert-kernel {level=2}
Trên $L^2(0, \infty)$, đặt $(T f)(x) = \int_0^\infty f(y)/(x + y) \, dy$. Dùng phép thử Schur với $p(x) = q(x) = x^{-1/2}$ để chứng minh rằng $\lVert T \rVert \le \pi$. Dùng tích phân $\int_0^\infty y^{-1/2}/(y + c) \, dy = \pi/\sqrt{c}$ từ chứng minh của @thm:bop-hilbert-inequality.
:::

::: exercise exr:bop-mult-range {level=2}
Cho $g \in L^\infty[0, 1]$.

1. Chứng minh rằng $M_g$ khả nghịch đúng khi có một $c > 0$ với $|g| \ge c$ hầu khắp nơi, và khi đó $M_g^{-1} = M_{1/g}$.
2. Chứng minh rằng $M_g$ là đơn ánh đúng khi $g \ne 0$ hầu khắp nơi, và khi đó ảnh của nó trù mật.
3. Với $g(x) = x - \frac12$, mô tả ảnh của $M_g$, và chứng minh rằng nó không đóng.
:::

::: exercise exr:bop-weighted-shift {level=2}
Cho $w = (w_1, w_2, \ldots)$ là một dãy bị chặn, và đặt $T x = (0, w_1 x_1, w_2 x_2, \ldots)$ trên $\ell^2$.

1. Chứng minh rằng $\lVert T \rVert = \sup_k |w_k|$, và $\lVert T^n \rVert = \sup_k |w_k w_{k+1} \cdots w_{k+n-1}|$.
2. Với $w_k = 1/k$, chứng minh rằng $\lVert T^n \rVert = 1/n!$, và $I - \lambda T$ khả nghịch với mọi $\lambda$ thực.
3. Tìm $(I - \lambda T)^{-1} e_1$ với $w_k = 1/k$.
:::

::: exercise exr:bop-unbounded-functional {level=2}
Cho $X$ là một không gian định chuẩn có số chiều vô hạn.

1. Chọn các vectơ độc lập tuyến tính $x_1, x_2, \ldots$ với $\lVert x_n \rVert = 1$. Bổ sung chúng thành một cơ sở Hamel của $X$ (@thm:fld-basis-exists). Định nghĩa một phiếm hàm tuyến tính $f$ với $f(x_n) = n$ và $f = 0$ trên các vectơ còn lại của cơ sở. Chứng minh rằng $f$ không bị chặn.
2. Chứng minh rằng hạt nhân của $f$ không đóng. Chứng minh rằng nó trù mật trong $X$.
:::

::: exercise exr:bop-k-norm {level=2}
Chứng minh rằng $K \sin(\pi x) = \sin(\pi x)/\pi^2$. Dùng phép thử Schur với $p = q = \sin(\pi x)$ để chứng minh rằng $\lVert K \rVert = 1/\pi^2$. So sánh với cận $1/\sqrt{90}$ của @prop:bop-kernel-bound.
:::

::: exercise exr:bop-hardy {level=3}
Trên $L^2(0, \infty)$, đặt $(P f)(x) = \frac1x \int_0^x f(y) \, dy$, trung bình của $f$ trên $[0, x]$.

1. Dùng phép thử Schur với $p(x) = q(x) = x^{-1/2}$ để chứng minh rằng $\lVert P \rVert \le 2$.
2. Với $0 < \varepsilon < \frac12$, đặt $f_\varepsilon(x) = x^{-1/2 - \varepsilon}$ với $x \ge 1$ và $f_\varepsilon(x) = 0$ với $x < 1$. Tìm $\lVert f_\varepsilon \rVert$ và một cận dưới cho $\lVert P f_\varepsilon \rVert$, và chứng minh rằng $\lVert P \rVert = 2$.
:::

::: exercise exr:bop-bounded-below-open {level=3}
Cho $X$ và $Y$ là các không gian Banach.

1. Cho $T \in B(X, Y)$ thỏa $\lVert T x \rVert \ge c \lVert x \rVert$, và cho $\lVert A - T \rVert < c$. Chứng minh rằng $A$ bị chặn dưới. Vậy các toán tử bị chặn dưới tạo thành một tập mở trong $B(X, Y)$.
2. Trên $\ell^2$, cho $|\lambda| < 1$. Chứng minh rằng $S - \lambda I$ bị chặn dưới, và ảnh của nó trực giao với $v = (1, \overline{\lambda}, \overline{\lambda}^2, \ldots)$. Vậy $S - \lambda I$ có ảnh đóng và không phải là toàn ánh.
3. Chứng minh rằng $S - \lambda I$ khả nghịch với $|\lambda| > 1$.
:::

::: exercise exr:bop-dual-c0-attain {level=3}
1. Với $a \in \ell^1$, chứng minh rằng $\varphi_a$ đạt chuẩn của nó trên hình cầu đơn vị của $c_0$ đúng khi chỉ có hữu hạn $a_k$ khác $0$.
2. Với $b \in \ell^\infty$, chứng minh rằng $\varphi_b$ đạt chuẩn của nó trên hình cầu đơn vị của $\ell^1$ đúng khi $|b_k| = \lVert b \rVert_\infty$ với một $k$ nào đó.
3. Chứng minh rằng mỗi $\varphi_b$ với $b \in \ell^q$ đạt chuẩn của nó trên hình cầu đơn vị của $\ell^p$ với $1 < p < \infty$.
:::

::: exercise exr:bop-riesz-1909 {level=4 source=riesz1909}
Bài báo ngắn năm 1909 của Riesz [@riesz1909] viết mỗi phiếm hàm tuyến tính bị chặn trên $C[a, b]$ dưới dạng một tích phân Stieltjes $\int_a^b u \, d\alpha$ với $\alpha$ có biến phân bị chặn. Bài tập này xét xem $\alpha$ được xác định đến mức nào.

1. Đặt $\alpha(\frac12) = 1$ và $\alpha(x) = 0$ với $x \ne \frac12$ trên $[0, 1]$. Chứng minh rằng $\int_0^1 u \, d\alpha = 0$ với mọi $u \in C[0, 1]$, nhưng $V_0^1(\alpha) = 2$.
2. Cho $w$ liên tục trên $[0, 1]$, và đặt $\alpha(x) = \int_0^x w$. Chứng minh rằng $\int_0^1 u \, d\alpha = \int_0^1 u w$, và chuẩn của phiếm hàm này là $V_0^1(\alpha) = \int_0^1 |w|$.
3. Chứng minh rằng một phiếm hàm bị chặn $\Lambda$ trên $C[0, 1]$ được xác định bởi các mômen $\Lambda(x^k)$, $k \ge 0$, của nó. Tìm các mômen của phiếm hàm trong @ex:bop-variation.
:::

::: exercise exr:bop-schur-1911 {level=4 source=schur1911}
Năm 1911, Schur chứng minh rằng hằng số $\pi$ trong bất đẳng thức Hilbert là tốt nhất [@schur1911]. Cho $\frac12 < s < 1$, đặt $\varepsilon = 2s - 1$, và $a_k = k^{-s}$.

1. Chứng minh rằng $\lVert a \rVert_2^2 \le 1 + 1/\varepsilon$.
2. Chứng minh rằng $\langle H a, a \rangle \ge \int_1^\infty \! \int_1^\infty x^{-s} y^{-s} (x + y)^{-1} \, dy \, dx$. So sánh mỗi số hạng với một tích phân trên một hình vuông đơn vị.
3. Đặt $y = x t$, và chứng minh rằng tích phân kép ít nhất là $I(s)/\varepsilon - 1/(s (1 - s))$, với $I(s) = \int_0^\infty t^{-s}/(1 + t) \, dt$.
4. Dùng $I(\frac12) = \pi$ và tính liên tục của $I$ để chứng minh rằng $\lVert H \rVert = \pi$.
:::

::: exercise exr:bop-compute {level=2 compute=true}
Với gói Go của @alg:bop-power, tính chuẩn của ma trận con góc cỡ $n$ nhân $n$ (ký hiệu $H_n$) của ma trận Hilbert với $n = 10, 100, 1000$ và $2000$. So sánh với $\pi$, và ước lượng hiệu $\pi - \lVert H_n \rVert$ giảm nhanh thế nào. Sau đó tính chuẩn của các ma trận của $V$ và của $K$ từ @alg:bop-discretize với $n = 10, 100, 1000$, và so sánh chúng với $2/\pi$ và $1/\pi^2$.
:::

::: exercise exr:bop-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `E` và `F` là các không gian định chuẩn thực và `T : E →L[ℝ] F`. Chứng minh `‖T x‖ ≤ ‖T‖ * ‖x‖`, cận định nghĩa của chuẩn toán tử. Sau đó chứng minh cùng cận đó `‖f x‖ ≤ ‖f‖ * ‖x‖` cho một phiếm hàm `f : StrongDual ℝ E` của @def:bop-dual.
:::

::: lean exr:bop-lean
:::
