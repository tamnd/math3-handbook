---
title: Lời giải
source: content/G4-manifolds/07-tensors-lie-derivative/solutions.md
source_hash: "e5f03c6d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tlie-covectors
1. $F^*(x \, dy) = (s + t) \, d(st) = (s + t)(t \, ds + s \, dt)$. Vậy các thành phần là $(s + t)t$ và $(s + t)s$.
2. $\int_c x \, dy = \int_0^{2\pi} \cos t \cdot \cos t \, dt = \pi$. Một vi phân $df$ có tích phân $0$ dọc theo mỗi đường cong đóng, theo quy tắc 2. Vậy $x \, dy$ không phải là một vi phân ở đó.
3. Có. $\partial(2xy)/\partial y = 2x = \partial(x^2)/\partial x$, nên @eq:tlie-closed đúng, và quả thật $\omega = d(x^2 y)$.
:::

::: answer chk:tlie-tensor-bundles
1. $\dim T^3(V^*) = 2^3 = 8$. Các $2$-tensor đối xứng trên $\mathbb{R}^3$ có số chiều $3 \cdot 4/2 = 6$.
2. Không: $(dx \otimes dy)(\partial_x, \partial_y) = 1$ và $(dx \otimes dy)(\partial_y, \partial_x) = 0$. Theo @eq:tlie-symmetric-product, $dx \otimes dy = dx \, dy + \frac12 (dx \otimes dy - dy \otimes dx)$.
3. $c^* dx = -\sin s \, ds$ và $c^* dy = \cos s \, ds$. Vậy $c^*(dx^2 + dy^2) = (\sin^2 s + \cos^2 s) \, ds^2 = ds^2$, và $c^*(x \, dx + y \, dy) = (-\cos s \sin s + \sin s \cos s) \, ds = 0$.
:::

::: answer chk:tlie-metrics
1. Dạng thứ nhất là $(du + dv)^2$, và $g(\partial_u - \partial_v, \partial_u - \partial_v) = 0$. Vậy nó không xác định dương, và không phải là một mêtric. Dạng thứ hai có ma trận $\begin{pmatrix} 1 & 1/2 \\ 1/2 & 1 \end{pmatrix}$, với định thức $3/4 > 0$ và phần tử $1 > 0$. Nó là một mêtric.
2. $\psi(x, y) = (x, y, x^2 + y^2)$ có $\psi_x = (1, 0, 2x)$ và $\psi_y = (0, 1, 2y)$. Vậy $g = (1 + 4x^2) \, dx^2 + 8xy \, dx \, dy + (1 + 4y^2) \, dy^2$.
3. Độ dài là $\int_0^1 2/(1 + t^2) \, dt = 2\arctan 1 = \pi/2$. Đường cong $\varphi_N^{-1}(t, 0) = (2t/(1 + t^2), 0, (t^2 - 1)/(t^2 + 1))$ chạy dọc theo một kinh tuyến từ cực nam đến xích đạo, một phần tư đường tròn lớn.
:::

::: answer chk:tlie-gradient
1. $(\partial_x)^\flat = 4 \, dx$ và $(dx)^\sharp = \frac14 \partial_x$. Ma trận nghịch đảo là $\operatorname{diag}(\frac14, 1)$, nên $\operatorname{grad}(x + y) = \frac14 \partial_x + \partial_y$.
2. $\operatorname{grad} h = \mathbf{e}_3 - 0.8 \, p = (-0.48, 0, 0.36)$. Tích vô hướng của nó với $p$ là $-0.288 + 0.288 = 0$, nên nó tiếp xúc.
3. $df = -\sin v \, dv$ và $g^{vv} = 1/b^2$, nên $\operatorname{grad} f = -(\sin v/b^2) \, \partial_v$.
:::

::: answer chk:tlie-lie-derivative
1. $\theta_t^* f = (e^t x)^2 = e^{2t} x^2$, với đạo hàm $2x^2$ tại $t = 0$. Ngoài ra $Xf = x \cdot 2x = 2x^2$.
2. $\theta_t^* dx = d(x) = dx$ và $\theta_t^* dy = d(y + tx) = dy + t \, dx$. Vậy $\mathcal{L}_X dx = 0$ và $\mathcal{L}_X dy = dx$.
3. Dòng là $\theta_t(\mathbf{x}) = e^t \mathbf{x}$. Khi đó $\theta_t^*(dx^2 + dy^2) = e^{2t}(dx^2 + dy^2)$, và $\mathcal{L}_S(dx^2 + dy^2) = 2(dx^2 + dy^2)$.
:::

::: answer chk:tlie-formulas
1. $Xx = -y$ và $Xy = x$. Theo quy tắc tích và @prop:tlie-lie-d, $\mathcal{L}_X(x \, dy) = (Xx) \, dy + x \, d(Xy) = -y \, dy + x \, dx$.
2. $\mathcal{L}_X(df) = d(Xf) = d0 = 0$. Chiều ngược lại sai: với $X = \partial_x$ và $f = x$, $\mathcal{L}_X dx = d(1) = 0$ nhưng $Xf = 1$. Tổng quát, $\mathcal{L}_X df = 0$ nói rằng $Xf$ là hằng địa phương.
3. Ở đây $X^1 = x$ và $X^2 = 0$, và $\bar{g}$ có các thành phần hằng. @eq:tlie-lie-2-tensor cho $(\mathcal{L}_X \bar{g})_{ij} = \partial_i X^j + \partial_j X^i$, nên $\mathcal{L}_X \bar{g} = 2 \, dx^2$. Giá trị này khác $0$, nên dòng $(x, y) \mapsto (e^t x, y)$ không gồm các phép đẳng cự, theo @thm:tlie-invariance. Nó kéo giãn theo hướng $x$.
:::

::: answer chk:tlie-killing
1. $\partial_x$ và $-y \, \partial_x + x \, \partial_y$ là các trường Killing: các ma trận $DX$ của chúng là $0$ và $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, cả hai đều phản đối xứng. Với $x \, \partial_x$, $\mathcal{L}_X \bar{g} = 2 \, dx^2$. Với $y \, \partial_x + x \, \partial_y$, ma trận $DX$ đối xứng, và $\mathcal{L}_X \bar{g} = 2(dx \otimes dy + dy \otimes dx)$.
2. Theo @thm:tlie-killing-sphere, một trường Killing là $V_{\mathbf{a}}$, và $V_{\mathbf{a}}(\mathbf{e}_3) = \mathbf{a} \times \mathbf{e}_3 = \mathbf{0}$ khi và chỉ khi $\mathbf{a}$ là một bội của $\mathbf{e}_3$. Vậy chúng là các trường $c \, L_z$.
3. $4 \cdot 5/2 = 10$: $6$ phép quay và $4$ phép tịnh tiến, theo @prop:tlie-killing-plane.
:::

## Bài tập

::: solution exr:tlie-dtheta-components
Với $dx = \cos t \, dr - r\sin t \, dt$ và $dy = \sin t \, dr + r\cos t \, dt$,
$$ x \, dy - y \, dx = r\cos t \, (\sin t \, dr + r\cos t \, dt) - r\sin t \, (\cos t \, dr - r\sin t \, dt) = r^2 \, dt . $$
Vậy các thành phần là $0$ và $r^2$. Với trường quay, $\eta(X) = x \cdot x - y \cdot (-y) = x^2 + y^2$. Với trường co giãn, $\eta(S) = x \cdot y - y \cdot x = 0$. Phép thử @eq:tlie-closed không thỏa, vì $\partial(-y)/\partial y = -1$ và $\partial x/\partial x = 1$. Vậy $\eta$ không phải là một vi phân trên bất kỳ tập mở nào. Lưu ý rằng $\eta/(x^2 + y^2)$ là dạng góc $\omega$.
:::

::: solution exr:tlie-equator-length
Đường cong $c$ có tốc độ $|c'| = 1$ và $D = 2$, nên độ dài của nó là $\int_0^{2\pi} 2 \cdot 1/2 \, dt = 2\pi$. Các điểm với $u^2 + v^2 = 1$ có $z = 1 - 2/D = 0$, nên $c$ chạy một vòng quanh xích đạo. Với $c_\rho$, tốc độ là $\rho$ và $D = 1 + \rho^2$, nên độ dài là $4\pi\rho/(1 + \rho^2)$. Đạo hàm của nó theo $\rho$ là $4\pi(1 - \rho^2)/(1 + \rho^2)^2$, nên độ dài lớn nhất $2\pi$ đạt tại $\rho = 1$, trên xích đạo.
:::

::: solution exr:tlie-lie-function
Dòng là $\theta_t(x, y) = (e^t x, e^{2t} y)$. Khi đó $\theta_t^* f = (e^t x)^2 e^{2t} y = e^{4t} x^2 y$, với đạo hàm $4x^2 y$ tại $t = 0$. Ngoài ra $Xf = x \cdot 2xy + 2y \cdot x^2 = 4x^2 y$. Tiếp theo, $\theta_t^* dx = e^t \, dx$ và $\theta_t^* dy = e^{2t} \, dy$. Vậy $\theta_t^*(dx \otimes dy) = e^{3t} \, dx \otimes dy$, và $\mathcal{L}_X(dx \otimes dy) = 3 \, dx \otimes dy$.
:::

::: solution exr:tlie-polar-metric
1. Ma trận là $\operatorname{diag}(1, r^2)$. Vậy $(\partial_r)^\flat = dr$, $(\partial_t)^\flat = r^2 \, dt$, $(dr)^\sharp = \partial_r$ và $(dt)^\sharp = r^{-2} \, \partial_t$.
2. $df = f_r \, dr + f_t \, dt$, và ma trận nghịch đảo là $\operatorname{diag}(1, r^{-2})$. Vậy $\operatorname{grad} f = f_r \, \partial_r + r^{-2} f_t \, \partial_t$.
3. $\operatorname{grad} t = r^{-2} \, \partial_t$. Trong tọa độ Descartes, $\partial_t = -y \, \partial_x + x \, \partial_y$, nên $\operatorname{grad} t = (-y \, \partial_x + x \, \partial_y)/(x^2 + y^2)$. Đây là gradient Euclid của góc. Độ dài của nó là $1/r$.
:::

::: solution exr:tlie-round-stereo
1. Cho $\sigma(x, y, z) = (x, y, -z)$. Nó trực giao, nên nó là một phép đẳng cự của mêtric tròn theo @ex:tlie-sphere-isometries. Ngoài ra $\varphi_N(\sigma(x, y, z)) = (x, y)/(1 + z) = \varphi_S(x, y, z)$. Vậy $\varphi_S^{-1} = \sigma \circ \varphi_N^{-1}$, và $(\varphi_S^{-1})^* g = (\varphi_N^{-1})^* \sigma^* g = (\varphi_N^{-1})^* g$. Đây là @eq:tlie-round-metric trong các tọa độ $\mathbf{w}$.
2. Cho $\mathbf{w} = \mathbf{u}/|\mathbf{u}|^2$. Ma trận các đạo hàm riêng của nó là $J = |\mathbf{u}|^{-2} (I - 2\mathbf{u}\mathbf{u}^{\mathsf T}/|\mathbf{u}|^2)$. Ma trận trong ngoặc là một phép phản xạ, nên $J^{\mathsf T} J = |\mathbf{u}|^{-4} I$. Mêtric theo $\mathbf{w}$ có ma trận $4(1 + |\mathbf{w}|^2)^{-2} I$, và $1 + |\mathbf{w}|^2 = (1 + |\mathbf{u}|^2)/|\mathbf{u}|^2$. Vậy @eq:tlie-change-of-components cho
$$ J^{\mathsf T} \, \frac{4 |\mathbf{u}|^4}{(1 + |\mathbf{u}|^2)^2} \, J = \frac{4}{(1 + |\mathbf{u}|^2)^2} \, I , $$
là ma trận của mêtric tròn trong bản đồ bắc. Hai bản đồ cho cùng một mêtric trên phần giao, đúng như phải thế.
:::

::: solution exr:tlie-torus-metric
1. $\mathbf{x}_u = (-(a + b\cos v)\sin u, (a + b\cos v)\cos u, 0)$ và $\mathbf{x}_v = (-b\sin v\cos u, -b\sin v\sin u, b\cos v)$. Vậy $g_{uu} = (a + b\cos v)^2$, $g_{uv} = 0$ và $g_{vv} = b^2$, theo @eq:tlie-induced-components.
2. $\sqrt{\det(g_{ij})} = b(a + b\cos v)$, và $\int_0^{2\pi}\int_0^{2\pi} b(a + b\cos v) \, du \, dv = 2\pi \cdot b \cdot 2\pi a = 4\pi^2 ab$.
3. Đường tròn $v = v_0$ có tốc độ $a + b\cos v_0$ theo $u$, nên có độ dài $2\pi(a + b\cos v_0)$. Độ dài này là $2\pi(a + b)$ ở vòng ngoài và $2\pi(a - b)$ ở vòng trong. Các đường tròn $u = \text{const}$ có tốc độ $b$ và độ dài $2\pi b$.
:::

::: solution exr:tlie-angle-closed
1. Trường $T = -y \, \partial_x + x \, \partial_y$ tiếp xúc với $S^1$ và có $(\iota^*\omega)(T) = 1$. Mỗi không gian tiếp xúc của $S^1$ có số chiều $1$, nên $\eta = h \, \iota^*\omega$ với $h = \eta(T)$. Hàm $h$ này trơn.
2. Đặt $\tilde{h}(t) = h(c(t))$, một hàm trơn có chu kỳ $2\pi$. Vì $(\iota^*\omega)(c'(t)) = 1$, ta có $\int_c \eta = \int_0^{2\pi} \tilde{h}(t) \, dt$. Cho $F(t) = \int_0^t (\tilde{h}(s) - k) \, ds$. Khi đó $F(2\pi) = 0$ theo cách chọn $k$, nên $F$ có chu kỳ $2\pi$. Vậy $f(c(t)) = F(t)$ xác định một hàm trên $S^1$, trơn vì $t$ là một tọa độ trên mỗi cung ngắn hơn đường tròn. Trên $c$, $\frac{d}{dt} f(c(t)) = \tilde{h}(t) - k$, tức là $(\eta - k \, \iota^*\omega)(c'(t))$. Vậy $df = \eta - k \, \iota^*\omega$.
3. Nếu $\eta = df$, thì $\int_c \eta = f(c(2\pi)) - f(c(0)) = 0$. Ngược lại, nếu tích phân bằng $0$, thì $k = 0$ và $\eta = df$ theo mục 2.
:::

::: solution exr:tlie-bracket-translation
1. Vi phân của $\theta_{-t}$ là ánh xạ đồng nhất, nên $(\theta_t^* Y)(\mathbf{x}) = Y(\mathbf{x} + t\mathbf{e}_1)$. Đạo hàm tại $t = 0$ là $\partial Y/\partial x$. Ngoài ra $DX = 0$, nên $[X, Y] = DY \cdot \mathbf{e}_1 = \partial Y/\partial x$.
2. Dòng là phép quay $R_t$ một góc $t$. Khi đó $(\theta_t^* Y)(\mathbf{x}) = R_{-t} \mathbf{e}_1 = (\cos t, -\sin t)$, nên $\theta_t^* Y = \cos t \, \partial_x - \sin t \, \partial_y$ tại mỗi điểm. Đạo hàm tại $t = 0$ là $-\partial_y$. Theo công thức, $[X, Y] = DY \cdot X - DX \cdot Y = -DX \, \mathbf{e}_1 = -(0, 1)$, nên cũng có $[X, Y] = -\partial_y$.
:::

::: solution exr:tlie-sphere-gradient
Trong bản đồ, $h = 1 - 2/D$ với $D = 1 + u^2 + v^2$. Vậy $dh = (4u/D^2) \, du + (4v/D^2) \, dv$. Ma trận nghịch đảo của mêtric tròn là $(D^2/4) I$, nên @eq:tlie-gradient-coordinates cho $\operatorname{grad} h = u \, \partial_u + v \, \partial_v$. Tại cực nam, $u = v = 0$, và gradient bằng $0$. Điều này khớp với @eq:tlie-gradient-height, vì $\mathbf{e}_3 - (-1)(-\mathbf{e}_3) = \mathbf{0}$.
:::

::: solution exr:tlie-metric-exists
1. Theo @thm:pou-whitney, có một phép nhúng $F \colon M \to \mathbb{R}^{2n+1}$. Một phép nhúng là một phép dìm, nên $F^*\bar{g}$ là một mêtric Riemann, theo @prop:tlie-induced-metric.
2. $s g_1 + t g_2$ là một trường $2$-tensor đối xứng trơn. Với $v \ne 0$, $s g_1(v, v) + t g_2(v, v) > 0$, vì cả hai số hạng đều $\ge 0$ và một trong hai số hạng $> 0$.
3. Có: tổng của hai giá trị $\ge 0$ thì $\ge 0$. Không: $dx^2 - dy^2$ và $dy^2 - dx^2$ trên $\mathbb{R}^2$ không suy biến, và tổng của chúng bằng $0$. Đây là lý do các phân hoạch đơn vị của @thm:tlie-metric-exists dùng được cho các mêtric, và vì sao chúng không cho các mêtric có ký số khác.
:::

::: solution exr:tlie-sphere-distance
1. Cho $\alpha = \arccos(\mathbf{p} \cdot \mathbf{q})$. Nếu $\mathbf{q} \ne \pm\mathbf{p}$, cho $\mathbf{e}$ là vectơ đơn vị theo hướng của $\mathbf{q} - (\mathbf{p} \cdot \mathbf{q})\mathbf{p}$. Đường cong $\gamma(s) = \cos s \, \mathbf{p} + \sin s \, \mathbf{e}$, $0 \le s \le \alpha$, có tốc độ $1$ và kết thúc tại $\mathbf{q}$. Nếu $\mathbf{q} = -\mathbf{p}$, lấy một nửa đường tròn lớn bất kỳ. Nếu $\mathbf{q} = \mathbf{p}$, không có gì phải chứng minh.
2. $F(\mathbf{x}) = \arccos(\mathbf{p} \cdot \mathbf{x})$ có $\nabla F = -\mathbf{p}/\sqrt{1 - (\mathbf{p} \cdot \mathbf{x})^2}$ tại nơi $|\mathbf{p} \cdot \mathbf{x}| < 1$. Theo @prop:tlie-gradient-height, $\operatorname{grad} f$ là hình chiếu, $-(\mathbf{p} - (\mathbf{p} \cdot \mathbf{x})\mathbf{x})/\sqrt{1 - (\mathbf{p} \cdot \mathbf{x})^2}$. Với $|\mathbf{x}| = 1$, tử số có độ dài $\sqrt{1 - (\mathbf{p} \cdot \mathbf{x})^2}$, nên độ dài bằng $1$.
3. Hàm $f$ liên tục trên $S^2$, với $f(\mathbf{p}) = 0$ và $f(-\mathbf{p}) = \pi$. Cho $s$ là thời điểm cuối cùng với $\gamma(s) = \mathbf{p}$. Cho $r$ là thời điểm đầu tiên sau $s$ với $\gamma(r) = -\mathbf{p}$, hoặc $r = b$ nếu không có thời điểm nào như vậy. Trên $(s, r)$ đường cong tránh $\pm\mathbf{p}$, và $|(f \circ \gamma)'| = |\langle \operatorname{grad} f, \gamma' \rangle_g| \le \lvert \gamma' \rvert_g$. Lấy tích phân trên $[s + \varepsilon, r - \varepsilon]$ và cho $\varepsilon \to 0$: $f(\gamma(r)) \le L_g(\gamma)$. Nếu $\gamma(r) = -\mathbf{p}$, thì $f(\gamma(r)) = \pi \ge f(\mathbf{q})$. Ngược lại $\gamma(r) = \mathbf{q}$. Trong cả hai trường hợp, $L_g(\gamma) \ge \arccos(\mathbf{p} \cdot \mathbf{q})$.
:::

::: solution exr:tlie-killing-stereo
1. Các hàng của $DX$ là các đạo hàm của $X^1 = uv$ và $X^2 = \frac12(1 - u^2 + v^2)$, tức là $(v, u)$ và $(-u, v)$. Tiếp theo, $\partial_u \lambda = -16u/D^3$ và $\partial_v \lambda = -16v/D^3$. Vậy $X\lambda = -16(u^2 v + \frac12 v(1 - u^2 + v^2))/D^3 = -8v(1 + u^2 + v^2)/D^3 = -8v/D^2$.
2. Với $g_{ij} = \lambda \delta_{ij}$, số hạng thứ nhất của @eq:tlie-killing-equation là $(X\lambda)\delta_{ij}$. Hai số hạng còn lại là $\lambda \, \partial_i X^j$ và $\lambda \, \partial_j X^i$.
3. $DX + DX^{\mathsf T} = 2v \, I$. Vậy vế trái là $(-8v/D^2 + (4/D^2) \cdot 2v) \, \delta_{ij} = 0$.
:::

::: solution exr:tlie-tori-not-isometric
1. Phép tham số hóa theo các góc đưa một hình vuông mở nhỏ trong $\mathbb{R}^2$ lên một tập mở của xuyến dẹt, và mêtric kéo lùi thành $du^2 + dv^2$. Vậy nó là một phép đẳng cự từ một tập mở của mặt phẳng, với mêtric Euclid.
2. Giả sử $F$ là một phép đẳng cự từ xuyến dẹt lên mặt xuyến tròn xoay. Cho $q$ nằm trên đường tròn ngoài, và $p = F^{-1}(q)$. Theo mục 1, một lân cận $U$ của $p$ đẳng cự với một tập mở của mặt phẳng. Khi đó $F(U)$ là một lân cận của $q$, và $F$ đưa $U$ một cách đẳng cự lên nó, nên $F(U)$ cũng đẳng cự với một tập mở của mặt phẳng. Mặt phẳng có $K = 0$. Theo @thm:egr-theorema-egregium, một phép đẳng cự địa phương giữ nguyên $K$, nên $K(q) = 0$. Nhưng $K(q) = 1/(b(a + b)) > 0$.
3. Trên các đường tròn $v = \pm\pi/2$, $K = \cos v/(b(a + b\cos v)) = 0$. Vậy giá trị của $K$ tại một điểm không cho mâu thuẫn ở đó. Bất kỳ điểm nào với $\cos v \ne 0$ đều dùng được.
:::

::: solution exr:tlie-killing-bracket
1. Với một hàm, $\mathcal{L}_{[X, Y]} f = X(Yf) - Y(Xf)$, chính là định nghĩa của móc. Với một trường đối vectơ $A$, áp dụng @eq:tlie-lie-formula hai lần:
$$ (\mathcal{L}_X \mathcal{L}_Y A)(Z) = X(Y(A(Z))) - X(A([Y, Z])) - Y(A([X, Z])) + A([Y, [X, Z]]) . $$
Đổi chỗ $X$ và $Y$ rồi trừ. Các số hạng ở giữa triệt tiêu nhau, và phần còn lại là $[X, Y](A(Z)) - A([X, [Y, Z]] - [Y, [X, Z]])$. Theo đồng nhất thức Jacobi, $[X, [Y, Z]] - [Y, [X, Z]] = [[X, Y], Z]$. Vậy hiệu bằng $(\mathcal{L}_{[X, Y]} A)(Z)$, lại theo @eq:tlie-lie-formula. Với $k$ đối số, cùng phép tính đó dùng được, từng đối số một.
2. Nếu $\mathcal{L}_X g = 0$ và $\mathcal{L}_Y g = 0$, thì $\mathcal{L}_{[X, Y]} g = \mathcal{L}_X 0 - \mathcal{L}_Y 0 = 0$.
3. Theo @exr:tlie-bracket-translation, $[-y \, \partial_x + x \, \partial_y, \partial_x] = -\partial_y$, là một trường Killing.
:::

::: solution exr:tlie-riemann
Riemann dựng một đa tạp mở rộng $n$ lần bằng cách di chuyển một đa tạp $n - 1$ chiều, sao cho một điểm được xác định bởi $n$ số. Với phần tử độ dài, ông đòi hỏi $ds$ thuần nhất bậc nhất theo các $dx$, và không đổi khi mọi $dx$ đổi dấu. Biểu thức đơn giản nhất như vậy là căn bậc hai của một dạng toàn phương dương khắp nơi $\sum g_{ij} \, dx^i \, dx^j$, một mêtric Riemann. Ông nêu căn bậc bốn của một dạng bậc bốn là trường hợp tiếp theo, và để nó sang một bên. Dạng này có $n(n + 1)/2$ hàm, và một phép đổi tọa độ có thể chọn $n$ hàm trong số đó. Vậy còn lại $n(n - 1)/2$ số tại mỗi điểm. Riemann chứng tỏ rằng các số này là các độ cong tại điểm đó theo $n(n - 1)/2$ hướng mặt. Độ cong theo một hướng mặt là độ cong Gauss của mặt tạo bởi các đường trắc địa xuất phát theo hướng đó.
:::

::: solution exr:tlie-killing
Killing viết phần tử độ dài như một dạng toàn phương theo các vi phân và tìm các phép biến đổi vô cùng bé $\delta x_i = \xi_i \, \delta t$ giữ nguyên nó. Điều kiện là một hệ $n(n + 1)/2$ phương trình tuyến tính cấp một cho các $\xi_i$, mỗi phương trình cho một cặp $(i, j)$. Đó là @eq:tlie-killing-equation, ngày nay gọi là phương trình Killing.

Để có chặn, đặt $Y_j = \sum_l g_{jl} X^l$. Theo quy tắc tích, @eq:tlie-killing-equation trở thành $\partial_i Y_j + \partial_j Y_i = 2\sum_l \Gamma^l_{ij} Y_l$, trong đó các $\Gamma^l_{ij}$ là các hàm được tạo từ $g$ và các đạo hàm cấp một của nó. Đặt $T_{ijk} = \partial_i \partial_j Y_k$, nên $T_{ijk} = T_{jik}$. Đạo hàm $\partial_i$ của phương trình cho $(j, k)$ cho $T_{ijk} + T_{ikj} = R_{ijk}$, trong đó $R_{ijk}$ tuyến tính theo $Y$ và $DY$. Như trong @prop:tlie-killing-plane, $2T_{ijk} = R_{ijk} + R_{jki} - R_{kij}$. Vậy các đạo hàm cấp hai tuyến tính theo $(Y, DY)$.

Dọc theo một đường cong trơn $c$ trong bản đồ, $z(s) = (Y(c(s)), DY(c(s)))$ là nghiệm của một hệ tuyến tính $z' = M(s) z$. Nếu $z(0) = 0$, thì $z = 0$, theo tính duy nhất nghiệm. Mỗi điểm của một quả cầu bản đồ quanh $p$ đến được bằng một đoạn thẳng, nên $X = 0$ trên quả cầu đó. Do đó tập các điểm mà gần đó $X = 0$ là tập mở. Nó cũng đóng: tại một điểm giới hạn $q$, $X(q) = 0$ và $DX(q) = 0$ theo tính liên tục, và lập luận trên áp dụng được tại $q$. Vì $M$ liên thông, $X = 0$ trên $M$.

Vậy ánh xạ tuyến tính $X \mapsto (Y(p), DY(p))$ là đơn ánh trên các trường Killing. Phương trình nói rằng phần đối xứng của $DY(p)$ được xác định bởi $Y(p)$. Vậy ảnh nằm trong một không gian có số chiều $n + n(n - 1)/2 = n(n + 1)/2$.
:::

::: solution exr:tlie-compute
1. Phép thử `TestEllipseOnSphere` cho độ dài $6.3544750680$ bằng `Length` với $4096$ bước. Đường gấp khúc của ảnh với $200000$ cạnh có độ dài $6.3544750676$. Hai kết quả khớp nhau đến $4 \times 10^{-10}$, đúng như phải thế: độ dài của một đường cong trên $S^2$ không phụ thuộc vào bản đồ.
2. Trên $[0, 1]$, công thức Simpson với $n = 4$, $8$, $16$ và $32$ có các sai số $-9.822 \times 10^{-5}$, $-6.917 \times 10^{-6}$, $-4.316 \times 10^{-7}$ và $-2.696 \times 10^{-8}$. Mỗi lần tăng gấp đôi chia sai số cho khoảng $16$, nên phương pháp có bậc $4$. Đường gấp khúc với $100$, $200$ và $400$ cạnh có các sai số $-1.843 \times 10^{-3}$, $-4.609 \times 10^{-4}$ và $-1.152 \times 10^{-4}$, giảm theo hệ số $4$. Một dây cung ngắn hơn cung của nó một lượng cỡ lập phương độ dài của nó, nên sai số là $O(n^{-2})$. Trên cả chu kỳ, công thức Simpson hội tụ nhanh hơn nhiều so với bậc $4$, vì hàm dưới dấu tích phân trơn và tuần hoàn. Đó là lý do phép thử dùng khoảng $[0, 1]$.
3. Với $L_x$, phần tử lớn nhất trên lưới là $2.8 \times 10^{-10}$ theo công thức và $1.9 \times 10^{-8}$ theo dòng. Đây là các sai số làm tròn, và $L_x$ là một trường Killing. Với trường co giãn, cả hai cách đều cho phần tử lớn nhất $8.000$, tại gốc tọa độ. Đây là giá trị của $8(1 - u^2 - v^2)/D^3$ tại $0$, và trường co giãn không phải là một trường Killing.
:::

::: solution exr:tlie-lean
Định nghĩa tích trong mới là $2 \cdot g$, và kiểm tra năm trường của cấu trúc.

```lean
example {B : Type*} [TopologicalSpace B] {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]
    {E : B → Type*} [TopologicalSpace (Bundle.TotalSpace F E)]
    [∀ b, TopologicalSpace (E b)] [∀ b, AddCommGroup (E b)] [∀ b, Module ℝ (E b)]
    [∀ b, IsTopologicalAddGroup (E b)] [∀ b, ContinuousConstSMul ℝ (E b)]
    [FiberBundle F E] [VectorBundle ℝ F E] (g : Bundle.RiemannianMetric E) :
    ∃ g' : Bundle.RiemannianMetric E, ∀ b (v w : E b), g'.inner b v w = 2 * g.inner b v w := by
  refine ⟨{ inner := fun b => (2 : ℝ) • g.inner b
            symm := fun b v w => by simp [g.symm b v w]
            pos := fun b v hv => by
              have := g.pos b v hv
              simp only [smul_apply, smul_eq_mul]
              positivity
            continuousAt := fun b => by
              simpa [smul_apply, smul_eq_mul] using
                (g.continuousAt b).const_mul (2 : ℝ)
            isVonNBounded := fun b => by
              refine (g.isVonNBounded b).subset ?_
              intro v hv
              simp only [Set.mem_ofPred_eq, smul_apply, smul_eq_mul] at hv ⊢
              by_contra h
              push Not at h
              linarith }, ?_⟩
  intro b v w
  simp
```

Các trường `symm` và `pos` là tính đối xứng và tính dương của mêtric. `continuousAt` đòi hỏi $v \mapsto 2g(v, v)$ liên tục tại $0$. `isVonNBounded` đòi hỏi quả cầu đơn vị của tích trong mới bị chặn trong tôpô của thớ. Quả cầu đó nằm trong quả cầu đơn vị của $g$, vì $2g(v, v) < 1$ kéo theo $g(v, v) < 1$.
:::
