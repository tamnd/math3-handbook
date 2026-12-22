---
title: Lời giải
source: content/G4-manifolds/10-de-rham/solutions.md
source_hash: "43a0fefe"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:drc-definition
1. Một dạng trên một hợp rời là một cặp dạng, mỗi dạng trên một phần. Vậy $H^0 \cong \mathbb{R}^2$, mỗi thành phần một hằng số. $H^1 \cong H^1(\mathbb{R}) \oplus H^1(S^1) = 0 \oplus \mathbb{R} = \mathbb{R}$, theo @ex:drc-line và @prop:drc-circle.
2. Có. $\eta - \omega = d(\cos\theta)$ là khớp. Tích $[\omega] \wedge [\eta]$ là lớp của một $2$-dạng trên một đa tạp có số chiều $1$, nên nó bằng $0$.
3. $F^*d\theta = d(3\theta) = 3 \, d\theta$, nên $F^*[d\theta] = 3[d\theta]$.
:::

::: answer chk:drc-homotopy
1. $\mathbb{R}^n$ và mỗi quả cầu mở đều hình sao. Theo @thm:drc-poincare-lemma, $H^0 \cong \mathbb{R}$ và $H^k = 0$ với $k \ge 1$.
2. Gọi $i \colon S^2 \to \mathbb{R}^3 \setminus \{0\}$ là phép bao hàm và $r(x) = x / |x|$. Khi đó $r \circ i = \mathrm{id}$, và $H(x, t) = (1 - h(t))x + h(t) \, x/|x|$, với hàm bậc thang $h$ của @eq:pou-step, là một đồng luân từ $\mathrm{id}$ tới $i \circ r$ không đi qua $0$. Theo @thm:drc-homotopy-invariance, $i^*$ là một đẳng cấu. Dạng $(x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy) / |x|^3$ đóng và thu hẹp về dạng diện tích.
3. $i_{\partial_t}(t \, dt \wedge dx) = t \, dx$, nên $K\omega = \int_0^1 t \, dt \; dx = \frac{1}{2} dx$. Để kiểm tra @eq:drc-homotopy-formula: $d\omega = 0$, $dK\omega = 0$, và $i_1^*\omega = i_0^*\omega = 0$, vì $dt$ kéo lùi về $0$.
:::

::: answer chk:drc-mayer-vietoris
1. Đặt $\sigma$ bằng $s_A$ trên $A$ và bằng $s_B$ trên $B$. Theo chiều ngược kim đồng hồ, $\rho_U$ tăng từ $0$ lên $1$ trong $A$ và giảm từ $1$ xuống $0$ trong $B$. Vậy $\int_{S^1} \delta[\sigma] = s_A - s_B$. Vì tích phân là một đẳng cấu trên $H^1(S^1)$, hạt nhân của $\delta$ gồm các hằng $s_A = s_B$. Đó chính là ảnh của $H^0(U) \oplus H^0(V)$.
2. Khi đó $U \cap V = \emptyset$, mọi nhóm của nó bằng $0$, và dãy cho $H^k(M) \cong H^k(U) \oplus H^k(V)$ với mỗi $k$.
3. Lấy $p \in U \setminus V$. Khi đó $p \notin \operatorname{supp}\rho_V$, một tập đóng, nên $\rho_V\sigma$ bằng $0$ gần $p$, và phần mở rộng bằng $0$ là trơn. Hàm $\rho_U$ bằng $1$ gần $p$, nên $\rho_U\sigma$ không dần tới $0$ ở đó, và $\sigma$ không xác định tại $p$.
:::

::: answer chk:drc-spheres-tori
1. $\mathbb{R}^3 \setminus \{0\}$ có các nhóm của $S^2$ (@chk:drc-homotopy): $\mathbb{R}, 0, \mathbb{R}$. Phép chiếu xuyên tâm $x \mapsto x / |x|$ là một phép biến dạng của quả cầu đóng bỏ tâm lên mặt cầu biên của nó, nên quả cầu đó có cùng các nhóm.
2. Theo @eq:drc-kunneth, các số Betti của một tích là các hệ số của tích các đa thức $\sum_k b_k t^k$. Tại $t = -1$ điều này cho $\chi(M \times N) = \chi(M)\chi(N)$. Vậy $\chi(T^3) = 0$ và $\chi(S^2 \times S^2) = 4$.
3. $d(\cos\theta \, d\theta) = -\sin\theta \, d\theta \wedge d\theta = 0$ và $d(3 \, d\varphi) = 0$. Vì $\cos\theta \, d\theta = d(\sin\theta)$, $[\omega] = 0 \cdot [d\theta] + 3[d\varphi]$. Các chu kỳ $\int_a \omega = 0$ và $\int_b \omega = 6\pi$ cho cùng kết quả khi dùng @prop:drc-torus.
:::

::: answer chk:drc-projective
1. Không. $a^*$ đổi dấu của $x$, $dy$ và $dz$, nên $a^*(x \, dy \wedge dz) = -x \, dy \wedge dz$, và tương tự với các số hạng khác. Do đó $a^*\sigma = -\sigma$, đúng như @prop:drc-projective cần với $n = 2$.
2. $\mathbb{R}P^4$ có $1, 0, 0, 0, 0$ và $\chi = 1$. $\mathbb{R}P^5$ có $1, 0, 0, 0, 0, 1$ và $\chi = 0$.
3. $S^1 \times \mathbb{R}P^2$ compact, liên thông và có số chiều $3$. Nó không định hướng được: một định hướng của nó cùng với định hướng của $S^1$ sẽ định hướng $\mathbb{R}P^2$, với $(v, w)$ dương khi $(\partial_\theta, v, w)$ dương. Vậy $H^3 = 0$ theo phần 2 của @thm:drc-top-cohomology.
:::

::: answer chk:drc-degree
1. Trên $S^1$, $\bar{z} = z^{-1}$, nên ánh xạ là $z \mapsto z^{-1}$, với phép nâng $\theta \mapsto -\theta$. Bậc bằng $-1$.
2. Nếu $w$ không thuộc ảnh, thì $w$ là một giá trị chính quy không có nghịch ảnh nào, và @prop:drc-degree-count cho $\deg F = 0$. Trên $S^1$, ánh xạ có phép nâng $\theta \mapsto 2\pi \sin\theta$ có bậc $0$, vì phép nâng tuần hoàn. Nó là toàn ánh, vì phép nâng nhận mọi giá trị trong $[-2\pi, 2\pi]$.
3. Với mặt cầu đơn vị, $N$ là ánh xạ đồng nhất, có bậc $1$. Để kiểm tra, $K = 1$ và $\int K \, dA = 4\pi = \operatorname{Vol}(S^2)$.
:::

::: answer chk:drc-de-rham-theorem
1. Trên $a$, $\varphi$ là hằng và $\int_0^{2\pi} (2 + \cos\theta) \, d\theta = 4\pi$. Trên $b$, $\int_0^{2\pi} -d\varphi = -2\pi$. Trên $a + b$ tích phân bằng $4\pi - 2\pi = 2\pi$.
2. Giao là $S^2$ bỏ đi hai cực, một hình vành khăn. $H^1$ của nó là $\mathbb{R}$, nên nó không vi phôi với $\mathbb{R}^2$.
3. Theo @prop:drc-poincare-duality, $b_3 = b_1 = 0$ và $b_4 = b_0 = 1$. Vậy $\chi = 1 - 0 + 5 - 0 + 1 = 7$.
:::

::: answer chk:drc-link-g3
1. $\chi = 1 - 1 + 0 = 0$, nên $16 - 48 + F = 0$ và $F = 32$. Để kiểm tra, mỗi tam giác có $3$ cạnh và mỗi cạnh nằm trên $2$ tam giác, nên $3F = 2E = 96$.
2. $\chi(\Sigma_3) = -4$, nên $\deg N = \frac{1}{2}\chi = -2$ theo @eq:drc-gauss-map-degree.
3. $\int_{T^2} K \, dA = 2\pi\chi(T^2) = 0$. Theo @prop:drc-torus, mệnh đề chứng minh tính đơn ánh trong phần 1 của @thm:drc-top-cohomology cho $T^2$, lớp này bằng $0$, nên $K \, dA$ khớp. Độ cong dương của phần ngoài và độ cong âm của phần trong triệt tiêu lẫn nhau.
:::

## Bài tập

::: solution exr:drc-two-circles
$H^0 \cong \mathbb{R}^2$, với cơ sở gồm các hàm bằng $1$ trên một đường tròn và bằng $0$ trên đường tròn kia. Một $1$-dạng là một cặp $1$-dạng, nên $H^1 \cong H^1(S^1) \oplus H^1(S^1) \cong \mathbb{R}^2$ theo @prop:drc-circle. Một cơ sở gồm lớp của $(d\theta, 0)$ và lớp của $(0, d\theta)$.
:::

::: solution exr:drc-winding-twice
Về mặt địa phương $\theta \circ \gamma(t) = 2t + c$, nên $\gamma^* d\theta = 2 \, dt$ và $\int_\gamma d\theta = 4\pi$. Mỗi nửa trong hai nửa $[0, \pi]$ và $[\pi, 2\pi]$ là một phép tham số hóa lại bảo toàn định hướng của đường tròn đơn vị. Vậy $\int_\gamma \omega = 2\int_{S^1} \omega = 2$.
:::

::: solution exr:drc-circle-cube
Phép nâng của $F$ là $\theta \mapsto 3\theta$, nên $F^*d\theta = 3 \, d\theta$ và $\int_{S^1} F^*d\theta = 6\pi = 3 \int_{S^1} d\theta$. Vậy $\deg F = 3$. Các nghịch ảnh của $1$ là ba căn bậc ba của đơn vị. Tại mỗi điểm, đạo hàm của phép nâng bằng $3 > 0$, nên mỗi điểm được đếm là $+1$, và tổng bằng $3$.
:::

::: solution exr:drc-punctured-plane
1. $P^*\omega$ đóng, vì $d$ giao hoán với kéo lùi (@thm:dfm-pullback-d). Nửa mặt phẳng $(0, \infty) \times \mathbb{R}$ lồi, nên hình sao đối với $(1, 0)$, và $P^*\omega = dg$ theo @thm:drc-poincare-lemma, với nguyên hàm @eq:drc-ray-primitive có tâm tại $(1, 0)$.
2. Đặt $\tau(r, t) = (r, t + 2\pi)$. Vì $P \circ \tau = P$, $d(g \circ \tau) = \tau^*P^*\omega = P^*\omega = dg$. Vậy $g \circ \tau - g$ là hằng trên nửa mặt phẳng liên thông. Tại $r = 1$ nó bằng $\int_0^{2\pi} \frac{\partial g}{\partial t}(1, t) \, dt = \int_{S^1} \omega = 0$. Vậy $f(P(r, t)) = g(r, t)$ xác định một hàm $f$. Hàm này trơn, vì $P$ là một vi phôi địa phương, và $P^*(df) = dg = P^*\omega$ cho $df = \omega$.
3. Ánh xạ $[\omega] \mapsto \int_{S^1} \omega$ xác định tốt, vì các dạng khớp có tích phân $0$ trên các đường cong đóng (@prop:stk-exact-zero). Nó tuyến tính, và là toàn ánh vì $d\theta$ có tích phân $2\pi$. Phần 1 và 2 cho thấy hạt nhân của nó bằng $0$.
:::

::: solution exr:drc-antipodal-s2
1. Như trong @chk:drc-projective, $a^*\sigma = -\sigma$. Dạng $\sigma$ là dạng diện tích của $S^2$, với $\int_{S^2} \sigma = 4\pi \ne 0$. Vậy $\int a^*\sigma = -\int \sigma$ và $\deg a = -1$.
2. Nghịch ảnh duy nhất của $(0, 0, 1)$ là $p = (0, 0, -1)$, và $da_p = -\mathrm{id}$. Một cơ sở $(u, v)$ của $T_pS^2$ là dương khi $(n(p), u, v)$ dương trong $\mathbb{R}^3$, với $n$ là pháp tuyến hướng ra ngoài. Ta có $n(-p) = -n(p)$, nên bộ ba $\big(n(-p), -u, -v\big)$ là $-\mathrm{id}_{\mathbb{R}^3}$ áp dụng vào $(n(p), u, v)$. Định thức của nó có dấu $(-1)^3 = -1$. Vậy $a$ đảo ngược định hướng tại $p$, và $\deg a = -1$.
:::

::: solution exr:drc-torus-mv
Cả bốn tập $U$, $V$ và hai phần của $U \cap V$ đều là các hình trụ liên thông. Vậy dãy là $0 \to \mathbb{R} \to \mathbb{R}^2 \to \mathbb{R}^2 \to H^1(T^2) \to \mathbb{R}^2 \to \mathbb{R}^2$. Ánh xạ thứ nhất là $c \mapsto (c, c)$, có hạng $1$. Ánh xạ thứ hai là $(a, b) \mapsto (b - a, b - a)$, có hạng $1$. Theo tính khớp, hạt nhân của $\delta$ có số chiều $1$, nên $\delta$ có hạng $2 - 1 = 1$. Ánh xạ $H^1(U) \oplus H^1(V) \to H^1(U \cap V)$ lại là $(a, b) \mapsto (b - a, b - a)$ trong cơ sở $[d\varphi]$, với hạt nhân có số chiều $1$. Hạt nhân này là ảnh của $H^1(T^2)$, và hạt nhân của $H^1(T^2) \to \mathbb{R}^2$ là ảnh của $\delta$. Vậy $\dim H^1(T^2) = 1 + 1 = 2$.
:::

::: solution exr:drc-poincare-one
1. Lấy đạo hàm dưới dấu tích phân ta được $\partial_j f(x) = \int_0^1 \big( \sum_i t \, x^i \, \partial_j a_i(tx) + a_j(tx) \big) \, dt$. Với $\partial_j a_i = \partial_i a_j$, hàm dưới dấu tích phân là $\sum_i t \, x^i \, \partial_i a_j(tx) + a_j(tx) = \frac{d}{dt}\big( t \, a_j(tx) \big)$. Vậy $\partial_j f(x) = 1 \cdot a_j(x) - 0 = a_j(x)$.
2. $f(x, y) = \int_0^1 \big( 2t^2 xy \cdot x + t^2 x^2 \cdot y \big) \, dt = \int_0^1 3t^2 x^2 y \, dt = x^2 y$. Để kiểm tra, $d(x^2 y) = 2xy \, dx + x^2 \, dy$.
3. Gốc tọa độ nằm trên tia bị bỏ đi, nên các đoạn thẳng xuất phát từ $0$ không nằm trong miền, và công thức không có nghĩa. Mỗi đoạn thẳng từ $(1, 0)$ tới một điểm của miền đều không gặp tia đó. Góc $\theta \in (-\pi, \pi)$, $\theta(x, y) = 2\arctan\big( y / (x + \sqrt{x^2 + y^2}) \big)$, là một nguyên hàm trơn. Đó chính là nguyên hàm mà công thức có tâm tại $(1, 0)$ cho ta.
:::

::: solution exr:drc-klein
1. Chứng minh của @lem:drc-invariant áp dụng được mà không cần thay đổi gì. Ánh xạ thương $\pi \colon T^2 \to K$ là một vi phôi địa phương, và $\pi^*$ ánh xạ $\Omega^k(K)$ một đối một lên các dạng bất biến dưới $g$. Nếu $\pi^*\omega = d\eta$, thì $\pi^*\omega = d\big( \frac{1}{2}(\eta + g^*\eta) \big)$, và dạng lấy trung bình là bất biến, nên nó là $\pi^*$ của một dạng trên $K$. Do đó $\pi^* \colon H^k(K) \to H^k(T^2)$ là đơn ánh, với ảnh là các lớp bất biến.
2. $g^*d\theta = d\theta$ và $g^*d\varphi = -d\varphi$. Vậy $g^*$ là $\operatorname{diag}(1, -1)$ trên $H^1(T^2)$, và $g^*[d\theta \wedge d\varphi] = -[d\theta \wedge d\varphi]$.
3. Các lớp bất biến là $\mathbb{R}$ ở bậc $0$, $\mathbb{R}[d\theta]$ ở bậc $1$, và $0$ ở bậc $2$. Vậy các số Betti là $1, 1, 0$. Một mặt compact liên thông đã định hướng có $H^2 \cong \mathbb{R}$ theo @thm:drc-top-cohomology, nên $K$ không định hướng được.
:::

::: solution exr:drc-points-removed
1. Với $m = 1$, $\mathbb{R}^n \setminus \{p\}$ có các nhóm của $S^{n-1}$, như trong @ex:drc-punctured. Với $m \ge 2$, ta xoay sao cho các tọa độ thứ nhất đôi một khác nhau, và để $p_m$ có tọa độ thứ nhất lớn nhất. Chọn $c$ nằm giữa tọa độ thứ nhất của $p_m$ và tọa độ thứ nhất của các điểm còn lại, và chọn $\epsilon > 0$ nhỏ. Đặt $U = \{x_1 < c + \epsilon\} \setminus \{p_1, \dots, p_{m-1}\}$ và $V = \{x_1 > c\} \setminus \{p_m\}$. Một nửa không gian vi phôi với $\mathbb{R}^n$, nên $U$ là $\mathbb{R}^n$ bỏ đi $m - 1$ điểm và $V$ là $\mathbb{R}^n$ bỏ đi một điểm. $U \cap V$ là một tấm, có các nhóm của một điểm. Mọi tập đều liên thông, vì $n \ge 2$. Vậy $H^0(U) \oplus H^0(V) \to H^0(U \cap V)$ là toàn ánh, và @eq:drc-mayer-vietoris cho $H^k(M) \cong H^k(U) \oplus H^k(V)$ với $k \ge 1$. Theo quy nạp, $H^{n-1}(M) \cong \mathbb{R}^{m-1} \oplus \mathbb{R} = \mathbb{R}^m$, và các nhóm khác có bậc dương đều bằng $0$.
2. Gọi $C_j$ là một đường tròn nhỏ quanh $p_j$, nằm trong một đĩa không chứa $p_i$ nào khác. Gọi $\theta_i$ là góc quanh $p_i$. Dạng $d\theta_i$ đóng, với $\int_{C_j} d\theta_i = 2\pi$ khi $i = j$. Khi $i \ne j$, $d\theta_i$ khớp trên đĩa quanh $p_j$, nên tích phân bằng $0$. Do đó ánh xạ tuyến tính $H^1(M) \to \mathbb{R}^m$, $[\omega] \mapsto \big( \int_{C_j} \omega \big)_j$, là toàn ánh. Hai không gian đều có số chiều $m$, nên nó là đơn ánh: một dạng đóng có mọi tích phân này bằng $0$ thì khớp. Chiều ngược lại là @prop:stk-exact-zero.
:::

::: solution exr:drc-genus-two
1. Đặt $W = T^2 \setminus \{p\}$ và gọi $D$ là một đĩa quanh $p$. Khi đó $W \cap D = D \setminus \{p\}$, với các nhóm $\mathbb{R}, \mathbb{R}, 0$. Dãy bắt đầu bằng $0 \to \mathbb{R} \to H^0(W) \oplus \mathbb{R} \to \mathbb{R}$, và $W$ liên thông, nên ánh xạ cuối là toàn ánh và $\delta$ tiếp theo bằng $0$. Phần còn lại là $0 \to H^1(T^2) \to H^1(W) \to H^1(D \setminus \{p\}) \xrightarrow{\delta} H^2(T^2) \to H^2(W) \to 0$. Đặt $\sigma = d\theta / 2\pi$ trên đĩa thủng. Theo @eq:drc-connecting, $\delta[\sigma]$ là lớp của $d\rho_W \wedge \sigma$. Trong tọa độ cực, $\rho_W$ tăng từ $0$ gần $p$ lên $1$, nên tích phân bằng $1$. Vậy $\delta \ne 0$, $\delta$ là toàn ánh lên $\mathbb{R}$, và $H^2(W) = 0$. Khi đó $H^1(W) \to H^1(D \setminus \{p\})$ bằng $0$, nên $H^1(W) \cong H^1(T^2) \cong \mathbb{R}^2$.
2. Gọi $\bar{D}$ là một đĩa đóng bán kính $1$ quanh $p$, nằm trong một đĩa $D_2$ bán kính $2$. Chọn một ánh xạ trơn tăng $\phi$ từ $(0, 2)$ lên $(1, 2)$ với $\phi(r) = r$ gần $2$. Ánh xạ $re^{i\theta} \mapsto \phi(r)e^{i\theta}$ trên $D_2 \setminus \{p\}$, cùng với ánh xạ đồng nhất bên ngoài $D_2$, là một vi phôi từ $T^2 \setminus \{p\}$ lên $T^2 \setminus \bar{D}$.
3. $U$ và $V$ có các nhóm $\mathbb{R}, \mathbb{R}^2, 0$, và $U \cap V$ có $\mathbb{R}, \mathbb{R}, 0$. Mọi tập đều liên thông, nên một lần nữa $\delta$ đầu tiên bằng $0$. Dãy tiếp tục với $0 \to H^1(\Sigma_2) \to \mathbb{R}^4 \to \mathbb{R} \xrightarrow{\delta} H^2(\Sigma_2) \to 0$. Vậy $\delta$ là toàn ánh, và $H^2(\Sigma_2) \ne 0$ cho $\delta \ne 0$. Một ánh xạ tuyến tính khác không trên $\mathbb{R}$ là đơn ánh, nên $H^2(\Sigma_2) \cong \mathbb{R}$. Do đó $\mathbb{R}^4 \to \mathbb{R}$ bằng $0$, và $H^1(\Sigma_2) \cong \mathbb{R}^4$. Vậy $b_1(\Sigma_2) = 4$ và $b_2(\Sigma_2) = 1$.
:::

::: solution exr:drc-fixed-points
1. Đặt $H(x, t) = \big( (1 - t)F(x) - t x \big) / \big| (1 - t)F(x) - t x \big|$. Mẫu số bằng $0$ chỉ khi $(1 - t)F(x) = t x$. Cả hai đều là vectơ đơn vị, nên khi đó $t = \frac{1}{2}$ và $F(x) = x$, điều đã bị loại trừ. Vậy $H$ là một đồng luân trơn từ $F$ tới ánh xạ xuyên tâm đối, và $\deg F = (-1)^{n+1}$ theo @thm:drc-homotopy-invariance và @prop:drc-antipodal.
2. Cùng lập luận đó với $(1 - t)F(x) + t x$ cho một đồng luân từ $F$ tới ánh xạ đồng nhất, nên $\deg F = 1$.
3. Nếu $F$ không có điểm nào thuộc hai loại đó, thì $\deg F = (-1)^{n+1} = -1$ theo phần 1 và $\deg F = 1$ theo phần 2.
:::

::: solution exr:drc-derham1931
1. Theo @eq:drc-de-rham-map, mệnh đề thứ nhất nói rằng $I[\omega] = 0$ kéo theo $[\omega] = 0$: $I$ là đơn ánh. Một ánh xạ tuyến tính $H_k(M; \mathbb{R}) \to \mathbb{R}$ được xác định bởi các giá trị của nó trên một cơ sở. Vậy mệnh đề thứ hai nói rằng $I$ là toàn ánh.
2. $\omega = \frac{c_1}{2\pi} d\theta + \frac{c_2}{2\pi} d\varphi$. Nếu một dạng đóng $\omega$ có các chu kỳ bằng $0$ trên $a$ và $b$, thì $[\omega] = 0$ theo công thức của @prop:drc-torus, nên $\omega$ khớp.
3. Chúng nói rằng mỗi $1$-dạng đóng trên $S^2$ đều khớp. Gọi $U$ và $V$ lần lượt là $S^2$ bỏ đi cực bắc và bỏ đi cực nam. Cả hai đều vi phôi với $\mathbb{R}^2$, và $U \cap V$ là một hình vành khăn. Trong $H^0(U) \oplus H^0(V) \to H^0(U \cap V) \xrightarrow{\delta} H^1(S^2) \to H^1(U) \oplus H^1(V) = 0$, ánh xạ thứ nhất là toàn ánh. Vậy $\delta = 0$ và $H^1(S^2) = 0$.
:::

::: solution exr:drc-bott1982
1. Dùng quy nạp theo $m$, cho mọi đa tạp có một phủ tốt gồm $m$ tập. Với $m = 1$, $M \cong \mathbb{R}^n$. Ở bước quy nạp, đặt $U = U_1 \cup \dots \cup U_{m-1}$ và $V = U_m$. Các tập $U_i \cap U_m$, $i < m$, phủ $U \cap V$, và mỗi giao khác rỗng của chúng là một giao của các $U_i$. Vậy chúng tạo thành một phủ tốt với nhiều nhất $m - 1$ tập. Theo tính khớp tại $H^k(M)$ trong @eq:drc-mayer-vietoris, $\dim H^k(M) \le \dim H^{k-1}(U \cap V) + \dim H^k(U) + \dim H^k(V)$, số này hữu hạn theo giả thiết quy nạp.
2. Nếu $f$ có giá compact, thì $\int_{\mathbb{R}} f' \, dx = 0$, nên $\int$ xác định trên $H^1_c(\mathbb{R})$. Nó là toàn ánh, vì một hàm bướu có tích phân khác không. Đặt $\omega = g \, dx$ có giá compact và $\int g = 0$. Khi đó $f(x) = \int_{-\infty}^x g$ bằng $0$ bên trái giá và bằng $\int g = 0$ bên phải giá. Vậy $f$ có giá compact và $df = \omega$.
3. Mỗi $g \, dx$ là $d$ của $\int_0^x g$, nên $H^1(\mathbb{R}) = 0$. Nguyên hàm trong phần 2 không có giá compact khi $\int g \ne 0$. Phép ghép cặp $([\omega], [f]) \mapsto \int_{\mathbb{R}} f \omega$ giữa $H^1_c(\mathbb{R})$ và $H^0(\mathbb{R})$ là hoàn hảo. Trên một đa tạp không compact, đối ngẫu ghép cặp $H^k$ với $H^{n-k}_c$.
:::

::: solution exr:drc-compute-betti
1. Mặt xuyến trên $3 \times 4$ ô vuông có các số Betti $1, 2, 1$ trên cả hai trường. Chai Klein có $1, 1, 0$ trên $\mathbb{Q}$ và $1, 2, 1$ trên $\mathbb{Z}/2$. Các nhóm de Rham của @exr:drc-klein trùng với cột của $\mathbb{Q}$. Trên $\mathbb{Z}/2$ chai Klein trông giống một mặt xuyến, vì định hướng không đóng vai trò gì khi lấy modulo $2$.
2. Hình bát diện có $1, 0, 1$ trên cả hai trường, giống như hình tứ diện. Cả hai đều là tam giác phân của $S^2$, và các số Betti không phụ thuộc vào cách tam giác phân.
3. Biên của $4$-đơn hình có $1, 0, 0, 1$ trên cả hai trường, đúng như @thm:drc-spheres cho với $S^3$.
:::

::: solution exr:drc-compute-degree
1. Với $z^2\bar{z} = |z|^2 z$, `Degree` tìm được một nghịch ảnh với dấu dương: $3^{1/3} \approx 1.4422$ với $w = 3$, và $\approx 0.5848 + 1.1696i$ với $w = 1 + 2i$. Ánh xạ kéo giãn mỗi tia, nên bậc bằng $1$. Với $(z^3 - 1)/(z^2 + 4)$ nó tìm được ba nghịch ảnh với dấu dương, chẳng hạn $3.8686$ và $-0.4343 \pm 1.7809i$ với $w = 3$. Với $w = 1 + 2i$ chúng là $2.1975 + 1.6563i$, $-1.0099 + 1.9157i$ và $-0.1876 - 1.5719i$. Ánh xạ này chỉnh hình, nên $\det dF = |F'|^2 > 0$, và bậc bằng $3$.
2. $F(z) = z(1 + 0.1/|z|^2)$ ánh xạ mỗi tia vào chính nó, với $r \mapsto r + 0.1/r$. Với $w = 3$ các nghịch ảnh là $0.0337$ với dấu $-1$ và $2.9663$ với dấu $+1$. Với $w = 1 + 2i$ chúng là $0.0204 + 0.0408i$ và $0.9796 + 1.9592i$, lại là $-1$ và $+1$. Với $w = 0.5i$ không có nghịch ảnh nào, vì $r + 0.1/r \ge 2\sqrt{0.1} \approx 0.632$. Mỗi lần đếm đều cho $0$. Các nghịch ảnh của $\infty$ là $0$ và $\infty$. Gần $0$, $F$ gần với $0.1/\bar{z}$, ánh xạ này đảo ngược định hướng, và gần $\infty$ nó gần với $z$. Vậy $\deg F = 0$.
:::

::: solution exr:drc-lean
```lean
example (f : ℝ → ℝ) (s : Set ℝ) (hs : IsOpen s) (hc : IsPreconnected s)
    (hf : DifferentiableOn ℝ f s) (h0 : ∀ x ∈ s, deriv f x = 0) {x y : ℝ}
    (hx : x ∈ s) (hy : y ∈ s) : f x = f y := by
  exact hs.is_const_of_deriv_eq_zero hc hf (fun z hz => h0 z hz) hx hy
```
Bổ đề cần `s.EqOn (deriv f) 0`, tức là $f' = 0$ tại mỗi điểm của $s$, và giả thiết `h0` cho đúng điều đó.
:::
