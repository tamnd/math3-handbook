---
title: "Làm trơn"
source: content/C6-signal-processing/08-image-processing/02-imgp-gaussian.md
source_hash: "9a7374e5"
translator: agent
reviewed_by: ""
---

Một bộ lọc làm trơn nên có các trọng số nào? Ta đòi hỏi hai tính chất. Bộ lọc phải là một tích, để nó chạy nhanh. Và nó không được ưu tiên hướng nào.

::: theorem thm:imgp-gaussian (Tích và phép quay) {lean="none: the characterization of the Gaussian by product form and rotation invariance needs a functional equation for continuous functions on the plane, which has no short proof from Mathlib"}
Cho $h \colon \mathbb{R}^2 \to \mathbb{R}$ liên tục và khả tích. Giả sử $h(x, y) = p(x) \, q(y)$ với hai hàm $p, q \colon \mathbb{R} \to \mathbb{R}$, và $h$ không thay đổi qua các phép quay quanh $0$. Khi đó $h = 0$, hoặc có $c \ne 0$ và $a > 0$ sao cho
$$ h(x, y) = c \, e^{-a(x^2 + y^2)} . $$
:::

::: proof
Giả sử $h(0,0) = p(0) q(0) = 0$. Nếu $p(0) = 0$ thì $h(0, y) = 0$ với mọi $y$, và nếu $q(0) = 0$ thì $h(x, 0) = 0$ với mọi $x$. Trong cả hai trường hợp, $h$ bằng $0$ trên một đường thẳng qua $0$. Đường thẳng này cắt mọi đường tròn tâm $0$, và $h$ không đổi trên mỗi đường tròn. Vậy $h = 0$.

Bây giờ cho $c = h(0,0) \ne 0$ và $g = h/c$. Vì $p(x) q(y) \, p(0) q(0) = p(x) q(0) \, p(0) q(y)$, ta có $g(x, y) = g(x, 0) \, g(0, y)$. Đặt $\psi(t) = g(\sqrt t, 0)$ với $t \ge 0$. Hàm $g$ chỉ phụ thuộc vào khoảng cách đến $0$, nên $g(x, y) = \psi(x^2 + y^2)$. Đẳng thức về tích trở thành
$$ \psi(s + t) = \psi(s) \, \psi(t) \qquad (s, t \ge 0) , \qquad \psi(0) = 1 . $$ {#eq:imgp-functional}
Hàm $\psi$ liên tục. Nó không bằng $0$ ở đâu cả: nếu $\psi(t) = 0$ thì $\psi(\frac t2)^2 = 0$, nên $\psi(2^{-n} t) = 0$ với mọi $n$, trái với $\psi(0) = 1$ và tính liên tục. Vậy $\psi(t) = \psi(\frac t2)^2 > 0$.

Do đó $\ell = \log \psi$ liên tục và $\ell(s + t) = \ell(s) + \ell(t)$. Điều này cho $\ell(nt) = n \ell(t)$ với $n$ nguyên, rồi $\ell(r) = r \ell(1)$ với $r \ge 0$ hữu tỉ, và theo tính liên tục, với mọi số thực $r \ge 0$. Với $a = -\ell(1)$ ta được $h(x, y) = c \, e^{-a(x^2 + y^2)}$. Nếu $a \le 0$ thì $|h| \ge |c|$ ở mọi nơi, và $h$ không khả tích. Vậy $a > 0$.
:::

Định lý nói về các hàm trong mặt phẳng. Trên lưới, phép quay không có nghĩa chính xác, và ta lấy mẫu hàm Gauss. **Bộ lọc Gauss** có độ rộng $s$ có các trọng số $e^{-k^2/(2s^2)}$ với các số nguyên $|k| \le r$, trong đó $r$ là $3s$ được làm tròn lên thành số nguyên. Ta chia chúng cho tổng của chúng rồi lọc dọc theo các hàng và dọc theo các cột. Với $s = 1$ các trọng số là
$$ 0.0044, \quad 0.0540, \quad 0.2420, \quad 0.3991, \quad 0.2420, \quad 0.0540, \quad 0.0044 . $$

## Mọi độ rộng cùng một lúc

Trong mặt phẳng, cho $G_s(x) = \frac{1}{2\pi s^2} e^{-|x|^2/(2s^2)}$ với $s > 0$. Tích phân của nó là $1$, và biến đổi Fourier của nó là $e^{-2\pi^2 s^2 |\xi|^2}$ theo @thm:ftr-gaussian. Tích của hai biến đổi như vậy lại có dạng đó, với $s^2 = s_1^2 + s_2^2$. Vậy
$$ G_{s_1} * G_{s_2} = G_{\sqrt{s_1^2 + s_2^2}} $$ {#eq:imgp-semigroup}
theo @thm:ftr-convolution và @cor:ftr-injective, trước hết là hầu khắp nơi, rồi ở mọi nơi vì hai vế liên tục. Làm trơn lần lượt với độ rộng $3$ và $4$ chính là làm trơn với độ rộng $5$. Bình phương của các độ rộng cộng lại với nhau, nên $t = \frac12 s^2$ là một đồng hồ tự nhiên.

::: proposition prop:imgp-scale-space (Phép làm trơn giải phương trình truyền nhiệt) {lean="none: the heat equation for the Gaussian smoothing needs differentiation under the integral sign on the plane and the limit as t tends to 0, which Mathlib does not give as a short proof"}
Cho $f \colon \mathbb{R}^2 \to \mathbb{R}$ bị chặn và liên tục, và cho $u(x, t) = (G_s * f)(x)$ với $s = \sqrt{2t}$ và $t > 0$. Khi đó:

1. $\frac{\partial u}{\partial t} = \Delta u$ với $t > 0$, và $u(x, t) \to f(x)$ khi $t \to 0$ với mọi $x$;
2. cận trên nhỏ nhất của $u(\cdot, t)$ không vượt quá cận trên nhỏ nhất của $f$, và nó không tăng theo $t$.
:::

::: proof
Cho $H_t = G_{\sqrt{2t}} = \frac{1}{4\pi t} e^{-|x|^2/(4t)}$. Lấy đạo hàm, ta được
$$ \frac{\partial H_t}{\partial t} = \Big( \frac{|x|^2}{4t^2} - \frac1t \Big) H_t = \Delta H_t . $$ {#eq:imgp-heat}
Với $t$ trong một khoảng compact của $(0, \infty)$ và $x$ trong một tập bị chặn, các đạo hàm cấp một và cấp hai của $H_t(x - y)$ bị chặn bởi cùng một hàm khả tích theo $y$. Vì $f$ bị chặn, ta được phép lấy đạo hàm dưới dấu tích phân. Vậy $u$ thỏa mãn phương trình. Phép đổi biến $y = x - \sqrt t \, z$ cho
$$ u(x, t) = \int_{\mathbb{R}^2} f(x - \sqrt t \, z) \, H_1(z) \, dz , $$ {#eq:imgp-mean-value}
và tích phân này tiến đến $f(x)$ theo @thm:mct-dominated.

Trong phần 2, $u(x, t)$ là một trung bình của các giá trị của $f$ với các trọng số dương có tổng $1$, nên nó không vượt quá cận trên nhỏ nhất của $f$. Với $t' > t$, hàm $u(\cdot, t')$ là kết quả làm trơn của $u(\cdot, t)$ theo @eq:imgp-semigroup và @thm:fub-fubini, vì $f$ bị chặn, và cùng lập luận ấy áp dụng được.
:::

Họ $u(\cdot, t)$, $t \ge 0$, với $u(\cdot, 0) = f$, là **không gian tỉ lệ** của ảnh $f$. Các chi tiết nhỏ biến mất trước tiên. Áp dụng phần 2 cho $f$ và cho $-f$, ta thấy phép làm trơn không làm điểm nào sáng hơn điểm sáng nhất hay tối hơn điểm tối nhất. Mệnh đề không nói gì về các cực đại địa phương thấp hơn.

::: check chk:imgp-gaussian
1. Hàm $e^{-|x| - |y|}$ là một tích. Nó vi phạm giả thiết nào của @thm:imgp-gaussian?
2. Một ảnh đã được làm trơn với độ rộng $5$. Cần làm trơn thêm với độ rộng nào để độ rộng tổng cộng là $13$?
3. @prop:imgp-scale-space nói gì về $u$ nếu $f$ là hằng?
:::
