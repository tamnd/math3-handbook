---
title: Bài tập
source: content/N10-dynamical-systems/03-stable-manifolds/exercises.md
source_hash: "d0b0493e"
translator: agent
reviewed_by: ""
---

::: exercise exr:stm-linear-sets {level=1}
Tìm tập ổn định và tập không ổn định của điểm bất động $0$ đối với các ánh xạ tuyến tính của mặt phẳng có ma trận
$$ \begin{pmatrix} 3 & 0 \\ 0 & \frac13 \end{pmatrix}, \qquad \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}, \qquad \begin{pmatrix} \frac12 & 0 \\ 0 & \frac13 \end{pmatrix} . $$
:::

::: exercise exr:stm-conjugate-sets {level=1}
1. Cho $h$ là một phép đồng phôi với $h \circ f = g \circ h$ và $f(p) = p$. Chứng minh rằng $h$ biến $W^s(p)$ đối với $f$ lên $W^s(h(p))$ đối với $g$, và biến $W^u(p)$ lên $W^u(h(p))$.
2. Cho $f(x, y) = (2x, \, \frac12 y + x^2)$. Tìm một số $c$ sao cho $h(x, y) = (x, \, y - c x^2)$ thỏa $h \circ f = A \circ h$ với $A = \operatorname{diag}(2, \frac12)$.
3. Suy ra tập ổn định và tập không ổn định của $0$ đối với $f$.
:::

::: exercise exr:stm-henon-tangents {level=1}
Với ánh xạ Hénon $H(x, y) = (1 - 1.4 x^2 + y, \, 0.3 x)$ và điểm bất động $p_+$ của nó, tìm các vectơ riêng của $DH(p_+)$, và cho phương trình của các tiếp tuyến của $W^s(p_+)$ và $W^u(p_+)$ tại $p_+$. Đường nào trong hai đường dốc hơn?
:::

::: exercise exr:stm-flow-sets {level=1}
Với hệ $x' = -x$, $y' = y + x^2$, tìm một số $c$ sao cho đường cong $y = c x^2$ bất biến. Chứng minh rằng nó là đa tạp ổn định của $0$ và đa tạp không ổn định là trục $y$.
:::

::: exercise exr:stm-cone-check {level=1}
Với $\gamma > 0$, cho $C^u_\gamma = \{ (v_u, v_s) : |v_s| \le \gamma |v_u| \}$.

1. Chứng minh rằng $A = \operatorname{diag}(3, \frac12)$ biến $C^u_1$ vào $C^u_{1/6}$, và nó kéo giãn mọi vectơ của $C^u_1$ theo hệ số ít nhất $\frac{3}{\sqrt2}$ trong chuẩn Euclid.
2. Tìm $\gamma'$ nhỏ nhất sao cho ma trận có các hàng $(3, 0.1)$ và $(0.1, \frac12)$ biến $C^u_1$ vào $C^u_{\gamma'}$, với chuẩn $\max(|v_u|, |v_s|)$.
:::

::: exercise exr:stm-invariance-maps {level=2}
1. Với $f(x, y) = (2x, \, \frac12 y + x^3)$, viết phương trình bất biến cho một đa tạp không ổn định dạng $y = \sigma(x)$, tìm một nghiệm $\sigma(x) = c x^3$, và kiểm tra rằng nó là toàn bộ tập không ổn định.
2. Với $f(x, y) = (2x + y^2, \, \frac12 y)$, chứng minh rằng trục $x$ bất biến, và tìm đa tạp ổn định dưới dạng $x = \tau(y)$.
:::

::: exercise exr:stm-linear-graph-transform {level=2}
Cho $A$ là ma trận có các hàng $(2, 0)$ và $(1, \frac12)$.

1. Chứng minh rằng $A$ biến đường thẳng $y = s x$ lên đường thẳng $y = s' x$ với $s' = \frac12 + \frac14 s$.
2. Tìm giới hạn của các hệ số góc $s_k$ của $A^k$ áp dụng cho trục $x$, và tốc độ hội tụ của chúng. Bạn đã tìm được vectơ riêng nào của $A$, và tốc độ liên hệ thế nào với các giá trị riêng?
:::

::: exercise exr:stm-perron-flow {level=2}
Với hệ của @exr:stm-flow-sets, viết phương trình @eq:stm-perron-flow cho một nghiệm $(x(t), y(t))$ xuất phát tại $(\xi, y_0)$ và bị chặn với $t \ge 0$. Giải nó, và tìm lại đa tạp ổn định.
:::

::: exercise exr:stm-twisted {level=2}
Cho $J$ là phép quay một góc $\frac\pi2$, $R(\phi)$ là phép quay một góc $\phi$ và $S(\theta)$ là phép phản xạ có các hàng $(\cos\theta, \sin\theta)$ và $(\sin\theta, -\cos\theta)$.

1. Chứng minh rằng $R(-\phi) \, S(\theta) \, R(\phi) = S(\theta - 2\phi)$ và $R(\phi)$ giao hoán với $J$.
2. Chứng minh rằng tọa độ $(\tilde u, \tilde z) = R(-\theta/2)(u, z)$ biến @eq:stm-twisted thành $\tilde u' = -0.2 \tilde u$, $\tilde z' = 0.1 \tilde z$.
3. Thay $\frac12 J$ bởi $J$ và $S(\theta)$ bởi $S(2\theta)$ trong @eq:stm-twisted. Chứng minh rằng khi đó các nhân tử của chu trình dương và các đa tạp của nó là hình vành khăn.
:::

::: exercise exr:stm-nonhyperbolic {level=2}
Với hệ $x' = x^2$, $y' = -y$, tìm tập ổn định của điểm cân bằng $0$, và chứng minh rằng nó không phải là một đa tạp. Giả thiết nào của @thm:stm-stable-manifold-flows không thỏa?
:::

::: exercise exr:stm-pendulum-heteroclinic {level=2}
Con lắc $\theta'' + \sin\theta = 0$ có các điểm yên ngựa tại $(\pm\pi, 0)$ trong mặt phẳng $(\theta, \theta')$.

1. Chứng minh rằng $\theta(t) = 4 \arctan e^t - \pi$ là một nghiệm, rằng $\theta'(t) = 2 \operatorname{sech} t$, và nghiệm dần tới $-\pi$ khi $t \to -\infty$ và tới $\pi$ khi $t \to \infty$.
2. Suy ra rằng $(0, 2)$ là một điểm dị luân của con lắc trong mặt phẳng, và là một điểm đồng luân của con lắc trên hình trụ, nơi $\theta$ được lấy theo môđulô $2\pi$.
:::

::: exercise exr:stm-center-family {level=2}
Cho $x' = a x^3 + x y$, $y' = -y + x^2$, với một tham số thực $a$.

1. Tìm đa tạp tâm $y = h(x)$ tới các số hạng bậc $4$, và phương trình thu gọn tới các số hạng bậc $5$.
2. Với những $a$ nào thì gốc tọa độ ổn định tiệm cận, và với những giá trị nào thì nó không ổn định?
3. Với $a = -1$, chứng minh rằng parabol $y = x^2$ gồm các điểm cân bằng. Gốc tọa độ có ổn định không?
:::

::: exercise exr:stm-pendulum-melnikov {level=3}
Xét con lắc bị cưỡng bức $\theta'' + \sin\theta = \varepsilon (\gamma \cos t - \delta \theta')$ với $\gamma, \delta \ge 0$, một nhiễu của hệ Hamilton với $H(\theta, y) = \frac12 y^2 - \cos\theta$.

1. Dùng nghiệm của @exr:stm-pendulum-heteroclinic và @thm:stm-melnikov để chứng minh rằng $M(t_0) = -8\delta + 2\pi\gamma \operatorname{sech}\frac\pi2 \cos t_0$. Bạn có thể dùng $\int_{\mathbb{R}} \operatorname{sech} t \cos t \, dt = \pi \operatorname{sech}\frac\pi2$.
2. Suy ra rằng với $\delta = 0$ và mọi $\gamma > 0$, các đa tạp cắt nhau một cách hoành với $\varepsilon > 0$ nhỏ.
3. Tìm ngưỡng của $\gamma/\delta$ mà trên đó $M$ có không điểm đơn.
:::

::: exercise exr:stm-duffing-frequency {level=3}
Trong @ex:stm-duffing, ngưỡng @eq:stm-duffing-threshold phụ thuộc vào tần số $\omega$ của lực.

1. Chứng minh rằng ngưỡng dần tới $\infty$ khi $\omega \to 0$ và khi $\omega \to \infty$, và giải thích vì sao một lực chậm và một lực nhanh đều có ít tác dụng.
2. Chứng minh rằng ngưỡng nhỏ nhất tại nơi $x \tanh x = 1$ với $x = \pi\omega/2$, và tính $\omega$ này cùng ngưỡng nhỏ nhất.
:::

::: exercise exr:stm-compute-henon {level=2 compute=true}
Với ánh xạ Hénon với $a = 1.4$ và $b = 0.3$, dùng @alg:stm-unstable, với gói `manifold` hoặc chương trình của riêng bạn, để tính cả hai nhánh của $W^u(p_+)$, với $s_0 = \pm 10^{-4}$, $h = 0.002$ và $10$ mảnh.

1. Báo cáo số điểm và độ dài của mỗi nhánh. Độ dài tăng theo hệ số nào từ một mảnh sang mảnh tiếp theo, và vì sao?
2. Lặp quỹ đạo của $(0, 0)$ $1000$ lần, rồi lấy $2000$ điểm tiếp theo. Mỗi điểm cách đường cong đã tính bao xa?
3. Điều gì hỏng nếu bạn chạy thuật toán với $f$ thay cho $f \circ f$?
:::

::: exercise exr:stm-lean {level=2 lean=true}
Định nghĩa ánh xạ @eq:stm-parabola-map trong Lean trên `ℝ × ℝ`. Chứng minh rằng $w(x, y) = y - x^2$ thỏa $w \circ f = 2w$ bằng `ring`, suy ra rằng parabol $y = x^2$ bất biến, và chứng minh $w(f^k(p)) = 2^k w(p)$ cho các phép lặp `f^[k]` bằng quy nạp theo $k$.
:::

::: exercise exr:stm-hadamard {level=4 source=hadamard1901}
Ghi chú của Hadamard [@hadamard1901] dựng các đường cong bất biến của một điểm yên ngựa của một ánh xạ của mặt phẳng.

1. Nêu các giả thiết Hadamard đặt lên ánh xạ, và so sánh chúng với các giả thiết của @thm:stm-unstable-manifold.
2. Tìm bước ông lặp một đường cong, và giải thích vì sao đó là biến đổi đồ thị của @def:stm-graph-transform.
3. Hadamard cũng xét các mặt trong số chiều cao hơn. Ông nói gì về chúng, và phần nào của chương này chứng minh điều đó?
:::

::: exercise exr:stm-perron-paper {level=4 source=perron1929}
Bài báo của Perron [@perron1929] nghiên cứu các nghiệm của $x' = Bx + g(t, x)$ dần tới $0$.

1. Nêu định lý chính của ông về các nghiệm này: các giả thiết về $B$ và về $g$, và số chiều của họ các nghiệm dần tới $0$.
2. Tìm phương trình tích phân mà ông giải, và so sánh nó với @eq:stm-perron-flow.
3. Perron cho phép $g$ phụ thuộc vào $t$. Bước nào của chứng minh @thm:stm-stable-manifold-flows vẫn đúng khi $g$ phụ thuộc vào $t$, và kết luận trở thành gì?
:::
