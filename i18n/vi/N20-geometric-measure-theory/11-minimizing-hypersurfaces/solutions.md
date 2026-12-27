---
title: "Lời giải"
source: content/N20-geometric-measure-theory/11-minimizing-hypersurfaces/solutions.md
source_hash: "2426239a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mnsr-opening
1. Ta cần $1 - \sin \frac\theta2 = \frac12$, nên $\theta = 60°$.
2. Bất đẳng thức tam giác $|a - b| < |a| + |b|$. Nó là ngặt, vì $0 < \theta < 180°$, nên hai hướng không ngược nhau.
3. Khi đó cả hai biên có diện tích vô hạn, và ta không thể so sánh chúng. Ta chỉ so sánh các tập khác nhau trong một tập bị chặn.
:::

::: answer chk:mnsr-minimizers
1. Nó không phải là một tập cực tiểu hóa trong $\mathbb{R}^2$, vì $\emptyset$ là một tập so sánh có chu vi $0$. Trong một hình tròn nhỏ quanh một điểm biên, biên là một cung. Ta thay một phần của cung này bằng dây cung của nó, và dây cung ngắn hơn. Vậy ở đó nó cũng không phải là một tập cực tiểu hóa.
2. Có. Nếu $W \Subset V$ thì $W \Subset U$, và các tập so sánh trong $W$ là như nhau.
3. Nó dùng các cận dưới của @prop:mnsr-density cho $E_j$. Các hình tròn $E_j = B(\frac1j e_1, \frac1j)$ có $0 \in \partial E_j$ và $|E_j| \to 0$.
:::

::: answer chk:mnsr-graphs
1. Một tập so sánh trong $\mathbb{R}^n$ có thể khác $E$ ở gần $\partial D \times \mathbb{R}$. Ở đó trường $X$ không được xác định.
2. Phương trình yếu @eq:mnsr-weak-equation. Ở đây $u'$ là $-1$ với $x < 0$ và $1$ với $x > 0$. Tích phân là $\frac{1}{\sqrt2} \big( \int_0^\infty \varphi' - \int_{-\infty}^0 \varphi' \big) = -\sqrt2 \, \varphi(0)$, và số này không phải là $0$ với mọi $\varphi$.
3. Trên $(0, 0)$, ta có $\nabla u = 0$ và $\nu = (0, 0, 1)$. Trên $(\frac\pi4, 0)$, ta có $\nabla u = (-1, 0)$ và $\nu = \frac{1}{\sqrt2} (1, 0, 1)$.
:::

::: answer chk:mnsr-epsilon
1. Pháp tuyến là $\nu'$ tại mỗi điểm biên, và diện tích của biên trong hình cầu là $\omega_{n-1}$. Vậy độ dôi là $\omega_{n-1} |\nu' - \nu|^2$. Nó chỉ bằng $0$ khi $\nu' = \nu$.
2. Cận cho khối lượng. Trong $B(0, r)$, chữ thập có độ dài $4r$, còn một đường thẳng có độ dài $2r$. Thương là $2$ với mọi $r$. Độ dôi nghiêng cũng không nhỏ: khi $T$ là một trong hai đường thẳng, đường thẳng kia có $|P_S - P_T|^2 = 2$.
3. Không. Nó chứng minh bằng phản chứng rằng một số như vậy tồn tại. Định lý về tính compact không cho tốc độ hội tụ nào.
:::

::: answer chk:mnsr-cones
1. Độ tăng là $0$. Vectơ $y - x$ tiếp xúc với biên, và thương là $\omega_{n-1}$ với mọi bán kính.
2. Biên là một đồ thị trơn trong $Q \times \mathbb{R}$, nên mọi điểm là chính quy. Mỗi nón phóng to là một nửa không gian với pháp tuyến của mặt tại điểm đó.
3. Theo phần 1 của @thm:mnsr-cones, nó không có giá trị nào nhỏ hơn $1$. Một nón thu nhỏ là một nón cực tiểu hóa có mật độ $\Theta_\infty(E)$ tại $0$. Nếu nó không phải là một nửa không gian thì nó kỳ dị, và @exr:mnsr-density-gap cho $\Theta_\infty(E) \ge 1 + \varepsilon$. Vậy không có giá trị nào ở giữa $1$ và $1 + \varepsilon$.
:::

::: answer chk:mnsr-dimension-reduction
1. Với $n = N$, phần 3 sẽ nói rằng $\mathcal{H}^s(\operatorname{sing}(E)) = 0$ với mọi $s > 0$. Một tập có tính chất này có thể có các điểm giới hạn, chẳng hạn $\{ 0 \} \cup \{ \frac1j \}$. Phần 2 loại trừ chúng.
2. Ở bước cuối. Từ $\mathcal{H}^\sigma(\operatorname{sing}(C)) > 0$ với $\sigma > 0$, ta có một điểm $p \ne 0$. Với $\sigma = 0$, tập $\{ 0 \}$ có độ đo dương, và có thể không có điểm nào như vậy.
3. Giả thiết của định lý chỉ có thể đúng với $N \le k$. Vậy phương pháp này không cho cận nào tốt hơn $n - k$.
:::

::: answer chk:mnsr-low
1. Không. Dải này không phải là một tập cực tiểu hóa trong mặt phẳng theo @ex:mnsr-strip.
2. Tập $C$ nằm ở một phía của mỗi tia. Vậy mỗi tia tách một hình quạt trong $C$ khỏi một hình quạt trong phần bù. Sau một vòng, ta trở lại hình quạt đầu tiên, nên số lần thay đổi là chẵn.
3. Với mọi $n \ge 4$. Với $n = 4$, các điểm kỳ dị là cô lập, và với $n \ge 5$, một điểm có số chiều $0 \le n - 4$.
:::

::: answer chk:mnsr-almost
1. Có. Một tập và phần bù của nó có cùng chu vi, và $E^c \Delta F^c = E \Delta F$.
2. Phép sửa không được thay đổi $F$ trong hình cầu $B$. Hình cầu này có thể gặp một trong hai hình cầu $B_i$, và khi đó ta dùng hình cầu kia.
3. Không. Theo câu trả lời 1, ta có thể giả sử góc của $E$ tại điểm góc là $\theta < 180°$. Cho hai cạnh là các đoạn thẳng. Một nhát cắt ở khoảng cách $t$ tiết kiệm được $s(\theta) \, t$, và nó thay đổi diện tích một lượng $\frac12 t^2 \sin \theta$. Với $t$ nhỏ, ta có $s(\theta) \, t > \frac12 \Lambda t^2 \sin \theta$. Với các cạnh cong, độ dài tiết kiệm được chỉ thay đổi bởi các số hạng nhỏ so với $t$.
:::

::: answer chk:mnsr-computing
1. Mọi số hạng có thừa số $u_x$ hoặc $u_y$. Phần còn lại là $d_{xx} + d_{yy}$, nên ở đó phương pháp Newton giải phương trình Laplace cho độ thay đổi.
2. Mỗi cạnh có độ dài $t$ tốn $\sqrt2 \, t$, và dây cung cũng vậy, vì nó nằm ngang và có độ dài $\sqrt2 \, t$. Nhát cắt tiết kiệm được $\sqrt2 \, t$.
3. Trên các cạnh của $Q$, hàm này không hữu hạn, nên không có dữ liệu. Ở gần các cạnh, các đạo hàm không có cận nào, và sai số của các sai phân trung tâm cũng vậy.
:::

## Bài tập

::: solution exr:mnsr-right-angle
Tam giác có diện tích $a = \frac12 t^2$, nên $t = \sqrt{2a}$. Theo @eq:mnsr-saved, nhát cắt tiết kiệm được $(2 - \sqrt2) \sqrt{2a} = 2(\sqrt2 - 1) \sqrt{a}$, tức là khoảng $0.82843 \sqrt a$.
:::

::: solution exr:mnsr-half-space
Trường $X = \nu$ có độ dài $1$ và divergence $0$, và nó bằng $\nu_H$ trên $\partial H$. Cho $F$ là một tập so sánh trong $W$ với $P(F; W) < \infty$ và $A = \overline{H \Delta F}$. Lấy $\zeta \in C_c^\infty(W)$ với $0 \le \zeta \le 1$ và $\zeta = 1$ ở gần $A$. Vì $\operatorname{div}(\zeta \nu) = 0$ trên $A$, cả hai tập cho cùng một tích phân của $\operatorname{div}(\zeta \nu)$. Vậy
$$ \int \zeta \, d|D1_H| = \int \zeta \, \nu \cdot \nu_F \, d|D1_F| \le \int \zeta \, d|D1_F| . $$
Ở ngoài $A$, hai độ đo trùng nhau. Do đó $P(H; A) \le P(F; A)$, chính là @eq:mnsr-compact-form.
:::

::: solution exr:mnsr-complement
Nếu $F$ là một tập so sánh cho $E^c$ trong $W$ thì $F^c$ là một tập so sánh cho $E$, vì $E \Delta F^c = E^c \Delta F$. Chu vi không đổi khi lấy phần bù. Vậy $P(E^c; W) = P(E; W) \le P(F^c; W) = P(F; W)$. Điều kiện @eq:mnsr-boundary cũng không đổi.

Nói chung, giao không phải là một tập cực tiểu hóa. Dải trong @ex:mnsr-strip là giao của hai nửa mặt phẳng.
:::

::: solution exr:mnsr-saddle
Ta có $|\nabla u|^2 = 4x_1^2 + 4x_2^2 = 4s^2$ với $s = |x|$. Vậy diện tích là
$$ 2\pi \int_0^\rho s \sqrt{1 + 4s^2} \, ds = \frac\pi6 \Big( (1 + 4\rho^2)^{3/2} - 1 \Big) = \pi\rho^2 + \pi\rho^4 + O(\rho^6) . $$
Ta đã dùng $(1 + q)^{3/2} = 1 + \frac32 q + \frac38 q^2 + O(q^3)$ với $q = 4\rho^2$.
:::

::: solution exr:mnsr-two-planes
Biên mất hai hình tròn, mỗi hình có diện tích $\omega_{n-1} R^{n-1}$. Nó được thêm mặt bên của hình trụ, có diện tích $(n-1) \omega_{n-1} R^{n-2} d$. Chu vi giảm khi và chỉ khi $2R > (n-1) d$, tức là
$$ \frac Rd > \frac{n-1}{2} . $$
Vậy $E$ không phải là một tập cực tiểu hóa trong $\mathbb{R}^n$. Với $n = 2$, điều kiện $2R > d$ là điều kiện của @ex:mnsr-strip với $L = 2R$.
:::

::: solution exr:mnsr-upper-bound
Đặt $B_\rho = B(x, \rho)$. Theo @eq:mnsr-cap-bound cho $E$ và cho phần bù của nó, ta có
$$ P(E; B_\rho) \le \mathcal{H}^{n-1}(E \cap \partial B_\rho) , \qquad P(E; B_\rho) \le \mathcal{H}^{n-1}(\partial B_\rho \setminus E) $$
với hầu hết mọi $\rho < r$. Tổng của hai vế phải là $n \omega_n \rho^{n-1}$. Vậy $P(E; B_\rho) \le \frac12 n \omega_n \rho^{n-1}$. Cho $\rho$ tăng tới $r$ qua các bán kính như vậy. Khi đó $P(E; B_\rho) \to P(E; B_r)$, vì các hình cầu $B_\rho$ lấp đầy $B_r$.

Với $n = 2$, cận này là $\pi r$, một nửa đường tròn. Một nửa mặt phẳng có đường kính $2r$.
:::

::: solution exr:mnsr-infinite-volume
Nếu $\partial E = \emptyset$ thì $\mathbb{R}^n$ là hợp của các tập mở rời nhau $U_1$ và $U_0$ của Mục 11.2. Nó là liên thông và $|E| > 0$, nên $U_1 = \mathbb{R}^n$ và phần bù của $E$ là một tập có độ đo không. Nếu có một điểm $x \in \partial E$ thì $|E| \ge |E \cap B(x, r)| \ge c_n r^n$ với mọi $r > 0$ theo @prop:mnsr-density. Trong cả hai trường hợp, $|E| = \infty$.
:::

::: solution exr:mnsr-revolution
1. Cho $g$ là trơn với giá compact. Đạo hàm của diện tích của $\rho + \varepsilon g$ tại $\varepsilon = 0$ là
$$ 2\pi \int \Big( g \sqrt{1 + \rho'^2} + \frac{\rho \rho' g'}{\sqrt{1 + \rho'^2}} \Big) ds = 2\pi \int g \, \Big( \sqrt{1 + \rho'^2} - \Big( \frac{\rho \rho'}{\sqrt{1 + \rho'^2}} \Big)' \, \Big) ds . $$
Vậy biểu thức trong ngoặc là $0$. Ta có $\big( \rho' (1 + \rho'^2)^{-1/2} \big)' = \rho'' (1 + \rho'^2)^{-3/2}$. Vậy biểu thức trong ngoặc là $(1 + \rho'^2)^{-3/2} \big( (1 + \rho'^2)^2 - \rho'^2 (1 + \rho'^2) - \rho \rho'' \big)$, và nó bằng $(1 + \rho'^2)^{-3/2} (1 + \rho'^2 - \rho\rho'')$. Từ đó ta có phương trình.

Hàm $q = \rho (1 + \rho'^2)^{-1/2}$ có đạo hàm $\rho' (1 + \rho'^2)^{-3/2} (1 + \rho'^2 - \rho\rho'') = 0$. Vậy $q = a$ với một hằng số $a > 0$, và $\rho \ge a$. Phương trình cho $\rho'' = \frac{1 + \rho'^2}{\rho} = \frac{\rho}{a^2}$. Vậy $\rho(s) = c_1 e^{s/a} + c_2 e^{-s/a}$. Điều kiện $\rho^2 - a^2 \rho'^2 = a^2$ cho $4 c_1 c_2 = a^2$, và $\rho > 0$ cho $c_1, c_2 > 0$. Với $c_1 = \frac a2 e^{-b/a}$, đây là $\rho(s) = a \cosh \frac{s-b}{a}$. Mỗi hàm như vậy là một nghiệm.

2. Không. Theo @cor:mnsr-low, một tập cực tiểu hóa trong $\mathbb{R}^3$ với biên khác rỗng là một nửa không gian.
:::

::: solution exr:mnsr-arc
1. Cho $g > 0$ là một nghiệm. Nhân với $\sin \frac{\pi\varphi}{\theta}$ và lấy tích phân từng phần hai lần. Các số hạng biên triệt tiêu, và $\lambda \int g \sin \frac{\pi\varphi}{\theta} = \frac{\pi^2}{\theta^2} \int g \sin \frac{\pi\varphi}{\theta}$. Tích phân này là dương, nên $\lambda = \frac{\pi^2}{\theta^2}$. Với $\lambda$ này, nghiệm là $g = c \sin \frac{\pi\varphi}{\theta}$ với $c > 0$.
2. Trong tọa độ cực, $\Delta u = r^{\alpha-2} (\alpha^2 g + g'')$. Vậy $-g'' = \alpha^2 g$, và phần 1 cho $\alpha = \pm\frac\pi\theta$. Bậc chỉ là $1$ khi $\alpha = 1$, tức là $\theta = \pi$. Khi đó hàm này là một bội của khoảng cách tới bờ của nửa mặt phẳng.
:::

::: solution exr:mnsr-plane
Theo @cor:mnsr-low, $\operatorname{sing}(E) = \emptyset$. Ở gần mỗi điểm, $\partial E$ là một đồ thị trên đường tiếp tuyến của nó, và hàm đó là affine theo @thm:mnsr-lipschitz-smooth. Vậy ở gần mỗi điểm của nó, $\partial E$ là một đoạn thẳng. Cho $l$ là đường thẳng chứa một đoạn thẳng như vậy. Tập các điểm của $\partial E$ trên $l$ mà ở gần chúng $\partial E$ là một phần của $l$ là mở và đóng trong $l$. Vậy $l \subset \partial E$, và $\partial E$ là một hợp của các đường thẳng. Hai đường trong số đó không thể cắt nhau, vì điểm chung không phải là điểm kỳ dị. Vậy mọi đường thẳng này song song với nhau.

Giả sử có ít nhất hai đường thẳng. Chúng không tụ lại, vì mỗi điểm của $\partial E$ có một lân cận chỉ chứa một đoạn thẳng. Vậy có hai đường kề nhau, và dải ở giữa chúng nằm trong $E$ hoặc trong phần bù. Ta có thể giả sử dải nằm trong $E$, vì phần bù của $E$ cũng là một tập cực tiểu hóa. Cho $d$ là bề rộng của nó. Bỏ khỏi $E$ một hình chữ nhật có độ dài $L > d$ trong dải đóng. Phép này tiết kiệm được $2L - 2d > 0$, như trong @ex:mnsr-strip. Đây là một mâu thuẫn, nên $\partial E$ là một đường thẳng. Tập $E$ nằm ở một phía của nó, và $E$ là một nửa mặt phẳng.
:::

::: solution exr:mnsr-difference
Đặt $G(p) = \sqrt{1 + |p|^2}$ và $p_s = \nabla u + s \nabla w$. Khi đó
$$ \nabla G(\nabla v) - \nabla G(\nabla u) = \int_0^1 \frac{d}{ds} \nabla G(p_s) \, ds = A \nabla w , \qquad A(z) = \int_0^1 D^2G(p_s(z)) \, ds . $$
Divergence của vế trái là $0$, vì $u$ và $v$ thỏa mãn phương trình. Ma trận
$$ D^2G(p) = \frac{1}{\sqrt{1 + |p|^2}} \Big( I - \frac{p p^T}{1 + |p|^2} \Big) $$
là đối xứng. Trị riêng của nó theo hướng $p$ là $(1 + |p|^2)^{-3/2}$, và theo các hướng trực giao với $p$ là $(1 + |p|^2)^{-1/2}$. Vậy $A(z)$ là đối xứng và xác định dương.
:::

::: solution exr:mnsr-limit
1. Mỗi tập compact nằm trong $B(0, R_j)$ với $j$ lớn. Vậy @thm:mnsr-compactness với $U = \mathbb{R}^n$ cho một dãy con có giới hạn $E$, và $E$ là một tập cực tiểu hóa trong $\mathbb{R}^n$. Theo phần 4 với $x_j = 0$, ta có $0 \in \partial E$. Vậy $|E \cap B(0, r)| \ge c_n r^n$ và $|B(0, r) \setminus E| \ge c_n r^n$ với mọi $r$, và cả hai thể tích là vô hạn.
2. Các hình cầu $E_j = B(\frac1j e_1, \frac1j)$ có $0 \in \partial E_j$ và $P(E_j) = n \omega_n j^{1-n} \to 0$. Chúng hội tụ tới tập rỗng.
:::

::: solution exr:mnsr-ball-almost
Tập rỗng là một tập so sánh trong một hình cầu lớn, và $P(\emptyset) = 0 < P(B)$. Vậy $B$ không phải là một tập cực tiểu hóa.

Trường $X$ là Lipschitz với $|X| \le 1$, và $X = \nu_B$ trên $\partial B$. Divergence của nó là $\frac n\rho$ với $|y| < \rho$ và $\frac{n-1}{|y|}$ với $|y| > \rho$. Vậy $0 \le \operatorname{div} X \le \frac n\rho$ hầu khắp nơi. Cho $X_h$ là tích chập của $X$ với một hàm làm trơn. Nó là trơn với cùng các cận, và $X_h \to X$ đều. Cho $F$ là một tập so sánh cho $B$ trong hình cầu $W$ với $P(F; W) < \infty$, và lấy $\zeta \in C_c^\infty(W)$ với $0 \le \zeta \le 1$ và $\zeta = 1$ ở gần $\overline{B \Delta F}$. Theo @eq:fper-normal,
$$ \int \zeta \, d|D1_F| - \int \zeta X_h \cdot \nu_B \, d|D1_B| \ge \int_F \operatorname{div}(\zeta X_h) \, dy - \int_B \operatorname{div}(\zeta X_h) \, dy . $$
Hai tập chỉ khác nhau ở nơi $\zeta = 1$. Vậy vế phải là
$$ \int_{F \setminus B} \operatorname{div} X_h \, dy - \int_{B \setminus F} \operatorname{div} X_h \, dy \ge -\frac n\rho |B \setminus F| . $$
Cho $h \to 0$. Khi đó $\int \zeta \, d|D1_B| \le \int \zeta \, d|D1_F| + \frac n\rho |B \Delta F|$, và ở ngoài $\overline{B \Delta F}$, hai độ đo trùng nhau. Đây là @eq:mnsr-almost với $\Lambda = \frac n\rho$ cho mỗi bán kính.

Với $F = \emptyset$ trong một hình cầu lớn, @eq:mnsr-almost nói rằng $n \omega_n \rho^{n-1} \le \Lambda \omega_n \rho^n$, tức là $\Lambda \ge \frac n\rho$.
:::

::: solution exr:mnsr-scherk-newton
Chương trình cho các sai số lớn nhất sau đây.

| số bước trên một cạnh | $L = 1$ | $L = 1.3$ | $L = 1.5$ |
| --- | --- | --- | --- |
| $8$ | $0.00069$ | $0.0101$ | $0.110$ |
| $16$ | $0.00018$ | $0.0036$ | $0.078$ |
| $32$ | $0.00005$ | $0.0009$ | $0.029$ |

Phương pháp Newton cần $4$, $5$ và $6$ bước với $\tau = 10^{-10}$. Với $L = 1.3$, thương cuối cùng của các sai số là $3.94$, nên ta thấy được bậc $2$. Với $L = 1.5$, các thương là $1.4$ và $2.7$, và lưới quá thô để quy tắc này đúng. Gradient lớn nhất là $\sqrt2 \tan L$, tại các góc. Nó là $2.2$ với $L = 1$, $5.1$ với $L = 1.3$ và $19.9$ với $L = 1.5$. Các đạo hàm bậc cao hơn, vốn quyết định sai số của các sai phân, còn tăng nhanh hơn nữa. Khi $L \to \frac\pi2$, chúng không có cận nào.
:::

::: solution exr:mnsr-monotone
Đặt $B_r = B(0, r)$. Theo định lý Sard, áp dụng cho $|y|$ trên $\partial E \setminus \{ 0 \}$, mặt cầu $\partial B_r$ cắt $\partial E$ một cách hoành với hầu hết mọi $r$. Ta lấy một $r$ như vậy, và ta có thể đòi hỏi thêm rằng $p$ khả vi tại $r$. Khi đó $\Gamma = \partial E \cap \partial B_r$ là một siêu mặt trơn compact của mặt cầu. Cho $F$ trùng với $E$ ở ngoài $B_r$, và trong $B_r$ cho nó là nón $\{ sy : y \in E \cap \partial B_r, \, 0 < s < 1 \}$. Ở cả hai phía của mặt cầu, $F$ có vết $E \cap \partial B_r$. Vậy mặt cầu không mang phần nào của chu vi của $F$. Biên trong $B_r$ là nón trên $\Gamma$, và diện tích của nó là
$$ P(F; B_r) = \int_0^r \Big( \frac sr \Big)^{n-2} \mathcal{H}^{n-2}(\Gamma) \, ds = \frac{r}{n-1} \, \mathcal{H}^{n-2}(\Gamma) . $$
Tập $F$ là một tập so sánh, nên $p(r) \le P(F; B_r)$.

Cho $\nabla^T |y|$ là gradient tiếp tuyến trên $\partial E$. Độ dài của nó không quá $1$. Công thức đối diện tích trên phần của $\partial E$ mà ở đó nó khác $0$ cho
$$ p(\sigma) - p(\rho) \ge \int_\rho^\sigma \int_{\partial E \cap \partial B_r} \frac{1}{\big| \nabla^T |y| \big|} \, d\mathcal{H}^{n-2} \, dr \ge \int_\rho^\sigma \mathcal{H}^{n-2}(\partial E \cap \partial B_r) \, dr . $$
Vậy $p'(r) \ge \mathcal{H}^{n-2}(\partial E \cap \partial B_r)$ với hầu hết mọi $r$. Kết hợp lại, $p \le \frac{r}{n-1} p'$.

Theo @prop:mnsr-density, $p > 0$. Hàm $\log p$ không giảm, nên với $\rho < \sigma$,
$$ \log p(\sigma) - \log p(\rho) \ge \int_\rho^\sigma \frac{p'}{p} \, dr \ge (n-1) \log \frac\sigma\rho . $$
Điều này nói rằng $\rho^{1-n} p(\rho) \le \sigma^{1-n} p(\sigma)$.
:::

::: solution exr:mnsr-density-gap
Theo phần 1 của @thm:mnsr-cones, $\Theta(E, x) \ge 1$. Giả sử không có $\varepsilon$ nào như vậy. Khi đó có các tập cực tiểu hóa $E_j$ trong các tập mở $U_j \subset \mathbb{R}^n$ và các điểm $x_j \in \operatorname{sing}(E_j)$ với $\Theta(E_j, x_j) \to 1$. Cho $C_j$ là một nón phóng to của $E_j$ tại $x_j$. Theo @lem:mnsr-singular-limits, nó là một nón cực tiểu hóa kỳ dị, và $P(C_j; B(0, s)) = \Theta(E_j, x_j) \, \omega_{n-1} s^{n-1}$ với mọi $s > 0$.

Theo @thm:mnsr-compactness, một dãy con của $C_j$ hội tụ tới một tập cực tiểu hóa $C$ trong $\mathbb{R}^n$. Ta có $0 \in \operatorname{sing}(C)$ theo @lem:mnsr-singular-limits. Với mọi $s$ trừ đếm được giá trị, $P(C; \partial B(0, s)) = 0$, và vì vậy $P(C; B(0, s)) = \lim_j P(C_j; B(0, s)) = \omega_{n-1} s^{n-1}$. Do đó $\Theta(C, 0) = 1$, và $0$ là một điểm chính quy của $C$ theo @cor:mnsr-regular-cone. Đây là một mâu thuẫn. Nếu $\mathbb{R}^n$ không có tập cực tiểu hóa kỳ dị nào thì không có gì phải chứng minh, và mỗi $\varepsilon$ đều dùng được.
:::

::: solution exr:mnsr-lean
```lean
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Tactic

theorem cut_saves (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : -1 < c) :
    Real.sqrt (a ^ 2 + b ^ 2 - 2 * a * b * c) < a + b := by
  rw [Real.sqrt_lt' (by positivity)]
  nlinarith [mul_pos (mul_pos ha hb) (by linarith : (0 : ℝ) < 1 + c)]
```
Chứng minh so sánh các bình phương: $(a + b)^2 - (a^2 + b^2 - 2abc) = 2ab(1 + c) > 0$. Với $c = \cos \theta$, vế trái là độ dài của dây cung giữa hai điểm ở các khoảng cách $a$ và $b$ trên hai tia. Vậy mỗi nhát cắt qua một góc với $0 < \theta < 180°$ đều tiết kiệm được một phần, cả khi các khoảng cách khác nhau.
:::

::: solution exr:mnsr-plane-of-singular-points
1. Theo phần 2 của @thm:mnsr-dimension-reduction, $\operatorname{sing}(C)$ không có điểm giới hạn nào. Nó bất biến dưới các phép vị tự, nên nó không chứa điểm nào ngoài $0$, và $\operatorname{sing}(C) = \{ 0 \}$. Ta dùng @lem:mnsr-product hai lần: $E$ là một tập cực tiểu hóa, và $\operatorname{sing}(E) = \{ 0 \} \times \mathbb{R}^2$. Trong hình cầu đơn vị đóng, đây là một hình tròn, và độ đo của nó là $\pi$. Số chiều là $2 = (N + 2) - N$. Vậy cận này đạt được.
2. Tập $E$ không đổi dưới các phép tịnh tiến theo $(0, q)$ và dưới các phép vị tự. Vậy $E_{(0,q),r} = E$ với mọi $r$, và nón phóng to duy nhất là $E$. Các điểm $(y, q)$ với $y \ne 0$ là chính quy, nên ở đó nón phóng to là nửa không gian $\{ (z, q') : z \cdot \nu_C(y) < 0 \}$.
3. Điểm $0$ là một tập có độ đo không đối với $\mathcal{H}^2$. Vậy theo @lem:mnsr-content, có một $p \in \operatorname{sing}(K)$ với $p \ne 0$ và một nón phóng to $K^*$ tại $p$ với $\mathcal{H}^2(\operatorname{sing}(K^*)) > 0$. Theo @lem:mnsr-split, sau một phép quay, $K^* = K' \times \mathbb{R}$ và $\operatorname{sing}(K^*) = \operatorname{sing}(K') \times \mathbb{R}$, trong đó $K'$ là một nón cực tiểu hóa trong $\mathbb{R}^{N+1}$. Nếu $\mathcal{H}^1(\operatorname{sing}(K')) = 0$ thì @eq:mnsr-product-cover với $\sigma = 2$ cho $\mathcal{H}^2(\operatorname{sing}(K^*)) = 0$. Vậy $\mathcal{H}^1(\operatorname{sing}(K')) > 0$, và có một điểm $q \ne 0$ trong $\operatorname{sing}(K')$. Theo @lem:mnsr-split, một nón phóng to của $K'$ tại $q$ là $C' \times \mathbb{R}$ với một nón cực tiểu hóa kỳ dị $C'$ trong $\mathbb{R}^N$. Cũng các bán kính đó tại điểm $(q, 0)$ của $K^* = K' \times \mathbb{R}$ cho nón phóng to $C' \times \mathbb{R} \times \mathbb{R} = C' \times \mathbb{R}^2$.
4. Nếu $\operatorname{sing}(K) = \{ 0 \}$ thì không có điểm $p \ne 0$ nào, và nón phóng to tại $0$ lại là $K$. Không bước nào làm số chiều nhỏ đi.
:::
