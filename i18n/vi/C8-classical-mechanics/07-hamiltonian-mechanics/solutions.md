---
title: "Lời giải"
source: content/C8-classical-mechanics/07-hamiltonian-mechanics/solutions.md
source_hash: "df6ff5b5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hmec-opening
1. $p = m\ell^2v + b$. Nghịch đảo là $v = (p - b)/(m\ell^2)$, và nó trơn. Vậy $L$ là siêu chính quy.
2. $p = mv/\sqrt{1 - v^2/c_0^2}$. Đạo hàm $m(1 - v^2/c_0^2)^{-3/2}$ của nó dương, và $p \to \pm\infty$ khi $v \to \pm c_0$. Vậy ánh xạ là một song ánh lên $\mathbb{R}$. Từ $p^2(1 - v^2/c_0^2) = m^2v^2$ ta được $v = p/\sqrt{m^2 + p^2/c_0^2}$.
3. Với $p_x = mx'$ và $p_y = my'$ ta có $r' = (xx' + yy')/r$ và $r^2\theta' = xy' - yx'$. Vậy $p_r = (xp_x + yp_y)/r$ và $p_\theta = xp_y - yp_x$.
:::

::: answer chk:hmec-legendre
1. $\sinh v = p$ cho $v = \operatorname{arsinh}p$ và $\cosh v = \sqrt{1 + p^2}$. Vậy $g(p) = p\operatorname{arsinh}p - \sqrt{1 + p^2}$.
2. Biến đổi của $\frac14v^4$ là $\frac34\lvert p\rvert^{4/3}$ theo @ex:hmec-quartic. Với $v = 2$ dấu bằng chỉ xảy ra tại $p = f'(2) = 8$, khi cả hai vế bằng $16$.
3. Với $p > 0$ cực đại đạt tại $v = \ln p$, với giá trị $p\ln p - p$. Với $p = 0$ cận trên đúng là $0$, và nó không đạt được. Với $p < 0$ nó là $+\infty$, như $v \to -\infty$ cho thấy. Điều kiện về độ tăng không thỏa mãn: $e^v/\lvert v\rvert \to 0$ khi $v \to -\infty$.
:::

::: answer chk:hmec-equations
1. $q' = p$ và $p' = -\nu^2q$ cho $q = a\cos\nu t$ và $p = -a\nu\sin\nu t$. Trạng thái đi trên elip $\nu^2q^2 + p^2 = \nu^2a^2$. Với $p > 0$ tọa độ $q$ tăng, nên nó chạy theo chiều kim đồng hồ.
2. Theo @ex:hmec-quartic và phần 3 của @prop:hmec-legendre-involution, $L = \frac14v^4 - U(q)$. Nó không chính quy, vì $W = 3v^2$ bằng $0$ tại $v = 0$. Vậy @def:hmec-hamiltonian-function không bao gồm nó.
3. Không. Dọc theo mỗi nghiệm $H$ không đổi. Nếu nghiệm từ $z$ dần tới $z_*$, thì $H(z) = H(z_*)$ vì $H$ liên tục. Nếu điều này đúng với mọi $z$ gần $z_*$, thì $H$ là hằng gần $z_*$ và mọi trạng thái ở đó đều nghỉ. Vậy chúng không dần tới $z_*$.
:::

::: answer chk:hmec-symplectic
1. $q' = q$ và $p' = -p$, nên $X_H = q\,\partial_q - p\,\partial_p$ và dòng là $(q, p) \mapsto (e^tq, e^{-t}p)$. Các đường cong là các nhánh của các hyperbol $qp = \text{const}$, bốn nửa trục và trạng thái nghỉ $(0, 0)$.
2. $F^*(dq \wedge dp) = d(-p) \wedge dq = dq \wedge dp$. Hàm $H'$ phải thỏa mãn $H'(-p, q) = \frac12(p^2 + \nu^2q^2)$. Vậy $H'(q, p) = \frac12(q^2 + \nu^2p^2)$.
3. $\nabla F = u_3e_3$, nên $X_H(u) = u_3\,e_3 \times u$. Hai cực và mọi điểm của xích đạo $u_3 = 0$ đứng yên. Hai nửa của mặt cầu quay theo hai chiều ngược nhau.
:::

::: answer chk:hmec-liouville
1. $q' = p$ và $p' = 0$, nên $\Phi_t(q, p) = (q + tp, p)$. Hình vuông đi tới hình bình hành có các đỉnh $(0, 0)$, $(1, 0)$, $(1 + t, 1)$ và $(t, 1)$. Diện tích của nó là $1$.
2. $c = b/m = 0.3$, nên hệ số là $e^{-3} \approx 0.050$.
3. Có. Một ánh xạ tuyến tính $M$ đưa dạng này thành $\det M\,dq \wedge dp$, và ở đây $\det M = 1$. Với $n = 1$, giữ nguyên diện tích có hướng và giữ nguyên $\omega$ là như nhau.
:::

::: answer chk:hmec-recurrence
1. Không. Miền $D$ sẽ là cả đường thẳng, hoặc một tập như $(0, \infty)$ mà ánh xạ đưa vào chính nó, và các tập này không bị chặn.
2. Với $x \in (\frac12, 1)$ mọi lần lặp $x/2^k$ với $k \ge 1$ đều nhỏ hơn $\frac12$. Giả thiết về thể tích không thỏa mãn, vì $\lvert\det D\Phi\rvert = \frac12$.
3. $V/a^d = 1/0.01 = 100$, nên $1 \le k \le 100$.
:::

::: answer chk:hmec-examples
1. $16m\ell^2\nu = 50.08$, vậy khoảng $50.1$ theo đơn vị kg m$^2$/s, cũng chính là jun nhân giây.
2. $L = \frac12m(r'^2 + r^2\theta'^2 + r^2\sin^2\theta\,\varphi'^2)$. Vậy $H = \dfrac{1}{2m}\Bigl( p_r^2 + \dfrac{p_\theta^2}{r^2} + \dfrac{p_\varphi^2}{r^2\sin^2\theta} \Bigr)$.
3. $H = \frac12\bigl( p_x^2 + (p_y - x)^2 + p_z^2 \bigr)$ không chứa $y$, nên $p_y' = 0$. Vì $p_y = y' + x$, ta có $y' = p_y - x$. Tại $x = p_y$ vận tốc không có thành phần $y$. Vậy $p_y$ là tọa độ thứ nhất của tâm đường tròn, ở đây là $1$.
:::

## Lời giải

::: solution exr:hmec-polar
$L = \frac12m(r'^2 + r^2\theta'^2) - U(r)$ cho $p_r = mr'$ và $p_\theta = mr^2\theta'$. Với $r' = p_r/m$ và $\theta' = p_\theta/(mr^2)$,
$$ H = p_rr' + p_\theta\theta' - L = \frac{p_r^2}{2m} + \frac{p_\theta^2}{2mr^2} + U(r) . $$
Các phương trình Hamilton là
$$ r' = \frac{p_r}{m} , \qquad \theta' = \frac{p_\theta}{mr^2} , \qquad p_r' = \frac{p_\theta^2}{mr^3} - U'(r) , \qquad p_\theta' = 0 . $$
Động lượng $p_\theta$ không đổi.
:::

::: solution exr:hmec-shifted-quadratic
$f'(v) = av + b = p$ cho $v = (p - b)/a$. Khi đó
$$ g(p) = pv - \tfrac12av^2 - bv = (p - b)v - \tfrac12av^2 = \frac{(p - b)^2}{2a} . $$
Với biến đổi thứ hai, giải $g'(p) = (p - b)/a = v$, nên $p = av + b$. Giá trị là $pv - g(p) = av^2 + bv - \frac12av^2 = \frac12av^2 + bv = f(v)$.
:::

::: solution exr:hmec-natural
Với một dạng toàn phương $T_2 = \frac12\sum W_{ij}v^iv^j$ ta có $\sum v^i\,\partial T_2/\partial v^i = 2T_2$, và với một dạng tuyến tính $\sum v^i\,\partial T_1/\partial v^i = T_1$. Với một hệ tự nhiên $E = 2T - (T - U) = T + U$, và $H$ là hàm này theo các biến $(q, p)$. Với $L = T_2 + T_1 - U$ ta được
$$ E = 2T_2 + T_1 - (T_2 + T_1 - U) = T_2 + U . $$
Số hạng tuyến tính không xuất hiện trong $E$. Nhưng nó làm thay đổi các động lượng, và do đó làm thay đổi $H(q, p)$.
:::

::: solution exr:hmec-half-time
Độ phân kỳ là $-0.2$, nên diện tích bằng $e^{-0.2t}$ lần diện tích ban đầu. Nó bằng một nửa tại $t = 5\ln2 \approx 3.47$. Hệ số này là như nhau với mọi miền, theo @prop:hmec-damped với $n = 1$ và $c = 0.2$.
:::

::: solution exr:hmec-involution
Vì $f'' > 0$, $f'$ tăng ngặt, và nó nhận mọi giá trị thực. Vậy $f'(v) = p$ có đúng một nghiệm $v(p)$, và $v$ thuộc lớp $C^1$ với $v'(p) = 1/f''(v(p))$ theo định lý hàm ngược. Khi đó
$$ g'(p) = v + pv'(p) - f'(v)v'(p) = v , \qquad g''(p) = v'(p) = \frac{1}{f''(v)} > 0 . $$
Hàm $g'$ nhận mọi giá trị thực $v$, cụ thể là tại $p = f'(v)$. Vậy công thức dùng được cho $g$. Giá trị của nó tại $v$ là $vp - g(p)$ với $g'(p) = v$, tức là với $p = f'(v)$. Nó bằng $vp - (pv - f(v)) = f(v)$.
:::

::: solution exr:hmec-charge
Viết $v_i = (p_i - eA_i)/m$. Nửa thứ nhất của các phương trình Hamilton là $x_i' = \partial H/\partial p_i = v_i$. Nửa thứ hai là
$$ p_i' = -\frac{\partial H}{\partial x_i} = e\sum_jv_j\frac{\partial A_j}{\partial x_i} - e\frac{\partial\phi}{\partial x_i} . $$
Dọc theo chuyển động $\frac{d}{dt}A_i = \partial A_i/\partial t + \sum_jv_j\,\partial A_i/\partial x_j$. Từ $mv_i = p_i - eA_i$,
$$ mv_i' = e\Bigl( -\frac{\partial\phi}{\partial x_i} - \frac{\partial A_i}{\partial t} \Bigr) + e\sum_jv_j\Bigl( \frac{\partial A_j}{\partial x_i} - \frac{\partial A_i}{\partial x_j} \Bigr) . $$
Ngoặc thứ nhất là thành phần $E_i$ của điện trường. Với $i = 1$ tổng là $v_2(\partial_1A_2 - \partial_2A_1) - v_3(\partial_3A_1 - \partial_1A_3) = v_2B_3 - v_3B_2$, thành phần thứ nhất của $\mathbf{v} \times \mathbf{B}$. Hai thành phần còn lại suy ra bằng một hoán vị vòng quanh của các chỉ số.
:::

::: solution exr:hmec-levels
Vì $\frac12p^2 \ge 0$ và $-\cos q \ge -1$, có các trường hợp sau.

- Với $E < -1$ tập này rỗng.
- Với $E = -1$ nó là trạng thái nghỉ $(0, 0)$, tức một quỹ đạo.
- Với $-1 < E < 1$ nó là một đường cong kín quanh $(0, 0)$, với $\lvert q\rvert \le \arccos(-E)$. Trên nó không có trạng thái nghỉ nào, nên nó là một quỹ đạo, một dao động.
- Với $E = 1$ nó là trạng thái nghỉ $(\pi, 0)$ cùng với hai đường cong $p = \pm2\cos(q/2)$, $\lvert q\rvert < \pi$. Đây là ba quỹ đạo. Gộp lại chúng trông như một hình số tám vẽ quanh hình trụ.
- Với $E > 1$ nó gồm hai đồ thị $p = \pm\sqrt{2(E + \cos q)}$, hai đường cong kín quanh hình trụ. Đây là hai quỹ đạo, các chuyển động quay theo hai chiều.
:::

::: solution exr:hmec-linear
Lấy $H(\mathbf{x}) = \frac12\mathbf{x} \cdot S\mathbf{x}$. Vì $S$ đối xứng, $\nabla H = S\mathbf{x}$, và $\mathbf{x}' = J\nabla H = JS\mathbf{x}$. Vết của một ma trận và của chuyển vị của nó bằng nhau, nên
$$ \operatorname{tr}(JS) = \operatorname{tr}\bigl( (JS)^{\mathsf T} \bigr) = \operatorname{tr}(SJ^{\mathsf T}) = -\operatorname{tr}(SJ) = -\operatorname{tr}(JS) . $$
Do đó $\operatorname{tr}(JS) = 0$, và $\det e^{tJS} = e^{t\operatorname{tr}(JS)} = 1$ theo @eq:dep-det-exp.
:::

::: solution exr:hmec-linear-term
$p = v + A(q)$, với nghịch đảo trơn $v = p - A(q)$. Vậy $L$ là siêu chính quy và
$$ H = p \cdot v - \tfrac12\lvert v\rvert^2 - A \cdot v = \tfrac12\lvert v\rvert^2 = \tfrac12\lvert p - A(q)\rvert^2 . $$
Các phương trình Lagrange là $\frac{d}{dt}(q' + A(q)) = \nabla_q(A(q) \cdot v)$ tại $v = q'$. Vế trái là $q'' + DA\,q'$, và vế phải là $DA^{\mathsf T}q'$. Vậy $q'' = (DA^{\mathsf T} - DA)q'$. Nếu $A = \nabla\chi$, thì $DA$ là ma trận Hesse của $\chi$, và nó đối xứng. Vậy $q'' = 0$, và các chuyển động là các chuyển động đều trên những đường thẳng.
:::

::: solution exr:hmec-scaling
$F^*(dq \wedge dp) = d(aq) \wedge d(p/a) = dq \wedge dp$, nên $F$ giữ nguyên $\omega$ với mỗi $a$. Cho $H'(q, p) = \frac12\nu(q^2 + p^2)$. Khi đó $H' \circ F = \frac12(\nu a^2q^2 + \nu p^2/a^2)$, và nó là $H$ khi $a = \sqrt\nu$. Theo phần 2 của @prop:hmec-coordinates, $F$ đưa các chuyển động của $H$ sang các chuyển động của $H'$. Quỹ đạo của $H'$ có năng lượng $E$ là đường tròn có bán kính $\sqrt{2E/\nu}$, với diện tích $2\pi E/\nu$. Vì $F$ giữ nguyên diện tích, quỹ đạo của $H$ cũng có diện tích $2\pi E/\nu$ bên trong nó. Chu kỳ là $2\pi/\nu$, tức đạo hàm của diện tích theo $E$.
:::

::: solution exr:hmec-equations
Theo các biến $(t, q, v)$, với $p_i = \partial L/\partial v^i$,
$$ dH = \sum_i\Bigl( v^i\,dp_i + p_i\,dv^i - \frac{\partial L}{\partial q^i}dq^i - \frac{\partial L}{\partial v^i}dv^i \Bigr) - \frac{\partial L}{\partial t}dt = \sum_i\Bigl( v^i\,dp_i - \frac{\partial L}{\partial q^i}dq^i \Bigr) - \frac{\partial L}{\partial t}dt . $$
Vì $L$ là siêu chính quy, $(t, q, p)$ cũng là các tọa độ, và trong chúng
$$ dH = \sum_i\Bigl( \frac{\partial H}{\partial p_i}dp_i + \frac{\partial H}{\partial q^i}dq^i \Bigr) + \frac{\partial H}{\partial t}dt . $$
Các vi phân của các tọa độ là độc lập. Vậy $\partial H/\partial p_i = v^i$, $\partial H/\partial q^i = -\partial L/\partial q^i$ và $\partial H/\partial t = -\partial L/\partial t$.

Phần 1: dọc theo $(q, p)(t) = \mathbb{F}L(q, q')$ ta có $v = q'$, nên $q'^i = \partial H/\partial p_i$ luôn đúng. Phương trình $p_i' = -\partial H/\partial q^i$ nói rằng $\frac{d}{dt}\partial L/\partial v^i = \partial L/\partial q^i$, và đó là phương trình Lagrange. Phần 3: thay một nghiệm vào công thức thứ hai cho $dH$. Khi đó $dH/dt = \sum(q'^ip_i' - p_i'q'^i) + \partial H/\partial t = \partial H/\partial t$.
:::

::: solution exr:hmec-recurrence
Cho $U$ là một tập con mở khác rỗng của xuyến, và cho $K \subseteq U$ là một khối lập phương đóng có cạnh $a < 1$. Mỗi ảnh $K, \Phi(K), \dots, \Phi^N(K)$ có thể tích $a^d$. Để thấy điều này, cắt $K$ thành hữu hạn khối lập phương nhỏ có ảnh nằm trong các bản đồ, và dùng @thm:change-of-variables và @prop:volume-additive. Nếu $N + 1 > 1/a^d$, thì các ảnh không thể đôi một rời nhau, vì xuyến có thể tích $1$. Vậy $\Phi^i(x') = \Phi^j(x)$ với $i < j \le N$ và $x, x' \in K$. Vì $\Phi^i$ là đơn ánh, $\Phi^{j-i}(x) \in K$. Đây là phần 1. Các lũy thừa $\Phi^m$ thỏa mãn cùng các giả thiết. Vậy các hình cầu lồng nhau trong chứng minh của phần 2 có thể được chọn theo cùng cách, và chúng là các tập con compact của xuyến. Điều này cho $y \in U$ và $k_1 < k_2 < \cdots$ với $\Phi^{k_i}(y) \to y$.

Với $\Phi(x) = x + \alpha$ ta có $\Phi^k(x) - x = k\alpha$ trên xuyến, với mọi $x$. Từ $\Phi^{k_i}(y) \to y$ ta được $k_i\alpha \to 0$ trên xuyến. Vậy $\Phi^{k_i}(x) = x + k_i\alpha \to x$ với mọi $x$, với cùng các số $k_i$.
:::

::: solution exr:hmec-liouville
Các phương trình Hamilton là $z' = J\nabla H(t, z)$. Đạo hàm của vế phải theo $z$ là $JS(t)$, với ma trận Hesse $S(t)$ của $H(t, \cdot)$ tại điểm $\Phi_{t,s}(z)$. Theo @thm:dep-differentiable, $X' = JS(t)X$ và $X(s) = I$. Ta dùng $J^{\mathsf T} = -J$, $J^2 = -I$ và $S^{\mathsf T} = S$:
$$ (X^{\mathsf T}JX)' = X^{\mathsf T}SJ^{\mathsf T}JX + X^{\mathsf T}JJSX = X^{\mathsf T}SX - X^{\mathsf T}SX = 0 . $$
Vậy $X^{\mathsf T}JX$ giữ giá trị ban đầu $J$ của nó. Lấy định thức, $(\det X)^2\det J = \det J$ với $\det J \ne 0$, nên $\det X = \pm1$. Hàm $\det X(t)$ liên tục và bằng $1$ tại $t = s$, nên nó bằng $1$.

Ánh xạ $\Phi_{t,s}$ là một vi phôi từ tập mở $P_{t,s}$ lên $P_{s,t}$. Với một tập compact đo được Jordan $D \subseteq P_{t,s}$, @thm:change-of-variables với $f = 1$ cho $\operatorname{vol}\Phi_{t,s}(D) = \int_D\lvert\det D\Phi_{t,s}\rvert = \operatorname{vol}D$.
:::

::: solution exr:hmec-damped
Cho $H = \lvert p\rvert^2/(2m) + U(q)$, và cho $R = \begin{pmatrix} 0 & 0 \\ 0 & I \end{pmatrix}$ là phép chiếu lên các động lượng. Hệ là $z' = J\nabla H - cRz$, nên $X' = (JS - cR)X$ với ma trận Hesse $S$ của $H$. Như trong lời giải trước, các số hạng chứa $S$ triệt tiêu nhau, và
$$ (X^{\mathsf T}JX)' = -c\,X^{\mathsf T}(RJ + JR)X . $$
Ta tính $RJ = \begin{pmatrix} 0 & 0 \\ -I & 0 \end{pmatrix}$ và $JR = \begin{pmatrix} 0 & I \\ 0 & 0 \end{pmatrix}$, nên $RJ + JR = J$. Do đó $Z = X^{\mathsf T}JX$ thỏa mãn $Z' = -cZ$ và $Z(0) = J$, và điều này cho $Z = e^{-ct}J$. Vì $\omega(a, b) = a \cdot Jb$, đây là $\Phi_t^*\,\omega = e^{-ct}\omega$.

Các ma trận có cỡ $2n$, nên các định thức cho $(\det X)^2 = e^{-2nct}$. Vì $\det X$ liên tục, không bao giờ bằng $0$, và bằng $1$ tại $t = 0$, ta được $\det X = e^{-nct}$. Theo @thm:change-of-variables thể tích của $\Phi_t(D)$ là $e^{-nct}\operatorname{vol}(D)$.
:::

::: solution exr:hmec-liouville1838
1. Cho $\rho_i$ là hàng $i$, với các phần tử $\partial x^{(i-1)}/\partial a_k$. Đạo hàm của một định thức là tổng của $n$ định thức mà trong đó một hàng được thay bằng đạo hàm của nó. Với $i < n$ ta có $\rho_i' = \rho_{i+1}$, nên định thức này có hai hàng bằng nhau và bằng $0$. Ta lấy đạo hàm phương trình $x^{(n)} = P$ theo $a_k$. Điều này cho
    $$ \rho_n' = \sum_{j=1}^n\frac{\partial P}{\partial x^{(j-1)}}\,\rho_j . $$
    Các số hạng với $j < n$ cho những định thức có hai hàng tỉ lệ. Chỉ còn lại $j = n$, và $u' = u\,\partial P/\partial x^{(n-1)}$.
2. Nếu $P$ không chứa $x^{(n-1)}$, thì $u' = 0$. Nếu $a_k = x^{(k-1)}(t_0)$, thì ma trận là ma trận đơn vị tại $t_0$, nên $u(t_0) = 1$, và $u = 1$ tại mọi thời điểm.
3. Ở đây $n = 2$ và $P = F(t, q)/m$ không chứa $q'$. Lấy các giá trị ban đầu của $q$ và $q'$ làm các hằng số. Theo phần 2, đạo hàm của ánh xạ từ $(q, q')$ ban đầu tới trạng thái $(q, q')$ tại thời điểm $t$ có định thức $1$. Phép đổi từ $q'$ sang $p = mq'$ nhân mọi diện tích với $m$, cả lúc xuất phát lẫn tại thời điểm $t$. Vậy ánh xạ trong mặt phẳng của $q$ và $p$ cũng có định thức $1$, và nó giữ nguyên diện tích theo @thm:change-of-variables.
:::

::: solution exr:hmec-poincare1890
1. Giả sử $\Phi^i(x) = \Phi^j(z)$ với $x, z \in A$ và $i < j$. Vì $\Phi^i$ là đơn ánh, $x = \Phi^{j-i}(z)$. Nhưng $x \in K$ và $j - i \ge 1$, nên $z$ không thuộc $A$. Đây là một mâu thuẫn.
2. Cho $C \subseteq A$ compact và đo được Jordan với thể tích $\kappa$. Các tập $C, \Phi(C), \dots, \Phi^N(C)$ đôi một rời nhau theo phần 1. Mỗi tập có thể tích $\kappa$ theo @thm:change-of-variables. Chúng nằm trong một hình hộp có thể tích $V$, nên $(N + 1)\kappa \le V$ với mọi $N$. Do đó $\kappa = 0$.
3. Dùng ánh xạ $\Phi^h$ thay cho $\Phi$. Một điểm $x$ của tập mới thỏa mãn $(\Phi^h)^k(x) \notin K$ với mọi $k \ge 1$. Vậy tập mới nằm trong tập $A$ ứng với $\Phi^h$, và phần 2 áp dụng được.

Các điểm của $K$ chỉ quay lại hữu hạn lần là hợp của các tập của phần 3 theo mọi $h$. Để nói rằng hợp này có thể tích $0$ theo một nghĩa hữu ích, cần một độ đo cộng tính đối với các dãy tập, như trong N6.
:::

::: solution exr:hmec-compute
Lời gọi `PhaseArea(Circle(Point{0, 1.4}, 0.5), Flow(Pendulum(0), 5, 500), 2000, 0)` của gói cho diện tích $0.785394$. Nó khác $\pi/4 = 0.785398$ không đến $10^{-5}$. Tại thời điểm này biên có độ dài $6.82$, và khoảng cách lớn nhất giữa hai điểm kề nhau là $0.008$. Phần lớn sai số đến từ đa giác, không phải từ phương pháp Runge-Kutta.

Với `Pendulum(0.2)` và $8000$ điểm diện tích là $0.288932$. Đây là $e^{-1}\pi/4$ đúng đến các chữ số được in.
:::

::: solution exr:hmec-lean
Lấy định thức trong $AJA^{\mathsf T} = J$. Vì $\det J$ khả nghịch, $(\det A)^2 = 1$. Với các ma trận $2 \times 2$, phần tử ở hàng thứ nhất và cột thứ hai của $A^{\mathsf T}JA = J$ là $ad - bc = 1$. Mathlib cũng có phát biểu tổng quát $\det A = 1$, dưới tên `SymplecticGroup.det_eq_one`.

```lean
open Matrix

/-- A symplectic matrix has an invertible determinant. -/
theorem unit_det {n : Type*} [Fintype n] [DecidableEq n]
    (A : Matrix (n ⊕ n) (n ⊕ n) ℝ) (hA : A ∈ symplecticGroup n ℝ) :
    IsUnit A.det := by
  have h := congrArg det (SymplecticGroup.mem_iff.mp hA)
  rw [det_mul, det_mul, det_transpose] at h
  have hJ : IsUnit (J n ℝ).det := isUnit_det_J n ℝ
  have h1 : A.det * A.det = 1 := by
    apply mul_right_cancel₀ hJ.ne_zero
    linarith
  exact IsUnit.of_mul_eq_one _ h1

/-- For one degree of freedom the determinant is 1. -/
theorem det_two (a b c d : ℝ)
    (h : !![a, b; c, d]ᵀ * !![0, 1; -1, 0] * !![a, b; c, d] = !![0, 1; -1, 0]) :
    a * d - b * c = 1 := by
  have h01 := congrFun (congrFun h 0) 1
  simp [Matrix.mul_apply, Fin.sum_univ_two] at h01
  linarith

/-- The general case is in Mathlib. -/
theorem det_one {n : Type*} [Fintype n] [DecidableEq n]
    (A : Matrix (n ⊕ n) (n ⊕ n) ℝ) (hA : A ∈ symplecticGroup n ℝ) :
    A.det = 1 :=
  SymplecticGroup.det_eq_one hA
```
:::
