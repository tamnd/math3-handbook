---
title: Lời giải
source: content/G4-manifolds/09-integration-stokes/solutions.md
source_hash: "d64b4493"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stk-orientation
1. $(e_2, e_3, e_1)$ là một hoán vị vòng quanh, có định thức $1$, nên nó có định hướng của $(e_1, e_2, e_3)$. Phép đổi chỗ $(e_2, e_1, e_3)$ có định thức $-1$, nên nó không có định hướng đó.
2. Trên dải $\pi < t < 2\pi$ hai bản đồ trùng nhau, và ánh xạ chuyển là ánh xạ đồng nhất, có định thức $1$. Một điểm với $0 < t < \pi$ là $[t, v] = [t + 2\pi, -v]$, nên ở đó ánh xạ chuyển là $(t, v) \mapsto (t + 2\pi, -v)$, có định thức $-1$.
3. Có. Ánh xạ xuyên tâm đối $a$ có $da_p = -I$, và vectơ pháp tuyến hướng ra ngoài tại $-p$ là $-p$. Vậy $\det(-p, -v_1, -v_2, -v_3) = (-1)^4 \det(p, v_1, v_2, v_3)$, và các cơ sở dương đi tới các cơ sở dương.
:::

::: answer chk:stk-volume-forms
1. Trên $\mathbb{R}^3$ nó bằng $0$ tại gốc tọa độ, nên nó không phải là một dạng thể tích ở đó. Trên $S^2$ nó nhận giá trị $\det(p, v, w)$ trên $v, w \in T_pS^2$, tức là dạng diện tích của @eq:dfm-area-form, dạng này không bao giờ bằng $0$. Vậy kéo lùi của nó là một dạng thể tích trên $S^2$.
2. Trên đường thẳng $t = 1$ vectơ hướng ra ngoài là $\partial_t$, và $(\partial_t, \partial_v)$ dương, nên đường thẳng này chạy lên trên, theo hướng $\partial_v$. Trên $t = 0$ vectơ hướng ra ngoài là $-\partial_t$, và $(-\partial_t, -\partial_v)$ dương, nên đường thẳng này chạy xuống dưới.
3. Ánh xạ này là thu hẹp của ánh xạ tuyến tính $r$ với $\det r = -1$, và vectơ pháp tuyến hướng ra ngoài tại $r(p)$ là $r(p)$. Vậy $\det(r(p), r(v), r(w)) = -\det(p, v, w)$, và các cơ sở dương đi tới các cơ sở âm.
:::

::: answer chk:stk-hypersurfaces
1. Hyperboloid là tập mức $f = 1$ của $f = x^2 + y^2 - z^2$, với $\nabla f = 2(x, y, -z) \ne 0$ trên nó. Vậy $N = (x, y, -z) / \sqrt{x^2 + y^2 + z^2}$ theo @prop:stk-level-set-orientable.
2. Tia $(0.5, s)$, $s > 0$, gặp đường tròn đúng một lần, tại $(0.5, \sqrt{3}/2)$, và không tiếp xúc ở đó. Vậy $W(x) = 1$, và $x$ nằm bên trong.
3. Dải Möbius đóng có biên, nên bậc modulo $2$ của $u_x$ không được định nghĩa, và phần 1 của @lem:stk-crossing không đúng. Một đường đi có thể vòng qua bờ từ $p + s\nu$ tới $p - s\nu$ mà không gặp dải.
:::

::: answer chk:stk-integration
1. Với $c(t) = (\cos t, \sin t)$ kéo lùi là $(\cos^2 t + \sin^2 t) \, dt = dt$, nên tích phân bằng $2\pi$. Bản đồ $c(-t)$ kéo dạng về $-dt$, với tích phân $-2\pi$. Bản đồ này âm, nên @eq:stk-change-sign lấy dấu trừ, và tích phân của dạng lại bằng $2\pi$.
2. $G^*(dx \wedge dy) = r \, dr \wedge dt$ với $r > 0$, nên $G$ bảo toàn định hướng. Ảnh của nó bỏ sót bán kính $t = 0$, một tập có độ đo không. Vậy $\int \omega = \int_0^{2\pi} \int_0^1 r \, dr \, dt = \pi$.
3. Với giá compact, chỉ có hữu hạn số hạng của @eq:stk-integral-sum khác $0$, và mỗi số hạng là tích phân của một hàm bị chặn trên một tập bị chặn. Với $\omega = dx$ trên $\mathbb{R}$ và một phân hoạch đơn vị $\{\rho_k\}_{k \in \mathbb{Z}}$ với $\operatorname{supp} \rho_k \subseteq (k - 1, k + 1)$, mỗi $\int \rho_k \, dx$ đều dương, và tổng có vô hạn số hạng như vậy.
:::

::: answer chk:stk-stokes
1. Ở đây $d\omega = \cos t \, dt$, với $\int_0^{2\pi} \cos t \, dt = 0$. Biên là $\{2\pi\}$ với dấu $+1$ và $\{0\}$ với dấu $-1$, nên vế phải là $\sin 2\pi - \sin 0 = 0$.
2. $d\omega = -dy \wedge dx = dx \wedge dy$, nên vế trái là diện tích $\pi$. Theo @prop:stk-boundary-sphere đường tròn chạy ngược chiều kim đồng hồ, và $c^*\omega = \sin^2 t \, dt$, với tích phân $\pi$.
3. Có. Đường tròn compact và không có biên, và $\int_{S^1} (x \, dy - y \, dx) = 2\pi \ne 0$, nên dạng này không khớp.
:::

::: answer chk:stk-classical
1. $\operatorname{div} \mathbf{F} = 3$, nên thông lượng là $3 \cdot \frac{4}{3}\pi = 4\pi$.
2. Tại $(1, 0, h)$ pháp tuyến là $e_1$, và vectơ hướng ra ngoài của mặt bên tại cạnh trên của nó là $e_3$. Vectơ tiếp xúc dương $v$ thỏa $\det(e_1, e_3, v) > 0$, nên $v = -e_2$. Đây là chiều kim đồng hồ khi nhìn từ trên xuống.
3. Dạng này thỏa $d\big(\frac12(x \, dy - y \, dx)\big) = dx \wedge dy$, và $\frac12 \int_{S^1} (x \, dy - y \, dx) = \frac12 \cdot 2\pi = \pi$.
:::

::: answer chk:stk-riemannian
1. $\det g = \cosh^2 u$, nên $dV_g = \cosh u \, du \wedge dv$.
2. Với $\sqrt{g} = \sin\varphi$ và $g^{\varphi\varphi} = 1$, $\Delta f = \frac{1}{\sin\varphi} \partial_\varphi(\sin\varphi \cdot (-\sin\varphi)) = -2\cos\varphi$. Đây là $\Delta z = -2z$, như trong @ex:stk-cap.
3. Theo @thm:stk-divergence với $\partial M = \varnothing$. Ngoài ra, $(\operatorname{div} X) \, dV_g = \mathcal{L}_X dV_g = d(i_X dV_g)$ theo công thức Cartan, đây là một dạng khớp, nên @prop:stk-exact-zero áp dụng được.
:::

## Bài tập

::: solution exr:stk-circle-xdy
Bản đồ $c$ cho $\int_0^{2\pi} \cos^2 t \, dt = \pi$. Bản đồ thứ hai dương và chỉ bỏ sót một điểm, nên @lem:stk-null-sets áp dụng được, và kéo lùi là $2\cos^2 2t \, dt$, với $\int_0^{\pi} 2\cos^2 2t \, dt = \pi$. Theo @prop:stk-green với $P = 0$ và $Q = x$, tích phân bằng diện tích $\pi$ của đĩa.
:::

::: solution exr:stk-annulus
1. Tại $(2, 0)$ vectơ hướng ra ngoài là $e_1$, và $(e_1, v)$ dương với $v = e_2$. Tại $(1, 0)$ vectơ hướng ra ngoài là $-e_1$, và $(-e_1, v)$ dương với $v = -e_2$. Vậy đường tròn ngoài chạy ngược chiều kim đồng hồ và đường tròn trong chạy cùng chiều kim đồng hồ.
2. $d(x \, dy) = dx \wedge dy$, nên vế trái là $4\pi - \pi = 3\pi$. Đường tròn ngoài cho $\int_0^{2\pi} 4\cos^2 t \, dt = 4\pi$, và đường tròn trong chạy cùng chiều kim đồng hồ cho $-\pi$. Tổng là $3\pi$.
:::

::: solution exr:stk-rp1
Với $n = 1$, là số lẻ, @prop:stk-projective cho tính định hướng được. Với cách thứ hai, $t \mapsto t + \pi$ đổi $(\cos t, \sin t)$ thành vectơ đối của nó và giữ cố định $(\cos 2t, \sin 2t)$, nên ánh xạ xác định tốt. Nó là đơn ánh và toàn ánh. Trong bản đồ $t \in (\alpha, \alpha + \pi)$ của $\mathbb{R}P^1$ và một bản đồ góc của $S^1$, nó là $t \mapsto 2t$, một vi phôi địa phương. Vậy $\mathbb{R}P^1$ vi phôi với $S^1$, một đa tạp định hướng được.
:::

::: solution exr:stk-preserving
Ánh xạ xuyên tâm đối của $S^1$ là phép quay một góc $\pi$, phép quay này bảo toàn định hướng. Phép phản xạ của $S^2$ đảo ngược định hướng (@sec:stk-volume-forms, câu 3 phần tự kiểm tra). Phép đổi chỗ của $T^2$ có ma trận Jacobi $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ trong các bản đồ góc, với định thức $-1$, nên nó đảo ngược định hướng. Ánh xạ cuối cùng có ma trận $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, với định thức $1$, nên nó bảo toàn định hướng.
:::

::: solution exr:stk-rp2-mobius
1. Một điểm $[p]$ không nằm trong $C$ khi và chỉ khi $z^2 < 1/2$ với $p = (x, y, z) \in S^2$, tức là khi $p$ và $-p$ nằm trong dải $|z| < 1/\sqrt{2}$.
2. Đặt $z(v) = \tanh(v)/\sqrt{2}$ và $\Psi(t, v) = \big(\sqrt{1 - z^2} \cos\frac{t}{2}, \sqrt{1 - z^2} \sin\frac{t}{2}, z\big)$. Khi đó $\Psi(t + 2\pi, -v) = -\Psi(t, v)$, nên $\pi \circ \Psi$ cho một ánh xạ $E_1 \to \mathbb{R}P^2 \setminus C$. Ánh xạ này là toàn ánh. Hai điểm của $\mathbb{R}^2$ có cùng ảnh khi và chỉ khi chúng sai khác một lũy thừa của $(t, v) \mapsto (t + 2\pi, -v)$, nên ánh xạ là đơn ánh. Nó là một vi phôi địa phương, vì $\Psi$ là một phép dìm vào dải và $\pi$ là một vi phôi địa phương.
3. Một tập con mở của một đa tạp định hướng được thì định hướng được, với định hướng thu hẹp. Theo phần 2 và @prop:stk-mobius, $\mathbb{R}P^2 \setminus C$ không định hướng được, nên $\mathbb{R}P^2$ cũng không.
:::

::: solution exr:stk-sphere-radius
1. Tại $p \in S_r$ pháp tuyến đơn vị hướng ra ngoài là $p / r$, và $\Phi_p(v, w) = \det(p, v, w) = r \det(p/r, v, w)$, tức là $r$ nhân với dạng diện tích.
2. $d\Phi = 3 \, dx \wedge dy \wedge dz$, nên theo @prop:stk-gauss diện tích là $\frac{1}{r} \cdot 3 \cdot \frac{4}{3}\pi r^3 = 4\pi r^2$. Trong bản đồ cầu, dạng diện tích là $r^2 \sin\varphi \, d\varphi \wedge d\theta$, với cùng tích phân.
3. Theo phần 2, tích phân bằng $r \cdot 4\pi r^2 / r^3 = 4\pi$. Dạng $\eta = \Phi / |x|^3$ trên $\mathbb{R}^3 \setminus \{0\}$ thu hẹp thành $\Phi / r^3$ trên $S_r$. Với $f = |x|^{-3}$, $d(f\Phi) = (x \cdot \nabla f + 3f) \, dx \wedge dy \wedge dz = 0$, vì $f$ thuần nhất bậc $-3$. Biên của vỏ cầu là $S_{r_2}$ với định hướng hướng ra ngoài và $S_{r_1}$ với định hướng hướng vào trong. Vậy @thm:stk-stokes cho $0 = \int_{S_{r_2}} \eta - \int_{S_{r_1}} \eta$.
:::

::: solution exr:stk-torus-angles
1. Bản đồ $\psi$ trên $(0, 2\pi)^2$ bỏ sót hai đường tròn, một tập có độ đo không. Tính toán cho $\psi_u \times \psi_v = r(R + r\cos v)(\cos u \cos v, \sin u \cos v, \sin v)$, một bội dương của $N$, nên $\psi$ dương. Theo @lem:stk-null-sets, $\int_T du \wedge dv = 4\pi^2$.
2. $\mu(\psi_u, \psi_v) = \det(N, \psi_u, \psi_v) = |\psi_u \times \psi_v|$, nên $\mu = r(R + r\cos v) \, du \wedge dv$. Khi đó $\int_T z^2 \mu = \int_0^{2\pi} \int_0^{2\pi} r^3 \sin^2 v \, (R + r\cos v) \, du \, dv = 2\pi^2 R r^3$, vì $\int_0^{2\pi} \sin^2 v \cos v \, dv = 0$.
3. Nếu $du \wedge dv = d\eta$, thì @prop:stk-exact-zero cho $\int_T du \wedge dv = 0$, mâu thuẫn với phần 1.
:::

::: solution exr:stk-green-area
1. Với $(a\cos t, b\sin t)$, $x \, dy - y \, dx = ab \, dt$, nên diện tích là $\frac12 \cdot 2\pi ab = \pi ab$.
2. Trong tọa độ cực $x \, dy - y \, dx = r^2 \, dt$, nên diện tích là $\frac12 \int_0^{2\pi} (1 + \cos t)^2 \, dt = \frac12 (2\pi + \pi) = \frac{3\pi}{2}$. Bỏ đi đĩa bán kính $\epsilon$ tại điểm lùi. Phần còn lại $D_\epsilon$ có biên với hai góc, và công thức Green đúng trên nó, như trong @exr:stk-square-corners. Khi $\epsilon \to 0$ diện tích của $D_\epsilon$ dần tới diện tích của $D$, và tích phân trên cung nhỏ không vượt quá $\frac12 \epsilon^2 \cdot 2\pi$, đại lượng này dần tới $0$.
:::

::: solution exr:stk-s3-volume
1. $\psi_\eta = (-\sin\eta \cos a, -\sin\eta \sin a, \cos\eta \cos b, \cos\eta \sin b)$, $\psi_a = \cos\eta \, (-\sin a, \cos a, 0, 0)$ và $\psi_b = \sin\eta \, (0, 0, -\sin b, \cos b)$. Các tích vô hướng của chúng bằng $0$, và độ dài của chúng là $1$, $\cos\eta$ và $\sin\eta$. Vậy $\sqrt{\det g} = \cos\eta \sin\eta$.
2. Theo @lem:stk-null-sets, $\operatorname{Vol}(S^3) = (2\pi)^2 \int_0^{\pi/2} \cos\eta \sin\eta \, d\eta = 4\pi^2 \cdot \frac12 = 2\pi^2$.
:::

::: solution exr:stk-green-sphere
1. $\int_{S^2} z^2 \, dA = \int_0^{2\pi} \int_0^{\pi} \cos^2\varphi \sin\varphi \, d\varphi \, d\theta = 2\pi \cdot \frac{2}{3} = \frac{4\pi}{3}$.
2. Với $f = h = z$ và không có biên, @eq:stk-green-first cho $\int_{S^2} |\operatorname{grad} z|^2 \, dA = -\int_{S^2} z \, \Delta z \, dA = 2 \int_{S^2} z^2 \, dA = \frac{8\pi}{3}$. Ngoài ra $|\operatorname{grad} z|^2 = 1 - z^2$, và $\int_{S^2} (1 - z^2) \, dA = 4\pi - \frac{4\pi}{3} = \frac{8\pi}{3}$.
:::

::: solution exr:stk-square-corners
1. Các vectơ hướng ra ngoài là $-e_2$, $e_1$, $e_2$ và $-e_1$ trên các cạnh dưới, phải, trên và trái. Vậy cạnh dưới chạy sang phải, cạnh phải chạy lên, cạnh trên chạy sang trái và cạnh trái chạy xuống: biên chạy ngược chiều kim đồng hồ.
2. $d\omega = (\partial_x R - \partial_y P) \, dx \wedge dy$. Theo định lý Fubini và định lý cơ bản của giải tích, $\int_Q \partial_x R = \int_0^1 (R(1, y) - R(0, y)) \, dy$, đây là tích phân của $R \, dy$ trên cạnh phải cộng với cạnh trái, chạy xuống. Dạng $R \, dy$ bằng $0$ trên các cạnh nằm ngang. Tương tự, $-\int_Q \partial_y P = \int_0^1 P(x, 0) \, dx - \int_0^1 P(x, 1) \, dx$, là tích phân của $P \, dx$ trên cạnh dưới và cạnh trên, chạy sang trái.
3. Viết $\omega = \sum_i f_i \, dx^1 \wedge \dots \wedge \widehat{dx^i} \wedge \dots \wedge dx^n$, khi đó $d\omega = \sum_i (-1)^{i - 1} \partial_i f_i \, dx^1 \wedge \dots \wedge dx^n$. Trên các mặt $x^i = 0$ và $x^i = 1$ chỉ có số hạng $f_i$ khác $0$. Vectơ hướng ra ngoài $\pm e_i$ được chuyển lên đầu qua $i - 1$ vectơ, nên các mặt này có dấu $(-1)^i$ và $(-1)^{i - 1}$ trong các tọa độ $x^j$, $j \ne i$. Định lý Fubini theo $x^i$ cho $\int (-1)^{i-1} \partial_i f_i = (-1)^{i-1} \int (f_i|_{x^i = 1} - f_i|_{x^i = 0})$, đây là tổng trên hai mặt.
:::

::: solution exr:stk-lie-orientable
1. $L_g$ là một vi phôi với nghịch đảo $L_{g^{-1}}$, nên $d(L_g)_e$ là một đẳng cấu, và $E_i(g) = d(L_g)_e E_i(e)$ là một cơ sở.
2. Trong một bản đồ, các thành phần của các trường trơn $E_1, \dots, E_n$ tạo thành một ma trận trơn khả nghịch tại mọi điểm. Các hàng của ma trận nghịch đảo cho các $1$-dạng trơn $\theta^i$ với $\theta^i(E_j) = \delta^i_j$. Khi đó $\mu = \theta^1 \wedge \dots \wedge \theta^n$ thỏa $\mu(E_1, \dots, E_n) = 1$, nên nó là một dạng thể tích, và $G$ định hướng được theo @thm:stk-volume-form-orientable.
3. $SO(3)$ là một nhóm Lie, nên nó định hướng được. @thm:smf-so3 và @prop:smf-so3-ball đồng nhất nó với $\mathbb{R}P^3$, không gian này định hướng được theo @prop:stk-projective vì $3$ là số lẻ.
:::

::: solution exr:stk-klein-cover
1. Tính toán cho $a b a^{-1} = b^{-1}$, nên mỗi phần tử của nhóm là $(t, v) \mapsto (t + 2\pi k, (-1)^k v + 2\pi l)$, với định thức Jacobi $(-1)^k$. Ánh xạ tới $(-1)^k$ là một đồng cấu lên $\{\pm 1\}$. Hạt nhân của nó, gồm các phần tử với $k$ chẵn, có chỉ số $2$, và nó được sinh bởi $a^2(t, v) = (t + 4\pi, v)$ và $b$.
2. Hạt nhân là nhóm các phép tịnh tiến theo $4\pi\mathbb{Z} \times 2\pi\mathbb{Z}$, nên thương là một mặt xuyến. Gửi điểm $[t, v]$ của nó tới $([t, v]_K, o)$, trong đó $o$ là ảnh của định hướng chuẩn của $\mathbb{R}^2$. Hạt nhân bảo toàn định hướng này, nên ánh xạ xác định tốt. Phần tử $a$ đảo ngược nó, nên hai nghịch ảnh $[t, v]$ và $[t + 2\pi, -v]$ đi tới hai định hướng khác nhau, và ánh xạ là đơn ánh và toàn ánh. Trong các bản đồ nó là ánh xạ đồng nhất, như trong @ex:stk-projective-cover.
3. Có. Giả sử $\widetilde{M}$ có một thành phần liên thông $U$. Trên một miền bản đồ $V$ liên thông, mỗi tập trong hai tập $V^\pm$ đều liên thông, nên nó nằm trong $U$ hoặc không giao với tập đó. Vậy số điểm của $\pi^{-1}(p) \cap U$ là hằng địa phương, và do đó là hằng trên $M$. Nếu số này bằng $2$, thì $U = \widetilde{M}$. Nếu nó bằng $1$, thì ánh xạ $p \mapsto$ định hướng của điểm thuộc $U$ nằm trên $p$ là một định hướng liên tục của $M$, mà định hướng như vậy không tồn tại.
:::

::: solution exr:stk-outward-normal
1. Theo định lý tách, $p$ là một điểm biên của cả hai thành phần liên thông. Trong hình trụ $C$ tại $p$, các điểm phía trên đồ thị và các điểm phía dưới đồ thị tạo thành hai tập liên thông, và mỗi thành phần liên thông gặp một trong hai tập đó. Vậy hai tập này nằm trong hai thành phần khác nhau, và đúng một trong hai pháp tuyến đơn vị chỉ vào thành phần không bị chặn.
2. Trong $C$, giả sử tập phía trên đồ thị nằm trong thành phần không bị chặn. Với $q \in M \cap C$, pháp tuyến $(-\nabla h, 1) / \sqrt{1 + |\nabla h|^2}$ chỉ lên phía trên đồ thị, nên nó là $N(q)$. Pháp tuyến này liên tục theo $q$.
3. Chứng minh của @thm:stk-jordan-brouwer bắt đầu từ trường pháp tuyến của @thm:stk-compact-hypersurface, nên chứng minh này là vòng quanh. Để phá vòng này, hãy chứng minh định lý tách mà không dùng trường pháp tuyến. Có ít nhất hai thành phần liên thông, vì $W(p + s\nu) \ne W(p - s\nu)$ theo phần 3 của @lem:stk-crossing. Có nhiều nhất hai, vì tập các điểm $q \in M$ có hai phía địa phương nằm trong các thành phần chứa hai phía địa phương tại $p$ là vừa mở vừa đóng trong $M$. Con đường này dùng phần 3 của bổ đề, như chứng minh của Samelson.
:::

::: solution exr:stk-katz1979
1. Câu hỏi 8 yêu cầu chứng minh rằng $\iint_S (\operatorname{curl} \mathbf{F}) \cdot \mathbf{N} \, dA = \int_{\partial S} \mathbf{F} \cdot \mathbf{T} \, ds$, với một trường $\mathbf{F} = (X, Y, Z)$, một mặt bị chặn $S$ với pháp tuyến $\mathbf{N}$, và bờ của nó. Trong ngôn ngữ của @prop:stk-classical-stokes, đây là $\int_S d\omega_{\mathbf{F}} = \int_{\partial S} \omega_{\mathbf{F}}$.
2. Các phát biểu cổ điển ngầm hiểu rằng mặt có hai phía và compact, rằng mặt và bờ của nó trơn, và ngầm hiểu cách hướng của bờ khớp với pháp tuyến. @thm:stk-stokes đòi hỏi một đa tạp có biên được định hướng và một dạng có giá compact, và @def:stk-boundary-orientation cố định hướng: vectơ hướng ra ngoài đứng đầu tiên.
3. Với $\mathbf{F} = (P, Q, R)$ công thức Ostrogradsky là $\iiint_D \operatorname{div} \mathbf{F} \, dV = \iint_{\partial D} (P \cos\lambda + Q \cos\mu + R \cos\nu) \, dA$, trong đó $\cos\lambda$, $\cos\mu$ và $\cos\nu$ là các thành phần của $\mathbf{N}$. Theo @lem:stk-dictionary vế phải là $\int_{\partial D} \Phi_{\mathbf{F}}$, và vế trái là $\int_D d\Phi_{\mathbf{F}}$.
:::

::: solution exr:stk-samelson1969
1. Tính compact cho hằng số đều $s_0$ của phần 2 của @lem:stk-crossing, thông qua một dãy con hội tụ. Nếu $M$ là một tập con đóng, cùng lập luận đó trên $M \cap \bar B_k$ cho một hằng số $s_k > 0$ dùng được cho các điểm của $M$ trong quả cầu $B_k$ bán kính $k$. Một hàm liên tục $s_0(p) \le s_{k+1}$ trên $M \cap \bar B_k$, dựng bằng một phân hoạch đơn vị, thay thế $s_0$. Số đếm $W$ cũng dùng tính compact, vì $\deg_2 u_x$ cần $M$ compact. Với $M$ đóng, hãy thay nó bằng tính chẵn lẻ của số lần cắt của một đường đi từ một điểm cố định, đại lượng này bất biến dưới các phép đồng luân giữ cố định hai đầu mút.
2. Dải mở là ảnh của $|v| < 1/2$ qua @eq:surf-mobius. Các điểm $\mathbf{r}(u, v)$ với $v \to 1/2$ hội tụ tới các điểm của bờ, mà các điểm này không nằm trong dải mở. Vậy nó không đóng.
3. $\mathbb{R}P^2$ compact, nên ảnh của nó compact và đóng. Nếu ảnh là một đa tạp con nhúng, thì nó sẽ là một siêu mặt compact không có biên, định hướng được theo @thm:stk-compact-hypersurface. Một vi phôi kéo một định hướng về, điều này mâu thuẫn với @prop:stk-projective.
:::

::: solution exr:stk-compute
1. $\operatorname{div} \mathbf{F} = 3x^2$, và $\iiint_{|x| \le 1} 3x^2 \, dV = \int_0^1 r^2 \cdot 4\pi r^2 \, dr = \frac{4\pi}{5}$. `SphereIntegral` cho giá trị này sai khác sai số làm tròn, như `TestSphereExact` kiểm tra.
2. Với $20$ trường ngẫu nhiên bậc không quá $4$ (hạt giống $1$), với $8$ khoảng con, mỗi khoảng $12$ nút, hiệu lớn nhất vào khoảng $1.5 \times 10^{-14}$. Các hàm dưới dấu tích phân trong các bản đồ đều trơn, nên sai số của quy tắc Gauss-Legendre giảm nhanh theo số nút.
3. Bản đồ góc dương, và mặt nằm bên ngoài đĩa bị bỏ đi trong bản đồ. Vậy vectơ hướng ra ngoài tại đường tròn chỉ vào trong đĩa, và đường tròn chạy cùng chiều kim đồng hồ, giống đường tròn trong của @exr:stk-annulus. Vì thế mã lấy trừ tích phân ngược chiều kim đồng hồ. Tổng của hai vế trên lỗ và trên phần bù của nó là $\int_T d\omega = 0$.
4. Sai số là $-7.2$ với $1$ khoảng con $2$ nút, $-1.8 \times 10^{-3}$ với $4$ nút và $-6.6 \times 10^{-8}$ với $6$ nút. Từ $2$ khoảng con $6$ nút trở đi nó ở gần $-7.6 \times 10^{-9}$ ($3.4 \times 10^{-11}$ tương đối), là sai số của các sai phân hữu hạn trong `SO3Density`. `TestSO3` chỉ kiểm tra mật độ tại một điểm, và kiểm tra thể tích tới $10^{-8}$.
:::

::: solution exr:stk-lean
```lean
example (f f' : ℝ → ℝ) (a b : ℝ) (hf : ∀ x ∈ Set.uIcc a b, HasDerivAt f (f' x) x)
    (hint : IntervalIntegrable f' MeasureTheory.volume a b) :
    ∫ x in a..b, f' x = f b - f a := by
  exact intervalIntegral.integral_eq_sub_of_hasDerivAt hf hint
```
Tệp đã được kiểm tra với Mathlib.
:::
