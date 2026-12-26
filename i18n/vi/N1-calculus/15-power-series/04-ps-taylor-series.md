---
title: Chuỗi Taylor
source: content/N1-calculus/15-power-series/04-ps-taylor-series.md
source_hash: "7651d358"
translator: agent
reviewed_by: ""
---

Theo @eq:ps-coefficient, các đạo hàm của tổng tại tâm xác định một chuỗi lũy thừa. Hãy làm theo chiều ngược lại: bắt đầu với một hàm trơn $f$ và lập chuỗi với các hệ số $f^{(n)}(a)/n!$. Các tổng riêng của nó là các đa thức Taylor của Chương 9 (@def:taylor-polynomial). Chuỗi đó có hội tụ không, và tổng của nó có phải là $f$ không?

::: definition def:taylor-series (Chuỗi Taylor)
Cho $f$ có đạo hàm mọi cấp trên một khoảng mở chứa $a$. **Chuỗi Taylor** của $f$ tại $a$ là chuỗi lũy thừa
$$ \sum_{n=0}^\infty \frac{f^{(n)}(a)}{n!} (x - a)^n . $$
Tổng riêng bậc $n$ của nó là đa thức Taylor $T_n(x)$ của $f$ tại $a$.
:::

::: lean def:taylor-series
:::

::: definition def:analytic-at (Hàm giải tích)
Hàm $f$ là **giải tích** tại $a$ nếu có một $\delta > 0$ và các hệ số $c_n$ sao cho
$$ f(x) = \sum_{n=0}^\infty c_n (x - a)^n \qquad\text{với mọi } x \text{ thỏa mãn } |x - a| < \delta . $$
Hàm đó giải tích trên một khoảng mở $I$ nếu nó giải tích tại mọi điểm của $I$.
:::

::: lean def:analytic-at
:::

Nếu $f$ giải tích tại $a$ thì theo @cor:ps-smooth, với tâm dời về $a$, chuỗi trong định nghĩa là chuỗi Taylor của $f$ tại $a$. Vậy $f$ giải tích tại $a$ khi và chỉ khi chuỗi Taylor của nó tại $a$ hội tụ về $f$ trên một khoảng nào đó quanh $a$.

::: example ex:ps-taylor-examples (Các hàm giải tích)
1. Một đa thức giải tích tại mọi điểm: chuỗi Taylor của nó tại $a$ dừng sau hữu hạn số hạng, và tổng của nó là chính đa thức đó (@exr:ps-recenter có chứng minh cho mọi chuỗi lũy thừa).
2. $f(x) = 1/x$ tại $a = 1$. Ở đây $f^{(n)}(x) = (-1)^n n!/x^{n+1}$, nên $f^{(n)}(1)/n! = (-1)^n$, và chuỗi Taylor là $\sum (-1)^n (x - 1)^n$. Đây là chuỗi hình học theo $1 - x$, có tổng $1/(1 + (x - 1)) = 1/x$ với $|x - 1| < 1$. Vậy $f$ giải tích tại 1, và chuỗi hội tụ đúng trên $(0, 2)$, tức là tới điểm 0, nơi $f$ không xác định.
:::

Định lý tiếp theo trả lời câu hỏi thứ hai bằng một cận cho phần dư.

::: theorem thm:taylor-series-converges (Sự hội tụ của chuỗi Taylor)
Cho $f$ có đạo hàm mọi cấp trên $I = (a - r, a + r)$, và giả sử có các hằng số $M$ và $K$ sao cho
$$ |f^{(n)}(x)| \le M K^n \qquad\text{với mọi } n \ge 0 \text{ và mọi } x \in I . $$
Khi đó chuỗi Taylor của $f$ tại $a$ hội tụ về $f(x)$ với mọi $x \in I$.
:::

::: proof
Cho $x \in I$. Theo định lý Taylor với phần dư dạng Lagrange (@thm:taylor-lagrange), có một $\xi$ nằm giữa $a$ và $x$, nên $\xi \in I$, sao cho
$$ f(x) - T_n(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!} (x - a)^{n+1} . $$
Vậy $|f(x) - T_n(x)| \le M \, b^{n+1}/(n + 1)!$ với $b = K|x - a|$. Với mỗi $b \ge 0$, chuỗi $\sum b^n/n!$ hội tụ theo @thm:ratio-test, vì tỉ số $b/(n + 1)$ dần tới 0 (với $b = 0$ thì không có gì phải chứng minh). Các số hạng của nó dần tới 0 theo @prop:ser-terms-to-zero, nên $T_n(x) \to f(x)$.
:::

::: lean thm:taylor-series-converges
:::

::: example ex:ps-exp-sin-cos (Hàm mũ, sin và cos)
Với các hàm của Chương 16: mọi đạo hàm của $\exp$ đều là $\exp$, và trên $(-r, r)$ chúng không vượt quá $e^r$, nên $M = e^r$ và $K = 1$ thỏa mãn. Các đạo hàm của $\sin$ và $\cos$ là $\pm \sin$ và $\pm \cos$, bị chặn bởi $M = 1$ với $K = 1$, trên mọi khoảng. Vậy với mọi $x$ thực
$$ e^x = \sum_{n=0}^\infty \frac{x^n}{n!} , \qquad \sin x = \sum_{n=0}^\infty \frac{(-1)^n x^{2n+1}}{(2n + 1)!} , \qquad \cos x = \sum_{n=0}^\infty \frac{(-1)^n x^{2n}}{(2n)!} . $$
Chương 16 đi theo chiều ngược lại và định nghĩa ba hàm này bằng các chuỗi đó.
:::

Giả thiết này không phải là điều kiện cần: các đạo hàm $n!/(1 - x)^{n+1}$ của $1/(1 - x)$ không có cận dạng $M K^n$ ở gần 0, nhưng hàm này giải tích tại đó. Ví dụ tiếp theo là một hàm trơn có chuỗi Taylor hội tụ khắp nơi, nhưng không hội tụ về hàm đó.

::: example ex:ps-flat (Một hàm trơn không giải tích)
Đặt $g(x) = e^{-1/x^2}$ với $x \ne 0$ và $g(0) = 0$. Mục cuối của Chương 9 chứng minh rằng $g$ có đạo hàm mọi cấp trên $\mathbb{R}$ và $g^{(n)}(0) = 0$ với mọi $n$. Vậy chuỗi Taylor của $g$ tại 0 là chuỗi không. Nó hội tụ với mọi $x$, có tổng bằng 0, nhưng $g(x) > 0$ với $x \ne 0$. Chuỗi Taylor chỉ bằng $g$ tại 0, và $g$ không giải tích tại 0. @fig:ps-analytic-smooth so sánh $g$ với $\exp$.
:::

::: figure fig:ps-analytic-smooth {fig=n1-analytic-vs-smooth width=1}
Giải tích và chỉ trơn. (a) $e^x$ và các đa thức Taylor $T_1$, $T_2$ và $T_4$ của nó tại 0, tiến lại gần nó trên toàn khoảng. (b) $g(x) = e^{-1/x^2}$ và các đa thức Taylor của nó tại 0, tất cả đều là đa thức không nằm trên trục. Đồ thị của $g$ quá phẳng tại 0 nên không đa thức Taylor nào thấy được nó.
:::

::: example ex:ps-taylor-no-derivatives (Chuỗi Taylor không cần đạo hàm)
Tìm chuỗi Taylor của $f(x) = 1/(1 + x^2)$ tại $a = 0$ và bán kính hội tụ của nó, mà không tính đạo hàm.

Theo @prop:ser-geometric với $-x^2$, $f(x) = \sum_{n=0}^\infty (-1)^n x^{2n}$ với $|x| < 1$. Đây là một chuỗi lũy thừa có tổng $f$ ở gần 0, nên theo @cor:ps-uniqueness nó là chuỗi Taylor của $f$ tại 0. Các hệ số cho các đạo hàm: $f^{(2n)}(0) = (-1)^n (2n)!$ và $f^{(2n+1)}(0) = 0$. Tại $x = 1$ các số hạng là $\pm 1$, nên bán kính đúng bằng 1, mặc dù $f$ trơn trên toàn $\mathbb{R}$. Phần ghi chú giải thích bán kính này.
:::

::: pitfall pit:ps-taylor-converges
"Chuỗi Taylor hội tụ" và "chuỗi Taylor hội tụ về $f$" là hai mệnh đề khác nhau. Chuỗi của $g$ trong @ex:ps-flat hội tụ khắp nơi, nhưng về một hàm sai. Để chứng minh tổng là $f$, hãy chặn phần dư $f - T_n$ như trong @thm:taylor-series-converges, hoặc tìm một chuỗi lũy thừa cho $f$ bằng một cách khác và dùng @cor:ps-uniqueness.
:::

::: check chk:ps-taylor-series
1. Tìm chuỗi Taylor của $f(x) = 1/(2 - x)$ tại $a = 0$ và bán kính hội tụ của nó.
2. Tìm chuỗi Taylor của $x^3$ tại $a = 1$.
3. Một hàm $f$ trơn trên $\mathbb{R}$ với $|f^{(n)}(x)| \le 2^n$ với mọi $n$ và $x$, và $f^{(n)}(0) = 0$ với mọi $n$. Hàm $f$ là gì?
:::
