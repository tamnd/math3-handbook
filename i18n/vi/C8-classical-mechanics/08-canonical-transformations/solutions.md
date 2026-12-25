---
title: "Lời giải"
source: content/C8-classical-mechanics/08-canonical-transformations/solutions.md
source_hash: "f2156e39"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cano-opening
1. $d(aq + bp) \wedge d(cq + dp) = (ad - bc)\,dq \wedge dp$. Vậy ánh xạ là chính tắc khi và chỉ khi $ad - bc = 1$.
2. Lấy $\bar{q} = q/p$. Khi đó $d\bar{q} \wedge d\bar{p} = \bigl( \frac1pdq - \frac{q}{p^2}dp \bigr) \wedge p\,dp = dq \wedge dp$. Ánh xạ là đơn ánh trên $p > 0$, vì $p = \sqrt{2\bar{p}}$ và $q = p\bar{q}$. Ở đây $H = \bar{p}$, nên $\bar{q}' = 1$ và $\bar{p}' = 0$.
3. Đó là bội $\frac1cH \circ \Phi$. Cho $X$ là trường của nó. Khi đó $\bar\omega(d\Phi X, d\Phi w) = c\,\omega(X, w) = d(H \circ \Phi)(w) = \bar\omega(X_H, d\Phi w)$. Vì $d\Phi_z$ là một đẳng cấu, $d\Phi X = X_H$. Với $z \mapsto 2z$ và $H = \frac12(q^2 + p^2)$ ta có $c = 4$ và $\frac14H \circ \Phi = H$, như trong @pit:cano-one-hamiltonian.
:::

::: answer chk:cano-poisson
1. $\{q, H\} = p/m$ và $\{p, H\} = -U'(q)$. Đây là các vế phải của các phương trình Hamilton: $q' = \{q, H\}$ và $p' = \{p, H\}$.
2. $\partial_q(qp)\,\partial_p(q^ap^b) - \partial_p(qp)\,\partial_q(q^ap^b) = p \cdot bq^ap^{b - 1} - q \cdot aq^{a - 1}p^b = (b - a)q^ap^b$.
3. $\{f, g\} = 0$, vì không có đạo hàm nào theo $p$ xuất hiện. Theo quy tắc 2, $\{f, p_ig\} = \{f, p_i\}g + p_i\{f, g\} = \frac{\partial f}{\partial q^i}g$.
:::

::: answer chk:cano-integrals
1. $\{p_1 + p_2, H\} = -\frac{\partial H}{\partial q^1} - \frac{\partial H}{\partial q^2} = -U' + U' = 0$.
2. Các phương trình là $(q^i)' = p_i$ và $p_i' = -q^i$. Vậy $f' = -q^1p_2 - p_1q^2 + p_1q^2 + q^1p_2 = 0$ và $g' = p_1p_2 - q^1q^2 - p_2p_1 + q^2q^1 = 0$. Từ @eq:cano-bracket-coordinates,
$$ \{f, g\} = q^2 \cdot (-q^2) - p_2 \cdot p_2 + q^1 \cdot q^1 - p_1 \cdot (-p_1) = \bigl( p_1^2 + (q^1)^2 \bigr) - \bigl( p_2^2 + (q^2)^2 \bigr) . $$
Đây là hai lần hiệu các năng lượng của hai dao động tử, và nó là một tích phân đầu.
3. Với $\mathbf{M} \ne \mathbf{0}$, $\lvert\mathbf{A}\rvert^2 = k^2e^2 = k^2 + 2H\lvert\mathbf{M}\rvert^2/m$. Điều này cũng đúng với $\mathbf{M} = \mathbf{0}$, khi đó $\mathbf{A} = -k\mathbf{q}/\lvert\mathbf{q}\rvert$. Nhân với $m/(-2H)$: $\lvert\mathbf{D}\rvert^2 = mk^2/(-2H) - \lvert\mathbf{M}\rvert^2$.
:::

::: answer chk:cano-tests
1. $\{q + p^2, p\} = 1$, nên ánh xạ thứ nhất là chính tắc. Nó là một phép trôi. $\{qp, p\} = p$ không bằng $1$ trên toàn bộ $p > 0$, nên ánh xạ thứ hai không chính tắc.
2. $h'(q) = 3q^2$, nên $\hat{h}(q, p) = (q^3, p/(3q^2))$. Trên $\mathbb{R}$, ánh xạ $h$ là một song ánh, nhưng $h'(0) = 0$. Nghịch đảo của nó không khả vi tại $0$, nên $h$ không phải là một vi phôi.
3. Phần tử sinh của các phép tịnh tiến là trường hằng $\mathbf{a}$, nên $M_\xi = \mathbf{a} \cdot \mathbf{p}$. Phần tử sinh của các phép co giãn là $\mathbf{q}$, nên $M_\xi = \mathbf{q} \cdot \mathbf{p}$.
:::

::: answer chk:cano-darboux
1. Với $X = r$, lấy $Y = r\theta$: $dr \wedge d(r\theta) = r\,dr \wedge d\theta$. Với $Y = \theta$, lấy $X = \frac12r^2$. Cả hai ánh xạ đều đơn ánh trên tập đã cho.
2. $X = x$ và $Y = y + \frac13y^3$.
3. Dạng này không đóng: $d\sigma = 2q^2\,dq^2 \wedge dq^1 \wedge dp_1$, và nó không bằng $0$ ở nơi $q^2 \ne 0$. Một dạng có các tọa độ chính tắc thì đóng.
:::

::: answer chk:cano-integrators
1. $p_+ = p - hq$ và $q_+ = q + hp - h^2q$. Theo thứ tự $(q, p)$, ma trận là $\begin{pmatrix} 1 - h^2 & h \\ -h & 1 \end{pmatrix}$, và định thức của nó là $1 - h^2 + h^2 = 1$.
2. Viết hàm này thành $p^2 + q(q - hp)$. Ta có $q_+ - hp_+ = q$. Vậy giá trị mới là $p_+^2 + q_+q = p^2 - 2hpq + h^2q^2 + q^2 + hpq - h^2q^2 = p^2 - hpq + q^2$.
3. Dạng toàn phương $p^2 - hqp + q^2$ xác định dương khi và chỉ khi $h < 2$. Khi đó các điểm ở lại trên một elip tại mọi thời điểm. Với $h = 2$, vết của ma trận là $-2$, ma trận không phải là $-I$, và các điểm có thể đi ra vô cực với tốc độ tăng tuyến tính. Với $h > 2$, vết $2 - h^2$ nhỏ hơn $-2$. Có một trị riêng nhỏ hơn $-1$, và phần lớn các điểm đi ra vô cực nhanh theo hàm mũ.
:::

::: answer chk:cano-link-c1
1. Thương là $1.44 \cdot 10^{-2}/(4.58 \cdot 10^{-4}) \approx 31$, gần $2^5$. Vậy sai số năng lượng ở đây có cỡ $th^5$. Điều này tốt hơn cận tổng quát $th^4$ cho một phương pháp có bậc $4$.
2. Trên đường mức, $\tilde{H}$ không đổi, và $p = 0$ ở lúc đầu. Vậy $H(z_k) - H(z_0) = \frac{h}{2}p\sin q + O(h^2)$ trong các thời gian bị chặn. Đến bậc nhất, nó bằng $0$ ở nơi $p = 0$, tức là tại hai điểm quay lại, và ở nơi $q = 0$, tức là tại điểm thấp nhất.
:::

## Lời giải

::: solution exr:cano-quarter-turn
Với $Q^i = p_i$ và $P_i = -q^i$ ta được $\sum dQ^i \wedge dP_i = -\sum dp_i \wedge dq^i = \sum dq^i \wedge dp_i$. Áp dụng hai lần cho $(q, p) \mapsto (-q, -p)$. Ma trận của ánh xạ là $J$, và $J^2 = -I$.
:::

::: solution exr:cano-squares
$\frac{\partial q^2}{\partial q}\frac{\partial p^2}{\partial p} - \frac{\partial q^2}{\partial p}\frac{\partial p^2}{\partial q} = 2q \cdot 2p - 0 = 4qp$. Các quy tắc cho cùng kết quả: $\{q^2, p^2\} = 2q\{q, p^2\} = 2q \cdot 2p\{q, p\} = 4qp$.
:::

::: solution exr:cano-scaling
$\sum d(aq^i) \wedge d(bp_i) = ab\,\omega$. Vậy ánh xạ là chính tắc khi và chỉ khi $ab = 1$. Với $a = c$ và $b = 1/c$ điều này đúng.
:::

::: solution exr:cano-bracket-rules
1. Theo @eq:cano-bracket, móc là $\omega(X_f, X_g)$. Trường $X_f$ phụ thuộc tuyến tính vào $f$, vì $df$ cũng vậy và $\omega$ không suy biến. Vậy móc là song tuyến tính. Nó phản đối xứng, vì $\omega$ phản đối xứng.
2. $\{fg, h\} = d(fg)(X_h) = f\,dg(X_h) + g\,df(X_h) = f\{g, h\} + \{f, h\}g$. Với một hằng số $c$, $dc = 0$, nên $\{c, f\} = 0$ và $\{f, c\} = -\{c, f\} = 0$.
3. Quy tắc dây chuyền cho $d\bigl( F(f_1, \dots, f_k) \bigr) = \sum_j\frac{\partial F}{\partial x_j}(f_1, \dots, f_k)\,df_j$. Áp dụng cả hai vế cho $X_h$.
:::

::: solution exr:cano-angular
Theo @prop:triple-product, $\mathbf{a} \cdot \mathbf{M} = \mathbf{a} \cdot (\mathbf{q} \times \mathbf{p}) = \mathbf{p} \cdot (\mathbf{a} \times \mathbf{q}) = \mathbf{q} \cdot (\mathbf{p} \times \mathbf{a})$. Vậy gradient của $\mathbf{a} \cdot \mathbf{M}$ theo $\mathbf{q}$ là $\mathbf{p} \times \mathbf{a}$, và theo $\mathbf{p}$ nó là $\mathbf{a} \times \mathbf{q}$. Do đó
$$ \{\mathbf{a} \cdot \mathbf{M}, \mathbf{b} \cdot \mathbf{q}\} = -(\mathbf{a} \times \mathbf{q}) \cdot \mathbf{b} = (\mathbf{a} \times \mathbf{b}) \cdot \mathbf{q} , \qquad \{\mathbf{a} \cdot \mathbf{M}, \mathbf{b} \cdot \mathbf{p}\} = (\mathbf{p} \times \mathbf{a}) \cdot \mathbf{b} = (\mathbf{a} \times \mathbf{b}) \cdot \mathbf{p} . $$
Với $\mathbf{a} = \mathbf{e}_i$ và $\mathbf{b} = \mathbf{e}_j$ ta có $\mathbf{e}_i \times \mathbf{e}_j = \sum_k\varepsilon_{ijk}\mathbf{e}_k$, và đây là hai công thức đầu của @eq:cano-angular.

Cho $\delta f = \{\mathbf{a} \cdot \mathbf{M}, f\}$, với vectơ thì theo từng thành phần. Các công thức nói rằng $\delta\mathbf{q} = \mathbf{q} \times \mathbf{a}$ và $\delta\mathbf{p} = \mathbf{p} \times \mathbf{a}$. Theo quy tắc tích, $\delta$ tác động lên các tích như một đạo hàm. Vậy
$$ \delta\mathbf{M} = (\mathbf{q} \times \mathbf{a}) \times \mathbf{p} + \mathbf{q} \times (\mathbf{p} \times \mathbf{a}) = \mathbf{p} \times (\mathbf{a} \times \mathbf{q}) + \mathbf{q} \times (\mathbf{p} \times \mathbf{a}) = -\mathbf{a} \times (\mathbf{q} \times \mathbf{p}) = \mathbf{M} \times \mathbf{a} , $$
theo đồng nhất thức Jacobi của tích có hướng. Khi đó $\{\mathbf{a} \cdot \mathbf{M}, \mathbf{b} \cdot \mathbf{M}\} = \mathbf{b} \cdot (\mathbf{M} \times \mathbf{a}) = (\mathbf{a} \times \mathbf{b}) \cdot \mathbf{M}$, và điều này cho công thức thứ ba.

Tiếp theo, $\delta\lvert\mathbf{q}\rvert^2 = 2\mathbf{q} \cdot (\mathbf{q} \times \mathbf{a}) = 0$, và cũng như vậy với $\lvert\mathbf{p}\rvert^2$. Ta cũng có $\delta(\mathbf{q} \cdot \mathbf{p}) = (\mathbf{q} \times \mathbf{a}) \cdot \mathbf{p} + \mathbf{q} \cdot (\mathbf{p} \times \mathbf{a}) = \mathbf{a} \cdot (\mathbf{p} \times \mathbf{q}) + \mathbf{a} \cdot (\mathbf{q} \times \mathbf{p}) = 0$. Theo @eq:cano-bracket-chain, $\delta f = 0$ với một hàm $f$ của ba đại lượng này. Cuối cùng $\delta\lvert\mathbf{M}\rvert^2 = 2\mathbf{M} \cdot (\mathbf{M} \times \mathbf{a}) = 0$.
:::

::: solution exr:cano-linear
Cho $\Phi(z) = Pz$. Đạo hàm của nó là $P$ tại mọi điểm, nên $(\Phi^*\omega)(u, w) = \omega(Pu, Pw) = u^{\mathsf T}P^{\mathsf T}JPw$. Biểu thức này là $u^{\mathsf T}Jw$ với mọi $u, w$ khi và chỉ khi $P^{\mathsf T}JP = J$. Vậy 1 và 2 tương đương.

Cho 2 đúng. Khi đó $(J^{-1}P^{\mathsf T}J)P = I$. Vậy ma trận vuông $P$ khả nghịch, với $P^{-1} = J^{-1}P^{\mathsf T}J = -JP^{\mathsf T}J$. Từ $PP^{-1} = I$ ta được $PJ^{-1}P^{\mathsf T}J = I$, nên $PJ^{-1}P^{\mathsf T} = J^{-1}$. Vì $J^{-1} = -J$, đây là 3. Điều kiện 3 cho $P$ là điều kiện 2 cho $P^{\mathsf T}$. Theo bước trên, áp dụng cho $P^{\mathsf T}$, nó kéo theo điều kiện 3 cho $P^{\mathsf T}$, và đó là $P^{\mathsf T}JP = J$.

Nếu $\Phi$ là chính tắc, thì $\Phi^*(\omega^n) = \omega^n$. Dạng $\omega^n$ là một hằng số khác không nhân với dạng thể tích của các tọa độ. Vậy @prop:dfm-top-pullback cho $\det P = 1$. Với $n = 1$ ta có $\Phi^*(dq \wedge dp) = \det P\,dq \wedge dp$, nên $\det P = 1$ là đủ.
:::

::: solution exr:cano-euler-canonical
Với ký hiệu của @ex:cano-shears, bước này là $L_h \circ K_h$. Cú đẩy $K_h$ chuyển $W \times \mathbb{R}^n$ lên chính nó, với nghịch đảo trơn $K_{-h}$. Phép trôi $L_h$ là một vi phôi của $\mathbb{R}^{2n}$, với nghịch đảo $L_{-h}$. Cả hai đều chính tắc theo @ex:cano-shears. Vậy hợp của chúng là một vi phôi chính tắc lên $L_h(W \times \mathbb{R}^n)$, và tập này là mở.
:::

::: solution exr:cano-verlet-composition
$S_h = K_{h/2} \circ L_h \circ K_{h/2}$: trước hết $p_{1/2}$ từ $p$, rồi $q_+$, rồi $p_+$ với gradient tại $q_+$. Bước này xác định khi và chỉ khi $L_h(K_{h/2}(q, p))$ nằm trong $W \times \mathbb{R}^n$, và tập này là mở. Ba ánh xạ này là các vi phôi chính tắc lên các tập mở, nên $S_h$ cũng vậy. Nghịch đảo của nó là $K_{h/2}^{-1} \circ L_h^{-1} \circ K_{h/2}^{-1} = K_{-h/2} \circ L_{-h} \circ K_{-h/2} = S_{-h}$. Nó xác định trên ảnh của $S_h$: từ $(q_+, p_+)$, cú đẩy dẫn trở lại $p_{1/2}$, và phép trôi dẫn trở lại $q \in W$.
:::

::: solution exr:cano-log-map
Ta có $Q_q = -1/q$, $Q_p = \cot p$, $P_q = \cot p$ và $P_p = -q/\sin^2p$. Vậy
$$ \{Q, P\} = Q_qP_p - Q_pP_q = \frac1{\sin^2p} - \cot^2p = 1 , $$
và ánh xạ là chính tắc theo @thm:cano-characterization. Vì $e^Q = \sin p/q$, ta được $Pe^Q = \cos p$. Trên $(0, \pi)$ côsin là đơn ánh, nên $(Q, P)$ xác định $p$, và khi đó $q = e^{-Q}\sin p$.
:::

::: solution exr:cano-polar-lift
Một nâng thỏa mãn $p_x\,dx + p_y\,dy = p_r\,dr + p_\theta\,d\theta$ theo @prop:cano-cotangent-lift. Với $x = r\cos\theta$ và $y = r\sin\theta$, vế trái là $(p_x\cos\theta + p_y\sin\theta)\,dr + (-p_xr\sin\theta + p_yr\cos\theta)\,d\theta$. Vậy $p_r = (xp_x + yp_y)/r$ và $p_\theta = xp_y - yp_x$. Vectơ $(p_x, p_y)$ có thành phần $p_r$ dọc theo vectơ đơn vị $(\cos\theta, \sin\theta)$ và thành phần $p_\theta/r$ dọc theo $(-\sin\theta, \cos\theta)$. Vậy $\frac12(p_x^2 + p_y^2) = \frac12\bigl( p_r^2 + p_\theta^2/r^2 \bigr)$.
:::

::: solution exr:cano-jacobi
1. Vì $X_fh = \{h, f\}$, ta có $[X_f, X_g]h = X_f(X_gh) - X_g(X_fh) = \{\{h, g\}, f\} - \{\{h, f\}, g\}$. Theo @eq:cano-bracket-fields, biểu thức này là $-X_{\{f, g\}}h = -\{h, \{f, g\}\}$. Theo tính phản đối xứng, $\{\{h, g\}, f\} = \{f, \{g, h\}\}$ và $-\{\{h, f\}, g\} = \{g, \{h, f\}\}$. Vậy
$$ \{f, \{g, h\}\} + \{g, \{h, f\}\} + \{h, \{f, g\}\} = 0 . $$

2. Móc $\{g, h\}$ là một tổng của các tích của một đạo hàm cấp một của $g$ và một đạo hàm cấp một của $h$. Móc với $f$ lấy thêm một đạo hàm của nó. Vậy sau quy tắc tích, mỗi số hạng là một hằng số nhân với một đạo hàm cấp hai của một trong các hàm nhân với các đạo hàm cấp một của hai hàm kia. Cho $S_f$, $S_g$, $S_h$ là các tổng của các số hạng có một đạo hàm cấp hai của $f$, của $g$ và của $h$. Vế trái của @eq:cano-jacobi là $S_f + S_g + S_h$.

Các số hạng của $S_f$ đến từ $\{g, \{h, f\}\} + \{h, \{f, g\}\}$. Vì $\{h, f\} = -X_hf$ và $\{g, F\} = -X_gF$, móc thứ nhất là $X_g(X_hf)$. Theo cách đó $\{h, \{f, g\}\} = -X_h(X_gf)$. Tổng là $[X_g, X_h]f$. Theo @prop:vff-bracket-coordinates, tổng này chỉ chứa các đạo hàm cấp một của $f$, vì các đạo hàm cấp hai triệt tiêu nhau. Vậy $S_f = 0$. Vế trái của @eq:cano-jacobi không thay đổi nếu $f, g, h$ được hoán vị vòng. Vậy $S_g = S_h = 0$ cũng đúng.
:::

::: solution exr:cano-characterization
Cho $\Phi$ là chính tắc. Theo @prop:cano-fields và @eq:cano-bracket-derivative,
$$ \{f \circ \Phi, g \circ \Phi\} = df\bigl( d\Phi\,X_{g \circ \Phi} \bigr) = df(X_g) \circ \Phi = \{f, g\} \circ \Phi . $$
Bây giờ cho $\Phi$ giữ nguyên mọi móc. Khi đó $df\bigl( d\Phi_z X_{g \circ \Phi}(z) \bigr) = df\bigl( X_g(\Phi(z)) \bigr)$ với mọi $f$ và $g$ và mọi $z$. Mỗi đối vectơ tại $\Phi(z)$ là giá trị của một $df$ nào đó, nên hai vectơ bằng nhau. Đây là @eq:cano-fields với mọi $g$, và @prop:cano-fields nói rằng $\Phi$ là chính tắc.

Trong các tọa độ chính tắc, $\omega$ và $\bar\omega$ đều có ma trận $J$. Vậy $(\Phi^*\bar\omega)_z(u, w) = \bar\omega(Du, Dw) = u^{\mathsf T}D^{\mathsf T}JDw$, và $\Phi^*\bar\omega = \omega$ tại $z$ khi và chỉ khi $D^{\mathsf T}JD = J$ tại $z$. Các tọa độ của một phủ đến được mỗi $z$, nên phép thử 1 tại mọi điểm tương đương với @eq:cano-canonical. Các phép thử 1 và 2 tại điểm $z$ tương đương theo @prop:cano-linear cho ma trận $D(z)$. Các hàng của $D$ là các gradient chuyển vị của các thành phần $\Phi^1, \dots, \Phi^{2n}$, tức là $Q^1, \dots, Q^n, P_1, \dots, P_n$. Vậy phần tử của $DJD^{\mathsf T}$ ở hàng $a$ và cột $b$ là $(\nabla\Phi^a)^{\mathsf T}J\,\nabla\Phi^b = \{\Phi^a, \Phi^b\}$. Tất cả các phần tử bằng các phần tử của $J$ khi và chỉ khi phép thử 3 đúng. Các phần tử $\{P_j, Q^i\} = -\delta^i_j$ suy ra từ tính phản đối xứng.
:::

::: solution exr:cano-darboux-planar
Với $(x, y) \in R$, đoạn từ $(x, y_0)$ đến $(x, y)$ nằm trong $R$, nên $Y$ xác định. Phép thế $s = y_0 + \tau(y - y_0)$ cho
$$ Y(x, y) = (y - y_0)\int_0^1f\bigl( x, y_0 + \tau(y - y_0) \bigr)\,d\tau . $$
Hàm dưới dấu tích phân là trơn theo $(\tau, x, y)$. Theo @lem:li-differentiate-under, tích phân có các đạo hàm riêng liên tục, và chúng là các tích phân cùng loại. Bằng quy nạp, $Y$ là trơn. Định lý cơ bản của giải tích cho $\partial Y/\partial y = f$. Vậy
$$ dX \wedge dY = dx \wedge \Bigl( \frac{\partial Y}{\partial x}\,dx + f\,dy \Bigr) = f\,dx \wedge dy = \sigma . $$
Ánh xạ $(X, Y)$ là đơn ánh: $X$ cho $x$, và với một $x$ cố định, hàm $f(x, \cdot)$ liên tục không có không điểm trên một khoảng, nên nó có một dấu, và $Y(x, \cdot)$ đơn điệu nghiêm ngặt. Định thức của đạo hàm của nó là $f \ne 0$. Theo @thm:inverse-function, ánh xạ là một vi phôi địa phương. Một vi phôi địa phương đơn ánh là một vi phôi lên một tập mở.

Với $f = y$ và $y_0 = 0$ ta được $Y = \frac12y^2$. Khi đó $dX \wedge dY = \sigma$, nhưng các điểm $(x, y)$ và $(x, -y)$ có cùng ảnh.
:::

::: solution exr:cano-kepler-algebra
Quy tắc $\mathbf{a} \times (\mathbf{b} \times \mathbf{c}) = (\mathbf{a} \cdot \mathbf{c})\mathbf{b} - (\mathbf{a} \cdot \mathbf{b})\mathbf{c}$ cho $\mathbf{p} \times \mathbf{M} = \lvert\mathbf{p}\rvert^2\mathbf{q} - (\mathbf{q} \cdot \mathbf{p})\mathbf{p} = \mathbf{W}$. Vậy $m\mathbf{A} = \mathbf{W} - mk\,\mathbf{u}$. Đặt $s = \lvert\mathbf{p}\rvert^2$, $\sigma = \mathbf{q} \cdot \mathbf{p}$, $r = \lvert\mathbf{q}\rvert$, và $N_{ij} = q^ip_j - q^jp_i = \sum_k\varepsilon_{ijk}M_k$.

Trước hết là các móc với $\mathbf{M}$. Trong lời giải của @exr:cano-angular, $\delta = \{\mathbf{a} \cdot \mathbf{M}, \cdot\}$ thỏa mãn $\delta\mathbf{q} = \mathbf{q} \times \mathbf{a}$ và $\delta\mathbf{p} = \mathbf{p} \times \mathbf{a}$, và nó bằng $0$ trên $s$, $\sigma$ và $r$. Vectơ $\mathbf{A}$ là một tổ hợp của $\mathbf{q}$ và $\mathbf{p}$ với các hệ số là các hàm của $s$, $\sigma$ và $r$. Vậy $\delta\mathbf{A} = \mathbf{A} \times \mathbf{a}$, và $\{\mathbf{a} \cdot \mathbf{M}, \mathbf{b} \cdot \mathbf{A}\} = (\mathbf{a} \times \mathbf{b}) \cdot \mathbf{A}$.

Tiếp theo là các móc của $\mathbf{W}$. Từ @eq:cano-bracket-coordinates
$$ \{q^i, s\} = 2p_i , \quad \{q^i, \sigma\} = q^i , \quad \{p_i, \sigma\} = -p_i , \quad \{s, \sigma\} = -2s , \quad \{s, p_i\} = 0 . $$
Với quy tắc tích ta được
$$ \{sq^i, sq^j\} = 2s(p_iq^j - q^ip_j) = -2sN_{ij} , \qquad \{\sigma p_i, \sigma p_j\} = -\sigma p_ip_j + \sigma p_ip_j = 0 , $$
$$ \{sq^i, \sigma p_j\} = sq^ip_j + s\sigma\delta_{ij} - 2sq^ip_j = s\sigma\delta_{ij} - sq^ip_j . $$
Vậy $\{W_i, W_j\} = -2sN_{ij} - \{sq^i, \sigma p_j\} + \{sq^j, \sigma p_i\} = -2sN_{ij} + s(q^ip_j - q^jp_i) = -sN_{ij}$.

Bây giờ là các móc hỗn hợp. Hàm $u_j$ chỉ phụ thuộc $\mathbf{q}$, và $\partial u_j/\partial q^l = (\delta_{jl} - u_ju_l)/r$. Ta cũng có $\partial W_i/\partial p_l = 2p_lq^i - q^lp_i - \sigma\delta_{il}$. Vì $\sum_lq^l(\delta_{jl} - u_ju_l) = 0$,
$$ \{W_i, u_j\} = -\sum_l\frac{\partial W_i}{\partial p_l}\frac{\partial u_j}{\partial q^l} = -\frac1r\bigl( 2q^ip_j - \sigma u_iu_j - \sigma\delta_{ij} \bigr) , $$
trong đó ta đã dùng $2q^iu_j(\mathbf{u} \cdot \mathbf{p}) = 2\sigma u_iu_j$. Hai số hạng cuối đối xứng theo $i$ và $j$. Vậy $\{W_i, u_j\} + \{u_i, W_j\} = \{W_i, u_j\} - \{W_j, u_i\} = -\frac2rN_{ij}$. Vì $\{u_i, u_j\} = 0$,
$$ m^2\{A_i, A_j\} = -sN_{ij} + mk\,\frac2rN_{ij} = -2m\Bigl( \frac{s}{2m} - \frac kr \Bigr)N_{ij} = -2mH\,N_{ij} . $$
Đây là công thức thứ hai của @eq:cano-lenz-brackets.

Với vectơ được co giãn: các hàm $M_i$ và $A_i$ không đổi dọc theo mọi chuyển động, nên $\{M_i, H\} = \{A_i, H\} = 0$ theo @prop:cano-first-integral. Viết $\mathbf{D} = c\mathbf{A}$ với $c = \sqrt{m/(-2H)}$, một hàm trơn của $H$ trên $N_-$. Theo @eq:cano-bracket-chain, mọi móc của $c$ với $M_i$, $A_i$ và $c$ đều bằng $0$. Vậy $\{M_i, D_j\} = c\{M_i, A_j\}$ và $\{D_i, D_j\} = c^2\{A_i, A_j\} = \frac{m}{-2H} \cdot \frac{-2H}{m}N_{ij} = N_{ij}$. Ta cũng có $\{D_i, H\} = 0$.

Để chứng tỏ tính độc lập, cho $\mathbf{a} \cdot \mathbf{M} + \mathbf{b} \cdot \mathbf{D} = 0$ trên $N_-$. Các trạng thái trên các quỹ đạo tròn có $\mathbf{A} = \mathbf{0}$, vì $\lvert\mathbf{A}\rvert = ke$ (@cor:nwtn-orbit-from-a). Ở đó $\mathbf{M}$ nhận mọi hướng, nên $\mathbf{a} = \mathbf{0}$. Các trạng thái với $\mathbf{p} = \mathbf{0}$ có $H = -k/r < 0$ và $\mathbf{A} = -k\mathbf{u}$. Vậy $\mathbf{D}$ nhận mọi hướng, và $\mathbf{b} = \mathbf{0}$.

Còn phải tìm đẳng cấu. Theo @eq:cano-so4, bao tuyến tính này đóng với móc, và
$$ \{\mathbf{a} \cdot \mathbf{M} + \mathbf{b} \cdot \mathbf{D}, \; \mathbf{a}' \cdot \mathbf{M} + \mathbf{b}' \cdot \mathbf{D}\} = (\mathbf{a} \times \mathbf{a}' + \mathbf{b} \times \mathbf{b}') \cdot \mathbf{M} + (\mathbf{a} \times \mathbf{b}' + \mathbf{b} \times \mathbf{a}') \cdot \mathbf{D} . $$
Các ma trận $R(\mathbf{a}, \mathbf{b})$ là đúng các ma trận $4 \times 4$ phản đối xứng. Trong $RR' - R'R$, khối trên bên trái là $[\hat{\mathbf{a}}, \hat{\mathbf{a}}'] - (\mathbf{b}\mathbf{b}'^{\mathsf T} - \mathbf{b}'\mathbf{b}^{\mathsf T})$. Vì $(\mathbf{b}\mathbf{b}'^{\mathsf T} - \mathbf{b}'\mathbf{b}^{\mathsf T})\mathbf{x} = \mathbf{b}(\mathbf{b}' \cdot \mathbf{x}) - \mathbf{b}'(\mathbf{b} \cdot \mathbf{x}) = -(\mathbf{b} \times \mathbf{b}') \times \mathbf{x}$, và theo @prop:lgp-so3-cross, khối này ứng với vectơ $\mathbf{a} \times \mathbf{a}' + \mathbf{b} \times \mathbf{b}'$. Khối trên bên phải là $\mathbf{a} \times \mathbf{b}' - \mathbf{a}' \times \mathbf{b} = \mathbf{a} \times \mathbf{b}' + \mathbf{b} \times \mathbf{a}'$. Vậy $\mathbf{a} \cdot \mathbf{M} + \mathbf{b} \cdot \mathbf{D} \mapsto R(\mathbf{a}, \mathbf{b})$ mang móc tới hoán tử. Nhờ tính độc lập, nó được xác định tốt và là song ánh. Vậy nó là một đẳng cấu lên $\mathfrak{so}(4)$. Nói riêng, bao tuyến tính này thỏa mãn đồng nhất thức Jacobi, đúng như phải thế theo @thm:cano-jacobi-identity.
:::

::: solution exr:cano-moser
1. $\int_M(\mu_1 - \mu_0) = 0$. Theo @thm:drc-top-cohomology, lớp của $\mu_1 - \mu_0$ trong $H^n(M)$ là $0$, nên $\mu_1 - \mu_0 = d\alpha$ với một $(n - 1)$-dạng trơn $\alpha$. Với $0 \le t \le 1$, dạng $\mu_t = (1 - t)\mu_0 + t\mu_1$ là dương. Vì $M$ compact, nó dương với mọi $t$ trong một khoảng mở $I$ chứa $[0, 1]$. Tại một điểm $p$, ánh xạ tuyến tính $Z \mapsto i_Z\mu_t$ từ $T_pM$ tới các $(n - 1)$-dạng thay phiên là đơn ánh, vì $\mu_t \ne 0$. Cả hai không gian có số chiều $n$, nên nó là song ánh. Trong các bản đồ, $Z_t$ là nghiệm của một hệ tuyến tính với một ma trận khả nghịch phụ thuộc trơn vào $(t, p)$. Vậy $Z_t$ tồn tại, duy nhất, và trơn theo $(t, p)$.

2. Trên $I \times M$ cho $\hat{Z} = \partial_t + Z_t$. Các đường cong tích phân của nó là $(t, \psi_t(p))$, sai khác một phép dời thời gian. Khi $t$ ở trong $[0, 1]$, chúng ở lại trong tập compact $[0, 1] \times M$. Vậy chúng tồn tại trong tất cả các thời điểm này, cả tiến lẫn lùi. Theo @thm:vff-fundamental-flows, $\psi_t$ là một vi phôi của $M$ với $0 \le t \le 1$.

Cho $\hat\mu$ là $n$-dạng trên $I \times M$ có các hệ số của $\mu_t$ tại $(t, p)$ và không có $dt$. Cho $j_t(p) = (t, p)$, và cho $\Theta$ là dòng của $\hat{Z}$. Khi đó $\Theta_t \circ j_0 = j_t \circ \psi_t$ và $j_t^*\hat\mu = \mu_t$. Vậy $\psi_t^*\mu_t = j_0^*\Theta_t^*\hat\mu$, và theo @lem:tlie-flow-derivative
$$ \frac{d}{dt}\psi_t^*\mu_t = j_0^*\Theta_t^*\mathcal{L}_{\hat{Z}}\hat\mu = \psi_t^*\bigl( j_t^*\mathcal{L}_{\hat{Z}}\hat\mu \bigr) . $$
Ở đây $i_{\hat{Z}}\hat\mu$ là $i_{Z_t}\mu_t$ không có $dt$, và $d\hat\mu = dt \wedge \partial_t\mu_t + d\mu_t$ với $d\mu_t$ lấy trên $M$. Công thức Cartan (@thm:dfm-cartan) và $j_t^*dt = 0$ cho
$$ j_t^*\mathcal{L}_{\hat{Z}}\hat\mu = d(i_{Z_t}\mu_t) + \partial_t\mu_t + i_{Z_t}d\mu_t = -d\alpha + (\mu_1 - \mu_0) + 0 = 0 . $$
Vậy $\psi_t^*\mu_t$ không phụ thuộc $t$. Tại $t = 0$ nó là $\mu_0$, và tại $t = 1$ nó là $\psi_1^*\mu_1$.

3. Lấy một bản đồ mà trong đó điểm này là $0$. Theo @thm:form-symplectic-basis, ta có thể đổi nó một cách tuyến tính sao cho $\omega = \omega_0 = \sum dq^i \wedge dp_i$ tại điểm $0$. Cho $\omega_t = \omega_0 + t(\omega - \omega_0)$. Tại $0$ nó là $\omega_0$ với mọi $t$, nên định thức của nó khác $0$ ở đó. Định thức liên tục theo $(t, z)$ và $[0, 1]$ compact. Vậy có một hình cầu $B$ quanh $0$ và một khoảng mở $I$ chứa $[0, 1]$ sao cho $\omega_t$ không suy biến trên $B$ với $t \in I$.

Dạng $\omega - \omega_0$ là đóng. Theo @thm:drc-poincare-lemma, nó là $d\alpha$ trên $B$. Trừ khỏi $\alpha$ dạng có các hệ số hằng là các hệ số của $\alpha$ tại $0$. Dạng này đóng, nên $d\alpha$ không thay đổi, và bây giờ $\alpha = 0$ tại $0$. Cho $i_{Z_t}\omega_t = -\alpha$. Phương trình này có một nghiệm trơn duy nhất, vì $\omega_t$ không suy biến, và $Z_t(0) = 0$.

Đường cong $\psi_t(0) = 0$ tồn tại với $0 \le t \le 1$. Miền xác định của dòng của $\hat{Z}$ là mở và chứa $[0, 1] \times \{(0, 0)\}$. Vậy $\psi_1$ xác định trên một lân cận $V$ của $0$, và nó là một vi phôi lên một lân cận mở của $0$. Tính toán của phần 2 đúng với $\omega_t$ thay cho $\mu_t$, vì $d\omega_t = 0$. Nó cho $\psi_1^*\omega = \omega_0$ trên $V$. Vậy $\psi_1^{-1}$, hợp với bản đồ, cho các tọa độ chính tắc cho $\omega$ gần điểm này.
:::

::: solution exr:cano-modified-hamiltonian
1. Theo @eq:cano-bracket-derivative, $\mathsf{A}$ là đạo hàm dọc theo $X_T$. Dòng của $X_T$ trong thời gian $s$ là phép trôi $L_s$, nên $\frac{d}{ds}(G \circ L_s) = (\mathsf{A}G) \circ L_s$. Do đó chuỗi Taylor của $G \circ L_s$ là $\sum\frac{s^j}{j!}\mathsf{A}^jG = e^{s\mathsf{A}}G$. Theo cách đó $G \circ K_s$ có chuỗi $e^{s\mathsf{B}}G$. Bây giờ $G \circ S_h = ((G \circ K_{h/2}) \circ L_h) \circ K_{h/2}$. Vậy toán tử của ánh xạ thứ nhất $K_{h/2}$ được áp dụng sau cùng, và chuỗi là $E(h)G$ với $E(h) = e^{\frac h2\mathsf{B}}e^{h\mathsf{A}}e^{\frac h2\mathsf{B}}$.

2. Viết $E(h) = \sum h^jE_j$. Khi đó $E_0 = 1$, $E_1 = \mathsf{A} + \mathsf{B}$ và $E_2 = \frac12(\mathsf{A} + \mathsf{B})^2$, và
$$ E_3 = \frac{\mathsf{A}^3}{6} + \frac{\mathsf{B}^3}{6} + \frac{\mathsf{A}^2\mathsf{B} + \mathsf{B}\mathsf{A}^2}{4} + \frac{\mathsf{B}^2\mathsf{A} + \mathsf{A}\mathsf{B}^2}{8} + \frac{\mathsf{B}\mathsf{A}\mathsf{B}}{4} . $$
Ta có $(\mathsf{A} + \mathsf{B})G = \{G, H\}$, nên $E_1H = E_2H = 0$. Cho $G = \mathsf{A}H = \{U, T\} = U'p$. Khi đó $\mathsf{B}H = -G$, và
$$ E_3H = \Bigl( \frac16 - \frac14 \Bigr)\mathsf{A}^2G + \Bigl( \frac18 - \frac16 \Bigr)\mathsf{B}^2G - \frac18\mathsf{A}\mathsf{B}G + \Bigl( \frac14 - \frac14 \Bigr)\mathsf{B}\mathsf{A}G . $$
Với $T = \frac12p^2$, các toán tử là $\mathsf{A} = p\,\partial_q$ và $\mathsf{B} = -U'\,\partial_p$. Vậy $\mathsf{A}^2G = U'''p^3$, $\mathsf{B}G = -U'^2$, $\mathsf{B}^2G = 0$ và $\mathsf{A}\mathsf{B}G = -2U'U''p$. Điều này cho
$$ E_3H = -\frac1{12}U'''p^3 + \frac14U'U''p . $$
Hệ số của $h^3$ trong $E(h)\tilde{H}_h - \tilde{H}_h$ là $E_3H + (\mathsf{A} + \mathsf{B})H_2$. Lấy
$$ H_2 = \frac1{12}p^2U'' - \frac1{24}U'^2 . $$
Khi đó $\mathsf{A}H_2 = \frac1{12}p^3U''' - \frac1{12}pU'U''$ và $\mathsf{B}H_2 = -\frac16pU'U''$. Tổng là $\frac1{12}U'''p^3 - \frac14U'U''p = -E_3H$. Vậy hệ số của $h^3$ là $0$. Với $U = -\cos q$, đây là @eq:cano-modified-verlet.

Cho $R(h) = E(h)\tilde{H}_h - \tilde{H}_h$ và cho $ch^4$ là số hạng bậc $4$ của nó. Các số hạng có bậc thấp hơn bằng $0$. Vì $E(-h)E(h) = 1$ và $\tilde{H}_{-h} = \tilde{H}_h$,
$$ E(-h)R(h) = \tilde{H}_h - E(-h)\tilde{H}_h = -R(-h) . $$
Các số hạng bậc $4$ cho $c = -c$, nên $c = 0$. Hàm $(h, z) \mapsto \tilde{H}_h(S_h(z)) - \tilde{H}_h(z)$ là trơn, và các đạo hàm của nó theo $h$ đến cấp $4$ bằng $0$ tại $h = 0$. Công thức Taylor cho cận $Ch^5$ với $z$ trong một tập compact và $0 \le h \le 1$.

3. Cho $C_1h^5$ là cận của phần 2 trên tập compact này, và cho $\lvert H_2 \rvert \le C_2$ ở đó. Sau $k$ bước với $kh \le t$, $\tilde{H}_h$ đã thay đổi nhiều nhất $kC_1h^5 \le C_1th^4$. Và $H = \tilde{H}_h - h^2H_2$, nên $\lvert H(S_h^kz_0) - H(z_0) \rvert \le C_1th^4 + 2C_2h^2$.

Vậy đến các thời gian có cỡ $h^{-2}$, sai số là $O(h^2)$, không tăng ở bậc này. Một phần dài hơn của chuỗi cho các thời gian dài hơn, và @eq:cano-long-time là một kết quả loại này cho các thời gian dài theo hàm mũ.

4. Đến bậc $h^2$, sai số năng lượng tại một điểm $(q, p)$ là $-h^2\bigl( H_2(q, p) - H_2(1, 0) \bigr)$, và các điểm nằm trên $\frac12p^2 = \cos q - \cos 1$ sai khác $O(h^2)$. Với $c = \cos q$ trong $[\cos 1, 1]$,
$$ H_2(q, p) - H_2(1, 0) = \frac{c(c - \cos 1)}{6} - \frac{1 - c^2}{24} + \frac{\sin^21}{24} . $$
Biểu thức này bằng $0$ tại $c = \cos 1$ và nó tăng theo $c > 0$. Vậy giá trị lớn nhất đạt tại $c = 1$, ở điểm thấp nhất:
$$ \frac{1 - \cos 1}{6} + \frac{\sin^21}{24} \approx 0.1061 . $$
Dự đoán $0.1061h^2$ là $0.00106$ với $h = 0.1$ và $0.00424$ với $h = 0.2$. Bảng trong @ex:cano-pendulum-energy có cùng các giá trị cho đến $t = 10$.
:::

::: solution exr:cano-compute
Gọi `EnergyError` với các phương pháp `ExplicitEuler`, `SymplecticEuler`, `StormerVerlet` và `RK4`.

| Phương pháp | $h$ | $t = 10$ | $t = 10^3$ | $t = 10^4$ |
| --- | --- | --- | --- | --- |
| Euler hiện | $0.1$ | $0.540$ | hơn $40$ | hơn $100$ |
| Euler hiện | $0.2$ | $1.32$ | hơn $40$ | hơn $100$ |
| Euler symplectic | $0.1$ | $0.0226$ | $0.0226$ | $0.0226$ |
| Euler symplectic | $0.2$ | $0.0473$ | $0.0473$ | $0.0473$ |
| Störmer-Verlet | $0.1$ | $0.00106$ | $0.00106$ | $0.00106$ |
| Störmer-Verlet | $0.2$ | $0.00424$ | $0.00425$ | $0.00425$ |
| RK4 | $0.1$ | $5.27 \cdot 10^{-7}$ | $4.59 \cdot 10^{-5}$ | $4.58 \cdot 10^{-4}$ |
| RK4 | $0.2$ | $1.54 \cdot 10^{-5}$ | $1.46 \cdot 10^{-3}$ | $1.44 \cdot 10^{-2}$ |

Sai số của Euler hiện và của RK4 tăng theo $t$. Từ $10^3$ đến $10^4$, sai số của RK4 tăng gần $10$ lần. Sai số của hai phương pháp symplectic không tăng. Khi $h$ giảm một nửa, sai số tại $t = 10^4$ được chia cho khoảng $2.1$ với Euler symplectic, cho $4.0$ với Störmer-Verlet và cho khoảng $31$ với RK4. Bài kiểm thử của gói kiểm tra các con số này.
:::

::: solution exr:cano-lean
Mathlib có cả hai điều này, cho mọi kiểu chỉ số hữu hạn và mọi vành giao hoán.

```lean
open Matrix in
example : Matrix.J (Fin 2) ℝ * Matrix.J (Fin 2) ℝ = -1 :=
  Matrix.J_squared (Fin 2) ℝ

open Matrix in
example : (Matrix.J (Fin 2) ℝ)ᵀ = -Matrix.J (Fin 2) ℝ :=
  Matrix.J_transpose (Fin 2) ℝ
```

Cả hai vế của mỗi phương trình giữ nguyên hoặc cùng đổi dấu nếu $J$ được thay bằng $-J$.
:::
