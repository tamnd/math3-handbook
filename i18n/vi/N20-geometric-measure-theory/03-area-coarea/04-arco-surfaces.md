---
title: "Đường cong, đồ thị và đa tạp con"
source: content/N20-geometric-measure-theory/03-area-coarea/04-arco-surfaces.md
source_hash: "81bca9f1"
translator: agent
reviewed_by: ""
---

Các cuốn sách trước có bốn định nghĩa của độ dài và diện tích. Chúng dùng đường gấp khúc cho các đường cong, tích phân cho các đồ thị, hình nón cho mặt cầu và dạng thể tích cho các đa tạp con. Cả bốn đều là độ đo Hausdorff.

::: proposition prop:arco-surfaces (Một độ đo cho các đường cong và các mặt)

1. Cho $a < b$ và cho $\gamma \colon [a, b] \to \mathbb{R}^N$ Lipschitz. Độ dài của $\gamma$ là $\int_a^b |\gamma'(t)| \, dt$. Nếu $\gamma$ là đơn ánh, số này là $\mathcal{H}^1(\gamma([a, b]))$.
2. Cho $U \subset \mathbb{R}^m$ mở và cho $u \colon U \to \mathbb{R}$ Lipschitz trên mỗi tập con compact của $U$. Với mọi tập đo được $A \subset U$, ta có
$$ \mathcal{H}^m \big( \{ (x, u(x)) : x \in A \} \big) = \int_A \sqrt{1 + |Du|^2} \, dx . $$ {#eq:arco-graph}
3. Độ đo mặt $\sigma$ của $S^{n-1}$, $n \ge 1$, thỏa mãn $\sigma(A) = \mathcal{H}^{n-1}(A)$ với mỗi tập Borel $A \subset S^{n-1}$. Nói riêng, $\mathcal{H}^{n-1}(S^{n-1}) = n \omega_n$.
4. Cho $M \subset \mathbb{R}^N$ là một đa tạp con nhúng có định hướng, có số chiều $m \ge 1$, với mêtric của $\mathbb{R}^N$. Khi đó $\int_M h \, dV_g = \int_M h \, d\mathcal{H}^m$ với mọi hàm liên tục $h$ trên $M$ có giá compact.
:::

::: proof
*Phần 1.* Các tọa độ của $\gamma$ là Lipschitz, do đó liên tục tuyệt đối. Vậy $\gamma(t) - \gamma(s) = \int_s^t \gamma'$ theo @thm:ldiff-ftc, và $|\gamma(t) - \gamma(s)| \le \int_s^t |\gamma'|$. Tổng trên một phân hoạch cho thấy độ dài không quá $\int_a^b |\gamma'|$. Với chiều ngược lại, chia $[a, b]$ thành $j$ phần bằng nhau. Gọi $g_j$ là hàm mà trên mỗi phần bằng tỉ sai phân không đổi $\frac{\gamma(t_i) - \gamma(t_{i-1})}{t_i - t_{i-1}}$. Khi đó $\int_a^b |g_j|$ là độ dài của đường gấp khúc, nên nó không quá độ dài của $\gamma$. Nếu $\gamma$ khả vi tại $t$, thì $g_j(t) \to \gamma'(t)$ dọc theo các $j$ mà $t$ không là điểm chia của phân hoạch. Tại hầu hết mọi $t$, điều này đúng với mọi $j$. Mọi $|g_j|$ đều không quá hằng số của $\gamma$, nên $\int |g_j| \to \int |\gamma'|$ theo định lý hội tụ bị trội (@thm:mct-dominated). Khẳng định cuối là công thức diện tích với $m = 1$, trong đó $J\gamma = |\gamma'|$.

*Phần 2.* Ánh xạ $f(x) = (x, u(x))$ là đơn ánh, và $Jf = \sqrt{1 + |Du|^2}$. Đây là @thm:arco-area trên tập mở $U$.

*Phần 3.* Với $n = 1$, cả hai độ đo cho giá trị $1$ tại mỗi điểm trong hai điểm $1$ và $-1$. Cho $n \ge 2$ và gọi $B$ là hình cầu đơn vị mở của $\mathbb{R}^{n-1}$. Ánh xạ $\Phi(p) = (p, \sqrt{1 - |p|^2})$ là một song ánh từ $B$ lên nửa trên mở của mặt cầu. Cho $A$ là một tập con Borel của nửa mặt cầu này, và $P = \Phi^{-1}(A)$. Sai khác một tập có độ đo $0$, hình nón $C_A$ là ảnh của $(0, 1) \times P$ qua ánh xạ đơn ánh $F(r, p) = r \Phi(p)$. Vì $|\Phi|^2 = 1$, vectơ $\Phi$ là một vectơ đơn vị trực giao với mọi $\partial_i \Phi$. Các cột của $DF$ là $\Phi$ và $r \, \partial_i \Phi$. Vậy $JF = r^{n-1} J\Phi$, và
$$ \sigma(A) = n |C_A| = n \int_0^1 r^{n-1} \, dr \int_P J\Phi \, dp = \mathcal{H}^{n-1}(A) $$ {#eq:arco-cone}
theo công thức diện tích cho $F$ và cho $\Phi$ và định lý Tonelli. Nửa dưới là một ảnh đối xứng. Xích đạo có độ đo $0$ đối với $\sigma$, vì hình nón của nó nằm trong một siêu phẳng. Nó là mặt cầu đơn vị của $\mathbb{R}^{n-1}$, một tập có độ đo Lebesgue $0$ ở đó, nên độ đo $\mathcal{H}^{n-1}$ của nó cũng bằng $0$. Tổng cộng là $n \omega_n$ theo @prop:cvar-sphere-area.

*Phần 4.* Cho $\varphi$ là một bản đồ trên một tập mở $V \subset M$ phù hợp với định hướng, và cho $\psi = \varphi^{-1} \colon \varphi(V) \to \mathbb{R}^N$. Trong bản đồ này, mêtric có các phần tử $g_{ij} = \partial_i \psi \cdot \partial_j \psi$, nên $\sqrt{\det(g_{ij})} = J\psi$. Nếu $h$ có giá nằm trong $V$, thì @eq:stk-volume-chart và @eq:arco-change-injective cho
$$ \int_M h \, dV_g = \int_{\varphi(V)} h(\psi(x)) \, J\psi(x) \, dx = \int_V h \, d\mathcal{H}^m , $$
trước hết với $h \ge 0$ và sau đó với $h = h^+ - h^-$. Một hàm $h$ tổng quát là một tổng hữu hạn các hàm thuộc loại này, nhờ một phân hoạch đơn vị (@thm:pou-partition-exists).
:::

Theo phần 2, độ đo mặt của N11 trên biên của một miền Lipschitz cũng là $\mathcal{H}^{n-1}$. Thật vậy, trong mỗi bản đồ nó là tích phân của $\sqrt{1 + |\nabla \psi|^2}$ (@eq:esb-surface), và một phép quay các trục không làm thay đổi độ đo Hausdorff nào. Theo phần 3, độ đo $\sigma$ trong tọa độ cực (@thm:cvar-polar) là $\mathcal{H}^{n-1}$ trên mặt cầu.

@fig:arco-graph cho thấy sự tương phản với đèn lồng. Các mảnh phẳng tiếp xúc với đồ thị. Vậy chúng có độ dốc đúng, và tổng diện tích của chúng hội tụ tới tích phân @eq:arco-graph.

::: figure fig:arco-graph {fig=n20-arco-graph width=0.75}
Đồ thị của $u(x, y) = \frac14 (2 + x^2 - y^2)$ trên hình vuông đơn vị, với các hình bình hành tiếp xúc tại tâm của $16$ ô. Hình bình hành nằm trên một ô $Q$ có tâm $c$ có diện tích $\sqrt{1 + |Du(c)|^2} \, |Q|$. Tổng các diện tích này là $1.0779$, và diện tích của đồ thị là $1.0790$ (cả hai đã làm tròn).
:::

::: example ex:arco-torus (Mặt xuyến)
Cho $0 < a < R$. Một đường tròn bán kính $a$ có tâm cách trục $x_3$ một khoảng $R$ quay quanh trục này. Mặt thu được có ánh xạ
$$ f(s, t) = \big( (R + a \cos s) \cos t , \, (R + a \cos s) \sin t , \, a \sin s \big) , \qquad s, t \in [0, 2\pi) . $$
Ánh xạ này là đơn ánh. Các vectơ $\partial_s f$ và $\partial_t f$ trực giao, có độ dài $a$ và $R + a \cos s$. Vậy
$$ \mathcal{H}^2(\text{mặt xuyến}) = \int_0^{2\pi} \! \int_0^{2\pi} a (R + a \cos s) \, ds \, dt = 4 \pi^2 a R . $$ {#eq:arco-torus}
Với $R = 2$ và $a = 1$, số này là $8\pi^2 = 78.96$ (đã làm tròn).
:::

::: example ex:arco-archimedes (Mặt cầu từ một mặt trụ)
Dời mỗi điểm của mặt trụ $x_1^2 + x_2^2 = 1$, $|x_3| < 1$, theo phương ngang về phía trục cho đến khi nó gặp mặt cầu đơn vị. Trong tọa độ, ta có
$$ f(\theta, z) = \big( \sqrt{1 - z^2} \cos \theta , \, \sqrt{1 - z^2} \sin \theta , \, z \big) , \qquad 0 \le \theta < 2\pi , \ |z| < 1 . $$
Ở đây $\partial_\theta f$ có độ dài $\sqrt{1 - z^2}$. Vectơ $\partial_z f$ trực giao với nó, và có độ dài $\sqrt{ \frac{z^2}{1 - z^2} + 1 } = \frac{1}{\sqrt{1 - z^2}}$. Vậy $Jf = 1$, và ánh xạ bảo toàn mọi diện tích. Mặt cầu bỏ đi hai cực có diện tích $2\pi \cdot 2 = 4\pi$. Phần của mặt cầu nằm giữa hai mặt phẳng song song có diện tích chỉ phụ thuộc vào khoảng cách giữa chúng: nó bằng $2\pi$ lần khoảng cách này.

Hàm $\sqrt{1 - z^2}$ không Lipschitz trên $(-1, 1)$, nhưng nó Lipschitz trên các tập con compact. Đó là tất cả những gì ta cần.
:::

::: check chk:arco-surfaces
1. Cho $\gamma(t) = (\cos t, \sin t)$ trên $[0, 4\pi]$. Độ dài của $\gamma$ là bao nhiêu, và $\mathcal{H}^1$ của ảnh của nó là bao nhiêu?
2. Đồ thị phẳng của $u(x) = c \cdot x$ trên một tập $A \subset \mathbb{R}^2$ có diện tích $5|A|$. Số $|c|$ là bao nhiêu?
3. Trong các phần của mặt cầu đơn vị nằm giữa hai mặt phẳng song song cách nhau $\frac12$, phần nào có diện tích lớn nhất?
:::
