---
title: "Bài tập"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/exercises.md
source_hash: "ed9be2f3"
translator: agent
reviewed_by: ""
---

::: exercise exr:melh-two {level=1}
1. Tìm biến đổi Mellin của $e^{-x}$ và dải cơ bản của biến đổi này từ định nghĩa.
2. Tìm biến đổi Mellin của $\frac{1}{1 + x}$ và dải cơ bản của biến đổi này. Dùng phép thế $u = \frac{x}{1 + x}$ và hàm beta.
:::

::: exercise exr:melh-rules {level=1}
Cho $f$ có dải cơ bản $a < \operatorname{Re} s < b$.

1. Cho $\lambda > 0$ và cho $p \ne 0$ thực. Chứng minh các quy tắc cho $f(\lambda x)$ và $f(x^p)$, và tìm các dải cơ bản của hai hàm này.
2. Tìm biến đổi của $e^{-\sqrt x}$, rồi từ đó tìm $\int_0^\infty x^2 e^{-\sqrt x} \, dx$.
:::

::: exercise exr:melh-strip {level=1}
1. Chỉ ra rằng $e^{-x} - 1$ có biến đổi $\Gamma(s)$ trong dải $-1 < \operatorname{Re} s < 0$.
2. Với $N \ge 0$, đặt $g_N(x) = e^{-x} - \sum_{k=0}^N \frac{(-x)^k}{k!}$. Tìm dải cơ bản và biến đổi của $g_N$.
3. Với $c = -\frac52$, tích phân $\frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \Gamma(s) \, x^{-s} \, ds$ là hàm nào của $x > 0$?
:::

::: exercise exr:melh-indicator {level=1}
1. Tìm biến đổi của hàm chỉ thị $f$ của $[0, 1]$ trên $(0, \infty)$, và biến đổi của hàm chỉ thị của $[\alpha, \beta]$ với $0 < \alpha < \beta$. Các dải là gì?
2. Biến đổi của hàm thứ hai là một hàm nguyên. Cực điểm đã đi đâu?
3. Hàm nào có biến đổi $\frac{1}{s^2}$ với $\operatorname{Re} s > 0$? Dùng quy tắc cho tích.
:::

::: exercise exr:melh-log {level=2}
1. Chỉ ra rằng $\ln(1 + x)$ có biến đổi $\frac{\pi}{s \sin \pi s}$ với $-1 < \operatorname{Re} s < 0$.
2. Tìm biến đổi của $\arctan x$ và dải cơ bản của biến đổi này.
3. Những cực điểm nào ứng với các khai triển của $\ln(1 + x)$ và của $\arctan x$ khi $x \to \infty$? Từ các cực điểm ấy, tìm hai số hạng đầu của mỗi khai triển.
:::

::: exercise exr:melh-weighted {level=2}
Chỉ ra rằng $\sum_{n \ge 1} n \, e^{-n^2 x} = \frac{1}{2x} - \frac{1}{12} - \frac{x}{120} + O(x^2)$ khi $x \to 0+$. Số hạng tiếp theo là gì? Vì sao khai triển này không dừng, còn khai triển trong @ex:melh-theta thì dừng?
:::

::: exercise exr:melh-beta {level=2}
Cho $b > 0$, đặt $f(x) = x^b e^{-x}$, và đặt $g(x) = (1 - x)^{b-1}$ với $0 < x < 1$ và $g(x) = 0$ với $x \ge 1$. Tính tích $\int_0^\infty f(y) \, g(\frac xy) \, \frac{dy}{y}$, và suy ra công thức $B(s, b) = \frac{\Gamma(s) \Gamma(b)}{\Gamma(s + b)}$ với $\operatorname{Re} s > 0$.
:::

::: exercise exr:melh-self {level=2}
Cho $\nu > -1$, và đặt $F(y) = \int_0^\infty x^{\nu+1} e^{-x^2/2} J_\nu(xy) \, dx$ với $y > 0$.

1. Không dùng định lý của chương này. Bằng cách lấy đạo hàm dưới dấu tích phân, chỉ ra rằng $\big( y^{-\nu} F(y) \big)' = -y \cdot y^{-\nu} F(y)$, và tìm $F$.
2. Tìm biến đổi Hankel cấp $\nu$ của $x^\nu e^{-px^2/2}$ với $p > 0$.
:::

::: exercise exr:melh-bessel {level=2}
Cho $\nu > -1$. Ta muốn tìm biến đổi Mellin của $J_\nu$:
$$ \int_0^\infty x^{s-1} J_\nu(x) \, dx = 2^{s-1} \, \frac{\Gamma\big( \frac{\nu + s}{2} \big)}{\Gamma\big( 1 + \frac{\nu - s}{2} \big)} . $$ {#eq:melh-bessel-transform}

1. Lấy $y = 1$ trong phần 2 của @exr:melh-self, nhân với $p^{w-1}$ và lấy tích phân theo $p$. Chứng minh @eq:melh-bessel-transform với $-\nu < \operatorname{Re} s < \frac12$, trong đó tích phân hội tụ tuyệt đối.
2. Dùng $\big( x^{\nu+1} J_{\nu+1} \big)' = x^{\nu+1} J_\nu$, chỉ ra rằng @eq:melh-bessel-transform đúng với $-\nu < \operatorname{Re} s < \frac32$ theo nghĩa tích phân suy rộng.
3. Cho $\nu = 0$ và $s = \frac32$. Tích phân không hội tụ. Chỉ ra rằng $\int_0^\infty e^{-\delta x} \sqrt x \, J_0(x) \, dx$ vẫn tiến tới vế phải của @eq:melh-bessel-transform khi $\delta \to 0+$.
:::

::: exercise exr:melh-j-zero {level=2}
1. Chỉ ra rằng $\int_0^t J_0(x) \, dx$ có giới hạn khi $t \to \infty$, và tìm giới hạn này bằng @eq:lopc-bessel và @prop:lopc-limits.
2. Suy ra rằng $\int_0^\infty J_0(xy) \, dx = \frac1y$ với $y > 0$. Hàm nào là biến đổi Hankel cấp 0 của chính nó theo nghĩa này? Hàm ấy có thuộc $L^2((0, \infty), x \, dx)$ không?
3. Tìm $\int_0^\infty J_n(x) \, dx$ với mỗi số nguyên $n \ge 1$.
:::

::: exercise exr:melh-space {level=2}
Cho $f(x) = F(|x|)$ thuộc $L^2(\mathbb{R}^3)$, và đặt $\varrho = |\xi|$.

1. Giả sử thêm rằng $\int_0^\infty |F(r)| \, r \, dr < \infty$. Dùng @cor:melh-radial, chỉ ra rằng $\hat f(\xi) = \frac{2}{\varrho} \int_0^\infty F(r) \sin(2\pi r \varrho) \, r \, dr$ với hầu hết mọi $\xi$. Đối với hàm $r F(r)$ trên nửa đường thẳng, định lý Plancherel là công thức nào?
2. Kiểm tra công thức với $F(r) = e^{-r}$: tính $\hat f$ và cả hai vế của định lý Plancherel.
:::

::: exercise exr:melh-binomial {level=2}
Cho $a > 0$. Dùng @thm:melh-ramanujan để chỉ ra rằng $(1 + x)^{-a}$ có biến đổi $\frac{\Gamma(s) \, \Gamma(a - s)}{\Gamma(a)}$ với $0 < \operatorname{Re} s < a$.
:::

::: exercise exr:melh-log-periodic {level=3}
Với $x > 0$, đặt $S(x) = \sum_{k \ge 0} \frac{x}{x + 2^k}$. Chỉ ra rằng với mỗi $\sigma < 1$
$$ S(x) = \frac{\ln x}{\ln 2} + \frac12 + P \Big( \frac{\ln x}{\ln 2} \Big) + O(x^{-\sigma}) \quad (x \to \infty) , \qquad P(v) = \frac{2\pi}{\ln 2} \sum_{j=1}^\infty \frac{\sin 2\pi jv}{\sinh(2\pi^2 j/\ln 2)} . $$ {#eq:melh-log-periodic}
:::

::: exercise exr:melh-weber {level=3}
Cho $\nu > -1$ và $a, b, p > 0$. Chứng minh công thức Weber
$$ \int_0^\infty e^{-p^2 x^2} J_\nu(ax) \, J_\nu(bx) \, x \, dx = \frac{1}{2p^2} \, \exp \Big( {-\frac{a^2 + b^2}{4p^2}} \Big) \, I_\nu \Big( \frac{ab}{2p^2} \Big) , $$ {#eq:melh-weber}
trong đó $I_\nu$ là hàm Bessel biến dạng (@eq:bsfn-i-series).

1. Thay cả hai chuỗi lũy thừa vào, và viết vế trái thành một chuỗi kép theo $A = \frac{a^2}{4p^2}$ và $B = \frac{b^2}{4p^2}$.
2. So sánh các hệ số với các hệ số của vế phải. Dùng @cor:hygf-vandermonde.
3. Chia cho $b^\nu$ và cho $b \to 0+$. Bạn được công thức nào?
:::

::: exercise exr:melh-muntz {level=3}
Cho $f$ khả vi liên tục trên $[0, \infty)$, và giả sử $f(x) = O(x^{-\alpha})$ và $f'(x) = O(x^{-\alpha})$ khi $x \to \infty$, với một $\alpha > 1$ nào đó. Đặt $I = \int_0^\infty f(t) \, dt$. Chứng minh công thức Müntz
$$ \zeta(s) \, f^*(s) = \int_0^\infty x^{s-1} \Big( \sum_{n=1}^\infty f(nx) - \frac Ix \Big) dx \qquad (0 < \operatorname{Re} s < 1) , $$ {#eq:melh-muntz}
trong đó tích phân hội tụ tuyệt đối. Công thức này nói gì khi $f(x) = e^{-x}$?

*Gợi ý.* Trước hết chỉ ra rằng $\big| x \sum_{n \ge 1} f(nx) - I \big| \le x \int_0^\infty |f'(t)| \, dt$.
:::

::: exercise exr:melh-eta {level=4 source=hardyramanujan1918}
Với $x > 0$, đặt $L(x) = \sum_{n=1}^\infty \ln(1 - e^{-nx})$. Hàm $e^{-L(x)}$ là hàm sinh của các số phân hoạch, và Hardy và Ramanujan xuất phát từ dáng điệu của hàm này ở gần $x = 0$ [@hardyramanujan1918].

1. Chỉ ra rằng $L^*(s) = -\Gamma(s) \, \zeta(s) \, \zeta(s + 1)$ với $\operatorname{Re} s > 1$, và tìm mọi cực điểm của thác triển.
2. Tính $\zeta'(0) = -\frac12 \ln 2\pi$ từ @eq:gz-asymmetric.
3. Chỉ ra rằng với mỗi $M > 0$
$$ L(x) = -\frac{\pi^2}{6x} + \frac12 \ln \frac{2\pi}{x} + \frac{x}{24} + O(x^M) \qquad (x \to 0+) . $$ {#eq:melh-eta}
4. Chỉ ra rằng sai số đúng bằng $L \big( \frac{4\pi^2}{x} \big)$. Vậy với $x = 1$, sai số này lớn bao nhiêu?
:::

::: exercise exr:melh-compute {level=2 compute=true}
1. Tính biên độ $\max |P|$ của hàm $P$ trong @eq:melh-log-periodic và của hàm $P$ trong @eq:melh-binary đến 10 chữ số.
2. Tính $S(x)$ và $B(x)$ trực tiếp từ các tổng tại tám điểm của một chu kỳ, với đủ chữ số. Bạn có thể thấy hai hàm $P$ trong số học với 53 chữ số nhị phân không?
:::

::: exercise exr:melh-lean {level=1 lean=true}
Mathlib viết biến đổi Mellin của $f : \mathbb{R} \to \mathbb{C}$ tại $s$ là `mellin f s`. Bằng một bổ đề của thư viện, chứng minh trong Lean rằng $\int_0^\infty f(\lambda x) \, x^{s-1} \, dx = \lambda^{-s} f^*(s)$ với $\lambda > 0$. Suy ra rằng $e^{-\lambda x}$ có biến đổi $\lambda^{-s} \, \Gamma(s)$ với $\operatorname{Re} s > 0$.
:::

## Cùng trao đổi

- Một hàm và biến đổi Mellin của hàm ấy chứa cùng một thông tin. Những câu hỏi nào về $f$ dễ hơn khi nhìn từ phía $f^*$, và những câu hỏi nào khó hơn?
- Số hạng tuần hoàn trong @ex:melh-binary có cỡ $10^{-6}$. Khi nào thì một số hạng như vậy là quan trọng? Bạn sẽ tìm ra số hạng ấy như thế nào nếu chỉ có một bảng giá trị của tổng?
- Ramanujan dùng định lý bậc thầy như một quy tắc để tìm các tích phân, trước khi có một chứng minh kèm các điều kiện. Một quy tắc như vậy có ích cho việc gì, và sau khi dùng quy tắc ấy ta phải làm gì tiếp?
