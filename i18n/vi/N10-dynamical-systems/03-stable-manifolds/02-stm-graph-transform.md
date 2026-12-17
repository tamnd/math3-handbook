---
title: Biến đổi đồ thị
source: content/N10-dynamical-systems/03-stable-manifolds/02-stm-graph-transform.md
source_hash: "7c824c80"
translator: agent
reviewed_by: ""
---

Hadamard tìm ra đa tạp không ổn định bằng cách đẩy một mặt về phía trước [@hadamard1901]. Bắt đầu với một mặt bất kỳ trông giống $E^u$, một đồ thị trên $E^u$ có độ dốc nhỏ, và áp dụng $f$ lặp đi lặp lại. Các ảnh giãn ra dọc theo các hướng không ổn định và dẹt lại dọc theo các hướng ổn định, và chúng hội tụ tới đa tạp không ổn định (@fig:stm-graph-transform). Mục này biến hình ảnh đó thành một ánh xạ co.

## Bối cảnh

Như trong @sec:hgr-theorem, trước hết ta làm việc trên toàn bộ $\mathbb{R}^n$. Cho $A$ là một ánh xạ tuyến tính hyperbolic với phân tách $\mathbb{R}^n = E^s \oplus E^u$, cho $A_s$ và $A_u$ là các thu hẹp của nó lên $E^s$ và $E^u$, và cố định một chuẩn thích nghi với hằng số $\lambda < 1$ của @thm:hgr-adapted-norm, sao cho
$$ \lVert A_s v \rVert \le \lambda \lVert v \rVert , \qquad \lVert A_u v \rVert \ge \lambda^{-1} \lVert v \rVert , \qquad \lVert x \rVert = \max\big( \lVert x_s \rVert, \lVert x_u \rVert \big) . $$
Cho $F \colon \mathbb{R}^n \to \mathbb{R}^n$ bị chặn với $F(0) = 0$ và hằng số Lipschitz $\delta$, và cho $f = A + F$. Ta giả thiết
$$ \delta < \tfrac12 (1 - \lambda) \qquad \text{và} \qquad \delta \lVert A^{-1} \rVert < 1 . $$ {#eq:stm-small}
Theo @lem:hgr-perturbation-homeomorphism, điều kiện thứ hai làm cho $f$ là một phép đồng phôi của $\mathbb{R}^n$. Theo @prop:hgr-cutoff, một ánh xạ $C^1$ gần một điểm bất động hyperbolic tại $0$ trùng gần $0$ với một $f$ như vậy, với $\delta > 0$ bất kỳ ta muốn. Viết $f_s$ và $f_u$ cho các phần của $f$ trong $E^s$ và $E^u$.

## Nón

::: definition def:stm-cone (Nón)
Với $\gamma > 0$, *nón không ổn định* và *nón ổn định* có độ rộng $\gamma$ là
$$ C^u_\gamma = \{ v : \lVert v_s \rVert \le \gamma \lVert v_u \rVert \} , \qquad C^s_\gamma = \{ v : \lVert v_u \rVert \le \gamma \lVert v_s \rVert \} , $$
và $C^u = C^u_1$, $C^s = C^s_1$. Một nón $C$ là một **nón bất biến** của $f$ nếu $x - y \in C$ kéo theo $f(x) - f(y) \in C$.
:::

Nón $C^u$ là tập các vectơ có độ dài theo hướng không ổn định ít nhất bằng độ dài theo hướng ổn định. Nó không phải là một tập lồi, nhưng nó chứa $E^u$ và đối xứng qua $v \mapsto -v$. Phần bù của nó là tập các vectơ với $\lVert v_u \rVert < \lVert v_s \rVert$, tập này nằm trong $C^s$. Ánh xạ tuyến tính $A$ làm co phần ổn định của một vectơ và làm giãn phần không ổn định, nên nó biến $C^u$ vào nón hẹp hơn $C^u_{\lambda^2}$. Mệnh đề tiếp theo nói rằng một nhiễu nhỏ giữ lại phần lớn điều này.

::: proposition prop:stm-cone-invariant (Nón bất biến)
Giả thiết @eq:stm-small và cho $\mu = \lambda^{-1} - \delta$, sao cho $\mu > 1$ và $\lambda + \delta < 1$. Cho $x, y \in \mathbb{R}^n$, $v = x - y$ và $w = f(x) - f(y)$.

1. Nếu $v \in C^u$, thì $w \in C^u$ và $\lVert w_u \rVert \ge \mu \lVert v_u \rVert$.
2. Nếu $w \in C^s$, thì $v \in C^s$ và $\lVert w_s \rVert \le (\lambda + \delta) \lVert v_s \rVert$.
:::

::: proof
Cho $v \in C^u$, sao cho $\lVert v \rVert = \lVert v_u \rVert$. Vì $w = Av + F(x) - F(y)$ và $\lVert F(x) - F(y) \rVert \le \delta \lVert v \rVert$,
$$ \lVert w_s \rVert \le \lambda \lVert v_s \rVert + \delta \lVert v_u \rVert \le (\lambda + \delta) \lVert v_u \rVert , \qquad \lVert w_u \rVert \ge \lambda^{-1} \lVert v_u \rVert - \delta \lVert v_u \rVert = \mu \lVert v_u \rVert . $$ {#eq:stm-cone-bounds}
Bây giờ $2\delta < 1 - \lambda \le (1 - \lambda)(1 + \lambda)/\lambda = \lambda^{-1} - \lambda$, nên $\lambda + \delta < \mu$. Do đó $\lVert w_s \rVert < \lVert w_u \rVert$ trừ khi $v_u = 0$, và khi đó $v = 0$ và $w = 0$. Trong cả hai trường hợp, $w \in C^u$. Hơn nữa $\mu > 1$, vì $\delta < \frac12(1 - \lambda) < \lambda^{-1} - 1$, và $\lambda + \delta < 1$.

Với phần 2, giả sử $v \notin C^s$, tức là $\lVert v_u \rVert > \lVert v_s \rVert$. Khi đó $v \in C^u$ và $v_u \ne 0$, nên @eq:stm-cone-bounds cho $\lVert w_s \rVert \le (\lambda + \delta) \lVert v_u \rVert < \mu \lVert v_u \rVert \le \lVert w_u \rVert$, và $w \notin C^s$. Vậy $w \in C^s$ buộc $v \in C^s$. Khi đó $\lVert v \rVert = \lVert v_s \rVert$ và $\lVert w_s \rVert \le \lambda \lVert v_s \rVert + \delta \lVert v_s \rVert$.
:::

Phần 1 nói rằng $C^u$ là một nón bất biến và các hiệu trong nó tăng theo hệ số $\mu$. Phần 2 nói rằng các hiệu có ảnh nằm trong $C^s$ co lại theo hệ số $\lambda + \delta$, nên khi đi ngược lại, chúng tăng (@fig:stm-cones).

::: figure fig:stm-cones {fig=n10-stm-cones panels=2 width=1.0}
Các nón với $A = \operatorname{diag}(\frac12, 2)$, với $E^s$ nằm ngang và $E^u$ thẳng đứng, và chuẩn cực đại. (a) Nón không ổn định $C^u$ (nhạt) và các ảnh của nó dưới mười hai ma trận $A + E$ với $\lVert E \rVert \le 0.2$ (đậm, với các cạnh vẽ mảnh), tất cả đều nằm trong nón $C^u_{0.39}$ (nét đứt). (b) Nón ổn định $C^s$ và các ảnh của nó dưới các nghịch đảo của cùng các ma trận đó, tất cả đều nằm trong $C^s_{0.45}$ (nét đứt).
:::

## Biến đổi đồ thị

Cho $\Sigma$ là tập các ánh xạ bị chặn $\sigma \colon E^u \to E^s$ với $\sigma(0) = 0$ và $\lVert \sigma(a) - \sigma(b) \rVert \le \lVert a - b \rVert$ với mọi $a, b$, với khoảng cách $d(\sigma, \tau) = \sup_a \lVert \sigma(a) - \tau(a) \rVert$. Một giới hạn đều của các ánh xạ trong $\Sigma$ nằm trong $\Sigma$, nên $\Sigma$ là một tập con đóng của không gian Banach các ánh xạ liên tục bị chặn (@thm:nsp-ck-banach) và là đầy đủ. Đồ thị của $\sigma$ là tập $\{ a + \sigma(a) : a \in E^u \}$. Hiệu của hai điểm của nó là $(a - b) + (\sigma(a) - \sigma(b))$, vectơ này nằm trong $C^u$.

::: lemma lem:stm-graph-image (Ảnh của một đồ thị)
Giả thiết @eq:stm-small, và cho $\sigma \in \Sigma$. Ánh xạ $g(a) = f_u(a + \sigma(a))$ là một song ánh của $E^u$ với $\lVert g(a) - g(b) \rVert \ge \mu \lVert a - b \rVert$, và $f$ biến đồ thị của $\sigma$ lên đồ thị của
$$ \Gamma \sigma = f_s \circ (I + \sigma) \circ g^{-1} , $$ {#eq:stm-graph-transform}
ánh xạ này lại nằm trong $\Sigma$.
:::

::: proof
Các điểm $a + \sigma(a)$ và $b + \sigma(b)$ sai khác nhau một vectơ của $C^u$ có phần không ổn định $a - b$, nên phần 1 của @prop:stm-cone-invariant cho $\lVert g(a) - g(b) \rVert \ge \mu \lVert a - b \rVert$, và $g$ là đơn ánh. Để giải $g(a) = c$ với một $c \in E^u$ cho trước, viết nó thành $a = A_u^{-1} \big( c - F_u(a + \sigma(a)) \big)$. Vế phải là một ánh xạ co theo $a$ với hằng số $\lambda \delta < 1$, nên nó có nghiệm theo @thm:cmap-banach, và $g$ là toàn ánh. Một điểm của $f(\text{đồ thị } \sigma)$ là $f(a + \sigma(a)) = g(a) + f_s(a + \sigma(a))$, nên với $c = g(a)$ nó là $c + \Gamma\sigma(c)$, và $f(\text{đồ thị } \sigma)$ là đồ thị của $\Gamma\sigma$.

Hai điểm của đồ thị này sai khác nhau một vectơ của $C^u$, theo phần 1 của @prop:stm-cone-invariant, nên $\Gamma\sigma$ có hằng số Lipschitz $1$. Vì $f(0) = 0$, ta có $g(0) = 0$ và $\Gamma\sigma(0) = f_s(0) = 0$. Cuối cùng $\lVert \Gamma\sigma(c) \rVert \le \lambda \sup \lVert \sigma \rVert + \sup \lVert F \rVert$, nên $\Gamma\sigma$ bị chặn.
:::

::: definition def:stm-graph-transform (Biến đổi đồ thị)
Ánh xạ $\Gamma \colon \Sigma \to \Sigma$ của @eq:stm-graph-transform, ánh xạ biến $\sigma$ thành ánh xạ có đồ thị là ảnh dưới $f$ của đồ thị của $\sigma$, là **biến đổi đồ thị** của $f$.
:::

## Đa tạp không ổn định

::: theorem thm:stm-unstable-manifold (Định lý đa tạp không ổn định)
Cho $p$ là một điểm bất động hyperbolic của vi phôi $C^1$ $f$, cho $A = Df(p)$, và lấy chuẩn thích nghi của $A$. Có một $r > 0$, một $\mu > 1$ và một ánh xạ $\sigma \colon \{ a \in E^u : \lVert a \rVert \le r \} \to E^s$ với $\sigma(0) = 0$ và hằng số Lipschitz $1$ sao cho, với quả cầu $B_r = \{ x : \lVert x - p \rVert \le r \}$,
$$ W^u_{B_r}(p) = \{ p + a + \sigma(a) : \lVert a \rVert \le r \} , $$ {#eq:stm-local-graph}
và $\lVert f^{-k}(x) - p \rVert \le \mu^{-k} \lVert x - p \rVert$ với mọi $x \in W^u_{B_r}(p)$ và $k \ge 0$. Tập ổn định địa phương $W^s_{B_r}(p)$ theo cùng cách là đồ thị của một ánh xạ từ quả cầu bán kính $r$ trong $E^s$ vào $E^u$, trên đó $\lVert f^k(x) - p \rVert \le \mu^{-k} \lVert x - p \rVert$.
:::

Trước hết ta chứng minh một dạng toàn cục cho $f = A + F$.

::: proposition prop:stm-global-graph (Đồ thị toàn cục)
Giả thiết @eq:stm-small. Biến đổi đồ thị là một ánh xạ co của $\Sigma$ với hằng số $\lambda + 2\delta < 1$. Điểm bất động $\sigma^*$ của nó có một đồ thị $W$ với $f(W) = W$, và $W$ là tập các điểm $x$ có quỹ đạo lùi $(f^{-k}(x))_{k \ge 0}$ bị chặn. Với $x \in W$, $\lVert f^{-k}(x) \rVert \le \mu^{-k} \lVert x \rVert$.
:::

::: proof
Cho $\sigma, \tau \in \Sigma$ với $d(\sigma, \tau) = d$, và cho $c \in E^u$. Cho $a = g^{-1}(c)$ với ánh xạ $g$ của $\sigma$, sao cho $x = a + \sigma(a)$ có $f(x) = c + \Gamma\sigma(c)$. Cho $z = a + \tau(a)$, điểm của đồ thị của $\tau$ trên cùng $a$ đó, và viết $f(z) = c' + \Gamma\tau(c')$. Hiệu $x - z = \sigma(a) - \tau(a)$ nằm trong $E^s$ và có chuẩn không quá $d$, nên
$$ \lVert c - c' \rVert = \lVert F_u(x) - F_u(z) \rVert \le \delta d , \qquad \lVert \Gamma\sigma(c) - \Gamma\tau(c') \rVert = \lVert f_s(x) - f_s(z) \rVert \le (\lambda + \delta) d . $$
Vì $\Gamma\tau$ có hằng số Lipschitz $1$,
$$ \lVert \Gamma\sigma(c) - \Gamma\tau(c) \rVert \le \lVert \Gamma\sigma(c) - \Gamma\tau(c') \rVert + \lVert \Gamma\tau(c') - \Gamma\tau(c) \rVert \le (\lambda + 2\delta) \, d . $$
Theo @eq:stm-small, $\lambda + 2\delta < 1$, và @thm:cmap-banach cho điểm bất động $\sigma^*$. Đồ thị $W$ của nó thỏa $f(W) = W$ theo @lem:stm-graph-image, và $0 \in W$ vì $\sigma^*(0) = 0$.

Cho $x \in W$. Vì $f$ là đơn ánh và $f(W) = W$, quỹ đạo lùi $x_k = f^{-k}(x)$ ở lại trong $W$. Các điểm $x_{k+1}$ và $0$ của $W$ sai khác nhau một vectơ của $C^u$, nên phần 1 của @prop:stm-cone-invariant cho $\lVert (x_k)_u \rVert \ge \mu \lVert (x_{k+1})_u \rVert$. Trên $W$, chuẩn là chuẩn của phần không ổn định, vì $\lVert \sigma^*(a) \rVert \le \lVert a \rVert$, nên $\lVert x_k \rVert \le \mu^{-k} \lVert x \rVert$.

Cho $x \notin W$, cho $y = x_u + \sigma^*(x_u) \in W$, và cho $x_k = f^{-k}(x)$, $y_k = f^{-k}(y)$. Hiệu $x - y$ là một vectơ khác không của $E^s$, nên nó nằm trong $C^s$. Theo phần 2 của @prop:stm-cone-invariant và quy nạp theo $k$, mọi $x_k - y_k$ nằm trong $C^s$ và $\lVert (x_k - y_k)_s \rVert \ge (\lambda + \delta)^{-k} \lVert x - y \rVert$, đại lượng này không bị chặn. Vì $y_k \to 0$, quỹ đạo lùi của $x$ không bị chặn.
:::

::: proof (của @thm:stm-unstable-manifold)
Dời $p$ về $0$ và viết $f(x) = Ax + F(x)$. Chọn $\delta$ thỏa @eq:stm-small. Theo @prop:hgr-cutoff, có một $\rho > 0$ và một $\tilde F$ bị chặn với hằng số Lipschitz $\delta$ trùng với $F$ trên quả cầu bán kính $\rho$. Cho $\tilde f = A + \tilde F$, cho $\sigma^*$ và $W$ được cho bởi @prop:stm-global-graph đối với $\tilde f$, và chọn $r > 0$ sao cho $B_r$ nằm trong quả cầu đó và trong miền xác định của $f$. Cho $\sigma$ là thu hẹp của $\sigma^*$ lên quả cầu bán kính $r$ trong $E^u$.

Nếu $x \in W \cap B_r$, thì $\lVert \tilde f^{-k}(x) \rVert \le \mu^{-k} \lVert x \rVert \le r$, nên quỹ đạo lùi của $x$ dưới $\tilde f$ ở lại trong $B_r$, nơi $\tilde f = f$. Nó là quỹ đạo lùi dưới $f$, và $x \in W^u_{B_r}(0)$. Ngược lại, một quỹ đạo lùi của $f$ ở lại trong $B_r$ là một quỹ đạo lùi của $\tilde f$, vì $\tilde f = f$ trên $B_r$ và $\tilde f$ là đơn ánh. Nó bị chặn, nên $x \in W$. Do đó $W^u_{B_r}(0) = W \cap B_r$. Một điểm $a + \sigma^*(a)$ của $W$ có chuẩn $\lVert a \rVert$, nên $W \cap B_r$ là đồ thị của $\sigma$, đó là @eq:stm-local-graph.

Với tập ổn định, áp dụng điều này cho $f^{-1}$. Đạo hàm $A^{-1}$ của nó là hyperbolic với không gian con không ổn định $E^s$ và không gian con ổn định $E^u$, và cùng chuẩn thích nghi đó dùng được cho nó với cùng $\lambda$.
:::

Chứng minh này mang tính kiến thiết: bắt đầu với $\sigma_0 = 0$, có đồ thị là $E^u$, và áp dụng $\Gamma$. Sau $k$ bước, đồ thị cách $W$ không quá $(\lambda + 2\delta)^k \sup \lVert \sigma_1 \rVert$. Trong thực hành, người ta không tính $\Gamma\sigma$ trên toàn bộ $E^u$, mà đẩy một mảnh ngắn của $E^u$ về phía trước, đó là @alg:stm-unstable dưới đây.

::: figure fig:stm-graph-transform {fig=n10-stm-graph-transform width=0.62}
Biến đổi đồ thị của $f^{-1}(x, y) = (2x, \, \frac12 y + \frac72 x^2)$, có đa tạp không ổn định tại $0$ là parabol $y = x^2$ của @prop:stm-parabola (màu nhấn). Đồ thị $y = -x/2$ và các ảnh của nó dưới biến đổi đồ thị, từ nhạt đến đậm, là $y = \sigma_k(x)$ với $\sigma_{k+1}(x) = \frac12 \sigma_k(x/2) + \frac78 x^2$. Các mũi tên nối một điểm của đồ thị đầu tiên với các ảnh của nó.
:::

::: check chk:stm-graph-transform
1. Với $A = \operatorname{diag}(\frac12, 2)$ và $F = 0$, tìm biến đổi đồ thị của $\sigma(a) = ma$ với $|m| \le 1$, và các lần lặp của nó.
2. Trong @prop:stm-cone-invariant, vì sao $\lVert v \rVert = \lVert v_u \rVert$ với $v \in C^u$?
3. Với ánh xạ của @fig:stm-graph-transform, tìm $\sigma_1$ và $\sigma_2$ với $\sigma_0(x) = -x/2$, và chứng minh rằng $\sigma_k(x) \to x^2$.
:::
