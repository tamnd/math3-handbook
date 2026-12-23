---
title: Lời giải
source: content/G4-manifolds/02-tangent-spaces/solutions.md
source_hash: "3832ba18"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tgt-smooth-maps
1. Ở đây $\varphi_S^{-1}(\mathbf{u}) = (2\mathbf{u}, 1 - s)/(1 + s)$, nên $h \circ \varphi_S^{-1}(\mathbf{u}) = (1 - s)/(1 + s)$. Gradient của nó là $-4\mathbf{u}/(1 + s)^2$, chỉ bằng không tại $\mathbf{u} = \mathbf{0}$, tức là cực bắc. Bản đồ $\varphi_N$ cho cực nam là điểm thứ hai như vậy.
2. Có. Biểu diễn địa phương là $s \mapsto \psi\big( 2\psi^{-1}(s) \big) = (2s^{1/3})^3 = 8s$, một hàm trơn.
3. Theo @def:smf-real-projective-space, $\mathbb{R}P^2$ có tôpô của không gian quỹ đạo $S^2/\{ \pm 1 \}$. Ánh xạ $S^2 \to \mathbb{R}P^2$ là ánh xạ quỹ đạo, liên tục theo định nghĩa của tôpô thương.
:::

::: answer chk:tgt-velocities
1. Gradient của $x^2 + y^2$ tại $(0, 1)$ là $(0, 2)$, nên không gian tiếp xúc là hạt nhân của nó, tức là đường thẳng gồm các vectơ $(a, 0)$. Đường cong $t \mapsto (\sin 3t, \cos 3t)$ có vận tốc $(3, 0)$ tại $t = 0$.
2. Gradient của $xy$ là $(y, x, 0)$, bằng $\mathbf{0}$ tại $\mathbf{p}$, nên $D_{\mathbf{v}} f(\mathbf{p}) = 0$. Gradient của $xyz$ là $(yz, xz, xy)$, cũng bằng $\mathbf{0}$ tại $\mathbf{p}$, nên câu trả lời vẫn là $0$.
3. Đường cong là $\cos t \, \mathbf{p} + \sin t \, \mathbf{v}$, nên đạo hàm cấp hai của nó là $-\cos t \, \mathbf{p} - \sin t \, \mathbf{v}$. Tại $t = 0$ nó bằng $-\mathbf{p}$, hướng về tâm mặt cầu.
:::

::: answer chk:tgt-derivations
1. Chỉ ánh xạ thứ nhất. Ánh xạ thứ hai biến hằng số $1$ thành $1$, trái với @prop:tgt-constants. Với ánh xạ thứ ba, lấy $f = x$ và $g = y$: khi đó $\partial_1 \partial_2 (xy)(\mathbf{0}) = 1$, còn $f(\mathbf{0}) v(g) + g(\mathbf{0}) v(f) = 0$.
2. Theo @thm:tgt-basis, $v = 2 \, \partial/\partial x|_{\mathbf{0}} - \partial/\partial y|_{\mathbf{0}}$. Các đạo hàm riêng của $e^x \cos y$ tại $\mathbf{0}$ là $1$ và $0$. Vậy $v(e^x \cos y) = 2$.
3. Viết $h = x - 1$ và $k = y - 1$. Công thức trong chứng minh cho $g_1 = \int_0^1 2(1 + th)(1 + tk) \, dt = 2 + h + k + 2hk/3$ và $g_2 = \int_0^1 (1 + th)^2 \, dt = 1 + h + h^2/3$. Phân tích $x^2 y - 1 = (x - 1)(x + 1)y + (y - 1)$ cho một câu trả lời thứ hai, $g_1 = (x + 1)y$ và $g_2 = 1$. Cả hai cặp đều có $g_1(\mathbf{a}) = 2$ và $g_2(\mathbf{a}) = 1$.
:::

::: answer chk:tgt-differential
1. Ma trận Jacobi của $F$ là $\begin{pmatrix} 2x & -2y \\ 2y & 2x \end{pmatrix}$, bằng $\begin{pmatrix} 2 & -2 \\ 2 & 2 \end{pmatrix}$ tại $(1, 1)$. Cột thứ nhất của nó cho $dF_{(1, 1)}(\partial/\partial x) = 2 \, \partial/\partial x + 2 \, \partial/\partial y$ tại $F(1, 1) = (0, 2)$.
2. Theo @eq:tgt-change-basis với $r = \sqrt{x^2 + y^2}$ và $\theta$ là góc, $\partial r/\partial x = \cos\theta$ và $\partial\theta/\partial x = -\sin\theta/r$. Vậy $\partial/\partial x = \cos\theta \, \partial/\partial r - (\sin\theta/r) \, \partial/\partial\theta$.
3. Đường cong là $\gamma(t) = (2t, 0, t^2 - 1)/(t^2 + 1)$, với $\gamma(0) = (0, 0, -1)$, tức là cực nam. Đạo hàm của nó tại $0$ là $(2, 0, 0)$.
:::

::: answer chk:tgt-tangent-bundle
1. Cho $\tau(x, y) = (r, \theta)$ là ánh xạ chuyển từ bản đồ Descartes sang bản đồ cực. Tại $(x, y) = (2, 0)$, $D\tau = \begin{pmatrix} x/r & y/r \\ -y/r^2 & x/r^2 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1/2 \end{pmatrix}$. Vậy @eq:tgt-bundle-transition biến $(2, 0, v^1, v^2)$ thành $(2, 0, v^1, v^2/2)$.
2. Có. Trong một bản đồ của $M$ và bản đồ tự nhiên tương ứng của $TM$, lát cắt không có biểu diễn địa phương $\mathbf{x} \mapsto (\mathbf{x}, \mathbf{0})$, một ánh xạ trơn.
3. $TM$ có số chiều $2n$, nên $T(TM)$ có số chiều $4n$.
:::

::: answer chk:tgt-inverse
1. Định thức Jacobi là $e^{2x} > 0$, nên $F$ là một vi phôi địa phương tại mọi điểm của $\mathbb{R}^2$ theo @thm:tgt-inverse-function. Nó không là đơn ánh, vì $F(x, y + 2\pi) = F(x, y)$. Vậy nó không phải là một vi phôi lên ảnh $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$ của nó.
2. Trong một bản đồ góc ở nguồn và một bản đồ góc thích hợp ở đích, ánh xạ là $\theta \mapsto 2\theta$, với đạo hàm $2 \ne 0$. Vậy nó là một vi phôi địa phương. Mỗi điểm $e^{i\alpha}$ có hai nghịch ảnh $e^{i\alpha/2}$ và $-e^{i\alpha/2}$.
3. Một phép đồng phôi có thể không có đạo hàm tại bất kỳ điểm nào, nên quy tắc dây chuyền không nói gì về nó. Khẳng định cho phép đồng phôi là định lý bất biến của số chiều của Brouwer [@brouwer1911b], và chứng minh của nó cần tôpô đại số.
:::

::: answer chk:tgt-cotangent
1. $df = 2xy \, dx + x^2 \, dy$, nên $df_{(1, 2)} = 4 \, dx + dy$. Tại $\mathbf{v} = (1, -1)$ nó cho $4 - 1 = 3$.
2. Từ $x = r\cos\theta$ và @eq:tgt-covector-change, $dx = \cos\theta \, dr - r\sin\theta \, d\theta$.
3. $SO(3)$ có số chiều $3$, nên $T^*_pSO(3)$ có số chiều $3$. $T^*S^2$ có số chiều $4$, nên mỗi không gian đối tiếp xúc của nó có số chiều $4$.
:::

::: answer chk:tgt-link-g3
1. Điểm $(1, 0, 0)$ có $u = v = 0$. Các đạo hàm riêng là $\mathbf{x}_u = (-\sin u\cos v, \cos u\cos v, 0) = (0, 1, 0)$ và $\mathbf{x}_v = (-\cos u\sin v, -\sin u\sin v, \cos v) = (0, 0, 1)$. Đây là $d\iota(\partial/\partial u)$ và $d\iota(\partial/\partial v)$.
2. Phép quay là ánh xạ tuyến tính $(x, y, z) \mapsto (-y, x, z)$, nên vi phân của nó tại $\mathbf{p}$ là chính ánh xạ tuyến tính đó trên mặt phẳng $\mathbf{p}^\perp$, tức là mặt phẳng $yz$. Nó biến mặt phẳng này lên mặt phẳng $xz$, là mặt phẳng tiếp xúc tại $(0, 1, 0)$, với $\mathbf{e}_2 \mapsto -\mathbf{e}_1$ và $\mathbf{e}_3 \mapsto \mathbf{e}_3$.
:::

## Bài tập

::: solution exr:tgt-height-south
Trong bản đồ $\varphi_S$, $\hat{h}(\mathbf{u}) = (1 - s)/(1 + s)$ với $s = \lVert \mathbf{u} \rVert^2$. Vậy
$$ \frac{\partial \hat{h}}{\partial u^i} = \frac{-2u^i (1 + s) - 2u^i (1 - s)}{(1 + s)^2} = -\frac{4u^i}{(1 + s)^2} . $$
Theo @eq:tgt-differential-coordinates, ma trận của $dh_p$ là hàng $-4(u^1, u^2)/(1 + s)^2$. Nó chỉ bằng không tại $\mathbf{u} = \mathbf{0}$, tức là cực bắc. Trên trục $u^1$, $\lvert dh_p(\partial/\partial u^1|_p) \rvert = 4\lvert u \rvert/(1 + u^2)^2$. Đạo hàm của $u/(1 + u^2)^2$ là $(1 - 3u^2)/(1 + u^2)^3$, nên giá trị lớn nhất đạt tại $u = \pm 1/\sqrt{3}$. Giá trị đó là $3\sqrt{3}/4$, tại các điểm $(\pm\sqrt{3}/2, 0, 1/2)$ có vĩ độ $\pi/6$.
:::

::: solution exr:tgt-spherical
Các vectơ tọa độ là các cột của ma trận Jacobi của $(\rho, \theta, \phi) \mapsto (x, y, z)$, theo @eq:tgt-change-basis:
$$ \frac{\partial}{\partial\rho} = \cos\phi\cos\theta \, \frac{\partial}{\partial x} + \cos\phi\sin\theta \, \frac{\partial}{\partial y} + \sin\phi \, \frac{\partial}{\partial z} , \qquad \frac{\partial}{\partial\theta} = -\rho\cos\phi\sin\theta \, \frac{\partial}{\partial x} + \rho\cos\phi\cos\theta \, \frac{\partial}{\partial y} , $$
$$ \frac{\partial}{\partial\phi} = -\rho\sin\phi\cos\theta \, \frac{\partial}{\partial x} - \rho\sin\phi\sin\theta \, \frac{\partial}{\partial y} + \rho\cos\phi \, \frac{\partial}{\partial z} . $$
Xem các thành phần như vectơ của $\mathbb{R}^3$, các tích vô hướng là $-\rho\cos^2\phi \sin\theta\cos\theta + \rho\cos^2\phi\sin\theta\cos\theta = 0$, rồi $-\rho\sin\phi\cos\phi(\cos^2\theta + \sin^2\theta) + \rho\sin\phi\cos\phi = 0$, và $\rho^2\cos\phi\sin\phi(\sin\theta\cos\theta - \sin\theta\cos\theta) = 0$. Bình phương các độ dài là $1$, $\rho^2\cos^2\phi$ và $\rho^2$.
:::

::: solution exr:tgt-powers
Với $k = 1$, công thức là $v(f) = v(f)$. Nếu nó đúng với $k - 1$ thì @eq:tgt-leibniz cho
$$ v(f^k) = v(f \cdot f^{k-1}) = f(p) \, (k - 1) f(p)^{k-2} v(f) + f(p)^{k-1} v(f) = k f(p)^{k-1} v(f) . $$
Nếu $f(p) \ne 0$ thì $f \ne 0$ trên một tập mở $U \ni p$, và $1/f$ trơn trên $U$. Theo @prop:tgt-local và @prop:tgt-open-subset, $v$ tác động lên các hàm trơn trên $U$. Từ $f \cdot (1/f) = 1$ trên $U$ và @prop:tgt-constants, $0 = f(p) \, v(1/f) + v(f)/f(p)$. Vậy $v(1/f) = -v(f)/f(p)^2$.
:::

::: solution exr:tgt-equator
Trên xích đạo $z = 0$, nên $\varphi_N(\gamma(t)) = (\cos t, \sin t)/(1 - 0) = (\cos t, \sin t)$. Đạo hàm của nó cho
$$ \gamma'(t) = -\sin t \, \frac{\partial}{\partial u^1}\Big|_{\gamma(t)} + \cos t \, \frac{\partial}{\partial u^2}\Big|_{\gamma(t)} . $$
Bản đồ ngược là $\varphi_N^{-1}(\mathbf{u}) = (2\mathbf{u}, s - 1)/(s + 1)$. Tại một điểm có $s = 1$, các đạo hàm riêng của nó cho ma trận với các hàng $(1 - (u^1)^2, \, -u^1 u^2)$, $(-u^1 u^2, \, 1 - (u^2)^2)$ và $(u^1, u^2)$. Vậy $d\iota(\mathbf{w}) = \big( \mathbf{w} - (\mathbf{u} \cdot \mathbf{w})\mathbf{u}, \, \mathbf{u} \cdot \mathbf{w} \big)$. Với $\mathbf{u} = (\cos t, \sin t)$ và $\mathbf{w} = (-\sin t, \cos t)$, ta có $\mathbf{u} \cdot \mathbf{w} = 0$, và $d\iota\big( \gamma'(t) \big) = (-\sin t, \cos t, 0)$. Đây là đạo hàm của $\iota \circ \gamma$, đúng như @prop:tgt-level-set nói.
:::

::: solution exr:tgt-antipodal
Ánh xạ $a$ biến $\varphi_N^{-1}(\mathbf{u}) = (2\mathbf{u}, s - 1)/(s + 1)$ thành $(-2\mathbf{u}, 1 - s)/(s + 1)$. Điểm này có $1 + z = 2/(1 + s)$, và $\varphi_S(x, y, z) = (x, y)/(1 + z)$. Vậy $\varphi_S \circ a \circ \varphi_N^{-1}(\mathbf{u}) = -\mathbf{u}$. Ma trận của $da_p$ trong các bản đồ này là $-I$, với định thức $1$. Ánh xạ $a$ là thu hẹp của ánh xạ tuyến tính $-I$ của $\mathbb{R}^3$. Vậy $da_{\mathbf{p}}$ là $\mathbf{v} \mapsto -\mathbf{v}$, từ $\mathbf{p}^\perp$ lên $(-\mathbf{p})^\perp = \mathbf{p}^\perp$. Chương 9 cho thấy $a$ đảo định hướng của $S^2$; định thức $1$ ở đây đến từ hai bản đồ, vốn có định hướng ngược nhau.
:::

::: solution exr:tgt-odd-powers
Cho $F = \psi_l^{-1} \circ \psi_k \colon \mathbb{R}_k \to \mathbb{R}_l$, tức là ánh xạ $t \mapsto (t^k)^{1/l}$ với căn bậc lẻ thực. Biểu diễn địa phương của nó trong các bản đồ $\psi_k$ và $\psi_l$ là $\psi_l \circ F \circ \psi_k^{-1} = \mathrm{id}$, và của $F^{-1}$ cũng là ánh xạ đồng nhất. Vậy $F$ là một vi phôi. Ánh xạ đồng nhất $\mathbb{R}_k \to \mathbb{R}_l$ có biểu diễn địa phương $s \mapsto (s^{1/k})^l = s^{l/k}$. Nếu $k$ chia hết $l$, đây là lũy thừa $s^m$ với $m = l/k$, một hàm trơn. Nếu $l$ chia hết $k$ và $l < k$, nó là $s^{1/m}$ với số nguyên lẻ $m = k/l > 1$, không có đạo hàm tại $0$. Vậy trong trường hợp thứ hai, ánh xạ đồng nhất chỉ trơn khi $k = l$.
:::

::: solution exr:tgt-rp1
Trên $(-\pi/2, \pi/2)$, bản đồ góc là ánh xạ ngược của $\theta \mapsto (\cos\theta, \sin\theta)$, lên các điểm có $x > 0$. Khi đó $\pi(\cos\theta, \sin\theta) = [\cos\theta : \sin\theta]$ có tọa độ afin $\sin\theta/\cos\theta = \tan\theta$. Đạo hàm của nó là $\sec^2\theta \ge 1$, nên $\pi$ là một vi phôi địa phương tại mỗi điểm có $x > 0$. Trên $(\pi/2, 3\pi/2)$, biểu diễn lại là $\tan$, với các điểm có $x < 0$. Tại $(0, \pm 1)$, dùng bản đồ góc trên $(0, \pi)$ hoặc $(\pi, 2\pi)$ và bản đồ $[x : y] \mapsto x/y$. Biểu diễn là $\cot$, với đạo hàm $-\csc^2\theta \ne 0$. Theo @exr:smf-rp1, ánh xạ $Q$ của Chương 1 biến $[\cos\theta : \sin\theta]$ thành $(\cos 2\theta, \sin 2\theta)$. Vậy $Q \circ \pi$ là ánh xạ $z \mapsto z^2$ của $S^1$ trong ký hiệu số phức.
:::

::: solution exr:tgt-circle-bundle
1. Với $\mathbf{p} = (\cos\theta, \sin\theta)$, một vectơ $\mathbf{v}$ trực giao với $\mathbf{p}$ khi và chỉ khi $\mathbf{v} = t(-\sin\theta, \cos\theta)$, và khi đó $t = -p^2 v^1 + p^1 v^2$. Vậy $\chi$ là một song ánh lên $\theta(W) \times \mathbb{R}$, với ánh xạ ngược $(\theta, t) \mapsto \big( (\cos\theta, \sin\theta), \, t(-\sin\theta, \cos\theta) \big)$. Ánh xạ ngược này trơn khi xem là ánh xạ vào $\mathbb{R}^4$. Một hàm góc trơn trên nón mở trên $W$ trong $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$, nên $\chi$ là thu hẹp của một ánh xạ trơn trên một tập mở của $\mathbb{R}^4$. Do đó mỗi $\chi$ là một phép đồng phôi, các bản đồ phủ $E$, và $E$ Hausdorff và đếm được thứ hai vì là tập con của $\mathbb{R}^4$. Theo @lem:smf-ambient-charts, hai bản đồ bất kỳ trong số này tương thích trơn.
2. Trong bản đồ tự nhiên của bản đồ góc, một điểm của $TS^1$ là $(\theta, a)$, tức là vectơ $a \, \partial/\partial\theta$. Ảnh của nó qua ánh xạ thứ nhất là $\big( \mathbf{p}, a(-\sin\theta, \cos\theta) \big)$, mà bản đồ $\chi$ cho $(\theta, a)$. Vậy biểu diễn địa phương là ánh xạ đồng nhất, và ánh xạ là một vi phôi. Ánh xạ thứ hai có biểu diễn $(\theta, t) \mapsto (\theta, t)$ trong bản đồ góc và $\chi$, nên nó cũng là một vi phôi.
:::

::: solution exr:tgt-column-e1
Với $\mathbf{w}$ nhỏ, $c^{-1}(\mathbf{w}) = I - 2\hat{\mathbf{w}} + O(\lVert \mathbf{w} \rVert^2)$, như trong @ex:tgt-column-differential. Vì $\hat{\mathbf{w}}\mathbf{e}_1 = \mathbf{w} \times \mathbf{e}_1 = (0, w^3, -w^2)$, biểu diễn địa phương là
$$ \mathbf{w} \mapsto (y, z) = (-2w^3, \, 2w^2) + O(\lVert \mathbf{w} \rVert^2) . $$
Vậy ma trận của $dG_I$ là $\begin{pmatrix} 0 & 0 & -2 \\ 0 & 2 & 0 \end{pmatrix}$. Nó có hạng $2$, và hạt nhân của nó được sinh bởi $\partial/\partial w^1|_I$. Đây là các vận tốc tại $I$ của các phép quay quanh trục $x$, là những phép quay giữ cố định $\mathbf{e}_1$.
:::

::: solution exr:tgt-integral
$L(f) = f(1) - f(0)$ theo định lý cơ bản của giải tích, nên $L$ tuyến tính. Giả sử $L$ là một đạo hàm tại $p$. Với $f = g = x$, @eq:tgt-leibniz cho $L(x^2) = 1 = 2p \cdot L(x) = 2p$, nên $p = 1/2$. Với $f = x$ và $g = x^2$, nó cho $L(x^3) = 1 = p \cdot L(x^2) + p^2 L(x) = 1/2 + 1/4$, mâu thuẫn.

Bây giờ cho $v$ là một đạo hàm tại $p$ và tại $q$, với $p \ne q$. Với mỗi $f$, các quy tắc Leibniz với $g = f$ cho $2f(p) v(f) = v(f^2) = 2f(q) v(f)$. Vậy $v(f) = 0$ khi $f(p) \ne f(q)$. Nói riêng $v(x) = 0$. Nếu $f(p) = f(q)$ thì $f + x$ nhận các giá trị khác nhau tại $p$ và $q$, nên $v(f) = v(f + x) - v(x) = 0$.
:::

::: solution exr:tgt-dtheta
Tại $\mathbf{p} = (\cos\theta, \sin\theta)$, $\omega_{\mathbf{p}}(\mathbf{v}) = -p^2 v^1 + p^1 v^2$ là một dạng tuyến tính trên $\mathbb{R}^2$. Ánh xạ $\omega_{\mathbf{p}} \circ d\iota_p$ là một dạng tuyến tính trên $T_pS^1$, chính là đối vectơ trong đề bài. Theo @ex:tgt-circle-bundle, $d\iota(\partial_\theta|_p) = (-\sin\theta, \cos\theta)$, nên $\omega_p(\partial_\theta|_p) = \sin^2\theta + \cos^2\theta = 1$. Với một bản đồ góc $\theta$, ta cũng có $d\theta_p(\partial_\theta|_p) = 1$, và $T^*_pS^1$ có số chiều $1$. Vậy $\omega_p = d\theta_p$ với mọi bản đồ góc tại $p$. Trong bản đồ tự nhiên của một bản đồ góc, ánh xạ $S^1 \times \mathbb{R} \to T^*S^1$, $(p, t) \mapsto (p, t\omega_p)$, có biểu diễn $(\theta, t) \mapsto (\theta, t)$. Vậy nó là một vi phôi. Trường đối vectơ $\omega$ xác định trên toàn $S^1$, nhưng không có hàm $\theta$ nào như vậy, và Chương 10 nói chính xác điều này.
:::

::: solution exr:tgt-hadamard-star
1. Với $\mathbf{x} \in U$, đoạn thẳng $\mathbf{a} + t(\mathbf{x} - \mathbf{a})$, $0 \le t \le 1$, nằm trong $U$. Đặt
$$ g_i(\mathbf{x}) = \int_0^1 \frac{\partial f}{\partial x^i}\big( \mathbf{a} + t(\mathbf{x} - \mathbf{a}) \big) \, dt . $$
Hàm dưới dấu tích phân trơn theo $(t, \mathbf{x})$, nên $g_i$ trơn theo @lem:tech-differentiate-under, và $g_i(\mathbf{a}) = \partial f/\partial x^i(\mathbf{a})$. Theo định lý cơ bản của giải tích và quy tắc dây chuyền, $f(\mathbf{x}) - f(\mathbf{a}) = \int_0^1 \frac{d}{dt} f\big( \mathbf{a} + t(\mathbf{x} - \mathbf{a}) \big) \, dt = \sum_i (x^i - a^i) g_i(\mathbf{x})$.
2. Với $n = 1$ và $x \ne a$, $g(x) = (f(x) - f(a))/(x - a)$ là bắt buộc, và $g(a)$ bị buộc bởi tính liên tục. Với $f(x, y) = xy$, cả $(g_1, g_2) = (y, 0)$ và $(g_1, g_2) = (0, x)$ đều được. Tích phân của phần 1 cho một cặp thứ ba, $(y/2, x/2)$.
3. Nếu $x\lvert x \rvert = x g(x)$ thì $g(x) = \lvert x \rvert$ với $x \ne 0$, và tính liên tục cho $g(0) = 0$. Vậy $g = \lvert x \rvert$, không có đạo hàm tại $0$. Hàm $f$ thuộc lớp $C^1$ nhưng không thuộc lớp $C^2$, nên bổ đề không áp dụng được.
:::

::: solution exr:tgt-curve-classes
1. Cho $\psi$ là một bản đồ thứ hai tại $p$, và $\tau = \psi \circ \varphi^{-1}$ gần $\varphi(p)$. Theo quy tắc dây chuyền trong $\mathbb{R}^n$, $(\psi \circ \gamma)'(0) = D\tau\big( \varphi(p) \big) (\varphi \circ \gamma)'(0)$, và tương tự cho $\sigma$. Vậy các đạo hàm bằng nhau trong $\varphi$ cho các đạo hàm bằng nhau trong $\psi$.
2. Theo @prop:tgt-velocity-derivation, các thành phần của $\gamma'(0)$ trong cơ sở $\partial/\partial x^i|_p$ là các phần tử của $(\varphi \circ \gamma)'(0)$. Vậy các đường cong tương đương có cùng vận tốc, và ánh xạ được xác định tốt. Nó là đơn ánh vì cùng lý do đó. Với $v = \sum_i v^i \, \partial/\partial x^i|_p$, đường cong $\gamma(t) = \varphi^{-1}\big( \varphi(p) + t\mathbf{v} \big)$, với $\lvert t \rvert$ nhỏ, có vận tốc $v$. Vậy ánh xạ là toàn ánh.
3. Trong bản đồ $\varphi$, tổng là lớp của đường cong $t \mapsto \varphi^{-1}\big( \varphi(\gamma(t)) + \varphi(\sigma(t)) - \varphi(p) \big)$, với $\lvert t \rvert$ nhỏ. Đạo hàm của nó trong bản đồ là tổng của hai đạo hàm.
:::

::: solution exr:tgt-product
Cho $(U, \varphi)$ và $(V, \psi)$ là các bản đồ tại $p$ và $q$. Khi đó $\varphi \times \psi$ là một bản đồ tại $(p, q)$ với các tọa độ $(x^1, \dots, x^m, y^1, \dots, y^n)$. Trong các bản đồ này, $\pi_1$ và $\pi_2$ có các biểu diễn $(\mathbf{x}, \mathbf{y}) \mapsto \mathbf{x}$ và $(\mathbf{x}, \mathbf{y}) \mapsto \mathbf{y}$. Ma trận Jacobi của chúng là $(I_m \ 0)$ và $(0 \ I_n)$. Vậy ánh xạ trong đề bài có ma trận đơn vị $I_{m+n}$ trong các cơ sở gồm các vectơ tọa độ, và nó là một đẳng cấu.

Với mặt xuyến, $T_{(p, q)}(S^1 \times S^1) \cong T_pS^1 \oplus T_qS^1$, với cơ sở $\partial_\theta|_p$, $\partial_\phi|_q$ của hai góc. Cùng phép tính trong bản đồ cho thấy $T(M \times N) \to TM \times TN$, $v \mapsto (d\pi_1(v), d\pi_2(v))$, có biểu diễn $(\mathbf{x}, \mathbf{y}, \mathbf{v}, \mathbf{w}) \mapsto (\mathbf{x}, \mathbf{v}, \mathbf{y}, \mathbf{w})$ trong các bản đồ tự nhiên. Vậy nó là một vi phôi. Cùng với @ex:tgt-circle-bundle, $T(S^1 \times S^1) \cong (S^1 \times \mathbb{R}) \times (S^1 \times \mathbb{R}) \cong S^1 \times S^1 \times \mathbb{R}^2$.
:::

::: solution exr:tgt-boundary-diffeo
Cho $p \in \operatorname{Int} M$, với một bản đồ $\varphi$ biến một lân cận của $p$ vào $\{ x^m > 0 \}$. Giả sử $F(p) \in \partial N$, với một bản đồ $\psi$ sao cho $\psi(F(p)) \in \partial\mathbb{H}^n$. Đặt $\tau = \psi \circ F \circ \varphi^{-1}$ gần $\varphi(p)$, và $\sigma = \varphi \circ F^{-1} \circ \psi^{-1}$ gần $\psi(F(p))$. Cả hai đều trơn, và $\sigma$ mở rộng được thành một ánh xạ trơn $\tilde{\sigma}$ trên một tập mở của $\mathbb{R}^n$. Từ $\tilde{\sigma} \circ \tau = \mathrm{id}$ và $\tau \circ \sigma = \mathrm{id}$, quy tắc dây chuyền cho $D\tilde{\sigma} \, D\tau = I_m$ và $D\tau \, D\tilde{\sigma} = I_n$ tại hai điểm. Vậy $m = n$ và $D\tau(\varphi(p))$ khả nghịch. Chứng minh phần 2 của @thm:tgt-invariance bây giờ áp dụng được từng chữ một. Ánh xạ $\tau$ biến một lân cận của $\varphi(p)$ lên một tập mở của $\mathbb{R}^n$ chứa một điểm của $\partial\mathbb{H}^n$, nhưng các giá trị của nó nằm trong $\mathbb{H}^n$.

Vậy $F(\operatorname{Int} M) \subseteq \operatorname{Int} N$, và cùng lập luận cho $F^{-1}$ cho $F^{-1}(\operatorname{Int} N) \subseteq \operatorname{Int} M$. Do đó $F(\operatorname{Int} M) = \operatorname{Int} N$. Theo @thm:tgt-invariance, $\partial M$ và $\partial N$ là các phần bù, nên $F(\partial M) = \partial N$. Theo @ex:smf-closed-ball, biên của $\bar B^n$ là $S^{n-1}$, nên mỗi vi phôi của $\bar B^n$ biến $S^{n-1}$ lên chính nó.
:::

::: solution exr:tgt-sphere-bundle
1. Theo @prop:tgt-level-set, $d\iota_p$ là đơn ánh, với ảnh $\mathbf{p}^\perp$. Vậy $\Phi$ biến thớ $T_pS^2$ một cách đơn ánh lên tập các $(\mathbf{p}, \mathbf{v}) \in E$, và $\Phi$ là một song ánh.
2. Bản đồ tự nhiên của $\varphi_N$, khi chuyển sang $E$, có ánh xạ ngược $(\mathbf{u}, \mathbf{w}) \mapsto \big( \varphi_N^{-1}(\mathbf{u}), \, D\varphi_N^{-1}(\mathbf{u}) \mathbf{w} \big)$, trơn khi xem là ánh xạ vào $\mathbb{R}^6$. Bản đồ $\varphi_N$ là thu hẹp của $\Phi_N(x, y, z) = (x, y)/(1 - z)$, trơn trên $z < 1$. Từ $\Phi_N \circ \varphi_N^{-1} = \mathrm{id}$, ta có $\mathbf{w} = D\Phi_N(\mathbf{p}) \mathbf{v}$. Vậy bản đồ đã chuyển là thu hẹp của $(\mathbf{p}, \mathbf{v}) \mapsto \big( \Phi_N(\mathbf{p}), D\Phi_N(\mathbf{p})\mathbf{v} \big)$, trơn trên $\{ z < 1 \} \times \mathbb{R}^3$. Bản đồ của $\varphi_S$ cũng như vậy, với $z$ thay bằng $-z$.
3. Ánh xạ chuyển là $\tau(\mathbf{u}) = \mathbf{u}/s$ với $s = \lVert \mathbf{u} \rVert^2$, theo @eq:smf-inversion. Các đạo hàm riêng của nó là $\partial(u^i/s)/\partial u^j = \delta_{ij}/s - 2u^i u^j/s^2$. Vậy @eq:tgt-bundle-transition trở thành
$$ (\mathbf{u}, \mathbf{v}) \mapsto \Big( \frac{\mathbf{u}}{s}, \ \frac{1}{s}\Big( \mathbf{v} - \frac{2(\mathbf{u} \cdot \mathbf{v})}{s} \mathbf{u} \Big) \Big) , \qquad \mathbf{u} \ne \mathbf{0} . $$
Phần vectơ là ảnh của $\mathbf{v}$ qua phép đối xứng qua đường thẳng trực giao với $\mathbf{u}$, nhân với $1/s$.
:::

::: solution exr:tgt-milnor
Milnor lấy các phân thớ mặt cầu $3$ chiều trên $S^4$ với nhóm $SO(4)$, được phân loại bởi các cặp số nguyên $(h, j)$. Khi $h + j = 1$, không gian toàn phần $M_k$, với $k = h - j$, mang một hàm trơn có đúng hai điểm tới hạn, cả hai đều không suy biến. Theo một định lý của Reeb, khi đó $M_k$ đồng phôi với $S^7$. Mỗi đa tạp trơn đóng $7$ chiều $M$ loại này là biên của một đa tạp trơn $8$ chiều $W$. Bất biến là $\lambda(M) \equiv 2p_1^2[W] - \sigma(W) \pmod 7$, trong đó $p_1$ là lớp Pontryagin thứ nhất và $\sigma$ là ký số. Định lý ký số của Hirzebruch cho thấy $\lambda$ không phụ thuộc vào $W$, và $\lambda(S^7) = 0$. Với $M_k$, ta được $\lambda(M_k) \equiv k^2 - 1 \pmod 7$. Vậy chẳng hạn $M_3$ đồng phôi với $S^7$ nhưng không vi phôi với nó.
:::

::: solution exr:tgt-kervaire
Kervaire dựng một đa tạp đóng $10$ chiều. Ông dán ống hai bản sao của phân thớ đĩa của phân thớ tiếp xúc của $S^5$, và được một đa tạp trơn có biên là một mặt cầu đồng luân $9$ chiều. Sau đó ông đóng nó lại bằng một nón trên biên. Kết quả có một phép tam giác phân tổ hợp, nhưng không có cấu trúc trơn nào, và thậm chí không tương đương đồng luân với một đa tạp trơn nào. Bất biến là $\Phi(M) \in \mathbb{Z}/2$, được định nghĩa cho mỗi đa tạp đóng $10$ chiều $4$-liên thông từ một dạng toàn phương trên $H^5(M; \mathbb{Z}/2)$. Đa tạp của ông có $\Phi = 1$. Bước cần đến tính trơn là chứng minh rằng $\Phi(M) = 0$ với mỗi đa tạp trơn như vậy. Nó dùng phân thớ tiếp xúc của $M$ và các lớp đặc trưng của nó, và một đa tạp tôpô không nhất thiết có phân thớ tiếp xúc theo nghĩa này.
:::

::: solution exr:tgt-compute
1. Với $c = 2/(s - 1)$ và $\partial s/\partial u^j = 2u^j$,
$$ \frac{\partial}{\partial u^j} \frac{2u^i}{s - 1} = \frac{2\delta_{ij}}{s - 1} - \frac{4u^i u^j}{(s - 1)^2} , $$
chính là ma trận đã nêu. Vì $\det(I - a\mathbf{u}\mathbf{u}^{\mathsf T}) = 1 - as$ với ma trận $2 \times 2$, định thức là $\frac{4}{(s - 1)^2}\big( 1 - \frac{2s}{s - 1} \big) = -\frac{4(s + 1)}{(s - 1)^3}$, tức là @eq:tgt-double-cover-det.
2. Phép kiểm thử `TestQuotient` so sánh hai thứ này tại $1000$ điểm ngẫu nhiên của $[-3, 3]^2$, với dung sai tương đối $10^{-5}$ cho các phần tử và $10^{-4}$ cho định thức. Tại $\mathbf{u} = (2, 0)$, $s = 4$ và định thức là $-20/27 \approx -0.740741$. Tại $\mathbf{u} = (0.5, 0)$, $s = 1/4$ và nó là $320/27 \approx 11.851852$. Các dấu ngược nhau đến từ hai bán cầu: $s > 1$ là bán cầu trên và $s < 1$ là bán cầu dưới.
3. Tại $\mathbf{u} = (2, 0)$, ma trận là $\frac{2}{3}\begin{pmatrix} 1 - 8/3 & 0 \\ 0 & 1 \end{pmatrix}$, nên $d\pi(\partial/\partial u^1)$ bằng $-10/9$ lần vectơ tọa độ thứ nhất của bản đồ $\varphi_3$. Phép kiểm thử kiểm tra điều này bằng `Pushforward`. Ánh xạ giao hoán với phép đối xứng $u^2 \mapsto -u^2$, phép này giữ cố định điểm $(2, 0)$ và vectơ $\mathbf{e}_1$. Vậy ảnh của $\mathbf{e}_1$ cũng được giữ cố định bởi phép đối xứng, và thành phần thứ hai của nó bằng $0$.
:::

::: solution exr:tgt-lean
Bổ đề `mfderiv_id` của Mathlib nói rằng vi phân của ánh xạ đồng nhất tại mỗi điểm là ánh xạ đồng nhất.

```lean
open Manifold in
example : mfderiv 𝓘(ℝ, ℝ) 𝓘(ℝ, ℝ) (id : ℝ → ℝ) 0 = ContinuousLinearMap.id ℝ ℝ :=
  mfderiv_id
```

Đây là trường hợp $F = \mathrm{id}$ của @thm:tgt-chain-rule. Trong Mathlib, không gian tiếp xúc của $\mathbb{R}$ tại $0$ chính là $\mathbb{R}$, nên hai vế có cùng kiểu.
:::
