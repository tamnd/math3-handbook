---
title: "Lời giải"
source: content/C8-classical-mechanics/02-lagrangian-mechanics/solutions.md
source_hash: "ad54c981"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lagm-opening
1. Có $6$ tọa độ và một phương trình, nên số chiều là $5$. Lấy vị trí của điểm thứ nhất và vectơ đơn vị từ điểm thứ nhất đến điểm thứ hai. Điều này cho thấy $Q = \mathbb{R}^3 \times S^2$.
2. Gradient $(2x, -2y)$ chỉ bằng $\mathbf{0}$ tại $(0, 0)$. Điểm này nằm trên $g = 0$, nên $0$ không phải là một giá trị chính quy, và câu trả lời là không. Nó không nằm trên $g = 1$, nên $1$ là một giá trị chính quy, và câu trả lời là có.
3. $\partial\mathbf{X}/\partial\theta = \ell(\cos\theta\cos\varphi, \cos\theta\sin\varphi, \sin\theta)$ và $\partial\mathbf{X}/\partial\varphi = \ell(-\sin\theta\sin\varphi, \sin\theta\cos\varphi, 0)$. Các tích vô hướng với $\mathbf{X}$ là $\ell^2(\cos\theta\sin\theta - \sin\theta\cos\theta) = 0$ và $0$. Gradient của $\lvert\mathbf{x}\rvert^2$ là $2\mathbf{X}$, nên cả hai vectơ tiếp xúc với mặt cầu theo @eq:lagm-tangent.
:::

::: answer chk:lagm-dalembert
1. Gia tốc tiếp xúc với mặt phẳng, nên $\mathbf{R}$ triệt tiêu phần pháp tuyến của trọng lực. Độ lớn của nó là $mg\cos\alpha$.
2. Trong @eq:lagm-multiplier-system ta có $\nabla g_1 = 2\mathbf{x}$ và $D^2g_1 = 2I$, nên $(4\ell^2/m)\lambda = -2v^2$ và $\lambda = -mv^2/(2\ell^2)$. Khi đó $\mathbf{R} = 2\lambda\mathbf{x} = -(mv^2/\ell^2)\mathbf{x}$. Nó hướng về tâm và có độ lớn $mv^2/\ell$.
3. Vectơ nằm ngang trong mặt phẳng, ngang qua dốc. Khối có thể chuyển động theo hướng đó, dù nó không làm vậy.
:::

::: answer chk:lagm-equations
1. $L = \frac12 m(r'^2 + r^2\theta'^2) - U(r)$. Các phương trình là $mr'' = mr\theta'^2 - U'(r)$ và $(mr^2\theta')' = 0$. Phương trình thứ hai là sự bảo toàn mômen động lượng.
2. $\partial L/\partial v^2 = \theta_2' + \theta_1'\cos\Delta$, với đạo hàm $\theta_2'' + \theta_1''\cos\Delta - \theta_1'(\theta_1' - \theta_2')\sin\Delta$. Ngoài ra $\partial L/\partial\theta_2 = \theta_1'\theta_2'\sin\Delta - \sin\theta_2$. Các tích $\theta_1'\theta_2'\sin\Delta$ triệt tiêu nhau, và còn lại $\theta_2'' + \cos\Delta\,\theta_1'' = \sin\Delta\,\theta_1'^2 - \sin\theta_2$.
3. Hằng số $m\ell^2\sin^2\theta\,\varphi'$ là $0$, nên $\varphi' = 0$ chừng nào $\sin\theta \ne 0$. Quả nặng dao động trong một mặt phẳng thẳng đứng như con lắc phẳng.
:::

::: answer chk:lagm-tq
1. $T = \frac12\sum g_{ij}v^iv^j$ với $T = \theta_1'^2 + \frac12\theta_2'^2 + \theta_1'\theta_2'\cos\Delta$. Vậy $g_{11} = 2$, $g_{12} = g_{21} = \cos\Delta$ và $g_{22} = 1$. Đây là ma trận @eq:lagm-double-matrix.
2. $W = 3v^2$ khả nghịch khi và chỉ khi $v \ne 0$. Phương trình Lagrange là $\frac{d}{dt}v^3 = 0$. Vậy $q'^3$ là hằng số, $q'$ là hằng số, và các chuyển động là các chuyển động đều.
3. $x' = e^ss'$ cho $L = \frac12me^{2s}s'^2$. Phương trình là $(e^{2s}s')' = e^{2s}s'^2$, tức là $s'' + s'^2 = 0$. Mặt khác, $x'' = e^s(s'' + s'^2)$, nên $x'' = 0$ nói cùng một điều.
:::

::: answer chk:lagm-energy
1. $E = v(v + a(q)) - L = \frac12v^2 + U(q)$. Số hạng tuyến tính không xuất hiện.
2. $\partial L/\partial t = m\ell\ell'v^2 + mg\ell'\cos q = m\ell'(\ell v^2 + g\cos q)$, vì số hạng có $\ell''$ là $0$. Theo @eq:lagm-energy-rate, $E$ tăng khi $\ell'(\ell v^2 + g\cos q) < 0$. Biểu thức trong ngoặc nhân với $m$ là lực căng. Vậy $E$ tăng khi bàn tay rút ngắn một con lắc có dây đang căng.
3. $E = v^2/\sqrt{1 + v^2} - \sqrt{1 + v^2} = -1/\sqrt{1 + v^2}$. Hàm $L$ không phụ thuộc vào $t$, nên $E$ là hằng số, và $\lvert q'\rvert$ là hằng số. Một hàm liên tục có giá trị tuyệt đối không đổi là hàm hằng.
:::

::: answer chk:lagm-rotating
1. Điểm là $\mathbf{y}(t) = A(t)^{-1}\mathbf{x}_0$. Nó chuyển động trên một đường tròn quanh trục với tốc độ quay $-\Omega$, nên $\mathbf{y}' = -\boldsymbol{\Omega} \times \mathbf{y}$ và $\mathbf{y}'' = \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{y})$. Vế phải của @eq:lagm-frame-equation là $m$ nhân với $2\,\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{y}) - \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{y})$, cùng một vectơ. Lực Coriolis lớn gấp đôi lực ly tâm và hướng về trục.
2. Về phía đông, tức là bên phải. Với $y_2' > 0$ phương trình thứ nhất của @eq:lagm-foucault có số hạng $2\Omega\sin\beta\,y_2' > 0$.
3. Mặt phẳng quay với tốc độ $\Omega\sin\beta$, nên $24/\sin\beta = 48$ giờ và $\sin\beta = \frac12$. Vĩ độ là $30$ độ, bắc hoặc nam.
:::

::: answer chk:lagm-magnetic
1. Đường đi là một đường xoắn ốc. Trong mặt phẳng tốc độ là $3$ và $c = 2$, nên bán kính là $\frac32$. Điện tích quay theo chiều kim đồng hồ, nhìn từ trên xuống, và một vòng mất thời gian $\pi$. Dọc theo $z$ nó chuyển động với tốc độ $1$, nên nó lên cao thêm $\pi$ trong mỗi vòng.
2. $\operatorname{curl}\mathbf{A}_1 = (0, 0, -\partial(-By)/\partial y) = (0, 0, B)$. Hiệu là $\mathbf{A}_1 - \mathbf{A} = (-By/2, -Bx/2, 0)$, nên $\chi = -Bxy/2$.
3. Trong tọa độ $\xi = x - ut$ chuyển động trong mặt phẳng là một đường tròn, và nó phải có bán kính $0$. Vậy $\xi' = 0$ và $y' = 0$: vận tốc trong mặt phẳng là $(E_0/B, 0)$. Có thể cộng thêm một vận tốc bất kỳ dọc theo $z$.
:::

::: answer chk:lagm-numerics
1. $2a_1 + ca_2 = (2r_1 - 2cr_2 + 2cr_2 - c^2r_1)/D = r_1$ và $ca_1 + a_2 = (cr_1 - c^2r_2 + 2r_2 - cr_1)/D = r_2$. Đây là các phương trình @eq:lagm-double-equations.
2. $P_k = v_k = (q_{k+1} - q_k)/h$ và $G_k = 0$. Vậy $r_1 = (v_1 - v_0)/h = (q_2 - 2q_1 + q_0)/h^2$, sai phân cấp hai của các điểm.
3. Khoảng cách tăng $6$ lũy thừa của mười trong thời gian $20.5$. Từ $10^{-16}$ đến $10^{-2}$ có $14$ lũy thừa, nên thời gian là $20.5 \cdot 14/6 \approx 48$.
:::

## Bài tập

::: solution exr:lagm-cart
Quả nặng ở $(x + \ell\sin q, -\ell\cos q)$ với vận tốc $(x' + \ell q'\cos q, \ell q'\sin q)$. Vậy
$$ L = \tfrac12(m_0 + m)x'^2 + m\ell x'q'\cos q + \tfrac12m\ell^2q'^2 + mg\ell\cos q . $$
Phương trình Lagrange cho $x$ là $\frac{d}{dt}\bigl( (m_0 + m)x' + m\ell q'\cos q \bigr) = 0$. Với $q$, các số hạng $\pm m\ell x'q'\sin q$ triệt tiêu nhau, và sau khi chia cho $m\ell$ ta được $\ell q'' + x''\cos q + g\sin q = 0$. Hằng số là $(m_0 + m)x' + m\ell q'\cos q$, động lượng theo phương ngang của xe và quả nặng. Năng lượng $T + U$ cũng là hằng số, theo @thm:lagm-energy.
:::

::: solution exr:lagm-torus
Đồng nhất $S^1$ với đường tròn đơn vị bằng $\theta \mapsto \mathbf{u}(\theta) = (\sin\theta, -\cos\theta)$. Ánh xạ là $(\mathbf{u}_1, \mathbf{u}_2) \mapsto (\ell\mathbf{u}_1, \ell\mathbf{u}_1 + \ell\mathbf{u}_2)$. Ảnh của nó nằm trong $Q$, vì $\lvert\mathbf{x}_1\rvert = \ell$ và $\lvert\mathbf{x}_2 - \mathbf{x}_1\rvert = \ell$. Ánh xạ $(\mathbf{x}_1, \mathbf{x}_2) \mapsto (\mathbf{x}_1/\ell, (\mathbf{x}_2 - \mathbf{x}_1)/\ell)$ đưa $Q$ vào $S^1 \times S^1$, và hai ánh xạ là nghịch đảo của nhau.

Cả hai ánh xạ là hạn chế của các ánh xạ tuyến tính của $\mathbb{R}^4$. Các tập $S^1 \times S^1$ và $Q$ là các đa tạp con nhúng của $\mathbb{R}^4$, nên cả hai hạn chế đều trơn.
:::

::: solution exr:lagm-parabola
Vận tốc là $(x', 2kxx')$, nên $L = \frac12m(1 + 4k^2x^2)x'^2 - mgkx^2$. Phương trình Lagrange là
$$ m(1 + 4k^2x^2)x'' + 8mk^2xx'^2 = 4mk^2xx'^2 - 2mgkx , $$
tức là $(1 + 4k^2x^2)x'' + 4k^2xx'^2 + 2gkx = 0$.
:::

::: solution exr:lagm-count
1. Số chiều là $3$: vị trí $(x, y)$ của tâm của thanh và góc $\theta$ của thanh với trục $x$.

2. Số chiều là $1$: khoảng cách có dấu $r$ của hạt cườm từ một điểm cố định của sợi dây thép. Góc của sợi dây thép là một hàm cho trước của $t$, nên nó không phải là một tọa độ, và ràng buộc chuyển động.

3. Có $9$ tọa độ và $3$ phương trình, nên số chiều là $6$ khi ba điểm không thẳng hàng. Khi đó các điểm tạo thành một vật rắn, và $Q = \mathbb{R}^3 \times SO(3)$. Các tọa độ là vị trí của khối tâm và ba tọa độ của phép quay. Với phép quay ta có thể lấy hai góc của pháp tuyến của tam giác và góc mà tam giác đã quay trong mặt phẳng của nó.
:::

::: solution exr:lagm-spherical
Đặt $\varphi' = \kappa/\sin^2\theta$ vào @eq:lagm-spherical. Khi đó
$$ \theta'' = \frac{\kappa^2\cos\theta}{\sin^3\theta} - \frac{g}{\ell}\sin\theta = -V'(\theta) , $$
vì đạo hàm của $\frac{\kappa^2}{2\sin^2\theta}$ là $-\kappa^2\cos\theta/\sin^3\theta$. Ta được phép chia cho $\sin\theta$, vì $\kappa \ne 0$ giữ cho $\sin\theta \ne 0$ dọc theo chuyển động.

Với $\theta = \theta_0$ không đổi, phương trình thứ nhất của @eq:lagm-spherical cho $\cos\theta_0\,\varphi'^2 = g/\ell$. Vậy $\varphi' = \pm\sqrt{g/(\ell\cos\theta_0)}$, và điều này cần $\cos\theta_0 > 0$, tức là $\theta_0 < \pi/2$. Lý do là thanh kéo dọc theo chính nó. Phần thẳng đứng của lực này phải đỡ trọng lượng, nên quả nặng phải treo dưới điểm cố định.
:::

::: solution exr:lagm-atwood
Cho $y_1, y_2$ là các độ sâu của các khối lượng bên dưới ròng rọc, với $y_1 + y_2 = \ell$. Lấy $q = y_1$. Khi đó
$$ L = \tfrac12(m_1 + m_2)q'^2 + m_1gq + m_2g(\ell - q) , \qquad q'' = \frac{m_1 - m_2}{m_1 + m_2}\,g . $$
Để tìm lực căng cho $g_1(y_1, y_2) = y_1 + y_2$ với $\nabla g_1 = (1, 1)$ và $D^2g_1 = 0$. Lực đã biết là $(m_1g, m_2g)$. Hệ @eq:lagm-multiplier-system là $\bigl( \frac1{m_1} + \frac1{m_2} \bigr)\lambda = -2g$, nên
$$ \lambda = -\frac{2m_1m_2g}{m_1 + m_2} . $$
Lực lên mỗi khối lượng là $\lambda$ theo hướng của độ sâu, nên nó hướng lên trên. Lực căng là $2m_1m_2g/(m_1 + m_2)$. Với các khối lượng bằng nhau nó là $m_1g$.
:::

::: solution exr:lagm-gauge
Cho $\Lambda(q, v, t) = \partial f/\partial t + \sum_j(\partial f/\partial q^j)v^j$ là số hạng thêm vào. Khi đó $\partial\Lambda/\partial v^i = \partial f/\partial q^i$, và dọc theo một đường cong
$$ \frac{d}{dt}\frac{\partial\Lambda}{\partial v^i} = \frac{\partial^2f}{\partial t\,\partial q^i} + \sum_j\frac{\partial^2f}{\partial q^j\,\partial q^i}(q^j)' . $$
Mặt khác,
$$ \frac{\partial\Lambda}{\partial q^i} = \frac{\partial^2f}{\partial q^i\,\partial t} + \sum_j\frac{\partial^2f}{\partial q^i\,\partial q^j}(q^j)' . $$
Các đạo hàm riêng hỗn hợp của một hàm trơn không phụ thuộc vào thứ tự, nên hai biểu thức bằng nhau với mọi đường cong. Các phương trình Lagrange tuyến tính theo $L$, nên $\tilde{L} = L + \Lambda$ có các phương trình của $L$.
:::

::: solution exr:lagm-hoop
Theo @eq:lagm-hoop-potential,
$$ V'(q) = \sin q\Bigl( \frac{g}{R} - \Omega^2\cos q \Bigr) , \qquad V''(q) = \frac{g}{R}\cos q - \Omega^2\cos 2q . $$
*Các vị trí cân bằng.* $V'(q) = 0$ khi $\sin q = 0$ hoặc $\cos q = g/(R\Omega^2)$. Phương trình thứ nhất cho $0$ và $\pi$. Phương trình thứ hai có các nghiệm khác $0$ khi và chỉ khi $\Omega^2 > g/R$, và khi đó chúng là $\pm q_*$.

*Các vị trí không ổn định.* $V''(\pi) = -g/R - \Omega^2 < 0$ luôn đúng, và $V''(0) = g/R - \Omega^2 < 0$ khi $\Omega^2 > g/R$. Theo phần 3 của @thm:phpl-energy các vị trí cân bằng này là các điểm yên ngựa. Một điểm yên ngựa có một trị riêng dương, nên có các nghiệm rời khỏi nó, và nó không ổn định.

*Các vị trí ổn định.* Cho $p$ là một vị trí cân bằng mà tại đó $V$ có một cực tiểu địa phương ngặt. Khi đó $\frac12v^2 + V(q) - V(p)$ là $0$ tại $(p, 0)$ và dương tại mọi điểm khác gần nó, và nó là hằng số dọc theo mỗi nghiệm. Vậy nó là một hàm Lyapunov, và $(p, 0)$ ổn định theo @thm:lyap-stability. Còn phải tìm các cực tiểu ngặt.

Tại $\pm q_*$, với $C = \cos q_* = g/(R\Omega^2)$,
$$ V''(q_*) = \Omega^2C^2 - \Omega^2(2C^2 - 1) = \Omega^2(1 - C^2) = \Omega^2\sin^2q_* > 0 . $$
Vậy $V$ có một cực tiểu ngặt ở đó, và phương trình tuyến tính tại $q_*$ có tần số $\sqrt{V''(q_*)} = \Omega\sin q_*$. Tại $0$ với $\Omega^2 < g/R$ ta có $V''(0) > 0$. Khi $\Omega^2 = g/R$, $V''(0) = 0$ và đạo hàm cấp hai không quyết định được. Nhưng $\cos q + \frac12\sin^2q = 1 - \frac12(1 - \cos q)^2$, nên
$$ V(q) - V(0) = \frac{g}{2R}(1 - \cos q)^2 , $$
vốn dương với $0 < \lvert q\rvert \le \pi$. Cực tiểu cũng ngặt trong trường hợp này.
:::

::: solution exr:lagm-lorentz
Viết $\mathbf{x} = (x_1, x_2, x_3)$. Khi đó $\partial L/\partial v_i = mv_i + eA_i$, và dọc theo một đường cong
$$ \frac{d}{dt}\frac{\partial L}{\partial v_i} = mx_i'' + e\frac{\partial A_i}{\partial t} + e\sum_j\frac{\partial A_i}{\partial x_j}x_j' , \qquad \frac{\partial L}{\partial x_i} = e\sum_j\frac{\partial A_j}{\partial x_i}x_j' - e\frac{\partial\phi}{\partial x_i} . $$
Vậy các phương trình Lagrange là
$$ mx_i'' = e\Bigl( -\frac{\partial\phi}{\partial x_i} - \frac{\partial A_i}{\partial t} \Bigr) + e\sum_jx_j'\Bigl( \frac{\partial A_j}{\partial x_i} - \frac{\partial A_i}{\partial x_j} \Bigr) . $$
Biểu thức trong ngoặc thứ nhất là thành phần $E_i$ của điện trường. Với $i = 1$ tổng là
$$ x_2'\Bigl( \frac{\partial A_2}{\partial x_1} - \frac{\partial A_1}{\partial x_2} \Bigr) - x_3'\Bigl( \frac{\partial A_1}{\partial x_3} - \frac{\partial A_3}{\partial x_1} \Bigr) = x_2'B_3 - x_3'B_2 , $$
thành phần thứ nhất của $\mathbf{x}' \times \mathbf{B}$. Hai thành phần kia suy ra bằng một phép hoán vị vòng quanh các chỉ số.
:::

::: solution exr:lagm-leave-sphere
Cho $\alpha$ là góc tính từ đỉnh, nên $\theta = \pi - \alpha$ trong @eq:lagm-tension. Chừng nào điểm còn ở trên quả cầu, nó chuyển động như một con lắc cầu. Năng lượng cho $\lvert\mathbf{x}'\rvert^2 = 2g\ell(1 - \cos\alpha)$. Khi đó
$$ \mathbf{R} = -m\bigl( 2g(1 - \cos\alpha) - g\cos\alpha \bigr)\frac{\mathbf{x}}{\ell} = mg(3\cos\alpha - 2)\frac{\mathbf{x}}{\ell} . $$
Quả cầu có thể đẩy ra ngoài, nên chuyển động trên quả cầu cần $3\cos\alpha \ge 2$. Điểm rời quả cầu tại $\cos\alpha = \frac23$, tức là $48.19$ độ tính từ đỉnh. Góc không phụ thuộc vào $m$, $g$ hay $\ell$.
:::

::: solution exr:lagm-coordinate-free
Cho $\tilde{v}^j = \sum_k(\partial\tilde{q}^j/\partial q^k)v^k$. Suy ra hai đẳng thức. Thứ nhất,
$$ \frac{\partial\tilde{v}^j}{\partial v^i} = \frac{\partial\tilde{q}^j}{\partial q^i} . $$
Thứ hai, dọc theo một đường cong
$$ \frac{d}{dt}\frac{\partial\tilde{q}^j}{\partial q^i} = \sum_k\frac{\partial^2\tilde{q}^j}{\partial q^k\,\partial q^i}(q^k)' = \frac{\partial\tilde{v}^j}{\partial q^i} \quad \text{tại } v = q' . $$
Quy tắc dây chuyền cho $L(q, v, t) = \tilde{L}(\tau(q), D\tau(q)v, t)$ cho
$$ \frac{\partial L}{\partial v^i} = \sum_j\frac{\partial\tilde{L}}{\partial\tilde{v}^j}\frac{\partial\tilde{q}^j}{\partial q^i} , \qquad \frac{\partial L}{\partial q^i} = \sum_j\frac{\partial\tilde{L}}{\partial\tilde{q}^j}\frac{\partial\tilde{q}^j}{\partial q^i} + \sum_j\frac{\partial\tilde{L}}{\partial\tilde{v}^j}\frac{\partial\tilde{v}^j}{\partial q^i} . $$
Lấy đạo hàm công thức thứ nhất dọc theo đường cong và dùng đẳng thức thứ hai:
$$ \frac{d}{dt}\frac{\partial L}{\partial v^i} = \sum_j\Bigl( \frac{d}{dt}\frac{\partial\tilde{L}}{\partial\tilde{v}^j} \Bigr)\frac{\partial\tilde{q}^j}{\partial q^i} + \sum_j\frac{\partial\tilde{L}}{\partial\tilde{v}^j}\frac{\partial\tilde{v}^j}{\partial q^i} . $$
Trừ đi $\partial L/\partial q^i$. Các tổng có $\partial\tilde{v}^j/\partial q^i$ triệt tiêu nhau, và còn lại $\sum_j(\partial\tilde{q}^j/\partial q^i)\,\tilde{\mathcal{E}}_j$. Đây là @eq:lagm-covector. Ma trận Jacobi của $\tau$ khả nghịch, nên mọi $\mathcal{E}_i$ bằng không khi và chỉ khi mọi $\tilde{\mathcal{E}}_j$ bằng không.
:::

::: solution exr:lagm-rolling-disk
1. Các vận tốc được phép là các tổ hợp của
$$ X_1 = \frac{\partial}{\partial\varphi} , \qquad X_2 = r\cos\varphi\frac{\partial}{\partial x} + r\sin\varphi\frac{\partial}{\partial y} + \frac{\partial}{\partial\psi} . $$
Hai trường độc lập tại mỗi điểm, nên $\mathcal{D} = \operatorname{span}(X_1, X_2)$ là một phân bố có hạng $2$. Móc Lie là
$$ X_3 = [X_1, X_2] = -r\sin\varphi\frac{\partial}{\partial x} + r\cos\varphi\frac{\partial}{\partial y} . $$
Nó không có phần nào theo $\partial/\partial\psi$ và không có phần nào theo $\partial/\partial\varphi$, nên nó chỉ nằm trong $\mathcal{D}$ nếu nó là $0$, mà nó không bao giờ là $0$. Vậy $\mathcal{D}$ không đối hợp, và theo @thm:frb-frobenius nó không khả tích.

2. Các dòng của $X_1$ và $X_2$ là các chuyển động được phép: đĩa xoay tại chỗ, hoặc nó lăn thẳng về phía trước. Vậy $X_1f = 0$ và $X_2f = 0$ trên $M$. Khi đó $X_3f = X_1(X_2f) - X_2(X_1f) = 0$. Theo cùng cách $X_4f = 0$ với
$$ X_4 = [X_1, X_3] = -r\cos\varphi\frac{\partial}{\partial x} - r\sin\varphi\frac{\partial}{\partial y} . $$
Tại mỗi điểm $X_1 = \partial/\partial\varphi$ và $X_2 + X_4 = \partial/\partial\psi$, và $X_3, X_4$ sinh ra mặt phẳng của $\partial/\partial x$ và $\partial/\partial y$. Vậy bốn trường sinh ra không gian tiếp xúc, và $df = 0$. Đa tạp $M$ liên thông, nên $f$ là hàm hằng. Cùng các trường đó cho thấy không phương trình $f = c$ nào với $df \ne 0$ được giữ bởi mọi chuyển động được phép xuất phát trên nó. Nếu không, $X_1$ và $X_2$ sẽ tiếp xúc với mặt $f = c$, và các móc $X_3$ và $X_4$ của chúng cũng vậy. Nhưng bốn vectơ độc lập không thể nằm trong các không gian tiếp xúc có số chiều $3$ của nó.
:::

::: solution exr:lagm-foucault
*Các phương trình.* Trên mặt đất, với các trục đông, bắc và lên trên, $\boldsymbol{\Omega} = \Omega(0, \cos\beta, \sin\beta)$. Hai thành phần đầu của $-2\,\boldsymbol{\Omega} \times \mathbf{y}'$ là
$$ 2\Omega\sin\beta\,y_2' - 2\Omega\cos\beta\,y_3' , \qquad -2\Omega\sin\beta\,y_1' . $$
Quả nặng ở trên một mặt cầu, nên độ cao của nó so với điểm thấp nhất vào khoảng $(y_1^2 + y_2^2)/(2\ell)$. Vậy $y_3'$ là cấp hai theo các đại lượng nhỏ $y_1, y_2, y_1', y_2'$, và ta bỏ nó đi. Lực căng là $mg$ cộng với các số hạng cấp một. Phần nằm ngang của nó là $-mg\,y_i/\ell$ cộng với các số hạng cấp hai. Điều này cho @eq:lagm-foucault.

*Nghiệm.* Cho $\rho = \Omega\sin\beta$ và $z = y_1 + iy_2$. Hai phương trình là $z'' + 2i\rho z' + \nu^2z = 0$. Đặt $z = e^{-i\rho t}w$. Khi đó $z' = e^{-i\rho t}(w' - i\rho w)$ và $z'' = e^{-i\rho t}(w'' - 2i\rho w' - \rho^2w)$. Các số hạng có $w'$ triệt tiêu nhau, và
$$ w'' + \mu^2w = 0 , \qquad \mu = \sqrt{\nu^2 + \rho^2} , \qquad z = e^{-i\rho t}\bigl( c_1e^{i\mu t} + c_2e^{-i\mu t} \bigr) . $$
Thừa số $e^{-i\rho t}$ quay mặt phẳng với tốc độ $-\rho = -\Omega\sin\beta$. Trong mặt phẳng quay cùng với nó, quả nặng thực hiện chuyển động $w$, một đường elip quanh gốc tọa độ với tần số $\mu$. Khi $w'(0)$ là một bội thực của $w(0)$, đường elip là một đoạn thẳng, và quả nặng dao động trong một mặt phẳng quay với tốc độ $-\Omega\sin\beta$. Với một lần xuất phát từ trạng thái nghỉ $w'(0) = i\rho w(0)$, và đường elip có các bán trục $\lvert w(0)\rvert$ và $\lvert w(0)\rvert\,\rho/\mu$. Với Trái đất $\rho/\mu$ nhỏ đến mức đường elip trông như một đoạn thẳng.
:::

::: solution exr:lagm-time-energy
$\partial L/\partial v = e^{\gamma t}v$ và $\partial L/\partial q = -e^{\gamma t}q$, nên phương trình là $q'' + \gamma q' + q = 0$, một dao động tử tắt dần. Hàm năng lượng là $E = e^{\gamma t}\bigl( \frac12v^2 + \frac12q^2 \bigr)$, và theo @thm:lagm-energy $E' = -\partial L/\partial t = -\gamma L$.

Cho $E$ là hằng số dọc theo một chuyển động. Khi đó $L = 0$, nên $q'^2 = q^2$ tại mọi thời điểm. Lấy đạo hàm: $2q'q'' = 2qq'$, và cùng với phương trình $q'(-\gamma q' - 2q) = 0$. Nếu $q \ne 0$ tại một thời điểm nào đó, thì $q' = \pm q \ne 0$, nên $\gamma q' = -2q$ và $\gamma = 2$. Nhưng $\gamma < 2$. Vậy $q = 0$ tại mọi thời điểm.

Cuối cùng, với $q'' = -\gamma q' - q$,
$$ \frac{d}{dt}\Bigl( \frac{\gamma}{2}e^{\gamma t}qq' \Bigr) = \frac{\gamma}{2}e^{\gamma t}\bigl( \gamma qq' + q'^2 + qq'' \bigr) = \frac{\gamma}{2}e^{\gamma t}(q'^2 - q^2) = \gamma L . $$
Vậy đạo hàm của $E + \frac{\gamma}{2}e^{\gamma t}qq'$ là $-\gamma L + \gamma L = 0$.
:::

::: solution exr:lagm-lagrange1788
1. Các dịch chuyển mà các ràng buộc cho phép là các vectơ $\mathbf{w} = (\delta\mathbf{x}_1, \dots, \delta\mathbf{x}_N) \in T_{\mathbf{x}}Q$. Tích vô hướng của $\mathbb{R}^d$ là tổng các tích vô hướng của các điểm. Vậy công thức là $(m\mathbf{x}'' - \mathbf{F}) \cdot \mathbf{w} = 0$, tức là @eq:lagm-dalembert.

2. Các đạo hàm theo $t$ và theo $s$ giao hoán, nên $(\delta\mathbf{x}_i)' = \delta(\mathbf{x}_i')$. Quy tắc tích cho
$$ \frac{d}{dt}\sum_im_i\mathbf{x}_i' \cdot \delta\mathbf{x}_i = \sum_im_i\mathbf{x}_i'' \cdot \delta\mathbf{x}_i + \sum_im_i\mathbf{x}_i' \cdot \delta(\mathbf{x}_i') . $$
Tổng cuối là $\delta\bigl( \frac12\sum_im_i\lvert\mathbf{x}_i'\rvert^2 \bigr) = \delta T$.

3. Với họ $q(t, s)$ cho $\delta q^k$ là đạo hàm theo $s$. Khi đó $\delta\mathbf{x} = \sum_k(\partial\mathbf{X}/\partial q^k)\,\delta q^k$, và như trong chứng minh của @prop:lagm-lagrange-equations $\sum_im_i\mathbf{x}_i' \cdot \delta\mathbf{x}_i = \sum_k(\partial T/\partial v^k)\,\delta q^k$. Ngoài ra $\delta T = \sum_k\bigl( (\partial T/\partial q^k)\,\delta q^k + (\partial T/\partial v^k)(\delta q^k)' \bigr)$. Vậy phần 2 trở thành
$$ \sum_im_i\mathbf{x}_i'' \cdot \delta\mathbf{x}_i = \sum_k\Bigl( \frac{d}{dt}\frac{\partial T}{\partial v^k} - \frac{\partial T}{\partial q^k} \Bigr)\delta q^k . $$
Các lực cho $\sum_i\mathbf{F}_i \cdot \delta\mathbf{x}_i = -\delta U = -\sum_k(\partial U/\partial q^k)\,\delta q^k$. Công thức của Lagrange nói rằng hai vế bằng nhau với mọi $\delta q$. Các số $\delta q^k$ là tùy ý tại mỗi thời điểm, nên với mỗi $k$
$$ \frac{d}{dt}\frac{\partial T}{\partial v^k} - \frac{\partial T}{\partial q^k} + \frac{\partial U}{\partial q^k} = 0 . $$
Với $L = T - U$ và $\partial U/\partial v^k = 0$ đây là các phương trình Lagrange.
:::

::: solution exr:lagm-cycloid
1. Vận tốc là $a s'(1 + \cos s, \sin s)$, với bình phương độ dài $2a^2(1 + \cos s)s'^2 = 4a^2\cos^2(s/2)\,s'^2$. Đây là $\sigma'^2$ với $\sigma = 4a\sin(s/2)$. Độ cao là $y = 2a\sin^2(s/2) = \sigma^2/(8a)$. Vậy
$$ L = \tfrac12m\sigma'^2 - \frac{mg}{8a}\sigma^2 , \qquad \sigma'' = -\frac{g}{4a}\sigma . $$
Đây là một dao động tử điều hòa, và mọi chuyển động với $\lvert\sigma\rvert < 4a$ có chu kỳ $2\pi\sqrt{4a/g} = 4\pi\sqrt{a/g}$.

2. Lấy má bên phải $C(u) = \bigl( a(u - \sin u), a(3 + \cos u) \bigr)$. Nó bắt đầu tại điểm lùi $C(0) = (0, 4a)$, và
$$ C'(u) = a(1 - \cos u, -\sin u) = 2a\sin(u/2)\bigl( \sin(u/2), -\cos(u/2) \bigr) . $$
Độ dài từ điểm lùi đến $C(u)$ là $\int_0^u2a\sin(r/2)\,dr = 4a(1 - \cos(u/2))$. Vậy phần tự do của sợi dây có độ dài $4a\cos(u/2)$, dọc theo vectơ tiếp tuyến đơn vị $\bigl( \sin(u/2), -\cos(u/2) \bigr)$. Quả nặng ở
$$ \begin{aligned} x &= a(u - \sin u) + 4a\cos(u/2)\sin(u/2) = a(u + \sin u) , \\ y &= a(3 + \cos u) - 4a\cos^2(u/2) = a(1 - \cos u) . \end{aligned} $$
Đây là đường xicloit với $s = u$. Má kia cho $s = -u$ bằng phép đối xứng gương. Quả nặng chuyển động theo hướng $\bigl( \cos(u/2), \sin(u/2) \bigr)$, trực giao với phần dây tự do, nên lực kéo của sợi dây là một lực ràng buộc lý tưởng. Chuyển động là chuyển động của phần 1.
:::

::: solution exr:lagm-compute
Chạy cả hai điểm xuất phát với cùng một bước, và dừng khi độ dài của hiệu của $(\theta_1, \theta_2)$ lớn hơn $10^{-2}$. Hàm `SeparationTime` của gói làm việc này. Các thời điểm là

| bước $h$ | $0.01$ | $0.005$ | $0.001$ |
| --- | --- | --- | --- |
| từ $(2.5, 2)$ | $20.55$ | $20.545$ | $20.542$ |
| từ $(1, 1)$ | hơn $40$ | hơn $40$ | hơn $40$ |

Ba thời điểm của hàng thứ nhất trùng nhau với sai số $0.01$, nên thời điểm này không phải do bước gây ra. Từ $(1, 1)$ năng lượng thấp hơn và khoảng cách tăng chậm. Nó không đạt đến $10^{-2}$ cho đến $t = 40$.
:::

::: solution exr:lagm-lean
Đạo hàm của $v^2/2$ đến từ quy tắc lũy thừa, và đạo hàm của $U(x)$ đến từ quy tắc dây chuyền. Bước cuối cộng $v \cdot (-U'(x)) + U'(x)\,v = 0$.

```lean
example (U U' x v : ℝ → ℝ) (hU : ∀ q, HasDerivAt U (U' q) q)
    (hx : ∀ t, HasDerivAt x (v t) t) (hv : ∀ t, HasDerivAt v (-U' (x t)) t) (t : ℝ) :
    HasDerivAt (fun s => v s ^ 2 / 2 + U (x s)) 0 t := by
  have hT := ((hv t).pow 2).div_const 2
  have hP := (hU (x t)).comp t (hx t)
  refine (hT.add hP).congr_deriv ?_
  push_cast
  ring
```
:::
