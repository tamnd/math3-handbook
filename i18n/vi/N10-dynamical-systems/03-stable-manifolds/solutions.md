---
title: Lời giải
source: content/N10-dynamical-systems/03-stable-manifolds/solutions.md
source_hash: "420df1cc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stm-stable-sets
1. Từ $(2, 4)$: $(1, 1)$, $(\frac12, \frac14)$, $(\frac14, \frac1{16})$, với $y - x^2 = 0$ suốt quỹ đạo. Từ $(2, 3)$: $(1, -1)$, $(\frac12, -\frac{15}4)$, $(\frac14, -\frac{127}{16})$, với $y - x^2 = -1, -2, -4, -8$.
2. Một điểm hút $p$ có một lân cận $U$ mà mọi điểm của nó dần tới $p$ (@prop:hgr-sink). Một điểm nằm trong $W^s(p)$ khi và chỉ khi một $f^k(x)$ nào đó nằm trong $U$, nên $W^s(p) = \bigcup_k f^{-k}(U)$, một hợp của các tập mở.
3. $f'(x) = \frac12 + \frac32 x^2 > 0$ và $f(x) \to \pm\infty$ khi $x \to \pm\infty$, nên $f$ là một vi phôi. Các điểm bất động của nó là nghiệm của $x^3 = x$: đó là $0$, một điểm hút với $f'(0) = \frac12$, và $\pm 1$, các điểm đẩy với $f'(\pm 1) = 2$. Vì $f(x) - x = \frac12 x(x^2 - 1)$, các quỹ đạo trong $(0, 1)$ giảm về $0$ và các quỹ đạo trong $(1, \infty)$ tăng ra $\infty$, và đối xứng với $x$ âm. Vậy $W^s(0) = (-1, 1)$, $W^u(1) = (0, \infty)$ và $W^u(-1) = (-\infty, 0)$.
:::

::: answer chk:stm-graph-transform
1. Điểm $ma + a$, với $ma \in E^s$ và $a \in E^u$, đi tới $\frac m2 a + 2a$, tức là $\frac m4 c + c$ với $c = 2a$. Vậy $\Gamma\sigma(c) = \frac m4 c$, và các phép lặp là $\frac{m}{4^k} c$; các đồ thị hội tụ tới $E^u$.
2. Với chuẩn cực đại, $\lVert v \rVert = \max(\lVert v_s \rVert, \lVert v_u \rVert)$, và $\lVert v_s \rVert \le \lVert v_u \rVert$ trong $C^u$.
3. $\sigma_1(x) = -\frac x8 + \frac78 x^2$ và $\sigma_2(x) = -\frac{x}{32} + \frac{63}{64} x^2$. Theo quy nạp $\sigma_k(x) = -\frac{x}{2 \cdot 4^k} + (1 - 8^{-k}) x^2$, và dãy này dần tới $x^2$ đều trên các tập bị chặn.
:::

::: answer chk:stm-smoothness
1. $A$ biến điểm $a + Pa$ thành $A_u a + A_s P a$, tức là $c + A_s P A_u^{-1} c$ với $c = A_u a$. Vậy $A_* P = A_s P A_u^{-1}$ và $(A_*)^j P = A_s^j P A_u^{-j}$, có chuẩn không quá $\lambda^{2j} \lVert P \rVert$.
2. Nếu $\mu < 0$, điểm $f(a)$ nằm ở phía bên kia của $p$ so với $a$, và đoạn thẳng từ $a$ tới $f(a)$ đi qua gần $p$, cắt ngang $E^s$. Ánh xạ $f \circ f$ có giá trị riêng $\mu^2 > 1$ theo cùng hướng đó và giữ mỗi nhánh ở phía của nó.
3. Parabol có hệ số góc $2x = 0$ tại $0$, nên nó tiếp xúc với trục $x$, là $E^s$ đối với đạo hàm $\operatorname{diag}(\frac12, 2)$. Đa tạp không ổn định toàn cục là trục $y$, theo @prop:stm-parabola.
:::

::: answer chk:stm-perron
1. Phần không ổn định của $x_{k+1} = A x_k + F(x_k)$ cho $(x_k)_u = A_u^{-1} (x_{k+1})_u - A_u^{-1} F_u(x_k)$. Áp dụng điều này một lần nữa cho $(x_{k+1})_u$,
$$ (x_k)_u = A_u^{-2} (x_{k+2})_u - A_u^{-2} F_u(x_{k+1}) - A_u^{-1} F_u(x_k) . $$
Sau $m$ bước, số hạng thứ nhất là $A_u^{-m} (x_{k+m})_u$, dần tới $0$ với một quỹ đạo bị chặn, và tổng trở thành số hạng cuối của @eq:stm-sum.
2. Ở đây $A_s = \frac12$, $A_u = 2$, $F_s = 0$ và $F_u(x, y) = x^2$. Vậy $x_k = \xi / 2^k$ và $y_k = -\sum_{j \ge 0} 2^{-(j+1)} \xi^2 4^{-(k+j)} = -\frac47 \xi^2 4^{-k}$. Tập ổn định là parabol $y = -\frac47 x^2$, và các quỹ đạo trên nó thỏa $y_k = -\frac47 x_k^2$.
3. Nếu $(x_{k+m})_u$ không bị chặn, $A_u^{-m} (x_{k+m})_u$ không nhất thiết dần tới $0$, và bước bỏ đi số hạng đó bị hỏng. Thật vậy, tổng trong @eq:stm-sum có thể phân kỳ.
:::

::: answer chk:stm-periodic-orbits
1. $W^s(\Gamma)$ là mặt phẳng $z = 0$ bỏ đi gốc tọa độ, nơi $r \to 1$ và $z$ luôn bằng $0$. $W^u(\Gamma)$ là hình trụ $r = 1$, nơi $z = z_0 e^{0.1 t} \to 0$ khi $t \to -\infty$. Vì $\theta' = 1$ không phụ thuộc vào $r$, điểm $(r, \theta, 0)$ có pha tiệm cận $(1, \theta, 0)$.
2. Không. Theo @thm:dep-liouville, tích của hai nhân tử không tầm thường là $\exp \int_0^T \operatorname{div} F > 0$, nên chúng cùng dấu. Cả hai đa tạp là hình vành khăn khi các nhân tử dương và là dải Möbius khi chúng âm.
3. Ánh xạ Poincaré là tuyến tính, nên điểm cắt là $(-e^{-0.4\pi} \cdot 0.1, \, -e^{0.2\pi} \cdot 0.1) = (-0.02846, -0.18745)$ trong tọa độ $(u, z)$.
:::

::: answer chk:stm-homoclinic
1. Đa tạp ổn định và đa tạp không ổn định của một điểm yên ngựa của một dòng phẳng là các quỹ đạo. Nếu chúng gặp nhau tại một điểm, quỹ đạo qua điểm đó nằm trong cả hai, và cả hai đường cong tiếp xúc với trường vectơ tại đó. Các tiếp tuyến của chúng trùng nhau, nên chúng không sinh ra mặt phẳng.
2. Với $u = \tanh t$, $du = \operatorname{sech}^2 t \, dt$, và tích phân bằng $\int_{-1}^1 u^2 \, du = \frac23$.
3. $\gamma / \delta > \frac{4 \cosh \pi}{3\sqrt2 \, \pi \cdot 2} = 1.7394$.
:::

::: answer chk:stm-center
1. Các giá trị riêng là $-1$ và $0$, nên $E^c$ là trục $y$. Thay $x = h(y) = c y^2 + d y^4 + \cdots$ vào $h'(y) y^3 = -h(y) + y^2$: hệ số của $y^2$ cho $c = 1$, và hệ số của $y^4$ cho $2c = -d$. Vậy $h(y) = y^2 - 2y^4 + \cdots$, và phương trình thu gọn $y' = y^3$ cho thấy gốc tọa độ không ổn định.
2. Trên $x > 0$, các đường cong $y = C e^{1/x}$ mang các nghiệm không bị chặn khi $x \to 0^+$ trừ khi $C = 0$. Theo tính bất biến địa phương theo chiều ngược thời gian, một đa tạp tâm trên một khoảng nhỏ $(0, x_0]$ chứa cung của một đường cong như vậy qua mỗi điểm của nó. Nó cũng là đồ thị của một hàm dần tới $0$ tại $0$. Vậy $C = 0$.
3. Có. $E^u = 0$, và phương trình thu gọn $x' = x^2$ có $0$ không ổn định, vì các nghiệm với $x > 0$ rời xa. Vậy gốc tọa độ không ổn định.
:::

## Bài tập

::: solution exr:stm-linear-sets
Với $\operatorname{diag}(3, \frac13)$, $W^u(0)$ là trục $x$ và $W^s(0)$ là trục $y$. Ma trận thứ hai có các giá trị riêng $\frac{3 \pm \sqrt5}{2}$, tức là $2.618$ và $0.382$, với các vectơ riêng $(1, \frac{\sqrt5 - 1}{2})$ và $(1, -\frac{1 + \sqrt5}{2})$. $W^u(0)$ là đường thẳng qua vectơ thứ nhất và $W^s(0)$ là đường thẳng qua vectơ thứ hai. Ma trận thứ ba là một điểm hút: $W^s(0) = \mathbb{R}^2$ và $W^u(0) = \{ 0 \}$.
:::

::: solution exr:stm-conjugate-sets
1. Nếu $f^k(x) \to p$ thì $g^k(h(x)) = h(f^k(x)) \to h(p)$ theo tính liên tục của $h$. Chiều ngược lại dùng $h^{-1}$, ánh xạ này liên hợp $g$ với $f$. Kết quả cho các tập không ổn định suy ra từ $h \circ f^{-1} = g^{-1} \circ h$.
2. $h(f(x, y)) = (2x, \, \frac12 y + x^2 - 4c x^2)$ và $A h(x, y) = (2x, \, \frac12 y - \frac c2 x^2)$. Chúng bằng nhau khi $1 - 4c = -\frac c2$, tức là $c = \frac27$.
3. Với $A$, $W^s(0)$ là trục $y$ và $W^u(0)$ là trục $x$. Các tạo ảnh của chúng dưới $h$ là $W^s(0) = \{ x = 0 \}$ và $W^u(0) = \{ y = \frac27 x^2 \}$.
:::

::: solution exr:stm-henon-tangents
$DH(p_+)$ có các hàng $(-2.8 \cdot 0.6314, 1) = (-1.7678, 1)$ và $(0.3, 0)$, với các giá trị riêng $\lambda_u = -1.9237$ và $\lambda_s = 0.1559$. Từ hàng thứ hai, một vectơ riêng ứng với $\lambda$ là $(1, 0.3 / \lambda)$: $(1, -0.1559)$ ứng với $\lambda_u$ và $(1, 1.9237)$ ứng với $\lambda_s$. Vì $\lambda_u \lambda_s = -0.3$, hai hệ số góc là $-\lambda_s$ và $-\lambda_u$. Các tiếp tuyến tại $p_+ = (0.6314, 0.1894)$ là
$$ W^u : \ y - 0.1894 = -0.1559 \, (x - 0.6314) , \qquad W^s : \ y - 0.1894 = 1.9237 \, (x - 0.6314) , $$
và đường ổn định là đường dốc hơn.
:::

::: solution exr:stm-flow-sets
Trên $y = c x^2$, $y' = 2c x x' = -2c x^2$, trong khi hệ đòi hỏi $y' = y + x^2 = (c + 1) x^2$. Vậy $c = -\frac13$. Cho $w = y + \frac13 x^2$. Khi đó $w' = y + x^2 - \frac23 x^2 = w$, nên $w = w_0 e^t$. Một nghiệm dần tới $0$ chỉ khi $w_0 = 0$, và trên $w = 0$ ta có $x = \xi e^{-t} \to 0$ và $y = -\frac13 x^2 \to 0$. Vậy $W^s(0)$ là parabol $y = -\frac13 x^2$. Theo chiều ngược, $x = \xi e^{-t}$ không bị chặn trừ khi $\xi = 0$, và trên trục $y$ thì $y = y_0 e^t \to 0$ khi $t \to -\infty$. Vậy $W^u(0)$ là trục $y$.
:::

::: solution exr:stm-cone-check
1. $A(v_u, v_s) = (3 v_u, \frac12 v_s)$ và $|\frac12 v_s| \le \frac12 |v_u| = \frac16 |3 v_u|$. Trong chuẩn Euclid, $|Av|^2 \ge 9 v_u^2$ và $|v|^2 = v_u^2 + v_s^2 \le 2 v_u^2$, nên $|Av| \ge \frac{3}{\sqrt2} |v|$.
2. Ảnh của $(v_u, v_s)$ là $(3v_u + 0.1 v_s, \, 0.1 v_u + 0.5 v_s)$. Với $t = v_s / v_u \in [-1, 1]$, tỉ số của hai phần là $|0.1 + 0.5t| / |3 + 0.1t|$, lớn nhất tại $t = 1$. Vậy $\gamma' = \frac{0.6}{3.1} = \frac{6}{31} = 0.1935$.
:::

::: solution exr:stm-invariance-maps
1. Đồ thị bất biến khi $f(x, \sigma(x)) = (2x, \frac12 \sigma(x) + x^3)$ nằm trên nó, tức là $\sigma(2x) = \frac12 \sigma(x) + x^3$. Với $\sigma = c x^3$ điều này thành $8c = \frac c2 + 1$, nên $c = \frac{2}{15}$. Cho $w = y - \frac{2}{15} x^3$. Khi đó $w \circ f = \frac12 y + x^3 - \frac{16}{15} x^3 = \frac12 w$, nên $w(f^{-k}(z)) = 2^k w(z)$, và một quỹ đạo lùi dần tới $0$ chỉ khi $w = 0$. Trên $w = 0$, quỹ đạo lùi là $(x / 2^k, \frac{2}{15} x^3 / 8^k) \to 0$. Vậy tập không ổn định là đường cong $y = \frac{2}{15} x^3$.
2. $f(x, 0) = (2x, 0)$, nên trục $x$ bất biến, và nó là đa tạp không ổn định. Một đường cong $x = \tau(y)$ bất biến khi $\tau(\frac12 y) = 2\tau(y) + y^2$. Với $\tau = c y^2$ điều này thành $\frac c4 = 2c + 1$, nên $c = -\frac47$, và đa tạp ổn định là $x = -\frac47 y^2$.
:::

::: solution exr:stm-linear-graph-transform
1. $A(x, sx) = (2x, \, x + \frac s2 x)$, điểm này nằm trên đường thẳng có hệ số góc $\frac{1 + s/2}{2} = \frac12 + \frac s4$.
2. Ánh xạ $s \mapsto \frac12 + \frac s4$ là một ánh xạ co với điểm bất động $\frac23$, nên $s_k = \frac23 (1 - 4^{-k})$ khi xuất phát từ $s_0 = 0$, và $s_k - \frac23 = -\frac23 \cdot 4^{-k}$. Đường thẳng $y = \frac23 x$ được sinh bởi $(3, 2)$, vectơ riêng của $A$ ứng với giá trị riêng $2$: $A(3, 2) = (6, 4)$. Tốc độ $\frac14$ là tỉ số $\frac{1/2}{2}$ của giá trị riêng ổn định với giá trị riêng không ổn định.
:::

::: solution exr:stm-perron-flow
Ở đây $B = \operatorname{diag}(-1, 1)$, $G_s = 0$ và $G_u(x, y) = x^2$. Phương trình là
$$ x(t) = e^{-t} \xi , \qquad y(t) = -\int_t^\infty e^{t - \tau} x(\tau)^2 \, d\tau . $$
Với $x(\tau) = \xi e^{-\tau}$, tích phân bằng $\xi^2 e^t \int_t^\infty e^{-3\tau} \, d\tau = \frac13 \xi^2 e^{-2t}$, nên $y(t) = -\frac13 \xi^2 e^{-2t} = -\frac13 x(t)^2$. Tại $t = 0$, các nghiệm bị chặn xuất phát trên $y = -\frac13 x^2$, như trong @exr:stm-flow-sets.
:::

::: solution exr:stm-twisted
1. Phép phản xạ $S(\theta)$ bằng $R(\theta) S(0)$, và $S(0) R(\phi) = R(-\phi) S(0)$. Vậy $R(-\phi) S(\theta) R(\phi) = R(\theta - \phi) R(-\phi) S(0) = S(\theta - 2\phi)$. Các phép quay giao hoán với nhau, và $J = R(\frac\pi2)$.
2. Viết $w = (u, z)$, $\tilde w = R(-\theta/2) w$ và $M(\theta)$ cho ma trận của @eq:stm-twisted. Vì $\theta' = 1$, $\frac{d}{dt} R(\theta/2) = \frac12 J R(\theta/2)$, nên $w' = \frac12 J w + R(\theta/2) \tilde w'$. Do đó
$$ \tilde w' = R(-\tfrac\theta2) M(\theta) R(\tfrac\theta2) \tilde w - \tfrac12 J \tilde w = \big( -0.05 \, I - 0.15 \, S(0) \big) \tilde w , $$
theo phần 1, và $S(0) = \operatorname{diag}(1, -1)$ cho $\tilde u' = -0.2 \tilde u$ và $\tilde z' = 0.1 \tilde z$.
3. Cùng phép tính với $\tilde w = R(-\theta) w$ cho cùng hệ chéo. Sau một vòng $R(2\pi) = I$, nên ánh xạ Poincaré là $(u, z) \mapsto (e^{-0.4\pi} u, e^{0.2\pi} z)$, với các nhân tử dương $0.2846$ và $1.8745$. Đa tạp ổn định là tập nơi $\tilde z = 0$, đường thẳng theo hướng $(\cos\theta, \sin\theta)$ trong nửa mặt phẳng tại góc $\theta$. Nó quay trọn một vòng khi $\theta$ đi hết một vòng, nên nó khép lại thành một hình vành khăn, và đa tạp không ổn định cũng vậy.
:::

::: solution exr:stm-nonhyperbolic
Với $x_0 < 0$, $x(t) = x_0 / (1 - x_0 t)$ dần tới $0$ khi $t \to \infty$, và $y(t) = y_0 e^{-t} \to 0$. Với $x_0 > 0$, $x(t)$ bùng nổ tại $t = 1/x_0$. Với $x_0 = 0$, nghiệm dần tới $0$. Vậy $W^s(0)$ là nửa mặt phẳng đóng $x \le 0$. Không có lân cận nào của $0$ trong nó đồng phôi với một khoảng mở hay một đĩa mở, nên nó không phải là một đa tạp gần $0$. Các giá trị riêng của đạo hàm tại $0$ là $0$ và $-1$, nên điểm cân bằng không hyperbolic, trong khi @thm:stm-stable-manifold-flows giả thiết điều đó.
:::

::: solution exr:stm-pendulum-heteroclinic
1. $\frac{d}{dt} 4 \arctan e^t = \frac{4 e^t}{1 + e^{2t}} = 2 \operatorname{sech} t$. Với $\theta / 2 = 2 \arctan e^t - \frac\pi2$, $\cos\frac\theta2 = \sin(2 \arctan e^t) = \frac{2 e^t}{1 + e^{2t}} = \operatorname{sech} t$, nên $\theta' = 2 \cos\frac\theta2$. Lấy đạo hàm, $\theta'' = -\sin\frac\theta2 \, \theta' = -2 \sin\frac\theta2 \cos\frac\theta2 = -\sin\theta$. Khi $t \to -\infty$, $\arctan e^t \to 0$ và $\theta \to -\pi$; khi $t \to \infty$, $\arctan e^t \to \frac\pi2$ và $\theta \to \pi$.
2. Tại $t = 0$ nghiệm đi qua $(\theta, \theta') = (0, 2)$, nên điểm này nằm trong $W^u((-\pi, 0)) \cap W^s((\pi, 0))$, một điểm dị luân. Trên hình trụ, $-\pi$ và $\pi$ là cùng một điểm, và $(0, 2)$ là đồng luân với điểm đó.
:::

::: solution exr:stm-center-family
1. Thay $h(x) = x^2 + c x^4 + \cdots$ vào $h'(x) \big( a x^3 + x h(x) \big) = -h(x) + x^2$. Vế trái là $2(a + 1) x^4 + O(x^6)$ và vế phải là $-c x^4 + O(x^6)$, nên $c = -2(a + 1)$. Phương trình thu gọn là $x' = a x^3 + x h(x) = (a + 1) x^3 - 2(a + 1) x^5 + O(x^7)$.
2. Theo @thm:stm-center-manifold, gốc tọa độ ổn định tiệm cận khi $a < -1$ và không ổn định khi $a > -1$.
3. Với $a = -1$ và $y = x^2$, $x' = -x^3 + x^3 = 0$ và $y' = -x^2 + x^2 = 0$. Parabol là một đường cong gồm các điểm cân bằng và là một đa tạp tâm, và phương trình thu gọn là $x' = 0$, với phương trình này $0$ ổn định nhưng không ổn định tiệm cận. Theo @thm:stm-center-manifold, gốc tọa độ ổn định. Nó không ổn định tiệm cận, vì các điểm cân bằng $(x_0, x_0^2)$ đến gần nó tùy ý.
:::

::: solution exr:stm-pendulum-melnikov
1. Trường chưa bị nhiễu là $f = (y, -\sin\theta)$, nhiễu là $g = (0, \gamma\cos t - \delta y)$, và $f \wedge g = y \, (\gamma \cos t - \delta y)$. Dọc theo đường phân lưu trên $y = 2 \operatorname{sech} t$,
$$ M(t_0) = 2\gamma \int_{\mathbb{R}} \operatorname{sech} t \cos(t + t_0) \, dt - 4\delta \int_{\mathbb{R}} \operatorname{sech}^2 t \, dt = 2\pi\gamma \operatorname{sech}\tfrac\pi2 \cos t_0 - 8\delta , $$
vì phần chứa $\sin t$ là lẻ và $\int \operatorname{sech}^2 t \, dt = 2$.
2. Với $\delta = 0$, $M(t_0) = 2\pi\gamma \operatorname{sech}\frac\pi2 \cos t_0 = 2.5041 \, \gamma \cos t_0$ có các không điểm đơn $t_0 = \pm\frac\pi2$ với mọi $\gamma > 0$. Theo @thm:stm-melnikov, các đa tạp cắt nhau một cách hoành với $\varepsilon > 0$ nhỏ. Đường phân lưu dưới cho kết quả tương tự với dấu ngược lại.
3. $M$ có không điểm đơn khi $2\pi\gamma \operatorname{sech}\frac\pi2 > 8\delta$, tức là $\gamma / \delta > \frac{4 \cosh(\pi/2)}{\pi} = 3.1948$.
:::

::: solution exr:stm-duffing-frequency
1. Viết ngưỡng dưới dạng $R(\omega) = \frac{4}{3\sqrt2\,\pi} \cdot \frac{\cosh(\pi\omega/2)}{\omega}$. Khi $\omega \to 0$, thừa số $1/\omega$ bùng nổ, và khi $\omega \to \infty$, thừa số $\cosh(\pi\omega/2)$ tăng theo hàm mũ. Số hạng cưỡng bức của $M$ là $\int y_0(t) \cos\omega(t + t_0) \, dt$. Một lực chậm gần như không đổi trong lúc đi dọc vòng lặp. Vì $y_0$ là hàm lẻ, phần không đổi không sinh công tổng cộng: năng lượng nhận được trên đường đi ra được trả lại trên đường quay về. Một lực nhanh dao động nhiều lần trong lúc đi qua, và công của nó bị triệt tiêu khi lấy trung bình; với vòng lặp giải tích, tích phân nhỏ theo hàm mũ của $\omega$.
2. Với $x = \pi\omega/2$, $R$ là một hằng số nhân với $\cosh x / x$, có đạo hàm $(x \sinh x - \cosh x)/x^2$ triệt tiêu khi $x \tanh x = 1$. Phương pháp chia đôi cho $x = 1.1997$, nên $\omega = 2x/\pi = 0.7637$, và ngưỡng nhỏ nhất là $R = 0.7113$, thấp hơn một chút so với giá trị $0.7530$ tại $\omega = 1$.
:::

::: solution exr:stm-compute-henon
1. Một nhánh có $11311$ điểm và độ dài $15.58$, nhánh kia có $12082$ điểm và độ dài $16.34$. Sau $4$, $6$ và $8$ mảnh, một nhánh có các độ dài $0.0186$, $0.238$ và $2.48$, nên độ dài tăng theo hệ số khoảng $3.5$ mỗi mảnh. Mỗi mảnh là ảnh của mảnh trước dưới $f \circ f$, ánh xạ này kéo giãn đường cong gần $p_+$ theo hệ số $\mu^2 = 3.70$. Xa $p_+$, độ kéo giãn thay đổi dọc theo đường cong, và đường cong gấp lại.
2. Cả $2000$ điểm đều nằm trong phạm vi $0.011$ quanh các điểm đã tính của đường cong, $99.6$ phần trăm nằm trong phạm vi $0.01$, và khoảng cách trung bình là $0.0005$. Tập hút nằm dọc theo đa tạp không ổn định, như @fig:stm-opening cho thấy.
3. Vì $\mu < 0$, $f$ biến mỗi nhánh thành nhánh kia. Đoạn thẳng từ $a$ tới $f(a)$ chạy cắt ngang $p_+$, các ảnh của nó không nối thành một đường cong, và các mảnh nhảy qua lại giữa hai nhánh.
:::

::: solution exr:stm-lean
Ánh xạ biến $(x, y)$ thành $(\frac x2, 2y - \frac74 x^2)$, và $w \circ f = 2y - \frac74 x^2 - \frac14 x^2 = 2w$ là một đồng nhất thức đa thức, mà `ring` chứng minh sau khi mở định nghĩa. Nếu $w = 0$ thì $w \circ f = 0$, đó chính là tính bất biến của parabol. Với các phép lặp, `Function.iterate_succ_apply'` viết $f^{[k+1]}(p)$ thành $f(f^{[k]}(p))$, và giả thiết quy nạp hoàn tất bước này. Các tên Mathlib đã được đối chiếu với mã nguồn Mathlib; việc kiểm tra tệp bằng trình biên dịch vẫn còn phải làm.

```lean
import Mathlib

/-- The map f(x, y) = (x/2, 2y - 7x²/4) of the parabola example. -/
noncomputable def stmF (p : ℝ × ℝ) : ℝ × ℝ := (p.1 / 2, 2 * p.2 - 7 / 4 * p.1 ^ 2)

/-- The function w(x, y) = y - x² doubles along the map. -/
theorem stmF_doubles (p : ℝ × ℝ) :
    (stmF p).2 - (stmF p).1 ^ 2 = 2 * (p.2 - p.1 ^ 2) := by
  simp only [stmF]
  ring

/-- The parabola y = x² is invariant. -/
theorem stmF_parabola (p : ℝ × ℝ) (h : p.2 = p.1 ^ 2) :
    (stmF p).2 = (stmF p).1 ^ 2 := by
  have hw := stmF_doubles p
  rw [h, sub_self, mul_zero, sub_eq_zero] at hw
  exact hw

/-- Along an orbit, w(f^k(p)) = 2^k w(p). -/
theorem stmF_iterate (k : ℕ) (p : ℝ × ℝ) :
    (stmF^[k] p).2 - (stmF^[k] p).1 ^ 2 = 2 ^ k * (p.2 - p.1 ^ 2) := by
  induction k generalizing p with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply', stmF_doubles, ih, pow_succ]
    ring
```
:::

::: solution exr:stm-hadamard
1. Hadamard xét một phép biến đổi điểm của mặt phẳng gần một điểm bất động có các nhân tử là số thực, một nhân tử có môđun lớn hơn $1$ và một nhân tử có môđun nhỏ hơn $1$. Đây là một điểm yên ngựa của một ánh xạ khả vi. @thm:stm-unstable-manifold chỉ đòi hỏi một vi phôi $C^1$ và một điểm bất động hyperbolic, trong mọi số chiều.
2. Ông lấy một đường cong qua điểm bất động, tiếp xúc với hướng giãn, và áp dụng phép biến đổi lặp đi lặp lại; các ảnh liên tiếp hội tụ tới một đường cong bất biến. Đây là phép lặp $\sigma_{k+1} = \Gamma\sigma_k$ của @prop:stm-global-graph, với ảnh của một đồ thị được đọc như một đồ thị mới.
3. Ghi chú chỉ ra rằng cùng phương pháp đó cho các mặt bất biến trong số chiều cao hơn. @prop:stm-global-graph và @thm:stm-unstable-manifold chứng minh điều này trong $\mathbb{R}^n$, nơi các đồ thị là các ánh xạ từ $E^u$ vào $E^s$. Bạn đọc nên kiểm tra cách diễn đạt chính xác trong ghi chú.
:::

::: solution exr:stm-perron-paper
1. Perron nghiên cứu $x' = Bx + g(t, x)$ trong đó $g(t, x)$ nhỏ so với $\lVert x \rVert$ gần $0$, đều theo $t$. Nếu $B$ có $k$ giá trị riêng với phần thực âm và không có giá trị riêng nào trên trục ảo, các nghiệm dần tới $0$ tạo thành một họ có $k$ tham số, là các phần ổn định ban đầu.
2. Ông viết các nghiệm dưới dạng điểm bất động của một phương trình tích phân, phương trình này tích phân phần ổn định theo chiều tiến từ thời điểm ban đầu và phần không ổn định theo chiều lùi từ vô cùng. Đây là @eq:stm-perron-flow, và ông giải nó bằng phương pháp xấp xỉ liên tiếp.
3. Bước ánh xạ co của @thm:stm-stable-manifold-flows chỉ dùng một chặn cho hằng số Lipschitz của $G$ theo $z$, và đúng khi chặn này đúng đều theo $t$. Kết luận trở thành một tập ổn định phụ thuộc vào thời điểm ban đầu. Với mỗi $t_0$, các nghiệm xuất phát tại thời điểm $t_0$ và dần tới $0$ xuất phát trên đồ thị của một ánh xạ $\psi_{t_0}$ từ $E^s$ vào $E^u$. Bước tính trơn qua ánh xạ thời gian một cần một hệ ôtônôm.
:::
