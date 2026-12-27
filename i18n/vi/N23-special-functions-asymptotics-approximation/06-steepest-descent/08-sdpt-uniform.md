---
title: "Khai triển đều"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/08-sdpt-uniform.md
source_hash: "c7181cdf"
translator: agent
reviewed_by: ""
---

## Một điểm yên ngựa gần một đầu mút

Cho $a \ge 0$ và $I(a, x) = \int_a^\infty g(t) \, e^{-xt^2} \, dt$. Với $a > 0$, giá trị cực tiểu của $t^2$ đạt tại đầu mút $a$, và tại đó $\varphi' = 2a \ne 0$. Vậy @thm:sdpt-laplace với $\mu = \alpha = 1$ cho
$$ I(a, x) \sim \frac{g(a)}{2ax} \, e^{-xa^2} \qquad (x \to \infty , \ a > 0 \text{ cố định}) . $$ {#eq:sdpt-simple}
Với $a = 0$, cũng định lý đó với $\mu = 2$ cho $I(0, x) \sim \frac{g(0)}2 \sqrt{\frac\pi x}$. Hai công thức này không khớp với nhau. Nếu $a \to 0$ với $x$ cố định thì @eq:sdpt-simple tiến ra vô cùng, còn tích phân thì không. Với một $a$ đã cho, $x$ phải lớn đến mức nào? Ta cần $a\sqrt x$ lớn, và không có một $x$ chung nào đủ lớn cho mọi $a$.

Một khai triển với tham số $a$ là một **khai triển tiệm cận đều** đối với $a$ trong một tập nếu các hằng số trong các số hạng sai số của khai triển không phụ thuộc vào $a$. Để có một khai triển như vậy, ta phải dùng một hàm có thể mô tả sự chuyển từ dạng này sang dạng kia. Ở đây hàm đó là $\operatorname{erfc}$ (@def:gmfn-erf).

::: theorem thm:sdpt-uniform-erfc (Một điểm yên ngựa gần một đầu mút) {lean="none: Mathlib không có tên cho hàm sai số"}
Cho $g \colon [0, \infty) \to \mathbb{C}$ có đạo hàm cấp hai liên tục với $|g''| \le M$. Khi đó với mọi $x > 0$ và mọi $a \ge 0$
$$ \int_a^\infty g(t) \, e^{-xt^2} \, dt = \frac{g(0)}2 \sqrt{\frac\pi x} \, \operatorname{erfc}(a \sqrt x) + \frac{g(a) - g(0)}{2ax} \, e^{-xa^2} + E , $$ {#eq:sdpt-uniform-erfc}
$$ |E| \le \frac{\sqrt\pi \, M}{8} \, x^{-3/2} \, e^{-xa^2} . $$
Với $a = 0$, thương $\frac{g(a) - g(0)}a$ được hiểu là $g'(0)$.
:::

::: proof
Với $t \ge 0$, đặt $h(t) = \int_0^1 g'(st) \, ds$. Khi đó $g(t) = g(0) + t \, h(t)$, $h(0) = g'(0)$ và $h(a) = \frac{g(a) - g(0)}a$ với $a > 0$. Ta có thể lấy đạo hàm dưới dấu tích phân: $h'(t) = \int_0^1 s \, g''(st) \, ds$, nên $|h'(t)| \le \frac M2$. Nói riêng, $|h(t)| \le |g'(0)| + \frac{Mt}2$. Theo @eq:gmfn-erf, hằng số $g(0)$ cho số hạng đầu tiên của @eq:sdpt-uniform-erfc. Phần còn lại là
$$ \int_a^\infty h(t) \, t \, e^{-xt^2} \, dt = \frac{h(a)}{2x} \, e^{-xa^2} + \frac{1}{2x} \int_a^\infty h'(t) \, e^{-xt^2} \, dt $$
theo phép tích phân từng phần, vì $h(t) \, e^{-xt^2} \to 0$ khi $t \to \infty$. Số hạng đầu tiên ở vế phải là số hạng thứ hai của @eq:sdpt-uniform-erfc, và số hạng cuối là $E$. Với $t = a + s$, ta có $t^2 \ge a^2 + s^2$. Vậy
$$ |E| \le \frac{M}{4x} \int_a^\infty e^{-xt^2} \, dt \le \frac{M}{4x} \, e^{-xa^2} \int_0^\infty e^{-xs^2} \, ds = \frac{\sqrt\pi \, M}{8} \, x^{-3/2} \, e^{-xa^2} . $$
:::

Cận cho $E$ đúng đồng thời với mọi $a \ge 0$, và không có điều kiện nào về $a\sqrt x$. Nếu $a \sqrt x$ lớn thì $\operatorname{erfc}(a\sqrt x) \approx \frac{e^{-xa^2}}{a\sqrt{\pi x}}$ (@prop:gmfn-erfc-bounds). Khi đó hai số hạng đầu có tổng là @eq:sdpt-simple. Nếu lặp lại bước này với $h'$ thay cho $g$, ta được thêm các số hạng với $\operatorname{erfc}$ và $e^{-xa^2}$. @fig:sdpt-uniform so sánh các công thức với một $x$.

::: figure fig:sdpt-uniform {fig=n23-sdpt-uniform width=0.8}
Tích phân $I(a, 20)$ với $g(t) = \frac{1}{1+t}$, nhân với $e^{20a^2}$, trên $0 \le a \le 1$ (nét liền). Các giá trị của @eq:sdpt-uniform-erfc (nét đứt) gần với tích phân này với mọi $a$. Công thức đơn giản @eq:sdpt-simple (nét chấm) tiến ra vô cùng tại 0.
:::

::: example ex:sdpt-uniform (Các số với một $x$)
Cho $g(t) = \frac{1}{1 + t}$ và $x = 20$. Ở đây $M = 2$.

| $a$ | $I(a, 20)$ | Công thức đều | Công thức đơn giản |
| --- | --- | --- | --- |
| $0$ | $0.17715$ | $0.17317$ | không có giá trị |
| $0.05$ | $0.12915$ | $0.12634$ | $0.45297$ |
| $0.2$ | $0.032074$ | $0.031442$ | $0.046805$ |
| $1$ | $2.4870 \cdot 10^{-11}$ | $2.4562 \cdot 10^{-11}$ | $2.5764 \cdot 10^{-11}$ |

Trong các hàng này, công thức đều có sai số tương đối không vượt quá $2.3\%$.
:::

## Hai điểm yên ngựa nhập vào nhau

Vấn đề tương tự xuất hiện đối với $J_n(n/\cosh\alpha)$. Định lý Debye đúng với mỗi $\alpha > 0$ cố định, và @prop:sdpt-cauchy-bessel đúng với $\alpha = 0$. Với $n = 100$ và $\alpha = 0.1$, công thức Debye cho một giá trị lớn hơn $41\%$ so với giá trị đúng. Hàm mô tả sự chuyển này là $\mathrm{Ai}$.

::: remark rem:sdpt-cfu (Định lý Chester, Friedman và Ursell)
Cho $f(w, \alpha)$ chỉnh hình theo cả hai biến, và giả sử hai điểm yên ngựa đơn $w_1(\alpha)$ và $w_2(\alpha)$ của $w \mapsto f(w, \alpha)$ nhập vào nhau khi $\alpha = \alpha_0$, tại một điểm mà ở đó đạo hàm cấp ba $f_{www}$ khác 0. Khi đó với mọi $\alpha$ gần $\alpha_0$, có một phép đổi biến chỉnh hình ở gần điểm này sao cho
$$ f(w, \alpha) = \frac{v^3}3 - \zeta(\alpha) \, v + c(\alpha) . $$ {#eq:sdpt-cfu}
Các điểm yên ngựa ứng với $v = \pm\sqrt{\zeta}$, nên $\frac43 \zeta^{3/2} = f(w_2) - f(w_1)$ nếu $w_1$ ứng với $\sqrt\zeta$. Tích phân của $g \, e^{xf}$ trên một đường đi từ thung lũng này sang thung lũng khác giống như đường của $\mathrm{Ai}$ có một khai triển đều đối với $\alpha$ gần $\alpha_0$. Các số hạng của khai triển này chứa $\mathrm{Ai}(x^{2/3} \zeta)$ và $\mathrm{Ai}'(x^{2/3} \zeta)$. Kết quả này là của Chester, Friedman và Ursell [@chesterfriedmanursell1957]; các chứng minh cũng có trong [@olver1974] và [@wong2001]. Ta phát biểu kết quả này mà không chứng minh, và không có chứng minh nào của cuốn này dùng kết quả đó.
:::

Đối với @eq:sdpt-debye-f, ta có $c = 0$ và $\frac23 \zeta^{3/2} = \alpha - \tanh\alpha$. Số hạng chính là
$$ J_n \Big( \frac{n}{\cosh\alpha} \Big) \approx \Big( \frac{4\zeta}{\tanh^2\alpha} \Big)^{1/4} \, \frac{\mathrm{Ai}(n^{2/3} \zeta)}{n^{1/3}} $$ {#eq:sdpt-bessel-uniform}
[@olver2026, 10.20], đều với $\alpha > 0$. Với $n = 100$ và $\alpha = 0.1$, giá trị này chỉ lớn hơn $0.0032\%$ so với giá trị đúng, và với $n = 10$, sai số nhỏ hơn $0.4\%$ đối với cả bốn giá trị $\alpha = 0.1$, $0.3$, $1$ và $2$. Nếu $n^{2/3} \zeta$ lớn thì ta có thể dùng @thm:sdpt-airy cho $\mathrm{Ai}$, và @eq:sdpt-bessel-uniform trở thành công thức Debye. Khi $\alpha \to 0$, thừa số đầu tiên tiến tới $2^{1/3}$, và ta được @prop:sdpt-cauchy-bessel.

::: check chk:sdpt-uniform
1. Với những hàm $g$ nào thì $E = 0$ trong @eq:sdpt-uniform-erfc với mọi $a$ và $x$?
2. Ta có $\frac{1}{a + x} \sim \frac1x$ khi $x \to \infty$ đều với $a \ge 0$ không? Có đều với $0 \le a \le 1$ không?
3. Chỉ ra rằng thừa số đầu tiên trong @eq:sdpt-bessel-uniform tiến tới $2^{1/3}$ khi $\alpha \to 0$.
:::
