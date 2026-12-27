---
title: "Lời giải"
source: content/G16-symplectic-geometry/02-darboux-moser/solutions.md
source_hash: "9efb2699"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:darb-opening
1. Chỏm cầu có diện tích $2\pi(1 - h_0)$, và diện tích này phải là $\frac{4\pi}{3}$. Vậy $h_0 = \frac13$.
2. $Y = \int_0^y (1 + x^2 + s^2)\,ds = y + x^2y + \frac13y^3$.
3. Nó đóng, vì hệ số của $dq_2 \wedge dp_2$ chỉ phụ thuộc vào $p_2$. Nó không suy biến, vì hệ số này không bao giờ bằng $0$.
:::

::: answer chk:darb-examples
1. Ánh xạ tích $(x, y) \mapsto (\varphi(x), \chi(y))$. Nó giữ nguyên $\omega \oplus \omega'$ và cả $\omega \oplus -\omega'$.
2. Theo @ex:darb-fs-chart, nó là $\pi(\frac45 - \frac12) = \frac{3\pi}{10}$.
3. Ta có $\omega_0(\bar v, \bar w) = -\omega_0(v, w)$, và ánh xạ giữ nguyên mặt cầu cùng các đường tròn của nó. Vậy dạng kéo lùi là $-\omega_{\mathrm{FS}}$.
:::

::: answer chk:darb-topology
1. Không. Mỗi lớp là $c\,[\pi_1^*\sigma]$ với dạng diện tích $\sigma$ của $S^2$, và bình phương của nó là $0$. Định lý cần $[\omega]^2 \ne 0$ và $[\omega]^3 \ne 0$.
2. $\omega \wedge \omega = 2\,e_1 \wedge e_2 \wedge e_3 \wedge e_4 = 2\,dt \wedge dx \wedge dy \wedge dz$.
3. Ở bước nói rằng tích phân của dạng khớp $d(\beta \wedge \omega^{n-k})$ là $0$. Khi có biên, Stokes cho một tích phân trên $\partial M$.
:::

::: answer chk:darb-moser
1. Phương trình là $(1 + t)(X^1dy - X^2dx) = -\frac12(x\,dy - y\,dx)$. Vậy $X_t = -\frac{1}{2(1 + t)}(x, y)$, và $\varphi_t(x, y) = (x, y)/\sqrt{1 + t}$. Tại thời điểm $1$ đây là $(x, y)/\sqrt2$.
2. Lớp. Tổng diện tích $1 + t$ phụ thuộc vào $t$.
3. Trường $X_t$ có nhân tử $\sin 2\pi x$, bằng $0$ trên các đường thẳng này. Vậy các điểm của chúng không di chuyển.
:::

::: answer chk:darb-darboux
1. $Q_1 = e^{q_1}$, và $p_1$, $q_2$, $p_2$ như trước. Một đáp án khác giữ $q_1$, $q_2$, $p_2$ và lấy $P_1 = e^{q_1}p_1$.
2. Hiệu $\eta$ phải đóng thì mới có một nguyên hàm. Và @lem:darb-moser-equation cần mọi $\omega_t$ đều đóng.
3. $\beta_x(v) = \int_0^1 s \cdot sx_1\,(x_1v_2 - x_2v_1)\,ds$, nên $\beta = \frac13x_1(x_1\,dx_2 - x_2\,dx_1)$. Đạo hàm của nó là $\frac13(2x_1 + x_1)\,dx_1 \wedge dx_2 = \eta$.
:::

::: answer chk:darb-volume
1. Ánh xạ $(x, y) \mapsto (2x, \frac12y)$. Nó biến $\mathbb{Z}^2$ thành $2\mathbb{Z} \times \frac12\mathbb{Z}$, và định thức của nó là $1$.
2. Có. Phép phản xạ $(x, y, z) \mapsto (x, y, -z)$ đưa $\sigma$ đến $-\sigma$.
3. Hiệu là khớp. Nhưng một dạng trên đoạn thẳng giữa hai dạng symplectic có thể suy biến, và khi đó phương trình cho $X_t$ không nhất thiết có nghiệm.
:::

::: answer chk:darb-tubular
1. Ở đây $H = \frac12|\xi|^2$, nên $\xi$ không đổi và $x' = \xi$. Vậy $\exp_x(v) = x + v$.
2. Nó cho một $\varepsilon$ chung mà với nó $E$ là một vi phôi địa phương trên $N(\varepsilon)$, và nó cho các dãy con hội tụ. Một ví dụ là đường xoắn ốc $r = e^{-\theta}$, $\theta \in \mathbb{R}$, trong tọa độ cực. Một đường pháp tuyến tại một điểm ở gần $0$ gặp vòng kế tiếp ở một khoảng cách nhỏ, nên $E$ không đơn ánh với $\varepsilon$ nào cả.
3. Với $g^{-1}$, phép thế trong chứng minh là phép tịnh tiến trái $g \mapsto h^{-1}g$, và $\nu$ bất biến dưới các phép tịnh tiến trái. Với $g$, nó sẽ là $g \mapsto gh$, một phép tịnh tiến phải.
:::

::: answer chk:darb-transitive
1. Ta cần $\partial H/\partial p = a$ và $-\partial H/\partial q = b$. Vậy $H = ap - bq$.
2. Không thể bởi $\mathcal{G}(M)$, vì một dòng giữ nguyên mỗi thành phần liên thông. Bởi $\operatorname{Symp}(M, \omega)$ thì có thể: đổi chỗ hai thành phần, rồi dời điểm bên trong thành phần thứ hai bằng @thm:darb-transitive.
3. $H = 3\chi p$, trong đó $\chi$ bằng $1$ ở gần hình cầu đóng bán kính $3$ và có giá compact trong hình cầu bán kính $4$. Trên đoạn thẳng, trường là $(3, 0)$, nên thời gian là $1$.
:::

## Bài tập

::: solution exr:darb-sphere-products
Các mặt $S^2$ và $S^1 \times S^1$ được định hướng, nên chúng có các dạng diện tích. Tích $S^2 \times S^2$ có dạng $\sigma \oplus \sigma$. Các đa tạp $S^4$ và $S^1 \times S^3$ không có dạng symplectic nào theo @cor:darb-no-sphere.

Trên $S^2 \times S^4$ cho $\sigma$ là dạng diện tích của $S^2$. Lớp $[\pi_1^*\sigma]$ khác $0$, vì tích phân của nó trên $S^2 \times \{ y \}$ là $4\pi$. Vậy nó sinh ra $H^2(S^2 \times S^4)$. Một dạng symplectic $\omega$ sẽ có $[\omega] = c\,[\pi_1^*\sigma]$, và khi đó $[\omega]^2 = c^2\,[\pi_1^*(\sigma \wedge \sigma)] = 0$. Điều này mâu thuẫn với @thm:darb-cohomology với $k = 2$. Vậy không có dạng symplectic nào.
:::

::: solution exr:darb-shears
Cho $f_{ij}$ là các đạo hàm riêng cấp hai của $f$. Các tọa độ mới là $q_i$ và $p_i + \partial_if(q)$, và
$$ \sum_i dq_i \wedge d(p_i + \partial_if) = \omega_0 + \sum_{i,j} f_{ij}\,dq_i \wedge dq_j . $$
Tổng cuối bằng $0$, vì $f_{ij}$ đối xứng và $dq_i \wedge dq_j$ phản đối xứng. Ánh xạ này trơn, và ánh xạ ngược $(q, p) \mapsto (q, p - \nabla f(q))$ của nó cũng trơn. Vậy nó là một vi phôi symplectic. Với $n = 1$ và $f = \frac13q^3$, ánh xạ là $(q, p) \mapsto (q, p + q^2)$. Nó giữ nguyên diện tích, và đường thẳng $p = 0$ biến thành parabol $p = q^2$.
:::

::: solution exr:darb-exponential-chart
Với $P = p$ lấy $Q = e^q$, vì $dQ = e^q\,dq$. Ảnh là nửa mặt phẳng $Q > 0$. Với $Q = q$ lấy $P = e^qp$. Khi đó $dP = e^q\,dp + e^qp\,dq$, và số hạng cuối mất đi trong $dQ \wedge dP$. Ảnh là cả mặt phẳng, và ánh xạ ngược là $(Q, P) \mapsto (Q, e^{-Q}P)$.
:::

::: solution exr:darb-line-area
1. Theo @ex:darb-fs-chart, đĩa có diện tích $\pi R^2/(1 + R^2)$ và tổng diện tích là $\pi$. Vậy $R^2/(1 + R^2) = \frac13$ và $R = 1/\sqrt2$.
2. Trong bản đồ, $\Psi$ là $z \mapsto z/\sqrt{1 - |z|^2}$. Nó biến đĩa $|z| < \rho$ thành đĩa bán kính $\rho/\sqrt{1 - \rho^2}$. Bán kính này là $1/\sqrt2$ với $\rho^2 = \frac13$. Diện tích của đĩa $|z| < \rho$ là $\pi\rho^2 = \frac{\pi}{3}$, cùng một số, đúng như phải có với một phép nhúng symplectic.
:::

::: solution exr:darb-surface-square
1. Ánh xạ $\delta(x) = (x, x)$ là một phép nhúng có ảnh là đường chéo. Vì $\pi_1 \circ \delta = \pi_2 \circ \delta = \mathrm{id}$, ta được $\delta^*(\omega \oplus \omega) = 2\omega$. Đây là một dạng diện tích. Vậy đường chéo là một đa tạp con symplectic, và diện tích của nó là $2A$. Cũng như vậy, $\delta^*(\omega \oplus -\omega) = \omega - \omega = 0$.
2. Cố định $x, y \in \Sigma$. Các tích phân của $\pi_1^*\omega$ trên $\Sigma \times \{ y \}$ và $\{ x \} \times \Sigma$ là $A$ và $0$, còn các tích phân của $\pi_2^*\omega$ là $0$ và $A$. Nếu $a\pi_1^*\omega + b\pi_2^*\omega$ khớp, thì cả hai tích phân của nó bằng $0$ theo @prop:stk-exact-zero. Vậy $a = b = 0$. Do đó hai lớp này độc lập.
:::

::: solution exr:darb-cotangent-sphere
1. Dạng $-d\lambda$ khớp trên $N$. Vậy phần 4 của @cor:darb-no-sphere áp dụng được.
2. Hàm $|\xi|$ không đổi dọc theo dòng của $X_H$, và các tập mà trên đó nó không đổi là compact. Vậy dòng tồn tại với mọi thời gian. Trong tọa độ, $x' = \partial H/\partial\xi$ là vectơ ứng với $\xi/|\xi|$. Vậy điểm gốc có tốc độ $1$, và $\xi(t) = |\xi|\,\langle x'(t), \cdot \rangle$.

   Cho $(x, \xi) \in N$, cho $u = x'(0)$, và cho $E$ là mặt phẳng đi qua $0$ chứa $x$ và $u$. Phép phản xạ $R$ qua $E$ là một phép đẳng cự của $S^2$. Phép nâng của nó lên $T^*S^2$ là một vi phôi symplectic giữ nguyên $H$, nên nó giao hoán với dòng của $X_H$. Nó giữ cố định $(x, \xi)$, vì $Rx = x$ và $Ru = u$. Vậy nó giữ cố định mọi điểm của quỹ đạo, và $x(t)$ ở lại trong $S^2 \cap E$. Đây là một đường tròn lớn có độ dài $2\pi$. Đường cong $x(t)$ chạy qua nó với tốc độ $1$ và không bao giờ quay ngược lại, vì $x'$ liên tục. Vậy $x(t)$ lại là $x$ lần đầu tiên tại $t = 2\pi$. Khi đó $x'(2\pi) = u$, và $\xi(2\pi) = \xi$ theo công thức của $\xi(t)$. Vậy quỹ đạo là một đường tròn với chu kỳ $2\pi$.
3. Theo tính liên tục, một mở rộng $H$ có giá trị $0$ trên lát cắt không. Trên đường thẳng $s \mapsto s\xi$ trong một thớ, nó là $|s||\xi|$. Hàm này không có đạo hàm tại $s = 0$, nên $H$ không trơn.
:::

::: solution exr:darb-unitary-primitive
Tại điểm $z = (q, p)$ ta có $\alpha_z(v) = \frac12\sum_i (q_i\,dp_i(v) - p_i\,dq_i(v))$, và đây là $\frac12\omega_0(z, v)$. Đạo hàm là $d\alpha = \frac12\sum_i (dq_i \wedge dp_i - dp_i \wedge dq_i) = \omega_0$. Cho $P$ là tuyến tính và symplectic. Khi đó
$$ (P^*\alpha)_z(v) = \alpha_{Pz}(Pv) = \tfrac12\omega_0(Pz, Pv) = \tfrac12\omega_0(z, v) = \alpha_z(v) . $$
Các ánh xạ unita là symplectic theo @prop:slin-unitary. Phép quay $(q, p) \mapsto (-p, q)$ không giữ nguyên $-p\,dq$: dạng kéo lùi của nó là $-q\,d(-p) = q\,dp$. Hai dạng này sai khác $d(qp)$, nên cả hai là nguyên hàm của $\omega_0$.
:::

::: solution exr:darb-infinite-area
1. Cho $\omega_t = (1 - t)\omega_0 + t\omega_1$ với $0 \le t \le 1$. Đây là $\omega_0$ nhân với một hàm dương, nên nó là symplectic. Nó đóng, và do đó nó khớp theo @thm:drc-poincare-lemma. Trong tọa độ cực, tích phân của $\omega_1$ là
   $$ \int_0^\infty \frac{2\pi r}{\pi(1 + r^2)^2}\,dr = 1 , $$
   và tích phân của $\omega_0$ là vô hạn. Giả sử $\psi^*\omega_1 = \omega_0$ với một vi phôi $\psi$. Cả hai dạng là các bội dương của $dq \wedge dp$, nên $\det d\psi > 0$. Theo phép đổi biến, hai tích phân bằng nhau, một mâu thuẫn. Nếu $\psi^*\omega_0 = \omega_1$, dùng $\psi^{-1}$.
2. Đĩa bán kính $r$ có diện tích $\pi r^2$ đối với $\omega_0$ và $r^2/(1 + r^2)$ đối với $\omega_1$. Vậy $g(r)\,d\theta$ là một nguyên hàm của $\omega_1 - \omega_0$ với $2\pi g(r) = r^2/(1 + r^2) - \pi r^2$. Diện tích của đĩa này đối với $\omega_t$ là
   $$ A_t(r) = (1 - t)\pi r^2 + t\,\frac{r^2}{1 + r^2} . $$
   Dòng biến các đĩa quanh $0$ thành các đĩa quanh $0$ và thỏa mãn $\varphi_t^*\omega_t = \omega_0$. Vậy một điểm ở khoảng cách $r_0$ thì tại thời điểm $t$ ở khoảng cách $r_t$ với $A_t(r_t) = \pi r_0^2$. Với $t < 1$, hàm $A_t$ tăng từ $0$ đến $\infty$, nên $r_t$ tồn tại. Nhưng $A_1(r) < 1$ với mọi $r$. Nếu $\pi r_0^2 < 1$, thì $r_t$ tiến tới nghiệm của $A_1(r) = \pi r_0^2$. Nếu $\pi r_0^2 \ge 1$, thì $r_t$ tiến ra vô cực, vì một dãy bị chặn gồm các số này sẽ cho một nghiệm. Vậy các điểm đi ra vô cực chính là các điểm với $q^2 + p^2 \ge \frac{1}{\pi}$.
:::

::: solution exr:darb-boundary
1. Cho $W$ là một lân cận mở của $\partial M$ mà trên đó mọi $\beta_t$ bằng $0$. Đạo hàm của $\omega_t$ là $d\beta_t'$. Cho $X_t$ là trường với $i_{X_t}\omega_t = -\beta_t'$. Nó bằng $0$ trên $W$. Vậy các điểm của $W$ không di chuyển. Một đường cong bắt đầu trong tập compact $M \setminus W$ không thể đi vào $W$, theo tính duy nhất của các đường cong qua các điểm của $W$. Vậy nó ở lại trong một tập compact bên trong $M \setminus \partial M$, và theo @prop:vff-escape nó tồn tại với $0 \le t \le 1$. Do đó dòng $\psi_t$ là một phép đẳng luân của $M$ là ánh xạ đồng nhất trên $W$. Theo @lem:darb-moser-equation, $\psi_t^*\omega_t = \omega_0$.
2. Cho $\chi \ge 0$ là một hàm trơn có giá compact trong đĩa mở và không phải là hàm không. Cho $\omega_0 = dx \wedge dy$ và $\omega_1 = (1 + \chi)\,dx \wedge dy$. Chúng trùng nhau ở gần biên. Hiệu $\chi\,dx \wedge dy$ là một dạng đóng trên $\mathbb{R}^2$, nên nó khớp. Nhưng $\omega_1$ có diện tích lớn hơn, và một vi phôi của đĩa giữ nguyên diện tích sai khác dấu. Vậy không vi phôi nào đưa dạng này đến dạng kia. Không nguyên hàm nào của hiệu bằng $0$ ở gần biên, vì khi đó tích phân của $\chi$ sẽ bằng $0$ theo Stokes.
:::

::: solution exr:darb-six-sphere
Chọn một mêtric $g$ và cho $g'(v, w) = g(v, w) + g(Jv, Jw)$. Đây là một mêtric với $g'(Jv, Jw) = g'(v, w)$, vì $J^2 = -1$. Cho $\omega(v, w) = g'(Jv, w)$. Nó trơn, và
$$ \omega(v, w) = g'(J^2v, Jw) = -g'(v, Jw) = -\omega(w, v) . $$
Với $v \ne 0$ ta có $\omega(v, Jv) = g'(Jv, Jv) > 0$, nên $\omega$ không suy biến. Một $2$-dạng không suy biến và đóng trên $S^6$ sẽ là một dạng symplectic, và theo phần 2 của @cor:darb-no-sphere không có dạng nào như thế.
:::

::: solution exr:darb-volume-cpn
Theo @prop:darb-ball-in-cpn, $\Psi$ biến hình cầu đơn vị thành phần bù của một siêu phẳng, và $\Psi^*\omega_{\mathrm{FS}} = \omega_0$. Một siêu phẳng là một đa tạp con có số chiều nhỏ hơn, nên nó có độ đo $0$. Do đó thể tích của $\mathbb{C}P^n$ là tích phân của $\omega_0^n/n! = dq_1 \wedge dp_1 \wedge \dots \wedge dq_n \wedge dp_n$ trên hình cầu. Trong tọa độ cực $dq_j \wedge dp_j = r_j\,dr_j \wedge d\theta_j = \frac12\,ds_j \wedge d\theta_j$. Mỗi góc cho nhân tử $2\pi$, nên thể tích là $\pi^n$ nhân với thể tích của tập
$$ \{ s \in \mathbb{R}^n : s_j > 0, \; s_1 + \dots + s_n < 1 \} . $$
Đơn hình này có thể tích $\frac{1}{n!}$. Vậy kết quả là $\frac{\pi^n}{n!}$.
:::

::: solution exr:darb-s2xs2-areas
1. Ánh xạ $\psi^*$ là một đẳng cấu của $H^2(S^2 \times S^2)$ và giữ nguyên các tích. Vậy $\psi^*A \ne 0$ có bình phương $0$, và theo @ex:darb-s2xs2 nó là $mA$ hoặc $mB$ với $m \ne 0$. Giả sử $\psi^*A = mA$, và cố định $y \in S^2$. Cho $j(x) = \pi_1(\psi(x, y))$, một ánh xạ từ $S^2$ đến $S^2$. Khi đó
   $$ m = \int_{S^2 \times \{ y \}} \psi^*A = \frac{1}{4\pi}\int_{S^2} j^*\sigma = \deg j . $$
   Vậy $m$ là một số nguyên theo @prop:drc-degree-count. Trong trường hợp $\psi^*A = mB$, dùng $\{ x \} \times S^2$ thay vào đó. Cùng lập luận đó đúng cho $B$, với $\pi_2$ thay cho $\pi_1$. Nó cũng đúng cho $\psi^{-1}$, mà phép kéo lùi của nó gửi $A$ hoặc $B$ tới $\frac1mA$. Vậy $\frac1m$ cũng là một số nguyên, và $m = \pm1$.
2. Cũng như vậy, $\psi^*B$ là một trong bốn lớp. Các lớp $\psi^*A$ và $\psi^*B$ độc lập, nên một trong hai là $\pm A$ và lớp kia là $\pm B$. Do đó $\psi^*(a'A + b'B)$ là $\pm a'A \pm b'B$ hoặc $\pm a'B \pm b'A$. Nếu nó là $aA + bB$, thì mọi dấu là $+$ vì cả bốn số đều dương. Vậy $(a, b)$ là $(a', b')$ hoặc $(b', a')$.
3. Giả sử $\psi^*(c\,\omega_{1,1}) = \omega_{a,b}$ với một số thực $c$. Như trước, $\psi^*(cA + cB) = \pm cA \pm cB$, nên $a = \pm c$ và $b = \pm c$. Cả hai đều dương, nên $a = |c| = b$, một mâu thuẫn.
:::

::: solution exr:darb-square
Cho $g = 1 - f$. Nó bằng $0$ ở gần biên, và $\int_K g = 0$. Cho
$$ G(y) = \int_0^1 g(s, y)\,ds , \quad a(x, y) = \int_0^x \bigl( g(s, y) - \rho(s)G(y) \bigr)\,ds , \quad b(x, y) = \rho(x)\int_0^y G(s)\,ds . $$
Khi đó $\partial_xa = g - \rho G$ và $\partial_yb = \rho G$. Vậy $\beta = a\,dy - b\,dx$ thỏa mãn $d\beta = (\partial_xa + \partial_yb)\,dx \wedge dy = g\,dx \wedge dy$.

Cả hai hàm bằng $0$ ở gần biên. Với $y$ ở gần $0$ hoặc $1$ ta có $g(\cdot, y) = 0$ và $G(y) = 0$, nên $a = 0$. Với $x$ ở gần $0$, hàm dưới dấu tích phân của $a$ bằng $0$. Với $x$ ở gần $1$ ta được $a = G(y) - G(y) = 0$. Hàm $b$ bằng $0$ với $x$ ở gần $0$ và $1$ nhờ $\rho$. Với $y$ ở gần $0$, nó bằng $0$ vì $G = 0$ ở đó, và với $y$ ở gần $1$ thì vì $\int_0^1 G = \int_K g = 0$.

Cho $\mu_t = (f + t(1 - f))\,dx \wedge dy = \mu_0 + t\,d\beta$. Hệ số này dương với $t$ trong một khoảng mở quanh $[0, 1]$. Trường với $i_{X_t}\mu_t = -\beta$ bằng $0$ ở gần biên. Như trong @exr:darb-boundary, dòng của nó tồn tại cho đến thời điểm $1$ và là ánh xạ đồng nhất ở gần biên, nên các góc của $K$ không gây hại gì. Ánh xạ $\psi$ tại thời điểm $1$ thỏa mãn $\psi^*(dx \wedge dy) = \psi^*\mu_1 = \mu_0 = f\,dx \wedge dy$. Điều này nói rằng $\det d\psi = f$.
:::

::: solution exr:darb-torus-by-hand
Ta xem $f$ như một hàm trên $\mathbb{R}^2$ có chu kỳ $1$ theo $x$ và theo $y$. Trước hết cho $f > 0$ có tích phân $1$ trên hình vuông đơn vị. Cho
$$ F(x) = \int_0^x\!\int_0^1 f(s, y)\,dy\,ds , \quad G(x, y) = \frac{1}{F'(x)}\int_0^y f(x, s)\,ds , \quad \Phi = (F, G) . $$
Khi đó $F' > 0$ và $F(x + 1) = F(x) + 1$. Hơn nữa $\partial_yG > 0$, $G(x, y + 1) = G(x, y) + 1$ và $G(x + 1, y) = G(x, y)$. Định thức của $d\Phi$ là $F'(x) \cdot \partial_yG = f$, nên $\Phi^*(dx \wedge dy) = f\,dx \wedge dy$.

Với $0 \le s \le 1$ cho $\Phi_s = (1 - s)\,\mathrm{id} + s\Phi$. Tọa độ thứ nhất của nó chỉ phụ thuộc vào $x$ và tăng từ $-\infty$ đến $\infty$. Với $x$ cố định, tọa độ thứ hai cũng như vậy theo $y$. Vậy $\Phi_s$ là đơn ánh và toàn ánh, và định thức của nó dương. Nó giao hoán với các phép tịnh tiến theo các vectơ của $\mathbb{Z}^2$. Vậy $\Phi_s$ cho một vi phôi của $T^2$, và $\Phi_0$ là ánh xạ đồng nhất. Đây là phép đẳng luân trong trường hợp thứ nhất.

Trong trường hợp tổng quát, cả hai dạng có cùng tích phân $c$ trên $T^2$, vì chúng có cùng lớp. Mỗi dạng khác $0$ ở mọi nơi, nên $c \ne 0$, và $\omega/c$ và $\omega'/c$ là các bội dương của $dx \wedge dy$ có tích phân $1$. Cho $\Phi_s$ và $\Phi_s'$ là các ánh xạ cho chúng, và cho $\psi_s = (\Phi_s')^{-1} \circ \Phi_s$. Nó trơn theo $s$ theo @thm:tgt-inverse-function cho ánh xạ $(s, z) \mapsto (s, \Phi_s'(z))$. Khi đó $\psi_0$ là ánh xạ đồng nhất. Từ $\Phi_1' \circ \psi_1 = \Phi_1$ ta được
$$ \psi_1^*\omega' = \psi_1^*(\Phi_1')^*(c\,dx \wedge dy) = \Phi_1^*(c\,dx \wedge dy) = \omega . $$
:::

::: solution exr:darb-trivial-normal
1. Cho $u_1, u_2$ là hai lát cắt. Các thớ có số chiều $2$ và $\omega$ không suy biến trên chúng, nên $\omega(u_1, u_2)$ khác $0$ ở mọi nơi. Chia $u_2$ cho hàm này. Khi đó $\omega(u_1, u_2) = 1$. Trong $M' = Q \times \mathbb{R}^2$ với $\omega|_Q \oplus \omega_0$, đa tạp con $Q' = Q \times \{ 0 \}$ là symplectic, và phân thớ pháp symplectic của nó có khung $\partial_q, \partial_p$ với $\omega_0(\partial_q, \partial_p) = 1$. Cho $f(x) = (x, 0)$, và cho $F$ gửi $u_1$ tới $\partial_q$ và $u_2$ tới $\partial_p$. Theo @thm:darb-symplectic-neighborhood, có một vi phôi symplectic $\varphi$ từ một lân cận của $Q$ lên một lân cận $U'$ của $Q'$ với $\varphi = f$ trên $Q$. Vì $Q$ compact, $U'$ chứa $Q \times B^2(r)$ với một $r > 0$ nào đó. Tập $\varphi^{-1}(Q \times B^2(r))$ là lân cận mà ta muốn.
2. Giả sử $Q$ có một lân cận như thế. Với $c \in B^2(r)$ mà $c \ne 0$, tập $Q \times \{ c \}$ cho một đa tạp con symplectic đóng $Q_c$ của $\mathbb{C}P^2$ không gặp $Q$. Một ánh xạ unita biến $Q$ thành đường thẳng $z_3 = 0$. Vậy ta có thể giả sử rằng $Q_c$ nằm trong phần bù của đường thẳng này. Theo @prop:darb-ball-in-cpn, phần bù này vi phôi symplectic với $B^4(1)$ mang dạng $\omega_0$, và ở đó dạng này khớp. Điều này mâu thuẫn với phần 4 của @cor:darb-no-sphere. Theo phần 1, $N^\omega Q$ không có hai lát cắt nào độc lập tại mỗi điểm.
:::

::: solution exr:darb-mapping-torus
Cho $A(m, s, t) = (f(m), s + 1, t)$ và $B(m, s, t) = (m, s, t + 1)$. Chúng giao hoán, và $A^aB^b(m, s, t) = (f^a(m), s + a, t + b)$.

1. Nếu $W \subset \mathbb{R}^2$ là một hình vuông mở có các cạnh $\frac12$, thì các ảnh của $M \times W$ qua các phần tử khác nhau của nhóm là rời nhau. Vậy phép chiếu $\pi \colon M \times \mathbb{R}^2 \to X$ là đơn ánh trên $M \times W$, và điều này cho các bản đồ. Hai điểm trong các quỹ đạo khác nhau nằm trong một tập $M \times K$ với một hình cầu đóng $K$, và $\gamma(M \times K)$ chỉ gặp $M \times K$ với hữu hạn $\gamma$. Vậy các điểm này có các lân cận với các quỹ đạo rời nhau, như với @prop:darb-kodaira-thurston. Do đó $X$ là một đa tạp. Nó là ảnh của $M \times [0, 1]^2$, nên nó compact. Dạng $\omega + dt \wedge ds$ là đóng, và nó không suy biến vì là tổng trực tiếp của hai dạng không suy biến. Cả hai ánh xạ giữ nguyên nó, vì $f^*\omega = \omega$. Vậy nó đến từ một dạng symplectic trên $X$.
2. Cho $i(m) = (m, 0, 0)$. Theo @thm:drc-homotopy-invariance, $i^*$ là một đẳng cấu từ $H^1(M \times \mathbb{R}^2)$ đến $H^1(M)$. Ta xét ánh xạ $S \colon H^1(X) \to H^1(M)$, $S[\alpha] = [i^*\pi^*\alpha]$.

   *Ảnh nằm trong hạt nhân của $f^* - 1$.* Cho $i_1(m) = (m, 1, 0)$. Khi đó $A \circ i = i_1 \circ f$, và $A^*\pi^*\alpha = \pi^*\alpha$. Vậy $i^*\pi^*\alpha = f^*i_1^*\pi^*\alpha$. Các ánh xạ $i$ và $i_1$ đồng luân, nên $S[\alpha] = f^*S[\alpha]$.

   *Mỗi lớp của hạt nhân nằm trong ảnh.* Cho $\eta$ là một $1$-dạng đóng trên $M$ với $f^*\eta = \eta + du$, và cho $v = -u \circ f^{-1}$. Khi đó $(f^{-1})^*\eta = \eta + dv$. Cho $\chi$ là một hàm trơn trên $\mathbb{R}$ bằng $0$ với $s \le \frac13$ và bằng $1$ với $s \ge \frac23$. Trên $M \times [0, 1] \times \mathbb{R}$ cho $\tilde\eta = \eta + d(\chi(s)v)$. Dạng này đóng. Nó là $\eta$ với $s$ ở gần $0$ và là $(f^{-1})^*\eta$ với $s$ ở gần $1$. Trên $M \times [a, a + 1] \times \mathbb{R}$ lấy $(A^{-a})^*\tilde\eta$, với mỗi số nguyên $a$. Với $s$ ở gần $a$, cả hai phía cho $(f^{-a})^*\eta$, nên cùng nhau chúng là một dạng đóng trơn duy nhất. Nó bất biến dưới $A$ và $B$, nên nó đến từ một dạng $\alpha$ trên $X$, và $S[\alpha] = [\eta]$.

   *Hạt nhân của $S$ có số chiều $2$.* Nếu $S[\alpha] = 0$, thì $\pi^*\alpha = dh$ với một hàm $h$. Vì $\pi^*\alpha$ bất biến và $M$ liên thông, $h \circ A - h$ và $h \circ B - h$ là hai hằng số $c$ và $c'$. Cặp $(c, c')$ chỉ phụ thuộc vào lớp của $\alpha$. Nếu $c = c' = 0$, thì $h$ đến từ một hàm trên $X$ và $\alpha$ khớp. Các dạng $ds$ và $dt$ có $S = 0$ và có các cặp $(1, 0)$ và $(0, 1)$. Vậy hạt nhân của $S$ đẳng cấu với $\mathbb{R}^2$. Các số chiều của hạt nhân và của ảnh có tổng là $b_1(X)$.
3. Lấy $M = T^2$ với các tọa độ $(y, z)$ và dạng $dy \wedge dz$, và $f(y, z) = (y, z + y)$. Với $s = x$, phép nâng của $A$ lên $\mathbb{R}^4$ là $\gamma_{1,0,0,0}$ của @eq:darb-kt-group, và $B$ cùng các phép tịnh tiến của $M$ là các phần tử sinh khác của $\Gamma$. Dạng này là $dy \wedge dz + dt \wedge dx$, chính là dạng của @prop:darb-kodaira-thurston. Ta có $f^*(a\,dy + b\,dz) = (a + b)\,dy + b\,dz$, và $dy$ và $dz$ cho một cơ sở của $H^1(T^2)$. Vậy hạt nhân của $f^* - 1$ được sinh bởi lớp của $dy$, và $b_1 = 2 + 1 = 3$.
:::

::: solution exr:darb-square-flow
1. Ta có $\partial_xa = -\frac{1}{8\pi} \cdot 2\pi\sin 2\pi x\,\sin 2\pi y = -\frac14\sin 2\pi x\,\sin 2\pi y$. Theo tính đối xứng, $\partial_yb$ là cùng hàm đó. Vậy $d(a\,dy - b\,dx) = (\partial_xa + \partial_yb)\,dx \wedge dy = -\frac12\sin 2\pi x\,\sin 2\pi y\,dx \wedge dy = (1 - f)\,dx \wedge dy$. Trên các cạnh $x = 0$ và $x = 1$ nhân tử $1 - \cos 2\pi x$ bằng $0$, và trên các cạnh $y = 0$ và $y = 1$ nhân tử $\sin 2\pi y$ bằng $0$. Vậy $a = 0$ trên biên, và theo tính đối xứng cũng có $b = 0$.
2. Hàm `Map` trong `examples/G16/moser` với $200$ bước cho ảnh $(0.28550, 0.28550)$. Hai tọa độ bằng nhau theo tính đối xứng. Phương trình Moser cho định thức $f(\frac14, \frac14) = 1 + \frac12 = \frac32$. Phép thử `TestSquare` kiểm tra điều này bằng các tỉ sai phân với sai số đến $10^{-8}$. Tại $(\frac14, \frac34)$ định thức là $\frac12$.
:::

::: solution exr:darb-lean-primitive
Ánh xạ $z \mapsto \frac12\omega(z, \cdot)$ là tuyến tính và liên tục, nên đạo hàm của nó tại mỗi điểm là chính ánh xạ đó. Đạo hàm ngoài của Mathlib lấy đạo hàm này và làm cho nó thay phiên, không có hệ số $\frac{1}{k!}$. Mathlib có một bổ đề cho trường hợp ánh xạ tuyến tính đến từ một $2$-dạng thay phiên $\omega$: kết quả là $2\omega$. Hệ số $\frac12$ bỏ đi số $2$ này.

```lean
example (n : ℕ) (ω : (Fin (2 * n) → ℝ) [⋀^Fin 2]→L[ℝ] ℝ) (x : Fin (2 * n) → ℝ) :
    extDeriv (fun z => (1 / 2 : ℝ) • ω.curryLeft z) x = ω := by
  have h : fderiv ℝ (fun z => (1 / 2 : ℝ) • ω.curryLeft z) x
      = (1 / 2 : ℝ) • ω.curryLeft :=
    ((1 / 2 : ℝ) • ω.curryLeft).fderiv
  rw [extDeriv, h, ContinuousAlternatingMap.alternatizeUncurryFin_smul,
    ContinuousAlternatingMap.alternatizeUncurryFin_curryLeft]
  ext v
  simp
```
:::
