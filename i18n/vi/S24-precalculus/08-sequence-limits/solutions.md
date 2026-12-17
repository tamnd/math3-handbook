---
title: Lời giải
source: content/S24-precalculus/08-sequence-limits/solutions.md
source_hash: "575ef504"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sql-tables
1. Các số hạng là $1, \frac32, \frac53, \frac74, \frac95$. Vì $a_n = 2 - \frac1n$, các chấm đi lên về phía độ cao 2 và không bao giờ đạt tới nó.
2. Các số hạng là $0$, $\sqrt2 = 1.414$, $1.848$, $1.962$ và $1.990$. Chúng có vẻ tiến về 2.
3. $x_1 = \frac12\left(2 + \frac32\right) = 1.75$ và $x_2 = \frac12\left(1.75 + \frac{3}{1.75}\right) = 1.732\,14$. Chúng xấp xỉ $\sqrt3 = 1.732\,05\ldots$
4. Đường đi tiến về điểm $(L, L)$. Các góc của nó lần lượt nằm trên đồ thị và trên đường thẳng, nên điểm mà chúng tiến tới nằm trên cả hai: $L = g(L)$.
:::

::: answer chk:sql-tends
1. $\frac3n < 0.01$ khi $n > 300$, nên $N = 301$.
2. $\left|\frac{n}{n + 1} - 1\right| = \frac{1}{n + 1}$, nhỏ hơn $\varepsilon$ khi $n + 1 > \frac{1}{\varepsilon}$. Mọi số nguyên $N > \frac1\varepsilon - 1$ đều thỏa mãn. Với $\varepsilon = 0.05$ ta cần $n + 1 > 20$, nên $N$ nhỏ nhất là 20.
3. Không. Nếu nó dần tới $L$, thì với $\varepsilon = \frac12$ cả hai số hạng 1 và 0 đều xuất hiện từ $N$ trở đi, nên $|1 - L| < \frac12$ và $|L - 0| < \frac12$. Khi đó $1 \le |1 - L| + |L| < 1$, điều này không thể xảy ra.
4. $(-1)^n$ bị chặn bởi 1 và không có giới hạn. $a_n = n$ không bị chặn.
:::

::: answer chk:sql-rules
1. Chia cho $n^3$ được $\frac{5 - 1/n^2}{2 + 7/n^3} \to \frac52$. Chia cho $n^2$ được $\frac{4/n + 1/n^2}{1 + 1/n^2} \to \frac01 = 0$.
2. $-\frac{1}{\sqrt n} \le \frac{\cos(n^2)}{\sqrt n} \le \frac{1}{\sqrt n}$, và $\frac{1}{\sqrt n} \to 0$ theo @sec:sql-tends. Định lý kẹp cho giới hạn 0.
3. $\sqrt{n + 1} - \sqrt n = \frac{(n + 1) - n}{\sqrt{n + 1} + \sqrt n} = \frac{1}{\sqrt{n + 1} + \sqrt n}$, nằm giữa 0 và $\frac{1}{\sqrt n}$. Định lý kẹp cho giới hạn 0.
4. $L = \frac{L}{2} + 3$ cho $L = 6$.
:::

::: answer chk:sql-growth
1. $n^2 - 10n > 1000$ khi $n > 5 + \sqrt{1025} = 37.02\ldots$, vì $n^2 - 10n$ tăng khi $n \ge 5$. Vậy $N = 38$: $38^2 - 380 = 1064$, còn $37^2 - 370 = 999$.
2. Tỉ số là $\frac{(n + 1)^3}{3^{n+1}} \cdot \frac{3^n}{n^3} = \frac13\left(1 + \frac1n\right)^3 \to \frac13 < 1$.
3. $1.01^n$ tăng nhanh hơn, theo @prop:sql-ladder với $k = 100$ và $b = 1.01$. Thế nhưng tại $n = 100$, $n^{100} = 10^{200}$ trong khi $1.01^{100} = 2.70\ldots$
4. Dãy có một giới hạn $L$. Theo @ex:sql-fixed, $L = 2$.
:::

::: answer chk:sql-e
1. $\left(1 + \frac{1}{2n}\right)^{2n} = a_{2n}$, một số hạng của cùng dãy đó, nên nó dần tới $e$. Và $\left(1 + \frac1n\right)^{n+5} = a_n\left(1 + \frac1n\right)^5 \to e \cdot 1 = e$.
2. Sai số xấp xỉ $\frac{e}{2n}$, và bốn chữ số thập phân cần sai số nhỏ hơn $0.000\,05$. Vậy $n > \frac{e}{0.0001} \approx 27\,000$.
3. $\frac{1}{8! \cdot 8} = 3.1 \cdot 10^{-6}$ còn quá lớn, và $\frac{1}{9! \cdot 9} = 3.1 \cdot 10^{-7}$ đủ nhỏ. Vậy $n = 9$.
4. $p_4 = 4 \cdot \frac{\sqrt2}{2} = 2\sqrt2 = 2.828$ và $p_8 = 8\sin\frac{\pi}{8} = 3.061$. Các cận dưới là $\pi - \frac{\pi^3}{32} = 2.173$ và $\pi - \frac{\pi^3}{128} = 2.899$, và cả hai giá trị đều nằm giữa cận và $\pi$.
:::

## Bài tập

::: solution exr:sql-terms
(a) $0, \frac13, \frac12, \frac35, \frac23$. Vì $a_n = 1 - \frac{2}{n + 1}$, các chấm đi lên về phía 1. (b) $-2, 4, -8, 16, -32$: các chấm nhảy sang hai phía và lớn dần, nên không có giới hạn. (c) $-1, 1, -1, 1, -1$: đây là $(-1)^n$, không có giới hạn. (d) $d_n = 1 + \frac{(-1)^n}{n}$ cho $0, \frac32, \frac23, \frac54, \frac45$, nhảy quanh 1 và tiến sát về nó.
:::

::: solution exr:sql-find-n
$|a_n - 1| = \frac{2}{n} < 0.01$ khi $n > 200$, nên $N = 201$. Với mọi $\varepsilon > 0$, một số nguyên $N > \frac{2}{\varepsilon}$ cho $\frac2n \le \frac2N < \varepsilon$ với mọi $n \ge N$. Vậy $a_n \to 1$.
:::

::: solution exr:sql-rational
(a) Chia cho $n$: $\frac{7 - 2/n}{3 + 4/n} \to \frac73$. (b) Chia cho $n^3$: $\frac{1/n + 1/n^3}{2 - 1/n^2} \to 0$. (c) $\frac{4n^2 + 4n + 1}{n^2 + 5} \to 4$. (d) $\frac{n^3}{n^2 + 1} = n - \frac{n}{n^2 + 1} > n - 1$, vượt qua mọi cận, nên không có giới hạn.
:::

::: solution exr:sql-cobweb-draw
Từ 0: $0, 1, 1.5, 1.75, 1.875$. Từ 4: $4, 3, 2.5, 2.25, 2.125$. Cả hai tiến về 2, nơi đường thẳng $y = \frac{x}{2} + 1$ cắt $y = x$. Hình mạng nhện thứ nhất leo một cầu thang từ bên dưới, còn hình thứ hai đi xuống một cầu thang từ bên trên. Vì $x_{n+1} - 2 = \frac{x_n}{2} - 1 = \frac{x_n - 2}{2}$, ta được $x_n - 2 = \frac{x_0 - 2}{2^n}$, dần tới 0 theo @thm:gsq-size.
:::

::: solution exr:sql-heron5
$x_1 = 2.25$, $x_2 = 2.236\,111$ và $x_3 = 2.236\,067\,978$. Chúng đúng 1, 3 và 9 chữ số thập phân. Các sai số $0.014$, $4.3 \cdot 10^{-5}$ và $4 \cdot 10^{-10}$ tuân theo quy luật $x_{n+1} - \sqrt5 = \frac{(x_n - \sqrt5)^2}{2x_n}$.
:::

::: solution exr:sql-sign
Giả sử $L < 0$, và đặt $\varepsilon = -L > 0$. Từ một $N$ nào đó trở đi, $|a_n - L| < -L$, nên $a_n < L + (-L) = 0$. Điều này mâu thuẫn với $a_n \ge 0$. Vậy $L \ge 0$. Với phần thứ hai, $b_n - a_n \ge 0$ và $b_n - a_n \to B - A$ theo @thm:sql-rules, nên $B - A \ge 0$. Với $a_n = 0$ và $b_n = \frac1n$ ta có $a_n < b_n$ với mọi $n$, nhưng cả hai giới hạn đều bằng 0.
:::

::: solution exr:sql-squeeze-use
(a) $\frac{1}{n^2} \le \frac{2 + \sin n}{n^2} \le \frac{3}{n^2}$, nên giới hạn là 0. (b) Các số hạng nằm giữa $-\frac{1}{\sqrt n}$ và $\frac{1}{\sqrt n}$, nên giới hạn là 0. (c) $1 - \frac1n \le \frac{n + \cos n}{n} \le 1 + \frac1n$, nên giới hạn là 1. (d) $\frac{10n}{3} - 1 < \lfloor \frac{10n}{3} \rfloor \le \frac{10n}{3}$, nên các số hạng nằm giữa $\frac{10}{3} - \frac1n$ và $\frac{10}{3}$, và giới hạn là $\frac{10}{3}$.
:::

::: solution exr:sql-conjugate
$$ \sqrt{n^2 + n} - n = \frac{(n^2 + n) - n^2}{\sqrt{n^2 + n} + n} = \frac{n}{\sqrt{n^2 + n} + n} = \frac{1}{\sqrt{1 + \frac1n} + 1}. $$
Theo @prop:sql-inside, $\sqrt{1 + \frac1n} \to 1$, nên giới hạn là $\frac12$. Lập luận “cả hai đều xấp xỉ $n$” bỏ qua độ lớn của sai số. Cả hai số đều lớn, và một sai số nhỏ so với $n$ vẫn có thể bằng $\frac12$. Thực ra $\sqrt{n^2 + n}$ gần với $n + \frac12$.
:::

::: solution exr:sql-infinity
Với $n \ge 4$, $n^2 - 3n = n(n - 3) \ge n$. Cho trước một mức $M$, gọi $N$ là một số tự nhiên với $N \ge 4$ và $N > M$. Khi đó $n^2 - 3n \ge n \ge N > M$ với mọi $n \ge N$. Với dãy thứ hai, $(n + 1)(n - 1) + 2 = n^2 + 1$, nên $\frac{n^2 + 1}{n + 1} = n - 1 + \frac{2}{n + 1} > n - 1$, lớn hơn $M$ với mọi $n > M + 1$.
:::

::: solution exr:sql-geometric
$S_n = \frac{a}{1 - r} - \frac{a}{1 - r}\,r^n$. Vì $|r| < 1$, $r^n \to 0$ theo @thm:gsq-size và định lý kẹp. Theo phần 1 và 2 của @thm:sql-rules, $S_n \to \frac{a}{1 - r} - 0 = \frac{a}{1 - r}$.
:::

::: solution exr:sql-compare
(a) $\log_2 n$, $\sqrt n$, $n^3$, $1.5^n$, $3^n$, $n!$, $n^n$. Với cặp đầu tiên, lấy $k$ với $2^k \le n < 2^{k+1}$: khi đó $\frac{\log_2 n}{\sqrt n} < \frac{k + 1}{(\sqrt2)^k}$, dần tới 0 theo @prop:sql-ladder với $b = \sqrt2$. Ngoài ra $\frac{1.5^n}{3^n} = \left(\frac12\right)^n \to 0$. Các bước còn lại có trong @prop:sql-ladder. (b) $\frac{n^5}{2^n} \to 0$, nên $\frac{2^n}{n^5} \to \infty$ theo @prop:sql-reciprocal. $\frac{10^n}{n!} \to 0$. Và $\frac{n^2 \cdot 2^n}{3^n} = \frac{n^2}{1.5^n} \to 0$.
:::

::: hint exr:sql-nth-root
Mọi số hạng trong khai triển nhị thức của $(1 + d_n)^n$ đều không âm. Chỉ giữ lại số hạng $\binom{n}{2} d_n^2$.
:::

::: solution exr:sql-nth-root
Với $n \ge 2$, định lý nhị thức cho $n = (1 + d_n)^n \ge \binom{n}{2} d_n^2 = \frac{n(n - 1)}{2}\,d_n^2$. Vậy $d_n^2 \le \frac{2}{n - 1}$ và $0 \le d_n \le \sqrt{\frac{2}{n - 1}}$. Vế phải dần tới 0 theo @prop:sql-inside, nên $d_n \to 0$ theo định lý kẹp, và $n^{1/n} = 1 + d_n \to 1$.
:::

::: hint exr:sql-nested
Nếu $a < b$ thì $\sqrt{2 + a} < \sqrt{2 + b}$, và $\sqrt{2 + b} < 2$ khi $b < 2$.
:::

::: solution exr:sql-nested
Với $n = 1$: $x_1 = 1$ và $x_2 = \sqrt3 = 1.73$, nên $1 \le x_1 < x_2 < 2$. Nếu $1 \le x_n < x_{n+1} < 2$, thì $x_{n+2} = \sqrt{2 + x_{n+1}} > \sqrt{2 + x_n} = x_{n+1}$, và $x_{n+2} < \sqrt{2 + 2} = 2$. Ngoài ra $x_{n+1} > x_n \ge 1$. Bằng quy nạp, khẳng định đúng với mọi $n$. Dãy tăng và bị chặn trên bởi 2, nên theo @thm:sql-monotone nó có giới hạn, và theo @ex:sql-fixed giới hạn đó là 2. Từ $x_1 = 3$, các số hạng $3, \sqrt5 = 2.236, 2.058, \dots$ giảm và luôn lớn hơn 2, theo cùng phép quy nạp với các bất đẳng thức đổi chiều. Chúng lại dần tới 2.
:::

::: hint exr:sql-e-squared
$\left(1 + \frac1n\right)^{2n} = a_n \cdot a_n$, và $\left(1 + \frac{1}{2n}\right)^{n} = \sqrt{a_{2n}}$.
:::

::: solution exr:sql-e-squared
Theo quy tắc tích, $a_n^2 \to e^2$. Với giới hạn thứ hai, cho $\varepsilon > 0$ và lấy $N$ với $|a_n - e| < \varepsilon$ khi $n \ge N$. Khi $n \ge N$ thì cũng có $2n \ge N$, nên $|a_{2n} - e| < \varepsilon$. Do đó $a_{2n} \to e$. Vì $\left(1 + \frac{1}{2n}\right)^{n} = \sqrt{a_{2n}}$, @prop:sql-inside cho giới hạn $\sqrt{e} = 1.648\ldots$
:::

::: hint exr:sql-fibonacci
$\frac{F_{n+2}}{F_{n+1}} = \frac{F_{n+1} + F_n}{F_{n+1}}$. Với bất đẳng thức, viết $r_{n+1} - \varphi = \frac{1}{r_n} - \frac{1}{\varphi}$ với mẫu số chung.
:::

::: solution exr:sql-fibonacci
$r_{n+1} = \frac{F_{n+1} + F_n}{F_{n+1}} = 1 + \frac{F_n}{F_{n+1}} = 1 + \frac{1}{r_n}$, và $r_n \ge 1$ vì $F_{n+1} \ge F_n$. Khi đó
$$ |r_{n+1} - \varphi| = \left|\frac{1}{r_n} - \frac{1}{\varphi}\right| = \frac{|\varphi - r_n|}{r_n\varphi} \le \frac{|r_n - \varphi|}{\varphi}. $$
Bằng quy nạp, $|r_n - \varphi| \le \frac{|r_1 - \varphi|}{\varphi^{n-1}}$. Vì $\frac{1}{\varphi} = 0.618 < 1$, vế phải dần tới 0 theo @thm:gsq-size, và $r_n \to \varphi$.
:::

::: hint exr:sql-outside
Viết $\tan\frac{\pi}{n} = \frac{\sin(\pi/n)}{\cos(\pi/n)}$, để $q_n = \frac{p_n}{\cos(\pi/n)}$.
:::

::: solution exr:sql-outside
$q_6 = 6\tan\frac{\pi}{6} = \frac{6}{\sqrt3} = 2\sqrt3 = 3.464$ và $q_{96} = 3.142\,71$, nhỏ hơn $3\frac17 = 3.142\,857$. Vì $\frac{\pi}{n} \to 0$, @prop:sql-inside cho $\cos\frac{\pi}{n} \to \cos 0 = 1$. Với $p_n \to \pi$ từ @prop:sql-pi, quy tắc thương cho $q_n = \frac{p_n}{\cos(\pi/n)} \to \frac{\pi}{1} = \pi$.
:::

::: hint exr:sql-cesaro
Cho trước $\varepsilon$, chọn $N$ với $|a_n| < \frac{\varepsilon}{2}$ khi $n > N$. Tách tổng thành $N$ số hạng đầu, có tổng là một số cố định, và phần còn lại.
:::

::: solution exr:sql-cesaro
Cho $\varepsilon > 0$, chọn $N$ như trong gợi ý, và đặt $C = |a_1| + \dots + |a_N|$. Với $n > N$,
$$ |m_n| \le \frac{C}{n} + \frac{|a_{N+1}| + \dots + |a_n|}{n} < \frac{C}{n} + \frac{n - N}{n} \cdot \frac{\varepsilon}{2} < \frac{C}{n} + \frac{\varepsilon}{2}. $$
Với $n > \frac{2C}{\varepsilon}$ thì cũng có $\frac{C}{n} < \frac{\varepsilon}{2}$, nên $|m_n| < \varepsilon$. Nếu $a_n \to L$, áp dụng điều này cho $a_n - L \to 0$: trung bình của các $a_k - L$ là $m_n - L$, nên $m_n \to L$. Với $a_n = (-1)^n$, $m_n$ bằng $-\frac1n$ hoặc 0, nên $m_n \to 0$, trong khi $a_n$ không có giới hạn.
:::

::: hint exr:sql-sine-button
Sau một lần bấm, $x_1$ nằm trong $[-1, 1]$. Với $0 < x_1 \le 1$, chỉ ra rằng các số hạng giảm và luôn dương, rồi dùng @thm:sql-monotone. Với $x_1 < 0$, dùng $\sin(-x) = -\sin x$.
:::

::: solution exr:sql-sine-button
$x_1 = \sin x_0$ nằm trong $[-1, 1]$. Nếu $x_1 = 0$ thì mọi số hạng sau đó đều bằng 0. Nếu $0 < x_1 \le 1$ thì bằng quy nạp $0 < x_{n+1} = \sin x_n < x_n \le 1$. Các số hạng giảm và bị chặn dưới bởi 0, nên chúng có một giới hạn $L$ trong $[0, 1]$, và $\sin L = L$ như trong @ex:sql-fixed. Nếu $L > 0$ thì $\sin L < L$, nên $L = 0$. Nếu $x_1 < 0$, các số hạng là số đối của các số hạng xuất phát từ $-x_1$, và chúng cũng dần tới 0.

Với nút côsin, mỗi lần bấm nhân sai số với nhiều nhất là $\sin 1 < 1$, nên sai số giảm như một cấp số nhân. Với nút sin, $\frac{x_{n+1}}{x_n} = \frac{\sin x_n}{x_n}$ nằm giữa $\cos x_n$ và 1 theo @thm:nfo-sinc, nên nó dần tới 1. Không có hệ số cố định nào nhỏ hơn 1, và các số hạng bò chậm chạp về 0: sau 100 lần bấm chúng vẫn có độ lớn $0.17$.
:::
