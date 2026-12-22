---
title: "Nhân Poisson thay cho các phép cắt"
source: content/N13-harmonic-analysis/05-littlewood-paley/06-hlp-g-function.md
source_hash: "3a9205c9"
translator: agent
reviewed_by: ""
---

Các mảnh phụ thuộc vào cách chọn $\Phi$. Mở rộng Poisson $u(x, t) = P_t * f(x)$ không phụ thuộc vào cách chọn nào. Nó giữ các tần số của $f$ tới khoảng $\frac1t$, và $t \, \partial_t u$ cho thấy điều gì thay đổi ở tỉ lệ $t$. Vậy $t \, \partial_t u$ có thể đóng vai trò của một mảnh, với một tỉ lệ liên tục $t$ thay cho $2^{-j}$.

::: definition def:hlp-g-function (Hàm $g(f)$ và tích phân diện tích) {lean="none: Mathlib has no Poisson extension to the half-space"}
Cho $f \in L^p(\mathbb{R}^n)$, $1 \le p < \infty$, và cho $u$ là mở rộng Poisson của nó. Với $x \in \mathbb{R}^n$ đặt
$$ g(f)(x) = \Big( \int_0^\infty |\partial_t u(x, t)|^2 \, t \, dt \Big)^{1/2} , \qquad Af(x) = \Big( \int_0^\infty \! \int_{|y - x| < t} |\partial_t u(y, t)|^2 \, t^{1-n} \, dy \, dt \Big)^{1/2} . $$ {#eq:hlp-g-function}
:::

Đạo hàm $\partial_t u$ liên tục, nên theo định lý Tonelli cả hai là các hàm Borel với giá trị trong $[0, \infty]$. Hàm $g(f)(x)$ đọc $\partial_t u$ trên đường thẳng đứng phía trên $x$. Tích phân diện tích $Af(x)$ đọc nó trong hình nón phía trên $x$ mà ở đó ta đã lấy các giới hạn không tiếp tuyến. @fig:hlp-g-function cho thấy $t^{1/2} |\partial_t u|$.

::: figure fig:hlp-g-function {fig=n13-hlp-g-function width=0.95}
Trái: mở rộng Poisson $u(x, t)$ của $f = 1_{[-1, 1]}$. Phải: hàm $t^{1/2} |\partial_t u(x, t)|$, sẫm hơn ở nơi nó lớn hơn. Nó lớn ở gần hai bước nhảy của $f$, và nó bằng không trên các đường cong nhạt màu $x^2 = 1 + t^2$.
:::

Với $p = 2$ ta có thể tính chuẩn. Biến đổi của $\partial_t u(\cdot, t)$ là $-2\pi |\xi| e^{-2\pi t |\xi|} \hat f(\xi)$. Định lý Plancherel và định lý Tonelli cho
$$ \lVert g(f) \rVert_2^2 = \int |\hat f(\xi)|^2 \int_0^\infty 4 \pi^2 |\xi|^2 e^{-4\pi t |\xi|} \, t \, dt \, d\xi = \frac14 \lVert f \rVert_2^2 . $$ {#eq:hlp-g-l2}
Trong $\int (Af)^2 \, dx$ ta lấy tích phân theo $x$ trước. Tập $|x - y| < t$ có độ đo $\omega_n t^n$, nên $\lVert Af \rVert_2^2 = \omega_n \lVert g(f) \rVert_2^2$.

::: theorem thm:hlp-g-function (Các chuẩn từ mở rộng Poisson) {lean="none: new; Mathlib has no Poisson extension to the half-space"}
1. Với $f \in L^2(\mathbb{R}^n)$, $\lVert g(f) \rVert_2 = \frac12 \lVert f \rVert_2$ và $\lVert Af \rVert_2 = \frac12 \sqrt{\omega_n} \, \lVert f \rVert_2$.
2. Với $1 < p < \infty$ có $c, C > 0$ chỉ phụ thuộc vào $n$ và $p$ với
$$ c \lVert f \rVert_p \le \lVert g(f) \rVert_p \le C \lVert f \rVert_p , \qquad c \lVert f \rVert_p \le \lVert Af \rVert_p \le C \lVert f \rVert_p \qquad (f \in L^p(\mathbb{R}^n)) . $$ {#eq:hlp-g-norms}
:::

Danh sách các mảnh bây giờ là một hàm của $t$, hoặc của $t$ và một điểm trong hình nón. Ta thay các tích phân bởi các tổng hữu hạn, dùng @lem:hlp-vector, rồi chuyển qua giới hạn.

::: proof
Phần 1 đã được chứng minh ở trên.

*Các nhân.* Đặt $k = \partial_t P_t |_{t=1}$. Vì $P_t(x) = t^{-n} P_1(\frac xt)$, ta có $t \, \partial_t P_t = k_t$. Theo @eq:hmx-poisson $|k(x)| \le c (1 + |x|)^{-n-1}$ và $|\nabla k(x)| \le c (1 + |x|)^{-n-2}$. Với $|z| \le 1$ đặt $k^z(x) = k(x + z)$. Thừa số $1 + |x|$ không quá $2(1 + |x + z|)$, nên $k^z$ thỏa mãn cùng các cận với một $c$ lớn hơn. Ta được $t \, \partial_t u(x + tz, t) = f * k^z_t(x)$. Với $y = x + tz$ trong hình nón
$$ g(f)(x)^2 = \int_0^\infty |f * k^0_t(x)|^2 \, \frac{dt}{t} , \qquad Af(x)^2 = \int_0^\infty \! \int_{|z| < 1} |f * k^z_t(x)|^2 \, dz \, \frac{dt}{t} . $$ {#eq:hlp-g-kernel}

*Cận trên cho $Af$.* Cho $0 < a < b$. Lấy $N$ với $h = \frac1N \log \frac ba \le 1$, và đặt $t_i = a e^{ih}$ với $1 \le i \le N$. Chia $\mathbb{R}^n$ thành các hình lập phương có cạnh $\frac1N$, và gọi $z_1, \dots, z_L$ là tâm của những hình nằm trong hình cầu đơn vị. Khi đó $L N^{-n} \le \omega_n$. Ta áp dụng @lem:hlp-vector cho các nhân
$$ K_{i,l} = (h N^{-n})^{1/2} \, k^{z_l}_{t_i} \qquad (1 \le i \le N, \ 1 \le l \le L) . $$
Đặt $m(s) = 2\pi s e^{-2\pi s}$, khi đó $|\hat{k^z_t}(\xi)| = m(t|\xi|)$. Với $t_{i-1} \le t \le t_i$ ta có $t \le t_i \le et$. Vậy $m(t_i |\xi|) \le 2 \pi e \, t|\xi| \, e^{-2\pi t|\xi|}$ và $t_i (t_i + |x|)^{-n-2} \le e \, t (t + |x|)^{-n-2}$. Vì $h = \int_{t_{i-1}}^{t_i} \frac{dt}{t}$, các tổng theo $i$ trở thành các tích phân:
$$ \sum_{i,l} |\hat K_{i,l}(\xi)|^2 \le \omega_n \int_0^\infty 4\pi^2 e^2 \, t^2 |\xi|^2 e^{-4\pi t|\xi|} \, \frac{dt}{t} = \frac{e^2 \omega_n}{4} , $$ {#eq:hlp-g-symbols}
$$ \sum_{i,l} |\nabla K_{i,l}(x)|^2 \le \omega_n \int_0^\infty \frac{c^2 e^2 \, t^2}{(t + |x|)^{2n+4}} \, \frac{dt}{t} = C |x|^{-2n-2} . $$ {#eq:hlp-g-gradients}
Vậy các giả thiết của bổ đề đúng với một hằng số chỉ phụ thuộc vào $n$, và không phụ thuộc vào $a$, $b$ và $N$.

Cố định $x$. Theo bất đẳng thức Hölder và sự hội tụ bị trội, $f * k^z_t(x)$ liên tục theo $(t, z)$ với $a \le t \le b$ và $|z| \le 1$. Vậy khi $N \to \infty$ các tổng $\sum_{i,l} |f * K_{i,l}(x)|^2$ hội tụ tới phần $a < t < b$ của tích phân cho $Af(x)^2$. Bổ đề Fatou cho cận của phần này. Khi $a \to 0$ và $b \to \infty$ các phần này tăng tới $Af(x)^2$, và sự hội tụ đơn điệu cho $\lVert Af \rVert_p \le C \lVert f \rVert_p$. Với $g(f)$ ta chỉ dùng $z = 0$, không có tổng theo $l$.

*Cận dưới.* Cho $f \in L^2 \cap L^p$, cho $h$ là một hàm đơn giản bằng $0$ ở ngoài một tập có độ đo hữu hạn, và cho $v$ là mở rộng Poisson của nó. Theo @eq:hlp-g-l2 và đẳng thức phân cực
$$ \int f \, \overline h \, dx = 4 \int \! \int_0^\infty \partial_t u \, \overline{\partial_t v} \, t \, dt \, dx \le 4 \int g(f) \, g(h) \, dx \le 4 C \lVert g(f) \rVert_p \lVert h \rVert_{p'} , $$ {#eq:hlp-g-duality}
ở đó dấu $\le$ thứ nhất là cho giá trị tuyệt đối của vế trái, và dấu cuối cùng là cận trên với $p'$. Vậy $\lVert f \rVert_p \le 4C \lVert g(f) \rVert_p$ theo @lem:hip-converse. Với mọi $f \in L^p$ khẳng định suy ra từ tính trù mật, như trong chứng minh của @thm:hlp-sharp, vì $g(f_1 + f_2) \le g(f_1) + g(f_2)$. Chứng minh cho $Af$ cũng như vậy với $\frac{4}{\omega_n}$ thay cho $4$.
:::

Tại mỗi điểm $g(f)(x) \le C_n Af(x)$, theo tính chất giá trị trung bình của hàm điều hòa $\partial_t u$. Nhiều cuốn sách lấy gradient đầy đủ của $u$ thay cho $\partial_t u$; xem [@stein1970, Chapter IV].

::: check chk:hlp-g-function
1. Tính $\int_0^\infty 4\pi^2 s^2 e^{-4\pi s t} \, t \, dt$ với $s > 0$.
2. Tìm $g(f_\lambda)$ với $f_\lambda(x) = f(\lambda x)$, $\lambda > 0$.
3. Công thức của $g(f)$ cũng có nghĩa với $f$ bị chặn. Tìm $g(\operatorname{sgn})(x)$ với $n = 1$ và mọi $x$.
:::
