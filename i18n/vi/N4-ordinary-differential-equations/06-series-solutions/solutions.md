---
title: Lời giải
source: content/N4-ordinary-differential-equations/06-series-solutions/solutions.md
source_hash: "d951c671"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:frob-ordinary
1. Sau khi chia cho $t(1 - t)$, các hệ số là $\frac{1 - 2t}{t(1 - t)}$ và $\frac{1}{t(1 - t)}$. Chúng giải tích trừ tại $0$ và $1$, đó là các điểm kỳ dị.
2. Ở đây $p = t$ và $q = 1$, nên tổng trong @eq:frob-recurrence chỉ có các số hạng $k a_k$ và $a_k$, và $a_{k+2} = -\frac{a_k}{k + 2}$. Vậy $a_2 = -\frac{a_0}{2}$, $a_3 = -\frac{a_1}{3}$ và $a_4 = \frac{a_0}{8}$. Với $a_0 = 1$ và $a_1 = 0$, đây là các hệ số $1, -\frac12, \frac18$ của $e^{-t^2/2} = 1 - \frac{t^2}{2} + \frac{t^4}{8} - \cdots$, một nghiệm.
3. Hệ số $\frac{1}{4 - t^2} = \frac14 \sum_m (t^2/4)^m$ có bán kính $2$, nên các nghiệm hội tụ ít nhất khi $|t| < 2$.
:::

::: answer chk:frob-legendre
1. Với $n = 3$, $a_3 = \frac{(1 - 3)(1 + 4)}{3 \cdot 2} a_1 = -\frac53$, và $a_5 = 0$. Vậy $y = t - \frac53 t^3$ với $y(1) = -\frac23$, và $P_3 = -\frac32 y = \frac12 (5t^3 - 3t)$.
2. $\int_{-1}^1 t \cdot \frac12 (5t^3 - 3t) \, dt = \frac12 \big( 5 \cdot \frac25 - 3 \cdot \frac23 \big) = 0$.
3. $P_2 = \frac32 t^2 - \frac12$ cho $t^2 = \frac13 P_0 + \frac23 P_2$.
:::

::: answer chk:frob-hermite-airy
1. Với $\mu = 4$, $a_2 = \frac{2(0 - 4)}{2} a_0 = -4 a_0$ và $a_4 = \frac{2(2 - 4)}{12} a_2 = \frac43 a_0$, và $a_6 = 0$. Đa thức là $a_0 (1 - 4t^2 + \frac43 t^4)$. Hệ số dẫn đầu $16$ đòi hỏi $a_0 = 12$, điều này cho $H_4 = 16 t^4 - 48 t^2 + 12$.
2. $u' = -t u$ và $u'' = (t^2 - 1) u$, nên $-u'' + t^2 u = u$. Năng lượng bằng $1$, trường hợp $n = 0$, $\mu = 0$.
3. Không điểm đầu tiên của $\cos(\zeta - \frac{\pi}{4})$ nằm tại $\zeta = \frac{3\pi}{4}$, tức là $\frac23 t^{3/2} = \frac{3\pi}{4}$ và $t = (\frac{9\pi}{8})^{2/3} = 2.3203$. Giá trị này thấp hơn $2.33811$ khoảng $0.8$ phần trăm.
:::

::: answer chk:frob-regular-singular
1. Với $t^3 y'' + y = 0$, điểm kỳ dị duy nhất là $0$, và $t^2 q(t) = \frac1t$ không giải tích tại đó, nên $0$ là không chính quy. Với phương trình thứ hai, $p = \frac{1}{t(1 - t)}$ và $q = -\frac{1}{t^2 (1 - t)}$, với các điểm kỳ dị $0$ và $1$. Cả hai đều chính quy: $t p = \frac{1}{1 - t}$ và $t^2 q = -\frac{1}{1 - t}$ giải tích tại $0$, và $(t - 1) p = -\frac1t$ và $(t - 1)^2 q = \frac{t - 1}{t^2}$ giải tích tại $1$.
2. Ở đây $p_0 = 3$ và $q_0 = 1$, nên $F(r) = r(r - 1) + 3r + 1 = (r + 1)^2$. Số mũ $-1$ là một nghiệm kép.
3. Tại một điểm thường, @eq:frob-second-order nhân với $t^2$ là $t^2 y'' + t \, (t p(t)) \, y' + t^2 q(t) \, y = 0$. Các hệ số $t p(t)$ và $t^2 q(t)$ triệt tiêu tại $0$, nên $p_0 = q_0 = 0$ và $F(r) = r(r - 1)$, với các nghiệm $0$ và $1$.
:::

::: answer chk:frob-method
1. Sau khi chia cho $2$, phương trình có $p = \frac12$ và $q = -\frac12 - \frac{t}{2}$. Vậy $F(r) = r^2 - \frac r2 - \frac12 = (r - 1)(r + \frac12)$, và @eq:frob-frobenius-recurrence là $a_k = \frac{a_{k-1}}{2F(r + k)}$ với $2F(r) = (r - 1)(2r + 1)$. Với $r = 1$, $2F(1 + k) = k(2k + 3)$, và $y_1 = t \big( 1 + \frac{t}{5} + \frac{t^2}{70} + \cdots \big)$. Với $r = -\frac12$, $2F(k - \frac12) = k(2k - 3)$, và $y_2 = t^{-1/2} \big( 1 - t - \frac{t^2}{2} - \cdots \big)$. Hiệu $\frac32$ của hai nghiệm không phải số nguyên, nên không có logarit.
2. $F(r) = r^2 - 1$, với các nghiệm $1$ và $-1$. Vậy $N = 2$, trường hợp thứ hai.
3. Chứng minh cần $|F(r_2 + k)| \ge \delta k^2$ với $\delta > 0$ với mọi $k \ge 1$. Với $d = r_1 - r_2 = N$, thừa số $F(r_2 + k) = k(k - N)$ bằng $0$ tại $k = N$, nên không có $\delta$ như vậy, và nói chung hệ thức truy hồi không giải được để tìm $a_N$.
:::

::: answer chk:frob-bessel
1. $J_2(x) = \frac{x^2}{8} - \frac{x^4}{96} + \frac{x^6}{3072} - \cdots$. Khi đó $J_0 + J_2 = 1 - \frac{x^2}{4} + \frac{x^2}{8} + O(x^4) = 1 - \frac{x^2}{8} + O(x^4)$, và $\frac2x J_1 = 1 - \frac{x^2}{8} + O(x^4)$.
2. Hệ thức đầu của @eq:frob-bessel-derivative với $\nu = 1$ là $(x J_1)' = x J_0$.
3. $J_{1/2}$ triệt tiêu khi $\sin x = 0$, tại $x = k\pi$, và $J_{-1/2}$ khi $\cos x = 0$, tại $x = (k - \frac12)\pi$, với $k \ge 1$. Theo thứ tự $\frac{\pi}{2} < \pi < \frac{3\pi}{2} < 2\pi < \cdots$, chúng xen kẽ nhau.
:::

::: answer chk:frob-bessel-zeros
1. Với $\nu = 1$, hệ số của @eq:frob-bessel-normal là $1 - \frac{3}{4x^2} < 1$, nên theo lập luận của @sec:frob-bessel-zeros, hai không điểm liên tiếp cách nhau ít nhất $\pi$. Bảng cho các khoảng cách $3.18388$, $3.15788$ và $3.15022$, đều lớn hơn $\pi = 3.14159$.
2. $J_0(100) \approx \sqrt{\frac{2}{100\pi}} \cos(100 - \frac{\pi}{4}) = 0.0201$; giá trị đúng là $0.0200$. Xấp xỉ cho $j_{1,10} \approx 10.25 \pi = 32.201$; giá trị đúng là $32.190$.
3. Tần số tỉ lệ với $j_{n,k}$. Dạng dao động $(1, 1)$ có $100 \cdot \frac{3.83171}{2.40483} = 159.3$ Hz, và dạng dao động $(0, 2)$ có $100 \cdot \frac{5.52008}{2.40483} = 229.5$ Hz.
:::

## Bài tập

::: solution exr:frob-airy-recurrence
1. Hệ thức truy hồi là $a_{k+3} = \frac{a_k}{(k + 2)(k + 3)}$ với $a_2 = 0$. Vậy các hệ số có chỉ số đồng dư $2$ modulo $3$ bằng $0$. Với $y_1$, $a_1 = 0$, và từ $a_0 = 1$ mỗi bước nhân với $\frac{1}{(3m - 1)(3m)}$ với $k = 3m - 3$. Với $y_2$, $a_0 = 0$, và từ $a_1 = 1$ mỗi bước nhân với $\frac{1}{(3m)(3m + 1)}$ với $k = 3m - 2$.
2. Tỉ số của hai số hạng khác không liên tiếp là $\frac{|t|^3}{(3m - 1)(3m)}$ hoặc $\frac{|t|^3}{(3m)(3m + 1)}$, dần tới $0$ với mỗi $t$.
3. Các tổng riêng là $y_1 \approx 1 + \frac16 + \frac{1}{180} = 1.172222$ và $y_2 \approx 1 + \frac{1}{12} = 1.083333$. Với $c_1 = 0.355028$ và $c_2 = 0.258819$, tổng là $0.135784$, lớn hơn $\mathrm{Ai}(1)$ một lượng $4.9 \cdot 10^{-4}$. Các số hạng bị bỏ đầu tiên là $c_1/12960$ và $c_2/504$.
:::

::: solution exr:frob-rodrigues-small
1. $\frac{1}{8} \frac{d^2}{dt^2} (t^4 - 2t^2 + 1) = \frac18 (12 t^2 - 4) = \frac12 (3t^2 - 1)$. Và $\frac{1}{48} \frac{d^3}{dt^3} (t^6 - 3t^4 + 3t^2 - 1) = \frac{1}{48} (120 t^3 - 72 t) = \frac12 (5t^3 - 3t)$.
2. Hàm $(t^2 - 1)^n$ là hàm chẵn, và đạo hàm cấp $n$ của nó có tính chẵn lẻ của $n$: nếu $g(-t) = g(t)$ thì $g^{(n)}(-t) = (-1)^n g^{(n)}(t)$. Số hạng dẫn đầu $t^{2n}$ của $(t^2 - 1)^n$ có đạo hàm cấp $n$ là $\frac{(2n)!}{n!} t^n$, nên hệ số dẫn đầu của $P_n$ là $\frac{(2n)!}{2^n n! \, n!}$.
:::

::: solution exr:frob-indicial-three
1. Các điểm kỳ dị là $0$ và $1$. Tại $0$, $t p = \frac{c - (a + b + 1) t}{1 - t}$ và $t^2 q = -\frac{ab \, t}{1 - t}$ giải tích, với $p_0 = c$ và $q_0 = 0$. Vậy $F(r) = r(r - 1 + c)$, và các số mũ là $0$ và $1 - c$. Tại $1$, $(t - 1) p = \frac{(a + b + 1) t - c}{t}$ và $(t - 1)^2 q = \frac{ab (t - 1)}{t}$ giải tích, với $p_0 = a + b + 1 - c$ và $q_0 = 0$. Vậy $F(r) = r(r + a + b - c)$, và các số mũ là $0$ và $c - a - b$.
2. Điểm kỳ dị duy nhất là $0$. Nhân với $t$, phương trình là $t^2 y'' + t (1 - t) y' + \lambda t \, y = 0$, với $p_0 = 1$ và $q_0 = 0$. Vậy $F(r) = r^2$, và $0$ là một số mũ kép.
:::

::: solution exr:frob-radius
1. Tại $0$: $\frac{t}{4 - t^2} = \frac{t}{4} \sum_m (t^2/4)^m$ có bán kính $2$. Tại $1$, với $s = t - 1$, $4 - t^2 = (1 - s)(3 + s)$, và bằng phân tích thành phân thức đơn giản, $\frac{1}{4 - t^2} = \frac14 \big( \frac{1}{1 - s} + \frac{1}{3 + s} \big)$. Chuỗi của hai số hạng có bán kính $1$ và $3$, nên chặn là $1$.
2. $\frac{1}{1 + t^3} = \sum_m (-1)^m t^{3m}$ có bán kính $1$.
3. $e^{-t}$ có bán kính $\infty$, nên các chuỗi hội tụ với mọi $t$.
:::

::: solution exr:frob-bessel-half
1. Với $\nu = -\frac12$, $\Gamma(m + \frac12) = \frac{(2m)!}{4^m m!} \sqrt{\pi}$, theo cùng tích như trong chứng minh. Vậy $m! \, \Gamma(m + \frac12) = \frac{(2m)!}{4^m} \sqrt{\pi}$, và số hạng thứ $m$ của @eq:frob-bessel-series là
$$ \frac{(-1)^m \, 4^m}{(2m)! \sqrt{\pi}} \cdot \frac{x^{2m - 1/2}}{2^{2m - 1/2}} = \sqrt{\frac{2}{\pi x}} \cdot \frac{(-1)^m x^{2m}}{(2m)!} . $$
Tổng là $\sqrt{2/(\pi x)} \cos x$.
2. Với $\nu = \frac12$, hệ thức đầu của @eq:frob-bessel-three-term là $J_{-1/2} + J_{3/2} = \frac1x J_{1/2}$, nên $J_{3/2} = \frac1x J_{1/2} - J_{-1/2} = \sqrt{\frac{2}{\pi x}} \big( \frac{\sin x}{x} - \cos x \big)$.
3. Với $x > 0$, $J_{3/2}(x) = 0$ nghĩa là $\sin x = x \cos x$. Tại một không điểm, $\cos x \ne 0$, vì nếu không thì cả $\sin x = 0$. Vậy điều kiện là $\tan x = x$.
:::

::: solution exr:frob-bessel-recurrence
1. $J_0' = -J_1$, và theo @eq:frob-bessel-three-term với $\nu = 1$, $J_1' = J_0 - \frac1x J_1$. Vậy $J_0'' = -J_0 + \frac1x J_1$. Hơn nữa $J_2 = \frac2x J_1 - J_0$ và $J_3 = \frac4x J_2 - J_1 = \big( \frac{8}{x^2} - 1 \big) J_1 - \frac4x J_0$.
2. Theo @eq:frob-bessel-derivative, $x J_0 = (x J_1)'$ và $x^2 J_1 = (x^2 J_2)'$. Tích phân từng phần cho $\int x^2 \cdot x J_0 \, dx = x^3 J_1 - \int 2x \cdot x J_1 \, dx = x^3 J_1 - 2x^2 J_2 + C$.
:::

::: solution exr:frob-hermite-recurrence
Đặt $E = e^{-t^2}$, khi đó $E^{(n)} = (-1)^n e^{-t^2} H_n$.

1. Lấy đạo hàm: $E^{(n+1)} = (-1)^n e^{-t^2} (H_n' - 2t H_n)$, nên $H_{n+1} = (-1)^{n+1} e^{t^2} E^{(n+1)} = 2t H_n - H_n'$. Vì $H_0 = 1$, quy nạp cho thấy $H_n$ là một đa thức bậc $n$ với hệ số dẫn đầu $2^n$: số hạng $2t H_n$ tăng bậc lên một và nhân đôi hệ số dẫn đầu, còn $H_n'$ có bậc thấp hơn.
2. Theo quy tắc Leibniz, $E^{(n+1)} = \frac{d^n}{dt^n} (-2t E) = -2t E^{(n)} - 2n E^{(n-1)}$. Nhân với $(-1)^{n+1} e^{t^2}$, đây là $H_{n+1} = 2t H_n - 2n H_{n-1}$. So sánh với phần 1 cho $H_n' = 2n H_{n-1}$.
3. Lấy đạo hàm phần 1: $H_{n+1}' = 2 H_n + 2t H_n' - H_n''$. Theo phần 2, $H_{n+1}' = 2(n + 1) H_n$. Vậy $H_n'' - 2t H_n' + 2n H_n = 0$. Nghiệm đa thức của @eq:frob-hermite với $\mu = n$ là duy nhất sai khác một thừa số, và các hệ số dẫn đầu bằng nhau.
:::

::: solution exr:frob-irregular
1. $\ln y_1 = -\ln t - \frac1t$, nên $y_1' = y_1 \frac{1 - t}{t^2}$ và $y_1'' = y_1 \frac{1 - 4t + 2t^2}{t^4}$. Khi đó
$$ t^2 y_1'' + (3t - 1) y_1' + y_1 = \frac{y_1}{t^2} \big( (1 - 4t + 2t^2) + (3t - 1)(1 - t) + t^2 \big) = 0 . $$
Với $s = 1/t$, $y_1/t^r = s^{r+1} e^{-s} \to 0$ khi $s \to \infty$, với mọi $r$.
2. Ở dạng $y'' + p y' + q y = 0$, $p = \frac{3}{t} - \frac{1}{t^2}$. Vậy $w(t) = \exp\big( -\int_1^t p \big) = e \, t^{-3} e^{-1/t}$ và $w / y_1^2 = e \cdot \frac{e^{1/t}}{t}$. Bỏ thừa số hằng,
$$ y_2(t) = \frac{e^{-1/t}}{t} \int_1^t \frac{e^{1/s}}{s} \, ds . $$
3. Với $0 < t < 1$, đặt $X = 1/t$ và $u = 1/s$. Khi đó $\int_1^t \frac{e^{1/s}}{s} \, ds = -\int_1^X \frac{e^u}{u} \, du$ và $\frac{e^{-1/t}}{t} = X e^{-X}$, nên
$$ y_2 = -\frac{\int_1^X e^u u^{-1} \, du}{e^X / X} . $$
Khi $X \to \infty$, cả tử số và mẫu số đều dần tới $\infty$. Thương các đạo hàm của chúng là $\frac{e^X / X}{e^X (X - 1) / X^2} = \frac{X}{X - 1} \to 1$, nên theo quy tắc l'Hôpital $y_2(t) \to -1$ khi $t \to 0^+$. Chuỗi phân kỳ $-\sum_k k! \, t^k$ của @sec:frob-regular-singular mô tả nghiệm này gần $0$ như một khai triển tiệm cận, điều mà N23 giải thích.
:::

::: solution exr:frob-legendre-second
Với $\lambda = 2$, hệ thức truy hồi là $a_{k+2} = \frac{k(k + 1) - 2}{(k + 2)(k + 1)} a_k = \frac{k - 1}{k + 1} a_k$. Từ $a_0 = 1$ ta được $a_2 = -1$, $a_4 = -\frac13$, $a_6 = -\frac15$, và tổng quát $a_{2m} = -\frac{1}{2m - 1}$ với $m \ge 1$, bằng quy nạp. Vậy với $|t| < 1$
$$ y = 1 - t \Big( t + \frac{t^3}{3} + \frac{t^5}{5} + \cdots \Big) = 1 - \frac{t}{2} \ln \frac{1 + t}{1 - t} , $$
với chuỗi của @ex:frob-legendre-zero. Đây là $-Q_1$. Nó dần tới $-\infty$ ở cả hai đầu, trong khi $P_1 = t$ bị chặn.
:::

::: solution exr:frob-analytic-direct
1. Với $A$ hằng, $A_0 = A$ và $A_m = 0$ với $m \ge 1$, nên @eq:frob-system-recurrence là $(k + 1) \mathbf{x}_{k+1} = A \mathbf{x}_k$. Bằng quy nạp $\mathbf{x}_k = A^k \mathbf{x}_0 / k!$, và chuỗi là $e^{tA} \mathbf{x}_0$.
2. Điều kiện $\lVert A_m \rVert \le M r^{-m}$ đúng với $M = \lVert A \rVert$ khi $m = 0$, và khi $m \ge 1$ vì $A_m = 0$, với mọi $r$. Chứng minh cho $\lVert e^{tA} \mathbf{x}_0 \rVert \le \lVert \mathbf{x}_0 \rVert (1 - |t|/r)^{-\lVert A \rVert r}$ khi $|t| < r$. Khi $r \to \infty$, $-r \ln(1 - |t|/r) \to |t|$, nên chặn dần tới $\lVert \mathbf{x}_0 \rVert e^{\lVert A \rVert |t|}$.
:::

::: solution exr:frob-j0-compute
1. Tới $16$ chữ số, $J_0(1) = 0.7651976865579666$, $J_0(5) = -0.1775967713143383$, $J_0(10) = -0.2459357644513483$ và $J_0(20) = 0.1670246643405832$. `BesselJ` khớp với các giá trị này tới $10^{-16}$ tại cả bốn điểm. Chuỗi trong dấu phẩy động khớp tới $2 \cdot 10^{-16}$ tại $x = 1$ và $x = 5$, nhưng sai số của nó là $2.6 \cdot 10^{-14}$ tại $x = 10$ và $2.6 \cdot 10^{-10}$ tại $x = 20$, tức là mất khoảng bảy chữ số. Số hạng lớn nhất tại $x = 20$ là $7.6 \cdot 10^6$, và sai số làm tròn của nó vào khoảng $10^{-9}$.
2. Phương pháp chia đôi trên $[2, 3]$, $[5, 6]$ và $[8, 9]$ cho $j_{0,1} = 2.404825558$, $j_{0,2} = 5.520078110$ và $j_{0,3} = 8.653727913$, khớp với bảng. Xấp xỉ $(k - \frac14)\pi$ cho $2.356$, $5.498$ và $8.639$, với các sai số $0.049$, $0.022$ và $0.014$.
:::

::: solution exr:frob-lean
Bổ đề `hasDerivAt_pow` cùng với `HasDerivAt.const_mul`, `HasDerivAt.sub_const` và `HasDerivAt.div_const` cho đạo hàm cấp một $3s$ tại mọi điểm, và `HasDerivAt.deriv` biến nó thành một phát biểu về `deriv`. Đạo hàm cấp hai $3$ suy ra bằng `simp`, và `ring` kiểm tra đồng nhất thức $(1 - t^2) \cdot 3 - 2t \cdot 3t + 3(3t^2 - 1) = 0$. Tệp đã được kiểm tra với Mathlib.

```lean
open Real

theorem frob_legendre_p2 (t : ℝ) :
    (1 - t ^ 2) * deriv (deriv fun s : ℝ => (3 * s ^ 2 - 1) / 2) t
      - 2 * t * deriv (fun s : ℝ => (3 * s ^ 2 - 1) / 2) t
      + 6 * ((3 * t ^ 2 - 1) / 2) = 0 := by
  have h1 : deriv (fun s : ℝ => (3 * s ^ 2 - 1) / 2) = fun s => 3 * s := by
    funext s
    have h : HasDerivAt (fun s : ℝ => (3 * s ^ 2 - 1) / 2) (3 * s) s := by
      have h0 := (((hasDerivAt_pow 2 s).const_mul 3).sub_const 1).div_const 2
      convert h0 using 1
      ring
    exact h.deriv
  have h2 : deriv (fun s : ℝ => 3 * s) t = 3 := by
    simp
  rw [h1, h2]
  ring
```
:::

::: solution exr:frob-legendre-norm
1. $u = (t - 1)^n (t + 1)^n$ có một không điểm cấp $n$ tại $1$ và tại $-1$. Theo quy tắc Leibniz, mỗi số hạng của $u^{(k)}$ với $k < n$ chứa một thừa số $(t - 1)^{n - i}$ với $i \le k < n$, nên $u^{(k)}(1) = 0$, và tương tự $u^{(k)}(-1) = 0$.
2. Tích phân từng phần, chuyển một đạo hàm từ thừa số thứ nhất sang thừa số thứ hai:
$$ \int_{-1}^1 u^{(n)} u^{(n)} \, dt = \Big[ u^{(n-1)} u^{(n)} \Big]_{-1}^1 - \int_{-1}^1 u^{(n-1)} u^{(n+1)} \, dt . $$
Số hạng biên bằng $0$ theo phần 1. Sau $n$ bước, tích phân là $(-1)^n \int_{-1}^1 u \, u^{(2n)} \, dt$. Đa thức $u$ có bậc $2n$ và hệ số dẫn đầu $1$, nên $u^{(2n)} = (2n)!$. Vì $(-1)^n u = (1 - t^2)^n$, kết quả là $(2n)! \, I_n$.
3. $I_n = \int (1 - t^2)(1 - t^2)^{n-1} \, dt = I_{n-1} - \int t \cdot t (1 - t^2)^{n-1} \, dt$. Trong tích phân cuối, $t (1 - t^2)^{n-1}$ là đạo hàm của $-\frac{(1 - t^2)^n}{2n}$, và tích phân từng phần cho $\frac{1}{2n} I_n$. Vậy $I_n (1 + \frac{1}{2n}) = I_{n-1}$, tức là $I_n = \frac{2n}{2n + 1} I_{n-1}$. Từ $I_0 = 2$,
$$ I_n = 2 \cdot \frac{2n \cdot (2n - 2) \cdots 2}{(2n + 1)(2n - 1) \cdots 3} = \frac{2 \, (2^n n!)^2}{(2n + 1)!} . $$
Theo công thức Rodrigues $P_n = u^{(n)} / (2^n n!)$, nên $\int_{-1}^1 P_n^2 \, dt = \frac{(2n)! \, I_n}{(2^n n!)^2} = \frac{2 \, (2n)!}{(2n + 1)!} = \frac{2}{2n + 1}$. Với $n = 0$ công thức đúng một cách trực tiếp.
:::

::: solution exr:frob-generating
1. Đặt $G = \exp\big( \frac{x}{2} (z - \frac1z) \big)$. Khi đó $\partial G / \partial z = \frac{x}{2} (1 + z^{-2}) G$. Một chuỗi Laurent hội tụ với mọi $z \ne 0$ có thể được lấy đạo hàm từng số hạng, nên
$$ \sum_n n J_n z^{n-1} = \frac{x}{2} \sum_n J_n (z^n + z^{n-2}) . $$
Các hệ số của $z^{n-1}$ cho $n J_n = \frac{x}{2} (J_{n-1} + J_{n+1})$.
2. Với $z = e^{i\theta}$, $z - 1/z = 2i \sin\theta$, nên $e^{ix \sin\theta} = \sum_n J_n(x) e^{in\theta}$. Mỗi số hạng của @eq:frob-bessel-series có giá trị tuyệt đối không quá $\frac{(x/2)^n}{n!} \frac{(x/2)^{2m}}{m!}$, điều này cho chặn. Vậy $\sum_n |J_n(x)|$ hội tụ, và chuỗi hội tụ đều theo $\theta$. Nhân với $e^{-in\theta}$ và lấy tích phân từng số hạng trên $[-\pi, \pi]$. Chỉ có số hạng thứ $n$ còn lại:
$$ J_n(x) = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i(x \sin\theta - n\theta)} \, d\theta = \frac{1}{\pi} \int_0^{\pi} \cos(n\theta - x \sin\theta) \, d\theta , $$
vì phần ảo là hàm lẻ theo $\theta$ và phần thực là hàm chẵn.
3. Hàm dưới dấu tích phân có giá trị tuyệt đối không quá $1$, nên $|J_n(x)| \le 1$ với $n \ge 0$, và $J_{-n} = \pm J_n$ phủ các $n$ âm.
:::

::: solution exr:frob-bessel-y0
1. Đặt $L y = x^2 y'' + x y' + x^2 y$. Với $(J_0 \ln x)'' = J_0'' \ln x + \frac{2}{x} J_0' - \frac{1}{x^2} J_0$, ta được $L(J_0 \ln x) = \ln x \, L J_0 + 2x J_0' = 2x J_0'$. Ngoài ra $L x^k = k^2 x^k + x^{k+2}$. Vậy $L y_2 = 0$ nghĩa là
$$ \sum_{k \ge 1} (k^2 b_k + b_{k-2}) x^k = -2x J_0'(x) = \sum_{m \ge 1} \frac{(-1)^{m+1} \, 4m}{4^m (m!)^2} x^{2m} , $$
với $b_0 = b_{-1} = 0$. Vế phải chỉ có các lũy thừa chẵn. Với $k = 1$ ta được $b_1 = 0$, và khi đó mọi $b_k$ lẻ đều triệt tiêu. Với $k = 2$, $4 b_2 = 1$; với $k = 4$, $16 b_4 + \frac14 = -\frac18$, nên $b_4 = -\frac{3}{128}$. Với công thức tổng quát, quy nạp theo $m$: với $b_{2m-2}$ như đã khẳng định,
$$ (2m)^2 b_{2m} = \frac{(-1)^{m+1} 4m}{4^m (m!)^2} - b_{2m-2} = \frac{(-1)^{m+1}}{4^m (m!)^2} \big( 4m + 4m^2 H_{m-1} \big) = \frac{(-1)^{m+1} \, 4m^2 H_m}{4^m (m!)^2} , $$
vì $4m + 4m^2 H_{m-1} = 4m^2 (H_{m-1} + \frac1m)$.
2. Theo phần 1, $\sum_{m \ge 1} \frac{(-1)^{m+1} H_m}{(m!)^2} (\frac{x}{2})^{2m} = y_2 - J_0 \ln x$. Vậy biểu thức trong ngoặc của @eq:frob-y0 là $(\ln x - \ln 2 + \gamma) J_0 + y_2 - J_0 \ln x = y_2 + (\gamma - \ln 2) J_0$.
:::

::: solution exr:frob-hermite-orthogonal
1. $(e^{-t^2} y')' = e^{-t^2} (y'' - 2t y')$, nên phương trình là $(e^{-t^2} H_n')' + 2n e^{-t^2} H_n = 0$. Như trong chứng minh của @thm:frob-legendre-orthogonal,
$$ \big( e^{-t^2} (H_n' H_m - H_m' H_n) \big)' = 2(m - n) e^{-t^2} H_m H_n . $$
Lấy tích phân trên $[-T, T]$ và cho $T \to \infty$. Vế trái cho $e^{-T^2}$ nhân với một đa thức theo $T$, biểu thức này dần tới $0$. Vậy $\int H_m H_n e^{-t^2} \, dt = 0$ với $m \ne n$.
2. $\int H_n^2 e^{-t^2} \, dt = (-1)^n \int H_n \, \frac{d^n}{dt^n} e^{-t^2} \, dt$. Tích phân từng phần $n$ lần. Các số hạng biên là các đa thức nhân với $e^{-t^2}$ và triệt tiêu tại $\pm\infty$, và mỗi bước đổi dấu. Kết quả là $\int H_n^{(n)} e^{-t^2} \, dt = 2^n n! \int e^{-t^2} \, dt = 2^n n! \sqrt{\pi}$, vì $H_n^{(n)} = 2^n n!$ theo hệ số dẫn đầu.
:::

::: solution exr:frob-frobenius-paper
1. Với phương trình Bessel cấp $0$, $F(r) = r^2$, và hệ thức truy hồi là $(r + k)^2 a_k = -a_{k-2}$ với $a_{-1} = 0$. Vậy $a_k = 0$ với $k$ lẻ và $a_{2m}(r) = (-1)^m \prod_{j=1}^m (r + 2j)^{-2}$. Đạo hàm loga của nó là $-\sum_{j=1}^m \frac{2}{r + 2j}$, bằng $-H_m$ tại $r = 0$. Với $a_{2m}(0) = \frac{(-1)^m}{4^m (m!)^2}$,
$$ a_{2m}'(0) = \frac{(-1)^{m+1} H_m}{4^m (m!)^2} = b_{2m} . $$
Vậy $\partial Y / \partial r$ tại $r = 0$ là nghiệm $y_2$ của @exr:frob-bessel-y0.
2. Ở đây $F(r) = r(r - 1)$ và $F(r + k) a_k = a_{k-1}$, nên $a_k(r) = \prod_{j=1}^k \frac{1}{(r + j)(r + j - 1)}$. Như trong @sec:frob-method, $t^2 Y_{tt} - t Y = F(r) t^r$, và nhân với $r$ cho $t^2 Z_{tt} - t Z = r^2 (r - 1) t^r$. Thừa số $r$ khử cực điểm của $a_k$ tại $r = 0$:
$$ Z(t, r) = r t^r + \sum_{k \ge 1} c_k(r) t^{r+k} , \qquad c_k(r) = \frac{1}{(r + 1)} \prod_{j=2}^k \frac{1}{(r + j)(r + j - 1)} . $$
Tại $r = 0$, $c_k(0) = \frac{1}{k! \, (k - 1)!}$, và $Z(t, 0) = \sum_{k \ge 1} \frac{t^k}{k! (k - 1)!} = y_1(t)$. Đạo hàm của $r^2 (r - 1) t^r$ theo $r$ triệt tiêu tại $r = 0$, nên $\partial Z / \partial r$ tại $r = 0$ là một nghiệm:
$$ \frac{\partial Z}{\partial r}(t, 0) = 1 + y_1(t) \ln t + \sum_{k \ge 1} c_k'(0) t^k . $$
Từ $c_1 = \frac{1}{r + 1}$ và $c_2 = \frac{1}{(r + 1)^2 (r + 2)}$ ta được $c_1'(0) = -1$ và $c_2'(0) = \frac12 \big( -2 - \frac12 \big) = -\frac54$. Nghiệm có dạng của @prop:frob-log-case với $b_0 = 1$ và $c = 1$, như trong @ex:frob-log-needed.
:::

::: solution exr:frob-watson-paper
1. $\frac{dM}{dE} = 1 - e \cos E \ge 1 - e > 0$, nên $M$ là một hàm tăng của $E$ ánh xạ $\mathbb{R}$ lên $\mathbb{R}$, và nó có một hàm ngược tăng $E(M)$. Các đồng nhất thức đúng với $M(E)$: $M(E + 2\pi) = M(E) + 2\pi$, $M(-E) = -M(E)$, $M(0) = 0$ và $M(\pi) = \pi$. Vậy chúng đúng với hàm ngược.
2. Các hệ số là $A_n = \frac{2}{\pi} \int_0^{\pi} (E - M) \sin(nM) \, dM$. Tích phân từng phần với $-\frac{\cos(nM)}{n}$ là nguyên hàm của $\sin(nM)$. Số hạng biên triệt tiêu, vì $E - M = 0$ tại $M = 0$ và tại $M = \pi$. Vậy
$$ A_n = \frac{2}{n\pi} \int_0^{\pi} \cos(nM) \, \frac{d(E - M)}{dM} \, dM = \frac{2}{n\pi} \int_0^{\pi} \cos(nM) \, dE - \frac{2}{n\pi} \int_0^{\pi} \cos(nM) \, dM . $$
Tích phân cuối bằng $0$. Trong tích phân đầu, lấy $E$ làm biến: $nM = nE - ne \sin E$, nên theo tích phân Bessel nó bằng $\pi J_n(ne)$. Do đó $A_n = \frac{2}{n} J_n(ne)$. Hàm $E - M$ liên tục và trơn từng khúc, nên chuỗi Fourier của nó hội tụ về nó.
3. Lặp $E = M + e \sin E$ từ $E = M$ cho $E = 1.498701$. Tổng của $60$ số hạng đầu của chuỗi với `BesselJ` khớp với giá trị đó tới $10^{-14}$.
:::
