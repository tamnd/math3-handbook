---
title: "Lời giải"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/solutions.md
source_hash: "5f2e9460"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sdpt-opening
1. Phần $|t| \le \frac{2}{\sqrt n} = 0.02$ là đủ. Phần bị bỏ vào khoảng $1 - \operatorname{erf}(2) = 0.47\%$.
2. Với $t$ nhỏ, hàm này xấp xỉ $e^{-nt^4}$, nên bề rộng có cỡ $n^{-1/4}$.
3. Trường hợp thứ hai. Tích phân này là phần thực của $\int_0^1 e^{ixt^2} \, dt$.
:::

::: answer chk:sdpt-laplace
1. Ta có $\mu = 3$ và $\alpha = \frac32$, với $p_0 = q_0 = 1$. Số hạng đầu tiên là $\frac13 \, \Gamma(\frac12) \, x^{-1/2} = \frac{\sqrt\pi}{3} \, x^{-1/2}$.
2. Ta có $\varphi_2 = 1$, $\varphi_3 = 0$ và $\varphi_4 = 1$, nên $A = -\frac18$.
3. Nếu thiếu giả thiết này, $\varphi$ có thể trở lại các giá trị gần $\varphi(a)$ ở xa $a$, và khi đó các phần này cũng được tính. Với $\varphi(t) = \frac{t}{1 + t^2}$, ta có $\varphi(t) > 0 = \varphi(0)$, nhưng cận dưới đúng trên $[c, \infty)$ là 0.
:::

::: answer chk:sdpt-laplace-use
1. Ta có $\binom{2n}{n} = \frac{(2n)!}{(n!)^2}$. Các lũy thừa và các căn cho $\frac{4^n}{\sqrt{\pi n}}$. Các biểu thức trong ngoặc cho $\big( 1 + \frac{1}{24n} \big) \big( 1 + \frac{1}{12n} \big)^{-2} = 1 + \frac{1}{24n} - \frac{1}{6n} + O(n^{-2}) = 1 - \frac{1}{8n} + O(n^{-2})$.
2. Ta có $\frac1\pi \int_0^\pi (x^2 + 2xr \cos\theta + r^2 \cos^2 \theta) \, d\theta = x^2 + \frac{r^2}2 = \frac{3x^2 - 1}{2} = P_2(x)$.
3. Ma trận Hesse có các hàng $(2, 1)$ và $(1, 2)$, nên $\det H = 3$ và giá trị là $\frac{2\pi}{\sqrt3 \, x}$. Giá trị này là chính xác: với $u = \frac{u'}{\sqrt x}$ và $v = \frac{v'}{\sqrt x}$, tích phân bằng $\frac1x$ nhân với một hằng số.
:::

::: answer chk:sdpt-stationary
1. Tích phân thứ nhất có cỡ $\frac1x$, vì $\big| \frac{e^{ix} - 1}{ix} \big| \le \frac2x$. Tích phân thứ hai có cỡ $x^{-1/2}$, vì 0 là một điểm dừng.
2. Điểm dừng duy nhất trong giá là 0, với $\varphi(0) = 1$ và $\varphi''(0) = -1$. Số hạng chính là $g(0) \, \sqrt{\frac{2\pi}x} \, e^{i(x - \pi/4)}$.
3. Vì $h$ trơn, $\int \xi^{2N} |\hat h(\xi)| \, d\xi$ hữu hạn với mỗi $N$. Nếu $h$ chỉ có một vài đạo hàm thì ta chỉ được phép lấy một vài số hạng.
:::

::: answer chk:sdpt-paths
1. Đối với $z^2 - 2z$, điểm yên ngựa là 1 với $f'' = 2$, nên các hướng là $\pm i$. Đối với $\cos z$, các điểm yên ngựa là $k\pi$ với $f'' = -\cos k\pi$. Với $k$ chẵn, các hướng là $\pm 1$, và với $k$ lẻ, các hướng là $\pm i$.
2. Hàm $\operatorname{Re} f$ tại đó bằng $\cos s < 1$. Vậy các điểm này nằm trong thung lũng ở phía trên $2\pi i$.
3. Một đường dốc nhất có $f''(z_0) \, \omega^2 < 0$. Ở đây chỉ phần thực phải âm, nên $\omega$ có thể lệch khỏi hướng này một góc bất kỳ nhỏ hơn $\frac\pi4$. Phần còn lại của đường chỉ cần ở thấp hơn.
:::

::: answer chk:sdpt-airy
1. Các số hạng chính cho $\mathrm{Bi}' \approx \sqrt x \, \mathrm{Bi}$ và $\mathrm{Ai}' \approx -\sqrt x \, \mathrm{Ai}$. Vậy định thức Wronski xấp xỉ $2\sqrt x \, \mathrm{Ai} \, \mathrm{Bi} \approx 2\sqrt x \cdot \frac{1}{2\pi \sqrt x} = \frac1\pi$. Định thức Wronski là hằng số, vì phương trình không có số hạng chứa $w'$. Vậy định thức này bằng giới hạn $\frac1\pi$ của nó.
2. Ta có $\frac{5 \cdot 7 \cdot 9 \cdot 11}{216^2 \cdot 2} = \frac{3465}{93312} = \frac{385}{10368}$. Đối với dạng kia, $\Gamma(\frac{13}2) = \frac{10395}{64} \sqrt\pi$ và $\frac{4}{729} \cdot \frac{10395}{64} \cdot \frac{1}{24} = \frac{385}{10368}$.
3. Khai triển nói rằng $\mathrm{Ai}(x)$ không có không điểm nào với $|x|$ lớn trong hình quạt. Trên nửa trục âm có vô hạn không điểm. Ở đó $\mathrm{Ai}$ là tổng của hai số hạng có cùng cỡ. Các hằng số trong các số hạng sai số phụ thuộc vào $\delta$, và tiến ra vô cùng khi $\delta \to 0$.
:::

::: answer chk:sdpt-examples
1. Đường không đi qua $-\alpha$. Tại đó $\operatorname{Re} f = \alpha - \tanh\alpha > 0$, lớn hơn tại $\alpha$.
2. Từ $\cosh\alpha = 2$ ta được $\alpha = 1.316958$ và $\tanh\alpha = 0.866025$. Công thức cho $J_{100}(50) \approx 1.118 \cdot 10^{-21}$. Giá trị đúng là $1.1159 \cdot 10^{-21}$.
3. Với $w = ib$, số mũ $n(\sinh w - w) = in(\sin b - b)$ là thuần ảo. Vậy hàm dưới dấu tích phân có môđun 1 trên đoạn này, và không có đỉnh nào.
:::

::: answer chk:sdpt-uniform
1. Số $E$ bằng 0 nếu $h' = 0$, tức là với $g(t) = g(0) + g'(0) \, t$. Đảo lại, nếu $E = 0$ với mọi $a$ thì $\int_a^\infty h'(t) \, e^{-xt^2} \, dt = 0$ với mọi $a$, và do đó $h' = 0$. Vậy điều này xảy ra khi và chỉ khi $g$ là hàm có bậc không vượt quá 1.
2. Thương là $\frac{x}{a + x}$. Với $a = x$, thương bằng $\frac12$, nên khẳng định không đều với $a \ge 0$. Với $0 \le a \le 1$, thương khác 1 một lượng $\frac{a}{a + x} \le \frac1x$, nên khẳng định là đều trên khoảng này.
3. Ta có $\alpha - \tanh\alpha = \frac{\alpha^3}3 + O(\alpha^5)$, nên $\zeta^{3/2} \sim \frac{\alpha^3}2$ và $\zeta \sim 2^{-2/3} \alpha^2$. Khi đó $\frac{4\zeta}{\tanh^2 \alpha} \to 2^{4/3}$, và căn bậc bốn là $2^{1/3}$.
:::

::: answer chk:sdpt-computing
1. Mười giá trị, với $h = 0.1$ và sai số $2.2 \cdot 10^{-11}$.
2. Khi $N \to \infty$, tổng tiến tới tổng hình thang vô hạn với bước $h$. Tổng vô hạn này có sai số riêng, cỡ $e^{-2\pi a/h}$.
3. Khi đó $\operatorname{Arg} \zeta \to \frac\pi2$ và $\operatorname{Re} \zeta \to 0$, nên hàm dưới dấu tích phân mất đi sự giảm nhanh. Dải mà ta có thể dùng trở nên hẹp, và bước phải tiến tới 0. Tại $\operatorname{Arg} x = \frac\pi3$, tích phân không còn hội tụ tuyệt đối.
:::

::: answer chk:sdpt-link-coefficients
1. Ta có $a_n = \frac{1}{n!}$, và $\frac{e^r}{r^n}$ nhỏ nhất tại $r = n$. Vậy $\frac{1}{n!} \le \frac{e^n}{n^n}$, tức là $n! \ge \big( \frac ne \big)^n$.
2. Thừa số $\sqrt{2\pi n}$.
:::

## Bài tập

::: solution exr:sdpt-sine
Đặt $u = \sin t$. Tích phân là $\int_0^1 e^{-xu} (1 - u^2)^{-1/2} \, du$, và $(1 - u^2)^{-1/2} = 1 + \frac{u^2}2 + \frac{3u^4}8 + \cdots$. Bổ đề Watson (@thm:asxp-watson) cho
$$ \int_0^{\pi/2} e^{-x \sin t} \, dt = \frac1x + \frac{1}{x^3} + \frac{9}{x^5} + O(x^{-7}) . $$
Tại $x = 10$, tổng của ba số hạng là $0.10109$. Sai số là $-3.6 \cdot 10^{-5}$.
:::

::: solution exr:sdpt-beta
Ta có $\varphi(t) = -\ln(1 - t^2) = t^2 + \frac{t^4}2 + \cdots$, nên $\varphi_2 = 2$, $\varphi_3 = 0$ và $\varphi_4 = 12$. Với $g = 1$, ta có $A = -\frac{12}{8 \cdot 4} = -\frac38$ và $\sqrt{\frac{2\pi}{n\varphi_2}} = \sqrt{\frac\pi n}$. Các giá trị với $n = 10$, $100$ và $1000$ là $0.539480$, $0.1765807$ và $0.05602889$. Các sai số là $-1.0 \cdot 10^{-3}$, $-3.5 \cdot 10^{-6}$ và khoảng $-1.1 \cdot 10^{-8}$. Sai số tương đối giảm như $\frac{1}{n^2}$.
:::

::: solution exr:sdpt-reciprocal
1. Hàm $\varphi(t) = t + \frac1t$ có điểm cực tiểu là 1 với $\varphi(1) = 2$, $\varphi_2 = 2$, $\varphi_3 = -6$ và $\varphi_4 = 24$. Vậy $A = -\frac{24}{32} + \frac{5 \cdot 36}{24 \cdot 8} = \frac{3}{16}$, và
$$ \int_0^\infty e^{-x(t + 1/t)} \, dt = \sqrt{\frac\pi x} \, e^{-2x} \Big( 1 + \frac{3}{16x} + O \Big( \frac1{x^2} \Big) \Big) . $$
2. Số hạng chính là $1.155275 \cdot 10^{-9}$, nhỏ hơn $1.8\%$ so với giá trị đúng. Khi có số hạng hiệu chỉnh, ta được $1.176936 \cdot 10^{-9}$, lớn hơn $0.028\%$ so với giá trị đúng.
:::

::: solution exr:sdpt-directions
1. Ta có $f'(z) = 1 - z^2$, nên các điểm yên ngựa là $\pm 1$ với các giá trị $f(\pm1) = \pm\frac23$. Vì $f''(z) = -2z$, ta có $f''(1) = -2$ và các hướng $\pm 1$. Tại $-1$, ta có $f''(-1) = 2$ và các hướng $\pm i$.
2. Đường này là trục thực. Trên đó $f'(z) > 0$ với $-1 < z < 1$. Vậy $f$ giảm từ $\frac23$ xuống $-\frac23$ trên đường đi đến $-1$. Tại đó $f' = 0$, và ở bên trái $-1$, hàm $f$ lại tăng. Vậy đường kết thúc tại điểm yên ngựa còn lại chứ không phải ở vô cùng.
3. Với $z = a + ib$, ta có $\operatorname{Im} f = b \, \big( 1 - a^2 + \frac{b^2}3 \big)$. Vậy các đường xuất phát từ $-1$ là hai nửa của nhánh trái của hypebol $a^2 = 1 + \frac{b^2}3$. Ở vô cùng, các đường này có các hướng $e^{\pm 2\pi i/3}$. Ở đó $z^3$ gần với $|z|^3$ và $\operatorname{Re} f \to -\infty$. Các thung lũng ở vô cùng là các hình quạt quanh các hướng $1$ và $e^{\pm 2\pi i/3}$, và các đường này kết thúc trong hai hình quạt sau.
:::

::: solution exr:sdpt-gamma-forms
1. Với $t = xe^w$, ta có $dt = xe^w \, dw$ và $t^x e^{-t} = x^x e^{x(w - e^w)}$. Từ đó có công thức thứ nhất. Đối với $\Gamma(x) = \int_0^\infty t^x e^{-t} \, \frac{dt}t$, dùng $\frac{dt}t = dw$.
2. Hàm $\varphi(w) = e^w - w$ có điểm cực tiểu là 0 với $\varphi_2 = \varphi_3 = \varphi_4 = 1$. Với $g = 1$, ta được $A = -\frac18 + \frac{5}{24} = \frac1{12}$. Với $g = e^w$, có thêm hai số hạng $\frac12 - \frac12$, và ta lại được $A = \frac{1}{12}$. Với $\varphi(s) = s - \ln s$ và $g = \frac1s$, ta có $g'(1) = -1$, $g''(1) = 2$, $\varphi_2 = 1$, $\varphi_3 = -2$ và $\varphi_4 = 6$. Vậy $A = 1 - 1 - \frac34 + \frac56 = \frac1{12}$.
3. Tích phân thứ hai và tích phân thứ ba là cùng một tích phân viết theo hai biến. Theo $\Gamma(x + 1) = x \, \Gamma(x)$, tích phân thứ nhất bằng tích phân thứ hai. Vậy cả ba có cùng một khai triển, và các hệ số của khai triển là duy nhất.
:::

::: solution exr:sdpt-wallis
1. Với $\theta = \frac\pi2 - t$, ta có $W_n = \int_0^{\pi/2} \cos^n t \, dt = \frac12 \int_{-\pi/2}^{\pi/2} e^{-n\varphi(t)} \, dt$, trong đó $\varphi(t) = -\ln \cos t = \frac{t^2}2 + \frac{t^4}{12} + \cdots$. Vậy $\varphi_2 = 1$, $\varphi_3 = 0$, $\varphi_4 = 2$ và $A = -\frac14$. Với $n = 10$, công thức cho $0.386424$, còn $W_{10} = 0.386563$.
2. Tích của hai dạng là
$$ \frac{\pi}{2n} \Big( 1 - \frac1n \Big)^{-1/2} \Big( 1 - \frac{1}{4n} \Big) \Big( 1 - \frac{1}{4(n-1)} \Big) \big( 1 + O(n^{-2}) \big) = \frac{\pi}{2n} \Big( 1 + \frac{1}{2n} - \frac{1}{4n} - \frac{1}{4n} + O(n^{-2}) \Big) , $$
và các số hạng chứa $\frac1n$ triệt tiêu nhau, đúng như phải thế.
:::

::: solution exr:sdpt-fresnel-tail
1. Ta lấy tích phân từng phần hai lần, lần đầu với $e^{it^2} = \frac{1}{2it} \big( e^{it^2} \big)'$:
$$ \int_x^\infty e^{it^2} \, dt = - \frac{e^{ix^2}}{2ix} + R , \qquad R = \frac{1}{2i} \int_x^\infty \frac{e^{it^2}}{t^2} \, dt = \frac{1}{2i} \Big( - \frac{e^{ix^2}}{2ix^3} + \frac{3}{2i} \int_x^\infty \frac{e^{it^2}}{t^4} \, dt \Big) . $$
Biểu thức trong ngoặc có môđun không vượt quá $\frac{1}{2x^3} + \frac{1}{2x^3} = \frac{1}{x^3}$, nên $|R| \le \frac{1}{2x^3}$. Ngoài ra $-\frac{1}{2ix} = \frac{i}{2x}$.
2. Phần thực của $\frac{i}{2x} \, e^{ix^2}$ là $-\frac{\sin x^2}{2x}$. Vậy theo @prop:res-fresnel
$$ \int_0^5 \cos(t^2) \, dt \approx \sqrt{\frac\pi8} + \frac{\sin 25}{10} = 0.6266571 - 0.0132352 = 0.6134219 . $$
Sai số là $0.00196$, và cận là $\frac{1}{250} = 0.004$.
:::

::: solution exr:sdpt-cubic-phase
Cho $0 \le \theta \le \frac\pi6$. Với $z = re^{i\theta}$, ta có $|e^{ixz^3}| = e^{-xr^3 \sin 3\theta}$. Vì $\sin 3\theta \ge \frac{6\theta}\pi$, tích phân trên cung $|z| = R$ của hình quạt này có môđun không vượt quá
$$ \int_0^{\pi/6} R \, e^{-6xR^3\theta/\pi} \, d\theta \le \frac{\pi}{6xR^2} \to 0 . $$
Theo định lý Cauchy, tích phân suy rộng $\int_0^\infty e^{ixt^3} \, dt$ tồn tại. Tích phân này bằng tích phân trên tia có góc $\frac\pi6$, trên đó $z^3 = ir^3$:
$$ \int_0^\infty e^{ixt^3} \, dt = e^{i\pi/6} \int_0^\infty e^{-xr^3} \, dr = e^{i\pi/6} \, \Gamma \big( \tfrac43 \big) \, x^{-1/3} . $$
Phần trên $[1, \infty)$ không có điểm dừng. Một lần tích phân từng phần với $e^{ixt^3} = \frac{1}{3ixt^2} \big( e^{ixt^3} \big)'$ cho
$$ \Big| \int_1^\infty e^{ixt^3} \, dt \Big| \le \frac{1}{3x} + \int_1^\infty \frac{2}{3xt^3} \, dt = \frac{2}{3x} . $$
Với $x = 100$, số hạng chính là $0.16661 + 0.09619i$, và tích phân là $0.16490 + 0.09333i$.
:::

::: solution exr:sdpt-middle-trinomial
1. Số $T_n$ là số hạng hằng của $z^{-n} (1 + z + z^2)^n = (z^{-1} + 1 + z)^n$. Với $z = e^{i\theta}$, biểu thức này là $(1 + 2\cos\theta)^n$, và trung bình trên đường tròn cho số hạng hằng.
2. Với $\frac\pi2 \le |\theta| \le \pi$, ta có $|1 + 2\cos\theta| \le 1$. Vậy phần này có giá trị tuyệt đối không vượt quá 1, và so với $3^n n^{-1/2}$ thì nhỏ theo hàm mũ, dù mang dấu nào. Với $|\theta| < \frac\pi2$, hàm dưới dấu tích phân là $e^{-n\varphi}$ với
$$ \varphi(\theta) = -\ln(1 + 2\cos\theta) = -\ln 3 + \frac{\theta^2}3 + \frac{\theta^4}{36} + \cdots . $$
Vậy $\varphi_2 = \frac23$, $\varphi_3 = 0$, $\varphi_4 = \frac23$ và $A = -\frac23 \cdot \frac{9}{32} = -\frac{3}{16}$. Số hạng chính là $\frac{1}{2\pi} \, 3^n \sqrt{\frac{3\pi}n} = \frac{3^{n+1/2}}{2\sqrt{\pi n}}$. Với $n = 30$, ta có $T_{30} = 18252025766941$, và số hạng chính là $1.83668 \cdot 10^{13}$, lớn hơn $0.63\%$ so với giá trị đúng.
:::

::: solution exr:sdpt-legendre-large
Ta lấy $x = \cosh a$ và $r = \sinh a$ trong @eq:sdpt-legendre-integral, và $\varphi(\theta) = -\ln(\cosh a + \sinh a \cos\theta)$. Biểu thức dưới dấu lôgarit giảm từ $e^a$ tại $\theta = 0$ xuống $e^{-a} > 0$ tại $\theta = \pi$. Vậy $\varphi$ nhỏ nhất tại 0, với $\varphi(0) = -a$. Ngoài ra $\cosh a + \sinh a \cos\theta = e^a - \frac12 \sinh a \; \theta^2 + O(\theta^4)$, nên $\varphi_2 = e^{-a} \sinh a$. Hàm dưới dấu tích phân là hàm chẵn của $\theta$. Theo @cor:sdpt-interior, tích phân trên $(-\pi, \pi)$ tương đương tiệm cận với $e^{na} \sqrt{\frac{2\pi e^a}{n \sinh a}}$, và
$$ P_n(\cosh a) \sim \frac{1}{2\pi} \, e^{na} \sqrt{\frac{2\pi e^a}{n \sinh a}} = \frac{e^{(n + 1/2)a}}{\sqrt{2\pi n \sinh a}} . $$
Với $a = 1$ và $n = 20$, thương của hai vế là $0.99578$.
:::

::: solution exr:sdpt-constant-phase
1. Đạo hàm $\frac{d}{ds} f(\gamma(s)) = f'(\gamma(s)) \, \gamma'(s)$ là một số phức có môđun $|f'(\gamma(s))|$. Vậy phần thực của số này ít nhất là $-|f'|$. Có đẳng thức khi và chỉ khi $f' \gamma' = -|f'|$, tức là với $\gamma' = -\frac{|f'|}{f'} = -\frac{\overline{f'}}{|f'|}$.
2. Khi đó $f' \gamma'$ là số thực, nên $\frac{d}{ds} \operatorname{Im} f(\gamma(s)) = \operatorname{Im} (f' \gamma') = 0$.
3. Bây giờ $f' \gamma'$ là số thực với mọi $s$ và có môđun $|f'| \ne 0$. Vì hàm này liên tục, nó bằng $-|f'|$ với mọi $s$ hoặc bằng $|f'|$ với mọi $s$. Theo phần 1, áp dụng cho $f$ và cho $-f$, đây là sự giảm nhanh nhất hoặc sự tăng nhanh nhất.
:::

::: solution exr:sdpt-square
1. Ta có thể đặt $g = 1$ trên hình vuông và $g = 0$ ở ngoài. Khi đó $\varphi = s + t + st$ nhỏ nhất trên hình vuông tại góc $(0, 0)$. Nhưng gradient tại đó là $(1, 1)$ chứ không phải 0, và $g$ không liên tục tại đó.
2. Tích phân theo $t$ là sơ cấp:
$$ Q(x) = \int_0^1 e^{-xs} \, \frac{1 - e^{-x(1+s)}}{x(1 + s)} \, ds . $$
Với $u = xs$, ta có $\int_0^\infty \frac{e^{-xs}}{x(1 + s)} \, ds = \frac{1}{x^2} \, S \big( \frac1x \big)$. Vậy $\frac{1}{x^2} S \big( \frac1x \big) - Q(x)$ gồm hai phần dương:
$$ \int_1^\infty \frac{e^{-xs}}{x(1 + s)} \, ds \le \frac{e^{-x}}{2x^2} , \qquad \int_0^1 \frac{e^{-x} e^{-2xs}}{x(1 + s)} \, ds \le \frac{e^{-x}}{2x^2} . $$
3. Hiệu này nhỏ hơn mọi bậc của thang, nên $Q(x) \sim \sum_{n=0}^\infty (-1)^n n! \, x^{-n-2}$. Với $x = 10$, ta có $Q = 0.0091559$ và $\frac{1}{100} \, S(0.1) = 0.0091563$.
:::

::: solution exr:sdpt-airy-fourier
1. Cho $y$ là số thực. Ta quay tia của $C$ trong @eq:sdpt-airy-integral từ góc $\frac\pi3$ đến góc $\frac\pi2$. Với $t = R \, e^{i(\pi/2 - \eta)}$ trong đó $0 \le \eta \le \frac\pi6$, ta có $\operatorname{Re} t^3 = -R^3 \sin 3\eta \le -\frac{6\eta R^3}\pi$ và $|\operatorname{Re} yt| = |y| R \sin\eta \le |y| R \eta$. Vậy với $R^2 \ge \pi |y|$, phần thực của số mũ không vượt quá $-\frac{2\eta R^3}{\pi} + |y| R \eta \le -\frac{\eta R^3}\pi$. Tích phân trên cung có môđun không vượt quá $R \int_0^\infty e^{-\eta R^3/\pi} \, d\eta = \frac{\pi}{R^2} \to 0$. Tia phía dưới là ảnh đối xứng. Vậy tích phân suy rộng trên trục ảo tồn tại. Đặt $t = is$ trên trục này, rồi lấy $-s$ thay cho $s$, ta được
$$ \mathrm{Ai}(y) = \frac{1}{2\pi} \int_{-\infty}^\infty e^{i(s^3/3 + ys)} \, ds . $$
Trong tích phân đã cho, đặt $t = x^{-1/3} s$. Số mũ trở thành $i \big( \frac{s^3}3 + a x^{2/3} s \big)$.
2. Đối với $\varphi(t) = \frac{t^3}3 - t$, các điểm dừng là $\pm1$ với $\varphi(\pm1) = \mp\frac23$ và $\varphi''(\pm1) = \pm2$. Hai số hạng cho
$$ \sqrt{\frac\pi x} \, \Big( e^{-2ix/3 + i\pi/4} + e^{2ix/3 - i\pi/4} \Big) = 2 \sqrt{\frac\pi x} \cos \Big( \frac{2x}3 - \frac\pi4 \Big) . $$
Trong @eq:sdpt-airy-minus, đối số là $x^{2/3}$, nên $\zeta = \frac{2x}3$. Số hạng chính của $2\pi x^{-1/3} \, \mathrm{Ai}(-x^{2/3})$ là $\frac{2\pi x^{-1/3}}{\sqrt\pi \, x^{1/6}} \cos \big( \frac{2x}3 - \frac\pi4 \big)$, cũng chính là hàm này.
:::

::: solution exr:sdpt-moving-minimum
1. Hàm $\frac{1}{\sqrt t}$ không có giá trị nhỏ nhất. Hàm này giảm về 0 khi $t \to \infty$, và ở đó $g$ nhỏ. Hàm dưới dấu tích phân lớn nhất tại chỗ $t + \frac{x}{\sqrt t}$ nhỏ nhất: $1 = \frac x2 \, t^{-3/2}$, nên $t = t_0 = (x/2)^{2/3}$. Điểm này di chuyển theo $x$.
2. Hai phần của số mũ có cùng cỡ nếu $t$ có cỡ $x^{2/3}$. Với $t = x^{2/3} s$
$$ G(x) = x^{2/3} \int_0^\infty e^{-x^{2/3} \varphi(s)} \, ds , \qquad \varphi(s) = s + \frac{1}{\sqrt s} . $$
Bây giờ $\varphi$ cố định, và tham số lớn là $X = x^{2/3}$. Điểm cực tiểu là $s_0 = 2^{-2/3}$, và $t_0 = X s_0$. Vì $s_0^{-3/2} = 2$, ta có $s_0^{-1/2} = 2s_0$ và $\varphi(s_0) = 3s_0$. Tương tự,
$$ \varphi_2 = \frac34 \, s_0^{-5/2} = \frac{3}{2 s_0} , \qquad \varphi_3 = - \frac{15}{8} \, s_0^{-7/2} = - \frac{15}{4 s_0^2} , \qquad \varphi_4 = \frac{105}{16} \, s_0^{-9/2} = \frac{105}{8 s_0^3} . $$
Vậy $A = \frac{1}{s_0} \big( {-\frac{105}{144}} + \frac{1125}{1296} \big) = \frac{5}{36 s_0}$, và $\frac AX = \frac{5}{36 t_0}$. Thừa số đứng trước là $X \sqrt{\frac{2\pi}{X\varphi_2}} = \sqrt{\frac{4\pi X s_0}{3}} = 2 \sqrt{\frac{\pi t_0}3}$. Theo @cor:sdpt-interior, đây là khẳng định cần chứng minh. Với $x = 100$, thương của $G(x)$ và số hạng chính là $1.0101611$, và biểu thức trong ngoặc cho $1.0102334$.
:::

::: solution exr:sdpt-airy-zeros
1. Với $x > 0$, hàm dưới dấu tích phân của @eq:sdpt-airy-cosh dương, nên $\mathrm{Ai}(x) > 0$. Với $0 \le x \le 1$, các chuỗi lũy thừa của N4 (@eq:frob-ai-bi) cho
$$ \mathrm{Ai}(-x) = \mathrm{Ai}(0) \Big( 1 - \frac{x^3}{2 \cdot 3} + \cdots \Big) + |\mathrm{Ai}'(0)| \Big( x - \frac{x^4}{3 \cdot 4} + \cdots \Big) . $$
Trong cả hai ngoặc, các số hạng đan dấu và độ lớn của chúng giảm. Vậy $\mathrm{Ai}(-x) > 0$. Như vậy đã xong trường hợp $\zeta \le \frac23$. Với $\frac23 \le \zeta \le \frac\pi4$, ta dùng @eq:sdpt-airy-bound: $W(\zeta) \ge \cos \big( \zeta - \frac\pi4 \big) - \frac{0.115}{\zeta} > \frac{1}{\sqrt2} - 0.18 > 0$.
2. Tại $\zeta_j$, cosin trong @eq:sdpt-airy-bound bằng $(-1)^j$, và $\frac{0.115}{\zeta_j} < 0.15$.
3. Phương trình là phần 3 của @exr:asxp-liouville. Với $\zeta > \zeta_0$, thừa số $q(\zeta) = 1 + \frac{5}{36\zeta^2}$ nhỏ hơn $m^2$ với $m = 1.107$. Cho $p < p'$ là hai không điểm mà ở giữa không có không điểm nào, và giả sử $W > 0$ ở giữa (nếu $W < 0$ thì lấy $-W$). Giả sử $p' - p < \frac\pi m$. Khi đó $s(\zeta) = \sin(m(\zeta - p))$ dương trên $(p, p']$, và
$$ (W's - Ws')' = W''s - Ws'' = (m^2 - q) \, W s \ge 0 \qquad \text{trên } [p, p'] . $$
Vậy hàm $W's - Ws'$ không giảm. Tại $p$, hàm này bằng 0, và tại $p'$, hàm này bằng $W'(p') \, s(p')$. Một nghiệm khác 0 không thể có $W = W' = 0$ tại một điểm, nên $W'(p') < 0$, và giá trị này âm. Đây là một mâu thuẫn. Vậy $p' - p \ge \frac\pi m > \frac{9\pi}{10}$.
4. Theo phần 1, một không điểm thực $-x$ của $\mathrm{Ai}$ có $\zeta > \zeta_0$, và theo phần 2, $\zeta$ không bằng $\zeta_j$ nào. Theo phần 2, khoảng $(\zeta_{k-1}, \zeta_k)$ chứa một không điểm với mỗi $k \ge 1$. Mọi không điểm đều đơn, nên $W$ đổi dấu tại mỗi không điểm, và số các không điểm trong khoảng này là số lẻ. Ba không điểm cần một độ dài ít nhất là $\frac{18\pi}{10} > \pi$. Vậy có đúng một không điểm. Gọi không điểm này là $\zeta = \big( k - \frac14 \big) \pi + v$. Tâm của khoảng là $\big( k - \frac14 \big) \pi$, nên $|v| < \frac\pi2$ và
$$ \frac{2|v|}\pi \le |\sin v| = \big| \cos \big( \zeta - \tfrac\pi4 \big) \big| \le \frac{0.115}\zeta . $$
Vậy $v = O(\frac1k)$, và $\zeta = \big( k - \frac14 \big) \pi \, \big( 1 + O(k^{-2}) \big)$. Với $a_k = - \big( \frac{3\zeta}2 \big)^{2/3}$ và $\frac32 \big( k - \frac14 \big) \pi = \frac{3\pi(4k-1)}8$, đây là công thức cần chứng minh.

| $k$ | $a_k$ | $-(3\pi(4k-1)/8)^{2/3}$ |
| --- | --- | --- |
| $1$ | $-2.3381074$ | $-2.3202508$ |
| $2$ | $-4.0879494$ | $-4.0818100$ |
| $3$ | $-5.5205598$ | $-5.5171639$ |
| $10$ | $-12.8287768$ | $-12.8281442$ |
:::

::: solution exr:sdpt-debye-oscillating
Số mũ trong @eq:sdpt-bessel-contour là $nf(w)$ với $f(w) = \frac{\sinh w}{\cos\beta} - w$. Các điểm $\pm i\beta$ là các điểm yên ngựa, với
$$ f(\pm i\beta) = \pm i(\tan\beta - \beta) , \qquad f''(\pm i\beta) = \pm i \tan\beta . $$

*Đường lấy tích phân.* Đường đã cho đi từ $c - i\pi$ đến $c + i\pi$ với $c = \delta(\pi - \beta)$, và đi qua cả hai điểm yên ngựa. Đặt $u = \delta(|v| - \beta)$. Trên đường này
$$ \operatorname{Re} f = \frac{\sinh u \cos v}{\cos\beta} - u = u \, \Big( \frac{\sinh u}{u} \cdot \frac{\cos v}{\cos\beta} - 1 \Big) . $$
Ta chỉ ra rằng giá trị này âm với $|v| \ne \beta$, nếu $\delta$ nhỏ. Với $|v| < \beta$, ta có $u < 0$ và $\cos v > \cos\beta$, nên biểu thức trong ngoặc dương. Với $|v| > \beta$, ta có $u > 0$, và ta cần biểu thức trong ngoặc âm. Điều này rõ ràng nếu $\cos v \le 0$. Giả sử $\cos v > 0$. Thương $\frac{\cos\beta - \cos v}{|v| - \beta}$ dương với $\beta < |v| \le \frac\pi2$, và tiến tới $\sin\beta > 0$ khi $|v| \to \beta$. Vậy thương này không nhỏ hơn một số $\kappa > 0$ nào đó. Nếu $\delta \pi \le 1$ thì $u \le 1$ và $\frac{\sinh u}u \le 1 + u^2$. Vậy với $\varepsilon = |v| - \beta$, biểu thức trong ngoặc không vượt quá
$$ (1 + \delta^2 \varepsilon^2) \Big( 1 - \frac{\kappa\varepsilon}{\cos\beta} \Big) - 1 \le \varepsilon \, \Big( \delta^2 \varepsilon - \frac{\kappa}{\cos\beta} \Big) < 0 $$
với $\delta$ nhỏ, vì $\varepsilon \le \pi$.

*Hai số hạng.* Ta tách đường tại $v = 0$, ở đó $\operatorname{Re} f < 0$. Mỗi nửa chứa một điểm yên ngựa với $\operatorname{Re} f = 0$, và $\operatorname{Re} f < 0$ trên phần còn lại, nên @thm:sdpt-saddle áp dụng được. Với $\delta$ nhỏ, hướng $\omega$ tại $i\beta$ gần $i$ và lệch về phía $1$, còn tại $-i\beta$ thì gần $i$ và lệch về phía $-1$. Tại $i\beta$, tích $f'' \omega^2$ có acgumen $\frac\pi2 + 2\arg\omega$ nằm giữa $\pi$ và $\frac{3\pi}2$, nên phần thực của tích này âm. Tại $-i\beta$, điều này đúng do tính đối xứng. Các căn trong @eq:sdpt-saddle, với acgumen chênh lệch với $\arg\omega$ một lượng nhỏ hơn $\frac\pi4$, là $e^{i\pi/4}$ và $e^{3i\pi/4}$ nhân với $\sqrt{\frac{2\pi}{n \tan\beta}}$. Đặt $\psi = n(\tan\beta - \beta) + \frac\pi4$. Vì $e^{3i\pi/4} = -e^{-i\pi/4}$, tổng của hai số hạng là
$$ \frac{1}{2\pi i} \sqrt{\frac{2\pi}{n\tan\beta}} \; \big( e^{i\psi} - e^{-i\psi} \big) = \sqrt{\frac{2}{\pi n \tan\beta}} \, \sin\psi , $$
và $\sin\psi = \cos \big( n(\tan\beta - \beta) - \frac\pi4 \big)$. Trong mỗi số hạng, sai số có độ lớn tương đối $O(\frac1n)$. Với $\beta = 1$ và $n = 40$, công thức cho $-0.0896554$, và giá trị đúng là $-0.0894907$.
:::

::: solution exr:sdpt-coefficient-bound
1. Với $|\tau| \le r$, ta có $p(\tau) = p_0(1 + \varepsilon)$ với $|\varepsilon| \le \frac12$. Vậy lũy thừa chính $p(\tau)^{-s}$ với $s = \frac{n+\alpha}\mu$ chỉnh hình ở đó, và $|p(\tau)^{-s}| = |p(\tau)|^{-s} \le \big( \frac{2}{p_0} \big)^s$. Theo các ước lượng Cauchy (@thm:cif-estimates), hệ số của $\tau^n$ trong $q \, p^{-s}$ có môđun không vượt quá $M \big( \frac2{p_0} \big)^s r^{-n}$. Theo @eq:sdpt-cn, số $c_n$ bằng $\frac1\mu$ nhân với hệ số này.
2. Đặt $s = \frac{n + \alpha}\mu$. Cận cho số hạng thứ $n$ là
$$ B_n = \frac M\mu \, \Gamma(s) \, r^{-n} \Big( \frac{2}{p_0 x} \Big)^s . $$
Với $0 \le \theta \le 1$, ta có $\Gamma(s + \theta) \le \Gamma(s)^{1-\theta} \, \Gamma(s + 1)^\theta = s^\theta \, \Gamma(s)$, vì $\Gamma$ là hàm lồi loga (@prop:gmfn-gamma-log-convex). Với $\theta = \frac1\mu$
$$ \frac{B_{n+1}}{B_n} \le s^{1/\mu} \, \frac1r \Big( \frac{2}{p_0 x} \Big)^{1/\mu} = \Big( \frac{2s}{p_0 r^\mu x} \Big)^{1/\mu} , $$
và số này không vượt quá 1 với $s \le \frac12 \, p_0 \, r^\mu x$.
:::

::: solution exr:sdpt-transition
1. Cho $|a| \le a^*$, và cho $x = n + an^{1/3} > 0$. Ta dùng @eq:sdpt-bessel-contour với đường $P$ của @prop:sdpt-cauchy-bessel. Đường này gồm hai đoạn thẳng có độ dài $R$ trên các tia có hướng $e^{\mp i\pi/3}$. Số mũ là
$$ x \sinh w - nw = n(\sinh w - w) + an^{1/3} \sinh w . $$
Ta đặt $w = (2/n)^{1/3} t$. Khi đó
$$ \Big( \frac n2 \Big)^{1/3} J_n(x) = \frac{1}{2\pi i} \int_{P_n} e^{E_n(t, a)} \, dt , $$
trong đó $P_n$ là phần của đường $C$ của @prop:sdpt-airy-integral có $|t| \le (n/2)^{1/3} R$. Với $t$ cố định, phần thứ nhất của số mũ tiến tới $\frac{t^3}3$ và phần thứ hai tiến tới $2^{1/3} at$, đều với $|a| \le a^*$. Để có cận, đặt $K = \max_{|w| \le R} \big| \frac{\sinh w}w \big|$. Theo @eq:sdpt-cubic-bound với số $\kappa > 0$ trong đó
$$ \operatorname{Re} E_n(t, a) \le -\kappa n |w|^3 + a^* K n^{1/3} |w| = -2\kappa |t|^3 + 2^{1/3} a^* K |t| . $$
Hàm mũ của vế phải khả tích trên $C$ và không phụ thuộc vào $n$ và $a$. Với mỗi $t$, gọi $D_n(t)$ là cận trên đúng, lấy trên $|a| \le a^*$, của môđun của hiệu giữa $e^{E_n(t, a)}$ (hoặc 0 với $t \notin P_n$) và $e^{t^3/3 + 2^{1/3} at}$. Khi đó $D_n(t) \to 0$, và $D_n$ không vượt quá tổng của hai hàm khả tích, vì $-\frac13 |t|^3 \le -2\kappa |t|^3$. Theo @thm:mct-dominated, $\int_C D_n \, |dt| \to 0$. Vậy sự hội tụ là đều, và giới hạn là
$$ \frac{1}{2\pi i} \int_C e^{t^3/3 + 2^{1/3} at} \, dt = \mathrm{Ai} \big( {-2^{1/3}} a \big) . $$
2. *Không có không điểm nào cho đến $n$.* Viết $\vartheta = x \frac{d}{dx}$. Phương trình Bessel (@eq:frob-bessel) là $\vartheta^2 J_n = (n^2 - x^2) J_n$. Theo chuỗi lũy thừa, $J_n$ và $\vartheta J_n$ dương với $x > 0$ nhỏ. Chừng nào còn có $J_n > 0$ và $x \le n$ thì $\vartheta^2 J_n \ge 0$, nên $\vartheta J_n$ không giảm và vẫn dương. Khi đó $J_n$ tăng. Vậy $J_n$ không có không điểm nào trong $(0, n]$.

*Không điểm đầu tiên.* Đặt $b = 2^{-1/3} |a_1| = 1.855757$, nên hàm $a \mapsto \mathrm{Ai}(-2^{1/3} a)$ dương trên $[0, b)$ và có một không điểm đơn tại $b$. Cho $\varepsilon > 0$ nhỏ. Trên $[0, b - \varepsilon]$, hàm này có một giá trị nhỏ nhất dương, và tại $b + \varepsilon$, hàm này âm. Theo phần 1, với mọi $n$ đủ lớn, hàm $J_n(n + an^{1/3})$ dương với $0 \le a \le b - \varepsilon$ và âm với $a = b + \varepsilon$. Vậy $n + (b - \varepsilon) n^{1/3} < j_n < n + (b + \varepsilon) n^{1/3}$. Điều này đúng với mỗi $\varepsilon$.

Với $n = 100$, công thức cho $100 + 1.855757 \cdot 100^{1/3} = 108.6137$, nhỏ hơn giá trị đúng một lượng $0.22$.
:::

::: solution exr:sdpt-airy-program
1. Hàm `Airy` của gói chương trình `examples/N23/steepest` là @eq:sdpt-airy-rule.

```go file=examples/N23/steepest/path.go region=airy
// Airy returns the trapezoidal rule with the step h and the nodes 0, h, ...,
// (n-1)h for the integral of Ai(x) on the path of steepest descent. The
// argument of x must be between -pi/3 and pi/3.
func Airy(x complex128, h float64, n int) complex128 {
    zeta := 2 * x * cmplx.Sqrt(x) / 3
    sum := cmplx.Exp(-zeta) / 2
    for k := 1; k < n; k++ {
        t := complex(float64(k)*h, 0)
        sum += cmplx.Exp(-zeta*cmplx.Cosh(3*t)) * cmplx.Cosh(t)
    }
    return cmplx.Sqrt(3*x) * complex(h/math.Pi, 0) * sum
}
```

Với 25 chữ số, $\mathrm{Ai}(2 + i) = 0.0016977668572655 - 0.0407180170532240 \, i$.

| $N$ | $h$ | Kết quả | Sai số tương đối |
| --- | --- | --- | --- |
| $5$ | $0.17$ | $0.0016990373 - 0.0407211800 \, i$ | $8.4 \cdot 10^{-5}$ |
| $10$ | $0.1$ | $0.0016977651 - 0.0407180114 \, i$ | $1.5 \cdot 10^{-7}$ |
| $20$ | $0.06$ | $0.0016977669 - 0.0407180171 \, i$ | $2.9 \cdot 10^{-13}$ |

2. Tính với $h$ và với $\frac h2$, giữ nguyên $Nh$. Số chữ số đúng tăng gấp đôi, nên hiệu của hai kết quả cho thấy sai số của kết quả thứ nhất. Sau đó tính với một $Nh$ lớn hơn, để thấy rằng chỗ kết thúc của tổng không ảnh hưởng đến kết quả.
3. Số hạng chính là $0.0011070 - 0.0416495 \, i$, với sai số tương đối $2.7\%$. Khi có thêm số hạng $u_1$, sai số là $0.57\%$. Khai triển chỉ tốt hơn khi $|x|$ lớn hơn.
:::

::: solution exr:sdpt-lean
Đặt $F(t) = t \, (1 - t^2)^{n+1}$. Khi đó
$$ F'(t) = (1 - t^2)^{n+1} - 2(n + 1) \, t^2 (1 - t^2)^n = (2n + 3)(1 - t^2)^{n+1} - (2n + 2)(1 - t^2)^n , $$
vì $t^2 = 1 - (1 - t^2)$. Ngoài ra $F(1) = F(-1) = 0$.

```lean
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic

open intervalIntegral

theorem peak_recurrence (n : ℕ) :
    (2 * n + 3 : ℝ) * ∫ t in (-1 : ℝ)..1, (1 - t ^ 2) ^ (n + 1)
      = (2 * n + 2 : ℝ) * ∫ t in (-1 : ℝ)..1, (1 - t ^ 2) ^ n := by
  have hd (t : ℝ) : HasDerivAt (fun t : ℝ => t * (1 - t ^ 2) ^ (n + 1))
      ((2 * n + 3 : ℝ) * (1 - t ^ 2) ^ (n + 1)
        - (2 * n + 2 : ℝ) * (1 - t ^ 2) ^ n) t := by
    have h := (hasDerivAt_id t).mul
      ((((hasDerivAt_id t).pow 2).const_sub 1).pow (n + 1))
    refine HasDerivAt.congr_deriv h ?_
    simp only [Pi.pow_apply, id, Nat.add_sub_cancel]
    push_cast
    ring
  have hi (k : ℕ) (c : ℝ) : IntervalIntegrable
      (fun t : ℝ => c * (1 - t ^ 2) ^ k) MeasureTheory.volume (-1) 1 :=
    (by fun_prop : Continuous fun t : ℝ => c * (1 - t ^ 2) ^ k).intervalIntegrable _ _
  have h := integral_eq_sub_of_hasDerivAt (fun t _ => hd t)
    ((hi (n + 1) _).sub (hi n _))
  rw [integral_sub (hi (n + 1) _) (hi n _), integral_const_mul,
    integral_const_mul] at h
  norm_num at h
  linarith
```
:::
