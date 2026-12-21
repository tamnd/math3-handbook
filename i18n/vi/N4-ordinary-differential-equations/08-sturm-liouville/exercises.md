---
title: "Bài tập"
source: content/N4-ordinary-differential-equations/08-sturm-liouville/exercises.md
source_hash: "760652c2"
translator: agent
reviewed_by: ""
---

::: exercise exr:strm-forms {level=1}
Viết mỗi phương trình dưới dạng $(p y')' - q y + \lambda w y = 0$, và cho biết $p$, $q$ và $w$.

1. Phương trình Chebyshev, $(1 - t^2) y'' - t y' + \lambda y = 0$ trên $(-1, 1)$.
2. Phương trình Hermite, $y'' - 2 t y' + \lambda y = 0$ trên $\mathbb{R}$.
3. Phương trình Laguerre, $t y'' + (1 - t) y' + \lambda y = 0$ trên $(0, \infty)$.
4. Bài toán nào trong ba bài toán là chính quy trên $[-\frac12, \frac12]$, trên $[1, 2]$, và trên toàn bộ khoảng đã cho?
:::

::: exercise exr:strm-mixed {level=1}
Xét $-y'' = \lambda y$ trên $[0, 1]$ với $y(0) = 0$ và $y'(1) = 0$.

1. Tìm các góc $\alpha$ và $\beta$ của các điều kiện.
2. Tìm các trị riêng và các hàm riêng, và kiểm tra rằng hàm riêng thứ $k$ có $k - 1$ không điểm trong $(0, 1)$.
3. Tìm góc Prüfer $\theta(1, \lambda)$ của nghiệm với $y(0) = 0$, $y'(0) = 1$ khi $\lambda > 0$, và kiểm tra rằng nó bằng $\beta + (k - 1)\pi$ tại $\lambda_k$.
:::

::: exercise exr:strm-sine-zeros {level=1}
1. Dùng @thm:strm-separation chứng minh rằng giữa hai không điểm liên tiếp của $\sin 3t$ có đúng một không điểm của $\cos 3t$.
2. Dùng @thm:strm-comparison chứng minh rằng giữa hai không điểm liên tiếp của $\sin 3t$ có một không điểm của mỗi nghiệm của $y'' + 10 y = 0$.
3. Chứng minh rằng không có nghiệm khác không nào của $y'' + 8 y = 0$ có hai không điểm trong một khoảng có độ dài $1$.
:::

::: exercise exr:strm-rayleigh-parabola {level=1}
Với $-y'' = \lambda y$ trên $[0, 1]$ với $y(0) = y(1) = 0$:

1. Tính $R[t (1 - t)]$, và so sánh với $\lambda_1 = \pi^2$.
2. Tính $R[\min(t, 1 - t)]$.
3. Tính $R[t (1 - t)(1 + c t)]$ với $c = 1$. Tại sao nó lớn hơn so với khi $c = 0$?
:::

::: exercise exr:strm-lagrange {level=2}
Cho $L y = -((1 + t) y')' + t y$ trên $[0, 1]$.

1. Tính $L y$ và $L z$ với $y = t$ và $z = t^2$, và kiểm tra @eq:strm-green bằng cách tính cả hai vế.
2. Chứng minh rằng số hạng biên của @eq:strm-green triệt tiêu với mọi $y$, $z$ có $y(0) = z(0) = 0$ và $y'(1) + y(1) = z'(1) + z(1) = 0$.
3. Tìm các hàm $y$ và $z$ với $y(0) = 0$ và $z'(0) = 0$ mà với chúng số hạng biên tại $0$ khác $0$. Tại sao điều này không mâu thuẫn với @prop:strm-lagrange?
:::

::: exercise exr:strm-expansion-one {level=2}
Các hàm riêng của @exr:strm-mixed, sau khi chuẩn hóa, là $\varphi_k = \sqrt2 \sin\big( (k - \frac12) \pi t \big)$.

1. Tính các hệ số của $f = 1$ và chứng minh rằng $1 = \sum_{k \ge 1} \frac{2}{(k - \frac12)\pi} \sin\big( (k - \frac12)\pi t \big)$ theo chuẩn tích phân.
2. Dùng đẳng thức Parseval của @thm:strm-expansion để chứng minh $\sum_{k \ge 1} \frac{1}{(2k - 1)^2} = \frac{\pi^2}{8}$.
3. Hàm $1$ không thỏa điều kiện tại $0$. Điều này có ý nghĩa gì đối với sự hội tụ của chuỗi tại $t = 0$?
:::

::: exercise exr:strm-airy-zeros {level=2}
Xét $y'' + (1 + t) y = 0$ trên $[0, 10]$, như trong @fig:strm-interlace.

1. Chứng minh rằng các không điểm liên tiếp của một nghiệm $y \ne 0$ cách nhau một khoảng nằm giữa $\frac{\pi}{\sqrt{11}}$ và $\pi$.
2. Suy ra rằng mọi nghiệm $y \ne 0$ có ít nhất $3$ và nhiều nhất $11$ không điểm trong $[0, 10]$.
3. Chia $[0, 10]$ thành $[0, 5]$ và $[5, 10]$ và cải thiện cả hai chặn.
4. Trên một khoảng ngắn gần $t$, các không điểm cách nhau khoảng $\pi / \sqrt{1 + t}$. Ước lượng số không điểm trong $(0, 10]$ bằng $\frac{1}{\pi} \int_0^{10} \sqrt{1 + t} \, dt$, và so sánh với $7$ không điểm của $u$ trong @fig:strm-interlace.
:::

::: exercise exr:strm-pruefer-explicit {level=2}
Với $-y'' = \lambda y$ trên $[0, 1]$ với $y(0) = 0$, cho $\theta(t, \lambda)$ là góc Prüfer với $\theta(0) = 0$.

1. Với $\lambda = \mu^2 > 0$, chứng minh rằng $\tan\theta = \frac{\tan \mu t}{\mu}$, và $\theta(1, \lambda) = k\pi$ đúng khi $\mu = k\pi$.
2. Với $\lambda = -\nu^2 < 0$, chứng minh rằng $\tan\theta = \frac{\tanh \nu t}{\nu}$, và $\theta(1, \lambda) \to 0$ khi $\nu \to \infty$.
3. Kiểm tra trực tiếp rằng $\theta(1, \lambda)$ tăng theo $\lambda$.
:::

::: exercise exr:strm-periodic {level=2}
Xét $-y'' = \lambda y$ trên $[0, 2\pi]$ với $y(0) = y(2\pi)$ và $y'(0) = y'(2\pi)$.

1. Chứng minh rằng số hạng biên của @eq:strm-green triệt tiêu với hai hàm thỏa các điều kiện này, do đó các trị riêng là thực và các hàm riêng ứng với các trị riêng khác nhau là trực giao.
2. Chứng minh rằng $\cos t$ và $\sin t$ là các hàm riêng độc lập ứng với cùng một trị riêng. Bước nào trong chứng minh của @prop:strm-simple không còn đúng?
3. Các hàm riêng ứng với $\lambda = n^2$ có bao nhiêu không điểm trong $(0, 2\pi)$? So sánh với @thm:strm-oscillation.
:::

::: exercise exr:strm-lower-bound {level=2}
Cho $0 \le \alpha \le \frac{\pi}{2}$ và $\frac{\pi}{2} \le \beta \le \pi$ trong @eq:strm-conditions.

1. Nhân $L y = \lambda w y$ với $y$, lấy tích phân từng phần, và chứng minh rằng mọi trị riêng thỏa $\lambda \ge \min_{[a, b]} q / w$.
2. Suy ra rằng mọi trị riêng đều dương khi $q \ge 0$ và bài toán không phải là bài toán Neumann với $q = 0$.
3. Chứng minh bằng một ví dụ rằng chặn này không còn đúng khi $\beta < \frac{\pi}{2}$: tìm một trị riêng âm của $-y'' = \lambda y$ trên $[0, 1]$ với $y(0) = 0$ và $y'(1) = 2 y(1)$.
:::

::: exercise exr:strm-compute {level=2 compute=true}
Lập trình @alg:strm-pruefer-shoot với bộ giải Runge-Kutta của riêng bạn, hoặc dùng gói Go `sturm`.

1. Tính năm trị riêng đầu tiên của $-((1 + t) y')' + t y = \lambda y$ trên $[0, 1]$ với $y(0) = 0$ và $y'(1) + y(1) = 0$, bài toán của @fig:strm-weyl.
2. Với mỗi trị riêng, giải tìm hàm riêng và đếm số không điểm của nó trong $(0, 1)$.
3. Tính $\ell \sqrt{\lambda_k} / \pi - k$ với $k = 1, \dots, 5$ và $\ell = 2(\sqrt2 - 1)$.
4. Lặp lại phần 1 với $n = 250, 500, 1000$ bước Runge-Kutta, và ước lượng sai số của $\lambda_5$ giảm theo $n$ như thế nào.
:::

::: exercise exr:strm-lean {level=2 lean=true}
Hàm $y = \sin(n \pi t)$ là một hàm riêng của $-y'' = \lambda y$ trên $[0, 1]$ với các điều kiện Dirichlet. Chứng minh trong Lean, với `HasDerivAt`, rằng đạo hàm của nó là $n\pi \cos(n \pi t)$, rằng đạo hàm của $n\pi \cos(n\pi t)$ là $-(n\pi)^2 \sin(n\pi t)$, và rằng $\sin(n\pi \cdot 0) = \sin(n \pi \cdot 1) = 0$ với một số tự nhiên $n$.
:::

::: lean exr:strm-lean
:::

::: exercise exr:strm-picone {level=3}
Cho $p_1 \ge p_2 > 0$ thuộc lớp $C^1$ và $Q_1 \le Q_2$ liên tục trên $J$. Cho $u \ne 0$ là nghiệm của $(p_1 u')' + Q_1 u = 0$ với các không điểm liên tiếp $t_1 < t_2$, và cho $v$ là nghiệm của $(p_2 v')' + Q_2 v = 0$.

1. Tại những chỗ $v \ne 0$, chứng minh đồng nhất thức Picone
$$ \Big( \frac{u}{v} \big( p_1 u' v - p_2 u v' \big) \Big)' = (Q_2 - Q_1) u^2 + (p_1 - p_2) u'^2 + p_2 \frac{(u' v - u v')^2}{v^2} . $$
2. Giả sử $v$ không có không điểm nào trong $[t_1, t_2]$. Lấy tích phân đồng nhất thức và chứng minh rằng $v$ là một bội của $u$, điều này sai.
3. Suy ra định lý: $v$ có một không điểm trong $[t_1, t_2]$. Định lý này mở rộng trường hợp nào của @thm:strm-comparison?
:::

::: exercise exr:strm-liouville {level=3}
Cho $p$ và $w$ thuộc lớp $C^2$ với $p, w > 0$ trên $[a, b]$. Đặt $s(t) = \int_a^t \sqrt{w / p} \, d\tau$, $\ell = s(b)$, $m = (p w)^{1/4}$, và $y(t) = u(s(t)) / m(t)$.

1. Chứng minh rằng $-(p y')' + q y = \lambda w y$ trở thành $-u_{ss} + \tilde q \, u = \lambda u$ trên $[0, \ell]$ với $\tilde q = \frac{q}{w} + \frac{1}{m} \frac{d^2 m}{d s^2}$, và các điều kiện Dirichlet vẫn là các điều kiện Dirichlet.
2. Cho $|\tilde q| \le C$. Dùng @lem:strm-angle-comparison với các hệ số hằng $\lambda - C$ và $\lambda + C$ để chứng minh rằng với các điều kiện Dirichlet
$$ \Big( \frac{k\pi}{\ell} \Big)^2 - C \le \lambda_k \le \Big( \frac{k\pi}{\ell} \Big)^2 + C . $$
3. Suy ra @eq:strm-weyl, và kiểm tra các chặn cho sợi dây của @ex:strm-euler, trong đó $\tilde q$ là hằng số.
:::

::: exercise exr:strm-green-sum {level=3}
Với $-y'' = \lambda y$ trên $[0, 1]$ với các điều kiện Dirichlet, hàm Green là cái lều $G_0$ của @eq:bvp-green-tent, $w = 1$, $\lambda_k = (k\pi)^2$ và $\varphi_k = \sqrt2 \sin k\pi t$.

1. Kiểm tra rằng $K \varphi_k = \varphi_k / \lambda_k$ bằng cách tính tích phân.
2. Chứng minh của @thm:strm-expansion dùng $\sum_k \varphi_k(t)^2 / \lambda_k^2 \le \int_0^1 G_0(t, s)^2 \, ds$. Tính cả hai vế tại $t = \frac12$, dùng $\sum_{k \text{ odd}} k^{-4} = \frac{\pi^4}{96}$, và chứng minh rằng chúng bằng nhau.
3. Giải thích đẳng thức này bằng đẳng thức Parseval cho hàm $G_0(\frac12, \cdot)$.
:::

::: exercise exr:strm-interlace-modes {level=3}
Cho $y_k$ và $y_{k + 1}$ là các hàm riêng của một bài toán chính quy với các điều kiện Dirichlet.

1. Dùng @thm:strm-comparison chứng minh rằng giữa hai không điểm liên tiếp của $y_k$ trong $[a, b]$ có một không điểm của $y_{k + 1}$.
2. Dùng số không điểm trong @thm:strm-oscillation để chứng minh rằng có đúng một không điểm của $y_{k + 1}$ nằm trong mỗi khoảng trong $k$ khoảng giữa các không điểm liên tiếp của $y_k$, tính cả các đầu mút.
3. Kiểm tra điều này với các không điểm $2^{j/k} - 1$ của các mode @eq:strm-euler với $k = 2$ và $k = 3$.
:::

::: exercise exr:strm-sturm-paper {level=4 source=sturm1836}
Trong Mục XII của tiểu luận [@sturm1836], Sturm so sánh hai phương trình $\frac{d}{dx}\big( K' \frac{dV'}{dx} \big) + G' V' = 0$ và $\frac{d}{dx}\big( K'' \frac{dV''}{dx} \big) + G'' V'' = 0$ trên $[x, X]$, với $G'' \ge G'$, $0 < K'' \le K'$, và tỉ số $K'' \frac{dV''}{dx} / V''$ tại đầu mút bên trái không lớn hơn $K' \frac{dV'}{dx} / V'$.

1. Đọc phát biểu của định lý trong Mục XII, và dịch phần thứ nhất của nó. Nó nói gì về số lần đổi dấu của $V''$ và $V'$, và về các không điểm cùng thứ hạng?
2. Viết điều kiện về tỉ số theo các góc Prüfer $\theta'$ và $\theta''$ của $V'$ và $V''$ tại đầu mút bên trái, và chứng minh rằng nó có nghĩa là $\theta''(x) \ge \theta'(x)$ khi cả hai góc nằm trong $(0, \pi)$.
3. Chứng minh phần thứ nhất bằng @lem:strm-angle-comparison.
4. Trong phần thứ hai, Sturm cho $G$ và $K$ phụ thuộc vào một tham số $m$. Giải thích vì sao điều này dẫn tới @prop:strm-pruefer-monotone.
:::

::: exercise exr:strm-liouville-paper {level=4 source=liouville1836}
Liouville bắt đầu tiểu luận [@liouville1836] của ông với nhiệt trong một thanh có nhiệt dung riêng $g$, độ dẫn nhiệt $k$ và hệ số bức xạ $l$ thay đổi dọc theo thanh.

1. Đọc Mục I. Viết phương trình của ông cho nhiệt độ và các điều kiện của ông tại các đầu mút $x$ và $X$, và phương trình của ông cho các hàm $V$, theo ký hiệu của @def:strm-problem. Những chữ cái nào của ông là $p$, $q$, $w$ và $\lambda$?
2. Tìm các góc $\alpha$ và $\beta$ của các điều kiện của ông, với $0 \le h, H \le \infty$. Dùng @exr:strm-lower-bound và chứng minh của nó để chứng minh rằng các giá trị của tham số của ông là dương khi $l \ge 0$ không đồng nhất bằng $0$.
3. Trong một chú thích, ông nói rằng các nghiệm của phương trình (C) cho tham số của ông đều khác nhau, như Sturm đã chứng minh. Những kết quả nào của chương này tương ứng với điều đó?
4. Viết nghiệm của bài toán nhiệt của ông dưới dạng một chuỗi theo các $V$, với các hệ số cho bởi tích trong có trọng.
:::
