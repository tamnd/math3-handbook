---
title: "Hàm Bessel cấp lớn"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/07-sdpt-examples.md
source_hash: "fe93013e"
translator: agent
reviewed_by: ""
---

## Một tích phân chu tuyến

Với số nguyên $n$ và $x > 0$, $J_n(x)$ là hệ số của $t^n$ trong chuỗi Laurent của $\exp \big( \frac x2 (t - \frac1t) \big)$ (@eq:frob-generating). Các hệ số Laurent là duy nhất (@prop:laur-uniqueness), nên
$$ J_n(x) = \frac{1}{2\pi i} \oint e^{x(t - 1/t)/2} \, t^{-n-1} \, dt $$ {#eq:sdpt-bessel-circle}
trên một đường tròn có tâm 0. Ta đặt $t = e^w$. Đường tròn bán kính $e^c$ trở thành một đoạn thẳng, và $\frac12 (t - \frac1t) = \sinh w$:
$$ J_n(x) = \frac{1}{2\pi i} \int_{c - i\pi}^{c + i\pi} e^{x \sinh w - nw} \, dw \qquad (c \in \mathbb{R}) . $$ {#eq:sdpt-bessel-contour}
Hàm dưới dấu tích phân là hàm nguyên. Vậy ta có thể lấy bất kỳ đường nào từ $c - i\pi$ đến $c + i\pi$.

Cho $x$ và $n$ cùng tăng, với $x = \frac{n}{\cosh\alpha}$ trong đó $\alpha > 0$ cố định. Khi đó $x < n$. Số mũ là $n f(w)$ với
$$ f(w) = \frac{\sinh w}{\cosh\alpha} - w , \qquad f'(w) = \frac{\cosh w}{\cosh\alpha} - 1 , $$ {#eq:sdpt-debye-f}
và trong dải $|\operatorname{Im} w| \le \pi$, các điểm yên ngựa là $\pm\alpha$. @fig:sdpt-debye cho thấy các điểm này.

::: theorem thm:sdpt-debye (Debye) {lean="none: dựa trên thm:sdpt-saddle"}
Cho $\alpha > 0$ cố định. Khi $n \to \infty$ qua các số nguyên, ta có
$$ J_n \Big( \frac{n}{\cosh\alpha} \Big) = \frac{e^{-n(\alpha - \tanh\alpha)}}{\sqrt{2\pi n \tanh\alpha}} \Big( 1 + O \Big( \frac1n \Big) \Big) . $$ {#eq:sdpt-debye}
:::

::: proof
Ta lấy $c = \alpha$ trong @eq:sdpt-bessel-contour, nên đoạn thẳng đi qua điểm yên ngựa $\alpha$ theo hướng $\omega = i$. Ta có $f(\alpha) = \tanh\alpha - \alpha$ và $f''(\alpha) = \tanh\alpha > 0$, nên $f''(\alpha) \, \omega^2 < 0$. Trên đoạn thẳng này
$$ \operatorname{Re} f(\alpha + i\theta) = \frac{\sinh\alpha \cos\theta}{\cosh\alpha} - \alpha = \tanh\alpha \cos\theta - \alpha , $$
và giá trị này giảm khi $|\theta|$ tăng từ 0 đến $\pi$. Vậy mọi điều kiện của @thm:sdpt-saddle đều được thỏa mãn. Căn có acgumen gần $\arg i = \frac\pi2$ là $i \sqrt{\frac{2\pi}{n \tanh\alpha}}$. Ta chia cho $2\pi i$.
:::

Vì $\alpha > \tanh\alpha$, hàm $J_n(x)$ nhỏ theo hàm mũ với $x = \frac{n}{\cosh\alpha}$. Với $\alpha = 1$, thương của $J_n$ và số hạng chính là $0.97389$ với $n = 10$, là $0.99268$ với $n = 40$ và là $0.99699$ với $n = 100$. Với $x > n$, các điểm yên ngựa là $\pm i\beta$ với $x = \frac{n}{\cos\beta}$. Khi đó đường phải đi qua cả hai điểm này, và $J_n(x)$ dao động (@exr:sdpt-debye-oscillating).

::: figure fig:sdpt-debye {fig=n23-sdpt-debye width=1}
Các đường dốc nhất cho $J_n(n/\cosh\alpha)$ trong mặt phẳng $w$ với $\alpha = 1.2$, $0.5$ và $0$, từ trái sang phải. Các chấm là các điểm yên ngựa $\pm\alpha$. Với $\alpha > 0$, đường cắt trục thực tại $\alpha$ và vuông góc với trục này. Với $\alpha = 0$, hai điểm yên ngựa nhập vào nhau, và đường có một góc với các hướng $e^{\pm i\pi/3}$.
:::

## Hai điểm yên ngựa nhập vào nhau

Trong @eq:sdpt-debye, thừa số $\tanh\alpha$ nằm ở mẫu, nên công thức không dùng được khi $\alpha \to 0$. Tại $\alpha = 0$, tức là tại $x = n$, các điểm yên ngựa $\pm\alpha$ nhập vào nhau. Khi đó hàm $f(w) = \sinh w - w = \frac{w^3}6 + \cdots$ có $f'(0) = f''(0) = 0$, và tích phân trông giống tích phân cho $\mathrm{Ai}(0)$.

::: proposition prop:sdpt-cauchy-bessel (Công thức Cauchy cho $J_n(n)$) {lean="none: Mathlib không có hàm Bessel"}
Khi $n \to \infty$, ta có
$$ J_n(n) = \frac{2^{1/3}}{3^{2/3} \, \Gamma(2/3)} \, n^{-1/3} \, \big( 1 + O(n^{-2/3}) \big) . $$ {#eq:sdpt-cauchy-bessel}
:::

::: proof
*Đường lấy tích phân.* Ta lấy $c = \frac{\pi}{\sqrt3}$ trong @eq:sdpt-bessel-contour. Đường $P$ đi thẳng từ $c - i\pi$ đến 0 rồi đi thẳng từ 0 đến $c + i\pi$. Hai đoạn thẳng này nằm trên các tia có hướng $e^{\mp i\pi/3}$ và có độ dài $R = \frac{2\pi}{\sqrt3}$. Vậy $J_n(n) = \frac{1}{2\pi i} \int_P e^{n(\sinh w - w)} \, dw$.

*Một cận trên đường $P$.* Ta chỉ ra rằng có một số $\kappa > 0$ sao cho
$$ \operatorname{Re} (\sinh w - w) \le -\kappa \, |w|^3 \qquad (w \in P) . $$ {#eq:sdpt-cubic-bound}
Cho $w = a + ib$ với $0 < a \le \frac{\pi}{\sqrt3}$ và $|b| = \sqrt3 \, a$. Nếu $\cos b \le 0$ thì $\sinh a \cos b - a < 0$. Nếu $|b| < \frac\pi2$, ta dùng $\sinh a \le a e^{a^2/6}$, suy ra từ $(2k+1)! \ge 6^k k!$, và $\cos b \le e^{-b^2/2}$. Hai bất đẳng thức này cho $\sinh a \cos b \le a e^{a^2/6 - 3a^2/2} < a$. Vậy vế trái của @eq:sdpt-cubic-bound âm trên $P$, trừ tại 0. Sau khi chia cho $|w|^3$, vế này liên tục với $w \ne 0$, và tiến tới $-\frac16$ tại 0. Vậy thương đó có một giá trị lớn nhất âm $-\kappa$ trên $P$, và $\kappa \le \frac16$.

*So sánh.* Hàm $\sinh w - w - \frac{w^3}6$ là $O(|w|^5)$ trên $P$, và trên đó $\operatorname{Re} \frac{w^3}6 = -\frac{|w|^3}6$. Với $u, v$ phức, ta có $|e^u - e^v| \le |u - v| \, \max(|e^u|, |e^v|)$. Vậy với một hằng số $K$
$$ \Big| \int_P e^{n(\sinh w - w)} \, dw - \int_P e^{nw^3/6} \, dw \Big| \le 2 K n \int_0^\infty r^5 e^{-n\kappa r^3} \, dr = \frac{2K}{3\kappa^2 n} . $$
Nếu ta kéo dài $P$ thành hai tia đầy đủ, tức là thành đường $C$ của @prop:sdpt-airy-integral, thì tích phân thứ hai thay đổi một lượng nhỏ theo hàm mũ.

*Số hạng chính.* Với $w = (2/n)^{1/3} \, t$, ta có $\frac{nw^3}6 = \frac{t^3}3$, nên
$$ \frac{1}{2\pi i} \int_C e^{nw^3/6} \, dw = \Big( \frac2n \Big)^{1/3} \mathrm{Ai}(0) , \qquad \mathrm{Ai}(0) = \frac{3^{-2/3}}{\Gamma(2/3)} . $$
Vậy $J_n(n) = (2/n)^{1/3} \, \mathrm{Ai}(0) + O(\frac1n)$, và đây là @eq:sdpt-cauchy-bessel.
:::

| $n$ | $1$ | $10$ | $100$ | giới hạn |
| --- | --- | --- | --- | --- |
| $n^{1/3} J_n(n)$ | $0.4400506$ | $0.4470153$ | $0.4472945$ | $0.4473073$ |

Sai số $O(n^{-2/3})$ là đúng, nhưng chưa phải là tốt nhất. Số hạng tiếp theo đến từ $\frac{nw^5}{120}$. Số hạng này chứa $\int_C t^5 e^{t^3/3} \, dt$, và tích phân này bằng 0, vì $t^5 \, dt$ có cùng các giá trị trên cả hai tia. Vậy sai số tương đối là $O(n^{-4/3})$. Bảng phù hợp với điều này: từ $n = 10$ đến $n = 100$, sai số giảm $23 \approx 10^{4/3}$ lần.

## Công thức Stirling từ một tích phân chu tuyến

::: example ex:sdpt-stirling-contour (Con đường thứ ba đến công thức Stirling)
Với $x > 1$, ta lấy @eq:gmfn-vertical với $a = s = x$, và viết $s = 1 + i\tau$ cho biến mới:
$$ \frac{1}{\Gamma(x)} = \frac{x^{1-x}}{2\pi i} \int_{\operatorname{Re} s = 1} e^{x(s - \operatorname{Log} s)} \, ds . $$ {#eq:sdpt-stirling-contour}
Ở đây hàm $f(s) = s - \operatorname{Log} s$ có $f'(s) = 1 - \frac1s$, nên điểm yên ngựa là 1, với $f(1) = 1$ và $f''(1) = 1$. Trên đường thẳng này, $\operatorname{Re} f = 1 - \frac12 \ln(1 + \tau^2)$ đạt giá trị lớn nhất tại $s = 1$, và $e^{2 \operatorname{Re} f}$ khả tích. Vậy @thm:sdpt-saddle với $\omega = i$ cho
$$ \frac{1}{\Gamma(x)} = \frac{x^{1-x} e^x}{2\pi i} \cdot i \sqrt{\frac{2\pi}{x}} \; \Big( 1 + O \Big( \frac1x \Big) \Big) = \sqrt{\frac{x}{2\pi}} \; \frac{e^x}{x^x} \Big( 1 + O \Big( \frac1x \Big) \Big) . $$
Với $s = e^z$, hàm $f$ trở thành $e^z - z$. Đường dốc nhất là đường cong của @ex:sdpt-exp-paths. Trong mặt phẳng $s$, đường này là một vòng quanh nửa trục âm, như trong tích phân Hankel (@thm:gmfn-hankel). Công thức cho $A$ với $\varphi = -f$, tức là với $\varphi_2 = -1$, $\varphi_3 = 2$ và $\varphi_4 = -6$, cho $A = \frac68 - \frac{20}{24} = -\frac1{12}$. Kết quả này đúng, vì ở đây ta khai triển $\frac1\Gamma$.
:::

::: check chk:sdpt-examples
1. Điểm yên ngựa nào của @eq:sdpt-debye-f không nằm trên đường lấy tích phân, và $\operatorname{Re} f$ tại điểm đó bằng bao nhiêu?
2. Số $J_{100}(50)$ có cỡ bao nhiêu? Dùng @eq:sdpt-debye.
3. Vì sao chứng minh của @prop:sdpt-cauchy-bessel không lấy đoạn thẳng đứng qua 0?
:::
