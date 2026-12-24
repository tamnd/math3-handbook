---
title: "Lời giải"
source: content/N20-geometric-measure-theory/10-varifolds-allard/solutions.md
source_hash: "886fc1da"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vrfd-opening
1. Tổng không đổi khi ta quay mặt phẳng một góc $72°$, nên nó bằng $0$, và hình sao cân bằng. Nó không phải là mạng ngắn nhất. Hai đoạn thẳng kề nhau tạo góc $72°$, nhỏ hơn $120°$, và một điểm nối ba mới làm mạng ngắn hơn. Ngay cả bốn cạnh của ngũ giác cũng ngắn hơn: $4 \cdot 2 \sin 36° = 4.7023 < 5$.
2. Hai vectơ đơn vị tạo góc $90°$ có tổng với độ dài $\sqrt2$. Vectơ thứ ba chỉ theo hướng ngược lại. Vậy $u_1 + u_2 + u_3$ có độ dài $\sqrt2 - 1$ và chỉ vào trong góc vuông, dọc theo đường phân giác của nó. Theo @eq:vrfd-three-rate, một chuyển động của $p$ theo hướng này làm độ dài nhỏ đi.
3. Đường tròn nhỏ cắt hai đường chéo bốn lần. Đây là một số chẵn, nên sau một vòng ta ở cùng phía như lúc đầu. Hai hình quạt đối diện tạo thành tập đó.
:::

::: answer chk:vrfd-varifolds
1. Nó là $\sqrt2$, vì bình phương là $2 \sin^2 90° = 2$. Đây là giá trị lớn nhất cho hai đường thẳng, vì $2 \sin^2 \beta \le 2$.
2. Mỗi đường răng cưa có độ dài $\sqrt{1 + a^2}$, nên giới hạn có khối lượng này.
3. Nó là một độ đo Radon trên $\mathbb{R}^2 \times \mathbf{G}(2, 1)$, nên nó là một varifold. Nó không khả trường. Tập mang trọng lượng là $I$, và tiếp tuyến của tập này nằm ngang.
:::

::: answer chk:vrfd-first-variation
1. Với $X = e$, nó bằng $0$. Với $X = \zeta e$, đạo hàm là $DX = e \otimes \nabla \zeta$, nên $\operatorname{div}_S X = \nabla \zeta \cdot P_S e$.
2. Cho $\tau$ chỉ từ trái sang phải và cho $p$ là điểm chính giữa. Theo @eq:vrfd-segment, nửa trái cho $2 X(p) \cdot \tau$ và nửa phải cho $-X(p) \cdot \tau$. Tổng là $X(p) \cdot \tau$. Một chuyển động sang trái làm nửa nặng ngắn hơn.
3. Ta có $\delta V(X) = 2 \int x \cdot X \, d\mathcal{H}^2$. Đại lượng này âm với một trường chỉ vào trong hình cầu. Diện tích giảm.
:::

::: answer chk:vrfd-monotonicity
1. Hàm $\gamma$ không tăng, nên $\gamma(\frac{|y|}{r})$ không giảm khi $r$ tăng. Thừa số $q$ không âm.
2. Nếu $0$ không thuộc giá thì mật độ là $0$. Trong trường hợp còn lại, nó ít nhất là $1$ theo phần 3 của @cor:vrfd-density, và không quá $1.9$ theo phần 1. Nó không nhất thiết là số nguyên. Một mặt phẳng có mật độ $1$, và ba nửa mặt phẳng có $\frac32$.
3. Khối lượng của $B(x, r)$ là $\pi r^2$ với $r$ nhỏ, và $\frac{\pi r^2}{2r} \to 0$. Vậy mật độ là $0$. Với $X$ có giá compact trong phần trong và một vectơ đơn vị $\tau \in S$, ta có $\delta V(X) = \int_D \partial_\tau (X \cdot \tau) = 0$. Vậy $V$ là dừng ở đó.
:::

::: answer chk:vrfd-compactness
1. Khối lượng là tích phân của một hàm dương không phụ thuộc vào $S$, và các độ đo là dương. Vậy không có gì triệt tiêu nhau ở giới hạn. Chu vi là biến phân toàn phần của độ đo vectơ $D1_E$, và ở đó các pháp tuyến ngược nhau triệt tiêu nhau.
2. Mặt phẳng $T$ với số bội $2$.
3. Cận cho biến phân bậc nhất. Theo @ex:vrfd-zigzag-variation, nó là $(2k-1)\sqrt2 + 2$, và đại lượng này không bị chặn.
:::

::: answer chk:vrfd-excess
1. Trong cận $|\delta V(X)| \le \Lambda \int |X| \, d\lVert V \rVert$ cho trường $X = \varphi^2 w$. Với các đoạn thẳng đứng của một đường bậc thang, không có cận nào như vậy.
2. Cận cho khối lượng không đúng. Khối lượng vào khoảng $2 \omega_m r^m$. Khẳng định 3 sai, vì các hình cầu $B(y, \frac r8)$ cũng chứa các phần của cả hai mặt phẳng.
3. Số $\eta$ nói những điểm nào là tốt, và trọng lượng của các điểm khác không quá $\frac C\eta E$. Trong Bước 3, số này phải nhỏ hơn trọng lượng của một hình cầu bán kính $\varepsilon_1$. Vậy $\delta$ phụ thuộc vào cả $\eta$ và $\varepsilon_1$. Hằng số $C$ trong các khẳng định không được phụ thuộc vào $h$, nên $\eta$ không được phụ thuộc vào $\varepsilon_1$.
:::

::: answer chk:vrfd-allard
1. Trong một hình cầu nhỏ, đồ thị của $f$ gần với đồ thị của $a l$. Độ dốc $a \, DH(0)$ của nó không nhỏ đi cùng với $\theta$. Đối với $T$, độ dôi luôn ở gần một bội của $a^2 |DH(0)|^2$. Đối với $T'$, chỉ còn lại sự thay đổi của độ dốc.
2. Việc chọn $\theta$ với $(2 C_2 + 1) \theta^2 \le \theta^{2 \alpha}$ trong chứng minh của @thm:vrfd-decay. Với $\alpha = 1$, không có $\theta$ nào như vậy.
3. Có. Thương $\frac{\lVert V \rVert(B(0, r))}{\omega_m r^m}$ tiến tới $1$ khi $r \to 0$. Vậy @thm:vrfd-allard-mass áp dụng được cho một hình cầu nhỏ $B(0, r)$, với $\Lambda = 0$.
:::

::: answer chk:vrfd-singular
1. Nếu ta chia $V$ cho một hàm $g(x)$ thì biến phân bậc nhất trở thành $\int \frac1g \operatorname{div}_S X \, dV$, và không có gì chặn nó. Với một hằng số $k$, vectơ $\vec H$ vẫn như cũ.
2. Tập kỳ dị là $\{0\}$. Các phép vị tự tâm $0$ đưa $V$ thành chính nó, nên $V$ là varifold tiếp xúc duy nhất tại $0$.
3. Có, theo lập luận trong câu trả lời thứ ba cho @thm:vrfd-allard.
:::

::: answer chk:vrfd-computing
1. Tổng là $\frac12 N \times \big( (c - b) + (a - c) + (b - a) \big) = 0$. Ba đỉnh có thể cùng di chuyển theo một vectơ, và khi đó diện tích không thay đổi.
2. Gradient bằng $0$ lúc bắt đầu. Vậy bước 3 trả về hai đường chéo ngay lập tức, với độ dài $2 \sqrt2$.
3. Danh sách các ô không bao giờ thay đổi, nên mặt là một cái ống trong mọi bước. Chương trình dừng khi một tam giác ở cổ nhỏ hơn $\sigma$. Để được hai hình tròn, nó sẽ phải cắt cổ và bịt hai lỗ.
:::

## Bài tập

::: solution exr:vrfd-position
Với $X(y) = y$, đạo hàm là ma trận đơn vị, nên $\operatorname{div}_S X = \operatorname{tr} P_S = m$. Với $X(y) = Ay$, nó là $\operatorname{tr}(P_S A)$, cùng một số tại mọi điểm.
:::

::: solution exr:vrfd-segment
Cho $\ell = |b - a|$. Đường thẳng tiếp xúc là $S = \mathbb{R}\tau$ tại mọi điểm, và $\operatorname{div}_S X = \tau \cdot DX \tau$. Đây là đạo hàm của $s \mapsto \tau \cdot X(a + s \tau)$ tại điểm $a + s \tau$. Vậy
$$ \delta \mathbf{v}(M)(X) = \int_0^\ell \frac{d}{ds} \big( \tau \cdot X(a + s\tau) \big) \, ds = \tau \cdot X(b) - \tau \cdot X(a) . $$
:::

::: solution exr:vrfd-five-rays
Cho $\theta$ là trọng số của tia đầu tiên. Các vectơ $e_2$ và $-e_2$ triệt tiêu nhau. Hai vectơ kia có tổng $-\sqrt2 e_1$. Theo @eq:vrfd-balance, varifold là dừng khi và chỉ khi $\theta = \sqrt2$.

Trong $B(0, r)$, mỗi tia có độ dài $r$, và $\omega_1 r = 2r$. Vậy mật độ tại $0$ là một nửa tổng các trọng số, $\frac{4 + \sqrt2}{2} = 2.7071$.
:::

::: solution exr:vrfd-cone-density
Một nón với đường sinh $r$ và bán kính đáy $r \sin \beta$ có diện tích $\pi r \cdot r \sin \beta$. Đây là diện tích của $M \cap B(0, r)$. Vậy mật độ tại $0$ là $\sin \beta < 1$.

Varifold là nguyên, và $0$ thuộc giá của nó. Nếu nó là dừng thì mật độ của nó tại $0$ sẽ ít nhất là $1$ theo phần 3 của @cor:vrfd-density. Vậy nó không dừng. Dù vậy, thương của các khối lượng vẫn là hằng, vì mọi mặt phẳng tiếp xúc chứa hướng tới $0$.
:::

::: solution exr:vrfd-line
Tập $\mathbf{G}(1, 1)$ có một điểm, nên $V$ được cho bởi độ đo trọng lượng $\mu$ của nó. Điều kiện $\delta V = 0$ nói rằng $\int \zeta' \, d\mu = 0$ với mọi $\zeta \in C_c^1(U)$.

Cố định $\chi \in C_c(U)$ với $\int \chi \, dx = 1$, và cho $c = \int \chi \, d\mu$. Với $g \in C_c(U)$, hàm $g - (\int g \, dx) \chi$ có tích phân $0$. Vậy nó là đạo hàm của một hàm $\zeta \in C_c^1(U)$. Do đó $\int g \, d\mu = c \int g \, dx$. Vậy $\mu$ là $c$ lần độ đo Lebesgue, và $c \ge 0$ vì $\mu \ge 0$.
:::

::: solution exr:vrfd-far-line
Phần của đường thẳng trong $B(x, \sigma)$ có độ dài $2l$ với $l = \sqrt{\sigma^2 - d^2}$, và hình cầu $B(x, \rho)$ không gặp đường thẳng. Vậy thương tăng thêm $\frac{2l}{\sigma}$.

Với vế kia, cho $t$ là độ dài cung tính từ điểm gần $x$ nhất. Phần của $y - x$ trực giao với đường thẳng có độ dài $d$, và $|y - x|^2 = d^2 + t^2$. Với $m = 1$, tích phân @eq:vrfd-increase là
$$ \int_{-l}^{l} \frac{d^2}{(d^2 + t^2)^{3/2}} \, dt = \Big[ \frac{t}{\sqrt{d^2 + t^2}} \Big]_{-l}^{l} = \frac{2l}{\sigma} . $$
:::

::: solution exr:vrfd-no-compact
Giả sử giá $M$ là compact. Chọn $\chi \in C_c^1(\mathbb{R}^n)$ với $\chi = 1$ trong một lân cận của $M$, và cho $X(y) = \chi(y) y$. Khi đó $\operatorname{div}_S X = m$ trên $M$ theo @exr:vrfd-position. Vậy $0 = \delta V(X) = m \lVert V \rVert(\mathbb{R}^n)$, và $V = 0$.
:::

::: solution exr:vrfd-hull
Cho $\overline{B}(z, R)$ là một hình cầu đóng chứa $K$, và cho $R' > R$. Lấy một hàm $h$ lớp $C^1$ trên $\mathbb{R}$, không giảm, bằng $0$ với $t \le R'^2$ và dương với $t > R'^2$. Cho $w = y - z$ và $X(y) = h(|w|^2) w$. Nhân $X$ với một hàm thuộc $C_c^1(\mathbb{R}^n)$ bằng $1$ ở gần $M$. Điều này không làm thay đổi $X$ ở gần $M$, và giá của tích là một tập con compact của $\mathbb{R}^n \setminus K$.

Đạo hàm của $X$ là $h \cdot 1 + 2 h' \, w \otimes w$. Vậy trên $M$
$$ \operatorname{div}_S X = m h(|w|^2) + 2 h'(|w|^2) \, |P_S w|^2 \ge m h(|w|^2) . $$
Tích phân của nó là $\delta V(X) = 0$. Do đó $h(|y - z|^2) = 0$ với hầu hết mọi $y$, và $\lVert V \rVert$ không có khối lượng ở ngoài $\overline{B}(z, R')$. Cho $R' \to R$. Khi đó $M \subset \overline{B}(z, R)$. Điều này đúng với mọi hình cầu đóng chứa $K$, và giao của chúng là bao lồi.
:::

::: solution exr:vrfd-sphere
Cho $m = n - 1$, và cho $\tau_1, \dots, \tau_m$ là các trường tiếp xúc, trực chuẩn tại mỗi điểm. Từ $\tau_i \cdot y = 0$ trên mặt cầu, ta được $D_{\tau_i} \tau_i \cdot y = - \tau_i \cdot \tau_i = -1$. Đường pháp tuyến tại $y$ có vectơ đơn vị $\frac yR$. Vậy phần pháp tuyến của $D_{\tau_i} \tau_i$ là $- \frac{y}{R^2}$, và tổng là
$$ \vec H = - \frac{(n - 1) \, y}{R^2} , \qquad |\vec H| = \frac{n - 1}{R} . $$

Cho $A$ là diện tích của mặt cầu. Với $X(y) = y$ ở gần mặt cầu, vế trái của @eq:vrfd-mean-curvature là $\int \operatorname{div}_S X = (n - 1) A$. Vế phải là $\int \frac{n - 1}{R^2} |y|^2 = (n - 1) A$.
:::

::: solution exr:vrfd-many-planes
Cho $T = \mathbb{R}^2 \times \{0\}$. Với $\psi \in C_c(\mathbb{R}^3 \times \mathbf{G}(3, 2))$, ta có một tổng Riemann:
$$ \int \psi \, dV_k = \frac1k \sum_{i=1}^k \int_{\mathbb{R}^2} \psi \big( (z, \tfrac ik), T \big) \, dz \to \int_0^1 \int_{\mathbb{R}^2} \psi \big( (z, t), T \big) \, dz \, dt . $$
Vậy $V = \mu \otimes \delta_T$, trong đó $\mu$ là thể tích trong lớp $0 < x_3 < 1$.

Varifold $V$ là dừng vì nó là giới hạn của các varifold dừng (@thm:vrfd-compactness). Nó không khả trường. Một hình cầu bán kính $r$ có trọng lượng không quá $\frac43 \pi r^3$, nên mật độ $\Theta^2$ bằng $0$ ở mọi nơi. Nhưng một varifold khả trường có mật độ dương tại hầu hết mọi điểm. Trong @thm:vrfd-rectifiability, giả thiết về mật độ không đúng. Trong @thm:vrfd-integral-compactness, các varifold phải là nguyên, còn $V_k$ có số bội $\frac1k$.
:::

::: solution exr:vrfd-union
Biến phân bậc nhất là tuyến tính theo varifold: $\delta(V + W)(X) = \delta V(X) + \delta W(X)$. Vậy tổng của hai varifold dừng là dừng.

Với hợp, điều này sai. Cho $u_1, u_2, u_3$ là các vectơ đơn vị trong mặt phẳng với tổng $0$. Cho $M_1$ là ba tia theo các hướng này, và cho $M_2 = \mathbb{R} u_1$. Cả hai varifold là dừng. Hợp gồm bốn tia theo các hướng $u_1, u_2, u_3, -u_1$. Tổng của các vectơ này là $-u_1 \ne 0$, nên theo @eq:vrfd-balance, hợp không dừng. Tổng $\mathbf{v}(M_1) + \mathbf{v}(M_2)$ có số bội $2$ trên tia chung, còn hợp chỉ có $1$ ở đó.
:::

::: solution exr:vrfd-minimal-equation
Trường $\frac{\nabla u}{W}$ thuộc lớp $C^1$ và có divergence $0$. Nhân với hàm $\varphi^2 (u - c) \in C_c^1(B(0, r))$ rồi tích phân từng phần:
$$ 0 = \int \frac{\nabla u}{W} \cdot \nabla \big( \varphi^2 (u - c) \big) \, dx = \int \varphi^2 \frac{|\nabla u|^2}{W} \, dx + 2 \int \varphi (u - c) \frac{\nabla u \cdot \nabla \varphi}{W} \, dx . $$
Cho $A$ là vế trái của khẳng định. Theo bất đẳng thức Cauchy-Schwarz, ta có
$$ A \le 2 \int \frac{\varphi |\nabla u|}{\sqrt W} \cdot \frac{|\nabla \varphi| \, |u - c|}{\sqrt W} \, dx \le 2 A^{1/2} \Big( \int |\nabla \varphi|^2 \, \frac{(u - c)^2}{W} \, dx \Big)^{1/2} . $$
Nếu $A = 0$ thì không có gì phải chứng minh. Trong trường hợp còn lại, hãy chia cho $A^{1/2}$ rồi bình phương.
:::

::: solution exr:vrfd-best-plane
Cho $\mu = \lVert V \rVert$. Theo @eq:vrfd-plane-distance, ta có
$$ r^m E(x, r, T) = 2m \, \mu(B(x, r)) - 2 \operatorname{tr}(Q P_T) . $$
Vậy độ dôi nhỏ nhất khi $\operatorname{tr}(Q P_T)$ lớn nhất. Ma trận $Q$ là đối xứng. Cho $v_1, \dots, v_n$ là một cơ sở trực chuẩn gồm các vectơ riêng với các giá trị riêng $q_1 \ge \dots \ge q_n$. Khi đó $\operatorname{tr}(Q P_T) = \sum_k q_k c_k$ với $c_k = |P_T v_k|^2$. Các số $c_k$ nằm trong $[0, 1]$ và có tổng $\operatorname{tr} P_T = m$. Vậy giá trị lớn nhất có thể là $q_1 + \dots + q_m$, và mặt phẳng sinh bởi $v_1, \dots, v_m$ đạt giá trị này.

*Ba đoạn thẳng.* Cho $u_1, u_2, u_3$ là các vectơ đơn vị. Khi đó $Q = r \sum_i u_i \otimes u_i$. Ma trận này không đổi qua một phép quay góc $120°$, nên nó là một bội của ma trận đơn vị. Vết của nó là $3r$. Vậy cả hai giá trị riêng là $\frac32 r$, mọi đường thẳng là một đường thẳng tốt nhất, và
$$ E(x, r, T) = \frac1r \Big( 2 \cdot 3r - 2 \cdot \frac32 r \Big) = 3 . $$
:::

::: solution exr:vrfd-rectangle
Chương trình kết thúc với độ dài $3.2321$ cho danh sách trong (a), với một nút cho cạnh trái và một nút cho cạnh phải. Với danh sách trong (c), độ dài là $3.5981$.

*Các công thức.* Trong mạng thứ nhất, các đoạn thẳng nghiêng có chiều cao $\frac12$, nên mỗi đoạn có độ dài $\frac{1}{\sqrt3}$ và bề rộng $\frac{1}{2 \sqrt3}$. Đoạn thẳng ở giữa có độ dài $w - \frac{1}{\sqrt3}$. Vậy mạng này tồn tại với $w > \frac{1}{\sqrt3}$ và có độ dài $w + \sqrt3$. Mạng thứ hai là mạng thứ nhất cho một hình chữ nhật có chiều rộng $1$ và chiều cao $w$. Nó tồn tại với $1 > \frac{w}{\sqrt3}$ và có độ dài $1 + \sqrt3 w$.

Cả hai tồn tại với $\frac{1}{\sqrt3} < w < \sqrt3$. Hiệu của các độ dài là $(1 + \sqrt3 w) - (w + \sqrt3) = (\sqrt3 - 1)(w - 1)$. Vậy với $w > 1$ mạng thứ nhất ngắn hơn, với $w < 1$ là mạng thứ hai, và với hình vuông thì chúng bằng nhau. Đoạn thẳng ở giữa của mạng ngắn hơn song song với các cạnh dài.
:::

::: solution exr:vrfd-isoperimetric
*Phần 1.* Lấy một trường $X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$ với $X(y) = y$ ở gần $M$. Khi đó $\operatorname{div}_S X = m$ trên $M$. Với $\vec H = 0$, @eq:vrfd-smooth cho
$$ m A = \int_{\partial M} y \cdot \nu \, d\mathcal{H}^{m-1} \le R L , $$ {#eq:vrfd-area-length}
vì $|y| = R$ và $|\nu| = 1$ trên $\partial M$. Có dấu bằng khi và chỉ khi $y \cdot \nu = R$ trên $\partial M$, tức là $\nu = \frac yR$. Vậy $M$ gặp mặt cầu theo góc vuông. Hình tròn phẳng qua $0$ có tính chất này. Phần của mặt dây xích $x_1^2 + x_2^2 = \cosh^2 x_3$ với $|x_3| \le z_0$ cũng có tính chất này, trong đó $z_0 \tanh z_0 = 1$.

*Phần 2.* Biên của $M$ nằm trên mặt cầu. Vậy $\mathbf{v}(M)$ là một varifold nguyên dừng trong hình cầu mở $B(0, R)$, và $0$ thuộc giá của nó. Theo @eq:vrfd-lower-mass với $\Lambda = 0$, ta có $A \ge \omega_m R^m$. Vậy $R \le (\frac{A}{\omega_m})^{1/m}$, và phần 1 cho
$$ L \ge \frac{m A}{R} \ge m \, \omega_m^{1/m} A^{1 - \frac1m} . $$
:::

::: solution exr:vrfd-lean
Từ $w = -(u + v)$, ta được $|u + v| = |w| = 1$. Vậy $1 = |u + v|^2 = |u|^2 + 2 \, u \cdot v + |v|^2 = 2 + 2 \, u \cdot v$, và $u \cdot v = -\frac12$. Chứng minh trong Lean có cùng các bước. Theo tính đối xứng, điều tương tự đúng với hai cặp kia.

```lean
import Mathlib.Analysis.InnerProductSpace.Basic

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Two of three unit vectors with the sum `0` have the inner product `-1/2`. -/
theorem inner_eq_neg_half {u v w : E} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) (hw : ‖w‖ = 1)
    (h : u + v + w = 0) : inner ℝ u v = -1 / 2 := by
  have h1 : ‖u + v‖ = 1 := by
    rw [eq_neg_of_add_eq_zero_left h, norm_neg, hw]
  have h2 := norm_add_sq_real u v
  rw [h1, hu, hv] at h2
  linarith
```
:::

::: solution exr:vrfd-density-limit
Cho $\mu_j = \lVert V_j \rVert$ và $\mu = \lVert V \rVert$. Theo @thm:vrfd-compactness, $V$ cũng có độ cong trung bình bị chặn bởi $\Lambda$. Cho $\overline{B}(x, 2r) \subset U$ và $0 < s < r$. Với $j$ lớn, ta có $|x_j - x| < s$, và phần 1 của @cor:vrfd-density cho
$$ \Theta^m(\mu_j, x_j) \, \omega_m r^m \le e^{\Lambda r} \mu_j(B(x_j, r)) \le e^{\Lambda r} \mu_j \big( \overline{B}(x, r + s) \big) . $$
Lấy giới hạn trên khi $j \to \infty$. Theo @eq:vrfd-weights-limit, giới hạn trên của vế phải không quá $e^{\Lambda r} \mu(\overline{B}(x, r + s))$. Bây giờ cho $s \to 0$. Các hình cầu đóng co lại về $\overline{B}(x, r)$, nên
$$ \limsup_j \Theta^m(\mu_j, x_j) \le e^{\Lambda r} \, \frac{\mu(\overline{B}(x, r))}{\omega_m r^m} . $$
Khi $r \to 0$, vế phải tiến tới $\Theta^m(\mu, x)$.

*Một bất đẳng thức ngặt.* Lấy hai mặt phẳng của @ex:vrfd-two-planes và $x_j = (0, 0, \frac1j)$. Các mật độ tại $x_j$ là $1$, và giới hạn có mật độ $2$ tại $0$.
:::

::: solution exr:vrfd-harmonic-decay
Cho $w$ là một trong các hàm $\partial_i h - \partial_i h(0)$. Nó điều hòa ở gần hình cầu đơn vị đóng $B$, và $w(0) = 0$. Các thành phần của $\nabla h - \nabla l$ là các hàm này. Vậy chỉ cần chứng minh bất đẳng thức cho $w^2$ rồi cộng theo $i$. Ta có thể giả sử $w$ không bằng $0$ ở mọi nơi.

*Các tích phân trên mặt cầu.* Với $r, s \in (0, 1]$, cho $S(r, s) = \int_{\partial B} w(r\xi) w(s\xi) \, d\mathcal{H}^{m-1}(\xi)$. Các hàm $z \mapsto w(rz)$ và $z \mapsto w(sz)$ điều hòa ở gần $B$. Đạo hàm của $w(sz)$ dọc theo pháp tuyến ngoài tại $\xi \in \partial B$ là $s \frac{\partial}{\partial s} w(s\xi)$. Vậy công thức Green cho hai hàm này nói rằng
$$ s \, \frac{\partial S}{\partial s} = r \, \frac{\partial S}{\partial r} . $$
Như một hàm của $\log r$ và $\log s$, tích phân $S$ có hai đạo hàm riêng bằng nhau. Vậy nó chỉ phụ thuộc vào tổng: $S(r, s) = F(rs)$ với một hàm liên tục $F$ trên $(0, 1]$.

*Tính lồi.* Số $\varphi(r) = F(r^2)$ là tích phân của $w(r\xi)^2$ trên $\partial B$. Nó dương. Nếu nó bằng $0$ với một $r$ nào đó thì $w = 0$ trong hình cầu bán kính $r$ theo nguyên lý cực đại, và ở mọi nơi trong $B$ vì $w$ là giải tích. Theo bất đẳng thức Cauchy-Schwarz, $F(rs)^2 \le F(r^2) F(s^2)$. Vậy hàm liên tục $g(t) = \log F(e^t)$ là lồi trên $(-\infty, 0]$. Từ $w(0) = 0$ ta được $|w(z)| \le C |z|$ và $F(r^2) \le C' r^2$. Vậy hàm lồi $g(t) - t$ bị chặn trên khi $t \to -\infty$. Một hàm như vậy không giảm. Do đó $\frac{F(t)}{t}$ không giảm, và
$$ \varphi(\theta r) \le \theta^2 \varphi(r) \qquad \text{với } 0 < r \le 1 . $$ {#eq:vrfd-sphere-decay}

*Các hình cầu.* Trong tọa độ cực
$$ \int_{B(0, \theta)} w^2 \, dz = \theta^m \int_0^1 r^{m-1} \varphi(\theta r) \, dr \le \theta^{m+2} \int_0^1 r^{m-1} \varphi(r) \, dr = \theta^{m+2} \int_{B(0, 1)} w^2 \, dz . $$

*Dấu bằng.* Nếu $h$ là một đa thức bậc không quá $2$ thì $w$ là tuyến tính và $\varphi(\theta r) = \theta^2 \varphi(r)$. Vậy có dấu bằng. Ngược lại, dấu bằng trong khẳng định cho dấu bằng với mỗi $w$, rồi trong @eq:vrfd-sphere-decay với mọi $r \in (0, 1]$, theo tính liên tục. Vậy hàm không giảm $\frac{F(t)}{t}$ có cùng giá trị tại $\theta^2 t$ và $t$ với mọi $t \le 1$. Nó là một hằng số $c$, và $S(r, s) = c \, rs$. Cho $a = \nabla w(0)$. Chia $S(r, s)$ cho $s$ rồi cho $s \to 0$. Khi đó $\int_{\partial B} w(r\xi) \, (a \cdot \xi) = c r$. Chia điều này cho $r$ rồi cho $r \to 0$ để được $\int_{\partial B} (a \cdot \xi)^2 = c$. Vậy
$$ \int_{\partial B} \big( w(r\xi) - r \, a \cdot \xi \big)^2 \, d\mathcal{H}^{m-1}(\xi) = c r^2 - 2 c r^2 + c r^2 = 0 , $$
và $w(z) = a \cdot z$. Do đó mọi $\partial_i h$ là đa thức bậc không quá $1$, và $h$ có bậc không quá $2$.

*Số mũ.* Với một đồ thị có độ dốc nhỏ, độ dôi với mặt phẳng tốt nhất gần với một bội của tích phân ở vế trái. Vậy hệ số $\theta^{2\alpha}$ trong @thm:vrfd-decay nói chung không thể tốt hơn $\theta^2$. Hàm điều hòa $z_1^2 - z_2^2$ có đúng hệ số này. Mặt yên ngựa của @ex:vrfd-saddle cho thấy cùng tốc độ đó, và đồ thị cực tiểu của $\log \frac{\cos x_2}{\cos x_1}$ trong @fig:vrfd-decay cũng vậy.
:::
