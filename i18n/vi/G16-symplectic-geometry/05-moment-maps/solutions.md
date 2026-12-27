---
title: "Lời giải"
source: content/G16-symplectic-geometry/05-moment-maps/solutions.md
source_hash: "3b9e202e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:momt-opening
1. Theo @eq:momt-zone, phần ở phía trên độ cao $h$ có diện tích $2\pi(1 - h)$. Nó phải là một phần ba hoặc hai phần ba của $4\pi$. Vậy $1 - h = \frac23$ hoặc $1 - h = \frac43$, và $h = \pm\frac13$.
2. Hàm Hamilton là $H = 4\pi h$, vì trường này gấp đôi trường của $2\pi h$. Khoảng các giá trị của nó có độ dài $8\pi$, nhưng diện tích là $4\pi$. Một điểm đã trở về sau thời gian $\frac12$, nên đới cầu giữa hai độ cao được quét hai lần trong thời gian $1$.
:::

::: answer chk:momt-definition
1. Ta có $H^1(\mathbb{R}^{2n}; \mathbb{R}) = 0$, nên có một ánh xạ mômen theo phần 1 của @prop:momt-existence. Xuyến là compact, nên trung bình của @thm:momt-equivariant cho một ánh xạ mômen đẳng biến.
2. Hàm mới là $\mu_\xi + \beta(\xi_M)$. Dòng của $\xi_M$ giữ nguyên $\beta$ và $d\beta = 0$, nên $d(\beta(\xi_M)) = 0$ theo @thm:dfm-cartan. Trên một $M$ liên thông, thay đổi này là một hằng số $\eta \in \mathfrak{g}^*$. Cả hai ánh xạ đều đẳng biến, nên $\eta$ được $G$ giữ cố định.
:::

::: answer chk:momt-linear
1. Tác động này là tác động của @ex:momt-torus với thời gian được nhân với $-k$. Vậy $\mu(z) = -\pi k\lvert z\rvert^2$.
2. Trung điểm là $(\frac\pi2, \frac\pi2)$. Các điểm nằm phía trên nó là $[0 : z_1 : z_2]$ với $\lvert z_1\rvert = \lvert z_2\rvert$. Đó là các điểm $[0 : 1 : e^{i\theta}]$, một đường tròn trong đường thẳng $z_0 = 0$.
:::

::: answer chk:momt-coadjoint
1. Nhóm liên thông, nên quỹ đạo là một điểm khi và chỉ khi $\xi \cdot \eta = 0$ với mọi $\xi$. Theo @eq:momt-coadjoint-field, điều này nói rằng $\eta([\xi, \zeta]) = 0$ với mọi $\xi$ và $\zeta$.
2. Số chiều là số chẵn và không quá $3$, nên nó là $0$ hoặc $2$. Với $SO(3)$ cả hai đều xuất hiện.
:::

::: answer chk:momt-unitary-orbits
1. Nhóm con ổn định là $U(2) \times U(2) \times U(1)$ có số chiều $4 + 4 + 1 = 9$. Quỹ đạo có số chiều $25 - 9 = 16$.
2. Các điểm bất động là các ma trận chéo của quỹ đạo, nên chúng là các thứ tự khác nhau của các trị riêng. Có sáu điểm với $(3, 1, 0)$ và ba điểm với $(1, 1, 0)$.
:::

::: answer chk:momt-homogeneous
1. Nghịch ảnh của một điểm $\eta$ đóng trong $M$, và nó rời rạc, vì $\mu$ là một vi phôi địa phương lên quỹ đạo. Một tập con đóng rời rạc của một không gian compact là hữu hạn.
2. Nó được dùng hai lần. Ảnh của $\mu$ là một quỹ đạo vì $\mu(g \cdot x) = g \cdot \mu(x)$. Và đạo hàm của quy tắc này, $d\mu(\xi_M) = \xi \cdot \mu$, cho $\omega(\xi_M, \zeta_M) = \langle\mu, [\xi, \zeta]\rangle$. Vậy $\omega$ là dạng kéo lùi của dạng của quỹ đạo.
:::

::: answer chk:momt-obstruction
1. Có. Trường là $\partial_x$, và $i_{\partial_x}(dx \wedge dy) = dy$. Trên mặt trụ, $y$ là một hàm, và nó là một ánh xạ mômen. Trên mặt xuyến, dạng đóng $dy$ không khớp.
2. Có. Các thành phần là $\mu_a(z) = \omega_0(a, z)$, và $\{\mu_a, \mu_b\} = \omega_0(a, b) = 0$ trên một không gian con Lagrange. Vậy $\mu$ không đổi dọc theo nhóm, và tác động đối phụ hợp của một nhóm giao hoán là tầm thường.
:::

::: answer chk:momt-image
1. Quỹ đạo của $u$ là cả mặt cầu, nên hạt nhân là $0$. Nhóm con ổn định gồm các phép quay quanh $u$, và đại số Lie của nó là $\mathbb{R}u$. Vậy ảnh là mặt phẳng vuông góc với $u$, tức là mặt phẳng tiếp xúc của mặt cầu.
2. Không. Đa tạp này liên thông và có số chiều $4$, nên $n = 2$, và @thm:momt-torus-dimension cho $\dim T \le 2$.
:::

## Bài tập

::: solution exr:momt-space-translations
Với $c \in \mathbb{R}^3$ trường là $\sum_j c_j\partial_{q_j}$, và $i_{\partial_{q_j}}\omega_0 = dp_j$. Vậy $\mu_c = c \cdot p + \text{hằng số}$, và các ánh xạ mômen là $\mu(q, p) = p + \eta$ với $\eta \in \mathbb{R}^3$. Nhóm này giao hoán, nên tác động đối phụ hợp của nó không dời điểm nào, và đẳng biến nghĩa là bất biến. Các phép tịnh tiến không làm thay đổi $p$. Vậy tất cả các ánh xạ này đều đẳng biến.
:::

::: solution exr:momt-diagonal-circle
Đường tròn này là đường chéo trong $T^2$, nên $\mu = \pi\lvert z_1\rvert^2 + \pi\lvert z_2\rvert^2 = \pi\lvert z\rvert^2$ theo @eq:momt-torus. Ảnh là $[0, \infty)$. Tập mức của $c > 0$ là mặt cầu $S^3$ có bán kính $\sqrt{c/\pi}$, và tập mức của $0$ là một điểm. Ta có $d\mu = 0$ chỉ tại $z = 0$, điểm bất động duy nhất.
:::

::: solution exr:momt-weights
Phần tử $1$ của đại số Lie đi đến $(1, 2)$ trong $\mathbb{R}^2$. Vậy @eq:momt-torus cho $\mu = \pi(\lvert z_1\rvert^2 + 2\lvert z_2\rvert^2)$.

Nếu $z_1 \ne 0$, thì nhóm con ổn định là $\{0\}$. Nếu $z_1 = 0$ và $z_2 \ne 0$, thì $e^{-4\pi it} = 1$, và nhóm con ổn định là $\{0, \frac12\}$. Nhóm con ổn định của $0$ là $T^1$. Trên $S^3$ ta có $\mu = \pi(1 + \lvert z_2\rvert^2)$, và $\lvert z_2\rvert^2$ nhận mọi giá trị trong $[0, 1]$. Ảnh là $[\pi, 2\pi]$.
:::

::: solution exr:momt-constant
Ta có $(\mu + \eta)(g \cdot x) = g \cdot \mu(x) + \eta$ và $g \cdot (\mu + \eta)(x) = g \cdot \mu(x) + g \cdot \eta$, vì tác động đối phụ hợp là tuyến tính. Hai vế này bằng nhau khi và chỉ khi $g \cdot \eta = \eta$. Với $SO(3)$ quỹ đạo của $\eta \ne 0$ là một mặt cầu (@ex:momt-so3), nên chỉ $\eta = 0$ là có thể. Một xuyến giao hoán, nên mỗi $\eta$ đều có thể.
:::

::: solution exr:momt-subgroup
1. Với $\xi \in \mathfrak{h}$ hàm $(\rho \circ \mu)_\xi$ là $\mu_\xi$, và vi phân của nó là $\omega(\xi_M, \cdot)$. Với $h \in H$ và $\xi \in \mathfrak{h}$, vectơ $\operatorname{Ad}_{h^{-1}}\xi$ là như nhau trong $H$ và trong $G$. Vậy $\rho(h \cdot \eta) = h \cdot \rho(\eta)$, và $\rho \circ \mu$ đẳng biến.
2. Phần tử $1$ của đại số Lie của đường tròn là $(1, 2)$. Vậy ánh xạ mômen là $a_1 + 2a_2$ với $(a_1, a_2)$ lấy từ @eq:momt-simplex. Trên tam giác có các đỉnh $(0, 0)$, $(\pi, 0)$ và $(0, \pi)$, các giá trị của nó lấp đầy $[0, 2\pi]$. Đường tròn nhân các tọa độ với $1$, $e^{-2\pi is}$ và $e^{-4\pi is}$. Đây là ba nhân tử khác nhau, nên một điểm bất động chỉ có một tọa độ khác $0$. Các điểm bất động là ba điểm nằm phía trên các đỉnh, với các giá trị $0$, $\pi$ và $2\pi$.
:::

::: solution exr:momt-products
1. Trường tại $(x_1, x_2)$ là $(\xi_{M_1}(x_1), \xi_{M_2}(x_2))$. Vậy $\mu(x_1, x_2) = \mu_1(x_1) + \mu_2(x_2)$ là một ánh xạ mômen, và nó đẳng biến nếu $\mu_1$ và $\mu_2$ đẳng biến.
2. Trên mặt cầu đơn vị với dạng diện tích của nó, $\mu_1(u) = u$ (@ex:momt-so3 với $r = 1$). Vậy $\mu(u, v) = u + v$. Độ dài $\lvert u + v\rvert$ nhận mọi giá trị trong $[0, 2]$, và các phép quay quay tổng này đến mỗi hướng. Vậy ảnh là hình cầu đóng có bán kính $2$. Nghịch ảnh của $0$ là $\{ (u, -u) \}$, một mặt cầu có số chiều $2$. Với các vectơ tiếp xúc $(w, -w)$ và $(w', -w')$ dạng này là $u \cdot (w \times w') + (-u) \cdot (w \times w') = 0$. Vậy nó là một đa tạp con Lagrange.
:::

::: solution exr:momt-sl2-plane
1. Ta có $\xi z = (aq + bp, cq - ap)$, và do đó
$$ \mu_\xi(q, p) = \tfrac12\omega_0(\xi z, z) = \tfrac12\bigl( (aq + bp)p - (cq - ap)q \bigr) = aqp + \tfrac12bp^2 - \tfrac12cq^2 . $$
Dao động tử ứng với $a = 0$, $b = 1$, $c = -1$.

2. Các hàm $qp$, $p^2$ và $q^2$ là một cơ sở của các dạng toàn phương, nên ánh xạ này là một song ánh. Theo @prop:momt-linear, $\mu$ đẳng biến, và @prop:momt-poisson-map cho $\{\mu_\xi, \mu_\zeta\} = \mu_{[\xi, \zeta]}$.

3. Cơ sở với $a = 1$, hoặc $b = 1$, hoặc $c = 1$ cho $x = qp$, $y = \frac12p^2$ và $w = -\frac12q^2$. Vậy $x^2 = -4yw$ với $y \ge 0$ và $w \le 0$. Với $Y = y - w$ và $Z = y + w$, đây là $x^2 + Z^2 = Y^2$, $Y \ge 0$: một nửa của một mặt nón, kể cả đỉnh của nó. Mỗi điểm của nó đều xuất hiện, vì $q^2$, $p^2$ và dấu của $qp$ xác định $\pm(q, p)$. Mỗi điểm khác đỉnh đến từ hai điểm $\pm z$.
:::

::: solution exr:momt-sl2-orbits
1. Ta có $(g \cdot \eta)(\xi) = \operatorname{tr}(Ag^{-1}\xi g) = \operatorname{tr}(gAg^{-1}\xi)$.

2. Số $\det A = z^2 - x^2 - y^2$ không đổi trên các quỹ đạo. Ma trận $A = 0$ là một quỹ đạo. Cho $A \ne 0$.

- *$\det A = -s^2 < 0$.* Các trị riêng là $\pm s$. Lấy các vectơ riêng làm các cột của $P$, và co giãn một trong hai vectơ sao cho $\det P = 1$. Khi đó $A = P\operatorname{diag}(s, -s)P^{-1}$. Vậy đây là một quỹ đạo, một hyperboloid một tầng.
- *$\det A = s^2 > 0$.* Không có vectơ riêng thực, nên $\det(v, Av) \ne 0$ với mọi $v \ne 0$. Mặt phẳng bỏ đi $0$ là liên thông, nên dấu $\varepsilon$ của số này chỉ phụ thuộc vào $A$. Nó không đổi trên quỹ đạo, vì $\det(gv, gAg^{-1}gv) = \det(v, Av)$. Co giãn $v$ sao cho $\det(v, Av) = \varepsilon s$. Khi đó $P$ có các cột $v$ và $\frac{\varepsilon}{s}Av$ nằm trong $G$. Theo $A^2 = -s^2I$, ma trận $P^{-1}AP$ chỉ phụ thuộc vào $s$ và $\varepsilon$. Vậy có hai quỹ đạo, là hai tầng của một hyperboloid. Với $v = (1, 0)$ số này là $y - z$, và nó có dấu của $-z$.
- *$\det A = 0$.* Bây giờ $A^2 = 0$. Với $v$ nằm ngoài đường thẳng $\ker A$ ta có $\det(v, Av) \ne 0$. Ánh xạ $v \mapsto -v$ đổi chỗ hai phía của đường thẳng này và giữ nguyên số đó. Vậy dấu $\varepsilon$ của nó chỉ phụ thuộc vào $A$. Co giãn $v$ sao cho số này là $\varepsilon$, và lấy $P$ có các cột $v$ và $\varepsilon Av$. Khi đó $P^{-1}AP$ chỉ phụ thuộc vào $\varepsilon$. Vậy có hai quỹ đạo, là hai nửa của mặt nón $z^2 = x^2 + y^2$ không kể đỉnh.

Tất cả có ba quỹ đạo có $\det A = 0$: đỉnh và hai nửa mặt nón.

3. Hai nửa mặt nón không đóng, vì $0$ là một điểm giới hạn. Các quỹ đạo khác đều đóng: mỗi quỹ đạo là một thành phần liên thông của một tập mức đóng của $\det$ không chứa $0$, hoặc nó là $\{0\}$.
:::

::: solution exr:momt-spectrum-two-ones
Ma trận $P = I - A$ có các trị riêng $0$, $0$ và $1$. Vậy nó là phép chiếu lên một đường thẳng, và các ma trận này lập thành quỹ đạo $\mathcal{O}'$ của $\operatorname{diag}(1, 0, 0)$. Theo @eq:momt-fs-orbit, quỹ đạo này là $\mathbb{C}P^2$ với $\omega_{\mathrm{FS}}$. Ánh xạ này là hạn chế của một ánh xạ afin của các ma trận Hermite, và nó là nghịch đảo của chính nó. Vậy nó là một vi phôi.

Nó giao hoán với $U(3)$, nên nó đưa $\xi \cdot A$ đến $\xi \cdot P$. Vì $\operatorname{tr}[\xi, \zeta] = 0$, ta có $\langle I - A, [\xi, \zeta]\rangle = -\langle A, [\xi, \zeta]\rangle$. Vậy dạng kéo lùi của $\omega_{\mathrm{FS}}$ là $-\omega_{\mathcal{O}}$: ánh xạ này đổi dấu của dạng.

Các đường chéo của các phép chiếu $P$ là các điểm với $a_j \ge 0$ và $a_1 + a_2 + a_3 = 1$. Vậy các đường chéo của các ma trận $A$ là các điểm $(1, 1, 1) - a$. Chúng lấp đầy tam giác có các đỉnh $(1, 1, 0)$, $(1, 0, 1)$ và $(0, 1, 1)$.
:::

::: solution exr:momt-one-map
Cho $\mu$ và $\mu'$ đẳng biến. Theo phần 3 của @prop:momt-existence, $\mu' = \mu + \eta$, và theo @exr:momt-constant, $g \cdot \eta = \eta$ với mọi $g$. Đạo hàm tại $g = e$ cho $\eta([\xi, \zeta]) = 0$ với mọi $\xi$ và $\zeta$ (@eq:momt-coadjoint-field). Vì $[\mathfrak{g}, \mathfrak{g}] = \mathfrak{g}$, $\eta = 0$. Vậy có nhiều nhất một ánh xạ như thế.

Nếu $G$ compact, thì phần 2 của @prop:momt-existence cho một ánh xạ mômen, và @thm:momt-equivariant làm cho nó đẳng biến. Từ này là cần thiết: nếu $\mathfrak{g} \ne 0$, thì $\mu + \eta$ với $\eta \ne 0$ là một ánh xạ mômen khác, và nó không đẳng biến.
:::

::: solution exr:momt-conjugation
Trường của $\xi \in \mathfrak{u}(n)$ là $\xi Z - Z\xi$. Tác động này tuyến tính, nên $\mu_\xi(Z) = \frac12\omega_0(\xi Z - Z\xi, Z)$ theo @prop:momt-linear. Đây là tổng của hai hàm của @ex:momt-unitary, và
$$ \mu(Z) = ZZ^* - Z^*Z . $$
Với $Z = A + iB$ và $Z^* = A - iB$, ta được $ZZ^* = A^2 + B^2 - i(AB - BA)$ và $Z^*Z = A^2 + B^2 + i(AB - BA)$. Vậy $\mu = -2i(AB - BA)$. Nó là $0$ khi và chỉ khi $A$ và $B$ giao hoán, tức là khi $Z$ là một ma trận chuẩn tắc. Theo định lý phổ, đó là các ma trận có một cơ sở trực chuẩn gồm các vectơ riêng.
:::

::: solution exr:momt-line-area
1. $\mu([z]) = \pi\lvert z_1\rvert^2/\lvert z\rvert^2$, và ảnh là $[0, \pi]$.
2. Với $0 < s < \pi$ và $t \in \mathbb{R}/\mathbb{Z}$ cho $F(s, t) = [\sqrt{\pi - s} : e^{-2\pi it}\sqrt s]$. Đây là một song ánh trơn lên $\mathbb{C}P^1$ không kể hai điểm bất động, và $\mu(F(s, t)) = s$. Vectơ $\partial_tF$ là trường $\xi_M$ của $\xi = 1$. Vậy
$$ \omega_{\mathrm{FS}}(\partial_tF, \partial_sF) = d\mu(\partial_sF) = 1 , \qquad F^*\omega_{\mathrm{FS}} = dt \wedge ds . $$
Vậy $F$ là một vi phôi. Miền xác định của nó có diện tích $\pi \cdot 1$, tức là độ dài của ảnh nhân với chu kỳ. Hai điểm có diện tích $0$.
3. Ánh xạ mômen là $2\mu$, với ảnh $[0, 2\pi]$. Các điểm ứng với các thời gian $t$ và $t + \frac12$ bằng nhau, nên miền xác định là $0 < t < \frac12$. Diện tích là $2\pi \cdot \frac12 = \pi$, một nửa của độ dài.
:::

::: solution exr:momt-orbit-volume
Nhóm con ổn định của $\Lambda$ là nhóm $T$ gồm các ma trận unita chéo, vì các $\lambda_j$ khác nhau. Vậy $F_\lambda(gT) = g\Lambda g^*$ là một vi phôi $U(n)/T \to \mathcal{O}_\lambda$ giao hoán với $U(n)$. Dạng $F_\lambda^*\omega$ bất biến dưới $U(n)$, nên ta biết nó khi ta biết nó tại điểm $eT$. Ở đó không gian tiếp xúc là $\mathfrak{u}(n)/\mathfrak{t}$, với các tọa độ $v_{jk} = \xi_{kj} \in \mathbb{C}$ với $j < k$.

Ta có $\operatorname{tr}(\Lambda[\xi, \zeta]) = \sum_{j < k}(\lambda_j - \lambda_k)(\xi_{jk}\zeta_{kj} - \zeta_{jk}\xi_{kj})$. Với $\xi_{jk} = -\bar v_{jk}$, và với $w_{jk} = \zeta_{kj}$, nhân tử cuối là $-\bar vw + \bar wv = -2i\operatorname{Im}(\bar vw)$. Vậy
$$ \omega(\xi \cdot \Lambda, \zeta \cdot \Lambda) = \tfrac i2\operatorname{tr}(\Lambda[\xi, \zeta]) = \sum_{j < k}(\lambda_j - \lambda_k)\operatorname{Im}(\bar v_{jk}w_{jk}) . $$
Mỗi số hạng là $\lambda_j - \lambda_k$ nhân với dạng diện tích của một mặt phẳng. Lũy thừa $\omega^m/m!$ là tích của $m$ $2$-dạng giao hoán này. Vậy tại $eT$ nó là $P(\lambda) = \prod_{j < k}(\lambda_j - \lambda_k)$ nhân với một dạng không phụ thuộc vào $\lambda$.

Cho $\kappa = (n, n - 1, \dots, 1)$. Hai dạng $F_\lambda^*(\omega^m/m!)/P(\lambda)$ và $F_\kappa^*(\omega^m/m!)/P(\kappa)$ trùng nhau tại $eT$, và cả hai đều bất biến. Vậy chúng bằng nhau trên $U(n)/T$. Cả hai số $P$ đều dương, nên các định hướng cũng trùng nhau. Tích phân cho thể tích $C_nP(\lambda)$, trong đó $C_n$ là thể tích của $\mathcal{O}_\kappa$ chia cho $P(\kappa)$. Theo @ex:momt-two-by-two, diện tích với $n = 2$ là $\pi(\lambda_1 - \lambda_2)$, nên $C_2 = \pi$.
:::

::: solution exr:momt-cotangent-group
Cho $L_g(h) = gh$ và $R_g(h) = hg$.

1. Các trường trên $G$ tại $g$ là $\frac{d}{dt}\exp(t\xi)g = dR_g\xi$ và $\frac{d}{dt}g\exp(-t\xi) = -dL_g\xi$. Vậy @eq:momt-lifted cho
$$ \langle\mu_L(\alpha), \xi\rangle = \alpha(dR_g\xi) , \qquad \langle\mu_R(\alpha), \xi\rangle = -\alpha(dL_g\xi) . $$
Vì $dL_g\operatorname{Ad}_{g^{-1}}\xi = dR_g\xi$, ta được $\langle -g \cdot \mu_R(\alpha), \xi\rangle = \alpha(dL_g\operatorname{Ad}_{g^{-1}}\xi) = \langle\mu_L(\alpha), \xi\rangle$.

2. Ánh xạ này trơn, và nghịch đảo của nó $(g, \eta) \mapsto \eta \circ (dR_g)^{-1}$ cũng trơn. Theo @prop:momt-exact, $\mu_L$ đẳng biến đối với tác động trái, nên $h$ tác động bởi $(g, \eta) \mapsto (hg, h \cdot \eta)$. Tác động kia đưa $\alpha \in T_g^*G$ đến $\alpha \circ dR_h$ tại $gh^{-1}$. Ở đó $\mu_L$ có giá trị $\alpha(dR_h\,dR_{gh^{-1}}\xi) = \alpha(dR_g\xi)$. Vậy $h$ tác động bởi $(g, \eta) \mapsto (gh^{-1}, \eta)$.

3. Theo phần 1, hoặc bằng cùng phép tính cho tác động trái, $\mu_R$ không thay đổi khi ta dời $\alpha$ bằng một phép tịnh tiến trái. Vậy một hàm của $\mu_R$ bất biến dưới tác động trái, và $\mu_L$ không đổi dọc theo dòng của nó. Với một vật rắn, $G = SO(3)$, và $\mu_L$ là mômen động lượng trong không gian. Nó không đổi, nhưng $-\mu_R$, mômen động lượng trong vật, chuyển động trên một mặt cầu.
:::

::: solution exr:momt-genus-two
1. Cho $\theta_t$ là tác động của $t$, và $\bar\beta = \int_0^1\theta_t^*\beta\,dt$. Theo @thm:dfm-cartan và $d\beta = 0$ ta có $\frac{d}{ds}\theta_s^*\beta = d\bigl( \beta(X) \circ \theta_s \bigr)$. Tích phân trên $0 \le s \le t$ rồi theo $t$ cho thấy rằng $\bar\beta - \beta = dh$ với một hàm trơn $h$. Dạng $\bar\beta$ đóng và bất biến. Vậy $0 = L_X\bar\beta = d(\bar\beta(X))$, và $\bar\beta(X)$ không đổi trên $\Sigma$. Mặt này compact, nên $\mu$ có một điểm cực đại. Ở đó $d\mu = 0$ và $X = 0$. Vậy hằng số này là $0$.

2. Theo phần 1 và @prop:stk-exact-zero, $\int\beta \wedge \gamma = \int\bar\beta \wedge \bar\gamma$. Tại một điểm với $X \ne 0$, lấy một cơ sở $X, w$ của mặt phẳng tiếp xúc. Khi đó $(\bar\beta \wedge \bar\gamma)(X, w) = \bar\beta(X)\bar\gamma(w) - \bar\beta(w)\bar\gamma(X) = 0$. Vậy $\bar\beta \wedge \bar\gamma = 0$ ở những nơi mà $X \ne 0$. Các điểm với $X = 0$ là các điểm bất động của đường tròn. Nếu chúng chứa một tập mở, thì đường tròn sẽ giữ cố định toàn bộ $\Sigma$ theo bước 3 trong chứng minh của @thm:momt-torus-dimension. Vậy các điểm với $X \ne 0$ trù mật, và $\bar\beta \wedge \bar\gamma = 0$ ở mọi nơi.

3. Mặt $\Sigma$ chứa một tập mở $V$ là một mặt xuyến $T^2$ bỏ đi một đĩa đóng $B$ (@ex:drc-genus). Trên $T^2$ lấy các dạng $dx$ và $dy$, và các tọa độ $x$ và $y$ trong một đĩa lớn hơn $B'$. Cho $\chi$ là một hàm trơn có giá trong $B'$ và bằng $1$ ở gần $B$. Các dạng $\beta = dx - d(\chi x)$ và $\gamma = dy - d(\chi y)$ đóng trên $T^2$ và bằng không ở gần $B$. Ta mở rộng chúng bằng $0$ từ $V$ ra $\Sigma$. Theo @prop:stk-exact-zero trên $T^2$
$$ \int_\Sigma\beta \wedge \gamma = \int_{T^2}\beta \wedge \gamma = \int_{T^2}dx \wedge dy = \pm 1 . $$
Điều này mâu thuẫn với phần 2, nên tác động là tầm thường. Ánh xạ mômen được dùng cho sự tồn tại của một điểm với $X = 0$. Cùng chứng minh này đúng cho mỗi giống $g \ge 1$. Với $T^2$ các phép tịnh tiến không có ánh xạ mômen, và chúng không tầm thường.
:::

::: solution exr:momt-space-motions
1. Móc của các trường cho $[(w, v), (w', v')] = (w \times w', w \times v' - w' \times v)$ trong $\mathfrak{g}$. Với $g = (R, b)$ ta có $\operatorname{Ad}_{g^{-1}}(w, v) = (R^{-1}w, R^{-1}(v + w \times b))$, theo @lem:momt-fields cho tác động lên $\mathbb{R}^3$. Vậy
$$ \langle g \cdot (L, p), (w, v)\rangle = L \cdot R^{-1}w + p \cdot R^{-1}(v + w \times b) = (RL + b \times Rp) \cdot w + Rp \cdot v , $$
vì $Rp \cdot (w \times b) = w \cdot (b \times Rp)$. Các hàm $\lvert p\rvert$ và $L \cdot p$ không đổi trên các quỹ đạo. Với $p = 0$ nhóm tác động bởi $L \mapsto RL$. Vậy các quỹ đạo là điểm $0$ và các mặt cầu $\lvert L\rvert = r$. Cho $\lvert p\rvert = \rho > 0$, $p = \rho u$ và $L = su + \ell$ với $\ell \perp u$. Các vectơ $b \times p$ là mọi vectơ vuông góc với $u$. Vậy một phép tịnh tiến làm cho $\ell = 0$, và một phép quay cho $u$ mỗi hướng. Vậy có một quỹ đạo với mỗi $\rho > 0$ và mỗi $s = L \cdot p/\rho \in \mathbb{R}$.

2. Ánh xạ $(u, \ell) \mapsto (su + \ell, \rho u)$ là một phép nhúng của $TS^2$, xem như tập các cặp với $\ell \perp u$, vào $\mathbb{R}^6$, và ảnh $N$ của nó là quỹ đạo. Quỹ đạo có số chiều $4$: tại $\ell = 0$ các vectơ tiếp xúc của nó là $(sw \times u + \rho v \times u, \rho w \times u)$. Vậy phép bao hàm của quỹ đạo là một phép dìm song ánh đến $N$ giữa các đa tạp có cùng số chiều, và nó là một vi phôi.

3. Đưa $(su + \ell, \rho u)$ đến đối vectơ $y = \ell \times u$ tại $u$. Dạng của $T^*S^2$ là $du \wedge dy$, tức là $\delta u \cdot \delta'y - \delta'u \cdot \delta y$. Ta so sánh hai dạng tại $\ell = 0$. Vectơ của $(w, v)$ với $w, v \perp u$ có $\delta u = w \times u$ và $\delta\ell = \rho v \times u$, nên $\delta y = -\rho v$. Các vectơ này sinh ra không gian tiếp xúc. Theo @eq:momt-kks
$$ \omega = su \cdot (w \times w') + \rho u \cdot (w \times v') - \rho u \cdot (w' \times v) . $$
Số hạng thứ nhất là $s\sigma(\delta u, \delta'u)$. Số hạng thứ hai là $\delta u \cdot \delta'y$, vì $(w \times u) \cdot (-\rho v') = \rho u \cdot (w \times v')$. Số hạng thứ ba là $-\delta'u \cdot \delta y$ theo cùng cách. Vậy các dạng trùng nhau tại $\ell = 0$. Nhóm giữ nguyên $\omega$. Một phép quay tác động lên $T^*S^2$ như phép nâng của một phép quay của $S^2$, và nó giữ nguyên cả hai số hạng. Phép tịnh tiến theo $b$ cộng $(b \times \rho u) \times u = -\rho(b - (b \cdot u)u)$ vào $y$. Đây là vi phân của hàm $-\rho b \cdot u$ trên $S^2$. Theo @sec:lagr-cotangent, việc cộng một $1$-dạng khớp giữ nguyên dạng của $T^*S^2$, và nó giữ nguyên $\pi$. Vậy nhóm giữ nguyên cả hai vế, và nó dời mỗi điểm đến một điểm với $\ell = 0$. Hai dạng bằng nhau ở mọi nơi.

4. Tích phân của $\omega$ trên lát cắt không là $4\pi s$. Một dạng khớp có tích phân $0$, nên $\omega$ không khớp với $s \ne 0$. Với $s = 0$ nó là dạng của $T^*S^2$, một dạng khớp. Mô hình $T^*S^2$ với $\omega_{T^*S^2} + s\,\pi^*\sigma$ không chứa $\rho$. Vậy tất cả các $\mathcal{O}_{\rho, s}$ có cùng $s$ đều vi phôi symplectic với nhau, tuy chúng là các quỹ đạo khác nhau.

Arathoon và Montaldi [@arathoonmontaldi2018] mô tả các quỹ đạo của các phép dời hình của $\mathbb{R}^n$ với $n$ tổng quát. Với $n = 3$, khi kể cả các phép phản xạ, họ tìm được các điểm, các mặt cầu, và một hoặc hai bản sao của $TS^2$.
:::

::: solution exr:momt-hull
Gói trong `examples/G16/moment` có các hàm `Cloud`, `Hull` và `Area`. Với một hạt giống cố định, bài kiểm thử in ra diện tích của các bao lồi:

| Phổ | $2000$ ma trận | $20000$ ma trận | đa giác |
|---|---|---|---|
| $(3, 1, 0)$ | $5.95$ | $6.31$ | $6.5$ |
| $(2, 2, 0)$ | $1.98$ | $2.00$ | $2$ |

Đa giác là một lục giác với ba trị riêng khác nhau, và là một tam giác nếu hai trị riêng bằng nhau. Bao lồi luôn nằm trong đa giác. Diện tích của nó tăng chậm đến diện tích của đa giác, vì ít ma trận có đường chéo ở gần một đỉnh. Ở gần các đỉnh của lục giác, đám mây thưa hơn so với ở gần các đỉnh của tam giác.
:::

::: solution exr:momt-lean-linear
Không cần quy tắc đạo hàm của tích. Trong $\omega(\xi z + t\xi v, z + tv)$ các số hạng chứa $t$ là $\omega(\xi z, v) + \omega(\xi v, z)$. Theo quy tắc cho $\xi$ và tính phản đối xứng, $\omega(\xi v, z) = -\omega(v, \xi z) = \omega(\xi z, v)$. Vậy một nửa của tổng là $\omega(\xi z, v)$. Số hạng chứa $t^2$ là $\frac12\omega(\xi v, v) = f(v)$.

```lean
example (V : Type*) [AddCommGroup V] [Module ℝ V]
    (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (X : V →ₗ[ℝ] V)
    (skew : ∀ u w, B u w = -B w u)
    (sp : ∀ u w, B (X u) w + B u (X w) = 0) (z v : V) :
    HasDerivAt (fun t : ℝ => B (X (z + t • v)) (z + t • v) / 2)
      (B (X z) v) 0 := by
  have e : (fun t : ℝ => B (X (z + t • v)) (z + t • v) / 2) =
      fun t => B (X z) z / 2 + t * B (X z) v + t ^ 2 * (B (X v) v / 2) := by
    funext t
    have h : B (X v) z = B (X z) v := by
      linarith [sp v z, skew v (X z)]
    simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul, h]
    ring
  rw [e]
  have h1 := ((hasDerivAt_id (0 : ℝ)).mul_const (B (X z) v)).const_add (B (X z) z / 2)
  have h2 := ((hasDerivAt_id (0 : ℝ)).pow 2).mul_const (B (X v) v / 2)
  exact (h1.add h2).congr_deriv (by simp)
```
:::
