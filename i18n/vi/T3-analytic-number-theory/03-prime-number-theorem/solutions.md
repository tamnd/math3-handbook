---
title: "Lời giải"
source: content/T3-analytic-number-theory/03-prime-number-theorem/solutions.md
source_hash: "bd14e94a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:anpt-opening
1. Khoảng $\frac{1000}{\log 10^8} = 54.3$.
2. Tại $x = 10$ các sai số là $0.3$ và $1.1$, nên $\frac{x}{\log x}$ tốt hơn. Nó vẫn tốt hơn tại $10^2$, với $3.3$ so với $4.1$. Từ dòng $10^3$ trở đi thì $\operatorname{li}(x)$ tốt hơn.
3. Năm giá trị không quyết định được một giới hạn. Các giá trị lớn hơn 1 mà giảm dần có thể có giới hạn 1, và từ $10^3$ trở đi các giá trị này quả thật giảm dần.
:::

::: answer chk:anpt-equivalents
1. Đó là $4, 8, 16, 32, 64$, rồi $9, 27, 81$, và $25$ và $49$. Có mười lũy thừa như vậy.
2. Lấy $x = p_n$. Khi đó $n \ge \frac{c\, p_n}{\log p_n}$, nên $\log n \ge \log p_n - \log \log p_n + \log c$. Ngoài ra $n \le p_n$. Chia cho $\log p_n$. Cả hai cận của $\frac{\log n}{\log p_n}$ đều tiến tới 1.
3. Ta có $\frac{x}{\log x - a} = \frac{x}{\log x} \cdot \frac{1}{1 - a/\log x} = \frac{x}{\log x} + \frac{ax}{\log^2 x} + O_a\big( \frac{x}{\log^3 x} \big)$. Vậy $a = 1$.
:::

::: answer chk:anpt-line
1. Thặng dư bằng 1 tại $s = 1$, và bằng $-m$ tại một không điểm bội $m$.
2. Ta dùng nó khi nói rằng $\frac{s}{s - 1}$ bị chặn ở gần $1 + it$, và rằng phần kỳ dị duy nhất ở đó đến từ một không điểm. Với $t = 0$, hàm $\Phi$ chỉnh hình tại 1. Khi đó cả hai giới hạn đều bằng 0, và lập luận không cho ta điều gì.
3. Giới hạn trên của $(\sigma - 1)\, \lvert \Phi(\sigma + it) \rvert$ không vượt quá $\frac{\lvert 1 + it \rvert}{10} \le \frac{\sqrt{82}}{10} < 1$. Giới hạn này cũng bằng $m$, và $m$ là một số nguyên. Vậy $m = 0$: không có không điểm nào như thế.
:::

::: answer chk:anpt-tauberian
1. Thừa số này cần trên $C_+$, và cần cho $g_T$ trên $C_-'$. Nếu không có nó thì cận của hàm dưới dấu tích phân trên $C_+$ là $\frac{B e^{-xT}}{x} \cdot e^{xT} \cdot \frac1R = \frac{B}{xR}$. Cận này không bị chặn ở gần $\pm iR$, và tích phân của nó trên $C_+$ phân kỳ.
2. Ta có $g(z) = \frac{1}{z + 1}$, và hàm này chỉnh hình với $z \ne -1$. Hiệu bằng $1 - (1 - e^{-T}) = e^{-T}$.
3. Ta có $F(s) = \sum_{k \ge 0} 2^{-ks} = \frac{1}{1 - 2^{-s}}$, và mọi cực điểm của nó đều có $\sigma = 0$. Vậy giả thiết đúng với $c = 0$. Ở đây $A(x) = \lfloor \frac{\log x}{\log 2} \rfloor + 1$, và $\frac{A(x)}{x} \to 0$.
:::

::: answer chk:anpt-wiener-ikehara
1. Các tích là $8$, $2 \cdot 4$, $4 \cdot 2$ và $2 \cdot 2 \cdot 2$, nên $h(8) = 4$. Quy tắc cho $h(1) + h(2) + h(4) = 1 + 1 + 2 = 4$. (Trong quy tắc này, $d$ là tích của mọi thừa số trừ thừa số cuối cùng.)
2. Trong Bước 1, khi chứng minh cận yếu, và trong các Bước 4 và 5. Bước 2 và Bước 4 dùng việc $A(x) \ge 0$.
3. Không. Với mỗi $c$, hàm $F(s) - \frac{c}{s - 1}$ không bị chặn ở gần $s = 1$, nên nó không có thác triển liên tục tới điểm này.
:::

::: answer chk:anpt-mobius
1. Các giá trị là $1, -1, -1, 0, -1, 1, -1, 0, 0, 1$, và $M(10) = -1$. Tổng thứ hai là $1 - \frac12 - \frac13 - \frac15 + \frac16 - \frac17 + \frac{1}{10} = \frac{19}{210} = 0.0905$.
2. Các số không có ước chính phương có mật độ $\frac{6}{\pi^2}$. Số lượng của hai loại số này chênh nhau $M(x) = o(x)$. Vậy mỗi loại có mật độ $\frac{3}{\pi^2} = 0.304$.
3. Vẫn là $-2\gamma$, vì chuỗi $\sum \frac{\mu(n)}{n}$ hội tụ về 0.
:::

::: answer chk:anpt-selberg
1. Các giá trị là $0$, $\log^2 2$, $\log 2 \log 4 + \log^2 2 = 3 \log^2 2$, $2 \log 2 \log 3$ và $0$. Với $n = 6$, tổng trên các ước $1, 2, 3, 6$ là $\log^2 2 + \log^2 3 + 2 \log 2 \log 3 = (\log 2 + \log 3)^2 = \log^2 6$.
2. Với các số $n$ có đúng một hoặc đúng hai thừa số nguyên tố khác nhau.
3. Ta có $h(1) = 4\gamma^2 - 2\gamma = 0.178$ và $\log^2 1 = 0$. $h(2) = 2 \log 2 - 4\gamma + 4\gamma^2 = 0.410$ và $\log^2 2 = 0.480$. Nói chung hai hàm không gần nhau. Với $n$ nguyên tố ta có $h(n) = 2 \log n - 4\gamma + 4\gamma^2$, và khi $n$ lớn, giá trị này nhỏ hơn $\log^2 n$ rất nhiều. Chỉ các tổng của chúng là gần như nhau.
:::

::: answer chk:anpt-uses
1. Hiệu $\pi(10^{100}) - \pi(10^{99})$ vào khoảng $\frac{10^{100}}{100 \log 10} - \frac{10^{99}}{99 \log 10} = 3.9 \cdot 10^{97}$.
2. Căn này bằng $e^{\theta(n)/n}$, và nó tiến tới $e$.
3. Có, vì chỉ có $\pi(\sqrt x)$ bình phương. Với $x = 10^6$ có $\pi(1000) = 168$ bình phương như vậy.
:::

::: answer chk:anpt-computing
1. Ở đây $a = \pi(\sqrt{30}) = 3$. Ta được $\phi(30, 1) = 15$, $\phi(30, 2) = 15 - \phi(10, 1) = 10$ và $\phi(30, 3) = 10 - \phi(6, 2) = 10 - 2 = 8$. Vậy $\pi(30) = 8 + 3 - 1 = 10$.
2. Ta có $V = \{100, 50, 33, 25, 20, 16, 14, 12, 11, 10, 9, 8, \dots, 1\}$. Với $p = 7$ chỉ các phần tử $v \ge 49$ có giá trị thay đổi, và đó là 100 và 50.
3. Khi vòng lặp tới $p$, mọi số nguyên tố nhỏ hơn $p$ đã được dùng. Vậy mọi hợp số không vượt quá $p$ đã bị loại, vì mỗi số đó có một thừa số nguyên tố nhỏ hơn $p$. Khi đó $S(p) = \pi(p)$ và $S(p - 1) = \pi(p - 1)$. Hai giá trị này khác nhau khi và chỉ khi $p$ là số nguyên tố.
:::

## Bài tập

::: solution exr:anpt-prime-sum
Phép lấy tổng từng phần với các số hạng bằng 1 tại các số nguyên tố và $f(t) = t$ cho $\sum_{p \le x} p = x\, \pi(x) - \int_2^x \pi(t)\, dt$. Số hạng thứ nhất là $\sim \frac{x^2}{\log x}$.

Tích phân từng phần cho $\int_2^x \frac{t}{\log t}\, dt = \frac{x^2}{2 \log x} - \frac{2}{\log 2} + \frac12 \int_2^x \frac{t}{\log^2 t}\, dt$. Phần của tích phân cuối tới $\sqrt x$ không vượt quá $\frac{x}{\log^2 2}$, và phần từ đó trở đi không vượt quá $\frac{x^2}{\log^2 \sqrt x}$. Vậy $\int_2^x \frac{t}{\log t}\, dt \sim \frac{x^2}{2 \log x}$. Tích phân này tiến tới vô cực và $\pi(t) \sim \frac{t}{\log t}$, nên ta cũng có $\int_2^x \pi(t)\, dt \sim \frac{x^2}{2 \log x}$. Hiệu của hai số hạng là $\sim \frac{x^2}{2 \log x}$.

Với $x = 10^6$ tổng bằng $37\,550\,402\,023$, và tỉ số là $1.0376$.
:::

::: solution exr:anpt-log-square
Tích phân từng phần cho $\int_2^x \frac{dt}{\log^2 t} = \frac{x}{\log^2 x} - \frac{2}{\log^2 2} + 2 \int_2^x \frac{dt}{\log^3 t}$. Ta cắt tích phân cuối tại $\sqrt x$. Tích phân này không vượt quá $\frac{\sqrt x}{\log^3 2} + \frac{x}{\log^3 \sqrt x} = \frac{\sqrt x}{\log^3 2} + \frac{8x}{\log^3 x}$. Cả hai số hạng và hằng số đều là $O\big( \frac{x}{\log^3 x} \big)$ với $x \ge 2$.

Với $x = 10^6$ tích phân bằng $6247.0$, và $\frac{x}{\log^2 x} = 5239.2$. Sai số vẫn còn lớn, vì $\frac{2}{\log x}$ bằng $0.14$.
:::

::: solution exr:anpt-doubling
Áp dụng @cor:anpt-short-intervals với $\varepsilon = 1$, ta được $\pi(2x) - \pi(x) \sim \frac{x}{\log x} \sim \pi(x)$. Với $x = 10^6$ có $70\,435$ số nguyên tố trong $(x, 2x]$, và $\frac{70\,435}{78\,498} = 0.897$.
:::

::: solution exr:anpt-powers-of-two
Không. Giả sử có một lũy thừa như vậy với mọi $n \ge n_0$. Các $n$ khác nhau cho các lũy thừa khác nhau. Khi đó các cặp $p_n, p_{n + 1}$ với $n \ge n_0$ và $p_{n + 1} \le x$ cho ít nhất $\pi(x) - n_0$ lũy thừa của 2 không vượt quá $x$. Nhưng chỉ có $\lfloor \frac{\log x}{\log 2} \rfloor + 1$ lũy thừa của 2 không vượt quá $x$. Số này nhỏ hơn $\pi(x) - n_0$ khi $x$ lớn, vì $\pi(x) \sim \frac{x}{\log x}$.
:::

::: solution exr:anpt-transfer-log
Dùng @prop:anpt-transfer với $E(x) = \frac{x}{\log^2 x}$. Ta có $\frac{E(x)}{\log x} = \frac{x}{\log^3 x}$, và $\frac{\sqrt x}{\log x}$ nhỏ hơn một hằng số nhân với đại lượng này. Tích phân là $\int_2^x \frac{dt}{\log^4 t}$. Ta cắt nó tại $\sqrt x$: tích phân không vượt quá $\frac{\sqrt x}{\log^4 2} + \frac{16x}{\log^4 x} = O\big( \frac{x}{\log^3 x} \big)$.
:::

::: solution exr:anpt-minus-one
1. Với $\log x \ge 2 \lvert a \rvert$, chuỗi hình học cho $\frac{x}{\log x - a} = \frac{x}{\log x} + \frac{ax}{\log^2 x} + O_a\big( \frac{x}{\log^3 x} \big)$. Theo @prop:anpt-li-expansion với $K = 2$ và theo giả thiết, $\pi(x) = \frac{x}{\log x} + \frac{x}{\log^2 x} + O\big( \frac{x}{\log^3 x} \big)$. Ta trừ hai đẳng thức cho nhau. Với $a \ne 1$ hiệu có cỡ $\frac{x}{\log^2 x}$, còn với $a = 1$ hiệu là $O\big( \frac{x}{\log^3 x} \big)$. Vậy $a = 1$ là tốt nhất khi $x$ lớn.
2. Các hiệu $\pi(x) - \frac{x}{\log x - a}$ được cho trong bảng sau.

| $x$ | $a = 1$ | $a = 1.08366$ |
| --- | --- | --- |
| $10^6$ | $467.6$ | $-45.2$ |
| $10^{12}$ | $57\,718\,368$ | $-60\,615\,397$ |

Tại $10^6$ giá trị của Legendre tốt hơn mười lần. Tại $10^{12}$ hai giá trị gần như tốt ngang nhau, và $a = 1$ tốt hơn một chút.
:::

::: solution exr:anpt-dense
Cho $0 < a < b$. Ta tìm các số nguyên tố với $a < \frac pq < b$. Đặt $\varepsilon = \frac{b - a}{2a}$, khi đó $(1 + \varepsilon)\, a = \frac{a + b}{2} < b$. Lấy một số nguyên tố $q$ lớn đến mức $aq \ge x_0(\varepsilon)$. Theo @cor:anpt-short-intervals, có một số nguyên tố $p$ với $aq < p \le (1 + \varepsilon)\, aq < bq$. Chia cho $q$ ta được điều phải chứng minh.
:::

::: solution exr:anpt-reciprocal-log
1. Do $p_n \sim n \log n$, ta có $p_n \ge \frac12 n \log n$ khi $n$ lớn, và ngoài ra $p_n \ge n$. Vậy $\frac{1}{p_n \log p_n} \le \frac{2}{n \log^2 n}$ khi $n$ lớn. Chuỗi $\sum \frac{1}{n \log^2 n}$ hội tụ, vì $\int_2^\infty \frac{dt}{t \log^2 t}$ hữu hạn.
2. Đặt $f(t) = \frac{1}{t \log t}$, khi đó $-f'(t) = \frac{\log t + 1}{t^2 \log^2 t}$. Lấy tổng từng phần giữa $x$ và $Y$, rồi cho $Y \to \infty$, ta được
$$ \sum_{p > x} \frac{1}{p \log p} = -\frac{\pi(x)}{x \log x} + \int_x^\infty \pi(t)\, \frac{\log t + 1}{t^2 \log^2 t}\, dt . $$
Số hạng thứ nhất là $O\big( \frac{1}{\log^2 x} \big)$. Hàm dưới dấu tích phân là $\frac{1 + o(1)}{t \log^2 t}$ khi $t \to \infty$, nên tích phân bằng $\frac{1 + o(1)}{\log x}$.

Với $x = 10^7$ ta có $\frac{1}{\log x} = 0.0620$. Vậy cả tổng vào khoảng $1.5746 + 0.0620 = 1.6366$. Chuỗi hội tụ chậm: các số nguyên tố không vượt quá $10^7$ còn để lại sai số $0.06$. Chính định lý số nguyên tố cho ta biết sai số này.
:::

::: solution exr:anpt-mobius-to-psi
Đặt $F(y) = \sum_{n \le y} f(n)$ với $f = \log - \tau + 2\gamma$. Theo @eq:ands-log-factorial và @thm:ands-divisor, các số hạng chính của ba tổng là $y \log y - y$, $-y \log y - (2\gamma - 1)\, y$ và $2\gamma y$. Tổng của chúng bằng 0. Vậy có một hằng số $C$ sao cho $\lvert F(y) \rvert \le C \sqrt y$ với $y \ge 1$.

Ta cộng @eq:anpt-mobius-bridge theo $n \le x$, và dùng @lem:ands-hyperbola với $\frac xz$ và $z$, trong đó $z \ge 1$ cố định và $x \ge z$:
$$ \psi(x) - \lfloor x \rfloor = \sum_{a \le x/z} \mu(a)\, F\Big( \frac xa \Big) + \sum_{b \le z} f(b)\, M\Big( \frac xb \Big) - M\Big( \frac xz \Big)\, F(z) - 2\gamma . $$
Giá trị tuyệt đối của tổng thứ nhất không vượt quá $C \sqrt x \sum_{a \le x/z} \frac{1}{\sqrt a} \le C \sqrt x \cdot 2 \sqrt{\frac xz} = \frac{2Cx}{\sqrt z}$. Tổng thứ hai có hữu hạn số hạng, và mỗi số hạng là $o(x)$ khi $x \to \infty$, vì $M(x) = o(x)$ và $b$ bị chặn. Số hạng thứ ba cũng là $o(x)$. Vậy
$$ \limsup_{x \to \infty} \frac{\lvert \psi(x) - \lfloor x \rfloor \rvert}{x} \le \frac{2C}{\sqrt z} $$
với mọi $z \ge 1$. Cho $z \to \infty$. Giới hạn trên bằng 0, và $\psi(x) \sim x$.
:::

::: solution exr:anpt-k-primes
Với $k = 1$, đây là định lý số nguyên tố. Xét $k \ge 2$, và đặt $j = k - 1$ và $l = \log \log x$. Mọi hằng số đều phụ thuộc vào $k$.

*Hai tổng.* Gọi $\Omega(m)$ là số thừa số nguyên tố của $m$, kể cả bội, và $S(x) = \sum \frac1m$ là tổng trên mọi $m \le x$ với $\Omega(m) = j$. Ta chứng tỏ $S(x) = \frac{l^j}{j!} + O(l^{j - 1})$. Đặt $P(x) = \sum_{p \le x} \frac1p = l + O(1)$ (@thm:ands-mertens). Một số $m$ có $j$ thừa số nguyên tố khác nhau đến từ đúng $j!$ bộ có thứ tự các số nguyên tố, còn mọi số $m$ khác đến từ ít bộ hơn. Vậy $j!\, S(x) \ge P(x^{1/j})^j = (l + O(1))^j$. Theo chiều ngược lại, các $m$ có các thừa số nguyên tố khác nhau đóng góp không quá $P(x)^j$ vào $j!\, S(x)$. Các $m$ còn lại (không có số nào khi $j = 1$) có dạng $p^2 m'$ với $\Omega(m') = j - 2$, và chúng đóng góp không quá $j! \sum_p \frac{1}{p^2} \cdot P(x)^{j - 2} = O(l^{j - 1})$.

Cũng theo cách đó, với các bộ có thứ tự và $\log m = \log p_1 + \dots + \log p_j$,
$$ \sum_{m \le x,\ \Omega(m) = j} \frac{\log m}{m} \le j \sum_{p \le x} \frac{\log p}{p} \cdot P(x)^{j - 1} = O(l^{j - 1} \log x) . $$

*Cận trên.* Viết $n = mq$, trong đó $q$ là thừa số nguyên tố lớn nhất của $n$. Khi đó $\Omega(m) = j$, và mỗi số nguyên tố trong $m$ không vượt quá $q \le \frac xm$. Vậy $m \le \big( \frac xm \big)^{k - 1}$, từ đó $m \le x^{1 - 1/k}$ và $\frac xm \ge x^{1/k}$. Vậy $\pi_k(x) \le \sum_m \pi(\frac xm)$, với tổng trên các $m$ này. Lấy $\varepsilon > 0$. Khi $x$ lớn, mọi $\pi(\frac xm)$ đều không vượt quá $(1 + \varepsilon) \frac{x}{m \log(x/m)}$. Với $u = \frac{\log m}{\log x} \le 1 - \frac1k$ ta có $\log \frac xm = (1 - u) \log x$ và $\frac{1}{1 - u} = 1 + \frac{u}{1 - u} \le 1 + ku$. Vậy
$$ \pi_k(x) \le \frac{(1 + \varepsilon)\, x}{\log x} \Big( S(x) + \frac{k}{\log x} \sum_{m \le x,\ \Omega(m) = j} \frac{\log m}{m} \Big) = \frac{(1 + \varepsilon)\, x}{\log x} \Big( \frac{l^j}{j!} + O(l^{j - 1}) \Big) . $$

*Cận dưới.* Chỉ lấy các $m \le y = x^{1/(2k)}$ với $\Omega(m) = j$, và các số nguyên tố $q$ với $y < q \le \frac xm$. Khi đó $q$ là thừa số nguyên tố lớn nhất của $mq$, nên các cặp khác nhau cho các $n$ khác nhau. Từ đó ta được $\pi_k(x) \ge \sum_{m \le y} \big( \pi(\frac xm) - y \big) \ge (1 - \varepsilon) \frac{x}{\log x}\, S(y) - y^2$ khi $x$ lớn. Ở đây $y^2 \le \sqrt x$, và $\log \log y = l - \log 2k$. Vậy $S(y) = \frac{l^j}{j!} + O(l^{j - 1})$. Vì $\varepsilon$ là một số dương tùy ý, ta được điều phải chứng minh.
:::

::: solution exr:anpt-newman-power
Chọn $R$ với $0 < R < 1$ sao cho đĩa đóng $\lvert w - 1 \rvert \le R$ nằm trong tập mở đã cho. Giả sử $\lvert f(w) \rvert \le B$ trên đĩa này. Đặt $f_N(w) = \sum_{n < N} a_n w^n$, và
$$ K(w) = \frac{(w - w_+)(w - w_-)}{R^2} , \qquad K(1) = \frac{\lvert 1 - w_+ \rvert^2}{R^2} = 1 . $$
Điểm 0 nằm ngoài đĩa. Vậy với $C$ là đường tròn $\lvert w - 1 \rvert = R$, định lý thặng dư cho
$$ f(1) - f_N(1) = \frac{1}{2\pi i} \oint_C \big( f(w) - f_N(w) \big)\, w^{-N} K(w)\, \frac{dw}{w - 1} . $$

*Thừa số.* Đặt $w = 1 + Re^{i\varphi}$ và $w_\pm = 1 + Re^{\pm i\varphi_0}$. Khi đó $\lvert w \rvert^2 = 1 + 2R \cos \varphi + R^2$, và giá trị này bằng 1 khi $\varphi = \varphi_0$. Vậy $\lvert w \rvert^2 - 1 = 2R(\cos \varphi - \cos \varphi_0)$. Ngoài ra $(e^{i\varphi} - e^{i\varphi_0})(e^{i\varphi} - e^{-i\varphi_0}) = e^{i\varphi}(2 \cos \varphi - 2 \cos \varphi_0)$. Vậy
$$ \lvert K(w) \rvert = \lvert 2 \cos \varphi - 2 \cos \varphi_0 \rvert = \frac{\big\lvert \lvert w \rvert^2 - 1 \big\rvert}{R} . $$
Ta viết $r = \lvert w \rvert$. Trên $C$ ta có $\frac{\lvert dw \rvert}{\lvert w - 1 \rvert} = d\varphi$, nên nếu hàm dưới dấu tích phân, không kể $\frac{dw}{w - 1}$, có cận $b$ thì đóng góp không vượt quá $b$.

*Bên trong đường tròn đơn vị.* Gọi $\varepsilon_N$ là cận trên đúng của $\lvert a_n \rvert$ với $n \ge N$. Với $r < 1$ ta có $\lvert f(w) - f_N(w) \rvert \le \varepsilon_N \frac{r^N}{1 - r}$. Cận là $\frac{\varepsilon_N}{1 - r} \cdot \frac{1 - r^2}{R} \le \frac{2\varepsilon_N}{R}$, và cận này tiến tới 0.

*Bên ngoài, phần chứa $f$.* Với $r > 1$ ta có $r \le 1 + R \le 2$, nên $\lvert K(w) \rvert \le \frac{3(r - 1)}{R}$. Với $j \ge 1$ ta có $r^j \ge 1 + j(r - 1)$, nên $r^{-j}(r - 1) \le \frac1j$. Lấy $j = N$, ta được cận $\frac{3B}{RN}$, và cận này tiến tới 0.

*Bên ngoài, phần chứa $f_N$.* Cận là $\frac3R \sum_{n < N} \lvert a_n \rvert\, r^{-(N - n)}(r - 1)$. Cố định một số $H$, và lấy $N > H$. Các số hạng với $n \ge H$ đóng góp không quá $\varepsilon_H \sum_{j \ge 1} r^{-j}(r - 1) = \varepsilon_H$. Các số hạng với $n < H$ đóng góp không quá $\frac{\varepsilon_0 H}{N - H}$. Khi $N \to \infty$, giới hạn trên của phần này không vượt quá $\frac{3 \varepsilon_H}{R}$. Điều này đúng với mọi $H$, và $\varepsilon_H \to 0$. Vậy giới hạn bằng 0.

Mọi phần đều tiến tới 0, và $f_N(1) \to f(1)$. Điều kiện $a_n \to 0$ là cần: với $a_n = (-1)^n$, hàm $\frac{1}{1 + w}$ chỉnh hình tại 1, nhưng chuỗi phân kỳ.
:::

::: solution exr:anpt-liouville
*Cách thứ nhất.* Các số $1 + \lambda(n)$ bằng 0 hoặc 2, và các tổng của chúng là $\lfloor x \rfloor + L(x) = O(x)$. Theo @exr:ands-squarefree-series, chuỗi của $\lambda(n)$ là $\frac{\zeta(2s)}{\zeta(s)}$. Hàm $\zeta(2s)$ chỉnh hình với $\sigma > \frac12$, và $\frac{1}{\zeta(s)}$ chỉnh hình trên một tập mở chứa mọi $s$ với $\sigma \ge 1$. Vậy $\zeta(s) + \frac{\zeta(2s)}{\zeta(s)}$ thỏa mãn giả thiết của @thm:anpt-tauberian với $c = 1$. Từ đó ta được $\lfloor x \rfloor + L(x) \sim x$, nên $L(x) = o(x)$.

*Cách thứ hai.* Viết $n = d^2 m$. Công thức của $\lambda$ cho $L(x) = \sum_{d \le \sqrt x} M\big( \frac{x}{d^2} \big)$. Lấy $\varepsilon > 0$. Có một hằng số $C_\varepsilon$ sao cho $\lvert M(y) \rvert \le \varepsilon y + C_\varepsilon$ với mọi $y \ge 1$. Vậy $\lvert L(x) \rvert \le \varepsilon x \sum_d \frac{1}{d^2} + C_\varepsilon \sqrt x$, và $\limsup \frac{\lvert L(x) \rvert}{x} \le \varepsilon\, \zeta(2)$. Điều này đúng với mọi $\varepsilon > 0$.

Các giá trị là $L(10^2) = -2$, $L(10^4) = -94$ và $L(10^6) = -530$.
:::

::: solution exr:anpt-one-sided
1. Đặt $b_n = a_n + 1 \ge 0$. Các tổng là $A(x) + \lfloor x \rfloor = O(x)$, chuỗi là $F(s) + \zeta(s)$, và hằng số là $c + 1$. Theo phần (b), $\frac{A(x) + \lfloor x \rfloor}{x} \to c + 1$. Trừ đi giới hạn $\frac{\lfloor x \rfloor}{x} \to 1$, ta được điều phải chứng minh.
2. Ta có thể giả sử $K > 0$. Chuỗi của $\overline{a_n}$ là $\overline{F(\bar s)}$. Chuỗi này thác triển được theo cùng cách, tới ảnh đối xứng của tập mở đã cho, với hằng số $\bar c$. Vậy chuỗi của $\operatorname{Re} a_n = \frac12 (a_n + \overline{a_n})$ có hằng số $\operatorname{Re} c$, và chuỗi của $\operatorname{Im} a_n$ có hằng số $\operatorname{Im} c$. Các số $\frac{\operatorname{Re} a_n}{K}$ và $\frac{\operatorname{Im} a_n}{K}$ là số thực và không nhỏ hơn $-1$. Ta áp dụng phần 1 cho từng dãy rồi nhân với $K$.
3. Các số hạng là $a_n = -n$ với $n$ chẵn. Chúng không bị chặn dưới, nên không có bội dương nào của dãy thỏa mãn điều kiện của phần 1.
:::

::: solution exr:anpt-ordered-products
1. Với $s > 1$ thực, mỗi số hạng $n^{-s}$ với $n \ge 2$ đều giảm, nên $\zeta$ giảm ngặt và liên tục. Hàm này tiến tới vô cực khi $s \to 1$ và tiến tới 1 khi $s \to \infty$. Vậy nó nhận giá trị 2 đúng một lần. Với $\sigma > \rho$ ta có $\lvert \zeta(s) - 1 \rvert \le \zeta(\sigma) - 1 < 1$. Số các tích của $n$ có $k$ thừa số là hệ số của $n^{-s}$ trong $(\zeta(s) - 1)^k$. Tại điểm thực $\sigma$, mọi số hạng đều $\ge 0$ và tổng theo $k$ hữu hạn. Vậy ta có thể đổi thứ tự lấy tổng theo $n$ và theo $k$ tại $s$, và @eq:anpt-ordered-series đúng với $\sigma > \rho$.
2. Giả sử $\zeta(\rho + it) = 2 = \zeta(\rho)$. Phần thực của hiệu là $\sum_{n \ge 1} n^{-\rho} \big( 1 - \cos(t \log n) \big) = 0$. Mọi số hạng đều $\ge 0$, nên mọi số hạng đều bằng 0. Với $n = 2$ và $n = 3$, điều này nghĩa là $t \log 2 = 2\pi a$ và $t \log 3 = 2\pi b$ với các số nguyên $a$ và $b$. Nếu $t \ne 0$ thì $a$ và $b$ khác 0 và cùng dấu. Khi đó $a \log 3 = b \log 2$, nên $3^{\lvert a \rvert} = 2^{\lvert b \rvert}$. Điều này mâu thuẫn với sự phân tích duy nhất ra thừa số nguyên tố. Vậy $t = 0$.
3. Ta có $\zeta'(\rho) = -\sum \frac{\log n}{n^\rho} < 0$, nên $2 - \zeta(s)$ có một không điểm đơn tại $\rho$. Theo các phần 1 và 2, hàm này không có không điểm nào khác với $\sigma \ge \rho$. Vậy $F(s) - \frac{c}{s - \rho}$ với $c = -\frac{1}{\zeta'(\rho)}$ chỉnh hình trên một tập mở chứa mọi $s$ với $\sigma \ge \rho$. Nói riêng, hàm này thuộc lớp $C^1$ cho tới đường thẳng. Theo @prop:ands-integral-formula và @cor:anpt-ikehara-power, $\sum_{n \le x} h(n) \sim C x^\rho$ với $C = \frac c\rho = -\frac{1}{\rho\, \zeta'(\rho)}$. Với $\rho = 1.728647$ và $\zeta'(\rho) = -1.81815$, ta được $C = 0.318174$.
:::

::: solution exr:anpt-elementary
Các hằng số trong $O$ là tuyệt đối. Ta dùng $\psi(y) \le 4y$ với $y \ge 1$, và $\sum_{n \le x} \frac{\Lambda(n)}{n} = \log x + O(1)$ (@thm:ands-mertens).

*Phần 1.* Theo phép lấy tổng từng phần, $\sum_{n \le x} \Lambda(n) \log n = \psi(x) \log x + O(x)$. Thay đẳng thức này và $\psi(y) = y + R(y)$ vào @eq:anpt-selberg-lambda. Các số hạng chính triệt tiêu nhau, và với $x \ge 1$
$$ R(x) \log x + \sum_{n \le x} \Lambda(n)\, R\Big( \frac xn \Big) = O(x) . $$
Gọi đẳng thức này là (A). Xét $x \ge 2$. Nhân (A) với $\log x$. Sau đó lấy (A) tại $\frac xm$, nhân nó với $\Lambda(m)$ và cộng theo $m \le x$:
$$ \sum_{m \le x} \Lambda(m)\, R\Big( \frac xm \Big) \log \frac xm + \sum_{mn \le x} \Lambda(m) \Lambda(n)\, R\Big( \frac{x}{mn} \Big) = O\Big( x \sum_{m \le x} \frac{\Lambda(m)}{m} \Big) = O(x \log x) . $$
Lấy đẳng thức thứ nhất trừ đẳng thức thứ hai. Vì $\log x - \log \frac xm = \log m$, ta được
$$ R(x) \log^2 x = -\sum_{n \le x} \Lambda(n) \log n\; R\Big( \frac xn \Big) + \sum_{ab \le x} \Lambda(a) \Lambda(b)\, R\Big( \frac{x}{ab} \Big) + O(x \log x) . $$
Lấy giá trị tuyệt đối. Tổng của hai trọng số là $\Lambda_2(n)$.

*Phần 2.* Đặt $b_1 = 0$ và $b_n = \Lambda_2(n) - 2 \int_{n - 1}^n \log t\, dt$ với $n \ge 2$. Theo @eq:anpt-selberg-lambda, các tổng $\beta(y) = \sum_{n \le y} b_n$ là $O(y)$. Đặt $G(y) = \psi(y) + y$. Hàm này tăng, $G(y) \le 5y$, và
$$ \big\lvert \lvert R(y) \rvert - \lvert R(y') \rvert \big\rvert \le G(y) - G(y') \qquad (y \ge y' \ge 1) . $$
Đặt $N = \lfloor x \rfloor$. Phép lấy tổng từng phần cho
$$ \sum_{n \le x} b_n \Big\lvert R\Big( \frac xn \Big) \Big\rvert = \sum_{n < N} \beta(n) \Big( \Big\lvert R\Big( \frac xn \Big) \Big\rvert - \Big\lvert R\Big( \frac{x}{n + 1} \Big) \Big\rvert \Big) + \beta(N) \Big\lvert R\Big( \frac xN \Big) \Big\rvert . $$
Với $\lvert \beta(n) \rvert \le Cn$, giá trị tuyệt đối của tổng này không vượt quá $C \sum_{n < N} n \big( G(\frac xn) - G(\frac{x}{n + 1}) \big) + O(x)$. Tổng theo $n$ không vượt quá $\sum_{n \le N} G(\frac xn) \le 5x \sum_{n \le N} \frac1n = O(x \log x)$. Vậy ta có thể thay $\Lambda_2(n)$ bằng $2 \int_{n - 1}^n \log t\, dt$.

Với $n - 1 \le t \le n$, các số $\lvert R(\frac xn) \rvert$ và $\lvert R(\frac xt) \rvert$ chênh nhau không quá $G(\frac{x}{n - 1}) - G(\frac xn)$. Trọng số không vượt quá $2 \log n \le 2(n - 1)$. Vậy cũng tổng trên là một cận của sai số khi ta thay $R(\frac xn)$ bằng $R(\frac xt)$ dưới dấu tích phân. Phần còn lại của tích phân, từ $N$ đến $x$, là $O(\log x)$. Kết quả là
$$ \lvert R(x) \rvert \log^2 x \le 2 \int_1^x \Big\lvert R\Big( \frac xt \Big) \Big\rvert \log t\, dt + O(x \log x) . $$
Đặt $x = e^\xi$ và $t = e^{\xi - u}$. Khi đó $\lvert R(\frac xt) \rvert\, dt$ trở thành $e^u \lvert V(u) \rvert\, e^{\xi - u}\, du = e^\xi \lvert V(u) \rvert\, du$. Chia cho $e^\xi$. Ta được khẳng định với $\xi \ge 1$.

*Phần 3.* Với $t = e^u$ và phép lấy tổng từng phần
$$ \int_0^\xi V(u)\, du = \int_1^x \frac{\psi(t)}{t^2}\, dt - \log x = \sum_{n \le x} \frac{\Lambda(n)}{n} - \frac{\psi(x)}{x} - \log x = O(1) . $$
Tích phân trên $[a, b]$ là hiệu của hai tích phân như vậy, nên giá trị tuyệt đối của nó không vượt quá một hằng số $C_0$.

Xét $2 \le x < y \le 2x$. Lấy hiệu của @eq:anpt-selberg-lambda tại $y$ và tại $x$. Mọi số hạng đều $\ge 0$, nên
$$ (\psi(y) - \psi(x)) \log x \le 2y \log y - 2x \log x + O(x) = 2(y - x) \log x + 2y \log \frac yx + O(x) . $$
Vậy $0 \le \psi(y) - \psi(x) \le 2(y - x) + O\big( \frac{x}{\log x} \big)$. Trừ đi $y - x$: $\lvert R(y) - R(x) \rvert \le (y - x) + O\big( \frac{x}{\log x} \big)$. Với $x = e^u$ và $y = e^{u + v}$, chia cho $e^{u + v}$:
$$ \lvert V(u + v) \rvert \le \lvert V(u) \rvert + (1 - e^{-v}) + O\Big( \frac1u \Big) \le \lvert V(u) \rvert + v + O\Big( \frac1u \Big) . $$
Với $1 \le u$ ta có $x \ge e$, nên khẳng định đã được chứng minh trong mọi trường hợp.

*Phần 4.* Hàm $V$ bị chặn, nên $\alpha$ hữu hạn. Đặt $\beta = \limsup_{\xi \to \infty} \frac1\xi \int_0^\xi \lvert V(u) \rvert\, du$.

*Trước hết, $\alpha \le \beta$.* Ta có $\int_0^\xi (\xi - u)\, \lvert V(u) \rvert\, du = \int_0^\xi \big( \int_0^w \lvert V(u) \rvert\, du \big)\, dw$. Với $\varepsilon > 0$, tích phân bên trong không vượt quá $(\beta + \varepsilon)\, w + O_\varepsilon(1)$. Vậy từ phần 2 ta được $\xi^2 \lvert V(\xi) \rvert \le (\beta + \varepsilon)\, \xi^2 + O_\varepsilon(\xi)$, và $\alpha \le \beta + \varepsilon$ với mọi $\varepsilon > 0$.

*Tiếp theo, $\beta < \alpha$ nếu $\alpha > 0$.* Đặt $\ell = \min\big( \frac\alpha2, \log 2 \big)$, và chọn $L$ với $L\alpha \ge C_0 + \frac32 \ell\alpha$. Các số này không phụ thuộc vào $\varepsilon$. Lấy $0 < \varepsilon < 1$. Với mọi $a$ đủ lớn ta có $\lvert V(u) \rvert \le \alpha + \varepsilon$ trên $[a, a + L]$. Ta chứng tỏ
$$ \int_a^{a + L} \lvert V(u) \rvert\, du \le L(\alpha + 2\varepsilon) - \frac{\ell\alpha}{2} . $$
Trường hợp 1: $V$ không đổi dấu trên $[a, a + L - \ell]$. Khi đó tích phân của $\lvert V \rvert$ trên đoạn này bằng $\lvert \int V \rvert \le C_0$. Phần còn lại không vượt quá $\ell(\alpha + \varepsilon)$. Tổng không vượt quá $L\alpha - \frac32 \ell\alpha + \ell\alpha + \ell\varepsilon$, và $\ell < L$.

Trường hợp 2: $V$ đổi dấu trên đoạn đó. Hàm $V$ liên tục, trừ các bước nhảy có độ cao $\frac{\Lambda(n)}{n}$ tại các điểm $u = \log n$. Vậy có một điểm $u_0$ trong $[a, a + L - \ell]$ sao cho $V(u_0) = 0$, hoặc $V$ nhảy từ dấu này sang dấu kia tại đó. Trong cả hai trường hợp, $\lvert V(u_0) \rvert \le u_0 e^{-u_0} \le \varepsilon$ khi $a$ lớn. Theo phần 3, $\lvert V(u_0 + v) \rvert \le v + 2\varepsilon$ với $0 \le v \le \ell$ và $a$ lớn. Vậy tích phân trên $[u_0, u_0 + \ell]$ không vượt quá $\frac{\ell^2}{2} + 2\varepsilon\ell \le \frac{\ell\alpha}{4} + 2\varepsilon\ell$. Phần còn lại của $[a, a + L]$ cho không quá $(L - \ell)(\alpha + \varepsilon)$. Tổng không vượt quá $L(\alpha + 2\varepsilon) - \frac34 \ell\alpha$.

Bây giờ ta phủ $[a, \xi]$ bằng các đoạn có độ dài $L$. Kết quả là $\beta \le \alpha + 2\varepsilon - \frac{\ell\alpha}{2L}$ với mọi $\varepsilon$ thỏa mãn $0 < \varepsilon < 1$. Vậy $\beta \le \alpha - \frac{\ell\alpha}{2L} < \alpha$. Điều này mâu thuẫn với $\alpha \le \beta$. Vậy $\alpha = 0$, nghĩa là $\psi(x) - x = o(x)$.

*Phần 5.* Selberg dùng $\theta$ thay cho $\psi$, và dùng tổng thay cho tích phân. Bất đẳng thức (2.14) của ông là $\lvert R(x) \rvert \le \frac{1}{\log x} \sum_{n \le x} \lvert R(\frac xn) \rvert$ với sai số $O\big( \frac{x \log \log x}{\log x} \big)$. Một chú thích ở chân trang nhắc đến một dạng có thừa số $\frac{2}{\log^2 x}$ và sai số $O\big( \frac{x}{\log x} \big)$, gần với phần 2 của ta. Mục 3 của ông có cả hai sự kiện trong phần 3 của ta. Trong mỗi khoảng $(x, e^{K/\delta} x)$, ông tìm được một khoảng ngắn hơn mà trên đó $\lvert R(z) \rvert < 4\delta z$. Đó là điểm $u_0$ của ta cùng với đoạn ở ngay sau nó. Trong Mục 4, từ một cận $\lvert R(x) \rvert < \alpha x$ ông được một cận tốt hơn, và ông lặp lại bước này. Ta đã dùng giới hạn trên, nên một bước là đủ. Phần mở đầu mô tả chứng minh đầu tiên, trong đó có dùng định lý của Erdős về các số nguyên tố giữa $x$ và $x + \delta x$. Về định lý này, hãy đọc [@erdos1949].
:::

::: solution exr:anpt-zagier
1. Đặt $\Phi(s) = \sum_p \frac{\log p}{p^s}$. Ba bước đầu là (I) tích Euler của $\zeta(s)$, (II) thác triển của $\zeta(s) - \frac{1}{s - 1}$ tới $\sigma > 0$ và (III) $\theta(x) = O(x)$. Bước (IV) nói rằng $\zeta(s)$ không có không điểm nào với $\sigma \ge 1$, và rằng $\Phi(s) - \frac{1}{s - 1}$ chỉnh hình ở đó. Bước (V) nói rằng $\int_1^\infty \frac{\theta(x) - x}{x^2}\, dx$ hội tụ, và (VI) là $\theta(x) \sim x$. Trong cuốn này, (I) là @thm:ands-euler-product, (II) là @thm:gz-zeta-continuation và (III) suy ra từ @thm:cheb-bounds. Về (IV), hãy xem @thm:gz-no-zeros-line và @lem:anpt-log-derivative. Các bước (V) và (VI) là các phần (a) và (b) của @thm:anpt-tauberian. Định lý giải tích là @thm:anpt-newman.
2. Với $\sigma > 1$ ta có $-\frac{\zeta'(s)}{\zeta(s)} = \sum_p \sum_{j \ge 1} \frac{\log p}{p^{js}} = \sum_p \frac{\log p}{p^s - 1}$. Hiệu giữa hàm này và $\Phi(s)$ là $\sum_p \frac{\log p}{p^s (p^s - 1)}$. Xét $\sigma \ge \sigma_0 > \frac12$. Khi đó $\lvert p^s - 1 \rvert \ge p^{\sigma_0} - 1 \ge \big( 1 - 2^{-1/2} \big)\, p^{\sigma_0}$. Vậy giá trị tuyệt đối của các số hạng không vượt quá $4\, p^{-2\sigma_0} \log p$, và tổng của các cận này hữu hạn. Chuỗi hội tụ đều với $\sigma \ge \sigma_0$, và tổng của nó chỉnh hình với $\sigma > \frac12$.
3. Cho $\alpha \ne 0$ là số thực, và giả sử $\zeta$ có không điểm bội $m \ge 0$ tại $1 + i\alpha$ và không điểm bội $\nu \ge 0$ tại $1 + 2i\alpha$. Các điểm $1 - i\alpha$ và $1 - 2i\alpha$ có cùng các bội đó. Theo phần 2, khi $\varepsilon \to 0$, $\varepsilon\, \Phi(1 + \varepsilon + i\beta)$ tiến tới $1$, $-m$ và $-\nu$ nếu $\beta$ lần lượt là $0$, $\pm \alpha$ và $\pm 2\alpha$. Mặt khác
$$ \sum_{r = -2}^2 \binom{4}{2 + r}\, \Phi(1 + \varepsilon + ir\alpha) = \sum_p \frac{\log p}{p^{1 + \varepsilon}} \big( p^{i\alpha/2} + p^{-i\alpha/2} \big)^4 \ge 0 , $$
vì biểu thức trong ngoặc là số thực $2 \cos \frac{\alpha \log p}{2}$. Nhân với $\varepsilon$ rồi cho $\varepsilon \to 0$. Ta được $6 - 8m - 2\nu \ge 0$. Vậy $m = 0$, vì $m$ là một số nguyên. Đây chính là bất đẳng thức đã biết: $\big( 2 \cos \frac\alpha2 \big)^4 = (2 + 2 \cos \alpha)^2 = 2(3 + 4 \cos \alpha + \cos 2\alpha)$.
4. Nguồn nói rằng tích phân chứa $g$ trên $C_-$ tiến tới 0, vì $e^{zT}$ tiến tới 0 nhanh và đều trên các tập compact trong $\operatorname{Re} z < 0$. Nhưng $C_-$ không phải là một tập như vậy: các đầu mút của nó là $\pm iR$. Chi tiết còn thiếu là một cận cho các cung ngắn ở gần hai điểm này. Phần còn lại của hàm dưới dấu tích phân không vượt quá $M$ ở đó. Vậy các phần của những cung này có $-\eta \le \operatorname{Re} z \le 0$ đóng góp không quá một hằng số nhân với $M\eta$, với mọi $T$. Trên phần còn lại của $C_-$ sự hội tụ là đều. Trước hết lấy $\eta$ nhỏ, sau đó lấy $T$ lớn. Chứng minh của ta tính tích phân trên các cung, và được cận $\frac{2M}{\pi T}$.
:::

::: solution exr:anpt-count-program
Hàm `PrimeCount` của @sec:anpt-computing là một chương trình như vậy. Nó cho các giá trị $4, 25, 168, 1229, 9592, 78\,498$ của bảng, và $\pi(10^{10}) = 455\,052\,511$. Nó cần $614\,552$ phép trừ với $x = 10^8$ và $15\,697\,618$ phép trừ với $x = 10^{10}$.

Tỉ số của hai số phép trừ này là $25.5$. Cận $x^{3/4}$ sẽ cho $100^{3/4} = 31.6$. Số phép trừ nhỏ hơn vì chỉ các số nguyên tố $p$ cần phép trừ, chứ không phải mọi số nguyên. Mật độ của các số nguyên tố cho một thừa số cỡ $\frac{1}{\log x}$, và $31.6 \cdot \frac{8}{10} = 25.3$.
:::

::: solution exr:anpt-lean
Cận nói rằng $\lvert \psi(x) - \theta(x) \rvert \le 2 \sqrt x \log x$ với $x \ge 1$. Vậy hiệu là $O(\sqrt x \log x)$, và do đó là $o(x)$. Khẳng định $\psi \sim x$ nghĩa là $\psi(x) - x$ là $o(x)$, và $\psi(x) - x$ là tổng của $\psi(x) - \theta(x)$ và $\theta(x) - x$.

```lean
import Mathlib.NumberTheory.LSeries.WeakPNT

open Filter Asymptotics Chebyshev

theorem psi_of_theta (h : θ ~[atTop] (id : ℝ → ℝ)) : ψ ~[atTop] (id : ℝ → ℝ) := by
  have hb : (fun x ↦ ψ x - θ x) =O[atTop] fun x ↦ √x * Real.log x := by
    refine IsBigO.of_bound 2 ?_
    filter_upwards [eventually_ge_atTop 1] with x hx
    have h1 := abs_psi_sub_theta_le_sqrt_mul_log hx
    have h2 : 0 ≤ √x * Real.log x := mul_nonneg (Real.sqrt_nonneg x) (Real.log_nonneg hx)
    rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg h2]
    linarith
  have hl : (fun x ↦ √x * Real.log x) =o[atTop] (id : ℝ → ℝ) := by
    have h1 := (isBigO_refl (fun x : ℝ ↦ √x) atTop).mul_isLittleO
      (isLittleO_log_rpow_atTop (r := 1 / 2) (by norm_num))
    refine h1.congr' EventuallyEq.rfl ?_
    filter_upwards [eventually_ge_atTop 0] with x hx
    rw [← Real.sqrt_eq_rpow, Real.mul_self_sqrt hx, id]
  have hs : ψ - (id : ℝ → ℝ) = (fun x ↦ ψ x - θ x) + (θ - id) := by
    ext x
    simp
  rw [IsEquivalent, hs]
  exact (hb.trans_isLittleO hl).add h
```

Mathlib cũng có nửa đầu dưới tên `Chebyshev.isLittleO_psi_sub_theta_id`, và điều này làm cho chứng minh ngắn hơn nhiều: `(isLittleO_psi_sub_theta_id.add h).congr_left fun x ↦ by simp`.
:::
