---
title: Lời giải
source: content/N4-ordinary-differential-equations/07-boundary-value/solutions.md
source_hash: "cb3b744f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bvp-problems
1. Các nghiệm của $y'' = 0$ là $y = c_1 t + c_2$. Điều kiện $y(0) = 1$ cho $c_2 = 1$, và $y'(1) = c_1 = 2$. Vậy $y = 2t + 1$.
2. Điều kiện $y(0) = 0$ để lại $y = c \sin 2t$, và $y(b) = c \sin 2b = 1$ có đúng một nghiệm $c$ khi $\sin 2b \ne 0$, tức là khi $b$ không phải một bội của $\frac{\pi}{2}$. Với các bội đó thì không có nghiệm.
3. Chúng không tách, vì mỗi điều kiện liên quan tới cả hai đầu mút: $B_1 y = y(0) - y(1)$ và $B_2 y = y'(0) + y'(1)$.
:::

::: answer chk:bvp-alternative
1. Bài toán thuần nhất có các nghiệm $c \sin \omega t$ với $\sin \omega \pi = 0$, nên trường hợp thứ hai xảy ra đúng khi $\omega$ là một số nguyên dương.
2. Theo @prop:bvp-solvability với $z = \sin t$, một nghiệm chỉ tồn tại nếu $\int_0^\pi t \sin t \, dt = 0$. Tích phân này bằng $\big[ -t \cos t + \sin t \big]_0^\pi = \pi$, nên không có nghiệm.
3. Các nghiệm của $y'' = 0$ là $c_1 t + c_2$, và $y' = c_1 = 0$ tại cả hai đầu mút, nên chúng là các hằng số. Nếu $y$ là nghiệm của $y'' = g$ với các điều kiện này thì $\int_0^1 g \, dt = y'(1) - y'(0) = 0$.
:::

::: answer chk:bvp-green
1. Với $g(s) = s$,
$$ y(t) = (1 - t) \int_0^t s^2 \, ds + t \int_t^1 (1 - s) s \, ds = \frac{(1 - t) t^3}{3} + t \Big( \frac16 - \frac{t^2}{2} + \frac{t^3}{3} \Big) = \frac{t - t^3}{6} , $$
và $y(\frac12) = \frac{1}{16}$.
2. Theo công thức của @ex:bvp-green-tent với $a = 0$, $b = 2$: $G_0(t, s) = \frac12 t (2 - s)$ với $t \le s$ và $\frac12 s (2 - t)$ với $s \le t$. Hệ số góc theo $t$ là $\frac12 (2 - s)$ ở bên trái $s$ và $-\frac{s}{2}$ ở bên phải, và hiệu của chúng là $-1$.
3. Nói chung là không. Theo công thức Abel, định thức Wronski của $y'' + t y' = 0$ là $W(s) = W(0) e^{-s^2/2}$, và $G(t, s) = u(\min) v(\max) / W(s)$ thay đổi khi đổi chỗ $t$ và $s$, vì $W(s) \ne W(t)$ với $s \ne t$ trong $[0, 1]$. Nhân với $P = e^{t^2/2}$ cho dạng tự liên hợp $(e^{t^2/2} y')' = e^{t^2/2} g$, và nhân của @prop:bvp-green-symmetric cho dạng này là đối xứng.
:::

::: answer chk:bvp-maximum
1. $y = t^2$ có $y'' = 2 \ge 0$ và đạt cực tiểu tại $0$. Định lý nói về các giá trị lớn nhất. Áp dụng cho $-y$ thì định lý cần $y'' \le 0$.
2. Ở đây $q = e^t \ge 0$ và $g = 1 \ge 0$, nên $y \ge 0$ theo @prop:bvp-green-sign. Chặn @eq:bvp-max-bound với $K = 1$ và $b - a = 1$ cho $y \le \frac18$.
3. Nó cho $\gamma + p > 0$, nên $z'' + p z' = \gamma (\gamma + p) e^{\gamma(t - c)} > 0$, đây là bất đẳng thức chặt mà mâu thuẫn tại $t_1$ cần tới.
:::

::: answer chk:bvp-eigen
1. Theo @prop:bvp-dirichlet-eigen với $L = 2$: $\lambda_n = \frac{n^2 \pi^2}{4}$ với $n \ge 1$, với các hàm riêng $\sin \frac{n\pi t}{2}$.
2. Phép lấy tích phân từng phần trong chứng minh vẫn dùng được, vì $y y'$ triệt tiêu tại cả hai đầu mút, nên $\lambda > 0$. Khi đó $y = \sin \mu t$ với $\lambda = \mu^2$, và $y'(1) = \mu \cos \mu = 0$ cho $\mu = (n - \frac12)\pi$. Vậy $\lambda_n = (n - \frac12)^2 \pi^2$ với $n \ge 1$, với các hàm riêng $\sin (n - \frac12)\pi t$.
3. $b_1 = 2 \int_0^1 \sin \pi t \, dt = \frac{4}{\pi}$.
:::

::: answer chk:bvp-nonlinear
1. $f(t, y) = \frac12 \sin y + t$ có $|f_y| \le \frac12$, nên $L = \frac12$ và $\kappa = \frac{1}{2 \cdot 8} = \frac{1}{16} < 1$. @thm:bvp-nonlinear cho đúng một nghiệm với mọi giá trị đầu mút.
2. Đạo hàm của $2 \arctan y$ là $\frac{2}{1 + y^2} \le 2$, nên $L = 2$, và điều kiện là $\frac{2 b^2}{8} < 1$, tức là $b < 2$. Vì $2 \arctan y$ tăng, lập luận đơn điệu cho tính duy nhất trên mọi khoảng, nhưng không cho sự tồn tại.
3. Với $\ell = 0$ và $f(s, 1) = 1$, $T y_0(t) = -\int_0^1 G_0(t, s) \, ds = -\frac12 t (1 - t)$.
:::

::: answer chk:bvp-numerics
1. $y(t; m) = m \sinh t$, nên $F(m) = m \sinh 1 - 1$. Với $F(0) = -1$ và $F(1) = \sinh 1 - 1$, bước cát tuyến cho $m_2 = 1 - \frac{\sinh 1 - 1}{\sinh 1} = \frac{1}{\sinh 1} = 0.85092$, đúng là hệ số góc chính xác.
2. Các phương trình là $2 y_1 - y_2 = \frac{1}{16}$, $-y_1 + 2 y_2 - y_3 = \frac{1}{16}$ và $-y_2 + 2 y_3 = \frac{1}{16}$, với nghiệm $y_1 = y_3 = \frac{3}{32}$, $y_2 = \frac18$. Đây là các giá trị chính xác của $\frac12 t(1 - t)$, vì $y'''' = 0$.
3. Nó được chia cho $100$.
:::

## Bài tập

::: solution exr:bvp-simple
1. $y = \frac12 t^2 + c_1 t + c_2$ với $c_2 = 0$ và $\frac12 + c_1 = 0$, nên $y = \frac12 t (t - 1)$. Đây là $-1$ lần $\int_0^1 G_0(t, s) \, ds = \frac12 t(1 - t)$, đúng như phải thế, vì $-y = \frac12 t(1-t)$ là nghiệm của $-y'' = 1$.
2. $y(0) = 0$ cho $c_2 = 0$, và $y'(1) = 1 + c_1 = 0$ cho $y = \frac12 t^2 - t$.
3. $y'(0) = c_1 = 0$, và khi đó $y'(1) = 1 \ne 0$. Bài toán thuần nhất có các nghiệm hằng, nên bài toán rơi vào trường hợp thứ hai của @thm:bvp-alternative, và điều kiện của @chk:bvp-alternative, $\int_0^1 1 \, dt = 0$, không thỏa mãn.
:::

::: solution exr:bvp-which
1. $y(0) = 0$ để lại $y = c \sin t$, và $y'(\pi) = -c = 1$. Có đúng một nghiệm, $y = -\sin t$.
2. $y'(0) = 0$ để lại $y = c \cos t$, và $y'(\pi) = -c \sin \pi = 0 \ne 1$. Không có nghiệm.
3. $y(0) = 1$ cho $y = \cos t + c \sin t$, và $y(\frac{\pi}{2}) = c = 0$. Có đúng một nghiệm, $y = \cos t$.
4. $y(0) = 0$ để lại $y = c \sin 2t$, hàm này triệt tiêu tại $\pi$ với mọi $c$. Có vô số nghiệm.
:::

::: solution exr:bvp-neumann
1. Các nghiệm là $y = c_1 \cosh \mu t + c_2 \sinh \mu t$. Khi đó $y'(0) = c_2 \mu = 0$ cho $c_2 = 0$, và $y'(\pi) = c_1 \mu \sinh \mu\pi = 0$ cho $c_1 = 0$, vì $\sinh \mu \pi > 0$.
2. Với $\lambda = 0$, các nghiệm $c_1 t + c_2$ có $y' = 0$ tại các đầu mút là các hằng số. Với $\lambda = \mu^2 > 0$, $y'(0) = 0$ để lại $y = c \cos \mu t$, và $y'(\pi) = -c \mu \sin \mu \pi = 0$ đòi hỏi $\mu = n$. Vậy các trị riêng là $n^2$ với $n \ge 0$, với các hàm riêng $\cos nt$, như trong @prop:bvp-dirichlet-eigen với $L = \pi$.
:::

::: solution exr:bvp-cable
1. $y' = \sinh\big( k(t - t_0) \big)$ và $y'' = k \cosh\big( k(t - t_0) \big)$. Vì $1 + \sinh^2 = \cosh^2$ và $\cosh > 0$, ta có $k \sqrt{1 + y'^2} = k \cosh\big( k(t - t_0) \big) = y''$.
2. Do tính đối xứng $t_0 = 0$, và $\cosh 1 + c = 2$ cho $c = 2 - \cosh 1 = 0.45692$. Điểm thấp nhất là $(0, 1 + c) = (0, 1.45692)$.
3. Các phương trình là $\cosh(1 + t_0) + c = 0$ và $\cosh(1 - t_0) + c = 1$. Hiệu của chúng là $\cosh(1 - t_0) - \cosh(1 + t_0) = -2 \sinh 1 \sinh t_0 = 1$, nên $\sinh t_0 = -\frac{1}{2 \sinh 1}$ và $t_0 = -0.41357$. Khi đó $c = -\cosh(1 + t_0) = -1.17694$. Điểm thấp nhất nằm tại $t_0$, về phía cột thấp hơn.
:::

::: solution exr:bvp-green-mixed
1. $y = c_1 t + c_2$ với $y(0) = c_2 = 0$ và $y'(1) = c_1 = 0$.
2. Với $L y = y''$, cách xây dựng cho $u = -t$ và $v = 1$; ta lấy $u = t$. Khi đó $W = u v' - u' v = -1$, và @eq:bvp-green-formula cho $-t$ với $t \le s$ và $-s$ với $s \le t$, tức là $-\min(t, s)$. Hàm Green của $-y''$ là $\min(t, s)$.
3. $y(t) = \int_0^t s \, ds + \int_t^1 t \, ds = \frac{t^2}{2} + t(1 - t) = t - \frac{t^2}{2}$. Đây là $-1$ lần đáp số của phần thứ hai của @exr:bvp-simple, vì ở đó phương trình là $y'' = 1$.
:::

::: solution exr:bvp-green-helmholtz
1. Với $L y = y'' - y$, lấy $u = \sinh t$ với $u(0) = 0$ và $v = \sinh(1 - t)$ với $v(1) = 0$. Khi đó
$$ W = u v' - u' v = -\sinh t \cosh(1 - t) - \cosh t \sinh(1 - t) = -\sinh 1 . $$
@eq:bvp-green-formula cho $-\frac{\sinh t \sinh(1 - s)}{\sinh 1}$ với $t \le s$, và hàm Green của $-y'' + y$ bằng $-1$ lần biểu thức này, chính là công thức đã cho.
2. Với $0 \le t, s \le 1$, cả hai thừa số $\sinh \min(t, s)$ và $\sinh(1 - \max(t, s))$ đều ít nhất bằng $0$, nên $G \ge 0$. Công thức không thay đổi khi đổi chỗ $t$ và $s$.
3. Hằng số $1$ là một nghiệm riêng, và nghiệm có dạng $1 + c_1 \cosh(t - \frac12) + c_2 \sinh(t - \frac12)$. Tính đối xứng qua $\frac12$ cho $c_2 = 0$, và $y(0) = 0$ cho $c_1 = -1/\cosh \frac12$. Cũng hàm đó nhận được từ $\int_0^1 G(t, s) \, ds$.
:::

::: solution exr:bvp-shooting-linear
1. Hàm $t$ là nghiệm của phương trình, nên $y(t; m) = t + (m - 1) \sin t$, hàm này có $y(0) = 0$ và $y'(0) = m$. Khi đó $F(m) = 1 + (m - 1) \sin 1 - 2 = (m - 1) \sin 1 - 1$.
2. $F(m) = 0$ cho $m = 1 + \frac{1}{\sin 1} = 1 + 1.18840 = 2.18840$.
3. $F(0) = -\sin 1 - 1$ và $F(1) = -1$, nên $m_2 = 1 - (-1) \frac{1 - 0}{-1 + \sin 1 + 1} = 1 + \frac{1}{\sin 1}$. Phương trình là tuyến tính, nên $F$ là hàm afin theo @prop:bvp-shooting, và cát tuyến chính là đồ thị của $F$.
:::

::: solution exr:bvp-tridiagonal-small
1. Với $h^2 = \frac{1}{16}$ và $g(t_i) = \frac{i}{4}$, các phương trình là
$$ 2 y_1 - y_2 = \tfrac{1}{64} , \qquad -y_1 + 2 y_2 - y_3 = \tfrac{2}{64} , \qquad -y_2 + 2 y_3 = \tfrac{3}{64} . $$
Phép khử cho $m_1 = 2$, $x_1 = \frac{1}{128}$; $c_1 = -\frac12$, $m_2 = \frac32$, $x_2 = \frac{5}{192}$; $c_2 = -\frac23$, $m_3 = \frac43$, $x_3 = \frac{7}{128}$. Phép thế ngược cho $y_3 = \frac{7}{128}$, $y_2 = \frac{5}{192} + \frac23 \cdot \frac{7}{128} = \frac{1}{16}$ và $y_1 = \frac{1}{128} + \frac12 \cdot \frac{1}{16} = \frac{5}{128}$.
2. Nghiệm chính xác là $y = \frac16 (t - t^3)$, theo @chk:bvp-green, với $y(\frac14) = \frac{5}{128}$, $y(\frac12) = \frac{8}{128}$ và $y(\frac34) = \frac{7}{128}$. Chứng minh của @thm:bvp-finite-difference chặn sai số bởi $M_4 = \max |y''''|$, và ở đây $y'''' = 0$. Thương sai phân @eq:bvp-central-difference là chính xác với các đa thức bậc ba, nên các giá trị chính xác thỏa mãn hệ.
:::

::: solution exr:bvp-solvability
1. $\int_0^\pi \sin 2t \sin t \, dt = \int_0^\pi 2 \sin^2 t \cos t \, dt = \big[ \frac23 \sin^3 t \big]_0^\pi = 0$. Hàm $-\frac13 \sin 2t$ có $y'' + y = \frac43 \sin 2t - \frac13 \sin 2t = \sin 2t$ và triệt tiêu tại $0$ và $\pi$, và các nghiệm là hàm này cộng với các bội của $\sin t$.
2. $\int_0^\pi \sin^2 t \, dt = \frac{\pi}{2} \ne 0$.
3. $\int_0^\pi (t - \frac{\pi}{2}) \sin t \, dt = \pi - \frac{\pi}{2} \cdot 2 = 0$, nên có nghiệm. Hàm $t - \frac{\pi}{2} + A \cos t$ là nghiệm của phương trình, và $y(0) = 0$ cho $A = \frac{\pi}{2}$; khi đó $y(\pi) = \frac{\pi}{2} - \frac{\pi}{2} = 0$. Các nghiệm là $t - \frac{\pi}{2} + \frac{\pi}{2} \cos t + c \sin t$.
:::

::: solution exr:bvp-compute
1. Với $4000$ bước Runge-Kutta, $F$ đổi dấu giữa $-36$ và $-35$ và giữa $-9$ và $-8$, và phương pháp cát tuyến cho các hệ số góc $-8.0000000$ và $-35.858549$. Hệ số góc thứ nhất khớp với $y'(0) = -8$ của nghiệm chính xác.
2. Với $M_4 = \max |y''''| = 1$, chặn là $\frac{h^2}{96}$. Các sai số lớn nhất là $8.53 \cdot 10^{-5}$, $2.13 \cdot 10^{-5}$, $5.34 \cdot 10^{-6}$ và $1.33 \cdot 10^{-6}$ với $n = 10, 20, 40, 80$, nhỏ hơn các chặn $1.04 \cdot 10^{-4}$, $2.60 \cdot 10^{-5}$, $6.51 \cdot 10^{-6}$ và $1.63 \cdot 10^{-6}$, với tỉ số $4.0$ giữa hai giá trị liền nhau.
3. Phương pháp bắn với $100$ bước Runge-Kutta cho $y(\frac12) = 0.1131811$, gần với giá trị chính xác $1 - 1/\cosh\frac12 = 0.11318112$, với sai số khoảng $2 \cdot 10^{-11}$ nhờ cấp bốn của phương pháp. Sai phân hữu hạn với $n = 80$ có sai số khoảng $10^{-6}$ tại đó. Với bài toán này, phương pháp bắn chính xác hơn với cùng một khối lượng tính toán, còn sai phân hữu hạn mở rộng được cho những bài toán mà phương pháp bắn không ổn định, như trong @pit:bvp-shooting-unstable.
:::

::: solution exr:bvp-lean
Hai tích phân đều bằng $\frac{1}{16}$. Với tích phân thứ nhất, `intervalIntegral.integral_div` đưa thừa số $\frac12$ ra ngoài và `integral_id` cho $\int_0^{1/2} s \, ds = \frac18$. Với tích phân thứ hai, `intervalIntegral.integral_sub` tách $1 - s$, bước này cần cả hai hàm khả tích, điều suy ra từ tính liên tục, và `intervalIntegral.integral_const` xử lý hằng số. Sau đó `norm_num` làm phần tính toán. Tệp đã được kiểm tra với Mathlib.

```lean
theorem bvp_tent :
    (∫ s in (0:ℝ)..(1/2), s / 2) + (∫ s in (1/2:ℝ)..1, (1 - s) / 2) = 1 / 8 := by
  have h1 : ∫ s in (0:ℝ)..(1/2), s / 2 = 1 / 16 := by
    rw [intervalIntegral.integral_div, integral_id]
    norm_num
  have h2 : ∫ s in (1/2:ℝ)..1, (1 - s) / 2 = 1 / 16 := by
    rw [intervalIntegral.integral_div, intervalIntegral.integral_sub, integral_id,
      intervalIntegral.integral_const]
    · norm_num
    · exact continuous_const.intervalIntegrable _ _
    · exact continuous_id.intervalIntegrable _ _
  rw [h1, h2]
  norm_num
```
:::

::: solution exr:bvp-periodic
1. Mọi nghiệm $c_1 \cos t + c_2 \sin t$ của $y'' + y = 0$ đều có chu kỳ $2\pi$, nên chúng thỏa mãn cả hai điều kiện.
2. Nếu $y$ là một nghiệm và $z$ là $\cos t$ hoặc $\sin t$, thì $\int_0^{2\pi} g z \, dt = \big[ y' z - y z' \big]_0^{2\pi} = 0$, vì $y$, $y'$, $z$ và $z'$ nhận cùng giá trị tại $0$ và $2\pi$. Ngược lại, các nghiệm của phương trình là $y_p + c_1 \cos t + c_2 \sin t$. Số hạng chứa $c_1$ và $c_2$ thỏa mãn các điều kiện, nên một nghiệm tồn tại đúng khi $y_p(2\pi) = y_p(0) = 0$ và $y_p'(2\pi) = y_p'(0) = 0$. Ở đây
$$ y_p(2\pi) = \int_0^{2\pi} \sin(2\pi - s) g(s) \, ds = -\int_0^{2\pi} g \sin s \, ds , \qquad y_p'(2\pi) = \int_0^{2\pi} g \cos s \, ds , $$
và điều này cho điều kiện cần tìm.
3. Cả hai tích phân triệt tiêu với $g = \cos 2t$, và $-\frac13 \cos 2t$ là một nghiệm tuần hoàn. Các nghiệm là $-\frac13 \cos 2t + c_1 \cos t + c_2 \sin t$.
:::

::: solution exr:bvp-maximum-q
1. $y'' + y = 0 \ge 0$, và $\sin t$ đạt giá trị lớn nhất $1$ tại $\frac{\pi}{2} \in (0, \pi)$ mà không phải hằng số.
2. Đặt $C = \cos \frac{\omega\pi}{2} = \cos \frac{3\pi}{4} = -\frac{1}{\sqrt 2}$. Khi đó $-y'' = \frac{1}{C} \cos\big( \omega(t - \frac{\pi}{2}) \big)$ và $-\omega^2 y = -\frac{1}{C} \cos\big( \omega(t - \frac{\pi}{2}) \big) + 1$, với tổng bằng $1$. Tại $t = 0$ và $t = \pi$, cosin bằng $\cos(\mp \frac{\omega\pi}{2}) = C$, nên $y = 0$. Tại điểm giữa $y(\frac{\pi}{2}) = \frac49 (-\sqrt2 - 1) = -1.073 < 0$, mặc dù $g = 1 \ge 0$.
3. Trong phần thứ nhất của chứng minh, trên $(\alpha, \beta)$ ta có $e'' \ge q e$, và với $q < 0$ và $e > 0$ thì vế phải âm. Vậy $e'' \ge 0$ không còn đúng, và không áp dụng được @thm:bvp-maximum.
:::

::: solution exr:bvp-monotone
1. Cho $y$ và $z$ là các nghiệm và $e = y - z$, nên $e(a) = e(b) = 0$ và $e'' = f(t, y) - f(t, z)$. Ở chỗ $e > 0$ ta có $y > z$, nên $e'' \ge 0$. Nếu $e$ có một giá trị dương, thì trên khoảng lớn nhất $(\alpha, \beta)$ chứa điểm đó mà trên đó $e > 0$, hàm $e$ lồi với $e(\alpha) = e(\beta) = 0$, nên $e \le 0$ ở đó, mâu thuẫn. Tương tự, $e$ không có giá trị âm, nên $y = z$.
2. Cả $y^3$ và $2 \arctan y$ đều tăng, nên mỗi bài toán có nhiều nhất một nghiệm trên mọi khoảng.
3. Ở đây $f = \frac32 y^2$ giảm khi $y < 0$. Hiệu $e$ của hai nghiệm dương trên $(0, 1)$, vì nghiệm thứ hai nằm dưới nghiệm thứ nhất. Ở chỗ nghiệm thứ hai âm và $|z| > |y|$, ta có $y^2 < z^2$, nên $e'' = \frac32 (y^2 - z^2) < 0$, và tính lồi không còn đúng.
:::

::: solution exr:bvp-green-trace
1. $\int_0^1 t (1 - t) \, dt = \frac12 - \frac13 = \frac16$.
2. Theo @eq:bvp-sine-coefficient và tính đối xứng của $G_0$, hệ số là $2 \int_0^1 G_0(t, s) \sin (n\pi s) \, ds = \frac{2 \sin n\pi t}{n^2 \pi^2}$, theo @eq:bvp-green-eigen.
3. Với $s = t$, sự hội tụ đều cho phép lấy tích phân từng số hạng, và $\int_0^1 2 \sin^2 n\pi t \, dt = 1$. Vậy $\frac16 = \sum_{n \ge 1} \frac{1}{n^2 \pi^2}$, và điều này cho $\sum_n \frac{1}{n^2} = \frac{\pi^2}{6}$.
:::

::: solution exr:bvp-fourier-tent
1. Với $c = n\pi$, một lần lấy tích phân từng phần cho $\int_0^1 t(1 - t) \sin ct \, dt = \frac1c \int_0^1 (1 - 2t) \cos ct \, dt$, vì số hạng biên triệt tiêu. Lần thứ hai cho $\frac{1}{c^2} \big[ (1 - 2t) \sin ct \big]_0^1 + \frac{2}{c^2} \int_0^1 \sin ct \, dt = \frac{2 (1 - \cos c)}{c^3}$. Với $\cos n\pi = (-1)^n$, $b_n = \frac{4 (1 - (-1)^n)}{n^3 \pi^3}$.
2. Tại $t = \frac12$, $\sin \frac{n\pi}{2}$ bằng $1, -1, 1, \dots$ với $n = 1, 3, 5, \dots$, nên $\frac14 = \frac{8}{\pi^3} \big( 1 - \frac{1}{3^3} + \frac{1}{5^3} - \cdots \big)$.
3. Tổng của $10$ số hạng đầu là $0.968885$, và $\frac{\pi^3}{32} = 0.968946$. Sai số nhỏ hơn số hạng bị bỏ đầu tiên $\frac{1}{21^3} = 0.000108$, như với mọi chuỗi đan dấu có các số hạng giảm.
:::

::: solution exr:bvp-green-paper
1. Trong Mục 5, Green xét mặt dẫn điện “nối với đất”, để thế của nó bằng $0$, và một điện tích đơn vị tại $p$. Điện tích này cảm ứng một mật độ điện trên mặt. $U$ là thế toàn phần, của điện tích điểm và của điện tích cảm ứng: nó có dáng điệu như $\frac1r$ gần $p$, và triệt tiêu trên mặt. Từ định lý của ông về hai hàm, ông thu được $V$ tại $p$ dưới dạng tích phân trên mặt của $\bar V$ nhân với mật độ cảm ứng, với dấu như trong công thức (6) của ông. Mật độ này là một bội của đạo hàm theo pháp tuyến của $U$.
2. Đặt $z = G_0(\cdot, s)$. Trên $[0, s]$ và trên $[s, 1]$ ta có $z'' = 0$, nên tích phân của $y'' z - y z'' = (y' z - y z')'$ trên hai mảnh là
$$ -\int_0^1 g z \, dt = \big[ y' z - y z' \big]_0^{s^-} + \big[ y' z - y z' \big]_{s^+}^1 . $$
Với $z(0) = z(1) = 0$, $z$ liên tục tại $s$ và bước nhảy $z'(s^+) - z'(s^-) = -1$, vế phải bằng $-y(s) + \alpha z'(0) - \beta z'(1)$. Vậy $y(s) = \int_0^1 G_0(t, s) g(t) \, dt + \alpha z'(0) - \beta z'(1)$, với $z'(0) = 1 - s$ và $z'(1) = -s$.
3. $G_0(\cdot, s)$ đóng vai trò của $U$: nó triệt tiêu trên biên $\{0, 1\}$ và có điểm kỳ dị của bài toán một chiều tại $s$, một góc nhọn với bước nhảy $-1$ thay cho $\frac1r$. Các đạo hàm $z'(0)$ và $-z'(1)$ là các đạo hàm theo pháp tuyến trong tại hai điểm biên. Các giá trị biên $\alpha$, $\beta$ đi vào với trọng số là các đạo hàm này, như $\bar V$ đi vào với trọng số là đạo hàm theo pháp tuyến của $U$.
:::

::: solution exr:bvp-bratu-paper
1. Đặt $c = \cosh \frac{\theta}{4}$ và $x = (t - \frac12) \frac{\theta}{2}$. Khi đó $u = -2 \ln \cosh x + 2 \ln c$, $u' = -\theta \tanh x$ và $u'' = -\frac{\theta^2}{2} \cosh^{-2} x$. Ngoài ra $e^u = c^2 \cosh^{-2} x$, nên $u'' + \lambda e^u = \cosh^{-2} x \big( \lambda c^2 - \frac{\theta^2}{2} \big)$, biểu thức này bằng $0$ khi $\theta^2 = 2 \lambda c^2$. Tại $t = 0$ và $t = 1$, $\cosh x = c$, nên $u = 0$.
2. Đường thẳng $\frac{\theta}{\sqrt{2\lambda}}$ qua $0$ tiếp xúc với đường cong lồi $\cosh \frac{\theta}{4}$ khi các giá trị và các hệ số góc bằng nhau: $\frac{\theta}{\sqrt{2\lambda}} = \cosh \frac{\theta}{4}$ và $\frac{1}{\sqrt{2\lambda}} = \frac14 \sinh \frac{\theta}{4}$. Chia hai đẳng thức cho nhau được $\frac{\theta}{4} \tanh \frac{\theta}{4} = 1$. Phương pháp Newton cho $x = 1.199679$, nên $\theta_c = 4.798715$ và $\lambda_c = \frac{\theta_c^2}{2 \cosh^2 x} = 3.513831$.
3. $\sqrt{\lambda_c} = 1.874521$, chính là giá trị $1.8745$ của Bratu. Nếu $u$ là nghiệm của $u'' + \lambda e^u = 0$ trên $[0, b]$, thì $w(\tau) = u(b\tau)$ có $w'' = b^2 u''$, nên $w'' + \lambda b^2 e^w = 0$ trên $[0, 1]$. Các nghiệm tồn tại trên $[0, b]$ khi $\lambda b^2 \le \lambda_c$, tức là $\lambda \le \frac{1.8745^2}{b^2}$.
4. Với $400$ bước, phương pháp Newton hội tụ từ $y = 0$ tới nghiệm phía dưới với $u(\frac12) = 0.14054$, và từ $4 \sin \pi t$ tới nghiệm phía trên với $u(\frac12) = 4.091$, khớp với bảng tới độ chính xác của lưới.
:::
