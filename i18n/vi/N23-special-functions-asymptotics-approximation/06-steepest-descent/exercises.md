---
title: "Bài tập"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/exercises.md
source_hash: "443afc53"
translator: agent
reviewed_by: ""
---

::: exercise exr:sdpt-sine {level=1}
Tìm ba số hạng đầu tiên của khai triển của $\int_0^{\pi/2} e^{-x \sin t} \, dt$ khi $x \to \infty$. Kiểm tra các số hạng đó tại $x = 10$, ở đó tích phân bằng $0.1011264$.
:::

::: exercise exr:sdpt-beta {level=1}
Đối với tích phân $I_n$ của @eq:sdpt-peak, chỉ ra rằng
$$ I_n = \sqrt{\frac\pi n} \, \Big( 1 - \frac{3}{8n} + O \Big( \frac{1}{n^2} \Big) \Big) . $$
So sánh với bảng của @sec:sdpt-opening.
:::

::: exercise exr:sdpt-reciprocal {level=1}
1. Tìm số hạng chính và số hạng hiệu chỉnh đầu tiên của $\int_0^\infty e^{-x(t + 1/t)} \, dt$ khi $x \to \infty$.
2. Tại $x = 10$, tích phân bằng $1.176612 \cdot 10^{-9}$. Các sai số tương đối khi có và khi không có số hạng hiệu chỉnh lớn bao nhiêu?
:::

::: exercise exr:sdpt-directions {level=1}
Cho $f(z) = z - \frac{z^3}3$.

1. Tìm các điểm yên ngựa, các giá trị tại đó và các hướng dốc nhất.
2. Một đường dốc nhất rời điểm yên ngựa 1 về bên trái. Đường này kết thúc ở đâu?
3. Tìm các đường dốc nhất xuất phát từ $-1$. Các đường này kết thúc trong những hình quạt nào ở vô cùng?
:::

::: exercise exr:sdpt-gamma-forms {level=2}
1. Đặt $t = xe^w$ trong tích phân Euler, và chỉ ra rằng với $x > 0$
$$ \Gamma(x + 1) = x^{x+1} \int_{-\infty}^\infty e^w e^{-x(e^w - w)} \, dw , \qquad \Gamma(x) = x^x \int_{-\infty}^\infty e^{-x(e^w - w)} \, dw . $$
2. Tính số $A$ của @eq:sdpt-correction cho cả hai tích phân. Tính cả số đó cho $\Gamma(x) = x^x \int_0^\infty \frac1s \, e^{-x(s - \ln s)} \, ds$.
3. Giải thích vì sao ba số này bằng nhau.
:::

::: exercise exr:sdpt-wallis {level=2}
Đặt $W_n = \int_0^{\pi/2} \sin^n \theta \, d\theta$.

1. Chỉ ra rằng $W_n = \sqrt{\frac{\pi}{2n}} \, \big( 1 - \frac{1}{4n} + O(n^{-2}) \big)$.
2. So sánh kết quả này với công thức chính xác $W_n W_{n-1} = \frac{\pi}{2n}$.
:::

::: exercise exr:sdpt-fresnel-tail {level=2}
1. Chỉ ra rằng với $x > 0$
$$ \int_x^\infty e^{it^2} \, dt = \frac{i}{2x} \, e^{ix^2} + R , \qquad |R| \le \frac{1}{2x^3} . $$
2. Tính $\int_0^5 \cos(t^2) \, dt$ theo cách này, và so sánh sai số với cận. Giá trị đúng là $0.6114667$.
:::

::: exercise exr:sdpt-cubic-phase {level=2}
Chỉ ra rằng $\int_0^1 e^{ixt^3} \, dt = \Gamma \big( \frac43 \big) \, e^{i\pi/6} \, x^{-1/3} + O \big( \frac1x \big)$ khi $x \to +\infty$. (Quay nửa đường thẳng $[0, \infty)$ một góc.)
:::

::: exercise exr:sdpt-middle-trinomial {level=2}
Gọi $T_n$ là hệ số của $z^n$ trong $(1 + z + z^2)^n$.

1. Chỉ ra rằng $T_n = \frac{1}{2\pi} \int_{-\pi}^\pi (1 + 2 \cos\theta)^n \, d\theta$.
2. Chỉ ra rằng $T_n = \frac{3^{n + 1/2}}{2\sqrt{\pi n}} \, \big( 1 - \frac{3}{16n} + O(n^{-2}) \big)$. Với $n$ lẻ, hàm dưới dấu tích phân nhận cả hai dấu. Vì sao điều này không gây trở ngại gì?
:::

::: exercise exr:sdpt-legendre-large {level=2}
Cho $a > 0$. Dùng @eq:sdpt-legendre-integral để chỉ ra rằng khi $n \to \infty$,
$$ P_n(\cosh a) \sim \frac{e^{(n + 1/2) a}}{\sqrt{2\pi n \sinh a}} . $$
:::

::: exercise exr:sdpt-constant-phase {level=2}
Cho $f$ chỉnh hình trên một miền $D$ với $f' \ne 0$, và cho $\gamma$ là một đường trơn trong $D$ với $|\gamma'(s)| = 1$.

1. Chỉ ra rằng $\frac{d}{ds} \operatorname{Re} f(\gamma(s)) \ge -|f'(\gamma(s))|$. Với $\gamma'(s)$ nào thì có đẳng thức?
2. Giả sử có đẳng thức với mọi $s$. Chỉ ra rằng $\operatorname{Im} f$ không đổi trên $\gamma$.
3. Giả sử $\operatorname{Im} f$ không đổi trên $\gamma$. Chỉ ra rằng $\operatorname{Re} f$ giảm nhanh nhất có thể, hoặc tăng nhanh nhất có thể.
:::

::: exercise exr:sdpt-square {level=2}
Đặt $Q(x) = \int_0^1 \int_0^1 e^{-x(s + t + st)} \, ds \, dt$ với $x > 0$.

1. Vì sao @thm:sdpt-laplace-many không áp dụng được?
2. Chỉ ra rằng $\big| Q(x) - \frac{1}{x^2} \, S \big( \frac1x \big) \big| \le \frac{e^{-x}}{x^2}$ với hàm $S(y) = \int_0^\infty \frac{e^{-u}}{1 + yu} \, du$ của @sec:asxp-opening.
3. Tìm khai triển của $Q(x)$ khi $x \to \infty$.
:::

::: exercise exr:sdpt-airy-fourier {level=2}
Cho $x > 0$, và cho $a$ là số thực.

1. Chỉ ra rằng $\int_{-\infty}^\infty e^{ix(t^3/3 + at)} \, dt = 2\pi \, x^{-1/3} \, \mathrm{Ai}(a \, x^{2/3})$ dưới dạng một tích phân suy rộng.
2. Lấy $a = -1$. Cộng các số hạng của @eq:sdpt-stationary với $g = 1$ tại cả hai điểm dừng, và so sánh tổng với @eq:sdpt-airy-minus.
:::

::: exercise exr:sdpt-moving-minimum {level=3}
Đặt $G(x) = \int_0^\infty e^{-t - x/\sqrt t} \, dt$ với $x > 0$.

1. Thừa số $e^{-t}$ không chứa $x$. Chỉ ra rằng phương pháp Laplace với $\varphi(t) = \frac{1}{\sqrt t}$ và $g(t) = e^{-t}$ không cho kết quả nào. Hàm dưới dấu tích phân lớn nhất ở đâu?
2. Chọn một biến $s$ với $t = x^k s$ trong đó $k$ là một số thích hợp, và chỉ ra rằng với $t_0 = (x/2)^{2/3}$, khi $x \to \infty$,
$$ G(x) = 2 \sqrt{\frac{\pi t_0}{3}} \; e^{-3t_0} \Big( 1 + \frac{5}{36 \, t_0} + O \Big( \frac{1}{t_0^2} \Big) \Big) . $$
:::

::: exercise exr:sdpt-airy-zeros {level=3}
Với $x > 0$, đặt $\zeta = \frac23 x^{3/2}$ và $W(\zeta) = \sqrt\pi \, x^{1/4} \, \mathrm{Ai}(-x)$. Với $j \ge 0$, đặt $\zeta_j = \frac\pi4 + j\pi$.

1. Chỉ ra rằng $\mathrm{Ai}$ không có không điểm thực nào $\ge -1$, và rằng $W(\zeta) > 0$ với $0 < \zeta \le \zeta_0$.
2. Chỉ ra rằng $W$ có dấu $(-1)^j$ tại $\zeta_j$.
3. Chỉ ra rằng $W'' = -\big( 1 + \frac{5}{36 \zeta^2} \big) W$. So sánh $W$ với một hàm sin, và chỉ ra rằng khoảng cách giữa hai không điểm của $W$ trong $(\zeta_0, \infty)$ ít nhất là $\frac{9\pi}{10}$.
4. Từ đó suy ra rằng $\mathrm{Ai}$ có vô hạn không điểm thực $0 > a_1 > a_2 > \cdots$, rằng mỗi khoảng $(\zeta_{k-1}, \zeta_k)$ ứng với đúng một trong các không điểm này, và rằng
$$ a_k = - \Big( \frac{3\pi (4k - 1)}{8} \Big)^{2/3} \Big( 1 + O \Big( \frac{1}{k^2} \Big) \Big) \qquad (k \to \infty) . $$
:::

::: exercise exr:sdpt-debye-oscillating {level=3}
Cho $0 < \beta < \frac\pi2$ cố định. Chỉ ra rằng khi $n \to \infty$ qua các số nguyên,
$$ J_n \Big( \frac{n}{\cos\beta} \Big) = \sqrt{\frac{2}{\pi n \tan\beta}} \; \Big( \cos \big( n(\tan\beta - \beta) - \tfrac\pi4 \big) + O \Big( \frac1n \Big) \Big) . $$
(Thử đường $w = \delta \, (|v| - \beta) + iv$ với $-\pi \le v \le \pi$ và một số $\delta > 0$ nhỏ.)
:::

::: exercise exr:sdpt-coefficient-bound {level=3}
Trong @thm:sdpt-laplace, cho $\mu \ge 1$, và giả sử $p(\tau) = \sum p_n \tau^n$ và $q(\tau) = \sum q_n \tau^n$ hội tụ với $|\tau| \le r$, trong đó $|p(\tau) - p_0| \le \frac{p_0}2$ và $|q(\tau)| \le M$ với các $\tau$ này.

1. Chỉ ra rằng $|c_n| \le \frac M\mu \, r^{-n} \big( \frac{2}{p_0} \big)^{(n+\alpha)/\mu}$ với mọi $n$.
2. Từ đó có một cận cho số hạng thứ $n$ trong @eq:sdpt-laplace. Chỉ ra rằng các cận này giảm chừng nào còn có $\frac{n + \alpha}{\mu} \le \frac12 \, p_0 \, r^\mu x$. Vậy số các số hạng có ích tăng ít nhất như $x$.
:::

::: exercise exr:sdpt-transition {level=4 source=olver2026}
Cho $a$ là số thực, và cho $n$ là số nguyên dương.

1. Chỉ ra rằng ta có, đều với $a$ trong mỗi khoảng bị chặn,
$$ \Big( \frac n2 \Big)^{1/3} J_n \big( n + a n^{1/3} \big) \to \mathrm{Ai} \big( {-2^{1/3}} a \big) \qquad (n \to \infty) . $$
2. Gọi $j_n$ là không điểm dương nhỏ nhất của $J_n$, và gọi $a_1 = -2.338107$ là không điểm lớn nhất của $\mathrm{Ai}$. Chỉ ra rằng $J_n > 0$ trên $(0, n]$, và rằng $j_n = n + 2^{-1/3} |a_1| \, n^{1/3} + o(n^{1/3})$. Kiểm tra công thức này với $j_{100} = 108.8362$.
:::

::: exercise exr:sdpt-airy-program {level=2 compute=true}
1. Viết một chương trình cho @eq:sdpt-airy-rule với $x$ phức. Tính $\mathrm{Ai}(2 + i)$ với $N = 5$, $10$ và $20$ và các bước $h$ thích hợp.
2. Làm thế nào để thấy độ chính xác mà không cần bảng?
3. So sánh với số hạng chính của @thm:sdpt-airy và với tổng của hai số hạng.
:::

::: exercise exr:sdpt-lean {level=2 lean=true}
Phép tích phân từng phần cho $(2n + 1) \, I_n = 2n \, I_{n-1}$ đối với tích phân $I_n$ của @eq:sdpt-peak và $n \ge 1$. Chứng minh điều này trong Lean, dưới dạng
$$ (2n + 3) \int_{-1}^1 (1 - t^2)^{n+1} \, dt = (2n + 2) \int_{-1}^1 (1 - t^2)^n \, dt \qquad (n \ge 0) . $$
Dùng đạo hàm của $t \, (1 - t^2)^{n+1}$ và `intervalIntegral.integral_eq_sub_of_hasDerivAt`.
:::

## Cùng trao đổi

- Với $x$ lớn, tích phân $\int g \, e^{-x\varphi}$ chỉ biết một vài đạo hàm tại một điểm. Điều này nói gì về bài toán ngược, tức là tìm $\varphi$ và $g$ từ tích phân?
- Nhìn bằng mắt thì đường dốc nhất là đường tốt nhất. Khi nào bạn sẽ lấy một đường gấp khúc hoặc một đường tròn thay cho đường đó?
- Trong vật lý, $\int e^{iS/\hbar}$ là một tổng trên mọi đường đi của một hạt, và $S$ là hàm tác dụng. Những đường đi nào còn lại khi $\hbar$ nhỏ? Chương này chứng minh được điều gì về vấn đề đó, và không chứng minh điều gì?
