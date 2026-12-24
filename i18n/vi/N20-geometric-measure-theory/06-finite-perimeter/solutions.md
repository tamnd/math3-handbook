---
title: "Lời giải"
source: content/N20-geometric-measure-theory/06-finite-perimeter/solutions.md
source_hash: "70124f57"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fper-opening
1. Với các cạnh song song với cạnh của điểm ảnh, đó là độ dài của hình vuông. Sau khi quay, mỗi cạnh có các phần bằng nhau theo hai hướng của lưới. Một cạnh có độ dài $\ell$ cho các bậc với tổng độ dài $\sqrt2 \, \ell$. Vậy giới hạn là $\sqrt2$ lần độ dài đó.
2. Cận này nói rằng các độ dài có giới hạn dưới ít nhất là $2\pi r$. Số $8r$ lớn hơn $2\pi r$, nên nó được phép.
3. Cận $|X| \le 1$ cho $X \cdot \nu \le 1$ trên biên. Một trường $X$ cố định có divergence bị chặn và không phụ thuộc vào $h$. Vậy $\int_{E_h} \operatorname{div} X \to \int_D \operatorname{div} X$.
:::

::: answer chk:fper-definition
1. Sai khác một tập có độ đo không, $E$ là $(0, 2)$. Vậy $D1_E = \delta_0 - \delta_2$, trong đó $\delta_a$ là khối lượng điểm tại $a$, và $P(E) = 2$. Điểm $1$ không được tính.
2. Ta có $\int u \operatorname{div} X = -\int X \cdot \nabla u$. Vậy $X$ phải gần bằng $-\frac{\nabla u}{|\nabla u|}$ ở nơi $\nabla u \ne 0$. Nó hướng về phía các giá trị nhỏ hơn của $u$.
3. Thêm vào hình tròn đơn vị $E$ trong mặt phẳng $h^3$ hình tròn rời nhau có bán kính $\frac{1}{h^2}$ ở xa $E$. Diện tích của chúng là $\frac{\pi}{h} \to 0$, và tổng độ dài của chúng là $2\pi h \to \infty$.
:::

::: answer chk:fper-compactness
1. Bất đẳng thức $\sum_{j \ge 2} |Du|(V_j) \le 2 |Du|(U \setminus \overline{U_1})$.
2. Đó là $P(E; B(0, 1))$, diện tích phần của mặt phẳng $\partial E$ nằm trong hình cầu đơn vị. Nếu mặt phẳng chứa $0$ thì giới hạn này là $\omega_{n-1}$.
3. Các hàm này là $1_{E_h}$, và $\int_V 1_{E_h} \le |V| < \infty$ với mọi $V \Subset U$.
:::

::: answer chk:fper-coarea
1. Với $u = 1_E$, tập $\{u > t\}$ là $E$ khi $0 \le t < 1$, là toàn bộ $U$ khi $t < 0$, và là tập rỗng khi $t \ge 1$. Vậy tích phân là $P(E; U)$. Với $3 \cdot 1_E$, khoảng này là $[0, 3)$, và tích phân là $3 P(E; U)$.
2. Tại các điểm của $E_h \Delta E$, ta cần một cận dưới cho $|w_h - 1_E|$. Cận đó là $\min(t_h, 1 - t_h)$. Nếu số này tiến đến $0$ quá nhanh thì cận cho $|E_h \Delta E|$ bị mất.
3. Nó nói rằng $1 \le \frac12 P(E)$, tức là $P(E) \ge 2$. Điều này đúng. Theo @prop:fper-line, $E$ là một hợp các khoảng nếu $P(E) < \infty$, và một khoảng có độ dài dương hữu hạn có hai đầu mút.
:::

::: answer chk:fper-poincare
1. Một trong hai tập $E \cap B$ và $B \setminus E$ có độ đo không.
2. Không. Lấy $E$ là một trong hai hình cầu. Khi đó $P(E; B) = 0$, nhưng cả hai phần đều có độ đo dương.
3. Với một hình tròn bán kính $\rho$ bên trong $B$, thương là $\frac{\sqrt\pi \rho}{2\pi\rho} = \frac{1}{2\sqrt\pi} = 0.2821$, với mọi $\rho$ thỏa mãn $\pi\rho^2 \le \frac12 |B|$.
:::

::: answer chk:fper-reduced
1. Hai cạnh có cùng độ dài trong hình tròn. Góc giữa các pháp tuyến ngoài là $180° - \beta$. Vậy trung bình có độ dài $\cos \frac{180° - \beta}{2} = \sin \frac\beta2$. Với $\beta = 90°$, độ dài này là $\frac{\sqrt2}{2}$.
2. Không. Khi đó $D1_E = 0$ trong $B(x, 1)$, nên độ đo của các hình cầu nhỏ là $0$, còn định nghĩa đòi hỏi các số dương.
3. Trong @eq:fper-half. Tại điểm lùi, pháp tuyến trung bình tiến đến $0$, và ở đó các cận mật độ là sai.
:::

::: answer chk:fper-degiorgi
1. Bước 2. Thương trong @eq:fper-normal-limit tiến đến một vectơ có độ dài $\frac{\sqrt2}{2}$, nên $\lambda$ không phải là $-\nu \cdot D1_F$. Các tập $E_{x,r}$ vẫn có một giới hạn. Đó là một phần tư mặt phẳng.
2. Mật độ là $\frac12$, vì giới hạn là một nửa không gian có $0$ trên biên của nó.
3. Chu vi này là $\mathcal{H}^1(\partial^*E \cap B(0, 1))$. Đó là độ dài của parabol trong hình tròn cộng với tổng độ dài của tất cả các đường tròn $\partial D_j$, bằng $\sum_{j \ge 1} \pi 4^{-j} = \frac\pi3$.
:::

::: answer chk:fper-gauss-green
1. Chỉ biên cốt yếu. Mật độ tại đỉnh là $\frac{\beta}{2\pi}$ với góc trong $\beta < \pi$, và số này không phải là $0$, $\frac12$ hay $1$.
2. Hợp là $\mathbb{R}^n$ và giao là tập rỗng, sai khác một tập có độ đo không, nên vế trái là $0$. Vế phải là $2P(E)$.
3. Hầu hết mọi điểm bên ngoài $E$ có mật độ $0$ theo @thm:ldiff-density, và mọi điểm bên ngoài $E$ nằm trên biên tôpô. Vậy đó là hầu hết các điểm bên ngoài $E$, một tập có diện tích vô hạn.
:::

::: answer chk:fper-existence
1. Một bước nhảy của $E$ trên $\partial A$ sẽ không tốn gì. Tập $E_0 \setminus A$ sẽ luôn thắng với giá trị $0$.
2. Chính tập $E_0$. Lấy trường hằng $X = \nu$, pháp tuyến ngoài của nửa mặt phẳng. Như trong @eq:fper-calibration, mỗi $E \in \mathcal{A}$ có $P(E; \overline{A}) \ge \int X \cdot \nu_{E_0} \, d|D1_{E_0}| = P(E_0; \overline{A})$.
3. Theo hệ số $\sqrt2$. Với cạnh theo hướng của một trục, $\varphi_4 = 1$, còn ở góc $45°$ nó là $\sqrt2$.
:::

## Bài tập

::: solution exr:fper-polygon
Mỗi cạnh có độ dài $2 \sin \frac\pi k$. Theo @prop:fper-lipschitz, $P(E_k) = 2k \sin \frac\pi k$, và giới hạn là $2\pi$. Các pháp tuyến của đa giác tiến đều đến các pháp tuyến của đường tròn. Nếu $X$ là một trường bằng $\frac{x}{|x|}$ ở gần đường tròn thì $X \cdot \nu_{E_k} \to 1$ đều trên biên, và không có gì bị mất trong @eq:fper-field-bound. Trên các tập điểm ảnh, các pháp tuyến chỉ có bốn hướng, và $X \cdot \nu$ nhỏ hơn $1$ trên phần lớn các cạnh.
:::

::: solution exr:fper-null-set
Tập các điểm có tọa độ hữu tỉ là đếm được. Vậy $E$ là hình tròn $D$, sai khác một tập có độ đo không, và $P(E) = P(D) = 2\pi$. Tập $E$ không có điểm trong nào, và bao đóng của nó là hình tròn đóng. Vậy biên tôpô của nó là hình tròn đóng, một tập có diện tích $\pi$. Biên rút gọn chỉ phụ thuộc vào $D1_E = D1_D$. Tại mỗi điểm của đường tròn, pháp tuyến trung bình tiến đến pháp tuyến của đường tròn. Vậy $\partial^*E$ là đường tròn đơn vị.
:::

::: solution exr:fper-annulus
Theo @prop:fper-lipschitz, chu vi là độ dài của hai đường tròn, $2\pi + 4\pi = 6\pi$. Pháp tuyến ngoài là $\nu_E(x) = \frac{x}{|x|}$ với $|x| = 2$ và $\nu_E(x) = -\frac{x}{|x|}$ với $|x| = 1$. Ở trường hợp sau, nó hướng vào lỗ. Trong $\mathbb{R}^n$ ta được $n \omega_n (1 + 2^{n-1})$. Công thức này cũng đúng với $n = 1$: giá trị là $4$, số đầu mút của hai khoảng.
:::

::: solution exr:fper-corner-density
Trong một hình tròn nhỏ, đa giác là một hình quạt có góc $\beta$. Vậy mật độ là $\frac{\beta}{2\pi}$, với $\beta$ tính bằng radian. Nó nằm giữa $0$ và $1$, nên $x \in \partial^eE$. Nó không phải là $\frac12$, nên $x \notin \partial^*E$ theo bao hàm thứ nhất trong @thm:fper-federer.
:::

::: solution exr:fper-complement
Với $X \in C_c^\infty(\mathbb{R}^n; \mathbb{R}^n)$, ta có $\int_{\mathbb{R}^n} \operatorname{div} X = 0$. Vậy $\int_{\mathbb{R}^n \setminus E} \operatorname{div} X = \int_E \operatorname{div}(-X)$. Các trường $X$ và $-X$ cùng được phép, nên hai cận trên đúng bằng nhau. Điều này cũng đúng nếu chúng là $\infty$.

Cho $n \ge 2$ và $P(E) < \infty$. Theo @cor:fper-one-finite, ít nhất một trong hai số là hữu hạn. Chúng không thể cùng hữu hạn, vì tổng của chúng là $|\mathbb{R}^n| = \infty$.
:::

::: solution exr:fper-scaling
Với $X \in C_c^\infty(\mathbb{R}^n; \mathbb{R}^n)$, đặt $Y(x) = X(\lambda x)$. Khi đó $\operatorname{div} Y(x) = \lambda (\operatorname{div} X)(\lambda x)$, và với $y = \lambda x$, ta có
$$ \int_{\lambda E} \operatorname{div} X \, dy = \lambda^n \int_E (\operatorname{div} X)(\lambda x) \, dx = \lambda^{n-1} \int_E \operatorname{div} Y \, dx . $$
Ánh xạ $X \mapsto Y$ là một song ánh của các trường có độ dài không quá $1$. Lấy cận trên đúng. Vì $|\lambda E| = \lambda^n |E|$, thương không đổi với $q = \frac{n-1}{n}$. Trong mặt phẳng, $q = \frac12$. Một hình vuông có cạnh $s$ có thương $\frac{4s}{s} = 4$. Một hình tròn có thương $\frac{2\pi r}{\sqrt\pi r} = 2\sqrt\pi = 3.545$.
:::

::: solution exr:fper-infinite
Gọi $D_j$ là hình tròn mở có tâm $(4j, 0)$ và bán kính $\frac1j$, và đặt $E = \bigcup_{j \ge 1} D_j$. Các hình tròn này có bao đóng rời nhau, và $|E| = \pi \sum_j \frac{1}{j^2} = \frac{\pi^3}{6}$. Một tập mở bị chặn chỉ gặp hữu hạn hình trong số chúng, nên chu vi là hữu hạn địa phương. Với tập mở $U_m = \{ x_1 < 4m + 2 \}$, ta có $P(E) \ge P(E; U_m) = 2\pi \sum_{j \le m} \frac1j \to \infty$.

Với tập thứ hai, lấy các đường tròn tiến đến $0$. Với $k \ge 1$, cho hình vành khăn mở $R_k = \{ 2^{-k-1} < |x| < 2^{-k} \}$ chứa $m_k$ hình tròn đóng rời nhau có cùng bán kính $\rho_k$, với $m_k \rho_k \ge 1$. Có đủ chỗ cho chúng. Một hình vuông cạnh $s$ trong $R_k$ chứa $M^2$ hình tròn như vậy có bán kính $\frac{s}{4M}$, và $M^2 \cdot \frac{s}{4M} \ge 1$ với $M$ lớn. Cho $E$ là hợp các phần trong của tất cả các hình tròn này. Khi đó $P(E; R_k) \ge 2\pi$ với mọi $k$. Vậy $P(E; B(0, r)) = \infty$ với mỗi $r > 0$.
:::

::: solution exr:fper-half-space
Cho $P(E) < \infty$. Theo chứng minh của @cor:fper-smooth-sets, có các hàm $w_h \in C_c^\infty(\mathbb{R}^n)$ với $0 \le w_h \le 1$, $\int |w_h - 1_E| \to 0$ và $\limsup_h \int |\nabla w_h| \le P(E)$. Cho $v = w_h 1_H$ và $X \in C_c^\infty(\mathbb{R}^n; \mathbb{R}^n)$ với $|X| \le 1$. Định lý divergence trong $H$, có pháp tuyến ngoài $\nu$, cho
$$ \int v \operatorname{div} X \, dx = \int_{\partial H} w_h X \cdot \nu \, d\mathcal{H}^{n-1} - \int_H \nabla w_h \cdot X \, dx \le \int_{\partial H} w_h \, d\mathcal{H}^{n-1} + \int_H |\nabla w_h| \, dx . $$
Hàm $w_h$ có giá compact. Vậy định lý cơ bản trên các đường thẳng theo hướng $\nu$ cho
$$ \int_{\partial H} w_h \, d\mathcal{H}^{n-1} = - \int_{\mathbb{R}^n \setminus H} \nabla w_h \cdot \nu \, dx \le \int_{\mathbb{R}^n \setminus H} |\nabla w_h| \, dx . $$
Gộp lại, ta được $|D(w_h 1_H)|(\mathbb{R}^n) \le \int |\nabla w_h|$. Hơn nữa, $w_h 1_H \to 1_{E \cap H}$ trong $L^1(\mathbb{R}^n)$. Theo @prop:fper-semicontinuous, $P(E \cap H) \le P(E)$.

Với $E = \mathbb{R}^n$ và $n \ge 2$, ta có $P(E) = 0$ và $P(E \cap H) = P(H) = \infty$. Với $n = 1$, hai số này là $0$ và $1$.
:::

::: solution exr:fper-rof
Gọi $F(u)$ là tổng đó, cho $u \in BV(\mathbb{R})$ với $F(u) < \infty$, và đặt $m = \frac1L \int_0^L u$. Trung bình cực tiểu hóa khoảng cách bình phương đến một hằng số, nên $\int_0^L (u - c)^2 \ge L(m - c)^2$. Ta khẳng định $|Du|(\mathbb{R}) \ge 2|m|$. Cho $m > 0$; trường hợp $m < 0$ cũng như vậy với $-u$. Trong $(0, L)$, các giá trị $u \ge m$ xuất hiện trên một tập có độ đo dương. Vì $u \in L^1(\mathbb{R})$, với mỗi $\varepsilon > 0$ có các tập có độ đo dương ở bên trái $0$ và ở bên phải $L$ mà trên đó $|u| < \varepsilon$. Như trong chứng minh của @prop:fper-line, $u(y) - u(x) = Du((x, y])$ với hầu hết mọi $x < y$. Vậy với hầu hết mọi điểm $x < y < z$ của ba tập này, $|Du|(\mathbb{R}) \ge |u(y) - u(x)| + |u(z) - u(y)| \ge 2(m - \varepsilon)$. Điều này chứng minh khẳng định. Vậy
$$ F(u) \ge L(m - c)^2 + 2|m| . $$
Xét như một hàm của $m$, vế phải là lồi. Với $m > 0$, đạo hàm của nó là $2L(m - c) + 2$. Vậy giá trị nhỏ nhất đạt tại $m = c - \frac1L$ nếu $cL > 1$, và tại $m = 0$ nếu $cL \le 1$. Hàm $u = m \, 1_{(0, L)}$ với $m \ge 0$ này có $|Du|(\mathbb{R}) = 2m$ và đẳng thức ở mọi chỗ. Vậy hàm
$$ u = \max \big( c - \tfrac1L , 0 \big) \, 1_{(0, L)} $$
có giá trị nhỏ nhất. Đó là hàm duy nhất như vậy, vì $F$ lồi ngặt. Các bước nhảy ở nguyên chỗ của chúng, và chiều cao giảm $\frac1L$. Với $cL \le 1$, tức là với các bậc thấp hoặc hẹp, ta được $u = 0$.
:::

::: solution exr:fper-unbounded
Trong tọa độ cực, $\int u \le \int_{|x| < 1} |x|^{-a} \, dx = 2\pi \int_0^1 r^{1-a} \, dr < \infty$. Với $0 < |x| < 1$, ta có $|\nabla u| = a |x|^{-a-1}$, với tích phân
$$ \int_{|x| < 1} |\nabla u| \, dx = 2\pi a \int_0^1 r^{-a} \, dr = \frac{2\pi a}{1 - a} . $$
Đây là một gradient yếu trên $\mathbb{R}^2$. Hàm $u$ là Lipschitz bên ngoài mỗi hình tròn $B(0, \varepsilon)$. Nếu ta lấy tích phân từng phần cho $u \operatorname{div} X$ ở đó thì số hạng biên trên đường tròn không quá $2\pi \varepsilon \cdot \varepsilon^{-a} \sup |X| \to 0$. Vậy @eq:fper-gradient cho $|Du|(\mathbb{R}^2) = \frac{2\pi a}{1 - a}$.

Với $t \ge 0$, tập $\{u > t\}$ là hình tròn bán kính $(1 + t)^{-1/a}$, sai khác điểm $0$. Vậy @thm:fper-coarea cho
$$ |Du|(\mathbb{R}^2) = \int_0^\infty 2\pi (1 + t)^{-1/a} \, dt = \frac{2\pi}{\frac1a - 1} = \frac{2\pi a}{1 - a} . $$
Trên đường thẳng, mọi $u \in BV(\mathbb{R})$ đều bị chặn, sai khác một tập có độ đo không. Như trong lời giải của @exr:fper-rof, ta có $|u(y) - u(x)| \le |Du|(\mathbb{R})$ với hầu hết mọi $x$ và $y$, và $|u(x)|$ nhỏ với một số $x$ trong đó. Vậy $|u| \le |Du|(\mathbb{R})$ hầu khắp nơi.
:::

::: solution exr:fper-max
Với mọi $t$, ta có $\{ \max(u, v) > t \} = \{u > t\} \cup \{v > t\}$ và $\{ \min(u, v) > t \} = \{u > t\} \cap \{v > t\}$. Theo @prop:fper-union, ta có
$$ P(\{ \max(u, v) > t \}; U) + P(\{ \min(u, v) > t \}; U) \le P(\{u > t\}; U) + P(\{v > t\}; U) . $$
Lấy tích phân theo $t$ và dùng @thm:fper-coarea bốn lần. Các hàm này thuộc $L^1_{\mathrm{loc}}(U)$, nên định lý áp dụng được, và các giá trị $\infty$ được phép.

Trên đường thẳng, cho $u = 1_{(0, 1)}$ và $v = 1_{(1, 2)}$. Giá trị lớn nhất của hai hàm là $1_{(0, 2)}$, sai khác một tập có độ đo không, với biến phân $2$, và giá trị nhỏ nhất của chúng là $0$. Vế phải là $4$.
:::

::: solution exr:fper-graph
Tập $E$ là mở trong $D \times \mathbb{R}$, vì $\psi$ liên tục. Biên của nó trong $D \times \mathbb{R}$ là đồ thị $G$ của $\psi$. Đảo chiều trục $y$ và đổi dấu một tọa độ của $x'$. Đó là một phép quay, và sau phép quay này $E$ nằm phía trên một đồ thị Lipschitz. Vậy @prop:fper-lipschitz áp dụng được với $U = D \times \mathbb{R}$. Nó cho $P(E; U) = \mathcal{H}^{n-1}(G)$, và theo @eq:arco-graph, số này là $\int_D \sqrt{1 + |\nabla \psi|^2} \, dx'$. Pháp tuyến ngoài là
$$ \nu_E(x', \psi(x')) = \frac{(-\nabla \psi(x'), 1)}{\sqrt{1 + |\nabla \psi(x')|^2}} \qquad \text{với hầu hết mọi } x' \in D . $$
Với $\psi(x) = |x|$ trên $(-1, 1)$, ta có $|\psi'| = 1$ hầu khắp nơi, nên số đó là $2\sqrt2$.
:::

::: solution exr:fper-grid-directions
Với hệ số góc $m$, ta có $\cos \theta = \frac{1}{\sqrt{1 + m^2}}$ và $\sin \theta = \frac{m}{\sqrt{1 + m^2}}$, và chương trình có dữ liệu $y < mx$. Các chi phí nằm trong bảng. Hàng cuối cùng có $2 \varphi_4$ và $2 \varphi_8$.

| $h$ | $\frac12$, bốn | $\frac12$, tám | $\frac13$, bốn | $\frac13$, tám |
| --- | --- | --- | --- | --- |
| $1/8$ | $2.7500$ | $2.2374$ | $2.7500$ | $2.3106$ |
| $1/16$ | $2.7500$ | $2.2008$ | $2.5000$ | $2.1705$ |
| $1/32$ | $2.7500$ | $2.2008$ | $2.5625$ | $2.1872$ |
| $2 \varphi$ | $2.6833$ | $2.1593$ | $2.5298$ | $2.1593$ |

Các số $2 \varphi_4$ là $\frac{6}{\sqrt5}$ và $\frac{8}{\sqrt{10}}$. Hai giá trị của $2 \varphi_8$ bằng nhau. Các góc ứng với hai hệ số góc có tổng $45°$, và $\varphi_8 = \frac{\cos(\theta - 22.5°)}{\cos 22.5°}$ với $0 \le \theta \le 45°$. Với $h = \frac1{32}$, các chi phí khác $2 \varphi$ không quá $3$ phần trăm, nhưng khác độ dài $2$ của dây cung ít nhất $9$ phần trăm.

Lát cắt cực tiểu không duy nhất. Trong cả mười hai trường hợp, lát cắt cực tiểu nhỏ nhất và lát cắt cực tiểu lớn nhất khác nhau.
:::

::: solution exr:fper-support
1. Với mọi $X$, các tích phân của $\operatorname{div} X$ trên $E$ và trên $E'$ bằng nhau. Vậy $D1_E = D1_{E'}$, và @def:fper-reduced-boundary chỉ dùng độ đo này. Biên tôpô có thể thay đổi. Trong @exr:fper-null-set, nó tăng từ một đường tròn lên một hình tròn đóng.

2. Gọi $S$ là tập tất cả các $x \in U$ với $|D1_E|(B(x, r)) > 0$ với mọi $r > 0$ thỏa mãn $B(x, r) \subset U$. Trước hết, ta chứng tỏ rằng $S$ là bao đóng của $\partial^*E$ trong $U$. Tập $S$ đóng trong $U$ và chứa $\partial^*E$. Nếu $x \in U$ không nằm trong bao đóng thì có một hình cầu $B(x, r) \subset U$ không chứa điểm nào của $\partial^*E$. Theo @prop:fper-reduced-full, $|D1_E|(B(x, r)) = 0$, nên $x \notin S$.

Bây giờ cho $B = B(x, r) \subset U$. Nếu $|D1_E|(B) = 0$ thì $1_E$ có đạo hàm yếu $0$ trong $B$. Theo @prop:esb-constant, nó là hằng hầu khắp nơi trong $B$, nên $|E \cap B|$ là $0$ hoặc $|B|$. Ngược lại, nếu $|E \cap B|$ là $0$ hoặc $|B|$ thì $\int_B 1_E \operatorname{div} X = 0$ với mọi $X \in C_c^\infty(B; \mathbb{R}^n)$, nên $|D1_E|(B) = 0$. Do đó $x \in S$ khi và chỉ khi $0 < |E \cap B(x, r)| < |B(x, r)|$ với mọi $r$ như vậy. Nếu điều này đúng với mọi $r$ nhỏ thì nó cũng đúng với mọi $r$ lớn hơn.
:::

::: solution exr:fper-convex
Ta có thể giả sử $P(E) < \infty$. Với $K = \emptyset$ và $K = \mathbb{R}^n$, không có gì phải chứng minh. Trong các trường hợp còn lại, cho $x \notin K$, và gọi $p$ là điểm của $K$ gần $x$ nhất. Nửa không gian mở $\{ y : (y - p) \cdot (x - p) > 0 \}$ chứa $x$ và không gặp $K$. Vậy tập mở $\mathbb{R}^n \setminus K$ là một hợp các nửa không gian mở. Một số đếm được trong chúng có cùng hợp đó, vì tôpô của $\mathbb{R}^n$ có một cơ sở đếm được.

Vậy $K$ là giao của các nửa không gian đóng $H_1, H_2, \dots$. Một nửa không gian đóng là một nửa không gian mở, sai khác một tập có độ đo không. Đặt $E_k = E \cap H_1 \cap \dots \cap H_k$. Theo @exr:fper-half-space, dùng $k$ lần, ta có $P(E_k) \le P(E)$. Các tập $E_k$ giảm dần đến $E \cap K$. Vì $|E| < \infty$, ta được $|E_k \setminus (E \cap K)| \to 0$. Theo @prop:fper-semicontinuous, $P(E \cap K) \le P(E)$.

Nếu $K \subset E$ thì $E \cap K = K$. Với $K = \emptyset$, khẳng định là hiển nhiên. Với một tập lồi mở $K \ne \emptyset$, ta có thể giả sử $0 \in K$. Khi đó $\overline{K} \subset (1 + \varepsilon) K$ với mọi $\varepsilon > 0$. Vậy $|(\overline{K} \setminus K) \cap B(0, R)| \le \big( (1 + \varepsilon)^n - 1 \big) |B(0, R)|$ với mỗi $R$, và $\overline{K} \setminus K$ là một tập có độ đo không. Do đó $P(E \cap K) = P(E \cap \overline{K}) \le P(E)$.
:::

::: solution exr:fper-half-density
Gọi $E_m$ là hợp của $m$ hình tròn đầu tiên và $T_m$ là hợp của các hình tròn còn lại. Như trong @ex:fper-dense, $P(T_m) \le \sum_{j > m} 2\pi 2^{-j} = 2\pi 2^{-m}$. Với mọi tập mở $V$, ta có $P(E; V) \le P(E_m; V) + P(T_m; V)$ theo @prop:fper-union. Tất cả các độ đo này là độ đo Radon hữu hạn, và một tập Borel $B$ là giới hạn theo độ đo của các tập mở $V \supset B$. Vậy bất đẳng thức đúng với mọi tập Borel $B$ thay cho $V$.

Lấy $B = \mathbb{R}^2 \setminus Z$. Đó là một tập Borel, vì $Z$ là một hợp đếm được các đường tròn. Biên tôpô của $E_m$ nằm trong $Z$. Mọi điểm bên ngoài biên này có một lân cận mà trong đó $1_{E_m}$ là hằng. Vậy $P(E_m; \mathbb{R}^2 \setminus Z) = 0$, và
$$ P(E; \mathbb{R}^2 \setminus Z) \le P(T_m) \le 2\pi 2^{-m} \to 0 . $$
Theo @thm:fper-degiorgi, $\mathcal{H}^1(\partial^*E \setminus Z) = 0$. Theo @thm:fper-federer, các tập $E^{(1/2)}$ và $\partial^*E$ khác nhau một tập có độ đo không. Vậy $\mathcal{H}^1(E^{(1/2)} \setminus Z) = 0$ và $\mathcal{H}^1(E^{(1/2)}) = P(E) \le 2\pi$. Vì $0 < |E| < \infty$, @eq:fper-isoperimetric cho $P(E) > 0$.
:::

::: solution exr:fper-lean
Ta có $\int_{a_i}^{b_i} \varphi' = \varphi(b_i) - \varphi(a_i)$, và số này có giá trị tuyệt đối không quá $2$. Tổng của $k$ số như vậy không quá $2k$. Đây là cận trên trong $P(E) = 2k$.

Với các khoảng $a_1 < b_1 < a_2 < b_2 < \dots < b_k$, đặt $\varphi(a_i) = -1$ và $\varphi(b_i) = 1$. Giữa hai điểm kề nhau trong $2k$ điểm này, nối các giá trị bằng một hàm $C^1$ đơn điệu có đạo hàm bằng $0$ ở cả hai đầu. Ở bên trái $a_1$ và ở bên phải $b_k$, cho $\varphi$ là hằng. Khi đó $|\varphi| \le 1$ và $\int_E \varphi' = 2k$.

Phát biểu trong Lean là cận trên. Các khoảng là nửa mở, nên chúng có thể có đầu mút chung, và một khoảng có thể là rỗng.

```lean
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

open MeasureTheory Set

theorem flux_le_two_card {ι : Type*} (s : Finset ι) (a b : ι → ℝ)
    (hab : ∀ i ∈ s, a i ≤ b i)
    (hd : (s : Set ι).PairwiseDisjoint fun i => Ioc (a i) (b i))
    {φ : ℝ → ℝ} (hφ : ContDiff ℝ 1 φ) (h1 : ∀ x, |φ x| ≤ 1) :
    |∫ x in ⋃ i ∈ s, Ioc (a i) (b i), deriv φ x| ≤ 2 * s.card := by
  have hc : Continuous (deriv φ) := hφ.continuous_deriv le_rfl
  have hi : ∀ i ∈ s, IntegrableOn (deriv φ) (Ioc (a i) (b i)) :=
    fun i _ => hc.integrableOn_Icc.mono_set Ioc_subset_Icc_self
  rw [integral_biUnion_finset s (fun i _ => measurableSet_Ioc) hd hi]
  calc |∑ i ∈ s, ∫ x in Ioc (a i) (b i), deriv φ x|
      ≤ ∑ i ∈ s, |∫ x in Ioc (a i) (b i), deriv φ x| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i ∈ s, (2 : ℝ) := by
        refine Finset.sum_le_sum fun i hs => ?_
        rw [← intervalIntegral.integral_of_le (hab i hs),
          intervalIntegral.integral_deriv_eq_sub
            (fun x _ => hφ.differentiable one_ne_zero x)
            (hc.intervalIntegrable _ _)]
        have h2 := abs_le.1 (h1 (a i))
        have h3 := abs_le.1 (h1 (b i))
        exact abs_le.2 ⟨by linarith [h2.2, h3.1], by linarith [h2.1, h3.2]⟩
    _ = 2 * s.card := by rw [Finset.sum_const, nsmul_eq_mul, mul_comm]
```
:::

::: solution exr:fper-discs
1. Đặt $E_m = D_1 \cup \dots \cup D_m$. Các bao đóng rời nhau, nên theo @prop:fper-lipschitz, $D1_{E_m} = -\sum_{j \le m} \nu_j \, \mathcal{H}^1 \llcorner \partial D_j$, trong đó $\nu_j$ là pháp tuyến ngoài của $D_j$. Đặt $\mu = \mathcal{H}^1 \llcorner Z$. Các đường tròn rời nhau, nên $\mu(\mathbb{R}^2) = 2\pi \sum_j r_j < \infty$. Đặt $\nu = \nu_j$ trên $\partial D_j$. Với $X \in C_c^1(\mathbb{R}^2; \mathbb{R}^2)$, ta có
$$ \int_E \operatorname{div} X \, dx = \lim_{m \to \infty} \int_{E_m} \operatorname{div} X \, dx = \lim_{m \to \infty} \sum_{j \le m} \int_{\partial D_j} X \cdot \nu_j \, d\mathcal{H}^1 = \int X \cdot \nu \, d\mu . $$
Đẳng thức đầu tiên đúng vì $|E \setminus E_m| \le \pi \sum_{j > m} r_j^2 \to 0$, và đẳng thức cuối cùng đúng vì $\mu$ hữu hạn. Vậy $D1_E = -\nu \mu$ và $|D1_E| = \mu$. Nói riêng, $P(E) = 2\pi \sum_j r_j$.

Theo @thm:fper-degiorgi, ta cũng có $|D1_E| = \mathcal{H}^1 \llcorner \partial^*E$. Vậy $\mathcal{H}^1(Z \setminus \partial^*E) = |D1_E|(Z \setminus \partial^*E) = 0$, và $\mathcal{H}^1(\partial^*E \setminus Z) = |D1_E|(\partial^*E \setminus Z) = \mu(\partial^*E \setminus Z) = 0$.

2. Gọi $q_1, q_2, \dots$ là các điểm của hình vuông đơn vị mở $Q$ có tọa độ hữu tỉ. Giả sử $D_1, \dots, D_{j-1}$ đã được chọn với các bao đóng rời nhau trong $Q$. Các bao đóng của chúng không phủ hết các $q_i$. Lấy $q_i$ đầu tiên không nằm trong bao đóng nào. Cho $D_j$ là một hình tròn có tâm $q_i$ và bán kính $r_j \le 2^{-j-1}$. Chọn $r_j$ nhỏ đến mức bao đóng nằm trong $Q$ và không gặp các bao đóng khác. Mỗi $q_i$ nằm trong một trong các tập $\overline{D_j}$ sau không quá $i$ bước. Vậy bao đóng của $E = \bigcup_j D_j$ chứa $\overline{Q}$, và nó bằng $\overline{Q}$. Vì $E$ mở, biên tôpô của nó là $\overline{Q} \setminus E$. Ta có $|E| \le \sum_j \pi 4^{-j-1} = \frac{\pi}{12} < 1$. Vậy biên có diện tích ít nhất là $1 - \frac{\pi}{12} = 0.738$, và $P(E) \le 2\pi \sum_j 2^{-j-1} = \pi$.

Ở đây, tập $\partial^*E$ là một hợp đếm được các đường cong kín, sai khác một tập có độ đo không. Tài liệu nguồn nghiên cứu các thành phần liên thông của các tập có chu vi hữu hạn nói chung.
:::
