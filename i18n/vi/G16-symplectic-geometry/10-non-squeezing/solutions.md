---
title: "Lời giải"
source: content/G16-symplectic-geometry/10-non-squeezing/solutions.md
source_hash: "9603ca7e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nsqz-opening
1. Lấy $(q_1, p_1, q_2, p_2) \mapsto (\frac13q_1, \frac13p_1, 3q_2, 3p_2)$. Định thức là $\frac19 \cdot 9 = 1$, và $|z_1| < 3$ trở thành $|\frac13z_1| < 1$. Trên ảnh, $q_2$ nhận mọi giá trị trong $(-9, 9)$, nên khoảng có độ dài $18$.
2. Nó kéo giãn $q_2$ và $p_2$. Trước ánh xạ, $\omega_0(v, w) = 1$. Ảnh của $v$ và $w$ là $\frac1{10}v$ và $\frac1{10}w$, và $\omega_0(\frac1{10}v, \frac1{10}w) = \frac1{100}$. Vậy ánh xạ không giữ nguyên $\omega_0$.
3. Lấy $H = -cq_1p_1$ với $c > 0$. Tại thời điểm $t$ ta có $|q_1| < e^{-ct}$ trên ảnh của hình cầu đơn vị. Với $ct \ge \log 10$, số này nhiều nhất là $\frac1{10}$.
:::

::: answer chk:nsqz-theorem
1. Có. Một điểm của $E(3, 7)$ có $\pi|z_1|^2 < 3 < \pi$, nên $E(3, 7) \subset Z(1)$, và phép bao hàm là một phép nhúng symplectic.
2. Định thức là $ab \cdot \frac1{ab} = 1$ với mọi $a, b \ne 0$, nên ánh xạ luôn giữ nguyên thể tích. Dạng $\omega_0$ trở thành $ab \, dq_1 \wedge dp_1 + \frac1{ab}dq_2 \wedge dp_2$. Vậy ánh xạ giữ nguyên $\omega_0$ khi và chỉ khi $ab = 1$.
3. Hình thứ nhất. Hình vuông có cạnh $1.4$ nằm trong một đĩa bán kính $.7\sqrt2 = .98995$, và diện tích của đĩa này nhỏ hơn $\pi$. Hình vuông thứ hai cần một đĩa bán kính $.95\sqrt2 = 1.34$, nên hệ quả không nói gì về nó.
4. Ánh xạ $(q_1, p_1, q_2, p_2) \mapsto (\frac15q_1, 5p_1, 5q_2, \frac15p_2)$ là symplectic. Trên hình cầu, $q_1^2 + p_2^2 < 25$, nên trên ảnh tổng này nhỏ hơn $1$.
:::

::: answer chk:nsqz-curves
1. Symplectic: $J'$ tương thích với $\Omega$ chỉ vì $\Psi^*\Omega = \omega_0$, và $\int v^*\omega_0 = \int u^*\Omega$ trên $\Sigma'$ vì cùng lý do đó. Đơn ánh: nếu không, ảnh của $J_0$ qua $\Psi$ không được xác định tốt, và $\Psi^{-1}$ trong định nghĩa của $v$ không tồn tại.
2. Ảnh của hình cầu đóng $|z| \le b$ bị chặn, nên nó đặt vừa vào một xuyến. Ảnh của toàn bộ hình cầu $B^{2n}(r)$ có thể không bị chặn. Và $b > r - \varepsilon$ cho một lân cận mở của $K$ mà trên đó $J'$ được xác định.
3. Có, mọi bước đều đúng. Kết quả chỉ là $\pi r^2 \le 2\pi R^2$. Vì vậy ta chọn mặt cầu nhỏ nhất có thể.
:::

::: answer chk:nsqz-periodic-orbits
1. Ở đây $g(u) = u^2$, và $u = \pi$. Tần số là $g'(\pi) = 2\pi$, nên chu kỳ nhỏ nhất là $\frac1{2\pi}$.
2. Ở bước cuối. Ánh xạ $\varphi^{-1}$ đưa các quỹ đạo của $H$ đến các quỹ đạo của $G$ với cùng thời gian chỉ nếu $\varphi$ là symplectic. Phép đổi tỉ lệ cũng phải giữ nguyên $\omega_0$.
3. Hàm $g$ bằng $m$ ở gần $0$ và bằng $0$ tại $u = \pi$. Theo định lý giá trị trung bình, $g'(u) = -m/\pi < -1$ với một $u$ nào đó trong $(0, \pi)$. Vì $g' = 0$ ở gần $0$, có một $u_1 > 0$ với $g'(u_1) = -1$. Đường tròn $\pi|z|^2 = u_1$ là một quỹ đạo có chu kỳ $1$.
:::

::: answer chk:nsqz-loops
1. Các hệ số là $x_0 = 3$, $x_1 = 2$ và $x_{-1} = 1$. Vậy $\int_x\lambda = \pi(4 - 1) = 3\pi$ và $\lVert x \rVert^2 = 9 + 2\pi(4 + 1) = 9 + 10\pi$.
2. Bình phương của $x$ là $e^{-4\pi it} + 2e^{-6\pi it} + e^{-8\pi it}$, nên vế trái là $1 + 4 + 1 = 6$. Vế phải là $(1 + 2)^2 = 9$.
3. Phương trình $ix' = P_N(2\pi x)$ nói rằng $2\pi kx_k = 2\pi x_k$ với mỗi $k$. Vậy $x_k = 0$ với $k \ne 1$, và $x = x_1e^{-2\pi it}$. Tác dụng là $\pi|x_1|^2 - \pi|x_1|^2 = 0$.
4. Có. Vòng $x(-t)$ nằm trong $E_N^+$ nếu $x \in E_N^-$. Nó có cùng tích phân của lũy thừa bậc bốn, và hệ số của nó với số $k$ là $x_{-k}$.
:::

::: answer chk:nsqz-extension
1. Phần 1 dùng $H \le m$. Phần 2 dùng $H \ge 0$, trong $K \le m$ trên $\{ q \le 1 \}$.
2. Không có vòng nào. Ở đó $K = (\pi + \varepsilon)|z|^2$, và các quỹ đạo có tần số $1 + \frac\varepsilon\pi$, số này nằm giữa $1$ và $2$ và không phải là số nguyên.
3. Điểm $se$ với $s = \sqrt{S_0}$ nằm trong $\Sigma_N$ và trong $\Gamma_N$, và $\Phi \ge \beta > 0$ trên $\Gamma_N$. Ở gần $0$, số hạng $\pi s^2$ lớn hơn $\int K(se)$.
4. Ở đây $C = 4 + 2\pi = 10.283$ và $\beta = \pi^2/(4C) = .240$. Nhưng $\delta = 1$ không thể xảy ra. Khi đó $H = m$ trên $\{ |z| < 1 \}$, và theo tính liên tục $H(1, 0, \dots, 0) = m$. Điểm này không nằm trong $Z(1)$, nên $H = 0$ tại đó.
:::

::: answer chk:nsqz-linking
1. Dọc theo dòng của $-\nabla\Phi_N$ hàm này giảm, nên các điểm của $\partial\Sigma_N$ ở lại nơi mà $\Phi \le 0$ và không bao giờ đến được $\Gamma_N$. Dọc theo $+\nabla\Phi_N$ hàm này tăng, và các điểm đó có thể đến được mặt cầu này.
2. Với $j = 1$ và $k = 2$, số này sẽ là $2\pi \cdot 2 - 2 \cdot 2\pi = 0$. Khi đó $\kappa = 0$. Mọi vòng $ae^{-4\pi it}$ trong tọa độ thứ nhất là nghiệm của phương trình tuyến tính, nên các điểm tới hạn có thể lớn tùy ý.
3. Có. Trên dải này $e^{-s} \ge \frac12 + y^2 \ge \frac12$, nên đạo hàm theo $s$ có độ lớn ít nhất là $\frac12$. Dòng của $-\nabla\Phi$ đưa mỗi điểm ra khỏi dải sau một thời gian nhiều nhất là $2$.
4. Ta có $\dim V = 2nN + 2n + 1 = 12 + 4 + 1 = 17$. Vậy $S$ có số chiều $16$.
:::

::: answer chk:nsqz-limit
1. Cận cuối cùng, $|x_N(t) - x_N(s)| \le B_1|t - s|^{1/2}$. Cùng một $B_1$ dùng được cho mọi $N$.
2. Tích phân $\int_x\lambda$ chứa đạo hàm $x'$, và sự hội tụ đều không nói gì về các đạo hàm. Các vòng nhỏ $\frac1{\sqrt k}e^{-2\pi ikt}$ tiến tới $0$ một cách đều, và các tích phân của chúng đều là $\pi$. Phương trình thay $ix_N'$ bằng $P_Ng_N$, và dãy này hội tụ.
3. Ở bước cuối. Vì $\Phi(x_N) \ge \beta$ với mọi $N$, ta được $\Phi(x) \ge \beta > 0$, và @cor:nsqz-enough loại trừ các vòng hằng và các vòng ở bên ngoài. Nếu không có cận này, giới hạn có thể là một vòng hằng.
:::

::: answer chk:nsqz-packing
1. Không, vì $.64 + .49 = 1.13 > 1$. Cận theo thể tích không loại trừ điều đó, vì $.8^4 + .7^4 = .4096 + .2401 = .6497 < 1$.
2. $6 \cdot (\frac25)^2 = \frac{24}{25}$.
3. Chúng thỏa mãn $r^2 \le \frac12$, nên chúng lấp đầy nhiều nhất tỉ lệ $2^{1 - n}$ của thể tích. Số này tiến tới $0$.
:::

## Bài tập

::: solution exr:nsqz-diagonal
Định thức là $a^2b^2$, nên $b = \frac1a$. Các số $|z_1|$ trên ảnh chạy trên $[0, a)$, nên điều kiện là $a \le \varepsilon$. Ảnh là một ellipsoid với các bán trục $a, a, \frac1a, \frac1a$. Trục dài nhất có độ dài $\frac2a \ge \frac2\varepsilon$. Ánh xạ kéo lùi $\omega_0$ về $a^2 \, dq_1 \wedge dp_1 + b^2 \, dq_2 \wedge dp_2$. Vậy nó chỉ symplectic khi $a = b = 1$, và ánh xạ này không nén.
:::

::: solution exr:nsqz-sharp
Hình chiếu của $B(c, r)$ lên mặt phẳng $z_1$ là đĩa có tâm $c_1$ và bán kính $r$. Giá trị lớn nhất của $|z_1|$ trên đĩa đóng là $|c_1| + r$. Vậy đĩa mở nằm trong $\{ |z_1| < R \}$ khi và chỉ khi $|c_1| + r \le R$.
:::

::: solution exr:nsqz-action
Theo @eq:nsqz-quadratic-part, $\int_x\lambda = \pi ka^2$. Chuẩn là $\lVert x \rVert = a\sqrt{2\pi|k|}$ với $k \ne 0$ và $a$ với $k = 0$. Vì $|x(t)| = a$, ta được $\Phi(x) = \pi(k - 1)a^2$. Phương trình $x' = -i\nabla K(x) = -2\pi ix$ đúng khi và chỉ khi $k = 1$. Với $k \ne 0$, chu kỳ nhỏ nhất là $1/|k|$. Với $k = 0$, vòng là hằng.
:::

::: solution exr:nsqz-strip
Lấy $(q, p) \mapsto (cq, p/c)$ với $c = \varepsilon/r$. Ảnh là phần trong của một hình elip với các bán trục $\varepsilon$ và $r^2/\varepsilon$ và có diện tích $\pi r^2$. Định lý nói về một hình trụ dựng trên một đĩa, và với $n = 1$ đây là đĩa $\{ |z| < R \}$. Dải không phải là một tập như vậy, và diện tích của nó là vô hạn.
:::

::: solution exr:nsqz-ellipsoid
Cho $c = \min(a, b)$, và cho $r$ thỏa mãn $\pi r^2 = c$. Nếu $|z| < r$, thì $\frac{\pi|z_1|^2}a + \frac{\pi|z_2|^2}b \le \frac{\pi|z|^2}c < 1$, nên $B^4(r) \subseteq E(a, b)$. Một phép nhúng của $E(a, b)$ vào $Z(1)$ cho một phép nhúng của $B^4(r)$, và do đó $r \le 1$ và $c \le \pi$.

Bây giờ cho $c \le \pi$. Phép đổi chỗ $z_1$ và $z_2$ là symplectic, nên ta có thể giả sử $a = c$. Trên $E(a, b)$ ta có $\pi|z_1|^2 < a \le \pi$, nên phép bao hàm là một phép nhúng vào $Z(1)$.
:::

::: solution exr:nsqz-product
1. Tập này chứa $B^{2n}(r)$, nên một phép nhúng cho $r \le R$. Nếu $r \le R$, ta đổi chỗ $z_1$ và $z_2$. Ảnh nằm trong $\{ |z_1| < r \} \subseteq Z(R)$.
2. Giả sử có một phép nhúng vào $Z(R)$. Lấy $\rho > R$. Theo phần 2 của @prop:nsqz-flexible với $\varepsilon = r$, một ánh xạ symplectic tuyến tính đưa $B^{2n}(\rho)$ vào trong tập này. Ánh xạ hợp là một phép nhúng symplectic của $B^{2n}(\rho)$ vào $Z(R)$, trái với @thm:nsqz-gromov.
:::

::: solution exr:nsqz-polydisc
1. Thể tích của $P$ là $1$, và thể tích của hình cầu là $\frac12\pi^2r^4$. Vậy $\pi r^2 \ge \sqrt2$. Để có cận thứ hai, cho $\pi s^2 = 1$. Khi đó $B^4(s) \subset P$, và $B^4(r) \subset Z(r)$. Vậy @thm:nsqz-gromov cho $s \le r$, nghĩa là $\pi r^2 \ge 1$. Trên $P$, số $\pi|z|^2$ nhận các giá trị trong $[0, 2)$, nên $P \subseteq B^4(r)$ khi và chỉ khi $\pi r^2 \ge 2$. Ở đây định lý cho một cận yếu hơn cận theo thể tích, và cả hai cận đều yếu hơn cận đúng $2$.
2. Thể tích cho $\frac12\pi^2r^4 \le 1$, nên $\pi r^2 \le \sqrt2$. Vì $P \subset Z(s)$ với $\pi s^2 = 1$, @thm:nsqz-gromov cho $\pi r^2 \le 1$. Cận này là tốt nhất, vì $B^4(s) \subset P$.
:::

::: solution exr:nsqz-weights
Cho $h_s = 1 + \frac12 + \dots + \frac1{s - 1}$. Chứng minh của bổ đề cho thấy $W_s = \frac{2h_s}s$. Vậy $W_2 = 1$ và $W_3 = \frac23 \cdot \frac32 = 1$. Tiếp theo
$$ \frac{W_{s + 1}}2 - \frac{W_s}2 = \frac{h_s + \frac1s}{s + 1} - \frac{h_s}s = \frac{1 - h_s}{s(s + 1)} , $$
và số này âm với $s \ge 3$, vì $h_s > 1$. Cuối cùng $h_s \le 1 + \log s$, nên $W_s \le \frac{2(1 + \log s)}s \to 0$.
:::

::: solution exr:nsqz-slow
Dùng @eq:nsqz-plateau và @eq:nsqz-profile với $a = \pi$. Vì $m < \pi$, ta có thể chọn $w > 0$ với $\pi - 3w > m$ và $\pi > 4w$. Khi đó $\theta = \frac m{\pi - 3w} < 1$. Cho $H(z) = g(\pi|z|^2)$ với $|z| < 1$ và $H = 0$ ở những chỗ khác. Giá nằm trong $\{ \pi|z|^2 \le \pi - w \}$, là một tập con compact của $Z(1)$. Ngoài ra $0 \le H \le m$, và $H = m$ ở gần $0$. Theo @eq:nsqz-radial-orbits, một quỹ đạo đi qua $z \ne 0$ có chu kỳ $1$ chỉ nếu $g'(\pi|z|^2)$ là một số nguyên. Độ dốc nằm trong $(-1, 0]$, nên nó bằng $0$, và quỹ đạo là hằng.
:::

::: solution exr:nsqz-gradient
Ở đây $b_k = 2(\pi + \varepsilon)x_k$, và @eq:nsqz-gradient cho
$$ \nabla\Phi_N(x)_k = \Bigl( \operatorname{sgn}(k) - \frac{1 + \varepsilon/\pi}{|k|} \Bigr)x_k \quad (k \ne 0) , \qquad \nabla\Phi_N(x)_0 = -2(\pi + \varepsilon)x_0 . $$
Vì $\Phi_N$ là một dạng toàn phương, $\Phi_N(x) = \frac12(\nabla\Phi_N(x), x)$, và các không gian có $k$ khác nhau trực giao với nhau. Thừa số là $-\frac\varepsilon\pi$ với $k = 1$. Với $k \ge 2$ nó dương, vì $1 + \frac\varepsilon\pi < 2$. Với $k \le 0$ nó âm. Vậy $\Phi_N$ dương với $2 \le k \le N$, với số chiều $2n(N - 1)$. Nó âm với $-N \le k \le 1$, với số chiều $2n(N + 2)$. Không thừa số nào bằng $0$, và điểm tới hạn duy nhất là $0$. So với $K = 0$, các vòng hằng và không gian với $k = 1$ đã trở thành âm.
:::

::: solution exr:nsqz-outside-orbits
Như trong chứng minh của @lem:nsqz-outside, $x_j(t) = e^{-2if'(q_0)\mu_jt}x_j(0)$. Tại $t = 1$ số này là $x_j(0)$ khi và chỉ khi $x_j(0) = 0$ hoặc $2f'(q_0)\mu_j \in 2\pi\mathbb{Z}$. Tác dụng là $\frac12\int\langle ix', x\rangle - f(q_0) = \sum_jf'(q_0)\mu_j|x_j|^2 - f(q_0) = f'(q_0)q_0 - f(q_0)$.

Trong ví dụ, $\mu = (1, \frac14)$ và $f'(q_0) = 2q_0$, và tác dụng là $q_0^2$. Nếu $z_2(0) = 0$, điều kiện là $2q_0 \in \pi\mathbb{Z}$. Vậy $q_0 = \frac{\pi k}2$ với $k \ge 1$, và tác dụng là $\frac{\pi^2k^2}4$. Nếu $z_2(0) \ne 0$, ta cần $\frac12q_0 \in \pi\mathbb{Z}$. Vậy $q_0 = 2\pi l$ với $l \ge 1$, và tác dụng là $4\pi^2l^2$. Khi đó điều kiện cho $z_1$ cũng đúng.
:::

::: solution exr:nsqz-reverse
Các hệ số là $y_k = x_{-k}$ và $w_k = \overline{x_k}$. Vậy $x \mapsto y$ đổi chỗ $E_N^+$ và $E_N^-$, và $x \mapsto w$ biến mỗi không gian đó thành chính nó. Cả hai giữ nguyên chuẩn @eq:nsqz-norm. Theo @eq:nsqz-quadratic-part, $\int_y\lambda = -\int_x\lambda$ và $\int_w\lambda = \int_x\lambda$. Điều này khớp với hình ảnh: $y$ chạy ngược lại trên cùng một đường cong, và $w$ chạy ngược lại trên đường cong đã lấy đối xứng.

Cho $K^*(z) = K(\bar z)$. Khi đó $\nabla K^*(z) = \overline{\nabla K(\bar z)}$. Vậy
$$ w'(t) = -\overline{x'(-t)} = -\overline{(-i)\nabla K(x(-t))} = -i\,\overline{\nabla K(\overline{w(t)})} = -i\,\nabla K^*(w(t)) , $$
và $w$ là một quỹ đạo của $K^*$.
:::

::: solution exr:nsqz-translate
Tập $\varphi(\{ |z| \le r \})$ là compact, nên $|z_1|$ có một giá trị lớn nhất $R' < R$ trên đó. Lấy $R''$ với $R' < R'' < R$. Hạn chế của $\varphi$ là một phép nhúng symplectic của $B^{2n}(r)$ vào $Z(R'')$. Vậy $r \le R'' < R$.
:::

::: solution exr:nsqz-planes
1. Lấy $A(q, p) = (cq, p/c)$ với $c > 0$ và $\pi c^2 < \varepsilon$. Ảnh là đĩa bán kính $c$.
2. Cho $u' = A^{\mathsf T}u$ và $v' = A^{\mathsf T}v$. Khi đó $T(Ax) = (\langle u', x\rangle, \langle v', x\rangle)$. Theo @eq:slin-matrix-tests, $A^{\mathsf T}$ là symplectic, nên $\omega_0(u', v') = \omega_0(u, v)$. Nếu số này bằng $0$, không có gì phải chứng minh. Nếu không, $u'$ và $v'$ độc lập. Như trong chứng minh của @prop:slin-shadow, ảnh là phần trong của một hình elip có diện tích $\pi\sqrt{|u'|^2|v'|^2 - \langle u', v'\rangle^2}$. Theo @eq:slin-hermitian, $\langle u', v'\rangle - i\omega_0(u', v')$ là tích Hermite của $u'$ và $v'$. Bất đẳng thức Cauchy-Schwarz cho $\langle u', v'\rangle^2 + \omega_0(u', v')^2 \le |u'|^2|v'|^2$. Vậy diện tích ít nhất là $\pi|\omega_0(u', v')| = \pi|\omega_0(u, v)|$.
:::

::: solution exr:nsqz-winding
Với $x \in \mathbb{R}^3$, cho $g(x) = (y, \sqrt{s^2 + u^2} - 1) \in \mathbb{R}^2$. Ánh xạ này liên tục, và các điểm có $g(x) = 0$ chính là các điểm của $\Gamma$. Trên $\Sigma$ ta có $g(y, s, 0) = (y, s - 1)$. Vậy $g$ biến $\Sigma$ thành hình chữ nhật $[-2, 2] \times [-1, 1]$, và biến $\partial\Sigma$ thành biên của nó.

Cho $c \colon [0, 1] \to \partial\Sigma$ chạy một lần quanh $\partial\Sigma$. Theo giả thiết, $g(\psi_\sigma(c(t))) \ne 0$ với mọi $\sigma$ và $t$. Vậy các vòng $\frac{g(\psi_\sigma(c(t)))}{|g(\psi_\sigma(c(t)))|}$ trong $S^1$ là một phép đồng luân qua các vòng. Theo @lem:fgrp-degree-homotopy, chúng đều có cùng một bậc. Với $\sigma = 0$, vòng $g(c(t))$ chạy một lần quanh biên của một hình chữ nhật có $0$ nằm trong phần trong. Góc của nó thay đổi đúng một vòng quay, nên bậc là $\pm1$.

Giả sử $\psi_1(\Sigma)$ không cắt $\Gamma$. Khi đó $g \circ \psi_1$ không có không điểm nào trên $\Sigma$. Cho $p = (0, 1, 0)$. Tập $\Sigma$ là lồi, nên
$$ (t, \lambda) \mapsto \frac{g(\psi_1(p + \lambda(c(t) - p)))}{|g(\psi_1(p + \lambda(c(t) - p)))|} , \qquad 0 \le \lambda \le 1 , $$
là một phép đồng luân qua các vòng từ một vòng hằng đến vòng ứng với $\sigma = 1$. Vậy bậc này là $0$, một mâu thuẫn.

Để có ví dụ, cho $\psi_\sigma(y, s, u) = (y + 4\sigma, s, u)$. Trên $\psi_1(\Sigma)$ ta có $y \ge 2$, nên nó không cắt $\Gamma$. Với $\sigma = \frac12$, cạnh $y = -2$ của $\Sigma$ đi qua điểm $(0, 1, 0)$ của $\Gamma$.
:::

::: solution exr:nsqz-sphere-cylinder
*Điều kiện đủ.* Cho $\pi r^2 \le a = 4\pi\varrho^2$. Khi đó $r \le 2\varrho$, và @eq:nsqz-cap nhúng đĩa $|z_1| < r$ vào $S^2$ và giữ nguyên dạng diện tích. Cùng với ánh xạ đồng nhất trong các tọa độ khác, nó nhúng $\{ |z_1| < r \} \supset B^{2n}(r)$.

*Điều kiện cần.* Cho $\varphi \colon B^{2n}(r) \to S^2 \times \mathbb{R}^{2n - 2}$ là một phép nhúng symplectic, và cho $0 < r - \varepsilon < b < r$. Tập $\varphi(\{ |z| \le b \})$ là compact. Vậy hình chiếu của nó lên $\mathbb{R}^{2n - 2}$ nằm trong một hình lập phương mở, và hình lập phương này đi đơn ánh vào một xuyến $T$. Điều này cho một phép nhúng symplectic $\Psi$ của $B^{2n}(b)$ vào $S^2 \times T$. Từ đây ta lặp lại các bước từ 2 đến 5 của chứng minh trong @sec:nsqz-curves. Chúng chỉ dùng $\Psi$ và diện tích của mặt cầu, bây giờ là $a$. Định lý đã được phát biểu cho một mặt cầu $J$-chỉnh hình đi qua $\Psi(0)$ có diện tích $a$, với một cấu trúc $J$ là chuẩn trên ảnh của hình cầu bán kính $r - \varepsilon$. Tính đơn điệu cho $\pi(r - \varepsilon)^2 \le a$. Bây giờ cho $\varepsilon \to 0$.

*Sự khác nhau.* Nếu ảnh không cắt một tập $\{ c \} \times \mathbb{R}^{2n - 2}$ nào đó, thì nghịch đảo của ánh xạ @eq:nsqz-cap, sau một phép quay của $S^2$, đặt ảnh vào trong hình trụ $Z(R)$ với $\pi R^2 = a$. Khi đó @thm:nsqz-gromov là đủ. Nhưng ảnh có thể cắt mọi tập này. Bài báo của Gromov dùng các tích như vậy với một mặt cầu [@gromov1985].
:::

::: solution exr:nsqz-compute
Các ẩn là $17$ số phức $x_k$ với $|k| \le 8$, và các phương trình là $2\pi kx_k = c_k(\nabla K(x))$. Ở đây $\nabla K = 4h'\bigl(\frac{w - .1}{.6}\bigr)\frac1{.6}\nabla w$ với $\nabla w = 2z(1 + cq) + c|z|^2$. Cùng với một nghiệm $x(t)$, mỗi $x(t + s)$ cũng là một nghiệm. Vậy ma trận của phương pháp Newton có hạch tại một nghiệm, theo hướng của vectơ $v$ với các thành phần $-2\pi ikx_k$. Ta cộng thêm ma trận $vv^{\mathsf T}/|v|^2$, và tổng khả nghịch ở đây.

Với $c = 0$, các giá trị của $\Phi(se)$ trên một lưới có bước $.001$ lớn nhất tại $s = .460$. Tám bước của phương pháp Newton với mỗi $c$ là đủ.

| $c$ | $\Phi(x)$ | $\lvert x_1\rvert$ | $x_0$ | $\lvert x_2\rvert$ |
|---|---|---|---|---|
| $0$ | $.602557$ | $.460402$ | $0$ | $0$ |
| $\frac1{10}$ | $.603622$ | $.460632$ | $-.021309$ | $.010654$ |
| $\frac15$ | $.606893$ | $.461327$ | $-.043315$ | $.021657$ |

Các phương trình đúng với sai số đến $10^{-13}$, và giá trị lớn nhất của $|x(t)|$ là $.485$, nên vòng ở lại trong miền mà $H$ khác $0$. Phương pháp Runge và Kutta với $4000$ bước, bắt đầu tại $x(0)$, quay lại $x(0)$ sau thời gian $1$ với sai số đến $10^{-9}$. Vậy vòng trong $E_8$ gần với một quỹ đạo thật. Quỹ đạo dời sang trái, nơi $w$ nhỏ hơn với cùng $|z|$. Phép tính này không chứng minh rằng một điểm tới hạn tồn tại. Đó là nhiệm vụ của @prop:nsqz-critical-points. Phép thử trong `examples/G16/squeezing` thực hiện phép tính.
:::

::: solution exr:nsqz-lean
Mathlib có bất đẳng thức Cauchy-Schwarz dưới dạng mà ta cần: nếu $r_i^2 \le f_ig_i$ với $f_i, g_i \ge 0$, thì $(\sum r_i)^2 \le \sum f_i\sum g_i$. Ở đây $f = \frac1{kl}$ và $g = kl\,a_k^2a_l^2$.

```lean
open Finset in
example (s : ℕ) (a : ℕ → ℝ) :
    (∑ p ∈ antidiagonal s, a p.1 * a p.2) ^ 2 ≤
      (∑ p ∈ antidiagonal s, 1 / (((p.1 : ℝ) + 1) * (p.2 + 1))) *
        ∑ p ∈ antidiagonal s,
          ((p.1 : ℝ) + 1) * (p.2 + 1) * (a p.1 ^ 2 * a p.2 ^ 2) := by
  apply sum_sq_le_sum_mul_sum_of_sq_le_mul
  · intro p _
    positivity
  · intro p _
    positivity
  · intro p _
    apply le_of_eq
    field_simp
```
:::
