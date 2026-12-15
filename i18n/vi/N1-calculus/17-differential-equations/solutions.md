---
title: Lời giải
source: content/N1-calculus/17-differential-equations/solutions.md
source_hash: "8d0d7cce"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ode-intro
1. $y' = 2x \cdot Ce^{x^2} = 2xy$. Điều kiện $y(0) = C = 3$ cho $y = 3e^{x^2}$.
2. Hệ số góc tại $(1, 2)$ là $1 + 4 = 5$. Hệ số góc $x^2 + y^2$ bằng 0 chỉ tại gốc tọa độ.
3. Theo @ex:ode-antiderivative, $y = 2 + \int_0^x \cos t\,dt = 2 + \sin x$.
:::

::: answer chk:ode-exponential
1. $T_{1/2} = (\ln 2)/0.1 = 6.93$ ngày.
2. Theo @eq:ode-exp-solution, $y = 2e^{-3(x - 1)}$.
3. $k = (\ln 2)/20$ mỗi năm, và $e^{kt} = 10$ cho $t = 20 \ln 10 / \ln 2 = 66.4$ năm.
:::

::: answer chk:ode-separable
1. $e^y y' = 1$, nên $e^y = x + C$, và $y(0) = 0$ cho $C = 1$. Vậy $y = \ln(1 + x)$, trên $(-1, \infty)$.
2. $y y' = x$, nên $y^2 = x^2 + 1$. Vì $y(0) = 1 > 0$, $y = \sqrt{x^2 + 1}$, trên $\mathbb{R}$.
3. Theo @eq:ode-logistic-solution, $y = 50$ khi $9 e^{-0.5t} = 1$, nên $t = 2 \ln 9 = 4.39$ năm.
:::

::: answer chk:ode-linear
1. $(e^{2x} y)' = 4e^{2x}$, nên $e^{2x} y = 2e^{2x} - 2$ và $y = 2 - 2e^{-2x}$.
2. $(y/x)' = (y' - y/x)/x = 1$, nên $y/x = x + C$ và $y = x^2 + Cx$.
3. Theo @ex:ode-forced, $y(x) - \tfrac12(\sin x - \cos x) = Ce^{-x}$ với $C = y(0) + \tfrac12$.
:::

::: answer chk:ode-oscillator
1. $y = 2 \cos x - \sin x$, theo @thm:sin-cos-ode.
2. $R = \sqrt 2$ và $\cos \varphi = \sin \varphi = 1/\sqrt 2$, nên $\varphi = \pi/4$ và $\cos x + \sin x = \sqrt 2 \cos(x - \pi/4)$.
3. $(\sin 2x)'' = -4 \sin 2x$, nên $y'' + y = -3 \sin 2x$, khác 0. Hàm này là nghiệm của $y'' + 4y = 0$.
:::

::: answer chk:ode-picard
1. $\varphi_1 = 1 + x^2$, $\varphi_2 = 1 + \int_0^x 2t(1 + t^2)\,dt = 1 + x^2 + x^4/2$, $\varphi_3 = 1 + x^2 + x^4/2 + x^6/6$. Đây là các tổng riêng của chuỗi của $e^{x^2}$, tức là nghiệm.
2. Có, với $L = 1$, vì $\big| |y| - |z| \big| \le |y - z|$. Không đối với $\sqrt{|y|}$: với $z = 0$, thương $\sqrt{|y|}/|y| = 1/\sqrt{|y|}$ không bị chặn khi $y \to 0$.
3. Trên $R$ ta có $|1 + y^2| \le 2 = M$ và $|y^2 - z^2| \le 2|y - z|$, nên $L = 2$ và $h = \min(1, \tfrac12) = \tfrac12$. Nghiệm $\tan x$ tồn tại trên $(-\pi/2, \pi/2)$, là khoảng dài hơn.
:::

::: answer chk:ode-euler
1. $y_1 = 1 + 0.5 \cdot 1 = 1.5$ và $y_2 = 1.5 + 0.5 \cdot (0.5 + 1.5) = 2.5$. Nghiệm có $y(1) = 2e - 2 = 3.4366$, nên sai số là $0.94$.
2. $s_1 = 1$ và $s_2 = 1 + h$, nên $y_1 = 1 + \tfrac12 h (2 + h) = 1 + h + h^2/2$. Đây là phần đầu của chuỗi của $e^h$, và hiệu xấp xỉ bằng $h^3/6$.
3. Sai số của phương pháp Euler xấp xỉ bằng $ch$, nên $h$ phải giảm đi 10 lần. Với phương pháp Heun, sai số xấp xỉ bằng $ch^2$, và hệ số là $\sqrt{10} = 3.16$.
:::

## Bài tập

::: solution exr:ode-verify
1. $y' = e^x + x e^x = e^x + y$.
2. $y' = -2x/(1 + x^2)^2 = -2x y^2$.
3. $y' = 1/(2\sqrt x)$, nên $2xy' = \sqrt x = y$.
4. $y'' = -3 \cos x + \sin x = -y$, $y(0) = 3$ và $y'(0) = -3 \sin 0 - \cos 0 = -1$.
:::

::: solution exr:ode-separable-practice
1. $y y' = x^2$ cho $y^2 = 1 + \tfrac23 x^3$, nên $y = \sqrt{1 + 2x^3/3}$, với $x > -(3/2)^{1/3} = -1.1447$.
2. $y'/(1 + y^2) = 1$ cho $\arctan y = x + \pi/4$, nên $y = \tan(x + \pi/4)$, trên $(-3\pi/4, \pi/4)$.
3. $y'/y = \cos x$ cho $\ln(y/2) = \sin x$, nên $y = 2e^{\sin x}$, trên $\mathbb{R}$.
:::

::: solution exr:ode-linear-practice
1. $(e^{3x} y)' = 6e^{3x}$, nên $y = 2 - 2e^{-3x}$.
2. Với $P = -x^2$: $(e^{-x^2} y)' = x e^{-x^2}$, nên $e^{-x^2} y = \tfrac12 - \tfrac12 e^{-x^2}$ và $y = \tfrac12 (e^{x^2} - 1)$.
3. $(xy)' = xy' + y = x^2$, nên $xy = x^3/3 + C$, và $y(1) = 1$ cho $C = \tfrac23$. Vậy $y = x^2/3 + 2/(3x)$.
:::

::: solution exr:ode-euler-hand
Các bước cho $y_1 = 1$, $y_2 = 0.875$, $y_3 = 0.65625$ và $y_4 = 0.41015625$. Nghiệm có giá trị $e^{-1} = 0.367879$ tại $x = 1$, nên sai số là $0.0423$.
:::

::: solution exr:ode-cooling
1. $u = T - A$ thỏa mãn $u' = -ku$, nên $T(t) = A + (T_0 - A) e^{-kt}$ theo @thm:exp-ode-unique.
2. $20 + 70 e^{-5k} = 80$ cho $k = \ln(7/6)/5 = 0.03083$ mỗi phút.
3. $70 e^{-kt} = 30$ cho $t = \ln(7/3)/k = 27.5$ phút.
:::

::: solution exr:ode-logistic-solve
1. Đặt $c = K/y_0 - 1$ và $D = 1 + ce^{-rt}$, khi đó $y = K/D$. Ta có $y' = Krce^{-rt}/D^2$, và $ry(1 - y/K) = r(K/D)(D - 1)/D = Krce^{-rt}/D^2$. Ngoài ra $y(0) = K/(1 + c) = y_0$. Với $y_0 > 0$ ta có $c > -1$, nên $D > 0$ với $t \ge 0$.
2. $y = K/2$ khi và chỉ khi $ce^{-rt} = 1$, tức là $t = (\ln c)/r = t^*$, và $c > 1$ khi $y_0 < K/2$. Vì $ce^{-rt^*} = 1$, ta được $y(t^* \pm s) = K/(1 + e^{\mp rs})$, và $\dfrac{1}{1 + e^{-rs}} + \dfrac{1}{1 + e^{rs}} = 1$.
3. Với $y_0 < 0$ ta có $c < -1$, và $D$ bằng 0 tại $t_1 = \ln(-c)/r > 0$. Nghiệm giảm và dần tới $-\infty$ khi $t \to t_1$. Dân số không bao giờ âm, nên trường hợp này không có ý nghĩa đối với mô hình.
:::

::: solution exr:ode-oscillator
1. Theo quy tắc dây chuyền, $z'(x) = y'(x/\omega)/\omega$ và $z''(x) = y''(x/\omega)/\omega^2 = -y(x/\omega) = -z(x)$. Vậy $z = a \cos + b \sin$, và $y(x) = z(\omega x) = a \cos \omega x + b \sin \omega x$.
2. $\omega = \sqrt{50/0.5} = 10$ mỗi giây, nên chu kỳ là $2\pi/10 = 0.628$ giây.
:::

::: solution exr:ode-blow-up
1. $y'/y^3 = 1$ cho $\tfrac12(1 - y^{-2}) = x$, nên $y = 1/\sqrt{1 - 2x}$ với $x < \tfrac12$. Nghiệm dần tới vô cùng khi $x \to \tfrac12$.
2. Tương tự, $y = c/\sqrt{1 - 2c^2 x}$, với $x < 1/(2c^2)$.
3. Theo @thm:linear-first-order, nghiệm tồn tại trên toàn bộ $\mathbb{R}$. Nghiệm liên tục trên đó, nên bị chặn trên mỗi khoảng đóng theo @thm:extreme-value, và không thể dần tới vô cùng tại một điểm hữu hạn.
:::

::: solution exr:ode-picard-practice
1. $\varphi_1 = \int_0^x t\,dt = x^2/2$, $\varphi_2 = \int_0^x (t + t^2/2)\,dt = x^2/2 + x^3/6$, và $\varphi_3 = x^2/2 + x^3/6 + x^4/24$.
2. $\varphi_n = \sum_{k=2}^{n+1} x^k/k!$, bằng quy nạp. Giới hạn là $e^x - 1 - x$.
3. $(e^{-x} y)' = x e^{-x}$ cho $e^{-x} y = 1 - (x + 1) e^{-x}$, nên $y = e^x - x - 1$, cũng là hàm đó.
:::

::: solution exr:ode-bernoulli
1. $v' = (1 - m) y^{-m} y' = (1 - m) y^{-m} (q y^m - p y) = (1 - m)(q - p v)$.
2. Phương trình logistic là $y' - ry = -(r/K) y^2$, với $m = 2$, $p = -r$ và $q = -r/K$. Vậy $v = 1/y$ thỏa mãn $v' + rv = r/K$, có nghiệm $v = 1/K + (1/y_0 - 1/K)e^{-rt}$ theo @thm:linear-first-order. Khi đó $y = 1/v$ chính là @eq:ode-logistic-solution.
:::

::: hint exr:ode-continuous-dependence
Áp dụng @thm:gronwall cho $u = |y - z|$ với $C = |y_0 - z_0|$. Với $y' = y$, hiệu đúng bằng $(y_0 - z_0)e^{x - x_0}$. Trong phần 3, khoảng cách là $0.001\, e^{10} = 22.0$.
:::

::: hint exr:ode-lipschitz
Với $\sin(xy)$ và $xy^2$, dùng @prop:mvt-lipschitz với các đạo hàm theo $y$ là $x \cos(xy)$ và $2xy$. Với $x|y|$, dùng $\big| |y| - |z| \big| \le |y - z|$. Với $\sqrt{|y|}$, so sánh với $z = 0$. Trong phần 2, thử $y = x^2/4$ với $x \ge 0$.
:::

::: hint exr:ode-euler-stability
Trong phần 1, $|1 - \lambda h| < 1$ khi và chỉ khi $0 < \lambda h < 2$. Trong phần 2, với $s = \lambda h$, số $1 - s + s^2/2$ không nhỏ hơn $\tfrac12$, và nó nhỏ hơn 1 khi và chỉ khi $0 < s < 2$. Trong phần 3, giải $y_{k+1} = y_k - \lambda h y_{k+1}$ theo $y_{k+1}$.
:::

::: hint exr:ode-heun-order
Nghiệm tại $x = 2$ là $e^{-4}$. Trong phần 2, sai số địa phương là $\sum_{k \ge 3} h^k/k!$. Trong phần 3, tỉ số dần tới 16: phương pháp có cấp 4.
:::

::: hint exr:ode-peano
Trong bước 2, với mỗi $\varepsilon > 0$, chọn hữu hạn điểm hữu tỉ của $J$ với khoảng cách giữa các điểm liên tiếp nhỏ hơn $\varepsilon/(3M)$; chặn ở bước 1 kiểm soát các giá trị ở giữa chúng. Trong bước 3, $\psi_n'$ bằng $f$ tại đầu mút trái của mỗi bước, và tính liên tục đều của $f$ (@thm:heine-cantor, ở dạng cho hình chữ nhật) làm cho hiệu với $f(t, \psi_n(t))$ nhỏ.
:::
