---
title: "Lời giải"
source: content/T3-analytic-number-theory/01-dirichlet-series/solutions.md
source_hash: "5172a76a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ands-opening
1. Trong $\zeta(s)^2$, hệ số đó là $\tau(12) = 6$. Trong $\zeta(s)^3$, đó là số bộ ba $(a, b, c)$ với $abc = 12$. Số mũ 2 của số nguyên tố 2 được phân vào ba số theo 6 cách, và số mũ 1 của số nguyên tố 3 theo 3 cách, nên có 18 bộ ba.
2. Trung bình của $\tau$ gần 205 vào khoảng $\log 205 + 2\gamma = 6.48$. Vậy ta chờ đợi khoảng $1098 + 65 = 1163$.
3. Tích của $a^{-s}$ và $b \cdot b^{-s}$ là $b\, (ab)^{-s}$. Vậy hệ số của $n^{-s}$ là tổng các ước $b$ của $n$, và dãy là $\sigma(n)$.
:::

::: answer chk:ands-partial-summation
1. Vế trái là $1 + 4 + 9 = 14$. Ở vế phải, $A(3) f(3) = 27$ và $\int_1^3 \lfloor t \rfloor \cdot 2t\, dt = (4 - 1) + 2(9 - 4) = 13$, và $27 - 13 = 14$.
2. Điều thứ nhất đúng với $C = 6$. Điều thứ hai sai, vì $5x$ không bị chặn. Điều thứ ba đúng, vì thương là $1 + \frac5x$.
3. Lấy $a_n = \frac1n$, $f(t) = \log t$ và $H(t) = \log t + \gamma + E(t)$ với $\lvert E(t) \rvert \le \frac1t$. Khi đó tổng là $H(x) \log x - \int_1^x \frac{H(t)}{t}\, dt$. Các số hạng có $\gamma$ triệt tiêu nhau. Còn lại là $\log^2 x - \frac12 \log^2 x = \frac12 \log^2 x$, số hạng $E(x) \log x = O(\frac{\log x}{x})$ và $-\int_1^x \frac{E(t)}{t}\, dt$. Tích phân cuối hội tụ, và phần của nó sau $x$ có giá trị tuyệt đối không vượt quá $\frac1x$. Vậy tổng là $\frac12 \log^2 x + c + O(\frac{\log x}{x})$ với $x \ge 2$.
:::

::: answer chk:ands-convergence
1. $1 \le \sigma_c \le 2$, và do đó $1 \le \sigma_a \le 3$.
2. Các số hạng có giá trị tuyệt đối không vượt quá $5 n^{1/2 - \sigma}$. Vậy chuỗi hội tụ với $\sigma > \frac32$, và ở đó nó hội tụ tuyệt đối.
3. Ở đây $0 \le A(x) \le 1$. Vậy giá trị tuyệt đối không vượt quá $\lvert s \rvert \int_1^\infty x^{-\sigma - 1}\, dx = \frac{\lvert s \rvert}{\sigma}$.
:::

::: answer chk:ands-uniqueness
1. Hàm là $\zeta(s)$, nên dãy là dãy hằng 1. Đồng nhất thức là $\tau * \mu = \mathbf{1}$, tức là công thức nghịch đảo Möbius cho $\tau = \mathbf{1} * \mathbf{1}$.
2. Các hệ số là các giá trị của $\mu * \mu$. Chúng là $1$, rồi $2\mu(1)\mu(2) = -2$ và $2\mu(1)\mu(3) = -2$, và với $n = 4$ ta được $2\mu(1)\mu(4) + \mu(2)^2 = 1$.
3. Không. Với $s$ thực và $s \to \infty$, một chuỗi Dirichlet tiến tới $a_1$, như chứng minh của @thm:ands-uniqueness cho thấy. Nhưng $\sin s$ không có giới hạn.
:::

::: answer chk:ands-euler-product
1. Chỉ có thừa số tại 2 thay đổi, từ $\frac{1}{1 - 2^{-s}}$ thành 1. Chuỗi là $(1 - 2^{-s})\, \zeta(s)$.
2. Hàm này bằng 1 tại $p^k$ với $k$ chẵn và bằng 0 với $k$ lẻ. Vậy nó bằng 1 tại các số chính phương và bằng 0 tại các số khác, và chuỗi của nó là $\zeta(2s)$.
3. Chuỗi là $\zeta(s) \cdot \frac{1}{\zeta(2s)}$. Vậy $\mu^2 = \mathbf{1} * g$ với $g(d^2) = \mu(d)$ và $g(n) = 0$ nếu $n$ không là số chính phương.
:::

::: answer chk:ands-landau
1. Không. Các số $\lambda(n)$ nhận cả hai dấu với những $n$ lớn tùy ý, nên không áp dụng được bổ đề.
2. Nếu $\sigma_c$ hữu hạn, nó sẽ là một điểm kỳ dị. Chuỗi hội tụ ở đâu đó, vì $F$ là tổng của nó. Vậy $\sigma_c = -\infty$, và chuỗi hội tụ khắp nơi.
3. Tâm $b = \sigma_c + 1$ và điểm $c = \sigma_c - \delta$ cần $\sigma_c$ là một số thực. Nếu $\sigma_c = -\infty$, không có điểm nào mà hàm có thể kỳ dị tại đó.
:::

::: answer chk:ands-mean-values
1. Tổng thứ nhất là $\lfloor \frac{10}{1} \rfloor + \lfloor \frac{10}{2} \rfloor = 15$. Tổng thứ hai là $10 + 5 + 3 + 2 + 2 = 22$. Tích là $2 \cdot 5 = 10$. Vậy $D(10) = 15 + 22 - 10 = 27$.
2. $f(n) = 1$ với $n$ lẻ, và $f(n) = 1 - 1 = 0$ với $n$ chẵn. Giá trị trung bình là $1 - \frac12 = \frac12$.
3. Các cận của Chebyshev nói rằng $\frac{\psi(x)}{x}$, trung bình của $\Lambda$, nằm giữa hai hằng số dương với $x \ge 2$. Các cận này không nói rằng thương đó có giới hạn. Việc giới hạn tồn tại và bằng 1 chính là định lý số nguyên tố ở Chương 3.
:::

::: answer chk:ands-mertens
1. $\log \log 10^{100} + B = \log 230.26 + 0.2615 = 5.70$. Số hạng sai số nhỏ, vì $\frac{1}{\log x}$ là $0.004$.
2. Hiệu là $\log \log x^2 - \log \log x + O(\frac{1}{\log x}) = \log 2 + O(\frac{1}{\log x})$. Giới hạn là $\log 2$.
3. Đó là tích của $1 - \frac1p$ theo các số nguyên tố này, vào khoảng $\frac{\log 10^3}{\log 10^6} = \frac12$. Tích chính xác là $0.5019$.
:::

::: answer chk:ands-computing
1. Các số nguyên tố không vượt quá $\sqrt{122}$ là 2, 3, 5, 7 và 11. Với $120 = 2^3 \cdot 3 \cdot 5$, phần còn lại là 1, với $\tau = 16$ và $\mu = 0$. Với $121 = 11^2$, phần còn lại là 1, với $\tau = 3$ và $\mu = 0$, và $\Lambda = \log 11$ vì chỉ có một ước nguyên tố. Với 122, phần còn lại là 61, một số nguyên tố, nên $\tau = 4$ và $\mu = 1$.
2. Giá trị $\tau(n)$ cần số mũ $e$. Phần còn lại sau mọi phép chia cho biết có thêm một ước nguyên tố lớn hơn $\sqrt v$ hay không.
3. Hai số hạng, $k = 2$ và $k = 3$. Tổng $\frac1k \sum_{p > 1000} p^{-k}$ là $6 \cdot 10^{-5}$ với $k = 2$ và $2 \cdot 10^{-8}$ với $k = 3$. Số hạng $k = 4$ bằng 0, và số hạng $k = 5$ vào khoảng $7 \cdot 10^{-15}$.
:::

## Bài tập

::: solution exr:ands-abscissas
Với $a_n = (-1)^n$ ta có chuỗi đan dấu với dấu ngược lại, nên $\sigma_c = 0$ và $\sigma_a = 1$.

Với $a_n = \log n$, chuỗi phân kỳ tại $s = 1$, vì $\frac{\log n}{n} \ge \frac1n$ khi $n \ge 3$. Với $\sigma > 1$, chọn $\varepsilon$ sao cho $0 < \varepsilon < \sigma - 1$. Khi đó $\log n = O_\varepsilon(n^\varepsilon)$, và chuỗi hội tụ tuyệt đối. Vậy $\sigma_c = \sigma_a = 1$.

Với $a_n = 2^{-n}$, các số hạng $2^{-n} n^{-\sigma}$ có tổng hội tụ với mọi $\sigma$ thực. Vậy $\sigma_c = \sigma_a = -\infty$.
:::

::: solution exr:ands-squarefree-series
Cả hai hàm đều nhân tính và có giá trị tuyệt đối không vượt quá 1, nên các chuỗi hội tụ tuyệt đối với $\sigma > 1$. Với $X = p^{-s}$, các thừa số là
$$ 1 + X = \frac{1 - X^2}{1 - X} , \qquad 1 - X + X^2 - \cdots = \frac{1}{1 + X} = \frac{1 - X}{1 - X^2} . $$
Vậy chuỗi của $\mu(n)^2$ là $\frac{\zeta(s)}{\zeta(2s)}$, và chuỗi của $\lambda(n)$ là $\frac{\zeta(2s)}{\zeta(s)}$. Tích của chúng bằng 1. Theo @thm:ands-product và @thm:ands-uniqueness, $\mu^2 * \lambda = \varepsilon$, nên hai hàm là nghịch đảo của nhau đối với tích chập.
:::

::: solution exr:ands-sqrt-sum
Lấy $a_n = 1$ và $f(t) = \sqrt t$. Với $\lfloor t \rfloor = t - \{t\}$ ta được
$$ \sum_{n \le x} \sqrt n = \lfloor x \rfloor \sqrt x - \int_1^x \frac{\lfloor t \rfloor}{2 \sqrt t}\, dt = x^{3/2} - \{x\} \sqrt x - \frac{x^{3/2} - 1}{3} + \int_1^x \frac{\{t\}}{2 \sqrt t}\, dt . $$
Tích phân cuối nằm giữa 0 và $\sqrt x - 1$. Vậy tổng là $\frac23 x^{3/2} + \frac13 - \{x\} \sqrt x + O(\sqrt x)$, và đó là điều phải chứng minh. Với $x = 100$, tổng là $671.463$, và $\frac23 \cdot 1000 = 666.667$. Hiệu $4.80$ vào khoảng $\frac12 \sqrt x$, vì $\{t\}$ trung bình bằng $\frac12$.
:::

::: solution exr:ands-loglog
Lấy $a_n = \frac1n$, $m = 2$ và $f(t) = \frac{1}{\log t}$. Khi đó $A(t) = H(t) - 1 = \log t + \gamma - 1 + E(t)$ với $\lvert E(t) \rvert \le \frac1t$, và $f'(t) = -\frac{1}{t \log^2 t}$. Vậy
$$ \sum_{2 \le n \le x} \frac{1}{n \log n} = \frac{A(x)}{\log x} + \int_2^x \frac{dt}{t \log t} + (\gamma - 1) \int_2^x \frac{dt}{t \log^2 t} + \int_2^x \frac{E(t)}{t \log^2 t}\, dt . $$
Tích phân thứ nhất là $\log \log x - \log \log 2$ và tích phân thứ hai là $\frac{1}{\log 2} - \frac{1}{\log x}$. Hai số hạng có $\frac{\gamma - 1}{\log x}$ triệt tiêu nhau. Tích phân thứ ba hội tụ khi $x \to \infty$, và phần của nó sau $x$ có giá trị tuyệt đối không vượt quá $\frac{1}{\log^2 x} \int_x^\infty \frac{dt}{t^2} = \frac{1}{x \log^2 x}$. Vậy tổng là $\log \log x + c + O(\frac{1}{x \log x})$ với
$$ c = 1 - \log \log 2 + \frac{\gamma - 1}{\log 2} + \int_2^\infty \frac{E(t)}{t \log^2 t}\, dt . $$
Một chương trình cho $c = 0.79468$.
:::

::: solution exr:ands-gap
Với $\delta = 0$, lấy $\zeta(s)$, có $\sigma_c = \sigma_a = 1$. Với $\delta = 1$, lấy chuỗi đan dấu. Với $0 < \delta < 1$, đặt $a_n = (-1)^{n + 1} + n^{-\delta}$, tổng của chuỗi đan dấu và chuỗi của $\zeta(s + \delta)$.

Chuỗi đan dấu hội tụ với $\sigma > 0$, còn chuỗi của $\zeta(s + \delta)$ hội tụ với $\sigma > 1 - \delta$ và phân kỳ với $\sigma < 1 - \delta$. Vậy tổng hội tụ với $\sigma > 1 - \delta$. Với $0 < \sigma < 1 - \delta$, một trong hai chuỗi hội tụ còn chuỗi kia thì không, nên tổng phân kỳ. Suy ra $\sigma_c = 1 - \delta$. Với $n$ lớn ta có $\frac12 \le \lvert a_n \rvert \le 2$. Vậy chuỗi các giá trị tuyệt đối hội tụ đúng khi $\zeta(\sigma)$ hội tụ, và $\sigma_a = 1$. Khoảng cách là $\delta$.
:::

::: solution exr:ands-growth
Gọi $L$ là giới hạn trên ở vế phải.

Thứ nhất, $L \ge 0$. Nếu $A(x) \to 0$, thì $\sum a_n$ hội tụ. Chuỗi không hội tụ, nên có một $c > 0$ sao cho $\lvert A(n) \rvert \ge c$ với vô hạn $n$. Với những $n$ này, thương ít nhất là $\frac{\log c}{\log n}$, và số này tiến tới 0.

Thứ hai, $L \le \sigma_c$. Ta có thể giả sử $\sigma_c$ hữu hạn. Với mỗi $\theta > \sigma_c \ge 0$ ta có $A(x) = O(x^\theta)$ theo @prop:ands-integral-formula. Vậy $L \le \theta$ với mọi $\theta$ như thế.

Thứ ba, $\sigma_c \le L$. Ta có thể giả sử $L$ hữu hạn. Cho $\sigma > \theta > L$. Khi đó $\theta > 0$, và $\lvert A(x) \rvert \le x^\theta$ với mọi $x$ đủ lớn. Vậy $\lvert A(x) \rvert \le C x^\theta$ với mọi $x \ge 1$. Trong
$$ \sum_{n \le x} \frac{a_n}{n^\sigma} = \frac{A(x)}{x^\sigma} + \sigma \int_1^x \frac{A(u)}{u^{\sigma + 1}}\, du $$
số hạng thứ nhất tiến tới 0 và tích phân hội tụ. Vậy chuỗi hội tụ tại mỗi số thực $\sigma > L$.

Với $a_n = 2^{-n}$, tổng hội tụ và $A(x) \to 1$. Vậy vế phải bằng 0, nhưng $\sigma_c = -\infty$. Với một chuỗi hội tụ, phần đuôi $\sum_{n > x} a_n$ phải thay chỗ $A(x)$, như trong @eq:ands-tail-formula.
:::

::: solution exr:ands-phi-mean
1. Theo @prop:arf-phi-mobius, $\frac{\varphi(n)}{n} = \sum_{d \mid n} \frac{\mu(d)}{d}$. Vậy ta ở trong trường hợp của @thm:ands-mean-value với $g(d) = \frac{\mu(d)}{d}$, và theo @eq:ands-mean-sum
$$ \sum_{n \le x} \frac{\varphi(n)}{n} = x \sum_{d \le x} \frac{\mu(d)}{d^2} + O\Big( \sum_{d \le x} \frac1d \Big) = \frac{6}{\pi^2}\, x + O(\log x) . $$
Ở đây $\sum_{d > x} \frac{1}{d^2} \le \frac2x$, nên việc lấy cả chuỗi chỉ thêm một sai số $O(1)$. Chia cho $x$.

2. Gọi $P(x) = \frac{6}{\pi^2} x + E(x)$ là tổng trong phần 1, với $E(x) = O(\log x)$ khi $x \ge 2$ và $E$ bị chặn trên $[1, 2]$. Phép lấy tổng từng phần với $f(t) = t$ cho
$$ \sum_{n \le x} \varphi(n) = x P(x) - \int_1^x P(t)\, dt = \frac{6}{\pi^2} \Big( x^2 - \frac{x^2 - 1}{2} \Big) + O(x \log x) = \frac{3}{\pi^2}\, x^2 + O(x \log x) . $$
Với $x = 1000$, tổng là 304 192, và số hạng chính là 303 963.6.
:::

::: solution exr:ands-two-omega-sum
1. Theo @ex:ands-two-omega, chuỗi của $2^{\omega(n)}$ là $\zeta(s)^2 \cdot \frac{1}{\zeta(2s)}$. Thừa số thứ nhất là chuỗi của $\tau$. Thừa số thứ hai có hệ số $\mu(d)$ tại $d^2$ và 0 tại các số khác. Tích của hai chuỗi ứng với tích chập, và các hệ số là duy nhất.

2. và 3. Cộng công thức theo $n \le x$. Với $d$ cố định, viết $n = d^2 k$. Khi đó với @thm:ands-divisor
$$ \sum_{n \le x} 2^{\omega(n)} = \sum_{d \le \sqrt x} \mu(d)\, D\Big( \frac{x}{d^2} \Big) = x \sum_{d \le \sqrt x} \frac{\mu(d)}{d^2} \big( \log x - 2 \log d + 2\gamma - 1 \big) + O\Big( \sum_{d \le \sqrt x} \frac{\sqrt x}{d} \Big) . $$
Sai số là $O(\sqrt x \log x)$. Ta mở rộng các tổng theo $d$ ra mọi $d$. Các phần với $d > \sqrt x$ là $O(\frac{1}{\sqrt x})$ với $\frac{1}{d^2}$ và $O(\frac{\log x}{\sqrt x})$ với $\frac{\log d}{d^2}$. Sau khi nhân với $x$ và $\log x$, chúng lại là $O(\sqrt x \log x)$. Chuỗi $\sum \mu(d) d^{-s} = \frac{1}{\zeta(s)}$ có đạo hàm $-\sum \mu(d) (\log d) d^{-s} = -\frac{\zeta'(s)}{\zeta(s)^2}$. Vậy
$$ \sum_{n \le x} 2^{\omega(n)} = \frac{6}{\pi^2}\, x \Big( \log x + 2\gamma - 1 - \frac{2\zeta'(2)}{\zeta(2)} \Big) + O(\sqrt x \log x) . $$
Với $\zeta'(2) = -0.93755$, số hạng thứ hai là $0.78687\, x$. Với $x = 10^6$, tổng là 9 185 685. Trừ đi $\frac{6}{\pi^2} x \log x$ rồi chia cho $x$: kết quả là $0.78686$.
:::

::: solution exr:ands-circle
Đặt $R = \sqrt x \ge 1$, và gọi $N$ là số điểm nguyên với $\lvert P \rvert \le R$. Quanh mỗi điểm nguyên $P$ như vậy, đặt hình vuông cạnh 1 có tâm $P$ và các cạnh song song với các trục. Các hình vuông chỉ chồng lên nhau ở biên, nên hợp $U$ của chúng có diện tích $N$. Mỗi điểm của một hình vuông cách tâm của nó không quá $\frac{\sqrt2}{2}$.

Vậy $U$ nằm trong đĩa bán kính $R + \frac{\sqrt2}{2}$, và $N \le \pi (R + \frac{\sqrt2}{2})^2$.

Cho $Q$ là một điểm với $\lvert Q \rvert \le R - \frac{\sqrt2}{2}$. Làm tròn các tọa độ của nó tới các số nguyên gần nhất. Ta được một điểm nguyên $P$ có hình vuông chứa $Q$, và $\lvert P \rvert \le \lvert Q \rvert + \frac{\sqrt2}{2} \le R$. Vậy $Q$ thuộc $U$. Khi đó $U$ chứa đĩa bán kính $R - \frac{\sqrt2}{2}$, và $N \ge \pi (R - \frac{\sqrt2}{2})^2$. Kết hợp lại
$$ \lvert N - \pi x \rvert \le \pi \Big( \sqrt2\, R + \frac12 \Big) \le \pi \Big( \sqrt2 + \frac12 \Big) \sqrt x < 6.02 \sqrt x . $$
Tổng bắt đầu từ $n = 1$ là $N - 1$. Vì $1 \le \sqrt x$, sai số của nó nhỏ hơn $7.02 \sqrt x$.
:::

::: solution exr:ands-omega-mean
Số $\omega(n)$ đếm các số nguyên tố $p$ là ước của $n$. Đổi thứ tự lấy tổng:
$$ \sum_{n \le x} \omega(n) = \sum_{p \le x} \Big\lfloor \frac xp \Big\rfloor = x \sum_{p \le x} \frac1p + O(\pi(x)) . $$
Theo @thm:cheb-bounds, $\pi(x) = O(\frac{x}{\log x})$. Chia cho $x$ và dùng @eq:ands-mertens-second. Với $x = 10^6$, trung bình là $2.8537$, và $\log \log x + B = 2.8873$.
:::

::: solution exr:ands-turan
1. Ta có $\omega(n)^2 = \sum_{p \mid n} \sum_{q \mid n} 1$ với các số nguyên tố $p$ và $q$. Nếu $p \ne q$, cả hai là ước của $n$ đúng khi $pq$ là ước của $n$, và điều này xảy ra với không quá $\frac{x}{pq}$ số $n \le x$. Các cặp với $p = q$ cho không quá $\frac xp$. Vậy tổng không vượt quá $x \sum_{p, q \le x} \frac{1}{pq} + x \sum_{p \le x} \frac1p = x(P^2 + P)$.

2. Với $x \ge 16$ ta có $L > 1$. Theo Mertens, $P = L + O(1)$, nên $x(P^2 + P) = xL^2 + O(xL)$. Theo @exr:ands-omega-mean, $\sum_{n \le x} \omega(n) = xL + O(x)$. Vậy
$$ \sum_{n \le x} (\omega(n) - L)^2 = \sum_{n \le x} \omega(n)^2 - 2L \sum_{n \le x} \omega(n) + L^2 \lfloor x \rfloor \le xL^2 - 2xL^2 + xL^2 + O(xL) = O(xL) . $$
Các số hạng có $L^2$ triệt tiêu nhau. Đây là mấu chốt của chứng minh.

3. Mỗi ngoại lệ đóng góp nhiều hơn $L^{3/2}$ vào tổng trong phần 2. Vậy có không quá $O(xL)/L^{3/2} = O(x/\sqrt L)$ ngoại lệ. Chia cho $x$, số này tiến tới 0.

Theo ngôn ngữ xác suất, đây là bất đẳng thức Chebyshev cho một phương sai. Sự hội tụ rất chậm: tại $x = 10^6$ ta có $L = 2.63$ và $L^{3/4} = 2.06$, và $4.5$ phần trăm các số nguyên là ngoại lệ.
:::

::: solution exr:ands-lcm
Theo @eq:ands-mertens-first, có một hằng số $C_0$ sao cho $\big\lvert \sum_{m \le x} \frac{\Lambda(m)}{m} - \log x \big\rvert \le C_0$ với mọi $x \ge 1$. Vậy với $1 \le u < v$
$$ \log \frac vu - 2C_0 \le \sum_{u < m \le v} \frac{\Lambda(m)}{m} \le \log \frac vu + 2C_0 . $$

Cận dưới. Lấy $v = n$ và $u = \frac nK$ với $K = e^{2C_0 + 1}$ và $n \ge K$. Tổng ít nhất là $\log K - 2C_0 = 1$. Mỗi số hạng không vượt quá $\frac Kn \Lambda(m)$. Vậy $\psi(n) \ge \frac nK$, và có thể lấy $c = \frac1K$.

Cận trên. Lấy $v = x$ và $u = \frac x2$ với $x \ge 2$. Mỗi số hạng ít nhất là $\frac{\Lambda(m)}{x}$, nên $\psi(x) - \psi(\frac x2) \le x(\log 2 + 2C_0)$. Dùng điều này với $x = n, \frac n2, \frac n4, \dots$ chừng nào số đó còn ít nhất là 2, và chú ý rằng $\psi(t) = 0$ với $t < 2$. Tổng không vượt quá $n(1 + \frac12 + \frac14 + \cdots)(\log 2 + 2C_0)$, nên có thể lấy $C = 2(\log 2 + 2C_0)$.

Chứng minh @eq:ands-mertens-first của chúng tôi đã dùng một cận trên của Chebyshev. Vậy thông tin mới ở đây là cận dưới: các trung bình của $\frac{\Lambda(m)}{m}$ không cho phép những khoảng dài không có số nguyên tố.
:::

::: solution exr:ands-tau-size
1. Viết $n = \prod p^k$ theo các số nguyên tố là ước của $n$, nên $k \ge 1$. Khi đó $\frac{\tau(n)}{n^\delta} = \prod \frac{k + 1}{p^{k\delta}}$. Nếu $p^\delta \ge 2$, thì $p^{k\delta} \ge 2^k \ge k + 1$, và thừa số không vượt quá 1. Nếu $p^\delta < 2$, thì $p < 2^{1/\delta}$, nên có ít hơn $2^{1/\delta}$ số nguyên tố như vậy. Với chúng
$$ p^{k\delta} \ge 2^{k\delta} = e^{k\delta \log 2} \ge k \delta \log 2 , \qquad \frac{k + 1}{p^{k\delta}} \le \frac{k}{p^{k\delta}} + 1 \le \frac{1}{\delta \log 2} + 1 . $$

2. Cho $\varepsilon > 0$, và lấy $\delta = \frac{(1 + \varepsilon) \log 2}{\log \log n}$ với $n$ lớn. Khi đó $2^{1/\delta} = (\log n)^{1/(1 + \varepsilon)}$. Phần 1 cho
$$ \log \tau(n) \le (1 + \varepsilon) \log 2 \cdot \frac{\log n}{\log \log n} + (\log n)^{1/(1 + \varepsilon)} \log \Big( 1 + \frac{\log \log n}{(1 + \varepsilon) \log^2 2} \Big) . $$
Số hạng thứ hai chia cho $\frac{\log n}{\log \log n}$ tiến tới 0. Vì $\varepsilon$ tùy ý, đây là điều phải chứng minh.

3. Cho $N = \prod_{p \le y} p$. Khi đó $\tau(N) = 2^{\pi(y)}$, và $\log N = \theta(y) \le \pi(y) \log y$. Trong chứng minh của @prop:ands-phi-minimal ta đã thấy rằng $\log \log N = \log y + O(1)$. Vậy
$$ \log \tau(N) = \pi(y) \log 2 \ge \log 2 \cdot \frac{\log N}{\log y} = (1 + o(1)) \log 2 \cdot \frac{\log N}{\log \log N} . $$
:::

::: solution exr:ands-zeros
1. Giả sử không phải mọi $a_n$ đều bằng 0, và gọi $m$ là chỉ số nhỏ nhất với $a_m \ne 0$. Chọn một số thực $\sigma_1 > \sigma_a$. Với $\sigma \ge \sigma_1$ và mọi $t$, ước lượng trong chứng minh của @thm:ands-uniqueness cho
$$ \lvert m^s F(s) - a_m \rvert \le \Big( \frac{m}{m + 1} \Big)^{\sigma - \sigma_1} \sum_{n > m} \lvert a_n \rvert \Big( \frac mn \Big)^{\sigma_1} . $$
Vế phải không phụ thuộc vào $t$, và nó tiến tới 0 khi $\sigma \to \infty$. Tại $s = s_k$, vế trái là $\lvert a_m \rvert > 0$ với mọi $k$. Điều này vô lý, vì $\sigma_k \to \infty$.

2. Hàm $1 - 2^{-s}$ là một chuỗi Dirichlet với các hệ số $1, -1, 0, 0, \dots$ Nó hội tụ khắp nơi, và nó bằng 0 tại $s = \frac{2\pi i k}{\log 2}$ với mỗi số nguyên $k$. Các không điểm này nằm trong nửa mặt phẳng $\sigma > -1$. Chúng không có điểm tụ, nên chúng không mâu thuẫn với định lý đồng nhất, và phần thực của chúng không tăng.
:::

::: solution exr:ands-dirichlet-paper
1. Phần này là bài đọc. Các điểm cần tìm là những điểm sau. Nguồn đếm đại lượng nào theo hai cách? Nguồn cắt tổng ở đâu, và làm gì với các cặp được đếm hai lần? Nguồn xử lý tổng của $\frac1a$ thế nào, và hằng số Euler xuất hiện ở đâu? Với $\varphi$, hãy xem nguồn dùng hàm $\mu$ hay một đẳng thức giữa các tổng của $\varphi$. Với $\tau$, nguồn lấy số nguyên nhỏ nhất $m \ge \sqrt n$ và $k = \lfloor \frac nm \rfloor$, rồi gộp các số hạng có cùng $\lfloor \frac nd \rfloor$. Cách này cho bổ đề của chúng tôi với $y = m$ và $z = \frac nm$, và tích $mk$ được trừ đi một lần.

2. Viết $n = qd + r$ với $0 \le r < d$. Số $\lfloor \frac{2n}{d} \rfloor - 2 \lfloor \frac nd \rfloor$ bằng 1 nếu $r \ge \frac d2$ và bằng 0 nếu $r < \frac d2$. Vậy số các $d \le n$ có $r \ge \frac d2$ là
$$ \sum_{d \le n} \Big\lfloor \frac{2n}{d} \Big\rfloor - 2 \sum_{d \le n} \Big\lfloor \frac nd \Big\rfloor = \big( D(2n) - n \big) - 2 D(n) . $$
Trong tổng thứ nhất ta đã bỏ các $d$ từ $n + 1$ tới $2n$, và mỗi số đó có $\lfloor \frac{2n}{d} \rfloor = 1$. Theo @thm:ands-divisor, biểu thức này là
$$ 2n \log 2n + 2(2\gamma - 1) n - n - 2n \log n - 2(2\gamma - 1) n + O(\sqrt n) = (2 \log 2 - 1)\, n + O(\sqrt n) . $$
Vậy tỉ lệ các $d$ có $r < \frac d2$ là $2 - 2 \log 2 + O(\frac{1}{\sqrt n})$. Với $n = 1000$ có 620 số $d$ như vậy, và với $n = 10^6$ có 613 772 số.
:::

::: solution exr:ands-mertens-paper
1. Đặt $L(t) = \sum_{p \le t} \frac{\log p}{p} = \log t + r(t)$ với $\lvert r(t) \rvert \le C$, và đặt $f(t) = \frac{1}{t^\delta \log t}$. Hàm này giảm về 0. Phép lấy tổng từng phần theo các số nguyên tố $p > x$ cho
$$ \sum_{p > x} \frac{1}{p^{1 + \delta}} = -\int_x^\infty \big( L(t) - L(x) \big) f'(t)\, dt = -\int_x^\infty (\log t - \log x) f'(t)\, dt - \int_x^\infty \big( r(t) - r(x) \big) f'(t)\, dt . $$
Số hạng biên tại vô hạn bằng 0, vì $L(t) f(t) \to 0$. Tích phân từng phần: tích phân thứ nhất là $\int_x^\infty \frac{f(t)}{t}\, dt = \int_x^\infty \frac{dt}{t^{1 + \delta} \log t}$. Tích phân thứ hai có giá trị tuyệt đối không vượt quá $2C \int_x^\infty \lvert f'(t) \rvert\, dt = 2C f(x) \le \frac{2C}{\log x}$.

2. Đặt $\log t = \frac v\delta$ và $a = \delta \log x$. Tích phân trở thành $\int_a^\infty \frac{e^{-v}}{v}\, dv = -e^{-a} \log a + \int_a^\infty e^{-v} \log v\, dv$. Khi $\delta \to 0$ ta có $a \to 0$, nên tích phân này là $-\log \delta - \log \log x + J + o(1)$ với $J = \int_0^\infty e^{-v} \log v\, dv$.

Để tìm $J$, dùng @eq:ands-mean-h với $H(u) = \log u + \gamma + \rho_1(u)$. Ở đây $\lvert \rho_1(u) \rvert \le \frac1u$ với $u \ge 1$, và $\lvert \rho_1(u) \rvert \le \lvert \log u \rvert + 1$ với $0 < u < 1$. Như trong chứng minh của @lem:ands-mertens-constant, $\delta \int_0^\infty \rho_1(u) e^{-\delta u}\, du \to 0$. Phép đổi biến $v = \delta u$ cho $\delta \int_0^\infty e^{-\delta u} \log u\, du = J - \log \delta$. Vậy $-\log(1 - e^{-\delta}) = J - \log \delta + \gamma + o(1)$. Vế trái là $-\log \delta + o(1)$. Vậy $J = -\gamma$.

3. Đặt $c = \sum_p \sum_{k \ge 2} \frac{1}{k p^k}$. Theo @eq:ands-log-zeta, $\sum_p p^{-1 - \delta} = -\log \delta - c + o(1)$ khi $\delta \to 0$. Trừ đi kết quả của phần 2, có tính đến sai số của phần 1. Các số hạng có $\log \delta$ triệt tiêu nhau:
$$ \sum_{p \le x} \frac{1}{p^{1 + \delta}} = \log \log x + \gamma - c + O\Big( \frac{1}{\log x} \Big) + o(1) . $$
Vế trái là một tổng hữu hạn, nên ta có thể cho $\delta \to 0$. So sánh với @eq:ands-mertens-second khi $x \to \infty$: hằng số là $B = \gamma - c$, và đó là @lem:ands-mertens-constant.

4. Phần này là bài đọc. Với sai số của $\sum_{p \le x} \frac1p$, hãy tìm một cận tường minh: nguồn có $\frac{4}{\log(n + 1)} + \frac{2}{n \log n}$ với $n = \lfloor x \rfloor$. Hãy so sánh nó với bảng của @sec:ands-mertens. Với $x = 10^6$, cận này là $0.29$, còn sai số thật là $0.00004$.
:::

::: solution exr:ands-circle-error
Lập một bảng của $r_2(n)$ với $n \le 10^6$: với mỗi cặp $a, b \ge 0$ có $a^2 + b^2 \le 10^6$, cộng 4 vào ô $a^2 + b^2$, hoặc 2 nếu một trong hai số bằng 0, hoặc 1 nếu cả hai bằng 0. Sau đó cộng dồn bảng từ trái sang và so sánh với $\pi x$. Việc này cần khoảng $8 \cdot 10^5$ cặp.

Giá trị lớn nhất của $\lvert E(x) \rvert\, x^{-1/2}$ là $2.37$, đạt được ngay tại $x = 5$. Vậy hằng số $6.02$ trong chứng minh của chúng tôi không phải là tốt nhất, và $\sqrt x$ là quá lớn khi $x$ lớn. Các kỷ lục của $\lvert E(x) \rvert\, x^{-1/4}$ tăng chậm.

| $x$ | 5 183 | 40 320 | 201 600 | 574 560 |
| --- | --- | --- | --- | --- |
| $\lvert E(x) \rvert\, x^{-1/4}$ | 5.41 | 6.21 | 6.99 | 7.28 |

Bây giờ gọi $m(x)$ là căn bậc hai của trung bình của $E(n)^2$ theo các số nguyên $1 \le n \le x$.

| $x$ | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $m(x)\, x^{-1/4}$ | 1.556 | 1.356 | 1.323 | 1.306 | 1.301 | 1.302 |

Độ lớn điển hình của sai số là một hằng số nhân với $x^{1/4}$. Các sai số lớn nhất lớn hơn một chút, và điều này phù hợp với giả thuyết $O_\varepsilon(x^{1/4 + \varepsilon})$. Một phép tính không chứng minh được giả thuyết này.
:::

::: solution exr:ands-lean
Mathlib có mệnh đề thứ nhất là `vonMangoldt_sum`, với mọi số tự nhiên $n$ (với $n = 0$, cả hai vế bằng 0). Với mệnh đề thứ hai, hãy viết $\log n$ thành một tổng theo mọi $d \le N$ với một điều kiện, đổi thứ tự lấy tổng, và đếm các bội của $d$ bằng `Nat.Ioc_filter_dvd_card_eq_div`.

```lean
import Mathlib

open Finset ArithmeticFunction

theorem sum_divisors (n : ℕ) : ∑ d ∈ n.divisors, Λ d = Real.log n :=
  vonMangoldt_sum

theorem sum_log (N : ℕ) :
    ∑ n ∈ Icc 1 N, Real.log n = ∑ d ∈ Icc 1 N, Λ d * (N / d : ℕ) := by
  have h : ∀ n ∈ Icc 1 N, Real.log n = ∑ d ∈ Icc 1 N, if d ∣ n then Λ d else 0 := by
    intro n hn
    rw [mem_Icc] at hn
    rw [← vonMangoldt_sum, ← sum_filter]
    apply sum_congr _ (fun _ _ => rfl)
    ext d
    simp only [Nat.mem_divisors, mem_filter, mem_Icc]
    constructor
    · rintro ⟨hd, h0⟩
      exact ⟨⟨Nat.pos_of_dvd_of_pos hd hn.1, (Nat.le_of_dvd hn.1 hd).trans hn.2⟩, hd⟩
    · rintro ⟨_, hd⟩
      exact ⟨hd, by omega⟩
  rw [sum_congr rfl h, sum_comm]
  apply sum_congr rfl
  intro d hd
  rw [← sum_filter, sum_const, nsmul_eq_mul, mul_comm]
  congr 2
  have := Nat.Ioc_filter_dvd_card_eq_div N d
  rw [← this]
  congr 1
```

Trong mệnh đề, `(N / d : ℕ)` là phép chia các số tự nhiên, tức là $\lfloor \frac Nd \rfloor$.
:::
