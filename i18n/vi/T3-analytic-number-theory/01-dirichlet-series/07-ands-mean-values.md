---
title: "Các giá trị trung bình"
source: content/T3-analytic-number-theory/01-dirichlet-series/07-ands-mean-values.md
source_hash: "9ee7e7d5"
translator: agent
reviewed_by: ""
---

Nếu $h = f * g$, thì $\sum_{n \le x} h(n)$ là tổng của $f(a) g(b)$ theo các điểm nguyên $(a, b)$ với $ab \le x$. T1 đã đếm các điểm như vậy khi $f = g = \mathbf{1}$, với một nhát cắt tại $\sqrt x$ (@prop:arf-hyperbola). Ta cần hai hàm và một nhát cắt mà ta có thể chọn.

::: lemma lem:ands-hyperbola (Phương pháp hyperbol)
Cho $f$ và $g$ là các hàm số học có các tổng $F(x) = \sum_{n \le x} f(n)$ và $G(x) = \sum_{n \le x} g(n)$. Cho $y, z \ge 1$ là các số thực và $x = yz$. Khi đó
$$ \sum_{n \le x} (f * g)(n) = \sum_{a \le y} f(a)\, G\Big( \frac xa \Big) + \sum_{b \le z} g(b)\, F\Big( \frac xb \Big) - F(y)\, G(z) . $$ {#eq:ands-hyperbola}
:::

::: proof
Vế trái là tổng của $f(a) g(b)$ theo các cặp số nguyên dương với $ab \le x$. Mỗi cặp như vậy có $a \le y$ hoặc $b \le z$, vì nếu không thì $ab > yz = x$. Các cặp với $a \le y$ cho tổng thứ nhất, vì $b$ chạy tới $\frac xa$. Các cặp với $b \le z$ cho tổng thứ hai. Một cặp có cả $a \le y$ và $b \le z$ thì có $ab \le x$, và nó được đếm hai lần. Các cặp này có tổng $F(y) G(z)$.
:::

@fig:ands-hyperbola cho thấy hai dải với $x = 30$.

::: figure fig:ands-hyperbola {fig=t3-ands-hyperbola width=0.8}
Các điểm nguyên với $ab \le 30$. Tổng thứ nhất của bổ đề, ở đây với $y = 5$, lấy các điểm trong dải thẳng đứng $a \le 5$. Tổng thứ hai lấy các điểm trong dải nằm ngang $b \le 6$. Các điểm trong hình chữ nhật (màu đậm) nằm trong cả hai dải.
:::

Máy tính chỉ cần các tổng $F$ và $G$ tại khoảng $y + z$ điểm. Với $y = z = 10^3$, nó tìm được $D(10^6) = 13\,970\,034$ từ 2000 số hạng. Một nhát cắt tùy chọn có ích khi ta biết nhiều hơn về một trong hai tổng, như trong các Chương 3 và 9.

## Giá trị trung bình của một hàm

Nếu $\frac1x \sum_{n \le x} f(n)$ có giới hạn khi $x \to \infty$, thì giới hạn đó là **giá trị trung bình của hàm số học** $f$. Với $\mu(n)^2$, đó là tỉ lệ các số nguyên không có ước chính phương. Một phần tư các số nguyên chia hết cho 4, một phần chín chia hết cho 9, và cứ thế. Nếu các điều kiện này độc lập, câu trả lời sẽ là $\prod_p (1 - \frac{1}{p^2}) = \frac{1}{\zeta(2)} = 0.6079$. Định lý sau chứng minh điều đó.

::: theorem thm:ands-mean-value (Giá trị trung bình của một tích chập)
Cho $f = \mathbf{1} * g$ với $\sum_{n = 1}^\infty \frac{\lvert g(n) \rvert}{n} < \infty$. Khi đó $f$ có giá trị trung bình $\sum_{n = 1}^\infty \frac{g(n)}{n}$.
:::

::: proof
Ta có $f(n) = \sum_{d \mid n} g(d)$, và có $\lfloor \frac xd \rfloor$ bội của $d$ không vượt quá $x$. Vậy
$$ \sum_{n \le x} f(n) = \sum_{d \le x} g(d) \Big\lfloor \frac xd \Big\rfloor = x \sum_{d \le x} \frac{g(d)}{d} + O\Big( \sum_{d \le x} \lvert g(d) \rvert \Big) . $$ {#eq:ands-mean-sum}
Chia cho $x$. Số hạng thứ nhất tiến tới $\sum \frac{g(d)}{d}$. Với số hạng sai số, hãy cắt tổng tại $\sqrt x$. Ta có $\frac1x \le \frac{1}{\sqrt x} \cdot \frac1d$ với $d \le \sqrt x$, và $\frac1x \le \frac1d$ với $\sqrt x < d \le x$. Vậy sai số không vượt quá $\frac{1}{\sqrt x} \sum_d \frac{\lvert g(d) \rvert}{d} + \sum_{d > \sqrt x} \frac{\lvert g(d) \rvert}{d}$, và cả hai phần tiến tới 0.
:::

Nói theo ngôn ngữ của các hàm, $\sum f(n) n^{-s} = \zeta(s)\, G(s)$, trong đó $G$ là chuỗi của $g$, và giá trị trung bình là $G(1)$. Với $f(n) = \mu(n)^2$, bảng của @sec:ands-euler-product cho $G(s) = \frac{1}{\zeta(2s)}$.

::: corollary cor:ands-squarefree (Các số không có ước chính phương)
Với $x \ge 1$ ta có $\sum_{n \le x} \mu(n)^2 = \frac{6}{\pi^2}\, x + O(\sqrt x)$.
:::

::: proof
Từ $\frac{1}{\zeta(2s)} = \sum \mu(d) d^{-2s}$ ta đọc được $g(d^2) = \mu(d)$, và $g(n) = 0$ nếu $n$ không là số chính phương. Theo tính duy nhất, $\mu^2 = \mathbf{1} * g$. Vậy
$$ \sum_{n \le x} \mu(n)^2 = \sum_{d \le \sqrt x} \mu(d) \Big\lfloor \frac{x}{d^2} \Big\rfloor = x \sum_{d \le \sqrt x} \frac{\mu(d)}{d^2} + O(\sqrt x) . $$ {#eq:ands-squarefree-count}
Tổng theo mọi $d$ là $\frac{6}{\pi^2}$, theo @prop:ands-first-series. Phần còn thiếu không vượt quá $\frac1x + \int_{\sqrt x}^\infty \frac{du}{u^2} = \frac1x + \frac{1}{\sqrt x}$. Nhân với $x$, phần này là $O(\sqrt x)$.
:::

| $x$ | số các $n \le x$ không có ước chính phương | $\frac{6}{\pi^2} x$ | sai số |
| --- | --- | --- | --- |
| $10^2$ | 61 | 60.79 | 0.21 |
| $10^4$ | 6 083 | 6 079.27 | 3.73 |
| $10^6$ | 607 926 | 607 927.10 | $-1.10$ |

## Bài toán ước số

Với $\tau = \mathbf{1} * \mathbf{1}$, định lý không áp dụng được, vì $\sum \frac1n$ phân kỳ. Trung bình của $\tau$ không có giới hạn. Nếu chỉ dùng tổng $\sum_{a \le x} \lfloor \frac xa \rfloor$, ta mắc một sai số $O(1)$ với mỗi $a$, và tổng cộng là $O(x)$. Với nhát cắt tại $\sqrt x$, chỉ có $2 \sqrt x$ sai số như vậy.

::: theorem thm:ands-divisor (Định lý ước số của Dirichlet)
Với $x \ge 1$
$$ D(x) = \sum_{n \le x} \tau(n) = x \log x + (2\gamma - 1)\, x + O(\sqrt x) . $$ {#eq:ands-divisor}
:::

::: proof
Lấy $f = g = \mathbf{1}$ và $y = z = \sqrt x$ trong @lem:ands-hyperbola. Khi đó $F(u) = G(u) = \lfloor u \rfloor$, và $D(x) = 2 \sum_{a \le \sqrt x} \lfloor \frac xa \rfloor - \lfloor \sqrt x \rfloor^2$. Nếu bỏ các dấu phần nguyên, tổng thứ nhất thay đổi không quá 1 với mỗi $a$. Bình phương của $\lfloor \sqrt x \rfloor = \sqrt x + O(1)$ là $x + O(\sqrt x)$. Với @eq:ands-harmonic tại điểm $\sqrt x$
$$ D(x) = 2x \Big( \log \sqrt x + \gamma + O\Big( \frac{1}{\sqrt x} \Big) \Big) - x + O(\sqrt x) = x \log x + (2\gamma - 1)\, x + O(\sqrt x) . $$
:::

| $x$ | $D(x)$ | các số hạng chính | sai số | sai số chia cho $\sqrt x$ |
| --- | --- | --- | --- | --- |
| $10^2$ | 482 | 475.96 | 6.04 | 0.604 |
| $10^4$ | 93 668 | 93 647.72 | 20.28 | 0.203 |
| $10^6$ | 13 970 034 | 13 969 941.89 | 92.11 | 0.092 |

Cột cuối nhỏ dần, nên số mũ $\frac12$ có lẽ là quá lớn. Những số mũ $\theta$ nào dùng được trong $O(x^\theta)$? Đây là **bài toán ước số Dirichlet**. Sai số không phải là $O(x^\theta)$ với bất kỳ $\theta < \frac14$ nào, và có một giả thuyết chưa được chứng minh rằng mọi $\theta > \frac14$ đều dùng được [@titchmarsh1986, Chương 12]. Trong Chương 9 ta chứng minh $O(x^{1/3} \log x)$ bằng các tổng mũ.

## Bài toán đường tròn

Có bao nhiêu cặp số nguyên $(a, b)$ thỏa mãn $a^2 + b^2 \le x$? Số đó là $\sum_{0 \le n \le x} r_2(n)$, trong đó $r_2(n)$ là số cặp với $a^2 + b^2 = n$. Ở đây tổng bắt đầu từ $n = 0$, và $r_2(0) = 1$ đếm gốc tọa độ.

Với $x = 10^4$ có 31 417 cặp, và $\pi x = 31\,415.93$. Với $x = 10^6$ có 3 141 549 cặp, và $\pi x$ lớn hơn $43.65$ đơn vị.

::: proposition prop:ands-circle (Các điểm nguyên trong một đĩa)
Với $x \ge 1$ ta có $\sum_{0 \le n \le x} r_2(n) = \pi x + O(\sqrt x)$. Ước lượng này cũng đúng cho tổng bắt đầu từ $n = 1$.
:::

Ý tưởng nằm ở @fig:ands-circle. Đặt một hình vuông cạnh 1 quanh mỗi điểm nguyên của đĩa. Tổng diện tích của các hình vuông là số mà ta muốn tìm. Hợp của chúng gần như là đĩa bán kính $\sqrt x$. @exr:ands-circle yêu cầu bạn hoàn thành chứng minh.

::: figure fig:ands-circle {fig=t3-ands-circle width=0.6}
Các hình vuông đơn vị quanh 69 điểm nguyên với $a^2 + b^2 \le 20$. Chúng phủ đĩa trong có bán kính $\sqrt{20} - \frac{\sqrt2}{2}$, và chúng nằm trong đĩa ngoài có bán kính $\sqrt{20} + \frac{\sqrt2}{2}$. Đường tròn ở giữa có bán kính $\sqrt{20}$.
:::

**Bài toán đường tròn Gauss** hỏi số mũ tốt nhất trong số hạng sai số này. Giả thuyết một lần nữa là $\frac14$. Hai bài toán rất gần nhau.

::: example ex:ands-two-squares (Đường tròn bằng phương pháp hyperbol)
Theo @prop:sqs-r2, $r_2(n) = 4 \sum_{d \mid n} \chi(d)$ với $n \ge 1$. Ở đây $\chi(d)$ bằng $1$ với $d = 4k + 1$, bằng $-1$ với $d = 4k + 3$, và bằng 0 với $d$ chẵn. Vậy $r_2 = 4\, (\mathbf{1} * \chi)$, và các tổng của $\chi$ chỉ nhận các giá trị 0 và 1. Trong bổ đề với $f = \mathbf{1}$, $g = \chi$ và $y = z = \sqrt x$, tổng thứ nhất và tích là $O(\sqrt x)$. Vậy
$$ \sum_{1 \le n \le x} \frac{r_2(n)}{4} = \sum_{b \le \sqrt x} \chi(b) \Big\lfloor \frac xb \Big\rfloor + O(\sqrt x) = x \sum_{b \le \sqrt x} \frac{\chi(b)}{b} + O(\sqrt x) . $$
Chuỗi $1 - \frac13 + \frac15 - \cdots$ có tổng $\frac\pi4$ (@prop:leibniz-pi), và phần còn thiếu sau $\sqrt x$ không vượt quá $\frac{1}{\sqrt x}$. Vậy ta lại được $\frac{\pi x}{4} + O(\sqrt x)$.
:::

::: check chk:ands-mean-values
1. Dùng @lem:ands-hyperbola với $y = 2$ và $z = 5$ để tìm $D(10)$.
2. Cho $g(1) = 1$, $g(2) = -1$ và $g(n) = 0$ với các $n$ khác. Hàm $f$ nào là $\mathbf{1} * g$, và giá trị trung bình của nó là gì?
3. Hàm $\log n$ không có giá trị trung bình. $\Lambda(n)$ có giá trị trung bình không? Các cận của Chebyshev cho bạn biết gì?
:::
