---
title: Kéo lùi
source: content/G4-manifolds/08-forms-on-manifolds/03-dfm-pullback.md
source_hash: "0fccbda3"
translator: agent
reviewed_by: ""
---

Một ánh xạ trơn mang các điểm đi tới, nên nó mang các dạng đi lùi: để tính giá trị của dạng mới trên các vectơ tại $p$, ta đẩy các vectơ tới rồi tính giá trị của dạng cũ tại $F(p)$. Chương 7 đã làm điều này cho các trường đối vectơ và cho mọi trường tensor hiệp biến (@eq:tlie-pullback-tensor). Với các dạng, phép kéo lùi bảo toàn tích ngoài, và trên các dạng bậc cao nhất nó nhân với một định thức Jacobi.

## Một ví dụ đầu tiên

Cho $\eta$ là thu hẹp của $x \, dy$ lên đường tròn đơn vị $S^1$, và cho $c(t) = (\cos t, \sin t)$ ánh xạ $\mathbb{R}$ lên $S^1$. Tại thời điểm $t$, vectơ $\partial_t$ đi tới $c'(t) = (-\sin t, \cos t)$, và $\eta$ nhận giá trị $x \, dy(c'(t)) = \cos t \cdot \cos t$ trên vectơ đó. Vậy dạng trên $\mathbb{R}$ mà $\eta$ trả về là
$$ c^* \eta = \cos^2 t \, dt . $$
@fig:dfm-pullback vẽ $\eta$ thành một dải có độ rộng thay đổi quanh đường tròn, và vẽ $c^*\eta$ thành đồ thị của hệ số của nó. Tích phân của $\cos^2 t$ trên một chu kỳ bằng $\pi$. Chương 9 gọi số này là tích phân của $\eta$ trên đường tròn.

::: figure fig:dfm-pullback {fig=g4-dfm-pullback width=1.0}
Một $1$-dạng trên $S^1$ và kéo lùi của nó lên $\mathbb{R}$. (a) Thu hẹp $\eta$ của $x \, dy$ lên đường tròn đơn vị, được vẽ thành một dải bên ngoài đường tròn có độ rộng tại góc $\theta$ bằng $0.5$ lần giá trị của $\eta$ trên vectơ tiếp xúc đơn vị, $\cos^2\theta$. Dải rộng nhất tại $(\pm 1, 0)$ và có độ rộng $0$ tại $(0, \pm 1)$. (b) Kéo lùi $c^* \eta = \cos^2 t \, dt$ bởi $c(t) = (\cos t, \sin t)$, dưới dạng đồ thị của hệ số của nó trên $[-\pi/2, 5\pi/2]$. Phần tô bóng trên một chu kỳ $[0, 2\pi]$ có diện tích $\pi$.
:::

## Phép kéo lùi và các quy tắc của nó

::: definition def:dfm-pullback (Kéo lùi của một dạng)
Cho $F \colon M \to N$ là một ánh xạ trơn và $\omega \in \Omega^k(N)$. **Kéo lùi của một dạng** $\omega$ bởi $F$ là $k$-dạng $F^*\omega$ trên $M$ với
$$ (F^*\omega)_p(v_1, \dots, v_k) = \omega_{F(p)}\big( dF_p(v_1), \dots, dF_p(v_k) \big) , \qquad v_1, \dots, v_k \in T_pM . $$ {#eq:dfm-pullback}
Với một hàm, $F^* f = f \circ F$.
:::

Đây là phép kéo lùi các trường tensor @eq:tlie-pullback-tensor, áp dụng cho một trường tensor thay phiên. Đổi chỗ $v_i$ và $v_j$ thì đổi chỗ $dF_p(v_i)$ và $dF_p(v_j)$, nên $F^*\omega$ thay phiên. Chương 7 đã chỉ ra rằng nó trơn. Ánh xạ $F$ không cần là một vi phôi, cũng không cần đi giữa hai đa tạp cùng số chiều: các dạng kéo lùi được qua mọi ánh xạ trơn. Các trường vectơ thì không.

Phép kéo lùi tuân theo các quy tắc sau, với $\alpha$, $\beta$ là các dạng và $f$ là một hàm trên $N$, và $G \colon N \to P$ trơn.

1. $F^*$ tuyến tính, và $F^*(f \alpha) = (f \circ F) \, F^*\alpha$.
2. $F^*(\alpha \wedge \beta) = F^*\alpha \wedge F^*\beta$.
3. $(G \circ F)^* = F^* \circ G^*$, và $\mathrm{id}^* = \mathrm{id}$.
4. $F^*(df) = d(f \circ F)$.

Quy tắc 2 đúng vì @eq:dfm-wedge được dựng từ các giá trị của $\alpha$ và $\beta$ trên cùng các vectơ, và $F^*$ chỉ thay đổi các vectơ. Quy tắc 3 là quy tắc dây chuyền $d(G \circ F)_p = dG_{F(p)} \circ dF_p$. Quy tắc 4 là @eq:tlie-pullback-rules. Gộp lại, chúng cho phép tính kéo lùi trong tọa độ. Nếu $F$ có các thành phần $y^i = F^i(x)$ trong các bản đồ, thì các quy tắc 1, 2 và 4 cho
$$ F^*\Big( \sum_I \omega_I \, dy^{i_1} \wedge \dots \wedge dy^{i_k} \Big) = \sum_I (\omega_I \circ F) \, dF^{i_1} \wedge \dots \wedge dF^{i_k} , \qquad dF^i = \sum_j \frac{\partial F^i}{\partial x^j} \, dx^j . $$ {#eq:dfm-pullback-coordinates}
Để kéo lùi, ta thế $y = F(x)$ rồi khai triển. Đây là phép kéo lùi của N2 (@def:pullback-form). Với đường cong $c$ ở trên, $c^*(x \, dy) = \cos t \, d(\sin t) = \cos^2 t \, dt$, như ta đã tìm được. Với tọa độ cực $F(r, t) = (r \cos t, r \sin t)$,
$$ F^*(dx \wedge dy) = (\cos t \, dr - r \sin t \, dt) \wedge (\sin t \, dr + r \cos t \, dt) = r \, dr \wedge dt , $$
vì $dr \wedge dr = dt \wedge dt = 0$ và $dt \wedge dr = -dr \wedge dt$.

Thu hẹp của một dạng lên một đa tạp con là một phép kéo lùi. Nếu $\iota \colon S \to M$ là phép bao hàm của một đa tạp con nhúng, thì $\iota^*\omega$ là $\omega$ tính trên các vectơ tiếp xúc với $S$. Dạng diện tích của $S^2$ là $\iota^*\Phi$ với dạng $\Phi$ của @eq:dfm-area-form-r3, và $\eta$ ở trên là $\iota^*(x \, dy)$.

## Dạng bậc cao nhất và định thức

Trong ví dụ tọa độ cực, thừa số $r$ là định thức Jacobi của $F$. Điều này đúng với mọi dạng bậc cao nhất.

::: proposition prop:dfm-top-pullback (Kéo lùi của một dạng bậc cao nhất)
Cho $F \colon M \to N$ là một ánh xạ trơn giữa các đa tạp $n$ chiều, với các bản đồ $(x^j)$ trên $M$ và $(y^i)$ trên $N$. Khi đó
$$ F^*\big( g \, dy^1 \wedge \dots \wedge dy^n \big) = (g \circ F) \, \det\Big( \frac{\partial F^i}{\partial x^j} \Big) \, dx^1 \wedge \dots \wedge dx^n . $$ {#eq:dfm-top-pullback}
:::

::: proof
Theo quy tắc 1, chỉ cần xét $g = 1$. Theo @prop:dfm-wedge-basis, dạng bậc cao nhất $F^*(dy^1 \wedge \dots \wedge dy^n)$ bằng $h \, dx^1 \wedge \dots \wedge dx^n$, trong đó $h$ là giá trị của nó trên $(\partial_1, \dots, \partial_n)$. Theo @eq:dfm-pullback và @eq:dfm-wedge-det, giá trị này là $\det\big( dy^i(dF(\partial_j)) \big) = \det\big( \partial F^i / \partial x^j \big)$.
:::

Đây là @eq:df-pullback-det của N2, giờ là giữa các bản đồ của đa tạp. Với $F$ là ánh xạ đồng nhất của $M$ và hai bản đồ, nó cho phép đổi dạng cơ sở bậc cao nhất,
$$ d\tilde{x}^1 \wedge \dots \wedge d\tilde{x}^n = \det\Big( \frac{\partial \tilde{x}^i}{\partial x^j} \Big) \, dx^1 \wedge \dots \wedge dx^n , $$ {#eq:dfm-top-change}
tức là trường hợp $k = n$ của @eq:dfm-basis-change. Qua một phép đổi bản đồ, thành phần của một dạng bậc cao nhất được nhân với một định thức Jacobi. Một phép đổi biến trong tích phân nhân hàm dưới dấu tích phân với giá trị tuyệt đối của định thức đó. Đây là lý do Chương 9 cần định hướng để lấy tích phân các dạng.

::: example ex:dfm-stereo-pullback (Dạng diện tích trong bản đồ chiếu nổi)
Cho $\sigma = \varphi_N^{-1} \colon \mathbb{R}^2 \to S^2$ là nghịch đảo của bản đồ chiếu nổi, @eq:smf-stereo-inverse. Ta chứng minh @eq:dfm-area-stereo, tức là $\sigma^*\omega = -4 (1 + u^2 + v^2)^{-2} \, du \wedge dv$. Theo @prop:dfm-wedge-basis, $\sigma^*\omega = h \, du \wedge dv$ với
$$ h = \omega(\sigma_u, \sigma_v) = \det(\sigma, \sigma_u, \sigma_v) , $$
trong đó $\sigma_u$ và $\sigma_v$ là các đạo hàm riêng của $\sigma$. Chương 7 đã tìm được mêtric tròn trong bản đồ này, $4(du^2 + dv^2)/D^2$ với $D = 1 + u^2 + v^2$ (@prop:tlie-round-metric). Vậy $\sigma_u$ và $\sigma_v$ trực giao, mỗi vectơ có độ dài $2/D$. Tích có hướng của chúng vuông góc với mặt cầu tại $\sigma$, có độ dài $4/D^2$, nên $h = \pm 4/D^2$. Hàm $h$ liên tục trên mặt phẳng liên thông và không bao giờ bằng $0$, nên dấu của nó không đổi. Tại gốc tọa độ, $\sigma = (0, 0, -1)$, $\sigma_u = (2, 0, 0)$ và $\sigma_v = (0, 2, 0)$, nên $h = \det(-e_3, 2e_1, 2e_2) = -4$. Do đó $h = -4/D^2$ tại mọi điểm.

Bây giờ hãy so sánh với tọa độ cầu của @ex:dfm-area-spherical. Một điểm có tọa độ $(\varphi, \theta)$ có tọa độ chiếu nổi $u = \rho \cos\theta$, $v = \rho \sin\theta$ với $\rho = \sin\varphi / (1 - \cos\varphi) = \cot(\varphi/2)$. Vậy $\rho$ chạy từ $\sqrt{3}$ tại $\varphi = \pi/3$ tới $1$ tại $\varphi = \pi/2$, và ô của @fig:dfm-area-form là hình quạt của hình (c). Theo ví dụ tọa độ cực, $du \wedge dv = \rho \, d\rho \wedge d\theta = \rho \rho'(\varphi) \, d\varphi \wedge d\theta$, với $\rho' = -1/(2\sin^2(\varphi/2))$. Vì $1 + \rho^2 = 1/\sin^2(\varphi/2)$,
$$ -\frac{4}{(1 + \rho^2)^2} \, \rho \rho' = 4 \sin^4\frac{\varphi}{2} \cdot \frac{\cot(\varphi/2)}{2\sin^2(\varphi/2)} = 2 \sin\frac{\varphi}{2} \cos\frac{\varphi}{2} = \sin\varphi . $$
Vậy @eq:dfm-area-stereo trở thành @eq:dfm-area-spherical, đúng như @eq:dfm-top-change đòi hỏi.
:::

## Ánh xạ Hopf

Một phép kéo lùi có thể chuyển một dạng lên một đa tạp có số chiều cao hơn. Cho $h \colon S^3 \to S^2$ là ánh xạ Hopf của @eq:sie-hopf. Ở đây ta viết $h$, vì $H$ sẽ là một hàm Hamilton trong @sec:dfm-symplectic. Với $z_1 = x_1 + i y_1$ và $z_2 = x_2 + i y_2$, nó là thu hẹp của ánh xạ đa thức
$$ h(x_1, y_1, x_2, y_2) = \big( 2(x_1 x_2 + y_1 y_2), \ 2(y_1 x_2 - x_1 y_2), \ x_1^2 + y_1^2 - x_2^2 - y_2^2 \big) . $$
Các thớ của nó là các đường tròn $\{ (\lambda z_1, \lambda z_2) : \lvert \lambda \rvert = 1 \}$ của @prop:sie-hopf-map, được vẽ trong @fig:sie-hopf.

::: example ex:dfm-hopf-pullback (Kéo lùi Hopf của dạng diện tích)
Ta khẳng định rằng, trên các không gian tiếp xúc của $S^3$,
$$ h^*\omega = -4 \, (dx_1 \wedge dy_1 + dx_2 \wedge dy_2) . $$ {#eq:dfm-hopf-pullback}
Trước hết, lấy điểm $q = (1, 0, 0, 0)$. Khi đó $h(q) = (0, 0, 1)$, tại đó $\omega = dx \wedge dy$ trên $T_{h(q)}S^2$, tức là mặt phẳng $(x, y)$. Không gian tiếp xúc $T_qS^3$ được sinh bởi $\partial_{y_1}$, $\partial_{x_2}$ và $\partial_{y_2}$. Trên không gian đó, vi phân của hai thành phần đầu của $h$ là $2 \, dx_2$ và $-2 \, dy_2$. Theo quy tắc 2, $h^*\omega = (2 \, dx_2) \wedge (-2 \, dy_2) = -4 \, dx_2 \wedge dy_2$ tại $q$. Vế phải của @eq:dfm-hopf-pullback khớp với kết quả này, vì $dx_1 = 0$ trên $T_qS^3$.

Với các điểm khác, ta dùng tính đối xứng. Một ma trận unita cỡ $2 \times 2$, ký hiệu là $A$, có định thức $1$, tác động trên $S^3 \subseteq \mathbb{C}^2$, và nó bảo toàn $dx_1 \wedge dy_1 + dx_2 \wedge dy_2$. Có một phép quay $R_A$ của $\mathbb{R}^3$ với $h(Az) = R_A \, h(z)$, và một phép quay bảo toàn $\omega$, vì $\det(Rp, Rv, Rw) = \det(p, v, w)$. Các ma trận này đưa $q$ tới mọi điểm của $S^3$, nên @eq:dfm-hopf-pullback đúng tại mọi điểm theo quy tắc 3. Gói kiểm tra khẳng định này tại $20$ điểm ngẫu nhiên của $S^3$ với các vectơ tiếp xúc ngẫu nhiên, với sai số $10^{-9}$.
:::

Trường thớ $V = (-y_1, x_1, -y_2, x_2)$ là vận tốc của đường tròn $\lambda = e^{it}$ trong thớ. Nó thỏa mãn $i_V(h^*\omega) = 0$, vì $dh(V) = 0$. Vậy $h^*\omega$ là một $2$-dạng trên một đa tạp $3$ chiều bằng $0$ dọc theo các thớ, và tại mỗi điểm của $S^3$, hạt nhân của nó là đường thẳng sinh bởi $V$. @sec:dfm-closed-exact so sánh nó với $\omega$: dạng $h^*\omega$ là đạo hàm của một $1$-dạng trên $S^3$, còn $\omega$ thì không phải là một đạo hàm như vậy trên $S^2$.

::: check chk:dfm-pullback
1. Tính $c^*(x \, dx + y \, dy)$ với $c(t) = (\cos t, \sin t)$, và giải thích kết quả bằng quy tắc 4.
2. Cho $F(u, v) = (u + v, uv)$. Tính $F^*(dx \wedge dy)$ theo @eq:dfm-top-pullback. Nó bằng $0$ ở đâu?
3. Cho $a(p) = -p$ trên $S^2$. Dùng @eq:dfm-pullback để chỉ ra rằng $a^*\omega = -\omega$.
:::
