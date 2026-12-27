---
title: "Lời giải"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/solutions.md
source_hash: "473eb586"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:asxp-opening
1. Ta có $s_4(0.05) = 1 - 0.05 + 0.005 - 0.00075 = 0.95425$. Sai số $S - s_4$ dương và không vượt quá $4! \cdot 0.05^4 = 1.5 \cdot 10^{-4}$.
2. Thương của các cận ứng với $N$ và $N - 1$ là $0.2 N$. Thương này bằng 1 với $N = 5$. Vậy $N = 4$ và $N = 5$ đều cho cận nhỏ nhất $0.0384$.
3. Dương. Dấu là $(-1)^2$ theo @eq:asxp-euler-remainder.
:::

::: answer chk:asxp-definition
1. Dãy thứ nhất là một thang: các hàm của dãy không có không điểm, và thương của hai hàm liên tiếp là $\frac1x \to 0$. Các hàm của dãy thứ hai có không điểm với những $x$ lớn tùy ý, nên dãy này không phải là một thang.
2. Ta có $\frac{1}{x - 2} = \frac1x \cdot \frac{1}{1 - 2/x} \sim \frac1x + \frac{2}{x^2} + \frac{4}{x^3} + \cdots$. Hàm $e^{-\sqrt x}$ nhỏ hơn mọi bậc của thang và không làm thay đổi điều gì.
3. Theo @eq:asxp-coefficients, $a_0$ là một giới hạn của các số thực, và sau đó lần lượt $a_1, a_2, \dots$ cũng vậy.
:::

::: answer chk:asxp-operations
1. Khai triển là $1 - 2x + (2 + 1 + 2) x^2 = 1 - 2x + 5x^2$.
2. Ta có $f(t) \sim t^{-2} - t^{-4} + t^{-6} - \cdots$, nên $\frac\pi2 - \arctan x \sim \frac1x - \frac{1}{3x^3} + \frac{1}{5x^5} - \cdots$. Hàm này là $\arctan \frac1x$, và chuỗi thậm chí hội tụ với $x > 1$.
3. Mệnh đề đòi hỏi một khai triển đúng đều theo mọi hướng. Với $\operatorname{Re} z < 0$, hàm $e^{-z}$ lớn cỡ hàm mũ.
:::

::: answer chk:asxp-borel-ritt
1. Ta được $F = 0$. Hàm $G(z) = e^{-z^{-1/3}}$ có cùng khai triển, vì $|G(z)| \le e^{-|z|^{-1/3}/2}$ với $|\arg z| < \pi$.
2. Mọi $b_n = \frac12$, nên $F(z) = \frac{1 - e^{-z^{-1/3}/2}}{1 - z}$. Thừa số là $1 - e^{-z^{-1/3}/2}$, và thừa số này khác 1 một lượng bằng một hàm nhỏ hơn mọi bậc của thang.
3. Với $|\arg z|$ gần $\pi$, acgumen của $z^{-1/2}$ gần $\pm \frac\pi2$. Vậy không có hằng số dương nào mà tích của nó với $|z|^{-1/2}$ là một cận dưới của $\operatorname{Re} z^{-1/2}$, và $e^{-b z^{-1/2}}$ không nhỏ một cách đều.
:::

::: answer chk:asxp-watson
1. Chuỗi $\cos t = \sum \frac{(-1)^n}{(2n)!} t^{2n}$ cho $\lambda_n = 2n + 1$ và các số hạng $\frac{(-1)^n}{x^{2n+1}}$. Đây là chuỗi hình học của $\frac{x}{x^2 + 1} = \frac1x \cdot \frac{1}{1 + x^{-2}}$. Ở đây chuỗi hội tụ với $x > 1$.
2. Ta có $e^{\sqrt t} = \sum \frac{t^{n/2}}{n!}$, nên $\lambda_n = \frac n2 + 1$ và $a_n = \frac{1}{n!}$. Các số hạng đầu tiên là $\frac1x + \frac{\sqrt\pi}{2} x^{-3/2} + \frac{1}{2x^2}$.
3. Khai triển không khác. Hiệu của hai tích phân nhỏ hơn $\int_5^\infty e^{-xt} \, dt = \frac{e^{-5x}}{x}$.
:::

::: answer chk:asxp-loop
1. Các cực điểm là $\pm i$, nên $\beta = \frac\pi2$, và $f$ bị chặn với $|t| \ge 1$ trong mỗi hình quạt đóng nhỏ hơn. Khai triển đúng với $|\operatorname{Arg} z| \le \pi - \delta$.
2. Ta có $f(t) = \sum (-1)^n t^{n-2}$, nên $\lambda_n = n - 1$ và các số hạng là $\frac{(-1)^n x^{1-n}}{\Gamma(2 - n)}$. Chỉ các số hạng với $n = 0$ và $n = 1$ khác 0, nên $J(x) \sim x - 1$. Các thặng dư tại 0 và $-1$ cho $J(x) = x - 1 + e^{-x}$. Số hạng cuối cùng nhỏ hơn mọi bậc của thang.
3. Hàm $t^{\lambda_0 - 1} = t^{-3/2}$ không khả tích tại 0, nên tích phân phân kỳ.
:::

::: answer chk:asxp-ode
1. Ta có $\rho = -1$ và $a_k = -\frac{1}{2k} (-1 - k + 1)(-1 - k) \, a_{k-1} = -\frac{k + 1}{2} a_{k-1}$. Vậy $a_1 = -1$ và $a_2 = \frac32$.
2. Ở đây $\rho = 0$ và $a_k = -\frac{1}{2k} (k(k - 1) - 2) \, a_{k-1}$. Vậy $a_1 = 1$ và $a_2 = 0$, và mọi hệ số về sau đều bằng 0. Tổng là nghiệm chính xác $w_- = e^{-x} (1 + \frac1x)$.
3. So với $w_+$, hàm $w_-$ nhỏ hơn mọi bậc của thang. Vậy $w_+ + \alpha w_-$ có cùng khai triển với $w_+$.
:::

::: answer chk:asxp-stokes
1. Bạn cần $N = 25$ số hạng, và cận là $\frac{e}{0.2} \, e^{-25} = 1.9 \cdot 10^{-10}$.
2. Hai giới hạn liên hợp với nhau, nên phần ảo bằng một nửa của bước nhảy chia cho $i$. Phần ảo là $-\frac{\pi}{0.2} \, e^{-5} = -0.1058$.
3. Môđun là $\frac{2\pi}r e^{\cos \theta / r}$. Môđun này tiến tới 0 khi và chỉ khi $\cos \theta < 0$, tức là với $\frac\pi2 < \theta < \frac{3\pi}2$ và với $\frac{5\pi}2 < \theta < 3\pi$.
:::

::: answer chk:asxp-roots
1. Ta có $x_{10} \approx 31.4159265 + 0.0318310 = 31.4477575$. Số hạng thứ ba là $-4.3 \cdot 10^{-5}$.
2. Đạo hàm của $\frac{1}{\tan x}$ là $-\frac{1}{\sin^2 x}$. Tại nghiệm, $\sin^2 x_k = \frac{1}{1 + x_k^2}$, nên đạo hàm là $-(1 + x_k^2)$. Mỗi bước làm sai số lớn lên theo thừa số này.
3. Lôgarit của $W e^W = y$ là $\ln W + W = \ln y$. Vì $1 \cdot e^1 = e$ và $2 \cdot e^2 = 2e^2$, ta có $W(e) = 1$ và $W(2e^2) = 2$.
:::

::: answer chk:asxp-link-li
1. Ta có $\ln 10^{12} = 27.63$, nên $n = 27$. Cận là $0.52$, và số hạng là $0.48$. Số này nhỏ so với $\operatorname{li}(10^{12}) = 3.8 \cdot 10^{10}$.
2. Hai hàm khác nhau một hằng số $1.045$, và hằng số này là $O(x/(\ln x)^{N+1})$ với mỗi $N$. Vậy cả hai hàm có cùng khai triển.
:::

## Bài tập

::: solution exr:asxp-square-root
Theo chuỗi nhị thức, $\sqrt{x^2 + x} = x \big( 1 + \frac1x \big)^{1/2} \sim x + \frac12 - \frac{1}{8x} + \frac{1}{16 x^2} - \cdots$. Với $x = 10$, ba số hạng đầu tiên cho $\sqrt{110} \approx 10.4875$. Giá trị đúng là $10.4880885$. Sai số là $5.9 \cdot 10^{-4}$, và số hạng tiếp theo là $6.3 \cdot 10^{-4}$.
:::

::: solution exr:asxp-exponential
1. Với mỗi $N$, thương $e^{-x} / x^{-N} = x^N e^{-x}$ tiến tới 0. Vậy khi mọi $a_n$ đều bằng 0, sai số sau $N$ số hạng là $O(x^{-N})$.
2. Chẳng hạn $\frac{x}{x - 1}$, $\frac{x}{x - 1} + e^{-x}$ và $\frac{x}{x - 1} + e^{-\sqrt x} \sin x$.
:::

::: solution exr:asxp-exponential-integral
1. Một bước là $\int_x^\infty e^{-t} t^{-n} \, dt = e^{-x} x^{-n} - n \int_x^\infty e^{-t} t^{-n-1} \, dt$. Ta bắt đầu với $n = 1$ và dùng công thức này $N$ lần:
$$ E(x) = e^{-x} \sum_{n=0}^{N-1} \frac{(-1)^n n!}{x^{n+1}} + (-1)^N N! \int_x^\infty \frac{e^{-t}}{t^{N+1}} \, dt . $$
2. Trong tích phân cuối cùng, $t^{-N-1} < x^{-N-1}$ với $t > x$. Vậy tích phân nhỏ hơn $x^{-N-1} e^{-x}$.
3. Số hạng dư có dấu $(-1)^N$. Vậy $E(10)$ nằm giữa tổng $4.14955 \cdot 10^{-6}$ với bốn số hạng và tổng $4.16045 \cdot 10^{-6}$ với năm số hạng. Giá trị đúng là $4.15697 \cdot 10^{-6}$.
:::

::: solution exr:asxp-tan-x
Đặt $x_k = q - y$ với $0 < y < \frac\pi2$. Khi đó $\tan x_k = \cot y$, nên phương trình là $\tan y = \frac{1}{q - y}$, tức là $y = \arctan \frac{1}{q - y}$. Mọi sai số đều ứng với $q \to \infty$. Trước hết $y = O(\frac1q)$, vì $q - y > q - \frac\pi2$. Khi đó $\frac{1}{q - y} = \frac1q + O(q^{-3})$ và $y = \frac1q + O(q^{-3})$. Bước tiếp theo là
$$ \frac{1}{q - y} = \frac1q + \frac{y}{q^2} + O(q^{-5}) = \frac1q + \frac{1}{q^3} + O(q^{-5}) , \qquad y = \frac1q + \frac{1}{q^3} - \frac{1}{3q^3} + O(q^{-5}) . $$
Với $k = 1$, ta có $q = 4.712389$, và ba số hạng cho $4.49381$. Nghiệm chính xác là $4.4934095$.
:::

::: solution exr:asxp-erfc
1. Dùng phép thế $v = \sqrt{x^2 + u}$ với $dv = \frac{du}{2 \sqrt{x^2 + u}}$. Khi đó $\operatorname{erfc} x = \frac{1}{\sqrt\pi} \int_0^\infty \frac{e^{-x^2 - u}}{\sqrt{x^2 + u}} \, du$. Đưa thừa số $\frac1x$ ra ngoài.
2. Như trong @ex:asxp-watson, sai số của chuỗi nhị thức của $(1 + v)^{-1/2}$ sau $N$ số hạng có dấu của số hạng bị bỏ đầu tiên, và có giá trị tuyệt đối nhỏ hơn số hạng này với mỗi $v > 0$. Ta đặt $v = \frac{u}{x^2}$, nhân với $e^{-u}$ và lấy tích phân. Số hạng $(-1)^n \frac{(1/2)_n}{n!} v^n$ trở thành $(-1)^n (\frac12)_n x^{-2n}$, và tính chất của sai số vẫn giữ nguyên.
3. Thương của các số hạng bị bỏ đầu tiên ứng với $N$ và $N - 1$ số hạng là $\frac{N - 1/2}{x^2}$. Tại $x = 3$, thương này nhỏ hơn 1 với $N \le 9$. Vậy theo quy tắc này, 9 số hạng là tốt nhất. Các số hạng đó cho $0.9519006$ đối với chuỗi, và thừa số chính xác là $0.9518138$. Vậy ta được $\operatorname{erfc} 3 \approx 2.2093 \cdot 10^{-5}$ với sai số tương đối $9 \cdot 10^{-5}$.
:::

::: solution exr:asxp-derivative
1. Lấy $f(x) = e^{-x} \sin(e^{2x})$. Khi đó $|f(x)| \le e^{-x}$, và $f'(x) = 2 e^x \cos(e^{2x}) - e^{-x} \sin(e^{2x})$ không bị chặn.
2. Ta có $f(x) - f(x_0) = \int_{x_0}^x f' \, dt = b_0 x + b_1 \ln x + O(1)$, vì $f'(t) - b_0 - \frac{b_1}t = O(t^{-2})$. Vế trái bị chặn, nên $b_0 = 0$ và sau đó $b_1 = 0$. Bây giờ @prop:asxp-integration cho $a_0 - f(x) = \int_x^\infty f' \, dt \sim \sum_{n \ge 2} \frac{b_n}{n - 1} x^{1-n}$. Theo tính duy nhất, $a_{n-1} = -\frac{b_n}{n - 1}$ với $n \ge 2$, tức là $b_{n+1} = -n a_n$ với $n \ge 1$.
:::

::: solution exr:asxp-log-laplace
1. Ta có $\ln(1 + t) = \sum_{n \ge 1} \frac{(-1)^{n-1}}{n} t^n$ ở gần 0, và $\ln (1 + t) \le t$. Ở đây $\lambda = n + 1$, nên theo bổ đề Watson
$$ F(x) \sim \sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{n} \cdot \frac{n!}{x^{n+1}} = \frac{1}{x^2} - \frac{1}{x^3} + \frac{2!}{x^4} - \frac{3!}{x^5} + \cdots . $$
2. Bằng tích phân từng phần, $F(x) = \frac1x \int_0^\infty \frac{e^{-xt}}{1 + t} \, dt$, và tích phân này là $\frac1x S(\frac1x)$ theo @eq:asxp-integral-laplace. Vậy @prop:asxp-euler-error áp dụng được: sai số có dấu của số hạng bị bỏ đầu tiên, và có giá trị tuyệt đối nhỏ hơn số hạng đó.
3. Tại $x = 10$, cận nhỏ nhất với 9 và với 10 số hạng, và tổng của mười số hạng là $0.0091545632$. Sai số (tổng trừ giá trị) là $-1.8 \cdot 10^{-6}$, vì $F(10) = 0.0091563334$.
:::

::: solution exr:asxp-arctan-laplace
1. Theo @eq:asxp-geometric với $u = t^2$, sai số của $\sum_{n<N} (-1)^n t^{2n}$ là $\frac{(-1)^N t^{2N}}{1 + t^2}$. Môđun của sai số này không vượt quá $t^{2N}$. Vậy sai số sau $N$ số hạng có giá trị tuyệt đối không vượt quá $\int_0^\infty e^{-xt} t^{2N} \, dt = \frac{(2N)!}{x^{2N+1}}$.
2. Thương của các cận ứng với $N$ và $N - 1$ là $\frac{2N(2N - 1)}{100}$. Thương này bằng $0.9$ với $N = 5$ và bằng $1.32$ với $N = 6$. Vậy $N = 5$. Tổng là $0.1 - 0.002 + 0.00024 - 0.000072 + 0.00004032 = 0.09820832$. Giá trị đúng là $0.09819104$, nên sai số (tổng trừ giá trị) là $1.7 \cdot 10^{-5}$. Cận là $3.6 \cdot 10^{-5}$.
3. Lấy đạo hàm dưới dấu tích phân, ta được $G'' = \int_0^\infty e^{-xt} \frac{t^2}{1 + t^2} \, dt$, nên $G'' + G = \int_0^\infty e^{-xt} \, dt = \frac1x$. Ngoài ra $G' = -\int_0^\infty e^{-xt} \frac{t}{1 + t^2} \, dt$. Theo bổ đề Watson, các hàm $G \sim \sum g_n x^{-n}$, $G'$ và $G''$ đều có khai triển. Theo @exr:asxp-derivative, dùng hai lần, $G'' \sim \sum n(n + 1) g_n x^{-n-2}$. Các hệ số của $x^{-1}$, $x^{-2}$ và $x^{-n-2}$ cho $g_1 = 1$, $g_2 = 0$ và $g_{n+2} = -n(n + 1) g_n$. Vậy $g_{2n+1} = (-1)^n (2n)!$, và các hệ số khác bằng 0.
:::

::: solution exr:asxp-borel
Gọi $F$ là hàm của @thm:asxp-borel-ritt ứng với các hệ số $\frac{a_n}{n!}$. Với $0 < x < 1$, hàm này nhận giá trị thực. Theo biến $\zeta = \frac1z$, ta có thể dùng @thm:asxp-differentiation. Vì $\frac{d}{dz} = -\zeta^2 \frac{d}{d\zeta}$, định lý này cho $F'(z) \sim \sum_{n \ge 1} \frac{a_n}{(n-1)!} z^{n-1}$ khi $z \to 0$, đều trong một hình quạt nhỏ hơn. Bằng quy nạp, $F^{(m)}(z)$ có khai triển $\sum_{n \ge m} \frac{a_n}{(n - m)!} z^{n-m}$. Nói riêng, $F^{(m)}(x) \to a_m$ khi $x \to 0+$.

Gọi $F_1$ là hàm ứng với các hệ số $(-1)^n \frac{a_n}{n!}$. Đặt $h(x) = F(x)$ trên $(0, 1)$, $h(0) = a_0$ và $h(x) = F_1(-x)$ trên $(-1, 0)$. Khi đó $h$ trơn với $x \ne 0$, và $h^{(m)}(x) \to a_m$ khi $x \to 0$ từ cả hai phía, với mọi $m$. Ta chỉ ra $h^{(m)}(0) = a_m$ bằng quy nạp. Với $m = 0$, đây là định nghĩa. Nếu đẳng thức đúng với $m$ thì $h^{(m)}$ liên tục tại 0. Theo định lý giá trị trung bình, $\frac{h^{(m)}(x) - h^{(m)}(0)}{x} = h^{(m+1)}(\xi)$ với $\xi$ nằm giữa 0 và $x$. Vế phải tiến tới $a_{m+1}$. Vậy $h$ trơn trên $(-1, 1)$.

Cuối cùng, gọi $H$ là hàm trơn của @exr:tay-bump với $H = 0$ trên $(-\infty, 0]$ và $H = 1$ trên $[1, \infty)$. Hàm $\chi(x) = H(3 - 4|x|)$ bằng 1 với $|x| \le \frac12$ và bằng 0 với $|x| \ge \frac34$, và hàm này trơn. Vậy $f = \chi h$, với giá trị 0 khi $|x| \ge 1$, trơn trên $\mathbb{R}$, và bằng $h$ ở gần 0.
:::

::: solution exr:asxp-liouville
1. Ta có $\frac{d\xi}{dx} = x^{1/2}$. Vậy $w' = x^{1/4} W' - \frac14 x^{-5/4} W$, trong đó $W'$ là đạo hàm theo $\xi$, và
$$ w'' = x^{3/4} W'' + \Big( \frac14 - \frac14 \Big) x^{-3/4} W' + \frac{5}{16} x^{-9/4} W . $$
Biểu thức này phải bằng $xw = x^{3/4} W$. Vậy $W'' = \big( 1 - \frac{5}{16 x^3} \big) W$, và $x^3 = \frac94 \xi^2$ cho $\frac{5}{16 x^3} = \frac{5}{36 \xi^2}$.
2. Trong @thm:asxp-irregular, ta có $q_1 = 0$ và $q_2 = -\frac{5}{36}$. Với $\kappa = -1$, @eq:asxp-ode-recurrence cho $a_1 = \frac{q_2}{2} = -\frac{5}{72}$ và $a_2 = -\frac14 (2 - q_2) a_1 = \frac{385}{10368}$. Vậy một nghiệm giảm về 0 là
$$ w(x) = x^{-1/4} e^{-\xi} \Big( 1 - \frac{5}{72 \xi} + \frac{385}{10368 \xi^2} + O(\xi^{-3}) \Big) , \qquad \xi = \tfrac23 x^{3/2} . $$
3. Đặt $t = -x > 0$. Phương trình là $\frac{d^2 w}{dt^2} = -tw$. Với $\xi = \frac23 t^{3/2}$ và $w = t^{-1/4} W(\xi)$, cùng phép tính đó cho $W'' = \big( -1 - \frac{5}{36 \xi^2} \big) W$. Theo @cor:asxp-oscillating với $q_1 = 0$, các nghiệm thực là $w = t^{-1/4} \big( A \cos(\xi + \phi) + O(\xi^{-1}) \big)$ với các hằng số $A$ và $\phi$. Các nghiệm này dao động càng lúc càng nhanh, và biên độ giảm chậm.
:::

::: solution exr:asxp-x-to-x
1. Đặt $v = \ln x > 0$. Lôgarit của $x^x = y$ là $x \ln x = L$, tức là $v e^v = L$. Vậy $v = W(L)$, và $x = e^v = \frac{L}{v}$.
2. Theo @prop:asxp-lambert tại điểm $L$, ta có $W(L) = \ell - m + O(\frac m\ell)$. Vậy $\frac{\ell}{W(L)} = \frac{1}{1 - m/\ell + O(m/\ell^2)} = 1 + \frac m\ell + O \big( \frac{m^2}{\ell^2} \big)$, vì $m \ge 1$ với $y$ lớn.
3. Ta có $L = 23.0259$, $\ell = 3.13662$ và $m = 1.14315$. Một số hạng cho $7.341$, và hai số hạng cho $10.016$. Nghiệm là $x = 10$.
:::

::: solution exr:asxp-gamma-quotient
1. Với $|\operatorname{Im} t| < \pi$, số $e^t - 1$ là số thực $\le 0$ chỉ khi $t$ là số thực và $t \le 0$. Vậy lũy thừa chính $(e^t - 1)^{s-1}$ chỉnh hình trong dải này bỏ đi $(-\infty, 0]$. Lũy thừa này bị chặn khi $\operatorname{Re} t \to -\infty$, nên tích phân hội tụ với $x + a > 0$. Trước hết cho $s > 0$. Ta dời đường lấy tích phân về hai bờ của nửa trục âm. Đường tròn nhỏ quanh 0 đóng góp không quá một hằng số nhân với $r^s \to 0$. Với $t = -u$ ở bờ trên, $e^t - 1 = (1 - e^{-u}) e^{i\pi}$, và ở bờ dưới, số này là $(1 - e^{-u}) e^{-i\pi}$. Vậy vế phải là
$$ \frac{e^{-i\pi(s-1)} - e^{i\pi(s-1)}}{2\pi i} \int_0^\infty e^{-(x+a)u} (1 - e^{-u})^{s-1} \, du = \frac{\sin \pi s}{\pi} \cdot \frac{\Gamma(x + a) \Gamma(s)}{\Gamma(x + a + s)} . $$
Sau phép thế $v = e^{-u}$, tích phân cuối cùng là hàm beta (@prop:gz-beta-gamma). Theo công thức phản xạ (@thm:gz-reflection), $\frac{\sin \pi s}{\pi} \Gamma(s) = \frac{1}{\Gamma(1 - s)}$, và $x + a + s = x + b$. Với $x + a > 0$ cố định, cả hai vế của khẳng định đều là hàm nguyên theo $s$, nên chúng bằng nhau với mọi $s$ (@thm:cif-identity).
2. Hàm dưới dấu tích phân là $e^{xt} f(t)$ với $f(t) = e^{at} (e^t - 1)^{s-1} = \sum c_n t^{n + s - 1}$ ở gần 0, nên $\lambda_n = n + s$. Ta lấy đường đi vào và đi ra trên các tia $\operatorname{Arg} t = \mp (\pi - \eta)$ với $|t| \le 1$, và phần còn lại chạy về $-\infty$ trên hai đường thẳng nằm ngang. Chứng minh của @thm:asxp-loop dùng được cho đường này: chỉ phần với $|t| \ge T$ là khác, và phần đó vẫn nhỏ cỡ hàm mũ. Số hạng thứ $n$ là $\frac{c_n x^{-n-s}}{\Gamma(1 - s - n)}$, và $\frac{\Gamma(1 - s)}{\Gamma(1 - s - n)} = (-s)(-s - 1) \cdots (-s - n + 1) = (-1)^n (s)_n$. Nhân với $\Gamma(1 - s)$.
3. Biểu thức $e^{at} \big( 1 + \frac t2 + \cdots \big)^{s-1}$ cho $c_1 = a + \frac{s - 1}{2} = \frac{a + b - 1}{2}$. Vậy thương là $x^{-s} \big( 1 - \frac{s(a + b - 1)}{2x} + O(x^{-2}) \big)$. Với $a = \frac13$ và $b = -\frac13$, ta có $s = -\frac23$, và tại $x = 10$ biểu thức trong ngoặc là $1 - \frac{1}{30} = 0.96667$. Thừa số chính xác là $0.96655$.
:::

::: solution exr:asxp-series-ends
1. Ở đây $\rho = 0$, $q_2 = a$, và @eq:asxp-ode-recurrence là $a_k = \frac{k(k - 1) - a}{2 \kappa k} \, a_{k-1}$. Chuỗi kết thúc khi và chỉ khi $a = k(k - 1)$ với một số nguyên $k \ge 1$. Vậy $a \in \{0, 2, 6, 12, \dots\}$, tức là các số $m(m + 1)$ với $m \ge 0$, và khi đó có $m + 1$ số hạng. Tổng hữu hạn là một nghiệm chính xác, vì mọi hệ số trong @eq:asxp-compare đều khớp.
2. Với $a = 0$, $2$, $6$, các nghiệm $w_-$ lần lượt là $e^{-x}$, $e^{-x} \big( 1 + \frac1x \big)$ và $e^{-x} \big( 1 + \frac3x + \frac{3}{x^2} \big)$.
3. Trong mọi trường hợp khác, không $a_k$ nào bằng 0, và $\big| \frac{a_k x^{-k}}{a_{k-1} x^{1-k}} \big| = \frac{|k(k - 1) - a|}{2k |x|} \to \infty$. Vậy các số hạng không tiến tới 0.
:::

::: solution exr:asxp-half
Với $x = \frac1N$, @eq:asxp-euler-remainder là $R_N(\frac1N) = \frac{(-1)^N}{N^N} \int_0^\infty t^N e^{-t} \, \frac{N}{N + t} \, dt$. Ta so sánh thừa số cuối cùng với giá trị $\frac12$ của nó tại $t = N$:
$$ \Big| \frac{N}{N + t} - \frac12 \Big| = \frac{|N - t|}{2 (N + t)} \le \frac{|t - N|}{2N} . $$
Vì $\int_0^\infty t^{N+j} e^{-t} \, dt = (N + j)!$, trung bình của $(t - N)^2$ với trọng số $\frac{1}{N!} t^N e^{-t}$ là $(N + 1)(N + 2) - 2N(N + 1) + N^2 = N + 2$. Theo bất đẳng thức Cauchy-Schwarz, trung bình của $|t - N|$ không vượt quá $\sqrt{N + 2}$. Vậy $R_N(\frac1N) = (-1)^N \frac{N!}{N^N} \big( \frac12 + \eta \big)$ với $|\eta| \le \frac{\sqrt{N + 2}}{2N}$, và $\eta_N = 2 \eta$.

Vì vậy, ta nên cộng thêm một nửa số hạng bị bỏ đầu tiên vào tổng riêng tốt nhất. Tại $x = 0.1$, cách này cho $0.91545632 + 0.00018144 = 0.91563776$. Bây giờ sai số là $4.4 \cdot 10^{-6}$ thay cho $-1.77 \cdot 10^{-4}$.
:::

::: solution exr:asxp-log-factor
1. Cả hai vế của @eq:asxp-laplace-power đều khả vi theo $\lambda$. Đạo hàm của vế phải là $\Gamma'(\lambda) z^{-\lambda} - \Gamma(\lambda) z^{-\lambda} \operatorname{Log} z$. Ta được phép lấy đạo hàm dưới dấu tích phân (@lem:gmfn-parameter), và $\frac{d}{d\lambda} t^{\lambda - 1} = t^{\lambda - 1} \ln t$.
2. Khẳng định là
$$ \int_0^\infty e^{-zt} f(t) \, dt = \sum_{n=0}^{N-1} a_n z^{-\lambda_n} \big( \Gamma'(\lambda_n) - \Gamma(\lambda_n) \operatorname{Log} z \big) + O \big( |z|^{-\lambda_N} \ln |z| \big) . $$
Chứng minh của @thm:asxp-watson vẫn như cũ, trừ tích phân trên $(0, T)$. Với $p = |z| \sin \delta > 1$ và $u = pt$, môđun của tích phân này không vượt quá
$$ K \int_0^\infty e^{-pt} t^{\lambda_N - 1} |\ln t| \, dt \le K p^{-\lambda_N} \int_0^\infty e^{-u} u^{\lambda_N - 1} (|\ln u| + \ln p) \, du . $$
3. Ở đây $\lambda_n = n + 1$ và $a_n = (-1)^n$. Với $\Gamma'(1) = -\gamma$ và $\Gamma'(2) = 1 - \gamma$, hai số hạng là $-\frac{\gamma + \operatorname{Log} z}{z} - \frac{1 - \gamma - \operatorname{Log} z}{z^2}$. Tại $z = 10$, chúng cho $-0.28798 + 0.01880 = -0.26918$. Giá trị của tích phân là $-0.27145$.
:::

::: solution exr:asxp-watson-unique
1. *Một cận dạng hàm mũ.* Cho $0 < A |z| \le 1$, và lấy $N = \lfloor \frac{1}{A|z|} \rfloor$. Trong chứng minh của @prop:asxp-euler-error, ta đã thấy $N! \, x^N \le e x^{-1/2} e^{-1/x}$ với $x = A|z|$. Vậy $|f(z)| \le C e \, (A|z|)^{-1/2} e^{-1/(A|z|)}$. Đặt $b = \frac{1}{2A}$. Hàm $x^{-1/2} e^{-1/(2x)}$ bị chặn, nên $|f(z)| \le C' e^{-b/|z|}$ với một hằng số $C'$.

*Một nửa mặt phẳng.* Cho $R > \max(\frac1r, A)$. Với $\operatorname{Re} w \ge 0$, đặt $G(w) = f \big( \frac{1}{w + R} \big)$. Điểm $w + R$ có phần thực $\ge R$, nên $G$ chỉnh hình trong một lân cận của nửa mặt phẳng đóng, và $|G(w)| \le C' e^{-b|w + R|} \le C' e^{-b|w|}$.

*Nguyên lý Phragmén-Lindelöf.* Cho $0 < \theta < \pi$ và đặt $\kappa = b / \cos \frac\theta2$. Trên hai tia $\arg w = \pm \frac\theta2$, hàm $G(w) e^{\kappa w}$ có môđun không vượt quá $C' e^{-b|w|} e^{\kappa |w| \cos(\theta/2)} = C'$. Trong hình quạt giữa hai tia, môđun của hàm này không vượt quá $C' e^{\kappa |w|}$. Độ mở của hình quạt là $\theta$, và $1 < \frac\pi\theta$. Vậy sau một phép quay, @prop:uncp-phragmen-lindelof cho $|G(w) e^{\kappa w}| \le C'$ trong toàn bộ hình quạt. Với $u > 0$ thực, bất đẳng thức này nói rằng $|G(u)| \le C' e^{-\kappa u}$. Bây giờ cho $\theta \to \pi$. Khi đó $\kappa \to \infty$, và $G(u) = 0$. Theo định lý đồng nhất, $f = 0$.

Nếu hai hàm có cùng các hệ số và có những cận như vậy thì hiệu của chúng thỏa mãn giả thiết với các hằng số $C$ và $A$ khác. Vậy hiệu bằng 0. Chứng minh chỉ dùng các điểm có $\operatorname{Re} \frac1z \ge R$, và tập các điểm này là một đĩa tiếp xúc với trục ảo tại 0.

2. Với $|\arg z| < \frac\pi2 - \delta$, ta có $|e^{-1/z}| = e^{-\cos(\arg z)/|z|} \le e^{-\sin \delta / |z|}$. Vì $e^u \ge \frac{u^N}{N!}$ với $u > 0$, vế phải không vượt quá $N! \, \big( \frac{|z|}{\sin \delta} \big)^N$ với mỗi $N$. Vậy giả thiết đúng với $C = 1$ và $A = \frac{1}{\sin \delta}$, và hàm này khác 0.
:::

::: solution exr:asxp-table
1. Gói chương trình `examples/N23/asymptotics` có các số hạng dưới tên `Euler` và tích phân dưới tên `S`.

| $N$ | $s_N(0.05)$ | $s_N(0.1)$ | $s_N(0.2)$ |
| --- | --- | --- | --- |
| $1$ | $1$ | $1$ | $1$ |
| $2$ | $0.95$ | $0.9$ | $0.8$ |
| $5$ | $0.9544$ | $0.9164$ | $0.8704$ |
| $10$ | $0.9543706788$ | $0.9154563200$ | $0.7309926400$ |
| $15$ | $0.9543709324$ | $0.9161481144$ | $11.429$ |
| $20$ | $0.9543708985$ | $0.9076137084$ | $-5059.9$ |
| $25$ | $0.9543709303$ | $1.3551800935$ | $8.6 \cdot 10^6$ |

2. Dùng phép thế $t = \exp(u - e^{-u})$ trong @eq:asxp-integral. Hàm mới dưới dấu tích phân giảm nhanh ở cả hai đầu, và quy tắc hình thang với bước $\frac{1}{64}$ cho độ chính xác đầy đủ. Các giá trị là $S(0.05) = 0.954370909919$, $S(0.1) = 0.915633339398$ và $S(0.2) = 0.852110881424$.
3. Các giá trị $N$ tốt nhất lần lượt là 20, 10 và 5. Các sai số $s_N - S$ là $-1.15 \cdot 10^{-8}$, $-1.77 \cdot 10^{-4}$ và $1.83 \cdot 10^{-2}$. Với $x = 0.05$, chỉ $N = 1$ cho sai số lớn hơn một phần trăm. Với $x = 0.1$, đó là $N = 1$, $N = 2$ và mọi $N$ từ 21 đến 25. Với $x = 0.2$, đó là mọi $N$.
:::

::: solution exr:asxp-lean
Dùng quy nạp theo $N$. Nếu $a_n = b_n$ với $n < N$ thì hiệu của hai giả thiết ứng với $N + 1$ nói rằng $(a_N - b_N) x^{-N} = O(x^{-N-1})$. Ta nhân với $x^N$. Vậy hằng số $a_N - b_N$ là $O(\frac1x)$, và nó tiến tới 0.

```lean
import Mathlib.Analysis.Asymptotics.Lemmas
import Mathlib.Topology.Algebra.Order.Field

open Filter Asymptotics Finset

theorem expansion_unique (f : ℝ → ℝ) (a b : ℕ → ℝ)
    (ha : ∀ N, (fun x => f x - ∑ n ∈ range N, a n * x⁻¹ ^ n)
      =O[atTop] fun x => x⁻¹ ^ N)
    (hb : ∀ N, (fun x => f x - ∑ n ∈ range N, b n * x⁻¹ ^ n)
      =O[atTop] fun x => x⁻¹ ^ N) : a = b := by
  funext N
  induction N using Nat.strong_induction_on with
  | _ N ih =>
    have hs (x : ℝ) : ∑ n ∈ range N, a n * x⁻¹ ^ n
        = ∑ n ∈ range N, b n * x⁻¹ ^ n :=
      sum_congr rfl fun n hn => by rw [ih n (mem_range.1 hn)]
    have h1 : (fun x : ℝ => (a N - b N) * x⁻¹ ^ N)
        =O[atTop] fun x => x⁻¹ ^ (N + 1) := by
      refine ((hb (N + 1)).sub (ha (N + 1))).congr_left fun x => ?_
      rw [sum_range_succ, sum_range_succ, hs x]
      ring
    have h2 : (fun _ : ℝ => a N - b N) =O[atTop] fun x : ℝ => x⁻¹ := by
      refine (h1.mul (isBigO_refl (fun x : ℝ => x ^ N) atTop)).congr' ?_ ?_
      · filter_upwards [eventually_gt_atTop 0] with x hx
        rw [mul_assoc, ← mul_pow, inv_mul_cancel₀ hx.ne', one_pow, mul_one]
      · filter_upwards [eventually_gt_atTop 0] with x hx
        rw [pow_succ', mul_assoc, ← mul_pow, inv_mul_cancel₀ hx.ne', one_pow,
          mul_one]
    have h3 := tendsto_const_nhds_iff.1 (h2.trans_tendsto tendsto_inv_atTop_zero)
    linarith
```
:::
