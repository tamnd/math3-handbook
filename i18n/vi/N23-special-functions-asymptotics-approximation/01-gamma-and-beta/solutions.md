---
title: "Lời giải"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/solutions.md
source_hash: "26f0192e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gmfn-opening
1. Cả hai thương đều là $1 + 0.1 \sin \frac\pi2 = 1.1$, vì hàm sin ở đây có chu kỳ 1 theo $x$.
2. Hàm $f(x) = \Gamma(x) \cos^2 \pi x$ là một hàm như vậy. Thừa số $\cos^2 \pi x$ có chu kỳ 1, bằng 1 tại 1 và bằng 0 tại $\frac12$.
3. Thương $P = f / \Gamma$ có chu kỳ 1. Vậy $P(x) = P(x + n)$ với mỗi số nguyên $n \ge 0$, và vế phải tiến tới giới hạn $c$. Do đó $P(x) = c$ với mỗi $x$.
:::

::: answer chk:gmfn-bohr-mollerup
1. “Có”. Lôgarit của hàm này là $(x - 1) \ln 2 + \ln \Gamma(x)$, tổng của một hàm tuyến tính và một hàm lồi. Ta cũng có $f(1) = 1$. Phương trình hàm không đúng, vì $f(x + 1) = 2x f(x)$.
2. Số $L_n(1) = \frac{n \cdot n!}{(n + 1)!} = \frac{n}{n + 1}$ là cận dưới. Cận trên là $\frac{n}{n + 1} \big( 1 + \frac1n \big) = 1$, và đây là giá trị chính xác.
3. Điều kiện này được dùng khi thác triển $v$. Công thức $v(z) = v(z + 1)/z$ cho một cực điểm tại 0 nếu $v(1) \ne 0$. Với $v(1) = 0$, điểm kỳ dị này bỏ được, và các bước tiếp theo sang trái không cho cực điểm nào.
:::

::: answer chk:gmfn-digamma
1. Ta có $\psi(\frac52) = \psi(\frac12) + 2 + \frac23 = \frac83 - \gamma - 2 \ln 2 = 0.7031566$.
2. Ta có $\psi'(1) = \sum_{n \ge 1} \frac{1}{n^2} = \frac{\pi^2}{6}$. Trong @eq:gmfn-digamma-series có một số hạng là $-\frac{1}{z + n}$, và mọi số hạng khác chỉnh hình gần $-n$. Vậy thặng dư là $-1$.
3. Với $z \ne 0$ thực, tích phân bằng $\frac1z$, còn với $z = 0$ tích phân bằng 0. Gần 0 không có một cận khả tích chung nào. Với $t > 0$, giá trị lớn nhất của $z e^{-tz^2}$ trên các số thực $z$ là $(2et)^{-1/2}$, đạt được tại $z = (2t)^{-1/2}$. Giá trị lớn nhất này, xem như hàm của $t$, không khả tích gần $\infty$. Ngoài ra, với $\operatorname{Re} z^2 < 0$ tích phân không tồn tại.
:::

::: answer chk:gmfn-multiplication
1. Với $m = 4$ giá trị là $\frac{(2\pi)^{3/2}}{\sqrt4} = \pi \sqrt{2\pi}$. Theo công thức phản xạ, $\Gamma(\frac14) \Gamma(\frac34) = \pi / \sin \frac\pi4 = \pi \sqrt2$, và $\Gamma(\frac12) = \sqrt\pi$. Ta được cùng một tích.
2. “Không”. Các tổng là $3$ và $2$, nên thừa số thứ $n$ là $1 + \frac1n + O(\frac{1}{n^2})$. Tích của $N$ thừa số đầu tiên tăng như một hằng số nhân với $N$.
3. Thừa số ứng với $n = 2$ bằng 0, nên tích bằng 0. Định lý áp dụng được vì $-2 + 5 = 1 + 2$. Định lý cho $\frac{\Gamma(1) \Gamma(2)}{\Gamma(-2) \Gamma(5)}$, và số này bằng 0 vì $\frac{1}{\Gamma(-2)} = 0$.
:::

::: answer chk:gmfn-gauss-digamma
1. Theo @prop:gmfn-digamma-reflection với $z = \frac14$, $\psi(\frac34) = \psi(\frac14) + \pi \cot \frac\pi4 = \psi(\frac14) + \pi = -1.0858609$.
2. Côtang bằng 0, và tổng chỉ có một số hạng, $\cos \pi \cdot \ln 4 = -2 \ln 2$. Vậy công thức cho $-\gamma - \ln 2 - \ln 2$, và đây là $\psi(\frac12)$.
3. “Không”. Chỉ có một hệ số, $c_1 = 1$, và tổng của các hệ số khác 0. Chuỗi phân kỳ giống như chuỗi điều hòa.
:::

::: answer chk:gmfn-dirichlet
1. Với $a_0 = \dots = a_d = 1$, thể tích là $\frac{1}{\Gamma(d + 1)} = \frac{1}{d!}$.
2. Ở đây $a_1 = a_2 = a_3 = 2$ và $a_0 = 1$. Tích phân bằng $\frac{1}{\Gamma(7)} = \frac{1}{720}$.
3. Với $p = \frac12$ và $d = 2$, diện tích là $\frac{(2\Gamma(3))^2}{\Gamma(5)} = \frac{16}{24} = \frac23$. Tích phân là $4 \int_0^1 (1 - \sqrt x)^2 \, dx = 4 \big( 1 - \frac43 + \frac12 \big) = \frac23$.
:::

::: answer chk:gmfn-hankel
1. Hàm dưới dấu tích phân chỉnh hình trong nửa mặt phẳng trên, và nhỏ ở xa về bên trái. Vậy định lý Cauchy cho tích phân bằng 0 với mỗi chu tuyến như thế, nhưng $\frac{1}{\Gamma(z)}$ khác 0 với hầu hết các $z$. Chu tuyến phải đi vòng quanh 0, từ bờ này sang bờ kia của vết cắt.
2. Với $z \ne 0$, hàm $t^{-z-1}$ là đạo hàm của $-\frac1z t^{-z}$. Các số hạng biên bằng 0 nhờ $e^t$. Vậy $\frac{1}{2\pi i} \int_H e^t t^{-z-1} \, dt = \frac1z \cdot \frac{1}{2\pi i} \int_H e^t t^{-z} \, dt$.
3. Trong @prop:gmfn-cauchy-beta ta lấy $a = 2$ và $b = 1$. Giá trị là $\pi \, 2^{-1} \, \frac{\Gamma(2)}{\Gamma(2) \Gamma(1)} = \frac\pi2$.
:::

::: answer chk:gmfn-incomplete
1. Ta có $(\frac12)_3 = \frac12 \cdot \frac32 \cdot \frac52 = \frac{15}{8}$, và $(-2)_4 = (-2)(-1) \cdot 0 \cdot 1 = 0$.
2. Tích phân thứ nhất là $\frac{\sqrt\pi}{2} \operatorname{erfc}(0) = \frac{\sqrt\pi}{2}$. Với $t = \sqrt2 \, s$, tích phân thứ hai là $\sqrt{\frac\pi2} \, \operatorname{erfc} \big( \frac{x}{\sqrt2} \big)$.
3. Tích phân $\int_x^\infty e^{-t} t^{-1} \, dt$ không chạm tới điểm 0, nơi $t^{-1}$ không khả tích. Khi $x \to 0^+$, tích phân tiến tới $\infty$ như $-\ln x$, vì $\int_x^1 t^{-1} \, dt = -\ln x$ và $\int_0^1 \frac{1 - e^{-t}}{t} \, dt$ hữu hạn.
:::

::: answer chk:gmfn-computing
1. Sai số tương đối xấp xỉ $\frac{x(x + 1)}{2n} = \frac{0.375}{n}$ theo @exr:gmfn-gauss-error. Vậy $n$ phải vào khoảng $375\,000$.
2. Ta có $c = m + 2$ và $|w| = 3$. Vậy $c = 10$ và $m = 8$.
3. Các nút là $\pm (k + \frac12) h$. Khi đổi dấu của $u$, số $1 + iu$ đổi thành số liên hợp của nó. Khi đó với $z$ thực, các số hạng cũng liên hợp với nhau. Vậy tổng bằng hai lần phần thực của tổng trên $k \ge 0$, và tổng sau chỉ cần một nửa số hàm mũ.
:::

## Bài tập

::: solution exr:gmfn-values
Quy tắc $\Gamma(x + 1) = x \Gamma(x)$ cho $\Gamma(\frac72) = \frac52 \cdot \frac32 \cdot \frac12 \sqrt\pi = \frac{15}{8} \sqrt\pi = 3.3233510$. Theo chiều ngược lại, $\Gamma(\frac12) = (-\frac12)(-\frac32) \Gamma(-\frac32)$. Vậy $\Gamma(-\frac32) = \frac43 \sqrt\pi = 2.3632718$.
:::

::: solution exr:gmfn-quartic-integral
Với $u = x^4$ ta có $dx = \frac14 u^{-3/4} \, du$, và tích phân là $\frac14 \int_0^1 u^{-3/4} (1 - u)^{-1/2} \, du = \frac14 B(\frac14, \frac12)$. Theo @prop:gz-beta-gamma, số này bằng $\frac{\sqrt\pi \, \Gamma(1/4)}{4 \Gamma(3/4)}$. Công thức phản xạ cho $\Gamma(\frac34) = \frac{\pi \sqrt2}{\Gamma(1/4)}$. Vậy giá trị là $\frac{\sqrt\pi \, \Gamma(1/4)^2}{4\pi \sqrt2} = \frac{\Gamma(1/4)^2}{4\sqrt{2\pi}} = 1.3110288$.
:::

::: solution exr:gmfn-product-log-convex
1. Hàm $\ln (fg) = \ln f + \ln g$ là một tổng của các hàm lồi. Lôgarit của $c^x f(x)$ là $x \ln c + \ln f(x)$, tổng của một hàm tuyến tính và một hàm lồi.
2. Lôgarit của $1/f$ là $-\ln f$. Hàm này chỉ lồi khi $\ln f$ tuyến tính, vì $\ln f$ đã lồi. Vậy $f = \Gamma$ trên $(0, \infty)$ là một ví dụ, và $f(x) = e^{x^2}$ là một ví dụ đơn giản hơn.
:::

::: solution exr:gmfn-digamma-half-integers
Phần 3 của @thm:gmfn-digamma-series, dùng $n$ lần, cho $\psi(n + \frac12) = \psi(\frac12) + \sum_{k=1}^{n} \frac{1}{k - \frac12}$, và $\frac{1}{k - 1/2} = \frac{2}{2k - 1}$. Giá trị $\psi(\frac12)$ có trong @eq:gmfn-digamma-half. Với $n = 3$ ta được $-1.9635100 + 2 (1 + \frac13 + \frac15) = 1.1031566$.
:::

::: solution exr:gmfn-sum-log-convex
1. Bất đẳng thức có trọng số giữa trung bình cộng và trung bình nhân là $u^\lambda v^{1-\lambda} \le \lambda u + (1 - \lambda) v$ với $u, v > 0$. Ta dùng bất đẳng thức này cho $u = \frac{a}{a + c}$, $v = \frac{b}{b + d}$ và cho $u = \frac{c}{a + c}$, $v = \frac{d}{b + d}$. Tổng của hai vế phải là $\lambda + (1 - \lambda) = 1$. Ta nhân với $(a + c)^\lambda (b + d)^{1-\lambda}$.
2. Đặt $h = f + g$ và $z = \lambda x + (1 - \lambda) y$. Theo @eq:gmfn-log-convex và phần 1, $h(z) \le f(x)^\lambda f(y)^{1-\lambda} + g(x)^\lambda g(y)^{1-\lambda} \le h(x)^\lambda h(y)^{1-\lambda}$.
3. Bất đẳng thức @eq:gmfn-log-convex chỉ chứa ba số $f(x)$, $f(y)$ và $f(\lambda x + (1 - \lambda) y)$, và vẫn đúng khi qua giới hạn. Với $t > 0$ cố định, hàm $x \mapsto e^{-t} t^{x-1}$ là lồi loga, vì lôgarit của nó tuyến tính theo $x$. Với $x > 0$, $\Gamma(x)$ là giới hạn của các tích phân trên $[\frac1n, n]$. Mỗi tích phân này là giới hạn của các tổng Riemann của nó, và theo phần 2 các tổng hữu hạn này là lồi loga.
:::

::: solution exr:gmfn-log-integral
1. Theo @eq:gmfn-gamma-derivatives với $z = 1$ và $n = 1$, tích phân bằng $\Gamma'(1) = \psi(1) \Gamma(1) = -\gamma$.
2. Với $n = 2$ tích phân bằng $\Gamma''(1)$. Từ $\Gamma' = \psi \Gamma$ ta được $\Gamma'' = (\psi' + \psi^2) \Gamma$. Theo @eq:gmfn-polygamma, $\psi'(1) = \sum_{n \ge 1} n^{-2} = \frac{\pi^2}{6}$. Vậy giá trị là $\gamma^2 + \frac{\pi^2}{6} = 1.9781120$.
3. Ta lấy tích phân từng phần ở hai phía của 1. Trên $(0, 1)$ ta dùng nguyên hàm $1 - e^{-t}$ của $e^{-t}$: $\int_0^1 e^{-t} \ln t \, dt = \big[ (1 - e^{-t}) \ln t \big]_0^1 - \int_0^1 \frac{1 - e^{-t}}{t} \, dt$, và biểu thức trong ngoặc vuông bằng 0. Trên $(1, \infty)$ ta dùng nguyên hàm $-e^{-t}$: $\int_1^\infty e^{-t} \ln t \, dt = \int_1^\infty \frac{e^{-t}}{t} \, dt$. Theo phần 1, tổng của hai tích phân bằng $-\gamma$.
:::

::: solution exr:gmfn-raabe
1. Gọi $J$ là tích phân này. Tích phân hội tụ, vì môđun của $\ln \sin \pi x$ không vượt quá $|\ln x| + |\ln (1 - x)|$ cộng với một hằng số. Khi đó $J = \ln 2 + \int_0^1 \ln \sin \frac{\pi x}{2} \, dx + \int_0^1 \ln \cos \frac{\pi x}{2} \, dx$. Phép thế $x \mapsto 1 - x$ cho thấy hai tích phân cuối bằng nhau. Tích phân đầu trong hai tích phân này là $2 \int_0^{1/2} \ln \sin \pi y \, dy = J$, do tính đối xứng qua $\frac12$. Vậy $J = \ln 2 + 2J$, và $J = -\ln 2$.
2. Vì $\ln \Gamma(x) = \ln \Gamma(x + 1) - \ln x$, tích phân cần tính, gọi là $I$, hội tụ. Với $x \mapsto 1 - x$ và công thức phản xạ, $2I = \int_0^1 \ln \big( \Gamma(x) \Gamma(1 - x) \big) \, dx = \ln \pi - J = \ln 2\pi$.
3. Đặt $R(x) = \int_x^{x+1} \ln \Gamma(t) \, dt$. Khi đó $R'(x) = \ln \Gamma(x + 1) - \ln \Gamma(x) = \ln x$, nên $R(x) = x \ln x - x + C$. Khi $x \to 0^+$, $R(x) \to I$. Vậy $C = I = \frac12 \ln 2\pi$.
:::

::: solution exr:gmfn-cosine-product
Thừa số thứ $n$ là $\frac{(n + \frac12 - z)(n + \frac12 + z)}{(n + \frac12)^2}$. Hai tổng trong @thm:gmfn-rational-product đều bằng 1. Vậy tích là $\frac{\Gamma(1/2)^2}{\Gamma(\frac12 - z) \Gamma(\frac12 + z)}$. Công thức phản xạ tại $\frac12 + z$ cho $\Gamma(\frac12 + z) \Gamma(\frac12 - z) = \frac{\pi}{\sin \pi(\frac12 + z)} = \frac{\pi}{\cos \pi z}$ nếu $z - \frac12$ không phải là số nguyên. Vậy tích bằng $\cos \pi z$. Nếu $z - \frac12$ là số nguyên, thì một thừa số của tích bằng 0, và $\cos \pi z = 0$ cũng đúng.
:::

::: solution exr:gmfn-odd-series
Khai triển thành phân thức đơn giản là $\frac{1}{(2n + 1)(4n + 1)} = \frac12 \Big( \frac{1}{n + 1/4} - \frac{1}{n + 1/2} \Big)$. Theo @cor:gmfn-rational-series, tổng là $\frac12 \big( \psi(\frac12) - \psi(\frac14) \big)$. Với $\psi(\frac12) = -\gamma - 2 \ln 2$ và $\psi(\frac14) = -\gamma - \frac\pi2 - 3 \ln 2$, tổng này bằng $\frac\pi4 + \frac12 \ln 2 = 1.1319718$.
:::

::: solution exr:gmfn-digamma-shape
1. Theo @eq:gmfn-polygamma, $\psi'(x) = \sum_{n \ge 0} (n + x)^{-2} > 0$ và $\psi''(x) = -2 \sum_{n \ge 0} (n + x)^{-3} < 0$.
2. Hàm $t^{-2}$ giảm ngặt, nên $(n + x)^{-2} > \int_{n + x}^{n + x + 1} t^{-2} \, dt$. Tổng của các tích phân này theo $n$ là $\int_x^\infty t^{-2} \, dt = \frac1x$.
3. Ta có $4\pi \varepsilon < 0.0629$ và $4\pi^2 \varepsilon < 0.1974$. Vì $2 \sqrt{0.02 \cdot 0.05} > 0.0632$, bất đẳng thức giữa trung bình cộng và trung bình nhân cho $4\pi \varepsilon |\psi| \le 0.02 + 0.05 \psi^2$. Vậy chỉ cần có $0.945 \psi^2 + 0.995 \psi' > 0.2174$. Với $x \le 4$, phần 2 cho $0.995 \psi' > 0.995 \cdot \frac14 > 0.248$. Với $x \ge 4$, $\psi(x) \ge \psi(4) = \frac{11}{6} - \gamma > 1.25$, và $0.945 \psi^2 > 1.4$. Trong công thức của $f''/\Gamma$ ở @pit:gmfn-convex-not-enough ta có $\Gamma''/\Gamma = \psi^2 + \psi'$ và $\Gamma'/\Gamma = \psi$. Vậy $f''/\Gamma$ ít nhất bằng hiệu của hai vế, và $f'' > 0$.
:::

::: solution exr:gmfn-p-ellipsoids
1. Ánh xạ $x_i = r_i y_i$ đưa $B_p^d$ lên toàn bộ tập này, và nhân các thể tích với $r_1 \cdots r_d$ (@thm:linear-change-volume). Vậy thể tích là $r_1 \cdots r_d \cdot \big( 2\Gamma(1 + \frac1p) \big)^d / \Gamma(1 + \frac dp)$.
2. Trong chứng minh của @cor:gmfn-p-balls ta thế $x_i = u_i^{1/p_i}$. Phần có các tọa độ dương có thể tích $\prod_i \frac{1}{p_i} \int_{S_d} \prod_i u_i^{1/p_i - 1} \, du = \prod_i \frac{1}{p_i} \Gamma(\frac{1}{p_i}) \, / \, \Gamma(1 + \sum_i \frac{1}{p_i})$. Ta nhân với $2^d$.
3. Với $p_1 = 2$ và $p_2 = 4$, diện tích là $4 \, \Gamma(\frac32) \Gamma(\frac54) / \Gamma(\frac74) = 3.4960767$. Mặt khác, diện tích là $4 \int_0^1 \sqrt{1 - y^4} \, dy$. Với $u = y^4$, số này bằng $B(\frac14, \frac32) = \Gamma(\frac14) \Gamma(\frac32) / \Gamma(\frac74)$, và $\Gamma(\frac14) = 4 \Gamma(\frac54)$.
:::

::: solution exr:gmfn-modulus
1. Ta có $|\Gamma(x + iy)| \le \int_0^\infty e^{-t} |t^{x + iy - 1}| \, dt = \int_0^\infty e^{-t} t^{x-1} \, dt = \Gamma(x)$.
2. Ta dùng @thm:gmfn-rational-product với $a = (x + iy, x - iy)$ và $b = (x, x)$. Thừa số thứ $n$ là $\frac{(n + x)^2 + y^2}{(n + x)^2}$. Giá trị là $\frac{\Gamma(x)^2}{\Gamma(x + iy) \Gamma(x - iy)}$, và $\Gamma(x - iy)$ là số liên hợp của $\Gamma(x + iy)$. Mọi thừa số đều ít nhất bằng 1, và lớn hơn 1 khi $y \ne 0$. Vậy đẳng thức chỉ xảy ra khi $y = 0$.
:::

::: solution exr:gmfn-entire-solutions
1. Đặt $P = F \cdot \frac1\Gamma$. Hàm này là hàm nguyên, vì $\frac1\Gamma$ là hàm nguyên. Nếu $z$ không thuộc $\{0, -1, -2, \dots\}$, thì $\Gamma(z + 1) = z \Gamma(z)$ cho $P(z + 1) = \frac{z F(z)}{z \Gamma(z)} = P(z)$. Do tính liên tục, đẳng thức này đúng với mọi $z$. Vì $\frac1\Gamma$ bằng 0 tại điểm 0, $P(0) = 0$, và do có chu kỳ 1, $P$ bằng 0 tại mọi số nguyên.
2. Đặt $F = \Gamma P$. Các cực điểm của $\Gamma$ là cực điểm đơn, và $P$ bằng 0 tại mỗi cực điểm đó. Vậy các điểm kỳ dị của $F$ bỏ được (@thm:laur-riemann-removable), và $F$ là hàm nguyên. Quy tắc $F(z + 1) = z F(z)$ đúng ngoài các cực điểm, và do tính liên tục quy tắc này đúng ở mọi nơi. Một ví dụ là $F(z) = \Gamma(z) \sin 2\pi z$.
3. Định lý cho $F = F(1) \Gamma$, và $F(1) = \Gamma(1) P(1) = 0$. Vậy $F = 0$. Mọi nghiệm là hàm nguyên và không đồng nhất bằng 0 đều không bị chặn trong dải này.
:::

::: solution exr:gmfn-gauss-error
1. Với $k \ge 2$, $\frac{L_k(x)}{L_{k-1}(x)} = \Big( \frac{k}{k - 1} \Big)^x \frac{k}{x + k} = \big( 1 - \frac1k \big)^{-x} \big( 1 + \frac xk \big)^{-1}$. Ta lấy tích trên $n < k \le N$ rồi cho $N \to \infty$. Khi đó $L_N(x) \to \Gamma(x)$ theo @eq:gz-gauss.
2. Lôgarit của thừa số thứ $k$ là
$$ -x \ln \Big( 1 - \frac1k \Big) - \ln \Big( 1 + \frac xk \Big) = \frac xk + \frac{x}{2k^2} - \frac xk + \frac{x^2}{2k^2} + O \Big( \frac{1}{k^3} \Big) = \frac{x(x + 1)}{2k^2} + O \Big( \frac{1}{k^3} \Big) . $$
Ở đây $\sum_{k > n} k^{-3} = O(n^{-2})$. Vì $\int_{n+1}^\infty t^{-2} \, dt \le \sum_{k > n} k^{-2} \le \int_n^\infty t^{-2} \, dt$, ta có $\sum_{k > n} k^{-2} = \frac1n + O(n^{-2})$. Vậy $\ln \frac{\Gamma(x)}{L_n(x)} = \frac{x(x + 1)}{2n} + O(n^{-2})$, và lấy hàm mũ của hệ thức này ta được công thức cần chứng minh.
3. Với $x = \frac12$ và $n = 100$, phép hiệu chỉnh là thừa số $1 + \frac{3/4}{200} = 1.00375$. Ta được $1.7658416 \cdot 1.00375 = 1.7724635$. Sai số là $9.6 \cdot 10^{-6}$. Sai số của chính $L_{100}(\frac12)$ là $6.6 \cdot 10^{-3}$.
:::

::: solution exr:gmfn-kummer
1. Hàm này khả tích, vì $\ln \Gamma(x) = \ln \Gamma(x + 1) - \ln x$. Gần mỗi $x \in (0, 1)$ hàm này khả vi liên tục, nên có biến phân bị chặn ở gần $x$. Theo @thm:fejr-jordan, với chu kỳ 1 thay cho $2\pi$, chuỗi Fourier hội tụ tới $\ln \Gamma(x)$. Số hạng hằng là $\int_0^1 \ln \Gamma = \frac12 \ln 2\pi$ theo @exr:gmfn-raabe.
2. Hệ số là $a_n = 2 \int_0^1 \ln \Gamma(x) \cos 2\pi n x \, dx$. Phép thế $x \mapsto 1 - x$ không làm thay đổi côsin. Vậy $a_n = \int_0^1 \big( \ln 2\pi - \ln (2 \sin \pi x) \big) \cos 2\pi n x \, dx = -\int_0^1 \ln (2 \sin \pi x) \cos 2\pi n x \, dx$. Ta lấy tích phân từng phần. Các số hạng biên bằng 0, vì $\sin 2\pi n x \cdot \ln (2 \sin \pi x) \to 0$ tại cả hai đầu. Vậy $a_n = \frac{1}{2\pi n} \int_0^1 \pi \cot \pi x \, \sin 2\pi n x \, dx = \frac{1}{2n}$ theo đồng nhất thức đã cho, trong đó các côsin có tích phân bằng 0. Đồng nhất thức này suy ra từ $2 \sin \pi x \cos 2\pi k x = \sin (2k + 1) \pi x - \sin (2k - 1) \pi x$ bằng cách lấy tổng theo $k$.
3. Theo @exr:gmfn-log-integral, chỉ cần chứng minh $\int_\varepsilon^R \frac{\cos t - e^{-t}}{t} \, dt \to 0$ khi $\varepsilon \to 0$ và $R \to \infty$. Cho chu tuyến đi trên trục thực từ $\varepsilon$ đến $R$, trên $|z| = R$ đến $iR$, trên trục ảo đến $i\varepsilon$, và trên $|z| = \varepsilon$ trở về $\varepsilon$. Hàm $e^{iz}/z$ chỉnh hình ở bên trong, nên
$$ \int_\varepsilon^R \frac{e^{it}}{t} \, dt + A_R - \int_\varepsilon^R \frac{e^{-s}}{s} \, ds + A_\varepsilon = 0 . $$
Tích phân $A_R$ trên cung lớn có môđun không vượt quá $\int_0^{\pi/2} e^{-R \sin \theta} \, d\theta \to 0$. Tích phân $A_\varepsilon$ trên cung nhỏ tiến tới $-\frac{i\pi}{2}$. Số này thuần ảo, nên các phần thực cho điều cần chứng minh.
4. Đặt $b_n = 2 \int_0^1 \ln \Gamma(x) \sin 2\pi n x \, dx$. Chuỗi trong gợi ý hội tụ đều trên $[0, 1]$, nên ta lấy tích phân từng số hạng. Ta dùng $\int_0^1 x \sin 2\pi n x \, dx = -\frac{1}{2\pi n}$ và $\ln (1 + \frac xk) = \ln (k + x) - \ln k$. Số $\ln k$ cho tích phân bằng 0, và các tích phân của $\ln (k + x)$ trên $(0, 1)$ ghép lại thành một tích phân:
$$ \frac{b_n}{2} = \frac{\gamma}{2\pi n} - \lim_{N \to \infty} \Big( \frac{1}{2\pi n} \sum_{k=1}^{N-1} \frac1k + \int_0^N \ln y \, \sin 2\pi n y \, dy \Big) . $$
Đặt $M = 2\pi n N$ và $v = 2\pi n y$. Tích phân của sin trên các chu kỳ trọn vẹn bằng 0, nên tích phân cuối là $\frac{1}{2\pi n} \int_0^M \ln v \, \sin v \, dv$. Lấy tích phân từng phần với nguyên hàm $1 - \cos v$, ta được $-\frac{1}{2\pi n} \int_0^M \frac{1 - \cos v}{v} \, dv$, vì $\cos M = 1$. Theo phần 3, $\int_0^M \frac{1 - \cos v}{v} \, dv$ là $\ln M + \gamma + o(1)$. Vậy
$$ \frac{b_n}{2} = \frac{1}{2\pi n} \lim_{N \to \infty} \big( \gamma - H_{N-1} + \ln (2\pi n N) + \gamma \big) = \frac{\gamma + \ln 2\pi n}{2\pi n} , $$
vì $H_{N-1} - \ln N \to \gamma$. Đây là hệ số trong @eq:gmfn-kummer.
:::

::: solution exr:gmfn-lemniscate
1. Với $x = \cos \varphi$ ta có $1 - x^4 = \sin^2 \varphi \, (1 + \cos^2 \varphi)$, nên $\int_0^1 \frac{dx}{\sqrt{1 - x^4}} = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{1 + \cos^2 \varphi}} = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{2 - \sin^2 \varphi}} = \frac{1}{\sqrt2} K \big( \frac{1}{\sqrt2} \big)$. Theo @exr:gmfn-quartic-integral, $K(\frac{1}{\sqrt2}) = \sqrt2 \cdot \frac{\Gamma(1/4)^2}{4 \sqrt{2\pi}} = \frac{\Gamma(1/4)^2}{4\sqrt\pi}$. Giá trị này có trong [@olver2026, Mục 23.5(iii)] dưới dạng một nửa chu kỳ của một dàn.
2. Ta có $1 - \frac12 \sin^2 \theta = \cos^2 \theta + \frac12 \sin^2 \theta$. Vậy @thm:ell-agm-period với $a = 1$ và $b = \frac{1}{\sqrt2}$ cho $K(\frac{1}{\sqrt2}) = \frac{\pi}{2 M(1, 1/\sqrt2)}$. Do đó $M(1, \frac{1}{\sqrt2}) = \frac{2\pi \sqrt\pi}{\Gamma(1/4)^2}$.
3. Các bước là
$$ \begin{aligned} (a_1, b_1) &= (0.853553390593, 0.840896415254) , \\ (a_2, b_2) &= (0.847224902923, 0.847201266747) , \\ (a_3, b_3) &= (0.847213084835, 0.847213084753) . \end{aligned} $$
Hai số $a_3$ và $b_3$ trùng nhau tới 9 chữ số, và trung bình của chúng là $0.847213084794$. Vậy $\Gamma(\frac14) = \big( 2\pi^{3/2} / 0.847213084794 \big)^{1/2} = 3.6256099082$.
:::

::: solution exr:gmfn-contour-compute
1. Các sai số $|S_n - 1/\Gamma(z)|$ là $1.0$, $5.9 \cdot 10^{-4}$, $2.2 \cdot 10^{-7}$ và $7.0 \cdot 10^{-11}$.
2. Sai số với $\mu = 5.45$ và $h = 0.185$ là $8.0 \cdot 10^{-12}$. Trên lưới với $2 \le \mu < 8$ và $0.1 \le h < 0.35$, cặp này là cặp tốt nhất.
3. Một $n$ lớn hơn chỉ loại bỏ sai số đến từ hai đầu của tổng. Sai số của quy tắc trên toàn đường thẳng với bước $h = \frac14$ vẫn còn. Sai số này phụ thuộc vào $\mu$, $h$ và $z$, không phụ thuộc vào $n$.
:::

::: solution exr:gmfn-lean
1. Với $n = 0$, khẳng định là $f(1) = 1$. Bước quy nạp là $f(n + 1 + 1) = (n + 1) f(n + 1) = (n + 1) \cdot n!$.
2. Định lý của Mathlib cho $f = \Gamma$ trên $(0, \infty)$. Các giả thiết của định lý này là ba giả thiết của @thm:gmfn-bohr-mollerup và tính dương.

```lean
import Mathlib.Analysis.SpecialFunctions.Gamma.BohrMollerup
import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral

open Real Set

theorem natural_values (f : ℝ → ℝ) (h1 : f 1 = 1)
    (hf : ∀ x : ℝ, 0 < x → f (x + 1) = x * f x) (n : ℕ) :
    f (n + 1) = n.factorial := by
  induction n with
  | zero => simpa using h1
  | succ n ih =>
    have h := hf (n + 1) (by positivity)
    rw [ih] at h
    push_cast [Nat.factorial_succ]
    exact h

theorem half_value (f : ℝ → ℝ) (h1 : f 1 = 1)
    (hf : ∀ x : ℝ, 0 < x → f (x + 1) = x * f x)
    (hpos : ∀ x : ℝ, 0 < x → 0 < f x)
    (hconv : ConvexOn ℝ (Ioi 0) (log ∘ f)) :
    f (1 / 2) = √π := by
  have h : EqOn f Gamma (Ioi 0) :=
    eq_Gamma_of_log_convex hconv (fun {y} hy => hf y hy)
      (fun {y} hy => hpos y hy) h1
  rw [h (show (0 : ℝ) < 1 / 2 by norm_num), Gamma_one_half_eq]
```
:::
