---
title: "Lời giải"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/solutions.md
source_hash: "de92faa9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:melh-opening
1. Thặng dư của $\Gamma$ tại $-5$ là $-\frac{1}{120}$. Vậy số hạng này là $-\frac{1}{120} \cdot \frac{1}{252^2} \, x^5 = -\frac{x^5}{7620480}$.
2. Ta được $D(x) = \sum_{n \ge 1} e^{-nx} = \frac{1}{e^x - 1} = \frac1x - \frac12 + \frac{x}{12} + O(x^3)$. Các thặng dư của $\Gamma(s) \zeta(s) x^{-s}$ tại $1$, $0$ và $-1$ là $\frac1x$, $\zeta(0) = -\frac12$ và $-\zeta(-1) \, x = \frac{x}{12}$.
:::

::: answer chk:melh-transform
1. Hàm thứ nhất xấp xỉ $x^2$ tại 0 và xấp xỉ $x^{-3}$ tại $\infty$, nên dải là $-2 < \operatorname{Re} s < 3$. Hàm thứ hai nhỏ hơn mọi lũy thừa tại 0 và tiến tới 1 tại $\infty$, nên dải là $\operatorname{Re} s < 0$.
2. Theo quy tắc cho $f(\frac1x)$, biến đổi là $\Gamma(-s)$ với $\operatorname{Re} s < 0$.
3. Quy tắc thứ nhất với $c = 1$ cho $\Gamma(s + 1)$. Đối với cách thứ hai, ta viết $x e^{-x} = -x f'(x)$ với $f(x) = e^{-x}$, và ta được $s \, \Gamma(s)$. Đó là cùng một hàm.
:::

::: answer chk:melh-inversion
1. Trên $\operatorname{Re} s = \frac12$, đó là $\frac{1}{1 + x}$, còn trên $\operatorname{Re} s = -\frac12$, đó là $-\frac{x}{1 + x}$, theo @pit:melh-strip.
2. Đối với @thm:melh-parseval, ta cần $x^{2c-1} (1 + x)^{-2}$ khả tích, tức là $2c - 1 > -1$ và $2c - 3 < -1$. Vậy $0 < c < 1$. Điều kiện thứ nhất của @thm:melh-inversion đúng với cùng các $c$ ấy, tức là các $c$ của dải cơ bản.
3. Hàm này không liên tục, và $\frac1s$ không khả tích trên một đường thẳng đứng. Công thức Parseval vẫn đúng. Với $c = 1$, công thức này nói rằng $\int_0^1 x \, dx = \frac{1}{2\pi} \int_{-\infty}^\infty \frac{dt}{1 + t^2}$, và cả hai vế đều là $\frac12$.
:::

::: answer chk:melh-poles
1. Ta dùng @eq:melh-dictionary với $M = 1$. Có một cực điểm đơn tại $s = 1$ với phần chính $\frac{2}{s - 1}$. Tại $s = 0$ có một cực điểm kép với phần chính $\frac{3}{s^2} + \frac5s$.
2. Ở gần $s = 0$ ta có $\frac{\Gamma(s)}{s} = \frac{1}{s^2} - \frac{\gamma}{s} + O(1)$, nên thặng dư của $\frac{\Gamma(s)}{s} x^{-s}$ là $-\ln x - \gamma$. Tại $s = -1$, thặng dư là $\frac{-1}{-1} \, x = x$. Vậy $f(x) = -\ln x - \gamma + x + O(x^{3/2})$. Cực điểm tiếp theo là tại $-2$, nên sai số thậm chí là $O(x^2)$.
3. Quy tắc với $p = 2$ cho $\frac12 \Gamma \big( \frac s2 \big)$. Các cực điểm là $0, -2, -4, \dots$, và các cực điểm này cho thấy các lũy thừa $1, x^2, x^4, \dots$ Các lũy thừa lẻ không xuất hiện.
:::

::: answer chk:melh-sums
1. Với $\operatorname{Re} s > 1$, $\sum (-1)^{n-1} n^{-s} = (1 - 2^{1-s}) \, \zeta(s)$, vì các số hạng có $n$ chẵn bị trừ đi hai lần. Vậy $G^*(s) = \Gamma(s) (1 - 2^{1-s}) \zeta(s)$. Tại $s = 1$, thừa số $1 - 2^{1-s}$ bằng 0, và cực điểm không còn. Các cực điểm là $0, -1, -3, -5, \dots$ Ở dạng đóng, $G(x) = \frac{1}{e^x + 1}$, và hàm này không có số hạng $\frac1x$.
2. Biến đổi là $\Gamma(s) \zeta(s) \zeta(s - 1)$ với $\operatorname{Re} s > 2$. Các cực điểm tại 2 và 1 có các thặng dư $\Gamma(2) \zeta(2) = \frac{\pi^2}{6}$ và $\Gamma(1) \zeta(0) = -\frac12$. Tại 0, thặng dư là $\zeta(0) \zeta(-1) = \frac{1}{24}$. Với $n \ge 1$, một trong hai số $-n$ và $-n - 1$ là số chẵn, nên $\zeta(-n) \zeta(-n - 1) = 0$, và không có cực điểm tại $-n$. Các cận cũng như trong chứng minh của @prop:melh-divisors.
3. Số hạng dao động lớn hơn. Số hạng đầu có biên độ $\frac{2}{\ln 10} \big| \Gamma \big( \frac{2\pi i}{\ln 10} \big) \big| = 0.0181$. Điểm $\frac{2\pi i}{\ln 10}$ gần 0 hơn điểm $\frac{2\pi i}{\ln 2}$, và $\Gamma$ giảm dọc theo trục ảo.
:::

::: answer chk:melh-ramanujan
1. Chuỗi là $\sum \frac{(-x)^k}{2k + 1} = \frac{\arctan\sqrt x}{\sqrt x}$. Với mỗi $\delta < \frac12$, hàm $\varphi$ bị chặn trong $\operatorname{Re} s > -\delta$, nên $P = A = 0$. Biến đổi là $\frac{\pi}{(1 - 2s) \sin \pi s}$ với $0 < \operatorname{Re} s < \frac12$.
2. Ta có $|2^{u + iv}| = e^{u \ln 2}$, nên $P = \ln 2$ và $A = 0$. Chuỗi là $\Phi(x) = \frac{1}{1 + 2x}$ với $0 < x < \frac12$. Theo quy tắc cho $f(\lambda x)$, biến đổi của hàm này là $2^{-s} \frac{\pi}{\sin \pi s}$, và đó là $\frac{\pi}{\sin \pi s} \varphi(-s)$.
3. Câu trả lời là “không”. Hàm $\Gamma(1 + u)$ tăng nhanh hơn $e^{Pu}$ với mọi $P$. Chuỗi $\sum k! \, (-x)^k$ không hội tụ với $x > 0$ nào, nên chuỗi này không xác định $\Phi$.
:::

::: answer chk:melh-hankel
1. Vì $J_{1/2}(xy) \, x = \sqrt{\frac{2}{\pi y}} \, \sqrt x \, \sin xy$, ta được $\sqrt y \, \mathcal{H}_{1/2} f(y) = \sqrt{\frac2\pi} \int_0^\infty \sqrt x \, f(x) \sin(xy) \, dx$. Với $\nu = -\frac12$, sin trở thành côsin. Đó là biến đổi sin và biến đổi côsin của $\sqrt x \, f(x)$.
2. Với $x = \frac va$ ta được $\mathcal{H}_\nu f_a(y) = \frac{1}{a^2} \mathcal{H}_\nu f \big( \frac ya \big)$.
3. Hàm này là $\phi_1$ với $\nu = 0$. Vậy biến đổi là $-e^{-y^2/2} (1 - y^2)$.
:::

::: answer chk:melh-uses
1. Ta lấy đạo hàm của @eq:melh-lipschitz theo $a$ và đổi dấu: $\int_0^\infty x \, e^{-ax} J_0(bx) \, dx = \frac{a}{(a^2 + b^2)^{3/2}}$. Với $a = 3$ và $b = 4$, giá trị này là $\frac{3}{125}$.
2. Không áp dụng được định lý, vì $\int_0^\infty |f|^2 x \, dx = \int_0^\infty \frac{e^{-2ax}}{x} \, dx = \infty$. Vế kia là $\int_0^\infty \frac{y}{a^2 + y^2} \, dy = \infty$. Vậy đẳng thức chỉ nói rằng $\infty = \infty$.
3. Giá trị thứ nhất là $\arcsin \frac12 = \frac\pi6$. Trong tích phân thứ hai, ta đặt $t = bx$ và được @eq:melh-disc với $r = \frac1b$. Vậy giá trị là $\frac\pi2$ khi và chỉ khi $b \ge 1$.
:::

::: answer chk:melh-computing
1. Trên đường thẳng $\operatorname{Re} s = \frac12$ ta có $f^* \big( \frac12 + i\tau \big) = \frac{\pi}{\cosh \pi\tau}$. Vậy sai số là $2 \sum_{m \ge 1} \frac{\pi}{\cosh(2\pi^2 m/h)}$, và số hạng đầu của tổng này là khoảng $4\pi \, e^{-2\pi^2/h}$. Kết quả này phù hợp với @eq:melh-trapezoid-error, vì $f$ chỉnh hình với $|{\operatorname{Arg} z}| < \pi$, và cận đúng với mỗi $\alpha < \pi$.
2. Nhân phụ thuộc vào $u + w$, và trong $b_m$ chỉ có tổng $u_0 + w_0$. Với một $w_0$ khác, ta được biến đổi tại các điểm $y$ khác. Các số $b_m$ thay đổi, còn khối lượng tính toán giữ nguyên.
3. Câu trả lời là “không”. Hàm chỉ thị có một bước nhảy tại $x = 1$, nên hàm này không phải là hạn chế của một hàm chỉnh hình trong một hình quạt. Sai số có cấp $h$, và không nhỏ theo hàm mũ.
:::

::: answer chk:melh-link-dirichlet-series
1. Ở đây $\Lambda = \zeta$. Cực điểm tại 1 cho $x$, và cực điểm tại 0 cho $\zeta(0) = -\frac12$. Với $x$ không phải là số nguyên, tổng trừ đi $x$ là $\lfloor x \rfloor - x$, và giá trị trung bình của hiệu này trên một chu kỳ là $-\frac12$. Vậy cực điểm thứ hai cho giá trị trung bình của sai số.
2. Ta được $g^*(s) = \frac1s - \frac{1}{s + 1} = \frac{1}{s(s + 1)}$ với $\operatorname{Re} s > 0$. Hàm này khả tích trên đường thẳng $\operatorname{Re} s = c$, và $\Lambda$ bị chặn ở đó. Tổng liên tục theo phần 2 của @thm:melh-harmonic. Vậy @thm:melh-inversion áp dụng được, và $\sum_{n < x} a_n \big( 1 - \frac nx \big) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \Lambda(s) \, \frac{x^s}{s(s + 1)} \, ds$.
:::

## Bài tập

::: solution exr:melh-two
1. Tích phân $\int_0^\infty e^{-x} x^{s-1} \, dx$ là tích phân Euler của $\Gamma(s)$. Tích phân này hội tụ tuyệt đối khi và chỉ khi $\operatorname{Re} s > 0$, vì $e^{-x}$ xấp xỉ 1 ở gần 0 và nhỏ tại $\infty$.
2. Với $u = \frac{x}{1 + x}$ ta có $x = \frac{u}{1 - u}$, $\frac{1}{1 + x} = 1 - u$ và $dx = \frac{du}{(1 - u)^2}$. Vậy tích phân là $\int_0^1 u^{s-1} (1 - u)^{-s} \, du = B(s, 1 - s)$, và hội tụ tuyệt đối khi và chỉ khi $0 < \operatorname{Re} s < 1$. Theo @prop:gz-beta-gamma và @thm:gz-reflection, tích phân này là $\Gamma(s) \, \Gamma(1 - s) = \frac{\pi}{\sin \pi s}$.
:::

::: solution exr:melh-rules
1. Với $y = \lambda x$ ta có $\frac{dx}{x} = \frac{dy}{y}$ và $x^s = \lambda^{-s} y^s$, nên biến đổi là $\lambda^{-s} f^*(s)$ với cùng dải ấy. Với $y = x^p$ ta có $\frac{dx}{x} = \frac{1}{|p|} \frac{dy}{y}$ như các độ đo trên $(0, \infty)$, và $x^s = y^{s/p}$. Vậy biến đổi là $\frac{1}{|p|} f^* \big( \frac sp \big)$. Dải được cho bởi $a < \operatorname{Re} \frac sp < b$. Đó là $pa < \operatorname{Re} s < pb$ với $p > 0$ và $pb < \operatorname{Re} s < pa$ với $p < 0$.
2. Với $p = \frac12$, biến đổi là $2 \, \Gamma(2s)$ với $\operatorname{Re} s > 0$. Tích phân cần tìm là giá trị của biến đổi tại $s = 3$, tức là $2 \, \Gamma(6) = 240$.
:::

::: solution exr:melh-strip
1. Đặt $g_0(x) = e^{-x} - 1$. Hàm này xấp xỉ $-x$ tại 0 và xấp xỉ $-1$ tại $\infty$, nên dải là $-1 < \operatorname{Re} s < 0$. Hàm $x g_0'(x) = -x e^{-x}$ có biến đổi $-\Gamma(s + 1)$. Theo quy tắc cho $x f'(x)$, ta có $-s \, g_0^*(s) = -\Gamma(s + 1)$, nên $g_0^*(s) = \Gamma(s)$.
2. Ở gần 0, hàm $g_N$ xấp xỉ $\frac{(-x)^{N+1}}{(N + 1)!}$, còn ở gần $\infty$, hàm này xấp xỉ $-\frac{(-x)^N}{N!}$. Vậy dải là $-N - 1 < \operatorname{Re} s < -N$. Cho $N \ge 1$. Ta có $g_N' = -g_{N-1}$. Với $s$ trong dải này, $s + 1$ thuộc dải của $g_{N-1}$, và quy tắc cho $-s \, g_N^*(s) = -g_{N-1}^*(s + 1)$. Bằng quy nạp, vế phải là $-\Gamma(s + 1)$, và $g_N^*(s) = \Gamma(s)$.
3. Đường thẳng này nằm trong dải của $g_2$, và $\Gamma$ khả tích trên đó. Theo @thm:melh-inversion, hàm cần tìm là $g_2(x) = e^{-x} - 1 + x - \frac{x^2}{2}$.
:::

::: solution exr:melh-indicator
1. Ta có $f^*(s) = \int_0^1 x^{s-1} \, dx = \frac1s$ với $\operatorname{Re} s > 0$. Đối với hàm thứ hai, biến đổi là $\frac{\beta^s - \alpha^s}{s}$, và dải là cả mặt phẳng.
2. Tại $s = 0$ tử số cũng bằng 0, nên điểm kỳ dị bỏ được, và giá trị tại đó là $\ln \frac\beta\alpha$. Hàm thứ hai bằng 0 ở gần 0. Theo @eq:melh-dictionary, một cực điểm tại 0 cần một số hạng hằng trong khai triển tại 0.
3. Theo quy tắc cho tích, đó là $\int_0^\infty f(y) \, f \big( \frac xy \big) \, \frac{dy}{y}$. Với $x < 1$, hàm dưới dấu tích phân là $\frac1y$ với $x \le y \le 1$ và bằng 0 ở những chỗ khác. Vậy hàm cần tìm là $-\ln x$ với $0 < x < 1$ và 0 với $x \ge 1$. Kết quả này phù hợp với @eq:melh-term-integral.
:::

::: solution exr:melh-log
1. Vì $\ln(1 + x)$ xấp xỉ $x$ tại 0 và tăng chậm hơn mỗi lũy thừa $x^\varepsilon$ tại $\infty$, tích phân hội tụ với $-1 < \operatorname{Re} s < 0$. Hàm $x f'(x) = \frac{x}{1 + x}$ có biến đổi $-\frac{\pi}{\sin \pi s}$ trong cùng dải ấy, theo @pit:melh-strip. Quy tắc cho $x f'(x)$ dẫn đến $-s f^*(s) = -\frac{\pi}{\sin \pi s}$.
2. Đối với $f(x) = \arctan x$, dải vẫn là $-1 < \operatorname{Re} s < 0$. Biến đổi của hàm $x f'(x) = \frac{x}{1 + x^2}$ là biến đổi của $\frac{1}{1 + x^2}$ lấy tại $s + 1$, tức là $\frac{\pi}{2 \sin(\pi(s + 1)/2)} = \frac{\pi}{2 \cos(\pi s/2)}$. Vậy $f^*(s) = -\frac{\pi}{2s \cos(\pi s/2)}$.
3. Đó là các cực điểm ở bên phải của dải, tại $0, 1, 2, \dots$ đối với lôgarit và tại $0, 1, 3, 5, \dots$ đối với $\arctan$. Mỗi số hạng là số đối của thặng dư của $f^*(s) x^{-s}$. Đối với lôgarit, cực điểm tại 0 là cực điểm kép, với phần chính $\frac{1}{s^2}$, và cho $\ln x$. Tại 1, thặng dư của $f^*$ là $-1$, và thặng dư này cho $\frac1x$. Vậy $\ln(1 + x) = \ln x + \frac1x + \cdots$ Đối với $\arctan$, các thặng dư của $f^*$ là $-\frac\pi2$ tại 0 và $1$ tại 1, nên $\arctan x = \frac\pi2 - \frac1x + \cdots$
:::

::: solution exr:melh-weighted
Trong @thm:melh-harmonic ta lấy $g(x) = e^{-x}$, $\lambda_n = n$ và $\mu_n = n^2$. Khi đó $G^*(s) = \Gamma(s) \, \zeta(2s - 1)$ với $\operatorname{Re} s > 1$. Thừa số $\zeta(2s - 1)$ có một cực điểm tại $s = 1$ với thặng dư $\frac12$, và cực điểm này cho $\frac{1}{2x}$. Tại $s = -n$, thặng dư của $\Gamma$ là $\frac{(-1)^n}{n!}$, nên số hạng tương ứng là $\frac{(-1)^n}{n!} \, \zeta(-2n - 1) \, x^n$. Với $\zeta(-1) = -\frac{1}{12}$, $\zeta(-3) = \frac{1}{120}$ và $\zeta(-5) = -\frac{1}{252}$, các số hạng là $-\frac{1}{12}$, $-\frac{x}{120}$ và $-\frac{x^2}{504}$. Số hạng cuối là số hạng tiếp theo cần tìm. Các điều kiện của @thm:melh-converse đúng theo @eq:melh-zeta-bound và @cor:eums-vertical, như đối với @prop:melh-divisors.

Các giá trị $\zeta(-2n - 1) = -\frac{B_{2n+2}}{2n + 2}$ luôn khác 0, nên mỗi cực điểm của $\Gamma$ đều cho một số hạng. Trong @ex:melh-theta, các giá trị là $\zeta(-2n)$, và các giá trị ấy bằng 0 với $n \ge 1$.
:::

::: solution exr:melh-beta
Hàm dưới dấu tích phân bằng 0 với $y \le x$. Với $y > x$ ta có $y^b \big( 1 - \frac xy \big)^{b-1} \frac1y = (y - x)^{b-1}$. Vậy tích là
$$ \int_x^\infty e^{-y} (y - x)^{b-1} \, dy = e^{-x} \int_0^\infty e^{-v} v^{b-1} \, dv = \Gamma(b) \, e^{-x} . $$
Cho $\operatorname{Re} s > 0$. Các biến đổi $f^*(s) = \Gamma(s + b)$ và $g^*(s) = \int_0^1 x^{s-1} (1 - x)^{b-1} \, dx = B(s, b)$ hội tụ tuyệt đối. Quy tắc cho tích dẫn đến $\Gamma(s + b) \, B(s, b) = \Gamma(b) \, \Gamma(s)$.
:::

::: solution exr:melh-self
1. Theo @eq:frob-bessel-derivative, đạo hàm của $y^{-\nu} J_\nu(xy)$ theo $y$ là $-x \, y^{-\nu} J_{\nu+1}(xy)$. Với $y$ trong một khoảng compact, môđun của hàm dưới dấu tích phân không vượt quá một hàm khả tích cố định, theo @eq:melh-bessel-bound cho cấp $\nu + 1$. Vậy ta có thể lấy đạo hàm dưới dấu tích phân:
$$ \big( y^{-\nu} F(y) \big)' = -y^{-\nu} \int_0^\infty x^{\nu+1} J_{\nu+1}(xy) \cdot x e^{-x^2/2} \, dx . $$
   Ta lấy tích phân từng phần với $x e^{-x^2/2} = -\big( e^{-x^2/2} \big)'$. Các số hạng biên bằng 0. Vì đạo hàm của $x^{\nu+1} J_{\nu+1}(xy)$ là $y \, x^{\nu+1} J_\nu(xy)$, tích phân cuối cùng là $y \, F(y)$. Đó là phương trình cần chứng minh.

   Do đó $y^{-\nu} F(y) = K e^{-y^2/2}$ với một hằng số $K$. Cho $y \to 0+$. Khi đó $y^{-\nu} J_\nu(xy) \to \frac{(x/2)^\nu}{\Gamma(\nu + 1)}$, và theo định lý hội tụ bị trội, $K = \frac{2^{-\nu}}{\Gamma(\nu + 1)} \int_0^\infty x^{2\nu + 1} e^{-x^2/2} \, dx = 1$. Vậy $F(y) = y^\nu e^{-y^2/2}$.
2. Với $x = \frac{v}{\sqrt p}$, biến đổi là $p^{-\nu/2 - 1} \, F \big( \frac{y}{\sqrt p} \big) = p^{-\nu-1} \, y^\nu \, e^{-y^2/(2p)}$.
:::

::: solution exr:melh-bessel
1. Ta có $\int_0^\infty x^{\nu+1} e^{-px^2/2} J_\nu(x) \, dx = p^{-\nu-1} e^{-1/(2p)}$. Đặt $w = 1 + \frac{\nu - s}{2}$. Phần thực của $w$ dương, vì $\operatorname{Re} s < \frac12$ và $\nu > -1$. Ta nhân với $p^{w-1}$ và lấy tích phân theo $p$. Ở vế trái, $\int_0^\infty p^{w-1} e^{-px^2/2} \, dp = \Gamma(w) \, 2^w x^{-2w}$, và $\nu + 1 - 2w = s - 1$. Vậy vế trái là $2^w \, \Gamma(w) \int_0^\infty x^{s-1} J_\nu(x) \, dx$.

   Theo @thm:fub-fubini, ta được phép đổi thứ tự lấy tích phân nếu $x^{s-1} J_\nu(x)$ khả tích. Ở gần 0, hàm này là $O(x^{\operatorname{Re} s + \nu - 1})$ theo @eq:melh-bessel-bound, và ở gần $\infty$, hàm này là $O(x^{\operatorname{Re} s - 3/2})$ theo @eq:bsfn-leading. Vậy hàm này khả tích với $-\nu < \operatorname{Re} s < \frac12$.

   Ở vế phải, ta đặt $q = \frac{1}{2p}$ và được $\int_0^\infty p^{w-\nu-2} e^{-1/(2p)} \, dp = 2^{\nu+1-w} \int_0^\infty q^{\nu-w} e^{-q} \, dq = 2^{\nu+1-w} \, \Gamma \big( \frac{\nu + s}{2} \big)$. Ta chia cho $2^w \, \Gamma(w)$. Số mũ của 2 là $\nu + 1 - 2w = s - 1$, và ta được @eq:melh-bessel-transform.
2. Cho $-\nu < \operatorname{Re} s < \frac32$. Ta viết $x^{s-1} J_\nu = x^{s-\nu-2} \cdot x^{\nu+1} J_\nu$ và lấy tích phân từng phần. Số hạng biên tại 0 bằng 0, vì $x^{s-1} J_{\nu+1}(x) = O(x^{\operatorname{Re} s + \nu})$. Vậy
$$ \int_0^R x^{s-1} J_\nu(x) \, dx = R^{s-1} J_{\nu+1}(R) + (\nu + 2 - s) \int_0^R x^{s-2} J_{\nu+1}(x) \, dx . $$
   Số hạng thứ nhất tiến tới 0 khi $R \to \infty$, vì $\operatorname{Re} s < \frac32$. Đối với số hạng thứ hai, ta dùng phần 1 với $\nu + 1$ và $s - 1$. Dải của phần 1 khi đó là $-\nu - 1 < \operatorname{Re} s - 1 < \frac12$, đúng như ta cần. Với $z = 1 + \frac{\nu - s}{2}$, giới hạn là
$$ 2z \cdot 2^{s-2} \, \frac{\Gamma\big( \frac{\nu + s}{2} \big)}{\Gamma(1 + z)} = 2^{s-1} \, \frac{\Gamma\big( \frac{\nu + s}{2} \big)}{\Gamma(z)} . $$
3. Vì $x J_0 = (x J_1)'$, tích phân từng phần cho
$$ \int_0^\infty e^{-\delta x} \sqrt x \, J_0(x) \, dx = \frac12 \int_0^\infty e^{-\delta x} \frac{J_1(x)}{\sqrt x} \, dx + \delta \int_0^\infty e^{-\delta x} \sqrt x \, J_1(x) \, dx . $$
   *Số hạng thứ nhất.* Theo phần 2 với $\nu = 1$ và $s = \frac12$, hàm $\Phi(t) = \int_0^t x^{-1/2} J_1(x) \, dx$ có giới hạn $2^{-1/2} \, \frac{\Gamma(3/4)}{\Gamma(5/4)}$. Tích phân Laplace của $x^{-1/2} J_1$ là $\delta \int_0^\infty e^{-\delta t} \Phi(t) \, dt$, và tiến tới cùng giới hạn ấy theo @prop:lopc-limits. Một nửa giới hạn này là $\frac{\sqrt2 \, \Gamma(3/4)}{\Gamma(1/4)}$, do $\Gamma \big( \frac54 \big) = \frac14 \Gamma \big( \frac14 \big)$. Đó là vế phải của @eq:melh-bessel-transform với $\nu = 0$ và $s = \frac32$, và có giá trị $0.4779888$.

   *Số hạng thứ hai.* Ta dùng $J_1 = -J_0'$ và lấy tích phân từng phần một lần nữa. Số hạng này là $\delta \int_0^\infty J_0(x) \big( \frac{1}{2\sqrt x} - \delta \sqrt x \big) e^{-\delta x} \, dx$. Với $|J_0(x)| \le \min(1, C x^{-1/2})$, tích phân có môđun không vượt quá $1 + \frac C2 \int_1^\infty \frac{e^{-\delta x}}{x} \, dx + C$. Cận này chỉ tăng như $\ln \frac1\delta$, nên số hạng tiến tới 0.
:::

::: solution exr:melh-j-zero
1. Ta có $J_0 = \frac{(x J_1)'}{x}$, và tích phân từng phần cho $\int_1^t J_0 \, dx = J_1(t) - J_1(1) + \int_1^t \frac{J_1(x)}{x} \, dx$. Vì $J_1(x) = O(x^{-1/2})$ theo @eq:bsfn-leading, giới hạn tồn tại. Gọi giới hạn này là $\ell$, và đặt $\Phi(t) = \int_0^t J_0(x) \, dx$. Với $s > 0$ ta có $\mathcal{L}J_0(s) = s \, \mathcal{L}\Phi(s)$, và theo @prop:lopc-limits, biểu thức này tiến tới $\ell$ khi $s \to 0+$. Theo @eq:lopc-bessel, $\mathcal{L}J_0(s) = \frac{1}{\sqrt{1 + s^2}} \to 1$. Vậy $\ell = 1$.
2. Với $v = xy$, tích phân là $\frac1y \int_0^\infty J_0(v) \, dv = \frac1y$. Ta có thể viết tích phân này thành $\int_0^\infty \frac1x \, J_0(xy) \, x \, dx$, nên $\frac1x$ là biến đổi cấp 0 của chính nó, theo nghĩa tích phân suy rộng. Hàm $\frac1x$ không thuộc không gian này, vì $\int_0^\infty \frac{1}{x^2} \, x \, dx = \infty$.
3. Theo @eq:frob-bessel-three-term, $J_{n-1} - J_{n+1} = 2 J_n'$. Với $n \ge 1$, hàm $J_n$ bằng 0 tại 0 và tiến tới 0 tại $\infty$, nên $\int_0^\infty J_{n+1} \, dx = \int_0^\infty J_{n-1} \, dx$. Ta cũng có $\int_0^\infty J_1 \, dx = -\int_0^\infty J_0' \, dx = J_0(0) = 1$. Vậy mọi tích phân này đều bằng 1.
:::

::: solution exr:melh-space
1. Ở đây $d = 3$, $\nu = \frac12$ và $f_0(r) = \sqrt r \, F(r)$. Với $J_{1/2}(x) = \sqrt{\frac{2}{\pi x}} \sin x$ ta có $J_{1/2}(2\pi r\varrho) = \frac{\sin(2\pi r\varrho)}{\pi \sqrt{r\varrho}}$. Tích phân cho $\mathcal{H}_{1/2} f_0(2\pi\varrho)$ là
$$ \int_0^\infty \sqrt r \, F(r) \, \frac{\sin(2\pi r\varrho)}{\pi \sqrt{r\varrho}} \, r \, dr = \frac{1}{\pi \sqrt\varrho} \int_0^\infty F(r) \sin(2\pi r\varrho) \, r \, dr . $$
   Tích phân này hội tụ tuyệt đối theo giả thiết. Vậy đó là biến đổi với hầu hết mọi $\varrho$, theo phần 3 của @thm:melh-hankel-plancherel. Thừa số $2\pi \varrho^{-1/2}$ của @eq:melh-radial cho khẳng định cần chứng minh.

   Đặt $g(r) = r F(r)$ và $G(\varrho) = \varrho \, \hat f(\xi) = 2 \int_0^\infty g(r) \sin(2\pi r\varrho) \, dr$. Trong tọa độ cực, bình phương của hai chuẩn là $4\pi \int_0^\infty |g|^2 \, dr$ và $4\pi \int_0^\infty |G|^2 \, d\varrho$. Vậy định lý Plancherel là công thức $\int_0^\infty |G(\varrho)|^2 \, d\varrho = \int_0^\infty |g(r)|^2 \, dr$. Biến đổi sin trên nửa đường thẳng là unita.
2. Với $b > 0$ ta có $\int_0^\infty r e^{-r} \sin(br) \, dr = \operatorname{Im} \frac{1}{(1 - ib)^2} = \frac{2b}{(1 + b^2)^2}$. Với $b = 2\pi\varrho$, công thức này cho $\hat f(\xi) = \frac{8\pi}{(1 + 4\pi^2 \varrho^2)^2}$. Bình phương của chuẩn của $f$ là $4\pi \int_0^\infty e^{-2r} r^2 \, dr = \pi$. Vế kia là
$$ 4\pi \int_0^\infty \frac{64\pi^2 \varrho^2}{(1 + 4\pi^2 \varrho^2)^4} \, d\varrho = 32 \int_0^\infty \frac{b^2}{(1 + b^2)^4} \, db = 32 \cdot \frac{\pi}{32} = \pi . $$
:::

::: solution exr:melh-binomial
Đặt $\varphi(s) = \frac{\Gamma(a + s)}{\Gamma(a) \, \Gamma(1 + s)}$. Khi đó $\varphi(k) = \frac{(a)_k}{k!}$ và $\sum \varphi(k) (-x)^k = (1 + x)^{-a}$ với $0 < x < 1$. Cho $0 < \delta < \min(a, 1)$. Hàm $\varphi$ chỉnh hình trong một lân cận của $\operatorname{Re} s \ge -\delta$.

*Cận.* Theo @cor:eums-ratio, $|\varphi(s)| \le K |s|^{a-1}$ với $\operatorname{Re} s \ge -\delta$ và $|s|$ lớn. Trên phần còn lại của nửa mặt phẳng, là một tập compact, $\varphi$ bị chặn. Một lũy thừa của $|s|$ không vượt quá một hằng số nhân với $e^{\varepsilon |u| + \varepsilon |v|}$ với mỗi $\varepsilon > 0$, và $|u| \le u + 2\delta$. Vậy @eq:melh-ramanujan-bound đúng với $P = A = 1$.

*Công thức.* Với $0 < \operatorname{Re} s < \delta$, định lý và công thức phản xạ cho
$$ \int_0^\infty \frac{x^{s-1}}{(1 + x)^a} \, dx = \frac{\pi}{\sin \pi s} \cdot \frac{\Gamma(a - s)}{\Gamma(a) \, \Gamma(1 - s)} = \frac{\Gamma(s) \, \Gamma(a - s)}{\Gamma(a)} . $$
Tích phân hội tụ tuyệt đối với $0 < \operatorname{Re} s < a$, và cả hai vế đều chỉnh hình ở đó. Theo định lý đồng nhất, hai vế bằng nhau trong cả dải.
:::

::: solution exr:melh-log-periodic
*Biến đổi.* Đặt $g(x) = \frac{x}{1 + x}$, nên $S(x) = \sum_{k \ge 0} g(2^{-k} x)$. Theo @pit:melh-strip, $g^*(s) = -\frac{\pi}{\sin \pi s}$ với $-1 < \operatorname{Re} s < 0$. Như trong @ex:melh-binary, $\Lambda(s) = \frac{1}{1 - 2^s}$ ở đó, nên
$$ S^*(s) = -\frac{\pi}{\sin(\pi s) \, (1 - 2^s)} \qquad (-1 < \operatorname{Re} s < 0) . $$
Vì $g(x) \le \min(1, x) \le x^{1/2}$, hàm $S$ liên tục theo phần 2 của @thm:melh-harmonic với $\sigma = -\frac12$. Trên $\operatorname{Re} s = -\frac12$, biến đổi giảm như $e^{-\pi|t|}$. Vậy @thm:melh-inversion áp dụng được.

*Đường thẳng.* Ta dời đường thẳng đến $\operatorname{Re} s = \sigma$ với $0 < \sigma < 1$. Các cạnh ngang ở tại $\operatorname{Im} s = \pm \frac{(2n + 1)\pi}{\ln 2}$. Ở đó $|1 - 2^s| > 1$ và $|\sin \pi s| \ge \sinh \pi |{\operatorname{Im} s}|$, nên các tích phân trên các cạnh này tiến tới 0. Các cực điểm là $\chi_j = \frac{2\pi i j}{\ln 2}$ với $j \in \mathbb{Z}$, và mỗi thặng dư được tính với một dấu trừ.

*Cực điểm tại 0.* Ta có $\frac{\pi}{\sin \pi s} = \frac1s + O(s)$ và $1 - 2^s = -s \ln 2 \, \big( 1 + \frac{s \ln 2}{2} + O(s^2) \big)$. Vậy $S^*(s) \, x^{-s} = \frac{1}{s^2 \ln 2} \big( 1 - \frac{s \ln 2}{2} - s \ln x + O(s^2) \big)$, và số đối của thặng dư là $\frac{\ln x}{\ln 2} + \frac12$.

*Các cực điểm khác.* Đạo hàm của $1 - 2^s$ tại $\chi_j$ là $-\ln 2$, và $\sin \pi\chi_j = i \sinh \frac{2\pi^2 j}{\ln 2}$. Với $v = \frac{\ln x}{\ln 2}$, số đối của thặng dư là $\frac{i\pi}{\ln 2} \cdot \frac{e^{-2\pi i j v}}{\sinh(2\pi^2 j/\ln 2)}$. Các số hạng ứng với $j$ và $-j$ cộng lại là $\frac{2\pi}{\ln 2} \cdot \frac{\sin 2\pi j v}{\sinh(2\pi^2 j/\ln 2)}$. Tổng của các số hạng này theo $j \ge 1$ là $P(v)$.

*Phần còn lại.* Tích phân trên $\operatorname{Re} s = \sigma$ có môđun không vượt quá một hằng số nhân với $x^{-\sigma}$. Vậy @eq:melh-log-periodic được chứng minh với $0 < \sigma < 1$, và với $\sigma$ nhỏ hơn, khẳng định yếu hơn. Ta có thể tính tích phân này. Ở đó $-\frac{1}{1 - 2^s} = \sum_{m \ge 1} 2^{-ms}$, nên tích phân là $\sum_{m \ge 1} \frac{1}{1 + 2^m x}$. Tổng này nhỏ hơn $\frac1x$.
:::

::: solution exr:melh-weber
1. Tích của hai chuỗi là
$$ J_\nu(ax) \, J_\nu(bx) = \sum_{m, n \ge 0} \frac{(-1)^{m+n} \, (a/2)^{\nu+2m} \, (b/2)^{\nu+2n}}{m! \, n! \, \Gamma(\nu + m + 1) \, \Gamma(\nu + n + 1)} \, x^{2\nu + 2m + 2n} , $$
   và $\int_0^\infty e^{-p^2 x^2} x^{2\nu + 2m + 2n + 1} \, dx = \frac{\Gamma(\nu + m + n + 1)}{2 \, p^{2(\nu + m + n + 1)}}$. Nếu ta được phép lấy tích phân theo từng số hạng, thì vế trái của @eq:melh-weber là
$$ \frac{(AB)^{\nu/2}}{2p^2} \sum_{m, n \ge 0} (-1)^{m+n} c_{mn} A^m B^n , \qquad c_{mn} = \frac{\Gamma(\nu + m + n + 1)}{m! \, n! \, \Gamma(\nu + m + 1) \, \Gamma(\nu + n + 1)} . $$
2. Ta có $\frac{a^2 + b^2}{4p^2} = A + B$ và $\frac{ab}{2p^2} = 2 \sqrt{AB}$. Vậy vế phải là
$$ \frac{(AB)^{\nu/2}}{2p^2} \, e^{-A} e^{-B} \sum_{k \ge 0} \frac{(AB)^k}{k! \, \Gamma(\nu + k + 1)} . $$
   Hệ số của $A^m B^n$ trong tích của ba chuỗi là $(-1)^{m+n} d_{mn}$ với
$$ d_{mn} = \sum_{k=0}^{\min(m, n)} \frac{1}{(m - k)! \, (n - k)! \, k! \, \Gamma(\nu + k + 1)} = \frac{1}{m! \, n! \, \Gamma(\nu + 1)} \sum_{k=0}^n \frac{(-n)_k \, (-m)_k}{(\nu + 1)_k \, k!} . $$
   Ở đây ta đã dùng $\frac{n!}{(n - k)!} = (-1)^k (-n)_k$. Theo @cor:hygf-vandermonde với $b = -m$ và $c = \nu + 1$, tổng cuối cùng là $\frac{(\nu + 1 + m)_n}{(\nu + 1)_n} = \frac{\Gamma(\nu + m + n + 1) \, \Gamma(\nu + 1)}{\Gamma(\nu + m + 1) \, \Gamma(\nu + n + 1)}$. Vậy $d_{mn} = c_{mn}$.

   *Đổi thứ tự.* Mọi $c_{mn}$ đều dương. Theo @thm:fub-tonelli, tổng các tích phân của các môđun là $\frac{(AB)^{\nu/2}}{2p^2} \sum c_{mn} A^m B^n$. Theo cùng đẳng thức ấy khi không có dấu, tổng kép là $e^{A + B} \sum_k \frac{(AB)^k}{k! \, \Gamma(\nu + k + 1)} < \infty$. Vậy ta được phép lấy tích phân theo từng số hạng.
3. Khi $b \to 0+$, $b^{-\nu} J_\nu(bx) \to \frac{(x/2)^\nu}{\Gamma(\nu + 1)}$, và theo @eq:melh-bessel-bound, ta có thể lấy giới hạn dưới dấu tích phân. Ở vế phải, $b^{-\nu} I_\nu \big( \frac{ab}{2p^2} \big) \to \frac{1}{\Gamma(\nu + 1)} \big( \frac{a}{4p^2} \big)^\nu$. Ta được
$$ \int_0^\infty x^{\nu+1} e^{-p^2 x^2} J_\nu(ax) \, dx = \frac{a^\nu}{(2p^2)^{\nu+1}} \, e^{-a^2/(4p^2)} . $$
   Đó là phần 2 của @exr:melh-self với $2p^2$ thay cho $p$.
:::

::: solution exr:melh-muntz
Đặt $V = \int_0^\infty |f'(t)| \, dt$, số này hữu hạn theo giả thiết, và đặt $F(x) = \sum_{n \ge 1} f(nx)$ và $H(x) = F(x) - \frac Ix$.

*Gợi ý.* Với $(n - 1)x \le t \le nx$ ta có $|f(nx) - f(t)| \le \int_{(n-1)x}^{nx} |f'|$. Ta lấy tích phân theo $t$ và được $\big| x f(nx) - \int_{(n-1)x}^{nx} f \big| \le x \int_{(n-1)x}^{nx} |f'|$. Lấy tổng theo $n$, ta được $|x F(x) - I| \le xV$. Vậy $|H(x)| \le V$ với mọi $x > 0$.

*Sự hội tụ.* Với $x \ge 1$, $|F(x)| \le \sum C (nx)^{-\alpha} = C \zeta(\alpha) \, x^{-\alpha}$, nên $H(x) = O(\frac1x)$ khi $x \to \infty$. Do đó $\int_0^\infty x^{s-1} H(x) \, dx$ hội tụ tuyệt đối với $0 < \operatorname{Re} s < 1$.

*Công thức ở bên phải của 1.* Biến đổi $f^*$ hội tụ tuyệt đối với $0 < \operatorname{Re} s < \alpha$. Theo @thm:melh-harmonic, $\zeta(s) f^*(s) = \int_0^\infty x^{s-1} F(x) \, dx$ với $1 < \operatorname{Re} s < \alpha$. Với $\int_0^1 x^{s-1} \, \frac Ix \, dx = \frac{I}{s - 1}$, ta viết lại thành
$$ \zeta(s) f^*(s) = \int_0^1 x^{s-1} H(x) \, dx + \frac{I}{s - 1} + \int_1^\infty x^{s-1} F(x) \, dx . $$

*Thác triển.* Tích phân thứ nhất chỉnh hình với $\operatorname{Re} s > 0$, vì $H$ bị chặn, còn tích phân cuối chỉnh hình với $\operatorname{Re} s < \alpha$. Vậy theo định lý đồng nhất, đẳng thức đúng với $0 < \operatorname{Re} s < \alpha$, $s \ne 1$. Với $0 < \operatorname{Re} s < 1$ ta có $\frac{I}{s - 1} = -\int_1^\infty x^{s-1} \, \frac Ix \, dx$. Hai số hạng cuối cộng lại là $\int_1^\infty x^{s-1} H(x) \, dx$, và @eq:melh-muntz được chứng minh.

*Ví dụ.* Với $f(x) = e^{-x}$ ta có $I = 1$, và công thức là
$$ \Gamma(s) \, \zeta(s) = \int_0^\infty x^{s-1} \Big( \frac{1}{e^x - 1} - \frac1x \Big) dx \qquad (0 < \operatorname{Re} s < 1) . $$
Vậy hàm $\Gamma(s) \zeta(s)$ cũng có ý nghĩa của một biến đổi ở bên trái cực điểm của nó, nhưng là biến đổi của một hàm khác. Đây lại là @pit:melh-strip.
:::

::: solution exr:melh-eta
1. Ta có $L(x) = -\sum_{n \ge 1} \sum_{k \ge 1} \frac1k \, e^{-nkx}$. Đây là một tổng điều hòa trên các cặp $(n, k)$, với các biên độ $-\frac1k$ và các tần số $nk$. Với $\sigma > 1$, $\sum \frac1k (nk)^{-\sigma} = \zeta(\sigma) \zeta(\sigma + 1) < \infty$, nên $L$ liên tục và $L^*(s) = -\Gamma(s) \zeta(s) \zeta(s + 1)$ với $\operatorname{Re} s > 1$.

   *Các cực điểm.* Tại $s = 1$ có một cực điểm đơn của $\zeta(s)$. Tại $s = 0$, cả $\Gamma(s)$ và $\zeta(s + 1)$ đều có cực điểm, nên cực điểm ở đó là cực điểm kép. Tại $s = -1$ có một cực điểm đơn. Với $n \ge 2$, một trong hai số $-n$ và $1 - n$ là một số nguyên âm chẵn, nên $\zeta(-n) \zeta(1 - n) = 0$, và không có cực điểm tại $-n$.
2. Ta đặt $s = 1 + \varepsilon$ trong @eq:gz-asymmetric. Vế trái là $\zeta(-\varepsilon) = \zeta(0) - \varepsilon \zeta'(0) + O(\varepsilon^2)$. Ở vế phải, $\cos \frac{\pi(1 + \varepsilon)}{2} = -\frac{\pi\varepsilon}{2} + O(\varepsilon^3)$, và $\Gamma(1 + \varepsilon) \, \zeta(1 + \varepsilon) = (1 - \gamma\varepsilon) \big( \frac1\varepsilon + \gamma \big) + O(\varepsilon) = \frac1\varepsilon + O(\varepsilon)$. Vậy vế phải là
$$ -2 \cdot \frac{1}{2\pi} \cdot \frac\pi2 \, \big( 1 - \varepsilon \ln 2\pi \big) + O(\varepsilon^2) = -\frac12 + \frac\varepsilon2 \ln 2\pi + O(\varepsilon^2) . $$
   Do đó $\zeta'(0) = -\frac12 \ln 2\pi$.
3. Các cận cần cho @thm:melh-converse cũng như trong chứng minh của @prop:melh-divisors. Ta lấy $M$ không phải là số nguyên. Các thặng dư của $L^*(s) x^{-s}$ là:

   - tại 1: $-\zeta(2) \, \frac1x = -\frac{\pi^2}{6x}$;
   - tại 0: ở đây $\Gamma(s) \zeta(s + 1) = \frac{1}{s^2} + O(1)$ và $\zeta(s) x^{-s} = -\frac12 + s \big( \zeta'(0) + \frac12 \ln x \big) + O(s^2)$, nên thặng dư là $\frac12 \ln 2\pi - \frac12 \ln x$;
   - tại $-1$: $-(-1) \, \zeta(-1) \zeta(0) \, x = \frac{x}{24}$.

   Không có cực điểm nào khác, nên @eq:melh-eta đúng với mỗi $M$.
4. Đặt $\Xi(s) = \Gamma(s) \zeta(s) \zeta(s + 1)$. Theo @eq:gz-asymmetric, $\Gamma(s) \zeta(s) = \frac{(2\pi)^s \zeta(1 - s)}{2 \cos(\pi s/2)}$, nên
$$ \Xi(s) = (2\pi)^s \, \frac{\zeta(1 - s) \, \zeta(1 + s)}{2 \cos(\pi s/2)} , \qquad \Xi(-s) = (2\pi)^{-2s} \, \Xi(s) . $$
   Cho $c > 1$ không phải là số nguyên. Sai số trong phần 3 với $M = c$ là $-\frac{1}{2\pi i} \int_{\operatorname{Re} s = -c} \Xi(s) \, x^{-s} \, ds$. Ta đổi $s$ thành $-s$ và dùng tính đối xứng:
$$ -\frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \Xi(-s) \, x^s \, ds = -\frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \Xi(s) \, \Big( \frac{4\pi^2}{x} \Big)^{-s} \, ds = L \Big( \frac{4\pi^2}{x} \Big) . $$
   Bước cuối cùng là @thm:melh-inversion cho $L$. Với $x = 1$, sai số là $L(4\pi^2) \approx -e^{-4\pi^2} = -7.2 \cdot 10^{-18}$.
:::

::: solution exr:melh-compute
1. Đối với $P$ trong @eq:melh-log-periodic, số hạng có $j = 2$ chỉ bằng khoảng $4 \cdot 10^{-13}$ lần số hạng đầu. Vậy biên độ là $\frac{2\pi}{\ln 2 \, \sinh(2\pi^2/\ln 2)} = 7.774892515 \cdot 10^{-12}$. Đối với $P$ trong @eq:melh-binary, số hạng đầu có biên độ $\frac{2}{\ln 2} \big| \Gamma \big( \frac{2\pi i}{\ln 2} \big) \big| = 1.573157701 \cdot 10^{-6}$, và số hạng thứ hai có biên độ $7.3 \cdot 10^{-13}$. Số hạng thứ hai này làm thay đổi chữ số thứ bảy. Ta tìm các giá trị cực trị bằng phương pháp Newton cho $P'(v) = 0$. Giá trị nhỏ nhất là $-1.573158209 \cdot 10^{-6}$ tại $v = 0.611104$, và giá trị lớn nhất là $1.573157193 \cdot 10^{-6}$ tại $v = 0.111104$. Vậy $\max |P| = 1.573158209 \cdot 10^{-6}$.
2. Ta lấy $x = 2^{10 + i/8}$ và 160 số hạng của mỗi tổng, với 30 chữ số thập phân. Từ $S(x)$, ta trừ đi $\frac{\ln x}{\ln 2} + \frac12$ và phần còn lại $\sum_{m \ge 1} \frac{1}{1 + 2^m x}$ của lời giải của @exr:melh-log-periodic. Từ $B(x)$, ta trừ đi $\log_2 x + \frac{\gamma}{\ln 2} + \frac12$. Ở đó phần còn lại $\sum e^{-2^k x}$ nhỏ hơn $10^{-800}$.

   | $i$ | từ $S$ | từ $B$ |
   | --- | --- | --- |
   | 0 | $0$ | $1.205156 \cdot 10^{-6}$ |
   | 1 | $5.497679 \cdot 10^{-12}$ | $1.567164 \cdot 10^{-6}$ |
   | 2 | $7.774893 \cdot 10^{-12}$ | $1.011150 \cdot 10^{-6}$ |
   | 3 | $5.497679 \cdot 10^{-12}$ | $-1.371818 \cdot 10^{-7}$ |
   | 4 | $0$ | $-1.205155 \cdot 10^{-6}$ |
   | 5 | $-5.497679 \cdot 10^{-12}$ | $-1.567166 \cdot 10^{-6}$ |
   | 6 | $-7.774893 \cdot 10^{-12}$ | $-1.011151 \cdot 10^{-6}$ |
   | 7 | $-5.497679 \cdot 10^{-12}$ | $1.371830 \cdot 10^{-7}$ |

   *Với 53 chữ số nhị phân.* Các tổng có giá trị khoảng 10 đến 12, nên các sai số làm tròn ở gần $10^{-15}$. Hàm nhận được từ $B$ có khoảng chín chữ số đúng. Hàm nhận được từ $S$ cũng thấy được, với ba chữ số đúng, chẳng hạn $7.774 \cdot 10^{-12}$ với $i = 2$. Nhưng ta chỉ thấy hàm này sau khi đã trừ đi phần còn lại $\sum \frac{1}{1 + 2^m x}$, một số ở gần $\frac1x \approx 10^{-3}$. Đồ thị của $S(x) - \frac{\ln x}{\ln 2} - \frac12$ chỉ cho thấy phần còn lại này.
:::

::: solution exr:melh-lean
Thư viện có quy tắc cho phép co giãn. Đối với hàm mũ, tích phân của $\Gamma$ đã được viết sẵn thành một biến đổi Mellin.

```lean
import Mathlib.Analysis.SpecialFunctions.Gamma.Deriv

theorem mellin_dilation (f : ℝ → ℂ) (s : ℂ) {l : ℝ} (hl : 0 < l) :
    mellin (fun x => f (l * x)) s = (l : ℂ) ^ (-s) * mellin f s :=
  mellin_comp_mul_left f s hl

theorem mellin_exp (s : ℂ) (hs : 0 < s.re) {l : ℝ} (hl : 0 < l) :
    mellin (fun x => ((Real.exp (-(l * x)) : ℝ) : ℂ)) s = (l : ℂ) ^ (-s) * Complex.Gamma s := by
  rw [Complex.Gamma_eq_integral hs, Complex.GammaIntegral_eq_mellin]
  exact mellin_dilation (fun x => ((Real.exp (-x) : ℝ) : ℂ)) s hl
```
:::
