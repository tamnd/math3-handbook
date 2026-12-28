---
title: "Lời giải"
source: content/N24-integral-equations/04-abel-radon/solutions.md
source_hash: "8b0f19d0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:abeq-opening
1. Sự rơi tự do từ độ cao 1 cần $\sqrt{2/g} = 0.4515$ giây. Đây là số trong bảng của đường thẳng với $h = 0.5$. Ở đó $S' = \sqrt2$ làm thời gian tăng theo thừa số $\sqrt2$, còn độ cao chỉ bằng một nửa làm thời gian giảm theo cùng thừa số ấy.
2. Không sợi dây nào nhanh hơn sự rơi tự do, mà sự rơi tự do cần $\sqrt{2h/g} = 0.4515 \sqrt h$. Số này lớn hơn $0.4 \sqrt h$.
3. Câu trả lời là “không”. Độ dài $S(y)$ như nhau với mỗi $y$, và @eq:abeq-descent chỉ chứa $S'$.
:::

::: answer chk:abeq-inversion
1. Ở đây $\alpha = \frac13$ và $\sin \frac\pi3 = \frac{\sqrt3}{2}$. Theo @eq:abeq-smooth-data, $u(t) = \frac{\sqrt3}{2\pi} \int_0^t (t - s)^{-2/3} \, ds = \frac{3\sqrt3}{2\pi} \, t^{1/3}$.
2. Câu trả lời là “có”. Ta có $g(x) = 0$ với $x < \frac12$, và $g(x) = \frac1\alpha (x - \frac12)^\alpha$ với $x \ge \frac12$. Đây là tích phân của một hàm khả tích, nên $g$ liên tục tuyệt đối. Nghiệm là $u(x) = \frac{\sin \pi\alpha}{\pi} (x - \frac12)^{\alpha - 1}$ với $x > \frac12$ và $u(x) = 0$ với $x < \frac12$.
3. Cho $J^\beta w = 0$, và lấy một số nguyên $n > \beta$. Áp dụng $J^{n - \beta}$, ta được $J^n w = 0$. Đây là tích phân cấp 1, lấy $n$ lần. Lấy đạo hàm $n$ lần: trước hết $J^{n-1} w = 0$, và cuối cùng $w = 0$ hầu khắp nơi.
:::

::: answer chk:abeq-loss
1. Bất đẳng thức $(\pi n)^{-1/2} \ge 0.01$ đúng với $n \le \frac{10^4}{\pi}$, tức là với khoảng 3183 số. Với $V$, điều kiện là $(n - \frac12) \pi \le 100$, và điều kiện này đúng với $n \le 32$.
2. Theo @thm:abeq-singular-values, chuỗi $\sum_n s_n^2$ hội tụ khi và chỉ khi $2\beta > 1$. Nhân cho cùng kết quả ấy: tích phân $\frac{1}{\Gamma(\beta)^2} \int_0^1 \int_0^t (t - s)^{2\beta - 2} \, ds \, dt$ hữu hạn khi và chỉ khi $2\beta - 2 > -1$ (@thm:cst-hilbert-schmidt-kernel).
3. Với $\beta = 1$, hàm $k$ bằng 1 với $x > 0$ và bằng 0 với $x \le 0$. Vậy $d = 1$ trên $(-h, 0]$ và bằng 0 ở những chỗ khác, và $\lVert d \rVert_1 = h$. Tích phân thứ hai bằng 0, nên không có thừa số 2.
:::

::: answer chk:abeq-general
1. Theo @eq:abeq-second-derivative, $\partial_1 L(s, s) = c \int_0^1 (1 - \tau)^{\alpha - 1} \tau^{1 - \alpha} \, d\tau = c \, B(2 - \alpha, \alpha)$. Số này là $c \, \Gamma(2 - \alpha) \Gamma(\alpha) = c \, (1 - \alpha) \frac{\pi}{\sin \pi\alpha}$.
2. Ta có $\int_0^t \frac{t - cs}{\sqrt{t - s}} \, ds = 2t^{3/2} - \frac{4c}{3} t^{3/2}$, nên $c = \frac32$. Ở đây $k(t, t) = -\frac t2$ bằng 0 tại $t = 0$, và @def:abeq-general không cho phép điều này.
3. Nhân phương trình với $e^{-\lambda t}$. Khi đó phương trình trở thành phương trình Abel đối với hàm $e^{-\lambda t} u(t)$ với vế phải $f_1(t) = e^{-\lambda t} f(t)$. Vậy $u(t) = e^{\lambda t} v(t)$, trong đó $v$ là nghiệm @eq:abeq-inversion ứng với $f_1$.
:::

::: answer chk:abeq-tautochrone
1. Ta có $R = \frac{g T_0^2}{\pi^2}$, nên $R$ phải lớn gấp bốn lần.
2. Câu trả lời là “không”. Theo @eq:abeq-smooth-data, $S'(y) = \frac{c \sqrt{2g}}{\pi} \int_0^y \frac{ds}{\sqrt{y - s}} = \frac{2c \sqrt{2g}}{\pi} \sqrt y$. Giá trị này nhỏ hơn 1 với $y$ nhỏ, nhưng một máng trượt có $S' \ge 1$.
3. Đẳng thức $\cos \frac{\pi t}{2T_0} = \frac12$ cho $t = \frac23 T_0$.
:::

::: answer chk:abeq-radial
1. Trên hình tròn, $r^2 = 1 - (1 - r^2)$, và phép biến đổi là tuyến tính. Vậy $F(p) = 2\sqrt{1 - p^2} - \frac43 (1 - p^2)^{3/2}$ với $p \le 1$.
2. Đặt $t = a\tau$ trong @eq:abeq-radial-transform: $2 \int_0^\infty f \big( \frac1a \sqrt{p^2 + t^2} \big) \, dt = a \, F(\frac pa)$.
3. Với $p \ge \frac12$. Trong @eq:abeq-radial-inversion chỉ xuất hiện các khoảng cách $p \ge r$.
:::

::: answer chk:abeq-radon
1. Biến đổi theo đường thẳng là $e^{-\pi p^2}$, nên $\frac{F'(p)}{p} = -2\pi e^{-\pi p^2}$. Công thức cho $2 \int_0^\infty e^{-\pi p^2} \, dp = 1 = f(0)$.
2. Với $q \ge b + |x|$. Một đường thẳng ở khoảng cách như vậy đến $x$ thì cách điểm 0 một khoảng ít nhất là $b$.
3. Câu trả lời là “không”: dấu này thay đổi. Trung bình $M(r)$ của $f$ trên các đường tròn quanh $x$ bằng 0 với $r$ nhỏ. Với $q < |x| - 1$, ta có $F_x(q) = 2 \int M(r) \frac{r \, dr}{\sqrt{r^2 - q^2}}$ trên một tập cố định các số $r > q$, và giá trị này tăng theo $q$. Với $q$ lớn, hàm $F_x$ bằng 0, nên hàm này phải giảm trở lại. Các giá trị dương và các giá trị âm của $\frac{F_x'(q)}{q}$ triệt tiêu nhau trong tích phân.
:::

::: answer chk:abeq-support
1. Ta có $g_1(p) = \frac p2 e^{-\pi p^2}$ và $g_1'(p) = \frac12 (1 - 2\pi p^2) e^{-\pi p^2}$. Với $p^2 = r^2 + q^2$, ta có $\frac{p \, dp}{\sqrt{p^2 - r^2}} = dq$. Vậy vế phải là
$$ - \frac{1}{2\pi r} \int_0^\infty (1 - 2\pi r^2 - 2\pi q^2) \, e^{-\pi (r^2 + q^2)} \, dq = - \frac{e^{-\pi r^2}}{2\pi r} \Big( \frac12 - \pi r^2 - \frac12 \Big) = \frac r2 e^{-\pi r^2} . $$
Ở đây $\int_0^\infty e^{-\pi q^2} \, dq = \frac12$ và $\int_0^\infty q^2 e^{-\pi q^2} \, dq = \frac{1}{4\pi}$.
2. Câu trả lời là “không”. Theo @eq:abeq-even, ta phải có $-p = Rf(\varphi + \pi, -p) = Rf(\varphi, p) = p$.
3. Với $r = \frac{p}{\cos \psi}$, ta có $\sqrt{r^2 - p^2} = p \tan \psi$ và $dr = \frac{p \sin \psi}{\cos^2 \psi} \, d\psi$. Vậy $f_{-2}(r) \frac{r \, dr}{\sqrt{r^2 - p^2}} = \frac{d\psi}{p}$, và $T_2(\cos \psi) = \cos 2\psi$. Tích phân là $\frac2p \int_0^{\pi/2} \cos 2\psi \, d\psi = 0$.
:::

::: answer chk:abeq-stability
1. Đó là thừa số $e^{-2\pi i \sigma \, a \cdot \theta}$. Môđun của thừa số này là 1, nên @eq:abeq-stability không thay đổi.
2. Câu trả lời là “không”. Tích phân theo $p$ là $1 + \cos 2\varphi$. Với $m = 0$, tích phân này phải là hằng số.
3. Với các góc $\varphi$ này, ta có $\sin^2 \varphi \ge \sin^2 5^\circ$. Theo @eq:abeq-wave, các tích phân có độ lớn không vượt quá $e^{-256 \pi \sin^2 5^\circ} = 0.0022$.
:::

## Bài tập

::: solution exr:abeq-constant
Theo @eq:abeq-smooth-data, $f = 1$ cho $u(t) = \frac{\sin \pi\alpha}{\pi} \, t^{\alpha - 1}$, và $f = t$ cho $u(t) = \frac{\sin \pi\alpha}{\pi} \int_0^t (t - s)^{\alpha - 1} \, ds = \frac{\sin \pi\alpha}{\pi\alpha} \, t^\alpha$.

Kiểm tra nghiệm thứ nhất: theo @eq:abeq-reflection với 0 và $t$ ở vị trí của $s$ và $x$ (và với hai số mũ đổi chỗ cho nhau), $\frac{\sin \pi\alpha}{\pi} \int_0^t s^{\alpha - 1} (t - s)^{-\alpha} \, ds = 1$.
:::

::: solution exr:abeq-half-twice
Ta có $\Gamma(\frac12) = \sqrt\pi$. Vậy $(J^{1/2} 1)(t) = \frac{1}{\sqrt\pi} \int_0^t \frac{ds}{\sqrt{t - s}} = 2 \sqrt{\frac t\pi}$. Khi đó
$$ (J^{1/2} J^{1/2} 1)(t) = \frac2\pi \int_0^t \frac{\sqrt s}{\sqrt{t - s}} \, ds = \frac{2t}{\pi} \int_0^1 \frac{\sqrt\tau}{\sqrt{1 - \tau}} \, d\tau = \frac{2t}{\pi} \cdot \frac\pi2 = t . $$
Tích phân cuối cùng là $\int_0^{\pi/2} 2 \sin^2 \psi \, d\psi$ với $\tau = \sin^2 \psi$.
:::

::: solution exr:abeq-ring
Vành này là hình tròn bán kính 2 bỏ đi hình tròn bán kính 1. Vậy $F(p)$ là hiệu của hai dây cung:
$$ F(p) = 2\sqrt{4 - p^2} - 2\sqrt{1 - p^2} \quad (0 \le p \le 1) , \qquad F(p) = 2\sqrt{4 - p^2} \quad (1 \le p \le 2) , $$
và $F(p) = 0$ với $p \ge 2$. Với $0 < p < 1$, đạo hàm là $2p \big( \frac{1}{\sqrt{1 - p^2}} - \frac{1}{\sqrt{4 - p^2}} \big) > 0$, và với $p > 1$ hàm này giảm. Giá trị lớn nhất là $F(1) = 2\sqrt3 \approx 3.464$, trên các đường thẳng tiếp xúc với lỗ. Ở tâm, $F(0) = 2$.
:::

::: solution exr:abeq-line-time
Một đoạn của đường thẳng có độ cao $dy$ thì có độ dài $\frac{dy}{\sin \vartheta}$. Vậy $S' = \frac{1}{\sin \vartheta}$, và @eq:abeq-descent cho $T(h) = \frac{1}{\sin \vartheta} \int_0^h \frac{dy}{\sqrt{2g(h - y)}} = \frac{1}{\sin \vartheta} \sqrt{\frac{2h}{g}}$. Sự rơi tự do cần thời gian $\sqrt{2h/g}$. Hạt cần thời gian gấp đôi khi $\sin \vartheta = \frac12$, tức là $\vartheta = 30^\circ$.
:::

::: solution exr:abeq-beta-integral
1. Đặt $\tau = \frac{1}{1 + w}$. Khi đó $1 - \tau = \frac{w}{1 + w}$ và $|d\tau| = \frac{dw}{(1 + w)^2}$, và $w$ chạy khắp $(0, \infty)$. Hàm dưới dấu tích phân trở thành $(1 + w)^\alpha \, w^{\alpha - 1} (1 + w)^{1 - \alpha} (1 + w)^{-2} = \frac{w^{\alpha - 1}}{1 + w}$.
2. Đặt $z^{\alpha - 1} = |z|^{\alpha - 1} e^{i(\alpha - 1) \arg z}$ với $0 < \arg z < 2\pi$. Chu tuyến đi dọc theo phía trên của nửa trục dương từ $\varepsilon$ đến $A$, vòng quanh đường tròn $|z| = A$, trở về dọc theo phía dưới, rồi vòng quanh đường tròn $|z| = \varepsilon$. Ở phía dưới, hàm có thêm thừa số $e^{2\pi i(\alpha - 1)} = e^{2\pi i\alpha}$. Tích phân trên đường tròn lớn có độ lớn không vượt quá $2\pi A \cdot \frac{A^{\alpha - 1}}{A - 1}$, và cận này tiến tới 0 khi $A \to \infty$, vì $\alpha < 1$. Tích phân trên đường tròn nhỏ có độ lớn không vượt quá $2\pi\varepsilon \cdot \frac{\varepsilon^{\alpha - 1}}{1 - \varepsilon}$, và cận này tiến tới 0, vì $\alpha > 0$. Thặng dư tại $-1 = e^{i\pi}$ là $e^{i\pi(\alpha - 1)} = -e^{i\pi\alpha}$. Vậy $(1 - e^{2\pi i\alpha}) \, I = -2\pi i \, e^{i\pi\alpha}$. Chia cho $-e^{i\pi\alpha}$:
$$ I = \frac{2\pi i}{e^{i\pi\alpha} - e^{-i\pi\alpha}} = \frac{\pi}{\sin \pi\alpha} . $$
Nói cho chính xác, ta lấy hai phần thẳng trên các tia có góc $\pm\delta$ rồi cho $\delta \to 0$. Ta được phép làm như vậy, vì hàm liên tục đến tận mỗi phía của nửa trục.
:::

::: solution exr:abeq-unbounded
1. Nếu $|u| \le M$, thì $|f(t)| \le M \int_0^t (t - s)^{-\alpha} \, ds = \frac{M}{1 - \alpha} \, t^{1 - \alpha}$ với hầu khắp $t$, và với mọi $t > 0$ nhờ tính liên tục. Cận này tiến tới 0 khi $t \to 0$, nên $f(0) = 0$.
2. Lấy $f(t) = t^\gamma$ với $0 < \gamma < 1 - \alpha$, chẳng hạn $\gamma = \frac{1 - \alpha}{2}$. Theo @eq:abeq-power-solution, $u(t)$ là một bội dương của $t^{\gamma + \alpha - 1}$, và số mũ này âm.
:::

::: solution exr:abeq-other-side
Đặt $v(s) = u(1 - s)$ và $f_1(t) = f(1 - t)$. Phép thế $s \to 1 - s$ biến phương trình thành $\int_0^t \frac{v(s)}{(t - s)^\alpha} \, ds = f_1(t)$. Theo @eq:abeq-smooth-data, có đúng một nghiệm. Ta có $f_1(0) = f(1)$ và $f_1'(s) = -f'(1 - s)$. Trở lại các biến ban đầu, ta được
$$ u(t) = \frac{\sin \pi\alpha}{\pi} \bigg( \frac{f(1)}{(1 - t)^{1 - \alpha}} - \int_t^1 \frac{f'(s)}{(s - t)^{1 - \alpha}} \, ds \bigg) . $$
Với $f(t) = 1 - t$, công thức này cho $u(t) = \frac{\sin \pi\alpha}{\pi\alpha} (1 - t)^\alpha$.
:::

::: solution exr:abeq-disc-center
1. Mọi đường thẳng ở khoảng cách $q$ đến tâm có cùng tích phân $F_0(q) = 2c\sqrt{b^2 - q^2}$ với $q \le b$ và 0 với $q \ge b$. Vậy
$$ - \frac1\pi \int_0^b \frac{F_0'(q)}{q} \, dq = \frac{2c}{\pi} \int_0^b \frac{dq}{\sqrt{b^2 - q^2}} = \frac{2c}{\pi} \cdot \frac\pi2 = c . $$
Công thức cho $f(0) = c$. Chứng minh của @thm:abeq-radon chỉ cần trung bình $M$ quanh điểm đang xét, và với tâm thì $M$ chính là $f$ xem như một hàm của $r$. Với hầu khắp $r > 0$, nhận xét sau @pit:abeq-far-lines cho công thức nghịch đảo đối với hàm này. Với điểm 0, phép tính ở trên cho thấy công thức đúng.
2. Phần đó là $\frac{2c}{\pi} \arcsin \frac12 = \frac c3$, tức là một phần ba của giá trị.
3. Hàm này là hiệu của hai hàm như trong câu 1, với các bán kính $b$ và $\varepsilon$. Vậy $F_0(q) = 2c\sqrt{b^2 - q^2} - 2c\sqrt{\varepsilon^2 - q^2}$ với $q \le \varepsilon$, và chỉ có số hạng thứ nhất với $\varepsilon \le q \le b$. Công thức cho $c - c = 0 = f(0)$.
:::

::: solution exr:abeq-moment-test
1. Tâm $a$ ở khoảng cách $|p - a \cdot \theta|$ đến đường thẳng, nên $Rf(\varphi, p) = 2\sqrt{\rho^2 - (p - a \cdot \theta)^2}$ nếu $|p - a \cdot \theta| \le \rho$. Với $p = a \cdot \theta + w$, ta được
$$ \int Rf(\varphi, p) \, dp = 2 \int_{-\rho}^\rho \sqrt{\rho^2 - w^2} \, dw = \pi\rho^2 , \qquad \int p \, Rf(\varphi, p) \, dp = \pi\rho^2 \, a \cdot \theta , $$
vì số hạng chứa $w$ là lẻ. Mặt khác, $\int f = \pi\rho^2$ và $\int x_j f \, dx = \pi\rho^2 a_j$, và $a \cdot \theta = a_1 \cos \varphi + a_2 \sin \varphi$.
2. Khối lượng là $m = \int Rf(0, p) \, dp$, và góc kia phải cho cùng số ấy. Theo @eq:abeq-moments, khối tâm là $\frac1m \big( \int p \, Rf(0, p) \, dp, \int p \, Rf(\frac\pi2, p) \, dp \big)$.
3. Ta có $\int p^2 e^{-\pi p^2} \, dp = \frac{1}{2\pi}$. Vậy các tích phân với $m = 1$ là $\frac{\cos \varphi}{2\pi}$ và $\frac{\cos 3\varphi}{2\pi}$. Tích phân thứ hai không có dạng $a_1 \cos \varphi + a_2 \sin \varphi$, vì $1$, $\cos \varphi$, $\sin \varphi$ và $\cos 3\varphi$ độc lập tuyến tính. Vậy hàm thứ hai không phải là một biến đổi Radon. Hàm thứ nhất là một biến đổi Radon: hàm này ứng với $(1 + x_1) e^{-\pi |x|^2}$. Trên đường thẳng, $x_1 = p \cos \varphi - t \sin \varphi$, và số hạng chứa $t$ là lẻ.
:::

::: solution exr:abeq-parabola
1. Trên một nửa của parabol, $x = 2\sqrt{ay}$ và $x'(y) = \sqrt{\frac ay}$, nên $S'(y) = \sqrt{1 + \frac ay}$. Đặt $y = h \sin^2 \psi$ trong @eq:abeq-descent-sine:
$$ T(h) = \sqrt{\frac{2h}{g}} \int_0^{\pi/2} \sqrt{1 + \frac{a}{h \sin^2 \psi}} \, \sin \psi \, d\psi = \sqrt{\frac2g} \int_0^{\pi/2} \sqrt{h \sin^2 \psi + a} \, d\psi . $$
2. Hàm dưới dấu tích phân tăng theo $h$. Khi $h \to 0$, hàm này tiến tới $\sqrt a$ một cách đều, nên $T(h) \to \sqrt{\frac2g} \cdot \frac\pi2 \sqrt a = \pi \sqrt{\frac{a}{2g}}$. Đường cycloid với $R = \frac a2$ có thời gian này. Với $y$ nhỏ, đường cycloid ấy gần với parabol: theo @eq:abeq-tautochrone-length, độ dài của nó thỏa mãn $S^2 = 8Ry = 4ay$, còn parabol có $x^2 = 4ay$.
3. Ta có $\sqrt{a + h \sin^2 \psi} \approx \sqrt a \, (1 + \frac{h}{2a} \sin^2 \psi)$, và trung bình của $\sin^2 \psi$ là $\frac12$. Vậy $T(h) \approx \pi \sqrt{\frac{a}{2g}} \, (1 + \frac{h}{4a})$. Trong bảng, $a = 2$, và với $h = 0.25$ công thức này cho $1.0030 \cdot 1.03125 = 1.0344$. Bảng có giá trị $1.0337$.
:::

::: solution exr:abeq-cauchy-function
1. Ta có $F(p) = 2 \int_0^\infty \frac{dt}{1 + p^2 + t^2} = \frac{\pi}{\sqrt{1 + p^2}}$.
2. Ta có $F'(p) = -\frac{\pi p}{(1 + p^2)^{3/2}}$. Với $p^2 = r^2 + q^2$, ta có $\frac{p \, dp}{\sqrt{p^2 - r^2}} = dq$. Đặt $c^2 = 1 + r^2$. Vế phải của @eq:abeq-radial-inversion là
$$ \int_0^\infty \frac{dq}{(c^2 + q^2)^{3/2}} = \bigg[ \frac{q}{c^2 \sqrt{c^2 + q^2}} \bigg]_0^\infty = \frac{1}{c^2} = \frac{1}{1 + r^2} . $$
:::

::: solution exr:abeq-residues
1. Cực điểm duy nhất của $(p + it)^{-k}$ nằm tại $t = ip$. Khép kín đường lấy tích phân bằng một nửa đường tròn bán kính $A$ trong nửa mặt phẳng không chứa cực điểm: nửa dưới với $p > 0$, nửa trên với $p < 0$. Tích phân trên đường khép kín này bằng 0. Trên nửa đường tròn, hàm có độ lớn không vượt quá $(A - |p|)^{-k}$, và độ dài là $\pi A$. Vậy phần này tiến tới 0 với $k \ge 2$, và tích phân bằng 0.
2. Ta có $\frac{1}{p + it} = \frac{p - it}{p^2 + t^2}$, và phần lẻ cho 0. Vậy tích phân là $\int_{-L}^L \frac{p \, dt}{p^2 + t^2} = 2 \arctan \frac Lp$, và giới hạn là $\pi$ với $p > 0$ và $-\pi$ với $p < 0$. Bây giờ nửa đường tròn có đóng góp, vì $(A - |p|)^{-1} \pi A$ không tiến tới 0.
3. Hàm $(z - c)^{-k}$ là $z^{-k}$, tịnh tiến đi $c$. Vậy tích phân của hàm này bằng 0 trên mỗi đường thẳng không đi qua $c$. Hàm $\frac{1}{z^2} + \frac{1}{(z - 1)^2}$ có tích phân bằng 0 trên mỗi đường thẳng không đi qua 0 và cũng không đi qua 1.
:::

::: solution exr:abeq-decay
1. Với $r$ lớn, hàm dưới dấu tích phân trong @eq:abeq-radial-transform có độ lớn không vượt quá một bội của $r^{-1 - \varepsilon}$, và ở gần $r = p$ hàm này chỉ có tính kỳ dị $(r - p)^{-1/2}$. Với $p = 0$, hàm này là $f(r)$. Vậy tích phân hội tụ tuyệt đối. Với hàm $H$, ta đổi thứ tự các tích phân. Với $r > p_1$, đặt $m = \min(r, p_2)$. Khi đó
$$ \int_{p_1}^{p_2} |H(p)| \, dp \le \int_{p_1}^\infty |f'(r)| \int_{p_1}^m \frac{2p \, dp}{\sqrt{r^2 - p^2}} \, dr = \int_{p_1}^\infty |f'(r)| \, w(r) \, dr , $$
với $w(r) = 2\sqrt{r^2 - p_1^2} - 2\sqrt{r^2 - m^2}$. Nếu $r \le p_2$, thì $w(r) = 2\sqrt{r^2 - p_1^2} \le 2\sqrt{p_2^2 - p_1^2}$. Nếu $r > p_2$, thì $w$ giảm theo $r$, nên $w$ có cùng cận này. Vì $f'$ khả tích, tích phân là hữu hạn. Từ đó cũng suy ra rằng $H(p)$ tồn tại với hầu khắp $p$. Theo định lý Fubini, $\int_{p_1}^{p_2} H(p) \, dp = \int_{p_1}^\infty f'(r) \, w(r) \, dr$. Đây là giới hạn khi $A \to \infty$ của
$$ \int_{p_1}^A f'(r) \cdot 2\sqrt{r^2 - p_1^2} \, dr - \int_{p_2}^A f'(r) \cdot 2\sqrt{r^2 - p_2^2} \, dr . $$
Lấy tích phân từng phần. Tích phân thứ nhất là $2 f(A) \sqrt{A^2 - p_1^2} - \int_{p_1}^A f(r) \frac{2r}{\sqrt{r^2 - p_1^2}} \, dr$, và tích phân này tiến tới $-F(p_1)$, vì $A f(A) \to 0$. Tương tự, tích phân thứ hai tiến tới $-F(p_2)$. Hiệu là $F(p_2) - F(p_1)$.
2. Đặt $w = p^2$. Với $r > 0$, tích phân là $\frac12 \int_{r^2}^{\rho^2} \frac{dw}{\sqrt{(w - r^2)(\rho^2 - w)}} = \frac12 B(\frac12, \frac12) = \frac\pi2$. Với $r = 0$, tích phân là $\int_0^\rho \frac{dp}{\sqrt{\rho^2 - p^2}} = \frac\pi2$.
3. Theo phần 1, vế phải của @eq:abeq-radial-inversion là
$$ - \frac2\pi \int_r^\infty \frac{p}{\sqrt{p^2 - r^2}} \int_p^\infty \frac{f'(\rho)}{\sqrt{\rho^2 - p^2}} \, d\rho \, dp = - \frac2\pi \int_r^\infty f'(\rho) \int_r^\rho \frac{p \, dp}{\sqrt{(p^2 - r^2)(\rho^2 - p^2)}} \, d\rho . $$
Với $|f'|$ ở vị trí của $f'$, tích phân kép cuối cùng là $\int_r^\infty |f'(\rho)| \, d\rho$, sai khác dấu, và tích phân này hữu hạn. Vậy ta được phép đổi thứ tự. Theo phần 2, kết quả là $-\int_r^\infty f'(\rho) \, d\rho = f(r)$, vì $f(\rho) \to 0$.
4. Đó là hàm Gauss, hàm $\frac{1}{1 + r^2}$ với $\varepsilon = 1$, và cột khí. Đạo hàm của hàm cuối cùng bằng 0 tại $r = 1$, nên hàm này thuộc $C^1$. Vì cùng lý do ấy, các hàm $(1 - r^2)^m$ với $m \ge 2$ cũng thuộc $C^1$. Hàm $1 - r^2$ trên hình tròn có một điểm gãy tại $r = 1$, và hàm của hình tròn có một bước nhảy ở đó. Hai hàm này không thuộc $C^1$.
:::

::: solution exr:abeq-cosine-kernel
1. Đặt $X = t^2$, $Y = s^2$ và $w(Y) = \frac{u(\sqrt Y)}{2\sqrt Y}$. Khi đó $w \in L^1(0, T^2)$, vì $\int |w| \, dY = \int |u| \, ds$. Phương trình trở thành
$$ \int_0^X \frac{k(X, Y)}{\sqrt{X - Y}} \, w(Y) \, dY = f(\sqrt X) , \qquad k(X, Y) = \cos \big( c \sqrt{X - Y} \big) . $$
Chuỗi $\cos(c\sqrt z) = \sum_n \frac{(-1)^n c^{2n} z^n}{(2n)!}$ là một hàm nguyên của $z$. Vậy $k$ và $\partial_1 k$ liên tục, và $k(X, X) = 1$. Theo phần 2 của @thm:abeq-general, có nhiều nhất một nghiệm, và nghiệm tồn tại nếu $f(\sqrt X)$ liên tục tuyệt đối.
2. Đặt $a = c \sqrt{x^2 - s^2}$. Với $t^2 = s^2 + (x^2 - s^2) \sin^2 \psi$, ta được $\sqrt{x^2 - t^2} = \sqrt{x^2 - s^2} \cos \psi$, $\sqrt{t^2 - s^2} = \sqrt{x^2 - s^2} \sin \psi$ và $t \, dt = (x^2 - s^2) \sin \psi \cos \psi \, d\psi$. Vậy tích phân là
$$ \int_0^{\pi/2} \cosh(a \cos \psi) \cos(a \sin \psi) \, d\psi = \int_0^{\pi/2} \operatorname{Re} \cosh \big( a e^{i\psi} \big) \, d\psi . $$
Hàm dưới dấu tích phân không đổi nếu ta thay $\psi$ bằng $-\psi$ hoặc bằng $\pi - \psi$. Vậy tích phân này bằng một phần tư tích phân trên cả đường tròn. Theo tính chất giá trị trung bình của các hàm chỉnh hình, kết quả là $\frac14 \cdot 2\pi \cosh 0 = \frac\pi2$.
3. Nhân @eq:abeq-cosine-kernel với $\frac{t \cosh(c\sqrt{x^2 - t^2})}{\sqrt{x^2 - t^2}}$ và lấy tích phân theo $t$ từ 0 đến $x$. Các thừa số chứa $\cos$ và $\cosh$ bị chặn, và theo trường hợp $c = 0$ của @eq:abeq-cosine-identity, phần còn lại có tích phân hữu hạn khi nhân với $|u|$. Vậy ta được phép đổi thứ tự các tích phân và nhận được
$$ \int_0^x u(s) \, ds = \frac2\pi \int_0^x \frac{t \, \cosh \big( c \sqrt{x^2 - t^2} \big)}{\sqrt{x^2 - t^2}} \, f(t) \, dt . $$
4. Với $f = 1$, đặt $v = \sqrt{x^2 - t^2}$. Vế phải là $\frac2\pi \int_0^x \cosh(cv) \, dv = \frac{2 \sinh cx}{\pi c}$. Vậy $u(x) = \frac2\pi \cosh cx$. Theo phần 1, nghiệm tồn tại, nên đây chính là nghiệm.
:::

::: solution exr:abeq-three-space
1. Các điểm của mặt phẳng là $p\omega + y$ với $y \perp \omega$, và chúng cách điểm 0 một khoảng $r = \sqrt{p^2 + |y|^2}$. Trong tọa độ cực trên mặt phẳng đó, $P(\omega, p) = 2\pi \int_0^\infty h(\sqrt{p^2 + \rho^2}) \, \rho \, d\rho = 2\pi \int_{|p|}^\infty h(r) \, r \, dr$. Với $p > 0$, công thức này cho $\partial_p P = -2\pi p \, h(p)$, nên
$$ h(r) = - \frac{\partial_p P(\omega, r)}{2\pi r} \quad (r > 0) , \qquad h(0) = - \frac{1}{2\pi} \, \partial_p^2 P(\omega, 0) . $$
2. Ta viết $\tau$ cho tần số. Như trong @eq:abeq-slice, định lý Fubini cho $\int P(\omega, p) \, e^{-2\pi i p \tau} \, dp = \hat f(\tau\omega)$. Trước hết ta chỉ ra rằng $\hat f$ khả tích. Các hàm $f$ và $\Delta f$ liên tục và có giá compact, nên chúng thuộc $L^2$, và $(1 + 4\pi^2 |\xi|^2) \hat f(\xi)$ là biến đổi Fourier của $f - \Delta f$. Theo bất đẳng thức Cauchy-Schwarz, $\int |\hat f| \le \lVert f - \Delta f \rVert_2 \, \big( \int (1 + 4\pi^2 |\xi|^2)^{-2} \, d\xi \big)^{1/2}$. Trong $\mathbb{R}^3$, tích phân cuối cùng là hữu hạn. Theo công thức nghịch đảo (@thm:ftr-inversion) và tọa độ cực (@thm:cvar-polar),
$$ f(x) = \int_{S^2} \int_0^\infty \hat f(\tau\omega) \, e^{2\pi i \tau x \cdot \omega} \, \tau^2 \, d\tau \, d\sigma(\omega) = \frac12 \int_{S^2} \int_{-\infty}^\infty \tau^2 \hat f(\tau\omega) \, e^{2\pi i \tau x \cdot \omega} \, d\tau \, d\sigma(\omega) . $$
Dạng thứ hai đúng, vì $(\tau, \omega)$ và $(-\tau, -\omega)$ cho cùng một điểm. Hàm $P(\omega, \cdot)$ thuộc $C^2$ và có giá compact, vì ta được phép lấy đạo hàm dưới dấu tích phân. Hai lần tích phân từng phần cho thấy $\partial_p^2 P$ có biến đổi Fourier $-4\pi^2 \tau^2 \hat f(\tau\omega)$. Với hầu khắp $\omega$, biến đổi này khả tích theo $\tau$, và khi đó tích phân bên trong là $-\frac{1}{4\pi^2} \partial_p^2 P(\omega, x \cdot \omega)$ theo công thức nghịch đảo. Đẳng thức này đúng tại mọi điểm, vì $\partial_p^2 P$ liên tục theo $p$. Từ đó có @eq:abeq-three-space. Kiểm tra hằng số với $f = e^{-\pi |x|^2}$ và $x = 0$: ở đây $P = e^{-\pi p^2}$, $\partial_p^2 P(\omega, 0) = -2\pi$, và $\frac{1}{8\pi^2} \cdot 4\pi \cdot 2\pi = 1$.
3. Chỉ các mặt phẳng đi qua $x$ và các mặt phẳng ở gần $x$, vì một đạo hàm cấp hai chỉ cần các giá trị ở gần chỗ đang xét. Trong mặt phẳng, @eq:abeq-radon cần mọi đường thẳng. Vậy bài toán trong $\mathbb{R}^3$ với các mặt phẳng đơn giản hơn bài toán trong $\mathbb{R}^2$ với các đường thẳng.
:::

::: solution exr:abeq-step
Đặt $\beta = 1 - \alpha$ và $v = Au$. Với $0 < t < t + h < 1$, hiệu $v(t + h) - v(t)$ là tổng của
$$ \begin{aligned} & \int_t^{t + h} \frac{k(t + h, s) \, u(s)}{(t + h - s)^\alpha} \, ds , \qquad \int_0^t \frac{k(t + h, s) - k(t, s)}{(t + h - s)^\alpha} \, u(s) \, ds , \\ & \int_0^t k(t, s) \Big( \frac{1}{(t + h - s)^\alpha} - \frac{1}{(t - s)^\alpha} \Big) u(s) \, ds . \end{aligned} $$
Kéo dài $|u|$ bằng 0. Khi đó mỗi số hạng có độ lớn không vượt quá một tích chập của $|u|$ với một hàm không âm. Tích phân của ba hàm này lần lượt không vượt quá
$$ \begin{aligned} & M \int_0^h x^{-\alpha} \, dx = \frac{M h^\beta}{\beta} , \qquad M_1 h \int_0^1 x^{-\alpha} \, dx = \frac{M_1 h}{\beta} \le \frac{M_1 h^\beta}{\beta} , \\ & M \int_0^\infty \big( x^{-\alpha} - (x + h)^{-\alpha} \big) \, dx = \frac{M h^\beta}{\beta} . \end{aligned} $$
Trong cận thứ hai, $t + h - s < 1$, còn cận thứ ba lấy từ chứng minh của @prop:abeq-smoothing. Theo bất đẳng thức Young,
$$ \Big( \int_0^{1 - h} |v(t + h) - v(t)|^2 \, dt \Big)^{1/2} \le C_0 h^\beta \lVert u \rVert_2 , \qquad C_0 = \frac{2M + M_1}{\beta} . $$
Đây là @eq:abeq-square-modulus với một hằng số khác. Chứng minh cận trên trong @thm:abeq-singular-values không dùng thêm điều gì khác về $J^\beta$. Vậy $\lVert A - P_N A \rVert \le C_0 N^{-\beta}$. Do đó $A$ là một giới hạn của các toán tử hạng hữu hạn, và $A$ compact. Với $n \ge 2$, lấy $N = n - 1 \ge \frac n2$, và ta được $s_n(A) \le 2^\beta C_0 \, n^{-\beta}$. Với $n = 1$, bất đẳng thức Young cho $s_1(A) = \lVert A \rVert \le \frac M\beta \le C_0$. Vậy $C = 2^{1 - \alpha} \, \frac{2M + M_1}{1 - \alpha}$ là đủ lớn, và $n^{-\beta} = n^{\alpha - 1}$.
:::

::: solution exr:abeq-convex
1. Nếu $K$ rỗng, thì khẳng định là rõ ràng. Nếu $K$ khác rỗng, gọi $y$ là điểm của $K$ gần $x$ nhất, đặt $\nu = \frac{x - y}{|x - y|}$ và $e = \frac12 |x - y| > 0$. Với $z \in K$, đoạn thẳng từ $y$ đến $z$ là tập con của $K$. Không điểm nào của đoạn này gần $x$ hơn $y$, nên $\nu \cdot (z - y) \le 0$. Gọi $d$ là giá trị lớn nhất của $|z - y|$ trên $K$, cho $R > e$, và lấy hình tròn đóng bán kính $R$ tâm $m = y - (R - e)\nu$. Với $z \in K$,
$$ |z - m|^2 = |z - y|^2 + 2(R - e) \, \nu \cdot (z - y) + (R - e)^2 \le d^2 + (R - e)^2 , $$
và số này không vượt quá $R^2$ nếu $d^2 + e^2 \le 2Re$. Vậy với $R$ lớn, hình tròn chứa $K$. Điểm $x = y + 2e\nu$ ở khoảng cách $R + e$ đến $m$, nên không thuộc hình tròn.
2. Cho $x \notin K$, và lấy một hình tròn $D$ từ phần 1 với tâm $m$ và bán kính $R$. Một đường thẳng không cắt $D$ thì cũng không cắt $K$, nên tích phân trên đường thẳng đó bằng 0. Hàm $f(\cdot + m)$ liên tục và có giá compact, và tích phân của hàm này bằng 0 trên mỗi đường thẳng không cắt hình tròn đóng $|x| \le R$. Theo @thm:abeq-support, hàm này bằng 0 ở ngoài hình tròn ấy. Vậy $f(x) = 0$.
3. Cho $\eta$ là một hàm làm trơn trên $\mathbb{R}^2$ (@def:lsp-mollifier) và đặt $\eta_\varepsilon(y) = \varepsilon^{-2} \eta(\frac y\varepsilon)$. Vậy $\eta_\varepsilon \ge 0$ liên tục và có tích phân 1, và $\eta_\varepsilon(y) = 0$ với $|y| > \varepsilon$. Khi đó $f_\varepsilon = f * \eta_\varepsilon$ liên tục và có giá compact, và theo định lý Fubini,
$$ Rf_\varepsilon(\varphi, p) = \int_{\mathbb{R}^2} \eta_\varepsilon(y) \, Rf(\varphi, p - y \cdot \theta) \, dy $$
với mỗi $\varphi$ và hầu khắp $p$. Tập $K_\varepsilon$ gồm các điểm ở khoảng cách không quá $\varepsilon$ đến $K$ là một tập lồi và compact. Nếu một đường thẳng không cắt $K_\varepsilon$, thì các đường thẳng song song với nó ở khoảng cách không quá $\varepsilon$ không cắt $K$. Với hầu khắp $\varphi$, ta có $Rf(\varphi, p') = 0$ với hầu khắp $p'$ mà đường thẳng tương ứng không cắt $K$. Với một góc $\varphi$ như vậy, tích phân bằng 0 với hầu khắp $p$ mà đường thẳng $(\varphi, p)$ không cắt $K_\varepsilon$. Các đường thẳng không cắt $K_\varepsilon$ tạo thành một tập mở các cặp $(\varphi, p)$, và $Rf_\varepsilon$ liên tục. Vậy $Rf_\varepsilon = 0$ trên toàn bộ tập này. Theo phần 2, $f_\varepsilon = 0$ ở ngoài $K_\varepsilon$. Khi $\varepsilon \to 0$, ta có $f_\varepsilon \to f$ trong $L^1$ (@prop:lsp-mollify), và mỗi điểm ở ngoài $K$ thì ở ngoài $K_\varepsilon$ với $\varepsilon$ nhỏ. Vậy $f = 0$ hầu khắp nơi ở ngoài $K$.
4. Câu trả lời là “không”. Cho $K$ là đường tròn $|x| = 1$, và cho $f$ liên tục với $f \ne 0$ chỉ khi $|x| < 1$. Một đường thẳng không cắt $K$ thì nằm ngoài hình tròn, nên tích phân trên đường thẳng đó bằng 0. Nhưng $f$ có những giá trị khác 0 ở ngoài $K$, vì các điểm với $|x| < 1$ không thuộc $K$.
:::

::: solution exr:abeq-phantom
1. Phantom này là tổng của ba hình tròn: bán kính 1 với giá trị 1, bán kính 0.9 với giá trị $-0.6$, và bán kính 0.35 với giá trị 0.3. Với quy ước $\sqrt w = 0$ khi $w < 0$,
$$ F(p) = 2\sqrt{1 - p^2} - 1.2 \sqrt{0.81 - p^2} + 0.6 \sqrt{0.1225 - p^2} . $$
2. Chương trình cho các số sau. Giá trị tại $r = 0.6$ là giá trị của vành chứa bán kính này.

| $n$ | 32 | 64 | 128 |
| --- | --- | --- | --- |
| căn của sai số bình phương trung bình | 0.0269 | 0.0297 | 0.0245 |
| sai số lớn nhất | 0.1324 | 0.1888 | 0.2679 |
| điểm giữa của vành có sai số lớn nhất | 0.3594 | 0.3516 | 0.9023 |
| giá trị ở tâm (chính xác là 0.7) | 0.6984 | 0.6995 | 0.7000 |
| giá trị tại $r = 0.6$ (chính xác là 0.4) | 0.4012 | 0.4007 | 0.4003 |

3. Vành có sai số lớn nhất chứa một bước nhảy của $f$, tại bán kính 0.35 hoặc 0.9. Trong một vành như vậy, $f$ có hai giá trị, và chương trình cho một số nằm giữa hai giá trị đó. Tại điểm giữa, $f$ có một trong hai giá trị, nên còn lại một sai số cỡ một phần của bước nhảy. Sai số này lớn đến đâu là tùy vào vị trí của bước nhảy trong vành, và vị trí này thay đổi theo $n$. Giả sử bước nhảy có độ lớn $d$ và nằm cách mép trong của vành một khoảng bằng $x$ lần bề rộng của vành. Đường thẳng ở mép trong có một dây cung trong vành này, và khoảng $\sqrt x$ lần độ dài của dây cung ấy nằm trước bước nhảy. Vậy sai số tại điểm giữa vào khoảng $d\sqrt x$ với $x < \frac12$ và $d(1 - \sqrt x)$ với $x > \frac12$. Với $n = 32$ và $n = 64$, sai số lớn nhất nằm tại bán kính 0.35, với $d = 0.3$ và lần lượt $x = 0.2$ và $x = 0.4$. Với $n = 128$, sai số lớn nhất nằm tại 0.9, với $d = 0.6$ và $x = 0.2$. Từ đó có 0.134, 0.190 và 0.268. Vậy một $n$ lớn hơn thậm chí có thể cho một sai số lớn hơn. Nếu $n$ là một bội của 20, thì cả hai bước nhảy đều nằm giữa hai vành, và chương trình cho kết quả chính xác, chỉ sai khác do làm tròn. Ở xa các bước nhảy, các giá trị là tốt. Chỉ có một ít vành xấu, nên căn của sai số bình phương trung bình nhỏ hơn nhiều so với sai số lớn nhất.
:::

::: solution exr:abeq-lean
Trong Mathlib, tích phân với các số mũ phức là `Complex.betaIntegral`. Định lý `Complex.Gamma_mul_Gamma_eq_betaIntegral` cho $1 - \alpha$ và $\alpha$ có thừa số $\Gamma(1) = 1$, và `Complex.Gamma_mul_Gamma_one_sub` cho vế phải. Phần còn lại là bước chuyển từ lũy thừa phức sang lũy thừa thực, tức là `Complex.ofReal_cpow` với cơ số không âm.

```lean
import Mathlib.Analysis.SpecialFunctions.Gamma.Beta

open Real

theorem abel_beta (α : ℝ) (h0 : 0 < α) (h1 : α < 1) :
    ∫ τ in (0 : ℝ)..1, τ ^ (-α) * (1 - τ) ^ (α - 1) = π / sin (π * α) := by
  have hs : 0 < ((1 - α : ℝ) : ℂ).re := by
    rw [Complex.ofReal_re]; linarith
  have ht : 0 < ((α : ℝ) : ℂ).re := by
    rw [Complex.ofReal_re]; exact h0
  have key := Complex.Gamma_mul_Gamma_eq_betaIntegral hs ht
  have h2 : ((1 - α : ℝ) : ℂ) + (α : ℂ) = 1 := by push_cast; ring
  rw [h2, Complex.Gamma_one, one_mul, Complex.ofReal_sub, Complex.ofReal_one,
    mul_comm, Complex.Gamma_mul_Gamma_one_sub] at key
  have h3 : Complex.betaIntegral (1 - (α : ℂ)) α =
      ((∫ τ in (0 : ℝ)..1, τ ^ (-α) * (1 - τ) ^ (α - 1) : ℝ) : ℂ) := by
    rw [Complex.betaIntegral, ← intervalIntegral.integral_ofReal]
    refine intervalIntegral.integral_congr fun τ hτ => ?_
    rw [Set.uIcc_of_le zero_le_one] at hτ
    have h4 : (0 : ℝ) ≤ 1 - τ := by linarith [hτ.2]
    simp only [Complex.ofReal_mul, Complex.ofReal_cpow hτ.1, Complex.ofReal_cpow h4]
    push_cast
    ring_nf
  rw [h3] at key
  exact_mod_cast key.symm
```
:::
