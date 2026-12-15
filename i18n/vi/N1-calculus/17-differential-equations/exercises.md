---
title: Bài tập
source: content/N1-calculus/17-differential-equations/exercises.md
source_hash: "e43f8738"
translator: agent
reviewed_by: ""
---

::: exercise exr:ode-verify {level=1}
Kiểm tra rằng mỗi hàm là nghiệm của phương trình, trên khoảng cho trước.

1. $y = x e^x$ là nghiệm của $y' = y + e^x$ trên $\mathbb{R}$.
2. $y = 1/(1 + x^2)$ là nghiệm của $y' = -2x y^2$ trên $\mathbb{R}$.
3. $y = \sqrt{x}$ là nghiệm của $2 x y' = y$ trên $(0, \infty)$.
4. $y = 3 \cos x - \sin x$ là nghiệm của $y'' + y = 0$ với $y(0) = 3$, $y'(0) = -1$.
:::

::: exercise exr:ode-separable-practice {level=1}
Giải, và chỉ ra khoảng lớn nhất quanh 0 trên đó nghiệm tồn tại.

1. $y' = x^2/y$, $y(0) = 1$.
2. $y' = 1 + y^2$, $y(0) = 1$.
3. $y' = y \cos x$, $y(0) = 2$.
:::

::: exercise exr:ode-linear-practice {level=1}
Giải bằng một thừa số tích phân.

1. $y' + 3y = 6$, $y(0) = 0$.
2. $y' - 2xy = x$, $y(0) = 0$.
3. $x y' + y = x^2$ trên $(0, \infty)$, $y(1) = 1$.
:::

::: exercise exr:ode-euler-hand {level=1}
Thực hiện bốn bước của phương pháp Euler với $h = 0.25$ cho $y' = -2xy$, $y(0) = 1$. So sánh $y_4$ với nghiệm $e^{-x^2}$ tại $x = 1$.
:::

::: exercise exr:ode-cooling {level=2}
Theo định luật làm nguội của Newton, nhiệt độ $T$ của một vật trong một căn phòng có nhiệt độ không đổi $A$ thỏa mãn $T' = -k(T - A)$ với một hằng số $k > 0$.

1. Giải phương trình với $T(0) = T_0$.
2. Một tách trà có nhiệt độ $90\,^\circ\mathrm{C}$ trong một căn phòng ở $20\,^\circ\mathrm{C}$, và $80\,^\circ\mathrm{C}$ năm phút sau đó. Tìm $k$.
3. Khi nào trà đạt tới $50\,^\circ\mathrm{C}$?
:::

::: exercise exr:ode-logistic-solve {level=2}
1. Kiểm tra bằng cách lấy đạo hàm rằng @eq:ode-logistic-solution là nghiệm của phương trình logistic với mọi $y_0 > 0$.
2. Chứng minh rằng với $0 < y_0 < K/2$ nghiệm cắt $K/2$ tại $t^* = \ln(K/y_0 - 1)/r$, và đồ thị của nó đối xứng qua điểm $(t^*, K/2)$: $y(t^* + s) + y(t^* - s) = K$.
3. Điều gì xảy ra khi $y_0 < 0$? Điều này có ý nghĩa gì với một quần thể không?
:::

::: exercise exr:ode-oscillator {level=2}
Cho $\omega > 0$.

1. Cho $y'' + \omega^2 y = 0$ trên $\mathbb{R}$, và đặt $z(x) = y(x/\omega)$. Chứng minh rằng $z'' + z = 0$, và kết luận bằng @thm:sin-cos-ode rằng $y = a \cos \omega x + b \sin \omega x$.
2. Một vật khối lượng 0.5 kg treo trên một lò xo với $\kappa = 50$ niutơn trên mét. Tìm chu kỳ của nó.
:::

::: exercise exr:ode-blow-up {level=2}
1. Giải $y' = y^3$, $y(0) = 1$. Nghiệm dần tới vô cùng ở đâu?
2. Giải $y' = y^3$, $y(0) = c$ với $c > 0$, và chứng minh rằng nghiệm tồn tại trên $(-\infty, 1/(2c^2))$.
3. Dựa vào @thm:linear-first-order, giải thích vì sao không có phương trình tuyến tính nào với $p$ và $q$ liên tục trên $\mathbb{R}$ có một nghiệm thuộc loại này.
:::

::: exercise exr:ode-picard-practice {level=2}
1. Tính các xấp xỉ Picard $\varphi_1, \varphi_2, \varphi_3$ cho $y' = x + y$, $y(0) = 0$.
2. Đoán $\varphi_n$, và tìm giới hạn.
3. Giải phương trình như một phương trình tuyến tính, và so sánh.
:::

::: exercise exr:ode-bernoulli {level=2}
Một phương trình $y' + p(x) y = q(x) y^m$ với một số thực $m \ne 0, 1$ là một phương trình Bernoulli.

1. Chứng minh rằng với một nghiệm dương $y$, hàm $v = y^{1 - m}$ thỏa mãn phương trình tuyến tính $v' + (1 - m) p\, v = (1 - m) q$.
2. Viết phương trình logistic dưới dạng này, giải nó theo $v = 1/y$, và thu lại @eq:ode-logistic-solution.
:::

::: exercise exr:ode-continuous-dependence {level=3}
Cho $f$ thỏa mãn các điều kiện của @thm:picard-lindelof, và cho $y$ và $z$ là các nghiệm trên $[x_0, x_0 + h]$ với $y(x_0) = y_0$ và $z(x_0) = z_0$.

1. Chứng minh rằng $|y(x) - z(x)| \le |y_0 - z_0|\, e^{L(x - x_0)}$.
2. Chứng minh với $y' = y$ rằng không thể cải thiện chặn này.
3. Với $y' = y - x$ các nghiệm đi qua $(0, 1)$ và $(0, 1.001)$ đã biết từ @ex:ode-linear-direction. Tại $x = 10$ chúng cách nhau bao xa?
:::

::: exercise exr:ode-lipschitz {level=3}
Cho $R = [-1, 1] \times [-1, 1]$.

1. Những hàm nào trong các hàm $\sin(xy)$, $xy^2$, $\sqrt{|y|}$ và $x|y|$ thỏa mãn một điều kiện Lipschitz theo $y$ trên $R$? Hãy đưa ra một hằng số, hoặc chứng minh rằng không có hằng số nào.
2. Tìm hai nghiệm của $y' = \sqrt{|y|}$, $y(0) = 0$.
:::

::: exercise exr:ode-euler-stability {level=3}
Cho $\lambda > 0$ và xét $y' = -\lambda y$, $y(0) = 1$.

1. Chứng minh rằng phương pháp Euler cho $y_k = (1 - \lambda h)^k$, và $y_k \to 0$ khi $k \to \infty$ khi và chỉ khi $h < 2/\lambda$.
2. Chứng minh rằng phương pháp Heun cho $y_k = (1 - \lambda h + \tfrac12 \lambda^2 h^2)^k$. Với những $h$ nào nó dần tới 0?
3. Phương pháp Euler lùi dùng $y_{k+1} = y_k + h f(x_{k+1}, y_{k+1})$. Chứng minh rằng với phương trình này nó cho $y_k = (1 + \lambda h)^{-k}$, dần tới 0 với mọi $h > 0$.
:::

::: exercise exr:ode-heun-order {level=3 compute=true}
1. Dùng mã Go của `examples/N1/euler` hoặc chương trình của riêng bạn để tính sai số của phương pháp Euler và phương pháp Heun tại $x = 2$ cho $y' = -2xy$, $y(0) = 1$, với $h = 0.1 \cdot 2^{-j}$ với $j = 0, \dots, 6$. Kiểm tra rằng các tỉ số dần tới 2 và 4.
2. Chứng minh rằng một bước của phương pháp Heun cho $y' = y$ có sai số địa phương $e^h - (1 + h + h^2/2)$, và sai số này nằm giữa $h^3/6$ và $h^3 e^h/6$.
3. Viết một chương trình cho phương pháp Runge-Kutta cổ điển, với bốn hệ số góc $s_1 = f(x_k, y_k)$, $s_2 = f(x_k + h/2, y_k + h s_1/2)$, $s_3 = f(x_k + h/2, y_k + h s_2/2)$, $s_4 = f(x_k + h, y_k + h s_3)$ và $y_{k+1} = y_k + h(s_1 + 2s_2 + 2s_3 + s_4)/6$. Bạn tìm được tỉ số nào?
:::

::: exercise exr:ode-peano {level=4 source=peano1890}
Chứng minh định lý Peano: nếu $f$ liên tục trên hình chữ nhật $R$ của @thm:picard-lindelof với $|f| \le M$ thì bài toán giá trị ban đầu có ít nhất một nghiệm trên $J = [x_0, x_0 + h]$. Dùng các đa giác Euler $\psi_n$ với bước $h/n$.

1. Chứng minh rằng mỗi $\psi_n$ nằm trong $R$ và $|\psi_n(s) - \psi_n(t)| \le M|s - t|$.
2. Với @thm:bolzano-weierstrass và một lập luận đường chéo, tìm một dãy con hội tụ tại mỗi điểm hữu tỉ của $J$, rồi hội tụ đều trên $J$.
3. Dùng tính liên tục đều của $f$ trên $R$ để chứng minh rằng giới hạn thỏa mãn @eq:ode-integral-equation.
:::

## Cùng trao đổi

- Phương trình $y' = 3y^{2/3}$ có nhiều nghiệm xuất phát từ $y(0) = 0$. Hãy thảo luận với một bạn học xem đây là một khiếm khuyết của mô hình hay là một sự thật về tự nhiên. Một quả bóng trên đường cong $y = x^3$ sẽ làm gì?
- Dựa vào @fig:ode-direction-field, hãy giải thích cho một người bạn vì sao một sai số nhỏ trong giá trị ban đầu của $y' = y - x$ trở thành một sai số lớn tại $x = 10$, và vì sao không phương pháp số nào tránh được điều này.
- Một dự án nhỏ: giải $y' = x^2 + y^2$, $y(0) = 0$ bằng phương pháp Euler và phương pháp Heun với các bước ngày càng nhỏ. Nghiệm dần tới vô cùng gần $x = 2.0$. Hãy tìm điểm này tới ba chữ số, và thảo luận xem làm sao bạn biết các chữ số của mình là đúng.
