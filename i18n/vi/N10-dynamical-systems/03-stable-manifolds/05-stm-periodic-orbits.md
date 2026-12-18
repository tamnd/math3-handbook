---
title: Quỹ đạo tuần hoàn
source: content/N10-dynamical-systems/03-stable-manifolds/05-stm-periodic-orbits.md
source_hash: "02c10ace"
translator: agent
reviewed_by: ""
---

Một quỹ đạo tuần hoàn hyperbolic của một dòng cũng có đa tạp ổn định và đa tạp không ổn định, và ánh xạ Poincaré quy chúng về các đa tạp của một điểm bất động. Mỗi nghiệm trên đa tạp ổn định cuộn ngày càng gần quỹ đạo, và nó còn làm hơn thế: nó đi khớp nhịp với một nghiệm cụ thể trên quỹ đạo. Trong $\mathbb{R}^3$ các đa tạp là mặt, và dấu của một nhân tử quyết định chúng là hình trụ hay dải Möbius.

## Các đa tạp của một quỹ đạo tuần hoàn

Cho $\Gamma$ là một quỹ đạo tuần hoàn chu kỳ $T$ của $x' = f(x)$, với $f$ thuộc lớp $C^k$ trên một tập mở của $\mathbb{R}^n$. Cho $p \in \Gamma$, cho $\Sigma$ là một siêu phẳng qua $p$ hoành với $f(p)$, và cho $P$ là ánh xạ Poincaré của @thm:orb-poincare-map. Giả sử $\Gamma$ là hyperbolic (@def:hgr-hyperbolic-cycle), với $n_s$ nhân tử không tầm thường của nó nằm trong đường tròn đơn vị và $n_u$ nhân tử nằm ngoài, nên $n_s + n_u = n - 1$. *Tập ổn định* của $\Gamma$ là tập $W^s(\Gamma)$ các điểm $x$ có khoảng cách $\operatorname{dist}(\varphi_t(x), \Gamma)$ tới $\Gamma$ dần tới $0$ khi $t \to \infty$, và *tập không ổn định* $W^u(\Gamma)$ được định nghĩa với $t \to -\infty$.

::: theorem thm:stm-periodic-orbit (Các đa tạp của một quỹ đạo tuần hoàn)
Trong bối cảnh này, cho $W^s_{\mathrm{loc}}(p)$ là đa tạp ổn định địa phương của $p$ đối với $P$, một đĩa $C^k$ số chiều $n_s$ trong $\Sigma$.

1. Ánh xạ $(t, x) \mapsto \varphi_t(x)$ từ $\mathbb{R} \times W^s_{\mathrm{loc}}(p)$ vào $\mathbb{R}^n$ thuộc lớp $C^k$ và có đạo hàm đơn ánh, nên ảnh của nó là một mặt $C^k$ số chiều $n_s + 1$ gần mỗi điểm của nó. Ảnh này chứa $\Gamma$.
2. Một điểm gần $\Gamma$ nằm trong $W^s(\Gamma)$ khi và chỉ khi nghiệm của nó gặp $W^s_{\mathrm{loc}}(p)$.
3. Mọi $x \in W^s(\Gamma)$ có một *pha tiệm cận*: có một $y \in \Gamma$ với $\lVert \varphi_t(x) - \varphi_t(y) \rVert \to 0$ với tốc độ mũ khi $t \to \infty$.

Điều tương tự đúng cho $W^u(\Gamma)$ với $t \to -\infty$ và số chiều $n_u + 1$.
:::

::: proof
Theo @prop:hgr-cycle-multipliers, các giá trị riêng của $DP(p)$ là các nhân tử không tầm thường, nên $p$ là một điểm bất động hyperbolic của $P$, và @thm:stm-smooth cho đĩa $W^s_{\mathrm{loc}}(p) = W^s_{B_r}(p)$.

1. Ánh xạ thuộc lớp $C^k$ theo @thm:dep-differentiable. Đạo hàm của nó tại $(t, x)$ biến $(s, v)$, với $v$ tiếp xúc với đĩa, thành $s f(\varphi_t(x)) + D\varphi_t(x) v = D\varphi_t(x) \big( s f(x) + v \big)$, vì $D\varphi_t(x) f(x) = f(\varphi_t(x))$. Ma trận $D\varphi_t(x)$ khả nghịch, và $f(x)$ không tiếp xúc với $\Sigma$ khi $x$ gần $p$, nên đạo hàm là đơn ánh. Ảnh chứa quỹ đạo của $p$, tức là $\Gamma$.

2. Cho $x_0 \in W^s_{\mathrm{loc}}(p)$. Khi đó $P^m(x_0) \to p$, và giữa hai lần cắt $\Sigma$ nghiệm luôn ở gần cung của $\Gamma$ đi từ $p$ quay về $p$, theo sự phụ thuộc liên tục vào giá trị ban đầu (@thm:dep-continuous). Vậy $\operatorname{dist}(\varphi_t(x_0), \Gamma) \to 0$. Ngược lại, nếu khoảng cách dần tới $0$ thì từ một thời điểm nào đó trở đi nghiệm nằm trong một ống mỏng quanh $\Gamma$. Ở đó nó cắt $\Sigma$ một lần mỗi vòng gần $p$, tại các điểm $x_m = P^m(x_0)$, và điểm duy nhất của $\Gamma$ trên $\Sigma$ gần $p$ là $p$, nên $x_m \to p$. Với $m$ lớn, mọi $x_m$ nằm trong $B_r$, nên $x_m \in W^s_{\mathrm{loc}}(p)$.

3. Cho $x_0 \in W^s_{\mathrm{loc}}(p)$ nằm trên nghiệm của $x$, sao cho $\lVert P^m(x_0) - p \rVert \le \mu^{-m} r$ với $\mu > 1$. Thời gian quay về $\tau$ thuộc lớp $C^1$ với $\tau(p) = T$, nên $|\tau(P^m(x_0)) - T| \le C \mu^{-m}$, và các tổng $s_m = \sum_{i < m} \big( \tau(P^i(x_0)) - T \big)$ hội tụ tới một $s$ nào đó, nhanh như cấp số nhân. Tại các thời điểm $t_m = mT + s_m$ ta có $\varphi_{t_m}(x_0) = P^m(x_0)$. Cho $y = \varphi_{-s}(p) \in \Gamma$; khi đó $\varphi_{t_m}(y) = \varphi_{s_m - s}(p)$. Cả hai điểm dần tới $p$ nhanh như cấp số nhân, và giữa $t_m$ và $t_{m+1}$ bất đẳng thức Grönwall giữ khoảng cách trong một bội cố định. Điều này chứng minh 3 cho $x_0$, và do đó cho $x$.
:::

## Chu trình yên ngựa trong không gian

Trong $\mathbb{R}^3$, một chu trình hyperbolic với $n_s = n_u = 1$ là một *chu trình yên ngựa*. Các nhân tử không tầm thường $\mu_s$ và $\mu_u$ của nó là số thực, vì một cặp phức sẽ có môđun bằng nhau. Chúng cùng dấu: theo công thức Liouville (@thm:dep-liouville), ma trận đơn đạo có định thức $\mu_s \mu_u = \exp \int_0^T \operatorname{tr} Df(\varphi_t(p)) \, dt > 0$.

Đa tạp ổn định địa phương của $P$ là một cung qua $p$, và $P$ biến nó vào chính nó. Nếu $\mu_s > 0$, $P$ giữ mỗi nửa cung ở phía của nó đối với $p$; nếu $\mu_s < 0$, nó đổi chỗ hai nửa. Đa tạp ổn định của $\Gamma$ gần $\Gamma$ được quét ra bởi cung khi cung đi một vòng quanh $\Gamma$ theo dòng, và khi quay lại, cung được dán với chính nó bởi $P$. Vậy nó là một dải được dán không xoắn, tức một hình vành khăn, nếu $\mu_s > 0$, và một dải được dán với nửa vòng xoắn, tức một dải Möbius, nếu $\mu_s < 0$. Đa tạp không ổn định cũng là một hình vành khăn hoặc một dải Möbius theo cùng cách, và cùng loại, vì $\mu_u$ cùng dấu với $\mu_s$.

Với chu trình yên ngựa của @ex:hgr-saddle-cycle, cả hai nhân tử đều dương. Đa tạp ổn định của nó là mặt phẳng $z = 0$ gần đường tròn, một hình vành khăn, và đa tạp không ổn định của nó là hình trụ $r = 1$. Ví dụ tiếp theo làm xoắn chúng.

::: example ex:stm-twisted-cycle (Một chu trình yên ngựa xoắn)
Trong tọa độ trụ $(r, \theta, z)$ với $u = r - 1$, cho
$$ \theta' = 1 , \qquad \begin{pmatrix} u \\ z \end{pmatrix}' = \left( \frac12 \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} - 0.05 \, I - 0.15 \begin{pmatrix} \cos\theta & \sin\theta \\ \sin\theta & -\cos\theta \end{pmatrix} \right) \begin{pmatrix} u \\ z \end{pmatrix} . $$ {#eq:stm-twisted}
Vế phải chỉ phụ thuộc vào $\theta$ qua $\cos\theta$ và $\sin\theta$, nên đây là một hệ trơn trên $\mathbb{R}^3$ bỏ đi trục $z$, và đường tròn $u = z = 0$ là một quỹ đạo tuần hoàn chu kỳ $2\pi$. Cho $R(\phi)$ là phép quay một góc $\phi$ trong mặt phẳng $(u, z)$. Trong tọa độ $(\tilde u, \tilde z) = R(-\theta/2)(u, z)$, quay một nửa góc của nghiệm, hệ trở thành $\tilde u' = -0.2 \tilde u$, $\tilde z' = 0.1 \tilde z$ (@exr:stm-twisted). Sau một vòng $R(\pi) = -I$, nên ánh xạ Poincaré trên $\theta = 0$ là $(u, z) \mapsto (-e^{-0.4\pi} u, \, -e^{0.2\pi} z)$, với các nhân tử $-0.2846$ và $-1.8745$. Đa tạp ổn định là tập $\tilde z = 0$: trong nửa mặt phẳng tại góc $\theta$, đó là đường thẳng qua đường tròn theo hướng $(\cos\frac\theta2, \sin\frac\theta2)$. Đường thẳng này quay một góc $\pi$ khi $\theta$ đi hết một vòng, nên đa tạp ổn định là một dải Möbius, và đa tạp không ổn định $\tilde u = 0$ cũng vậy (@fig:stm-saddle-cycle).
:::

::: figure fig:stm-saddle-cycle {fig=n10-stm-saddle-cycle panels=2 width=1.0}
Đa tạp ổn định (màu xám) và đa tạp không ổn định (màu nhấn) của hai chu trình yên ngựa trong không gian, gần chu trình (màu đen). (a) Chu trình của @ex:hgr-saddle-cycle, với các nhân tử dương: đa tạp ổn định là một hình vành khăn trong mặt phẳng $z = 0$ và đa tạp không ổn định là một mảnh của hình trụ $r = 1$. (b) Chu trình của @ex:stm-twisted-cycle, với các nhân tử âm: cả hai đa tạp đều là dải Möbius, và mỗi đa tạp quay nửa vòng quanh chu trình.
:::

::: check chk:stm-periodic-orbits
1. Với chu trình của @ex:hgr-saddle-cycle, mô tả đầy đủ $W^s(\Gamma)$ và $W^u(\Gamma)$, và cho pha tiệm cận của một điểm $(r, \theta, 0)$ với $r > 0$.
2. Một chu trình yên ngựa trong $\mathbb{R}^3$ có thể có một hình vành khăn làm đa tạp ổn định và một dải Möbius làm đa tạp không ổn định không?
3. Trong @ex:stm-twisted-cycle, nghiệm qua $(u, \theta, z) = (0.1, 0, 0.1)$ cắt mặt cắt $\theta = 0$ ở đâu sau một vòng?
:::
