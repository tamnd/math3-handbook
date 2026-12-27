---
title: "Năng lượng dời"
source: content/G16-symplectic-geometry/11-capacities-hofer/07-hofr-energy.md
source_hash: "68df9bf2"
translator: agent
reviewed_by: ""
---

Mục này trả lời câu hỏi thứ ba của phần mở đầu. Để dời một hình cầu có dung lượng $\pi r^2$ khỏi chính nó, một dòng Hamilton cần một năng lượng nhiều nhất là $\pi r^2$ và ít nhất là $\frac12\pi r^2$. Cận dưới cho thấy khoảng cách Hofer trên $\operatorname{Ham}(\mathbb{R}^{2n})$ là một mêtric.

## Năng lượng của một tập

::: definition def:hofr-displacement-energy (Năng lượng dời) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Cho $A \subseteq \mathbb{R}^{2n}$. Một ánh xạ $\varphi$ *dời* $A$ khỏi chính nó nếu $\varphi(A) \cap A = \emptyset$. **Năng lượng dời** (displacement energy) của $A$ là
$$ e(A) = \inf\{ \lVert \varphi \rVert : \varphi \in \operatorname{Ham}(\mathbb{R}^{2n}),\ \varphi(A) \cap A = \emptyset \} , $$ {#eq:hofr-energy}
với $e(A) = \infty$ nếu không phần tử nào của $\operatorname{Ham}(\mathbb{R}^{2n})$ dời $A$ khỏi chính nó.
:::

Nếu $A \subseteq B$, thì mỗi ánh xạ dời $B$ khỏi chính nó cũng dời $A$ khỏi chính nó, nên $e(A) \le e(B)$. Nếu $\psi \in \operatorname{Ham}(\mathbb{R}^{2n})$, thì $\varphi$ dời $\psi(A)$ khỏi chính nó khi và chỉ khi $\psi^{-1}\varphi\psi$ dời $A$ khỏi chính nó, và hai ánh xạ này có cùng chuẩn. Vậy $e(\psi(A)) = e(A)$. Một tập bị chặn có năng lượng hữu hạn: một phép tịnh tiến được cắt về ánh xạ đồng nhất ở xa dời nó khỏi chính nó. Một tập không bị chặn có năng lượng $\infty$. Thật vậy, $\varphi_H$ giữ cố định mỗi điểm ở ngoài giá của $H$, và một tập không bị chặn có những điểm như vậy.

## Một cận trên cho hình cầu

Phần mở đầu đã đưa hình cầu $B^{2n}(r)$ đi bằng một phép tịnh tiến với năng lượng $4r^2$. Một phép trượt làm tốt hơn. Nó đưa mỗi đường thẳng $p_1 = \text{hằng số}$ đi một đoạn vừa đủ để ra khỏi hình cầu trên đường thẳng đó, và hình cầu thì mảnh ở gần đỉnh và đáy của nó.

::: proposition prop:hofr-displace-ball (Dời một hình cầu khỏi chính nó) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Với mỗi $r > 0$ ta có $e(B^{2n}(r)) \le \pi r^2$.
:::

::: proof
Cho $\eta > 0$ và $r_1 = r + \eta$. Chọn một hàm trơn $\chi$ trên $\mathbb{R}$ có các giá trị trong $[0, 1]$, với $\chi = 1$ trên $[-r, r]$ và $\chi = 0$ ở ngoài $(-r - \frac{\eta}{2}, r + \frac{\eta}{2})$. Một hàm như vậy tồn tại theo @prop:pou-cutoff. Cho
$$ f(p) = \int_{-\infty}^{p} 2\sqrt{r_1^2 - v^2}\,\chi(v) \, dv . $$ {#eq:hofr-shear-profile}
Hàm dưới dấu tích phân là trơn, vì $\chi$ bằng $0$ gần $v = \pm r_1$, và nó không âm. Vậy $f$ là trơn và tăng, và $0 \le f \le \int_{-r_1}^{r_1} 2\sqrt{r_1^2 - v^2}\,dv = \pi r_1^2$.

Viết $z = (q_1, p_1, z')$ với $z' \in \mathbb{R}^{2n-2}$. Chọn các hàm cắt $\chi_2(q_1)$, $\chi_3(p_1)$ và $\chi_4(z')$ có các giá trị trong $[0, 1]$ và có giá compact, với $\chi_2 = 1$ khi $|q_1| \le 4r_1$, $\chi_3 = 1$ khi $|p_1| \le r_1$ và $\chi_4 = 1$ khi $|z'| \le r_1$. Cho
$$ H(z) = f(p_1)\,\chi_2(q_1)\,\chi_3(p_1)\,\chi_4(z') . $$ {#eq:hofr-shear-hamiltonian}
Khi đó $0 \le H \le \pi r_1^2$, nên $\lVert \varphi_H \rVert \le \operatorname{osc} H \le \pi r_1^2$.

Trên hình hộp mà ở đó cả ba hàm cắt bằng $1$, trường của $H$ là $f'(p_1)\,\partial_{q_1}$. Ở đây ta dùng $X_H = (\partial H/\partial p, -\partial H/\partial q)$, điều suy ra từ $i_{X_H}\omega_0 = dH$. Cho $z \in B^{2n}(r)$, và cho $c = \sqrt{r^2 - p_1^2}$. Khi đó $|q_1| < c$, $|p_1| < r$ và $|z'| < r$. Đường cong $t \mapsto (q_1 + t f'(p_1), p_1, z')$ ở lại trong hình hộp với $0 \le t \le 1$, vì $|q_1| + f'(p_1) < r + 2r_1 < 4r_1$. Vậy nó là quỹ đạo của $z$, và
$$ \varphi_H(z) = (q_1 + f'(p_1), p_1, z') , \qquad q_1 + f'(p_1) > -c + 2\sqrt{r_1^2 - p_1^2} > c . $$ {#eq:hofr-shear-image}
Một điểm của hình cầu với tọa độ $p_1$ có $|q_1| < c$. Vậy $\varphi_H(z)$ không nằm trong hình cầu, và $\varphi_H$ dời $B^{2n}(r)$ khỏi chính nó. Cho $\eta \to 0$.
:::

@fig:hofr-displace cho thấy phép trượt trong mặt phẳng của $(q_1, p_1)$. Đĩa di chuyển sang phải, và mỗi dây cung nằm ngang di chuyển một đoạn bằng hai lần nửa dây cung của một đĩa hơi lớn hơn.

::: figure fig:hofr-displace {fig=g16-hofr-displace width=0.95}
(a) Đĩa $q^2 + p^2 < 1$, màu xám, và ảnh của nó dưới phép trượt $(q, p) \mapsto (q + f'(p), p)$ với $r_1 = 1.1$, được vẽ bằng đường viền. Ảnh nằm ở bên phải đĩa. (b) Các hàm $f'$, nét đứt, và $f$, nét liền, trên khoảng $-1.2 \le p \le 1.2$. Giá trị lớn nhất của $f$ nhỏ hơn $\pi r_1^2$ một chút.
:::

## Hai diện tích bằng nhau

Cận dưới cần một ánh xạ symplectic từ một đĩa lên một miền có hình dạng khác. Ở số chiều $2$ một ánh xạ symplectic là một ánh xạ giữ nguyên diện tích và hướng, và bổ đề sau cho những ánh xạ như vậy với các miền nằm giữa hai đồ thị.

::: lemma lem:hofr-graph-region (Các miền giữa hai đồ thị) {lean="none: Mathlib has no symplectic embeddings"}
Cho $J$ là một khoảng mở, và cho $f_1 < f_2$ là các hàm trơn trên $J$ với $\int_J (f_2 - f_1) = A < \infty$. Cho $V = \{ (t, s) : t \in J,\ f_1(t) < s < f_2(t) \}$. Khi đó $V$ và đĩa mở có diện tích $A$ vi phôi symplectic với nhau đối với dạng $dt \wedge ds$.
:::

::: proof
Cho $\alpha$ là đầu trái của $J$, có thể là $-\infty$. Ánh xạ
$$ \Lambda(t, s) = \Bigl( \int_\alpha^t (f_2 - f_1) ,\ \frac{s - f_1(t)}{f_2(t) - f_1(t)} \Bigr) $$ {#eq:hofr-region-map}
là một song ánh trơn từ $V$ lên hình chữ nhật $(0, A) \times (0, 1)$. Thành phần thứ nhất $u$ của nó có $du = (f_2 - f_1)\,dt$. Thành phần thứ hai $v$ của nó có $dv = ds/(f_2 - f_1) + g\,dt$ với một hàm $g$ nào đó. Vậy $du \wedge dv = dt \wedge ds$. Ánh xạ ngược là trơn, vì đạo hàm khả nghịch. Đĩa mở có diện tích $A$ và tâm $0$ là miền nằm giữa $-\sqrt{\rho^2 - t^2}$ và $\sqrt{\rho^2 - t^2}$ trên $(-\rho, \rho)$, với $\pi\rho^2 = A$. Vậy cả $V$ lẫn đĩa đều vi phôi symplectic với hình chữ nhật.
:::

## Bất đẳng thức năng lượng và dung lượng

::: theorem thm:hofr-energy-capacity (Bất đẳng thức năng lượng và dung lượng) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Với mỗi $A \subseteq \mathbb{R}^{2n}$ ta có $w_G(A) \le 2e(A)$.
:::

::: proof
Ta có thể giả sử $e(A) < \infty$. Cho $\varphi \in \operatorname{Ham}(\mathbb{R}^{2n})$ dời $A$ khỏi chính nó, cho $\psi \colon U \to \mathbb{R}^{2n}$ là một phép nhúng symplectic với $\psi(B^{2n}(r)) \subseteq A$, và cho $\delta > 0$. Ta chứng tỏ $\pi r^2 \le 2\lVert \varphi \rVert + 4\delta$. Điều này cho định lý.

*Bước 1: miền.* Lấy $K$ từ @lem:hofr-flat-time, và mở rộng nó bằng $0$ ra mọi $t \in \mathbb{R}$. Khi đó $K$ là trơn trên $\mathbb{R} \times \mathbb{R}^{2n}$, dòng $\varphi^t$ của nó xác định với mọi $t$, $\varphi^t = \mathrm{id}$ với $t \le 0$ và $\varphi^t = \varphi$ với $t \ge 1$. Cho $\Delta = \lVert \varphi \rVert + 2\delta$, và cho $\delta' = \frac{\delta}{6}$. Có $t_0 > 0$ với $K_t = 0$ khi $t \le t_0$ và khi $t \ge 1 - t_0$. Cho $M(t) = \max K_t \ge 0$ và $m(t) = \min K_t \le 0$. Các hàm này liên tục, và chúng bằng $0$ ở ngoài $[t_0, 1 - t_0]$.

Theo @thm:weierstrass-approximation có các đa thức $p_1$ và $p_2$ với $M + \delta' < p_1 < M + 3\delta'$ và $-m + \delta' < p_2 < -m + 3\delta'$ trên $[0, 1]$. Cho $\sigma$ là một hàm trơn trên $\mathbb{R}$ có các giá trị trong $[0, 1]$, $\sigma = 1$ trên $[t_0, 1 - t_0]$, và $\sigma = 0$ với $t \le \frac{t_0}{2}$ và $t \ge 1 - \frac{t_0}{2}$. Cho $a = \sigma p_1$ và $b = -\sigma p_2$, cả hai được mở rộng bằng $0$. Khi đó $a$ và $b$ là trơn, và
$$ b \le m \le 0 \le M \le a , \qquad a - b < M - m + 6\delta' < \lVert \varphi \rVert + \delta + \delta = \Delta . $$ {#eq:hofr-envelope}
Ở đây $M - m = \operatorname{osc} K_t < \lVert \varphi \rVert + \delta$ theo @lem:hofr-flat-time. Cho $I = \int_0^1 (a - b) \, dt < \Delta$.

Nếu $\pi r^2 \le 2\Delta$, thì không có gì phải chứng minh. Nếu không, cho $T = (\pi r^2 + I - \Delta)/(2\Delta) > 0$, và cho
$$ V = \{ (t, s) : -T < t < 1 + T,\ a(t) < s < \Delta + b(t) \} . $$ {#eq:hofr-fold-region}
Diện tích của nó là $(1 + 2T)\Delta - I = \pi r^2$. Theo @lem:hofr-graph-region có một vi phôi symplectic $\beta$ từ đĩa $D(r)$ có bán kính $r$ lên $V$.

*Bước 2: phép treo.* Trên $\mathbb{R}^{2n} \times \mathbb{R}^2$ với dạng $\omega_0 + dt \wedge ds$ cho
$$ \Phi(w, t, s) = \bigl( \varphi^t(w),\ t,\ s - K_t(\varphi^t(w)) \bigr) . $$ {#eq:hofr-suspension}
Ánh xạ $\Phi$ là một vi phôi, với ánh xạ ngược $(y, t, s) \mapsto ((\varphi^t)^{-1}(y), t, s + K_t(y))$. Ta kiểm tra rằng nó là symplectic. Cho $y = \varphi^t(w)$. Vi phân của thành phần thứ nhất là $d\varphi^t(dw) + X_{K_t}(y)\,dt$, theo @eq:hflw-time-flow. Dạng $\omega_0$ kéo lùi thành
$$ \omega_0 + \omega_0\bigl( d\varphi^t(\cdot), X_{K_t} \bigr) \wedge dt = \omega_0 - d_w(K_t \circ \varphi^t) \wedge dt . $$ {#eq:hofr-suspension-pullback}
Ở đây $d_w$ là vi phân chỉ theo biến $w$, và ta đã dùng $(\varphi^t)^*\omega_0 = \omega_0$ và $i_{X_{K_t}}\omega_0 = dK_t$. Thành phần cuối có $ds - d_w(K_t \circ \varphi^t) - (\partial_t(K_t \circ \varphi^t))\,dt$. Vậy $dt \wedge ds$ kéo lùi thành $dt \wedge ds - dt \wedge d_w(K_t \circ \varphi^t)$. Hai số hạng thêm triệt tiêu nhau. Với một dấu cộng trong @eq:hofr-suspension hai số hạng này sẽ cộng lại, và $\Phi$ sẽ không là symplectic.

Cho $(w, t, s) \in \psi(B^{2n}(r)) \times V$, và cho $s' = s - K_t(\varphi^t(w))$. Vì $m(t) \le K_t \le M(t)$, các cận @eq:hofr-envelope cho $0 < s' < \Delta$.

*Bước 3: phép cuốn.* Cho $\ell = 1 + T$, và trên dải $\mathbb{R} \times (0, \Delta)$ cho
$$ \Theta(t, s) = \sqrt{\ell(\Delta - s)/\pi}\; e^{2\pi i t/\ell} . $$ {#eq:hofr-wrap}
Trong tọa độ cực $(\rho, \theta)$ ta có $\pi\rho^2 = \ell(\Delta - s)$ và $\theta = 2\pi t/\ell$. Vậy $\Theta$ kéo lùi dạng $\rho\,d\rho \wedge d\theta = \frac{1}{2\pi}\,d(\pi\rho^2) \wedge d\theta$ thành $\frac{1}{2\pi}(-\ell\,ds) \wedge (2\pi/\ell)\,dt = dt \wedge ds$. Ảnh của nó nằm trong đĩa mở có diện tích $\ell\Delta$. Nó là một vi phôi symplectic địa phương, và $\Theta(t, s) = \Theta(t', s')$ khi và chỉ khi $s = s'$ và $t - t'$ là một bội của $\ell$.

*Bước 4: phép nhúng.* Cho $\Gamma = (\mathrm{id} \times \Theta) \circ \Phi \circ (\psi \times \beta)$ trên $B^{2n}(r) \times D(r)$, tập này chứa hình cầu $B^{2n+2}(r)$. Nó là một hợp thành của các ánh xạ symplectic. Nó là đơn ánh. Cho hai điểm có cùng ảnh. Ảnh của chúng dưới $\Phi \circ (\psi \times \beta)$ là $(y, t, s')$ và $(y, t', s')$ với $t' - t$ là một bội của $\ell$. Cả $t$ và $t'$ đều nằm trong $(-T, 1 + T)$, một khoảng có độ dài $1 + 2T < 2\ell$. Nếu $t \ne t'$, ta có thể giả sử $t' = t + \ell$. Khi đó $t < 1 + T - \ell = 0$ và $t' > -T + \ell = 1$. Do đó $y = \varphi^t(w) = w \in A$ và $y = \varphi^{t'}(w') = \varphi(w') \in \varphi(A)$. Điều này không thể xảy ra, vì $\varphi$ dời $A$ khỏi chính nó. Vậy $t = t'$, và tính đơn ánh của $\Phi$, $\psi$ và $\beta$ cho thấy hai điểm trùng nhau.

Vậy $\Gamma$ nhúng $B^{2n+2}(r)$ vào $\mathbb{R}^{2n} \times \{\pi|\zeta|^2 < \ell\Delta\}$. Sau một hoán vị các cặp tọa độ, tập này là một hình trụ $Z(R)$ với $\pi R^2 = \ell\Delta$. Theo @thm:nsqz-gromov ở số chiều $2n + 2$,
$$ \pi r^2 \le \ell\Delta = \Delta + T\Delta = \tfrac12(\pi r^2 + I + \Delta) . $$ {#eq:hofr-energy-end}
Vậy $\pi r^2 \le I + \Delta < 2\Delta = 2\lVert \varphi \rVert + 4\delta$.
:::

@fig:hofr-fold cho thấy các Bước 1 và 3 với một $T$ nhỏ. Hai đầu của miền chồng lên nhau sau phép cuốn. Phía trên đầu trái các ánh xạ là ánh xạ đồng nhất, và phía trên đầu phải chúng là $\varphi$. Vì $\varphi$ dời $A$ khỏi chính nó, hai lớp không gặp nhau.

::: figure fig:hofr-fold {fig=g16-hofr-fold width=0.95}
(a) Miền $V$ nằm giữa đồ thị của $a$ và đồ thị của $\Delta + b$ với $-T < t < 1 + T$, cùng với các đường thẳng đứng nét đứt tại $t = 0$ và $t = 1$. Ở ngoài $[0, 1]$ miền này là dải $0 < s < \Delta$. (b) Ảnh của nó dưới phép cuốn $\Theta$. Đường thẳng $s = 0$ được đưa đến đường tròn nét đứt. Ảnh nằm giữa đường cong ngoài và vòng trong. Hai đầu của miền chồng lên nhau trong hình quạt màu xám.
:::

Chứng minh này là của Lalonde và McDuff, hai người đã dùng nó trên mọi đa tạp symplectic [@lalondemcduff1995]. Phiên bản của ta dùng định lý của Gromov trong $\mathbb{R}^{2n+2}$, nên nó chỉ dùng được trong $\mathbb{R}^{2n}$. Ý tưởng là một ánh xạ dời một tập khỏi chính nó, khi được chạy như một dòng, cho phép một miền của mặt phẳng thêm vào chồng lên chính nó. Nhờ vậy miền này đặt vừa phía trên một đĩa nhỏ hơn. Năng lượng chặn diện tích của đĩa này, và định lý của Gromov cấm một diện tích nhỏ hơn $\pi r^2$. Một phép nhúng symplectic đặt hai phần của một tập phân thớ nằm phía trên cùng một phần của đáy, với các thớ rời nhau, được gọi là **phép gấp symplectic** (symplectic folding).

## Mêtric Hofer là một mêtric

::: corollary cor:hofr-nondegenerate (Tính không suy biến) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Cho $\varphi \in \operatorname{Ham}(\mathbb{R}^{2n})$ với $\varphi \ne \mathrm{id}$. Khi đó $\lVert \varphi \rVert > 0$. Vậy khoảng cách Hofer là một mêtric trên $\operatorname{Ham}(\mathbb{R}^{2n})$, và nó bất biến khi nhân bên trái và khi nhân bên phải.
:::

::: proof
Cho $\varphi(x) \ne x$. Do tính liên tục, có $\rho > 0$ sao cho hình cầu $B$ có tâm $x$ và bán kính $\rho$ thỏa mãn $\varphi(B) \cap B = \emptyset$. Một phép tịnh tiến biến $B^{2n}(\rho)$ thành $B$, nên $w_G(B) \ge \pi\rho^2$. Theo @thm:hofr-energy-capacity, $\pi\rho^2 \le 2e(B) \le 2\lVert \varphi \rVert$. Phần còn lại là @cor:hofr-bi-invariant.
:::

Với hình cầu hai cận cho $\frac12\pi r^2 \le e(B^{2n}(r)) \le \pi r^2$. Trong $\mathbb{R}^{2n}$ không cần đến thừa số $2$: Hofer chứng minh $w_G(A) \le e(A)$, và do đó $e(B^{2n}(r)) = \pi r^2$ [@hofer1990]. Với một đa tạp symplectic đóng $M$, Usher chứng minh bất đẳng thức tối ưu $c_{HZ}(A) \le e(A)$ với mọi tập mở $A \subseteq M$, trong đó $e$ được định nghĩa trong $M$ [@usher2010]. Lalonde và McDuff chứng minh rằng khoảng cách Hofer là một mêtric trên $\operatorname{Ham}(M)$ với mọi đa tạp symplectic $M$ [@lalondemcduff1995]. Chứng minh của ta không đạt tới các kết quả này.

Năng lượng đo giá của một chuyển động, và Chương 2 đã nói rằng chương này sẽ đo giá đó. Với một hình cầu câu trả lời là dung lượng, sai khác nhiều nhất là thừa số $2$ của chứng minh của ta.

::: check chk:hofr-energy
1. Tính $e(\lambda A)$ theo $e(A)$ với $\lambda > 0$.
2. Trong chứng minh của @prop:hofr-displace-ball, những điểm nào của đĩa có bán kính $1$ di chuyển xa nhất, và đi được bao xa, nếu $\eta$ nhỏ?
3. Trong Bước 4, vì sao cần có $1 + 2T < 2\ell$?
:::
