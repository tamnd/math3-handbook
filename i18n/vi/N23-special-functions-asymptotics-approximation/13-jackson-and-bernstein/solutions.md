---
title: "Lời giải"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/solutions.md
source_hash: "238b929c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:jkbn-opening
1. Sai số xấp xỉ bằng $\frac{0.4}{\sqrt n}$. Vậy $n$ xấp xỉ bằng $(0.4 / 0.001)^2 = 160000$.
2. Với $n$ cố định, sai số nhỏ hơn ở gần hai đầu nếu $f''$ bị chặn ở đó. Tại hai đầu, sai số bằng 0, vì $B_n f(0) = f(0)$ và $B_n f(1) = f(1)$.
:::

::: answer chk:jkbn-moduli
1. Môđun này bằng 0, vì sai phân bậc hai của một hàm bậc nhất bằng 0.
2. Ba bước có độ dài nhiều nhất là $0.1$ là đủ, nên $\omega(f, 0.25) \le 3 \cdot 0.02 = 0.06$. Phần 2 của @prop:jkbn-moduli-rules cho $0.07$.
3. Hàm $|\sin t|$ là một hàm Lipschitz, nên hàm này thuộc lớp Zygmund. Đối với $\sqrt{|\sin t|}$, sai phân bậc hai tại 0 là $2 \sqrt{|\sin h|}$. Sai phân này không phải là $O(h)$, nên hàm này không thuộc lớp đó.
:::

::: answer chk:jkbn-jackson
1. Đó là trung bình của $f$. Tích chập của $f'$ và $B$ cho $f$ trừ đi trung bình của $f$.
2. Ta có $E_n^*(f) \le 2 \sqrt{\frac{\pi}{2(n+1)}}$, tức là tốc độ $n^{-1/2}$.
3. Sóng tam giác trong phần 3 có $\lVert f' \rVert = 1$ và có sai số đúng bằng $\frac{\pi}{2(n+1)}$.
:::

::: answer chk:jkbn-smooth
1. Theo @thm:jkbn-smooth với $r = 2$, ta cần $\frac{\pi}{2(n+1)} \le 10^{-2}$, nên $n + 1 \ge 157.1$ và $n \ge 157$.
2. Đạo hàm cấp 4 là $120 |x|$. Hàm này liên tục tuyệt đối và có đạo hàm bị chặn. Vậy $r \le 5$.
3. Trên đoạn, đạo hàm của một đa thức bậc $n$ có bậc $n - 1$, nên mỗi bước có bậc riêng. Trong trường hợp tuần hoàn, bậc như nhau trong mỗi bước.
:::

::: answer chk:jkbn-inequalities
1. Nhiều nhất là 30, theo @thm:jkbn-bernstein.
2. Bernstein cho $|p'(0)| \le 10$, còn Markov cho $100$.
3. Cận của Bernstein tiến tới vô cùng ở đó. Bổ đề chỉ dùng cận này tại các không điểm của $T_n$, và không điểm lớn nhất là $\cos \frac{\pi}{2n} < 1$.
:::

::: answer chk:jkbn-inverse
1. Hàm $f$ liên tục Hölder với số mũ $\frac12$, nên $\omega(f, \delta) \le C \sqrt\delta$. Hàm này không liên tục Hölder với một số mũ lớn hơn, vì khi đó $E_n^*(f)$ sẽ nhỏ hơn.
2. Ở đây $r + \alpha = 2 + \frac12$. Vậy $f$ có hai đạo hàm liên tục, và $f''$ liên tục Hölder với số mũ $\frac12$. Hàm $f$ không có đạo hàm cấp ba liên tục, vì nếu có thì $E_n^*(f)$ sẽ là $O(n^{-3})$.
3. Các số hạng $h \lVert P_k' \rVert$ với $k \le m$ đều có cỡ $h$. Có $m + 1$ số hạng như vậy, và $m$ xấp xỉ bằng $\log_2 \frac1h$. Vậy tổng không phải là $O(h)$.
:::

::: answer chk:jkbn-analytic
1. Điểm kỳ dị là $2$. Elip đi qua điểm này có $\frac12(\rho + \frac1\rho) = 2$, nên $\rho = 2 + \sqrt3 = 3.732$. Hàm này chỉnh hình trong $D_\rho$ với mọi $\rho \le 2 + \sqrt 3$.
2. Theo @thm:jkbn-analytic-converse, $f$ có một thác triển chỉnh hình lên $D_3$. Điểm $1.5$ nằm bên trong, vì $1.5 < \frac12 (3 + \frac13)$. Vậy $f$ xác định một giá trị ở đó, mặc dù hàm này chỉ được cho trên $[-1, 1]$.
3. Định lý nói về $g(\theta) = f(\cos \theta)$ chứ không nói về $f$. Ở đây $g$ trơn hơn $f$.
:::

::: answer chk:jkbn-saturation
1. Chỉ đối với các hàm hằng, vì $\frac{1}{n^2} = o(\frac1n)$.
2. Thương của hai lũy thừa của 3 là số lẻ, nên mọi $T_{3^k}$ với $k \ge m$ có cùng dấu tại các điểm $x_j$. Đối với các lũy thừa của 2, ta có $T_{2^k}(x_j) = 1$ tại mọi điểm với $k > m$, và các dấu không xen kẽ.
:::

::: answer chk:jkbn-absolute
1. Bậc $n$ xấp xỉ bằng $\frac{0.28}{0.001} = 280$.
2. Ta có $3 e^{-\sqrt n} \le 10^{-3}$ khi $\sqrt n \ge \ln 3000 = 8.01$, tức là khi $n \ge 65$. Các hàm hữu tỉ tốt nhất cần ít hơn.
3. Với $n$ lẻ ta có $E_n(|x|) = E_{n-1}(|x|)$. Đối với một hàm chẵn, có thể chọn đa thức tốt nhất bậc nhiều nhất là $n$ là đa thức chẵn, nên bậc của đa thức này là số chẵn.
:::

::: answer chk:jkbn-link
1. Đó là các giá trị tại $x \pm \frac{\pi}{2\sigma}$, ứng với $k = 0$ và $k = -1$. Các thừa số là $\pm \frac{4\sigma}{\pi^2}$.
2. Đó là $\sum_{k \in \mathbb{Z}} \frac{4\sigma}{\pi^2 (2k+1)^2} = \sigma = 2\pi R$.
:::

## Bài tập

::: solution exr:jkbn-cubic
1. Đặt $X = x(1 - x)$ và $u_k = \frac kn - x$. Các trung bình của $u_k$, $u_k^2$ và $u_k^3$ với các trọng số $b_{n,k}(x)$ là $0$, $\frac Xn$ và $\frac{\mu_3}{n^3} = \frac{X(1 - 2x)}{n^2}$, theo chứng minh của @thm:jkbn-voronovskaya. Từ $(x + u_k)^3 = x^3 + 3x^2 u_k + 3x u_k^2 + u_k^3$ ta được
$$ B_n f(x) = x^3 + \frac{3x^2 (1 - x)}{n} + \frac{x(1 - x)(1 - 2x)}{n^2} . $$
2. Ta có $n(B_n f(x) - f(x)) \to 3x^2 (1 - x)$, và $\frac{x(1 - x)}{2} \cdot 6x$ cũng bằng giới hạn này.
:::

::: solution exr:jkbn-second-moduli
Đối với $x^2$, sai phân bậc hai là $(x + h)^2 - 2x^2 + (x - h)^2 = 2h^2$. Vậy $\omega_2(f, \delta) = 2\delta^2$.

Đối với $\sqrt x$ và $h$ cố định, đặt $D(x) = 2\sqrt x - \sqrt{x + h} - \sqrt{x - h}$ với $h \le x \le 1 - h$. Đây là $\int_0^h \int_{-s}^{s} \frac14 (x + t)^{-3/2} \, dt \, ds$. Hàm này dương và giảm theo $x$. Vậy giá trị lớn nhất là $D(h) = (2 - \sqrt2) \sqrt h$, và $\omega_2(f, \delta) = (2 - \sqrt2) \sqrt\delta$.
:::

::: solution exr:jkbn-sine-bounds
1. Từ $\sin a = \sin(a - b) \cos b + \cos(a - b) \sin b$ ta được $|\sin a| \le |\sin(a - b)| + |\sin b|$. Bất đẳng thức này cũng đúng khi đổi chỗ $a$ và $b$. Vậy $\big| |\sin a| - |\sin b| \big| \le |\sin(a - b)| \le \sin \delta$ với $|a - b| \le \delta \le \frac\pi2$. Dấu bằng xảy ra khi $a = \delta$ và $b = 0$.
2. Đặt $q = \frac{\pi}{10} = 0.314159$. Jackson cho $2 \sin q = 0.618034$, còn Favard cho $q = 0.314159$, vì $\lVert f' \rVert = 1$. Với mọi $n$ ta có $q = \frac{\pi}{2(n+1)} \le \frac\pi2$, nên $2 \sin q \ge 2 \cdot \frac{2q}{\pi} > q$. Vậy ở đây Favard luôn tốt hơn. Giá trị đúng nhỏ hơn cận của Favard từ 4 đến 5 lần.
:::

::: solution exr:jkbn-general-interval
1. Đặt $x = \frac{a + b}{2} + \frac{b - a}{2} y$ và $P(y) = p(x)$. Khi đó $p'(x) = \frac{2}{b - a} P'(y)$. Cận của Markov là $|P'(y)| \le n^2 M$. Cận của Bernstein là $|P'(y)| \le \frac{nM}{\sqrt{1 - y^2}}$, và $1 - y^2 = \frac{4(x - a)(b - x)}{(b - a)^2}$.
2. Ta có $|p'(0)| \le \frac{2 \cdot 9 \cdot 2}{4} = 9$, và $|p'(2)| \le \frac{3 \cdot 2}{\sqrt{2 \cdot 2}} = 3$.
:::

::: solution exr:jkbn-convex
1. Từ $b_{n,k}' = n(b_{n-1,k-1} - b_{n-1,k})$ (với $b_{n-1,-1} = b_{n-1,n} = 0$) ta được
$$ (B_n f)'(x) = n \sum_{k=0}^{n-1} \Big( f \Big( \frac{k+1}{n} \Big) - f \Big( \frac kn \Big) \Big) b_{n-1,k}(x) , $$
và theo cách tương tự
$$ (B_n f)''(x) = n(n-1) \sum_{k=0}^{n-2} \Big( f \Big( \frac{k+2}{n} \Big) - 2 f \Big( \frac{k+1}{n} \Big) + f \Big( \frac kn \Big) \Big) b_{n-2,k}(x) . $$
Đối với $f$ lồi, mọi sai phân bậc hai đều ít nhất là 0. Vậy $(B_n f)'' \ge 0$ trên $[0, 1]$.
2. Đặt $g = B_n f - f$. Trên $[0, \frac12]$, $f$ là hàm bậc nhất với độ dốc $-1$, nên $g$ lồi ở đó. Hơn nữa $g(0) = 0$, và $g'(0) = n(f(\frac1n) - f(0)) + 1 = 0$. Vậy $g$ không giảm trên $[0, \frac12]$. Do tính đối xứng, $g(1 - x) = g(x)$. Vậy giá trị lớn nhất là $g(\frac12)$.

   Cũng do tính đối xứng, $g(\frac12) = 2 \cdot 2^{-n} \sum_{k < n/2} (\frac12 - \frac kn) \binom nk$. Vì $\binom nk = \binom{n-1}{k} + \binom{n-1}{k-1}$ và $\frac kn \binom nk = \binom{n-1}{k-1}$, mỗi số hạng là $\frac12 \big( \binom{n-1}{k} - \binom{n-1}{k-1} \big)$. Tổng bằng $\frac12 \binom{n-1}{n/2 - 1} = \frac14 \binom{n}{n/2}$. Vậy $g(\frac12) = 2^{-n-1} \binom{n}{n/2}$.
:::

::: solution exr:jkbn-second-zero
*Trên $[a, b]$.* Gọi $L$ là hàm bậc nhất với $L(a) = f(a)$ và $L(b) = f(b)$, và đặt $g = f - L$. Khi đó $g(a) = g(b) = 0$, và mọi sai phân bậc hai của $g$ đều bằng 0. Giả sử $m = \max g > 0$, và gọi $x$ là điểm nhỏ nhất với $g(x) = m$. Điểm này nằm bên trong $(a, b)$. Với $h > 0$ nhỏ ta có $g(x - h) + g(x + h) = 2m$, và cả hai giá trị đều không vượt quá $m$. Vậy $g(x - h) = m$, mâu thuẫn với cách chọn $x$. Theo cách tương tự, không thể có $\min g < 0$. Vậy $g = 0$.

*Trên đường tròn.* Theo phần thứ nhất, $f$ là hàm bậc nhất trên mỗi đoạn. Một hàm bậc nhất có chu kỳ là hằng số.
:::

::: solution exr:jkbn-x-log
Với $0 < x \le 1$, thương $\frac{f(x) - f(0)}{x} = \ln x$ không bị chặn. Vậy $f$ không phải là một hàm Lipschitz.

Với $h \ge \frac14$ ta có $\omega_2(f, h) \le 4 \lVert f \rVert \le 16 \lVert f \rVert h$. Cho $0 < h < \frac14$ và $|x| \le \pi$.

*Ở gần 0.* Cho $|x| \le 2h$ và $x = hu$. Khi đó $x$ và $x \pm h$ thuộc $[-1, 1]$. Với $\varphi(u) = u \ln |u|$ ta có $f(hu) = h \varphi(u) + u h \ln h$. Số hạng cuối là hàm bậc nhất theo $u$, nên sai phân bậc hai của số hạng này bằng 0. Do đó sai phân bậc hai của $f$ là $h(\varphi(u + 1) - 2 \varphi(u) + \varphi(u - 1))$ với $|u| \le 2$. Sai phân này không vượt quá $4h \max_{|v| \le 3} |\varphi(v)|$.

*Ở xa 0.* Cho $|x| > 2h$. Các điểm nằm giữa $x - h$ và $x + h$ cách 0 ít nhất là $\frac{|x|}{2}$, và thuộc $[-\pi - \frac14, \pi + \frac14]$. Trên đoạn này, $|f''(y)| \le \frac{C}{|y|}$ với một $C$ nào đó: ở gần 0 ta có $f''(y) = \frac1y$, và trên phần còn lại $f''$ bị chặn. Vậy sai phân bậc hai không vượt quá $h^2 \cdot \frac{2C}{|x|} \le Ch$.
:::

::: solution exr:jkbn-quarter
Đặt $g(\theta) = f(\cos \theta) = 2^{1/4} |\sin \frac\theta2|^{1/2}$. Vì $|\sqrt a - \sqrt b| \le \sqrt{|a - b|}$ với $a, b \ge 0$, ta có $|g(\theta) - g(\theta')| \le 2^{1/4} \big| \frac{\theta - \theta'}{2} \big|^{1/2}$. Vậy $g$ liên tục Hölder với số mũ $\frac12$, và $E_n(f) = E_n^*(g) = O(n^{-1/2})$ theo @thm:jkbn-inverse.

Giả sử $E_n(f) = O(n^{-\alpha})$ với $\frac12 < \alpha < 1$; xét trường hợp này là đủ. Khi đó $g$ liên tục Hölder với số mũ $\alpha$ theo cùng định lý. Nhưng $g(\theta) - g(0)$ có cỡ $\theta^{1/2}$ ở gần 0, một mâu thuẫn.

Trên $[-1, 1]$, số mũ Hölder của $f$ chỉ là $\frac14$, và phần 2 của @cor:jkbn-jackson-interval cho tốc độ $n^{-1/4}$.
:::

::: solution exr:jkbn-jackson-kernel
1. Theo @prop:fejr-fejer-formula, $\big( \frac{\sin(nt/2)}{\sin(t/2)} \big)^2 = n F_{n-1}(t)$, một đa thức lượng giác bậc $n - 1$. Vậy $J_n = c_n n^2 F_{n-1}^2$ có bậc $2n - 2$. Theo đẳng thức Parseval, trung bình của $F_{n-1}^2$ là
$$ \sum_{|l| < n} \Big( 1 - \frac{|l|}{n} \Big)^2 = 1 + \frac{2}{n^2} \sum_{j=1}^{n-1} j^2 = 1 + \frac{(n-1)(2n-1)}{3n} = \frac{2n^2 + 1}{3n} . $$
Vậy trung bình của $J_n$ là $c_n n^2 \cdot \frac{2n^2 + 1}{3n} = 1$.
2. Ví dụ đó chỉ ra rằng $\int_{-\pi}^{\pi} |t| F_{n-1}^2 \, dt \le 2\pi^2$. Chứng minh ở đó đúng với mỗi $n$ thay cho $M$. Vậy trung bình không vượt quá $c_n n^2 \cdot \pi = \frac{3\pi n}{2n^2 + 1} \le \frac{3\pi}{2n}$.
3. Theo phần 2 của @prop:jkbn-moduli-rules, $|f(x) - f(x - t)| \le (1 + n|t|) \, \omega(f, \frac1n)$. Ta nhân với $J_n(t) \ge 0$ rồi lấy trung bình.
4. Hàm $J_n$ chẵn, nên $J_n * \cos$ là $\cos$ nhân với trung bình của $J_n(t) \cos t$. Sai số là trung bình của $(1 - \cos t) J_n(t)$, và $1 - \cos t = 2 \sin^2 \frac t2$. Vậy
$$ (1 - \cos t) J_n(t) = 2 c_n \, \frac{\sin^4 (nt/2)}{\sin^2 (t/2)} \le 2 c_n \, n F_{n-1}(t) , $$
và trung bình không vượt quá $2 c_n n = \frac{6}{2n^2 + 1}$. Các trung bình Fejér có sai số $\frac{1}{n+1}$ đối với $\cos t$. Vậy nhân Jackson tốt hơn đối với các hàm trơn, và không bão hòa với bậc $\frac1n$.
:::

::: solution exr:jkbn-square-mean
Đặt $T(t) = \sum_{|k| \le n} c_k e^{ikt}$. Theo đẳng thức Parseval, $\lVert T' \rVert_2^2 = \sum k^2 |c_k|^2 \le n^2 \sum |c_k|^2 = n^2 \lVert T \rVert_2^2$. Dấu bằng xảy ra khi và chỉ khi $c_k = 0$ với mọi $|k| < n$, tức là đối với $T(t) = c_n e^{int} + c_{-n} e^{-int}$.
:::

::: solution exr:jkbn-net
1. Cho $x_0$ là một điểm với $|p(x_0)| = \lVert p \rVert$, và cho $s \in S$ với $|x_0 - s| \le \frac{1}{2n^2}$. Theo @thm:jkbn-markov
$$ |p(x_0) - p(s)| \le n^2 \lVert p \rVert \cdot \frac{1}{2n^2} = \tfrac12 \lVert p \rVert . $$
Vậy $|p(s)| \ge \frac12 \lVert p \rVert$.
2. Đặt $T(\theta) = p(\cos \theta)$, và cho $\theta_0$ thỏa mãn $|T(\theta_0)| = \lVert p \rVert$ với $0 \le \theta_0 \le \pi$. Có một $j$ với $|\theta_0 - \frac{j\pi}{N}| \le \frac{\pi}{2N} \le \frac{1}{2n}$. Theo @thm:jkbn-bernstein, $|T(\theta_0) - T(\frac{j\pi}{N})| \le n \lVert p \rVert \cdot \frac{1}{2n}$, và khẳng định suy ra như trên.

   Với $n = 100$, phần 1 cần các bước nhiều nhất là $\frac{1}{n^2} = 10^{-4}$, tức là khoảng 20000 điểm. Phần 2 cần $N = 315$, tức là 316 điểm. Các điểm $\cos \frac{j\pi}{N}$ dày đặc ở gần hai đầu, nơi đạo hàm có thể lớn.
:::

::: solution exr:jkbn-entire
1. Đặt $\rho = \frac{2n}{\sigma} \ge 2$. Trong $D_\rho$ ta có $|z| \le \frac12 (\rho + \frac1\rho)$, nên $|f| \le M$ với $M = A e^{\sigma\rho/2} e^{\sigma/(2\rho)}$. Ở đây $\frac{\sigma\rho}{2} = n$ và $\frac{\sigma}{2\rho} \le \frac\sigma4$. Vì $\rho - 1 \ge 1$, @thm:jkbn-analytic cho
$$ E_n(f) \le 2M \rho^{-n} \le 2A e^{\sigma/4} \, e^n \Big( \frac{\sigma}{2n} \Big)^n . $$
2. Nếu $f$ chỉnh hình trên $\mathbb{C}$, thì $f$ bị chặn trên mỗi $D_\rho$. Vậy $\limsup E_n(f)^{1/n} \le \frac1\rho$ với mỗi $\rho > 1$, và giới hạn bằng 0. Ngược lại, giả sử $E_n(f)^{1/n} \to 0$. Theo @thm:jkbn-analytic-converse, có một thác triển chỉnh hình lên $D_\rho$ với mỗi $\rho$. Các thác triển này trùng nhau trên $[-1, 1]$, nên theo định lý đồng nhất, chúng trùng nhau trên các tập chung. Các tập $D_\rho$ phủ cả mặt phẳng.
:::

::: solution exr:jkbn-equality
Ta có thể giả sử $T'(t_0) = n$, bằng cách lấy $-T$ thay cho $T$ nếu cần. Trong @eq:jkbn-riesz với $t = t_0$, các số $(-1)^{k+1} T(t_0 + t_k)$ nhiều nhất là 1, và tổng của chúng với các trọng số dương $w_k$ là $n = \sum w_k$. Vậy $T(t_0 + t_k) = (-1)^{k+1} = \sin n t_k$ với mọi $k$.

Đặt $D(t) = T(t_0 + t) - \sin nt$. Hàm này bằng 0 tại $t_1, \dots, t_{2n}$. Tại các điểm này, $T(t_0 + t)$ có giá trị $\pm 1$, do đó đạt cực đại hoặc cực tiểu, vì $\lVert T \rVert = 1$. Vậy đạo hàm của hàm này bằng 0 ở đó, và đạo hàm của $\sin nt$ ở đó cũng bằng 0, vì $n \cos n t_k = 0$. Vậy $D$ có $2n$ không điểm kép trong $[0, 2\pi)$, tức là $4n$ không điểm kể cả bội. Một hàm của $\mathcal{T}_n$ không đồng nhất bằng 0 có nhiều nhất $2n$ không điểm. Vậy $D = 0$.
:::

::: solution exr:jkbn-dini-lipschitz
1. Cho $T \in \mathcal{T}_n$ là một xấp xỉ tốt nhất của $f$. Khi đó $S_n T = T$, nên $S_n f - f = S_n(f - T) - (f - T)$. Hơn nữa $\lVert S_n g \rVert \le L_n \lVert g \rVert$ với mỗi hàm liên tục $g$.
2. Theo @eq:fejr-lebesgue-bounds, $L_n \le 1 + \ln(\pi(n + \frac12))$ với $n \ge 1$. Đặt $\delta = \frac{\pi}{2(n+1)}$. Theo @thm:jkbn-jackson, $\lVert S_n f - f \rVert \le 2(1 + L_n) \, \omega(f, \delta)$. Ở đây $1 + L_n \le 2 + \ln(\pi(n + 1)) = 2 + \ln \frac{\pi^2}{2} + \ln \frac1\delta$. Vậy vế phải tiến tới 0 nếu $\omega(f, \delta) \ln \frac1\delta \to 0$.
:::

::: solution exr:jkbn-absolute-convergence
1. Trong tổng có $2 \cdot 2^j$ số $k$. Cho $T$ là một xấp xỉ tốt nhất của $f$ trong $\mathcal{T}_{2^j}$. Với $|k| > 2^j$, hệ số của $f$ là hệ số của $f - T$. Theo bất đẳng thức Cauchy-Schwarz và theo đẳng thức Parseval, tổng không vượt quá
$$ (2^{j+1})^{1/2} \Big( \sum_{|k| > 2^j} |\hat f(k)|^2 \Big)^{1/2} \le 2^{(j+1)/2} \Big( \frac{1}{2\pi} \int_0^{2\pi} |f - T|^2 \Big)^{1/2} \le 2^{(j+1)/2} E_{2^j}^*(f) . $$
2. Với $j \ge 1$ và $2^{j-1} < n \le 2^j$ ta có $n^{-1/2} E_n^*(f) \ge 2^{-j/2} E_{2^j}^*(f)$. Có $2^{j-1}$ số $n$ như vậy. Vậy
$$ \sum_{2^{j-1} < n \le 2^j} n^{-1/2} E_n^*(f) \ge \tfrac12 \, 2^{j/2} E_{2^j}^*(f) , $$
và $\sum_j 2^{j/2} E_{2^j}^*(f) < \infty$. Cùng với phần 1, ta được $\sum_k |\hat f(k)| < \infty$.
3. Điều kiện là $\sum_j 2^{j/2} \omega(f, 2^{-j}) < \infty$. Với $2^j \le n < 2^{j+1}$ ta có $\frac{\pi}{2(n+1)} \le 2 \cdot 2^{-j}$. Vậy @thm:jkbn-jackson cho $E_n^*(f) \le 4 \, \omega(f, 2^{-j})$. Tổng của $2^j$ số hạng ứng với các $n$ này không vượt quá $2^j \cdot 2^{-j/2} \cdot 4 \, \omega(f, 2^{-j})$, và tổng theo $j$ là hữu hạn.
:::

::: solution exr:jkbn-bernstein-saturation
Giả sử $f$ không phải là hàm bậc nhất. Gọi $L$ là hàm bậc nhất với $L(0) = f(0)$ và $L(1) = f(1)$. Vì $B_n L = L$, hàm $g = f - L$ có cùng tính chất như $f$. Hàm này không đồng nhất bằng 0, và $g(0) = g(1) = 0$. Nếu cần, ta lấy $-g$, để $g$ dương ở một nơi nào đó.

*Parabol.* Với $\varepsilon > 0$ nhỏ, hàm $g(x) - \varepsilon x(1 - x)$ vẫn dương ở một nơi nào đó. Gọi $m > 0$ là giá trị lớn nhất của hàm này, đạt tại điểm $y$. Hàm này bằng 0 tại hai đầu, nên $0 < y < 1$. Với $q(x) = m + \varepsilon x(1 - x)$ ta có $g \le q$ trên $[0, 1]$ và $g(y) = q(y)$.

*Các đa thức Bernstein.* Các trọng số $b_{n,k}(y)$ không âm, nên $B_n g(y) \le B_n q(y)$. Theo @lem:fs-bernstein-moments, đa thức Bernstein của $x(1 - x)$ là $(1 - \frac1n) x(1 - x)$. Vậy $B_n q(y) = q(y) - \frac{\varepsilon}{n} y(1 - y)$, và
$$ n \big( B_n g(y) - g(y) \big) \le - \varepsilon \, y(1 - y) < 0 \qquad \text{với mọi } n \ge 1 . $$
Vậy $n(B_n g - g)$ không tiến tới 0 tại $y$, một mâu thuẫn.
:::

::: solution exr:jkbn-sine-compute
1. Gói chương trình Go của chương cho các giá trị sau. Với $n > 1$ lẻ, giá trị bằng giá trị ứng với $n - 1$, và $E_0^* = E_1^* = \frac12$.

   | $n$ | $E_n^*$ | $n$ | $E_n^*$ |
   | --- | --- | --- | --- |
   | $2$ | $0.1250000$ | $12$ | $0.0232473$ |
   | $4$ | $0.0676209$ | $14$ | $0.0199488$ |
   | $6$ | $0.0459291$ | $16$ | $0.0174681$ |
   | $8$ | $0.0346897$ | $18$ | $0.0155350$ |
   | $10$ | $0.0278451$ | $20$ | $0.0139866$ |

2. Đây là các số $E_n(|x|)$. Theo phần 1 của @cor:jkbn-jackson-interval, $E_n(|x|) = E_n^*(|\cos \theta|)$, và phép tịnh tiến $\frac\pi2$ biến $\mathcal{T}_n$ thành chính nó và biến $|\cos \theta|$ thành $|\sin \theta|$. Vì $|\sin t|$ có chu kỳ $\pi$, có thể lấy hàm của $\mathcal{T}_n$ chỉ với các tần số chẵn. Vậy các $n$ lẻ không cho thêm gì mới.
:::

::: solution exr:jkbn-lean
Mỗi số hạng của tổng là một tích của các số không âm.

```lean
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Positivity

theorem bernstein_nonneg {f : ℝ → ℝ} {n : ℕ} {x : ℝ}
    (hf : ∀ y ∈ Set.Icc (0 : ℝ) 1, 0 ≤ f y) (hx : x ∈ Set.Icc (0 : ℝ) 1) :
    0 ≤ ∑ k ∈ Finset.range (n + 1),
      f (k / n) * (n.choose k * x ^ k * (1 - x) ^ (n - k)) := by
  refine Finset.sum_nonneg fun k hk => ?_
  have hkn : k ≤ n := Nat.lt_succ_iff.1 (Finset.mem_range.1 hk)
  refine mul_nonneg (hf _ ⟨by positivity, ?_⟩) ?_
  · exact div_le_one_of_le₀ (by exact_mod_cast hkn) (by positivity)
  · have h0 : 0 ≤ x := hx.1
    have h1 : 0 ≤ 1 - x := sub_nonneg.2 hx.2
    positivity
```
:::
