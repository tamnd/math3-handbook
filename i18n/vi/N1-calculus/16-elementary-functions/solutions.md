---
title: Lời giải
source: content/N1-calculus/16-elementary-functions/solutions.md
source_hash: "83f29308"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:elem-exp
1. $P_4(1) = 1 + 1 + \tfrac12 + \tfrac16 + \tfrac1{24} = 2.70833$, nhỏ hơn $e$ một lượng $0.00995$. $P_4(-1) = 1 - 1 + \tfrac12 - \tfrac16 + \tfrac1{24} = 0.375$, lớn hơn $1/e$ một lượng $0.0071$.
2. Theo @thm:exp-add, $\exp(x - y) \exp y = \exp x$, và $\exp y \ne 0$, nên $\exp(x - y) = \exp x / \exp y$.
3. $6x \exp(3x^2)$, theo quy tắc dây chuyền và @thm:exp-derivative.
:::

::: answer chk:elem-log
1. $\ln(e^3 \sqrt e) = \ln e^{7/2} = 3.5$ và $\exp(2 \ln 3) = (\exp \ln 3)^2 = 9$.
2. Theo quy tắc dây chuyền, $(\ln \ln x)' = \dfrac{1}{\ln x} \cdot \dfrac1x = \dfrac{1}{x \ln x}$.
3. Đặt $u = e^x$, ta có $u^2 - 3u + 2 = (u - 1)(u - 2) = 0$, nên $u = 1$ hoặc $u = 2$, và $x = 0$ hoặc $x = \ln 2$.
:::

::: answer chk:elem-powers
1. $\log_2 1024 = 10$, $\log_{10} 0.001 = -3$, và $\log_3 2 = \ln 2 / \ln 3 = 0.6309$.
2. $(x^x)' = \exp(x \ln x) (\ln x + 1) = x^x (\ln x + 1)$.
3. $5/\ln 2 = 7.2135$, nên $k = 7$ và $r = 5 - 7 \ln 2 = 0.147970$.
:::

::: answer chk:elem-growth
1. Đặt $x = 2t$, ta có $x^3 e^{-x/2} = 8 t^3 e^{-t} \to 0$ theo @prop:exp-dominates-polynomials.
2. Đặt $x = e^t$, ta có $(\ln x)^2/\sqrt x = t^2 / e^{t/2}$, và biểu thức này dần về 0 như ở phần 1.
3. $(1 + 2/n)^{3n} = \big((1 + 2/n)^n\big)^3 \to (e^2)^3 = e^6 = 403.43$, theo @prop:elem-exp-limit và tính liên tục của $y \mapsto y^3$.
:::

::: answer chk:elem-sin-cos
1. $(\sin^2 x)' = 2 \sin x \cos x$ và $(\cos x^2)' = -2x \sin x^2$.
2. $\tfrac12 - \tfrac1{48} = 0.4791667 \le \sin \tfrac12 \le \tfrac12$. Giá trị đúng là $0.4794255$.
3. Theo @eq:elem-addition với $y = x$, $\cos 2x = \cos^2 x - \sin^2 x$, và thay $\sin^2 x = 1 - \cos^2 x$ ta được $2 \cos^2 x - 1$.
:::

::: answer chk:elem-pi
1. $\sin(5\pi/2) = \sin(\pi/2 + 2\pi) = \sin(\pi/2) = \cos 0 = 1$. $\cos(7\pi/2) = \cos(3\pi/2) = -\sin \pi = 0$.
2. Theo @eq:elem-sin-cos-bounds, $\sin x \ge x - x^3/6 = x(1 - x^2/6) \ge x/3 > 0$ với $0 < x \le 2$.
3. $10/(\pi/2) = 6.366$, nên $k = 6$ và $r = 10 - 3\pi = 0.575222$. Khi đó $\sin 10 = \sin(r + 3\pi) = \sin(r + \pi) = -\sin r = -0.5440211$.
:::

::: answer chk:elem-tan
1. $\big(\arctan(1/x)\big)' = \dfrac{1}{1 + 1/x^2} \cdot \Bigl(-\dfrac1{x^2}\Bigr) = -\dfrac{1}{1 + x^2}$. Đây là đạo hàm của $\pi/2 - \arctan x$. Hai hàm này sai khác một hằng số trên $(0, \infty)$, và tại $x = 1$ cả hai đều bằng $\pi/4$, nên $\arctan(1/x) = \pi/2 - \arctan x$.
2. Ta cần $1/(2n + 1) < 10^{-4}$, nên $n \ge 5000$.
3. $\tfrac12 - \tfrac1{24} + \tfrac1{160} = 0.4645833$. Chuỗi đan dấu và các số hạng của nó giảm, nên sai số nhỏ hơn số hạng tiếp theo $(1/2)^7/7 = 0.0011161$. Giá trị đúng là $0.4636476$, với sai số $0.00094$.
:::

::: answer chk:elem-hyperbolic
1. $\tanh' = (\cosh^2 - \sinh^2)/\cosh^2 = 1/\cosh^2 = 1 - \tanh^2$. Vì $\tanh x = (1 - e^{-2x})/(1 + e^{-2x})$, nó dần về 1 khi $x \to \infty$, và dần về $-1$ khi $x \to -\infty$, vì nó là hàm lẻ.
2. $\cosh(\ln 2) = (2 + \tfrac12)/2 = \tfrac54$ và $\sinh(\ln 2) = (2 - \tfrac12)/2 = \tfrac34$.
3. $\dfrac{d}{dy} \ln\big(y + \sqrt{y^2 + 1}\big) = \dfrac{1 + y/\sqrt{y^2 + 1}}{y + \sqrt{y^2 + 1}} = \dfrac{1}{\sqrt{y^2 + 1}}$. Theo @thm:inverse-derivative, đạo hàm này bằng $1/\cosh(\operatorname{arsinh} y) = 1/\sqrt{1 + y^2}$, vì $\cosh = \sqrt{1 + \sinh^2}$.
:::

::: answer chk:elem-irrational
1. Ta cần $1/(n!\,n) < 10^{-10}$. Với $n = 12$ cận là $1.7 \times 10^{-10}$, với $n = 13$ cận là $1.2 \times 10^{-11}$. Vậy $n = 13$: 14 số hạng $1/k!$ với $k = 0, \dots, 13$.
2. $\cos(\pi/12) = \sqrt{(1 + \sqrt3/2)/2} = 0.9659258$ và $\sin(\pi/12) = (1/2)/(2 \cdot 0.9659258) = 0.2588190$. Khi đó $12 \sin(\pi/12) = 3.1058285$.
3. $f(x) = x(\pi - x)$, $f'' = -2$, và $F(x) = x(\pi - x) + 2$. Vậy $F(0) + F(\pi) = 4$. Hai lần tích phân từng phần cũng cho $\int_0^\pi x(\pi - x) \sin x \, dx = 4$.
:::

## Bài tập

::: solution exr:elem-derivatives
1. $\cos x \, e^{\sin x}$, với mọi $x$.
2. $-\sin x / \cos x = -\tan x$, tại những điểm mà $\cos x > 0$, tức là trên các khoảng $(-\pi/2 + 2k\pi, \pi/2 + 2k\pi)$.
3. $(2^x)' = 2^x \ln 2$ với mọi $x$, và $(x^{\sqrt2})' = \sqrt2\, x^{\sqrt2 - 1}$ với $x > 0$.
4. $e^x / (1 + e^{2x})$, với mọi $x$.
5. $\ln x + 1 - 1 = \ln x$, với $x > 0$.
:::

::: solution exr:elem-series-values
1. $1 + 0.1 + 0.005 + 0.0001667 = 1.1051667$. Phần đuôi không vượt quá $\frac{0.1^4}{4!}(1 + 0.1 + 0.1^2 + \cdots) = 4.63 \times 10^{-6}$. Giá trị đúng là $1.1051709$, với sai số $4.25 \times 10^{-6}$.
2. $1 - 0.125 + 0.0026042 = 0.8776042$. Số hạng tiếp theo là $0.5^6/6! = 2.17 \times 10^{-5}$, nên sai số nhỏ hơn số này. Giá trị đúng là $0.8775826$.
3. $0.2 + 0.008/6 = 0.2013333$. Giá trị đúng là $0.2013360$; sai số xấp xỉ số hạng tiếp theo $0.2^5/120 = 2.7 \times 10^{-6}$.
:::

::: solution exr:elem-log-rules
1. $\ln 8 / \ln 2 = 3 \ln 2 / \ln 2 = 3$, và $e^{3 \ln 2 - \ln 4} = 8/4 = 2$.
2. $(3/2)^x = 7$, nên $x = \ln 7 / \ln 1.5 = 4.7992$.
3. $\ln\big(x(x - 1)\big) = \ln 6$ và $\ln$ là đơn ánh, nên $x^2 - x - 6 = (x - 3)(x + 2) = 0$. Chỉ có $x = 3$ thỏa mãn $x > 1$.
4. $\log_{10} 2^{100} = 30.103 > 30$, nên $2^{100}$ lớn hơn.
:::

::: solution exr:elem-limits
1. 1. Đây là đạo hàm của $\exp$ tại 0; @eq:elem-exp-near-zero cho ngay kết quả này.
2. 1. Đây là đạo hàm của $\ln(1 + x)$ tại 0.
3. 0. Đặt $x = e^{-t}$, ta có $x \ln x = -t e^{-t} \to 0$ khi $t \to \infty$, theo @prop:exp-dominates-polynomials.
4. 1. $n^{1/n} = \exp(\ln n / n)$, và $\ln n/n \to 0$ theo @prop:elem-log-slow; $\exp$ liên tục tại 0.
5. 0. Đặt $t = x \ln 1.01$, thương bằng $(t/\ln 1.01)^{100} e^{-t}$, tức là một hằng số nhân với $t^{100} e^{-t}$.
:::

::: solution exr:elem-special-values
1. $\cos(\pi/6) = \sqrt{1 - 1/4} = \sqrt3/2$, vì nó dương. Khi đó $\sin(\pi/3) = 2 \sin(\pi/6) \cos(\pi/6) = \sqrt3/2$ và $\cos(\pi/3) = 1 - 2 \sin^2(\pi/6) = 1/2$.
2. $\sin(3\pi/4) = \cos(\pi/4) = 1/\sqrt2$ theo @eq:elem-quarter-turn. $\cos(-2\pi/3) = \cos(\pi/6 + \pi/2) = -\sin(\pi/6) = -1/2$. $\tan(5\pi/6) = \tan(-\pi/6) = -1/\sqrt3$, theo chu kỳ $\pi$.
3. $\tan(\pi/3) = \sqrt3$ và $\pi/3 \in (-\pi/2, \pi/2)$, nên $\arctan \sqrt3 = \pi/3$. Tương tự, $\arctan(-1) = -\pi/4$.
:::

::: solution exr:elem-exp-inequalities
1. Đặt $g(x) = e^x - 1 - x$. Khi đó $g(0) = 0$, và $g'(x) = e^x - 1$ dương với $x > 0$ và âm với $x < 0$. Vậy $g$ tăng ngặt trên $[0, \infty)$ và giảm ngặt trên $(-\infty, 0]$, và $g(x) > g(0) = 0$ với $x \ne 0$.
2. Đặt $y = \ln(1 + x)$, nên $y \ne 0$. Phần 1 cho $1 + x = e^y > 1 + y$, nên $\ln(1 + x) < x$. Phần 1 với $-y$ cho $1/(1 + x) = e^{-y} > 1 - y$, nên $y > 1 - 1/(1 + x) = x/(1 + x)$.
3. Thay $x = 1/n$ vào phần 2. Khi đó $n \ln(1 + 1/n) < 1$, và $(n + 1) \ln(1 + 1/n) > (n + 1) \cdot \frac{1}{n + 1} = 1$. Áp dụng hàm tăng $\exp$.
:::

::: solution exr:elem-double-angle
1. $\cos 3x = \cos 2x \cos x - \sin 2x \sin x = (2\cos^2 x - 1)\cos x - 2(1 - \cos^2 x)\cos x = 4\cos^3 x - 3\cos x$. Từ $\cos 2x = 1 - 2\sin^2 x$ ta được $\sin^2 x = (1 - \cos 2x)/2$.
2. $\tan 2x = \dfrac{2 \sin x \cos x}{\cos^2 x - \sin^2 x}$; chia cả tử và mẫu cho $\cos^2 x$.
3. $\int_0^\pi \frac{1 - \cos 2x}{2}\,dx = \Big[\frac x2 - \frac{\sin 2x}{4}\Big]_0^\pi = \frac\pi2$.
:::

::: solution exr:elem-arcsin
1. $\sin' = \cos > 0$ trên $(-\pi/2, \pi/2)$, theo @prop:elem-periodic, nên theo @prop:derivative-sign-monotone hàm sin tăng ngặt trên $[-\pi/2, \pi/2]$. Giá trị của nó tại hai đầu mút là $-1$ và $1$, và @thm:intermediate-value cho ảnh $[-1, 1]$.
2. Theo @thm:inverse-derivative, $\arcsin' y = 1/\cos(\arcsin y)$. Ở đây $\arcsin y \in (-\pi/2, \pi/2)$, nên $\cos(\arcsin y) > 0$, và $\cos^2 = 1 - \sin^2$ cho $\cos(\arcsin y) = \sqrt{1 - y^2}$.
3. Tại $y = \pm 1$, $\cos(\arcsin y) = \cos(\pm \pi/2) = 0$. Đồ thị của $\sin$ có tiếp tuyến nằm ngang tại đó, nên đồ thị của $\arcsin$ có tiếp tuyến thẳng đứng, và các tỉ sai phân của $\arcsin$ dần về $\infty$.
:::

::: solution exr:elem-exp-unique
1. Đặt $g(x) = f(x) e^{-x}$. Khi đó $g' = f' e^{-x} - f e^{-x} = 0$, nên $g$ là hằng số theo @prop:zero-derivative-constant, và $g = g(0) = 1$. Vậy $f(x) = e^x$.
2. Đặt $g(x) = f(x) e^{-cx}$. Khi đó $g' = (f' - cf) e^{-cx} = 0$, nên $g = g(0) = f(0)$.
3. Đặt $u = f - \sin$. Khi đó $u'' = -u$ và $u(0) = u'(0) = 0$. Với $E = u^2 + u'^2$, ta có $E' = 2uu' + 2u'u'' = 0$, nên $E = E(0) = 0$, và $u = 0$.
:::

::: solution exr:elem-ln2-series
1. $L(t) = \ln(1 + t) - \ln(1 - t)$, nên $L'(t) = \frac{1}{1 + t} + \frac{1}{1 - t} = \frac{2}{1 - t^2}$. Chuỗi $M(t) = 2\sum t^{2k+1}/(2k + 1)$ có bán kính hội tụ 1, và theo @thm:power-series-differentiable, $M'(t) = 2 \sum t^{2k} = 2/(1 - t^2)$. Vậy $(L - M)' = 0$ trên $(-1, 1)$, và $L(0) = M(0) = 0$, nên $L = M$ theo @prop:zero-derivative-constant.
2. $(1 + \tfrac13)/(1 - \tfrac13) = 2$. Các số hạng với $k \ge n$ có $2k + 1 \ge 2n + 1$, nên phần đuôi không vượt quá $\frac{2 (1/3)^{2n+1}}{2n + 1} \sum_{j \ge 0} 9^{-j} = \frac{9}{8} \cdot \frac{2 (1/3)^{2n+1}}{2n + 1}$.
3. Các tổng riêng là 0.6666667, 0.6913580, 0.6930041 với $n = 1, 2, 3$, rồi 0.6931460474 với $n = 5$ (sai số $1.1 \times 10^{-6}$) và 0.693147180550 với $n = 10$ (sai số $1.0 \times 10^{-11}$). Cận ở phần 2 là $1.13 \times 10^{-15}$ với $n = 14$ và $1.18 \times 10^{-16}$ với $n = 15$, nên 15 số hạng cho sai số nhỏ hơn $10^{-15}$. Khi đó trong `float64` tổng trùng với $\ln 2$ đến chữ số cuối.
4. $t = (m - 1)/(m + 1)$. Với $m \in [1/\sqrt2, \sqrt2)$, $|t| \le (\sqrt2 - 1)/(\sqrt2 + 1) = 3 - 2\sqrt2 = 0.172$, nên mỗi số hạng mới nhỏ đi một thừa số $t^2 < 0.03$.
:::

::: solution exr:elem-hyperbolic
1. Thay $y = x$ vào phần 3 của @prop:elem-hyperbolic.
2. $\tanh' = 1/\cosh^2 > 0$, như trong @chk:elem-hyperbolic, nên $\tanh$ tăng ngặt. $|\sinh x| < \cosh x$, nên $|\tanh x| < 1$, và $\tanh x \to \pm 1$ khi $x \to \pm\infty$; @thm:intermediate-value cho ảnh $(-1, 1)$. Để giải $\tanh x = y$, đặt $u = e^{2x}$: khi đó $y = (u - 1)/(u + 1)$, nên $u = (1 + y)/(1 - y)$ và $x = \tfrac12 \ln \frac{1 + y}{1 - y}$.
3. $\operatorname{artanh} y = L(y)/2 = y + y^3/3 + y^5/5 + \cdots$ với $|y| < 1$.
:::

::: solution exr:elem-tan-addition
1. Chia hai công thức của @eq:elem-addition cho nhau: $\tan(x + y) = \dfrac{\sin x \cos y + \cos x \sin y}{\cos x \cos y - \sin x \sin y}$, rồi chia cả tử và mẫu cho $\cos x \cos y$.
2. Đặt $a = \arctan \tfrac12$ và $b = \arctan \tfrac13$. Cả hai đều nằm trong $(0, \pi/4)$, vì $\arctan$ tăng và $\arctan 1 = \pi/4$, nên $a + b \in (0, \pi/2)$. Khi đó $\tan(a + b) = \frac{1/2 + 1/3}{1 - 1/6} = 1$, và $\tan$ là đơn ánh trên $(-\pi/2, \pi/2)$, nên $a + b = \pi/4$.
3. Đặt $a = \arctan \tfrac15$ và $b = \arctan \tfrac1{239}$. Khi đó $\tan 2a = \frac{2/5}{1 - 1/25} = \frac5{12}$ và $\tan 4a = \frac{10/12}{1 - 25/144} = \frac{120}{119}$. Vì $\tan 2a < 1$ nên $2a < \pi/4$, do đó $4a \in (0, \pi/2)$, và $4a - b \in (-\pi/2, \pi/2)$. Cuối cùng $\tan(4a - b) = \frac{120/119 - 1/239}{1 + 120/(119 \cdot 239)} = \frac{120 \cdot 239 - 119}{119 \cdot 239 + 120} = \frac{28561}{28561} = 1$.
:::

::: hint exr:elem-addition-series
Cả hai chuỗi đều hội tụ tuyệt đối, nên áp dụng được @thm:cauchy-product. Các số hạng bậc $2n + 1$ trong $\sin x \cos y$ là $(-1)^n x^{m} y^{2n+1-m}/(m!\,(2n + 1 - m)!)$ với $m$ lẻ, và các số hạng bậc đó trong $\cos x \sin y$ có cùng dạng với $m$ chẵn. Gộp lại, chúng bằng $\frac{(-1)^n}{(2n + 1)!} \sum_{m=0}^{2n+1} \binom{2n+1}{m} x^m y^{2n+1-m} = \frac{(-1)^n (x + y)^{2n+1}}{(2n + 1)!}$.
:::

::: hint exr:elem-log-integral-route
1. Theo @thm:ftc-first và quy tắc dây chuyền, đạo hàm của $x \mapsto L(xy)$ là $y/(xy) = 1/x = L'(x)$, nên $L(xy) - L(x)$ là hằng số; thay $x = 1$. 2. $L' = 1/x > 0$; $L(2) > 0$ và $L(1/x) = -L(x)$, nên $L$ nhận những giá trị vượt qua mọi cận theo cả hai chiều, và @thm:intermediate-value làm nốt phần còn lại. 3. @thm:inverse-derivative cho $E' = 1/L'(E) = E$.
:::

::: hint exr:elem-functional-equation
1. $f(x) = f(x/2)^2 \ge 0$, và nếu $f(x_0) = 0$ thì $f(x) = f(x_0) f(x - x_0) = 0$ với mọi $x$. Khi đó $f(0) = f(0)^2$ cho $f(0) = 1$. 2. $f(n) = a^n$ theo quy nạp, và $f(p/q)^q = f(p)$. 3. Hai hàm liên tục trùng nhau trên các số hữu tỉ thì trùng nhau khắp nơi, vì mỗi số thực là giới hạn của một dãy số hữu tỉ. 4. $h(t) = g(e^t)$ thỏa mãn $h(s + t) = h(s) + h(t)$; áp dụng phần 3 cho $\exp \circ h$. Đáp số là $g = c \ln$ với một hằng số $c$.
:::

::: hint exr:elem-e-bounds
1. $e - (1 + 1/n)^n < (1 + 1/n)^{n+1} - (1 + 1/n)^n = (1 + 1/n)^n / n < e/n$. 2. $n \ln(1 + 1/n) = 1 - \frac{1}{2n} + \varepsilon_n$ với $|\varepsilon_n| \le 1/n^2$, nên $(1 + 1/n)^n = e \cdot e^{-h_n}$ với $n h_n \to \tfrac12$; dùng $(1 - e^{-h})/h \to 1$. 3. Mười số hạng $1/k!$, $k \le 9$, so với $n$ vào khoảng $1.4 \times 10^6$.
:::

::: hint exr:elem-pi-three
1. Với $x = \pi/n$: $\frac{2 s_n t_n}{s_n + t_n} = \frac{2n \sin x \tan x}{\sin x + \tan x} = 2n \frac{\sin x}{1 + \cos x} = t_{2n}$, và $s_n t_{2n} = 2n^2 \sin x \tan(x/2) = 4 n^2 \sin^2(x/2) = s_{2n}^2$. 2. $s_{12} = 3.1058285$, $t_{12} = 3.2153903$, $s_{24} = 3.1326286$, $t_{24} = 3.1596599$. 3. $s_{2n} > s_n$, và $t_{2n} - s_n = s_n (t_n - s_n)/(s_n + t_n) < (t_n - s_n)/2$.
:::

::: hint exr:elem-float-cos-tan
1. Dùng $\cos(r + k\pi/2)$: bốn trường hợp trả về $\cos r$, $-\sin r$, $-\cos r$, $\sin r$. 2. $1/(6.123 \times 10^{-17}) = 1.633 \times 10^{16}$; Go in ra `1.6331239353195392e+16`. 3. $\cos(\pi/2 - h) = \sin h \approx h$; Go in ra `6.123233995736757e-17`.
:::
