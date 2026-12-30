---
title: "Lời giải"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/solutions.md
source_hash: "faf98d91"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eums-opening
1. Sai số là $-3.3 \cdot 10^{-7}$, nên tổng có sáu chữ số thập phân đúng.
2. Ở đây $f(x) = x^{-3}$ và $f'(N) = -3 N^{-4}$. Số hạng hiệu chỉnh là $-\frac{B_2}{2!} f'(N) = \frac{1}{4 N^4}$.
3. Tổng trên $k < n$ là toán tử áp dụng tại hai đầu mút: $\int_0^n x^2 \, dx - \frac12 n^2 + \frac{1}{12} \cdot 2n = \frac{n^3}{3} - \frac{n^2}{2} + \frac n6$. Kết quả này đúng, và mọi số hạng về sau đều bằng 0.
:::

::: answer chk:eums-bernoulli-polynomials
1. Ta có $B_3(\frac14) = \frac{1}{64} - \frac{3}{32} + \frac18 = \frac{3}{64} > 0$. Bổ đề với $m = 2$ nói rằng $B_3 > 0$ trên $(0, \frac12)$.
2. Ta có $\tilde B_1(2.75) = B_1(0.75) = 0.25$ và $\tilde B_2(-0.5) = B_2(0.5) = -\frac{1}{12}$.
3. Vế trái là $-\frac14$, và vế phải là $-\frac1\pi \sum_{k \ge 1} \frac{1}{k} \sin \frac{\pi k}{2}$. Vậy $\frac\pi4 = 1 - \frac13 + \frac15 - \cdots$, tức là chuỗi Leibniz.
:::

::: answer chk:eums-formula
1. Vế trái là $1 + 2 + 3 = 6$. Tích phân là $\frac92$, số hạng với $B_1$ là $\frac12 (3 - 0) = \frac32$, còn số hạng với $B_2$ và số hạng dư đều bằng 0, vì $f'$ là hằng số và $f'' = 0$.
2. Ta có $E_0 = \frac32 - \ln 2 - \frac34 = 0.056853$ và $T_1 = \frac{1}{12} (1 - \frac14) = 0.0625$, nên $\theta = 0.9096$.
3. Hai số hạng. Với một số hạng hiệu chỉnh, số hạng tiếp theo là $T_2 = -\frac{1}{720} \cdot 24 (b - a) = -\frac{b - a}{30} \ne 0$. Sau hai số hạng hiệu chỉnh, số hạng dư chứa $f^{(6)} = 0$.
:::

::: answer chk:eums-constants
1. Giá trị xấp xỉ là $1 - 0 - \frac12 + \frac{1}{12} = 0.58333$. Sai số nằm giữa $-\frac{1}{120}$ và 0. Thật ra sai số là $-0.0061$.
2. Công thức là $\zeta(s) = \frac12 + \frac{1}{s - 1} + \frac{s}{12} - \frac{s(s + 1)}{2} \int_1^\infty \tilde B_2(x) x^{-s-2} \, dx$. Tại $s = 0$, thừa số $s$ bằng 0, nên $\zeta(0) = -\frac12$ là giá trị đúng. Tại $s = -\frac12$, các phần đứng đầu cho $\frac12 - \frac23 - \frac{1}{24} = -0.2083$, và giá trị đúng là $-0.2079$.
3. Phần $\frac{N^{1-s}}{s - 1}$ có một cực điểm tại đó. Thặng dư của phần này là $N^0 = 1$, và mọi phần khác đều chỉnh hình tại 1. Vậy thặng dư của $\zeta$ bằng 1.
:::

::: answer chk:eums-stirling
1. Cận là $\frac{1}{360 \cdot 10^3} \sec^4 \frac\pi4 = \frac{4}{360000} = 1.1 \cdot 10^{-5}$.
2. Theo đẳng thức $\binom{2n}{n} 4^{-n} = \frac{\Gamma(n + 1/2)}{\sqrt\pi \, \Gamma(n + 1)}$ và @cor:eums-ratio với $a = \frac12$, $b = 1$, giới hạn là $\frac{1}{\sqrt\pi}$.
3. Số $\Gamma(2 + it)$ có môđun lớn hơn, gấp khoảng $|t|^{3}$ lần. Các thừa số mũ thì như nhau.
:::

::: answer chk:eums-divergence
1. Số hạng nhỏ nhất vào khoảng $e^{-10\pi} / (\pi \sqrt5) = 3.2 \cdot 10^{-15}$, nên ta được khoảng 14 chữ số thập phân.
2. Hai số hạng là $\frac{1}{1260}$ và $-\frac{1}{1680}$, nên số hạng thứ tư nhỏ hơn, bằng $0.75$ lần số hạng thứ ba. Thương của hai số hạng liên tiếp gần bằng $(2j - 1)(2j)/(2\pi)^2$, và với bước từ $j = 4$ đến $j = 5$, thương này là $1.4 > 1$. Vậy số hạng nhỏ nhất ở $j = 4$.
3. “Không”. Định lý nói về một $m$ cố định và cho một cận với mỗi $z$. Cận này tiến tới 0 khi $|z| \to \infty$ trong một hình quạt, và tiến tới vô cùng khi $m \to \infty$ với $z$ cố định.
:::

::: answer chk:eums-trapezoid
1. Cả ba giá trị là $\cos^2 0 = \cos^2 \pi = \cos^2 2\pi = 1$, nên quy tắc cho 1, còn tích phân là $\frac12$. Hàm này là hàm nguyên, nhưng $M$ tăng theo $a$ như $\frac14 e^{6\pi a}$, nhanh đúng bằng $e^{2\pi a n}$ với $n = 3$. Vậy cận không bao giờ trở nên nhỏ.
2. Dải là $|\operatorname{Im} z| < \frac\pi2$, vì $\cosh z = 0$ tại $z = \pm \frac{\pi i}{2}$. Độ lớn là một hằng số nhân với $e^{-\pi^2/h} = e^{-2\pi^2} = 2.7 \cdot 10^{-9}$. Thật ra hiệu là $3.4 \cdot 10^{-8}$.
3. Tại điểm chính giữa hai nút, $|g| \le 1$. Ở gần một nút, $g$ có một cực điểm và không bị chặn, nên các giá trị nhỏ của $f$ sẽ không đủ để qua giới hạn.
:::

::: answer chk:eums-abel-plana
1. Ta được $\frac{1}{1 - e^{-c}} - \frac1c - \frac12 = 2 \int_0^\infty \frac{\sin cy}{e^{2\pi y} - 1} \, dy$.
2. Hàm này chỉ là $O(1/|z|)$, nên không thể có $\delta > 0$ nào. Ngoài ra, cả tổng lẫn tích phân đầu tiên đều phân kỳ.
3. Giá trị là $\frac{1}{24}$, theo @eq:eums-bose-integral với $j = 1$ và $B_2 = \frac16$.
:::

::: answer chk:eums-computing
1. Ta có $|s| + 2J = 100.001 + 20$, và $120.001 / \pi = 38.2$. Vậy $N = 39$.
2. Cận đòi hỏi $\sigma + 2m + 1 > 0$, và thuật toán bắt đầu với $m = 0$. Với $\sigma = -3.5$, hãy bắt đầu với $m = 2$, và chỉ dùng cận từ đó trở đi.
3. Phép cộng trực tiếp. Các số hạng $1, 2^{-20}, 3^{-20}, 4^{-20}$ là đủ, vì phần còn lại vào khoảng $5^{-20} = 1.0 \cdot 10^{-14}$.
:::

::: answer chk:eums-link-zeta
1. Tổng chính có $\lfloor \sqrt{5000 / 2\pi} \rfloor = 28$ số hạng. Công thức Euler-Maclaurin cần $2\pi N$ lớn hơn $|s|$, nên $N$ ít nhất là 796.
2. Các giá trị tính được của hàm thực có sai số. Ta chỉ chắc chắn rằng hàm đổi dấu khi cả hai giá trị có giá trị tuyệt đối lớn hơn cận sai số của chúng. Khi không có cận, việc đổi dấu có thể là do sai số gây ra.
:::

## Bài tập

::: solution exr:eums-b4
1. Với $B_0 = 1$, $B_1 = -\frac12$, $B_2 = \frac16$, $B_3 = 0$ và $B_4 = -\frac{1}{30}$, @eq:eums-bernoulli-expansion cho $B_4(x) = x^4 + 4 \cdot (-\frac12) x^3 + 6 \cdot \frac16 x^2 - \frac{1}{30}$. Vậy $B_4(x) - B_4 = x^2 (x^2 - 2x + 1) = x^2 (1 - x)^2$.
2. Theo @eq:eums-power-sums với $m = 3$, tổng là $\frac14 (B_4(N) - B_4) = \frac14 N^2 (N - 1)^2$.
:::

::: solution exr:eums-harmonic-block
Dùng $f(x) = \frac1x$ trên $[100, 200]$, với tổng từ $a + 1$ đến $b$. Tích phân là $\ln 2$. Số hạng hiệu chỉnh thứ nhất là $\frac12 (\frac{1}{200} - \frac{1}{100}) = -\frac{1}{400}$. Số hạng thứ hai là $T_1 = \frac{1}{12} \big( \frac{1}{100^2} - \frac{1}{200^2} \big) = 6.25 \cdot 10^{-6}$. Tổng là
$$ 0.6931471805599 - 0.0025 + 0.00000625 = 0.6906534305599 . $$
Mọi đạo hàm cấp chẵn của $f$ đều dương, nên sai số nằm giữa 0 và $T_2 = -\frac{1}{120} \big( \frac{1}{100^4} - \frac{1}{200^4} \big) = -7.8 \cdot 10^{-11}$. Tổng cần tìm nằm giữa $0.6906534304818$ và $0.6906534305599$, nếu không kể sai số làm tròn ở chữ số cuối.
:::

::: solution exr:eums-factorial
Vì $\ln n! = \ln \Gamma(n) + \ln n$, @thm:eums-stirling với $m = 2$ cho
$$ \ln n! = \Big( n + \frac12 \Big) \ln n - n + \frac12 \ln 2\pi + \frac{1}{12n} - \frac{\theta}{360 n^3} , \qquad 0 \le \theta \le 1 . $$
Với $n = 100$, bốn phần đầu tiên có tổng là $363.7393755583$, và phần cuối không vượt quá $2.8 \cdot 10^{-9}$. Vậy $\ln 100!$ nằm giữa $363.7393755555$ và $363.7393755584$, và bằng $363.739376$ đến sáu chữ số thập phân.
:::

::: solution exr:eums-polynomial
1. Với $m > d$ ta có $f^{(m)} = 0$. Với $m = d \ge 1$, đạo hàm $f^{(d)}$ là một hằng số $c$, và tích phân là $c \, (b - a) \int_0^1 B_d(u) \, du = 0$ theo phần 4 của @prop:eums-bernoulli-rules. Với $d \ge 3$ lẻ và $m = d - 1$, công thức cho $m = d - 1$ và công thức cho $m = d$ chỉ khác nhau ở số hạng với $B_d = 0$. Vậy các tích phân của hai công thức, kể cả thừa số đứng trước, bằng nhau.
2. Lấy $f(x) = x^5$, $a = 0$, $b = n$ và $m = 4$. Các số hạng hiệu chỉnh là $\frac12 n^5$, $\frac{1}{12} \cdot 5 n^4$ và $-\frac{1}{720} \cdot 60 n^2$, nên
$$ \sum_{k=1}^{n} k^5 = \frac{n^6}{6} + \frac{n^5}{2} + \frac{5 n^4}{12} - \frac{n^2}{12} . $$
Với $n = 2$, vế phải là $\frac{64}{6} + 16 + \frac{80}{12} - \frac13 = 33$, và $1 + 32 = 33$.
:::

::: solution exr:eums-half
1. Đặt $u = \frac t2$. Từ $e^u = (e^u + 1) - 1$ và $e^{2u} - 1 = (e^u - 1)(e^u + 1)$ ta được
$$ \frac{t \, e^{t/2}}{e^t - 1} = \frac{2u \, e^u}{e^{2u} - 1} = 2 \cdot \frac{u}{e^u - 1} - \frac{t}{e^t - 1} . $$
Hệ số của $t^n / n!$ là $B_n(\frac12)$ ở vế trái và $2 \cdot 2^{-n} B_n - B_n$ ở vế phải.
2. Các nút của $Q_{2n}$ gồm các nút của $Q_n$ và các trung điểm, nên $M_n = 2 Q_{2n}(f) - Q_n(f)$. Theo @eq:eums-step với $m = 2$, ta có $Q_n(f) = \int_a^b f \, dx + h^2 T_1 + O(h^4)$. Đối với $Q_{2n}$, bước là $\frac h2$. Vậy
$$ M_n = \int_a^b f \, dx + \Big( \frac24 - 1 \Big) h^2 T_1 + O(h^4) , \qquad T_1 = \frac{f'(b) - f'(a)}{12} . $$
:::

::: solution exr:eums-multiplication
1. Ta cộng @eq:eums-generating tại các điểm $x + \frac km$. Tổng của cấp số nhân là $\sum_{k=0}^{m-1} e^{kt/m} = \frac{e^t - 1}{e^{t/m} - 1}$, nên
$$ \sum_{k=0}^{m-1} \frac{t \, e^{(x + k/m) t}}{e^t - 1} = \frac{t \, e^{xt}}{e^{t/m} - 1} = m \cdot \frac{(t/m) \, e^{mx \cdot t/m}}{e^{t/m} - 1} . $$
Hệ số của $t^n / n!$ ở vế phải là $m \cdot m^{-n} B_n(mx)$.
2. Lấy $x = 0$ và $m = 3$. Với $n$ chẵn, $B_n(\frac23) = B_n(\frac13)$. Vậy $B_n = 3^{n-1} (B_n + 2 B_n(\frac13))$ và $B_n(\frac13) = \frac12 (3^{1-n} - 1) B_n$. Với $n = 2$, giá trị này là $-\frac{1}{18}$.
3. Các giá trị tại hai đầu mút đều bằng $B_n$, nên quy tắc cho $\frac1m \sum_{k=0}^{m-1} B_n(\frac km) = m^{-n} B_n$. Tích phân bằng 0. Với $n$ chẵn, sai số tỉ lệ chính xác với $m^{-n}$.
:::

::: solution exr:eums-simpson
1. Dùng @eq:eums-step với $m = 3$ cho các bước $h$ và $\frac h2$. Hệ số của $h^{2j} T_j$ trong $S_n$ là $\frac{4 \cdot 4^{-j} - 1}{3}$. Hệ số này bằng 0 với $j = 1$ và bằng $-\frac14$ với $j = 2$. Vì $T_2 = -\frac{1}{720} (f'''(b) - f'''(a))$, phần chính của $S_n - \int_a^b f \, dx$ là $\frac{h^4}{2880} (f'''(b) - f'''(a))$. Các phần khác là $O(h^6)$.
2. Ở đây $f'''(x) = -6 x^{-4}$, nên $f'''(2) - f'''(1) = 5.625$, và phần chính là $\frac{5.625}{256 \cdot 2880} = 7.63 \cdot 10^{-6}$. Giá trị của quy tắc lớn hơn $\ln 2 = 0.6931471806$ một lượng $7.35 \cdot 10^{-6}$. Sau phép trừ ta có $0.6931469013$, với sai số $2.8 \cdot 10^{-7}$. Số chữ số thập phân đúng tăng từ năm lên sáu, và với $n$ lớn hơn thì ta được lợi nhiều hơn.
:::

::: solution exr:eums-sqrt
1. Đây là @eq:eums-zeta-constant với $s = -\frac12$. Phần cuối của công thức đó là $O(n^{-1/2})$.
2. Trong @prop:eums-zeta-error, lấy $s = -\frac12$, $N = 4$ và $m = 1$. Giá trị xấp xỉ là
$$ 1 + \sqrt2 + \sqrt3 + 2 - \frac23 \cdot 8 - \frac12 \cdot 2 - \frac{1}{24 \cdot 2} = -0.207902 . $$
Cận là $|T_2(-\frac12)| = \frac{1}{720} \cdot \frac12 \cdot \frac12 \cdot \frac32 \cdot 4^{-5/2} = \frac{1}{1920 \cdot 32} = 1.63 \cdot 10^{-5}$. Giá trị đúng là $-0.207886$.
3. Với $s = \frac32$, @eq:gz-asymmetric cho $\zeta(-\frac12) = 2 (2\pi)^{-3/2} \cos \frac{3\pi}{4} \, \Gamma(\frac32) \, \zeta(\frac32) = -\frac{1}{4\pi} \zeta(\frac32)$.
:::

::: solution exr:eums-glaisher
1. Đặt $f(x) = x \ln x$ trên $[1, \infty)$. Khi đó $f'(x) = \ln x + 1$, $f''(x) = \frac1x$, $f'''(x) = -\frac{1}{x^2}$ và $f^{(4)}(x) = \frac{2}{x^3}$. Vậy phần 1 của @prop:eums-constant áp dụng được với $m = 2$. Tích phân của $f$ trên $[1, n]$ là $\frac{n^2}{2} \ln n - \frac{n^2}{4} + \frac14$, và
$$ \sum_{k=1}^{n} k \ln k = C + \frac{n^2}{2} \ln n - \frac{n^2}{4} + \frac14 + \frac{n \ln n}{2} + \frac{\ln n + 1}{12} + O \Big( \frac{1}{n^2} \Big) . $$
Lấy hàm mũ của hai vế, với $\ln A = C + \frac14 + \frac{1}{12}$.
2. Với $m = 2$, phần 2 của mệnh đề cũng áp dụng được, vì $f^{(k)}(x) = (-1)^k (k - 2)! \, x^{1-k}$ với $k \ge 2$. Phần này cho
$$ \ln A = \sum_{k=1}^{n} k \ln k - \Big( \frac{n^2}{2} + \frac n2 + \frac{1}{12} \Big) \ln n + \frac{n^2}{4} - \frac{1}{720 n^2} + \frac{\theta}{5040 n^4} , \qquad 0 \le \theta \le 1 . $$
Với $n = 10$, các phần không có $\theta$ cho $0.2487544573$, và phần cuối không vượt quá $2.0 \cdot 10^{-8}$. Vậy $A$ nằm giữa $1.28242710$ và $1.28242714$, và bằng $1.282427$ đến sáu chữ số thập phân. Số này được gọi là hằng số Glaisher.
:::

::: solution exr:eums-odd
Tổng là $H_{2n} - \frac12 H_n$. Theo @eq:eums-gamma với $m = 1$, ta có $H_n = \ln n + \gamma + \frac{1}{2n} - \frac{1}{12 n^2} + O(n^{-4})$. Vậy tổng là
$$ \ln 2n + \gamma + \frac{1}{4n} - \frac{1}{48 n^2} - \frac12 \Big( \ln n + \gamma + \frac{1}{2n} - \frac{1}{12 n^2} \Big) + O(n^{-4}) , $$
và các số hạng với $\frac1n$ triệt tiêu lẫn nhau. Với $n = 10$, công thức cho $2.1332559$, và tổng là $2.1332555$.
:::

::: solution exr:eums-central-binomial
Theo công thức trong lời giải của @exr:eums-factorial, $\ln n! = (n + \frac12) \ln n - n + \frac12 \ln 2\pi + \frac{1}{12n} + O(n^{-3})$. Trong $\ln (2n)! - 2 \ln n!$, các phần đầu cho $2n \ln 2 - \frac12 \ln \pi n$, và các số hạng với $\frac1n$ cho $\frac{1}{24n} - \frac{1}{6n} = -\frac{1}{8n}$. Vậy
$$ \binom{2n}{n} = \frac{4^n}{\sqrt{\pi n}} \, e^{-1/(8n) + O(n^{-3})} , $$
và $e^{-u} = 1 - u + \frac{u^2}{2} + O(u^3)$ với $u = \frac{1}{8n}$ cho khẳng định cần chứng minh. Với $n = 10$, công thức cho $184755.1$, còn $\binom{20}{10} = 184756$. Sai số tương đối là $4.9 \cdot 10^{-6}$.
:::

::: solution exr:eums-half-ratio
1. Theo @thm:eums-stirling với $m = 3$ tại $x + \frac12$ và tại $x$,
$$ \ln q(x) = x \ln \Big( x + \frac12 \Big) - \Big( x - \frac12 \Big) \ln x - \frac12 + v \Big( x + \frac12 \Big) - v(x) + O(x^{-5}) , \qquad v(x) = \frac{1}{12x} - \frac{1}{360 x^3} . $$
Viết $\ln(x + \frac12) = \ln x + \ln(1 + \frac{1}{2x})$. Các lôgarit cho $\frac12 \ln x$ cộng với $x \ln(1 + \frac{1}{2x})$, và khai triển của hàm này bắt đầu bằng $\frac12$. Mọi phần khác là chuỗi lũy thừa theo $\frac1x$ không có số hạng hằng.
2. Tích là $\frac{\Gamma(x + 1)}{\Gamma(x)} = x$. Vậy $\ln q(x) + \ln q(x + \frac12) = \ln x$, và
$$ \frac12 \ln \Big( 1 + \frac{1}{2x} \Big) + \sum_{j=1}^{3} d_j \Big( \frac{1}{x^j} + \frac{1}{(x + \frac12)^j} \Big) = O(x^{-4}) . $$
Ta khai triển theo các lũy thừa của $\frac1x$. Hệ số của $\frac1x$ là $\frac14 + 2 d_1$, nên $d_1 = -\frac18$. Hệ số của $\frac{1}{x^2}$ là $-\frac{1}{16} - \frac12 d_1 + 2 d_2$, nên $d_2 = 0$. Hệ số của $\frac{1}{x^3}$ là $\frac{1}{48} + \frac14 d_1 - d_2 + 2 d_3$, nên $d_3 = \frac{1}{192}$.
3. Hàm mũ của $-\frac{1}{8x} + \frac{1}{192 x^3}$ là $1 - \frac{1}{8x} + \frac{1}{128 x^2} + \big( \frac{1}{192} - \frac{1}{3072} \big) \frac{1}{x^3} + O(x^{-4})$, và biểu thức trong ngoặc là $\frac{15}{3072} = \frac{5}{1024}$.
:::

::: solution exr:eums-alternating
1. Từ $e^{2t} - 1 = (e^t - 1)(e^t + 1)$ ta được $\frac{1}{e^t + 1} = \frac{1}{e^t - 1} - \frac{2}{e^{2t} - 1}$. Vậy
$$ \frac{2t}{e^t + 1} = 2 \cdot \frac{t}{e^t - 1} - 2 \cdot \frac{2t}{e^{2t} - 1} = \sum_{n=0}^{\infty} \frac{2 (1 - 2^n) B_n}{n!} t^n . $$
So sánh các hệ số của $t^{n+1}$: $\frac{E_n(0)}{n!} = \frac{2 (1 - 2^{n+1}) B_{n+1}}{(n + 1)!}$.
2. Đặt $g(x) = 2 f(2x)$. Khi đó $\sum_{k=0}^{n} g(k) - \sum_{k=0}^{2n} f(k) = \sum_{k=0}^{2n} (-1)^k f(k)$. Ta dùng @eq:eums-even-form với $m = 2$ cho $g$ trên $[0, n]$ và cho $f$ trên $[0, 2n]$. Hai tích phân của $g$ và $f$ triệt tiêu lẫn nhau. Vì $g^{(j)}(x) = 2^{j+1} f^{(j)}(2x)$, hiệu là
$$ \frac{f(0) + f(2n)}{2} + \frac{3}{12} \big( f'(2n) - f'(0) \big) - \frac{15}{720} \big( f'''(2n) - f'''(0) \big) + R(n) . $$
Ở đây $R(n)$ bằng $-\frac{1}{24}$ nhân với hiệu của các tích phân của $\tilde B_4 g^{(4)}$ và $\tilde B_4 f^{(4)}$. Vậy $|R(n)| \le \frac{1}{720} (16 + 1) \int_0^\infty |f^{(4)}| \, dx$, vì $\int_0^n |g^{(4)}(x)| \, dx = 16 \int_0^{2n} |f^{(4)}(x)| \, dx$. Các tích phân hội tụ khi $n \to \infty$, nên các tổng đến $2n$ có một giới hạn. Các tổng đến $2n + 1$ có cùng giới hạn đó, vì $f \to 0$.
3. Ta có $\frac12 E_0(0) = \frac12$, $\frac12 E_1(0) = -\frac14$, $E_2(0) = 0$ và $\frac{E_3(0)}{2 \cdot 3!} = \frac{1}{12} \cdot \frac14 = \frac{1}{48}$. Đó chính là các hệ số. Các số hạng sau số hạng thứ mười là $\sum_k (-1)^k f(k)$ với $f(x) = \frac{1}{2x + 21}$. Các số hạng hiệu chỉnh là $\frac{1}{42} + \frac{1}{2 \cdot 21^2} - \frac{1}{21^4}$. Khi cộng thêm các số hạng này, tổng của mười số hạng $0.7604599047$ trở thành $0.7853980735$, và bốn lần số này là $3.1415922940$. Sai số là $3.6 \cdot 10^{-7}$. Khi không có số hạng hiệu chỉnh, sai số là $0.1$.
:::

::: solution exr:eums-binet-second
Gọi $J(z)$ là vế phải. Ta chỉ ra rằng $J$ và $\mu$ có cùng đạo hàm cấp hai, rồi chỉ ra rằng chúng có cùng dáng điệu tại vô cùng.

*Đạo hàm của $J$.* Với $\operatorname{Re} z > 0$, ta có $\arctan \frac tz = \int_0^t \frac{z}{z^2 + u^2} \, du$ và $|z^2 + u^2| = |z + iu| \, |z - iu| \ge (\operatorname{Re} z)^2$. Vậy với $z$ trong một tập compact, hàm dưới dấu tích phân của $J$ có môđun không vượt quá một hằng số nhân với $\frac{t}{e^{2\pi t} - 1}$. Do đó $J$ chỉnh hình, và ta có thể lấy đạo hàm dưới dấu tích phân:
$$ J''(z) = i \int_0^\infty \frac{(z + it)^{-2} - (z - it)^{-2}}{e^{2\pi t} - 1} \, dt . $$

*Đạo hàm của $\mu$.* Lấy đạo hàm @eq:eums-log-gamma hai lần, ta được $(\operatorname{Log} \Gamma)''(z) = \sum_{n \ge 0} (z + n)^{-2}$. Ta áp dụng @thm:eums-abel-plana cho $w \mapsto (z + w)^{-2}$, hàm này thỏa mãn giả thiết với $\delta = 1$. Vậy
$$ (\operatorname{Log} \Gamma)''(z) = \frac1z + \frac{1}{2z^2} + J''(z) . $$
Đạo hàm cấp hai của $(z - \frac12) \operatorname{Log} z - z$ là $\frac1z + \frac{1}{2z^2}$. Theo @eq:eums-binet-definition, $\mu'' = J''$.

*Bước cuối.* Vậy $J(z) - \mu(z) = \alpha z + \beta$ với các hằng số $\alpha, \beta$. Khi $z$ thực và $z \to \infty$, ta có $|\mu(z)| \le \frac{1}{12z}$ và $0 \le J(z) \le \frac2z \int_0^\infty \frac{t}{e^{2\pi t} - 1} \, dt = \frac{1}{12z}$. Vậy $\alpha = \beta = 0$.
:::

::: solution exr:eums-smooth-periodic
1. Gọi $c_j$ là các hệ số Fourier của $f$. Tích phân từng phần $k$ lần cho $c_j = (2\pi i j)^{-k} \int_0^1 f^{(k)}(x) e^{-2\pi i j x} \, dx$ với $j \ne 0$. Vì $k \ge 2$, tổng của các $|c_j|$ hữu hạn, và $f$ là tổng của chuỗi Fourier của nó (@thm:fser-absolute-convergence). Trung bình của $e^{2\pi i j x}$ trên các nút bằng 1 nếu $j$ là một bội của $n$, và bằng 0 trong trường hợp còn lại. Vậy $D_n = \sum_{l \ne 0} c_{ln}$, và
$$ |D_n| \le \int_0^1 |f^{(k)}(x)| \, dx \cdot 2 \sum_{l=1}^{\infty} \frac{1}{(2\pi l n)^k} . $$
2. Hàm $\tilde B_{k+2}$ có $k$ đạo hàm liên tục, theo @eq:eums-periodic-derivative. Theo @exr:eums-multiplication, số $D_n$ của hàm này là $B_{k+2} \, n^{-k-2}$, và $B_{k+2} \ne 0$ vì $k + 2$ chẵn.
3. Chuỗi các đạo hàm của mỗi cấp hội tụ đều, vì $j^p e^{-\sqrt j}$ có tổng hữu hạn theo $j$. Vậy $f$ trơn, và phần 1 đúng với mọi $k$. Do đó $n^p D_n \to 0$. Theo công thức trong phần 1, $D_n = \sum_{l \ge 1} e^{-\sqrt{ln}} \ge e^{-\sqrt n}$. Với $0 < q < 1$, ta có $q^n e^{\sqrt n} \to 0$. Vậy $D_n = O(q^n)$ là sai.
:::

::: solution exr:eums-abel-plana-sharp
1. Với $z = x + iy$ và $x \ge 0$, ta có $|\sin 2\pi z| \le e^{2\pi |y|}$ và $|1 + z| \ge \frac{1}{\sqrt2} (1 + |z|)$. Đây là cận với $\delta = 0$ và $C = \sqrt2$. Với $z = iy$ và $y \to \infty$, đại lượng $|f(iy)| \, e^{-2\pi y}$ vào khoảng $\frac{1}{2y}$, và đại lượng này không phải là $O(y^{-1-\delta})$ với bất kỳ $\delta > 0$ nào.
2. Ta lấy tích phân của $\frac{e^{2\pi i z}}{1 + z}$ trên biên của phần tư hình tròn $|z| \le X$, $\operatorname{Re} z \ge 0$, $\operatorname{Im} z \ge 0$. Trên cung tròn, $|1 + z| \ge X$ và $\sin \varphi \ge \frac{2\varphi}{\pi}$, nên tích phân trên cung có môđun không vượt quá $\int_0^{\pi/2} e^{-4 X \varphi} \, d\varphi \le \frac{1}{4X}$. Khi $X \to \infty$,
$$ \int_0^\infty \frac{e^{2\pi i x}}{1 + x} \, dx = \int_0^\infty \frac{i \, e^{-2\pi y}}{1 + iy} \, dy = \int_0^\infty \frac{(i + y) \, e^{-2\pi y}}{1 + y^2} \, dy . $$
Lấy phần ảo của hai vế.
3. Mọi $f(n)$ đều bằng 0. Gọi $K$ là tích phân trong phần 2. Vì $f(\pm iy) = \pm \frac{i \sinh 2\pi y}{1 \pm iy}$, ta có $i (f(iy) - f(-iy)) = -\frac{2 \sinh 2\pi y}{1 + y^2}$. Ngoài ra $\frac{2 \sinh 2\pi y}{e^{2\pi y} - 1} = 1 + e^{-2\pi y}$. Vậy tích phân cuối của công thức, cùng với thừa số $i$, là $-\int_0^\infty \frac{1 + e^{-2\pi y}}{1 + y^2} \, dy = -\frac\pi2 - K$. Vế phải là $K + 0 - \frac\pi2 - K$.
4. Đó là bước xét cạnh phải của hình chữ nhật. Với $\delta = 0$, cận trong @eq:eums-abel-plana-right là một tích phân phân kỳ. Các bước khác vẫn đúng nếu tích phân đầu tiên được hiểu là một giới hạn. Vậy cạnh phải của hình chữ nhật đóng góp $\frac\pi2$ trong giới hạn $N \to \infty$.
:::

::: solution exr:eums-exponential-sum
Đặt $F(z) = z \cot(\pi z) \coth(\pi z)$ và $S_N = \sum_{n=1}^{N} \frac{n}{e^{2\pi n} - 1}$. Ta lấy tích phân của $F$ trên biên của hình vuông có các đỉnh $\pm X \pm iX$, trong đó $X = N + \frac12$.

*Các thặng dư.* Ở gần 0, hàm bằng $\frac{1}{\pi^2 z}$ cộng với một hàm chỉnh hình, nên thặng dư là $\frac{1}{\pi^2}$. Tại $z = \pm n$, thặng dư là $\frac1\pi n \coth \pi n$. Tại $z = \pm in$, thặng dư cũng là số đó, vì $\cot ix = -i \coth x$. Với $\coth \pi n = 1 + \frac{2}{e^{2\pi n} - 1}$, tổng của tất cả các thặng dư trong hình vuông là
$$ \frac{1}{\pi^2} + \frac4\pi \sum_{n=1}^{N} n \coth \pi n = \frac{1}{\pi^2} + \frac{2 N (N + 1)}{\pi} + \frac{8 S_N}{\pi} . $$

*Các cạnh.* Từ $\cot(iw) = -i \coth w$ và $\coth(iw) = -i \cot w$ ta được $F(iz) = -i F(z)$, nên $F(iz) \, d(iz) = F(z) \, dz$. Bốn cạnh cho bốn tích phân bằng nhau. Trên cạnh phải, $z = X + iy$ và $\cot \pi z = -\tan(i \pi y) = -i \tanh \pi y$. Ngoài ra $|\coth \pi z - 1| \le \frac{2}{e^{2\pi X} - 1}$. Vậy tích phân trên cạnh này là
$$ \int_{-X}^{X} (X + iy) (-i \tanh \pi y) \, i \, dy + o(1) = 2i \int_0^X y \tanh \pi y \, dy + o(1) , $$
vì phần chứa $X$ là hàm lẻ. Ở đây $1 - \tanh \pi y = \frac{2}{e^{2\pi y} + 1}$, và
$$ \int_0^\infty \frac{2y}{e^{2\pi y} + 1} \, dy = \int_0^\infty \Big( \frac{2y}{e^{2\pi y} - 1} - \frac{4y}{e^{4\pi y} - 1} \Big) dy = \frac{2}{24} - \frac{1}{24} = \frac{1}{24} $$
theo @eq:eums-bose-integral. Vậy tích phân trên một cạnh là $2i \big( \frac{X^2}{2} - \frac{1}{24} \big) + o(1)$.

*Đẳng thức.* Theo định lý thặng dư, tổng của các thặng dư bằng $\frac{4}{2\pi i}$ nhân với tích phân này, tức là $\frac{4}{\pi} \big( \frac{X^2}{2} - \frac{1}{24} \big) + o(1)$. Vì $X^2 = N(N + 1) + \frac14$, các số hạng với $N(N + 1)$ triệt tiêu lẫn nhau, và
$$ \frac{1}{\pi^2} + \frac{8 S_N}{\pi} = \frac4\pi \Big( \frac18 - \frac{1}{24} \Big) + o(1) = \frac{1}{3\pi} + o(1) . $$
Vậy $S_N \to \frac{1}{24} - \frac{1}{8\pi} = 0.0018779$.
:::

::: solution exr:eums-zeta-zero
1. Với $N = 10$ và $m = 5$:

| $t$ | $\lvert Z_5(\frac12 + it) \rvert$ | Cận |
| --- | --- | --- |
| $14.1$ | $0.0274632$ | $3.0 \cdot 10^{-8}$ |
| $14.134725$ | $1.24 \cdot 10^{-7}$ | $3.1 \cdot 10^{-8}$ |
| $14.17$ | $0.0280588$ | $3.2 \cdot 10^{-8}$ |

2. Ba số này chứng minh rằng $|\zeta|$ ít nhất là $0.027$ tại hai điểm ngoài và không vượt quá $1.6 \cdot 10^{-7}$ tại điểm giữa. Đây không phải là một chứng minh rằng có không điểm, vì một giá trị nhỏ chưa chắc bằng 0. Muốn chứng minh, ta cần một lần đổi dấu của một hàm thực có cùng giá trị tuyệt đối, hoặc cần định lý Rouché trên một đường tròn nhỏ mà trên đó $|Z_5|$ lớn hơn cận sai số.
3. Với $m = 10$, giá trị là $1.124 \cdot 10^{-7}$ và cận là $4.7 \cdot 10^{-13}$. Giá trị hầu như không đổi, vì điểm này không phải là không điểm. Không điểm ở $t = 14.1347251417$ đến mười chữ số thập phân.
:::

::: solution exr:eums-lean
Lấy $u(x) = x - \frac12$ và $v = f$. Định lý cho $u(1) f(1) - u(0) f(0) - \int_0^1 1 \cdot f(x) \, dx$.

```lean
import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts

theorem euler_maclaurin_one (f f' : ℝ → ℝ)
    (hf : ∀ x, HasDerivAt f (f' x) x) (hc : Continuous f') :
    ∫ x in (0 : ℝ)..1, (x - 1 / 2) * f' x =
      (f 0 + f 1) / 2 - ∫ x in (0 : ℝ)..1, f x := by
  have h := intervalIntegral.integral_mul_deriv_eq_deriv_mul
    (a := 0) (b := 1) (u := fun x => x - 1 / 2) (u' := fun _ => 1)
    (v := f) (v' := f')
    (fun x _ => (hasDerivAt_id x).sub_const (1 / 2))
    (fun x _ => hf x) intervalIntegrable_const
    (hc.intervalIntegrable 0 1)
  rw [h]
  simp only [one_mul]
  ring
```
:::
