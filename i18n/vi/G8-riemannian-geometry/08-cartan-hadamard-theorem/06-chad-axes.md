---
title: "Trục"
source: content/G8-riemannian-geometry/08-cartan-hadamard-theorem/06-chad-axes.md
source_hash: "688386f3"
translator: agent
reviewed_by: ""
---

Một phép đẳng cự của $H$ không có điểm bất động có thể dời mỗi điểm dọc theo một đường, như một phép tịnh tiến của mặt phẳng. Với một phép đẳng cự $\varphi$ của $H$, đặt $\delta_\varphi(x) = d(x, \varphi(x))$. Nếu $c$ là một đường trắc địa, thì $\varphi \circ c$ cũng vậy, nên theo phần 2 của @prop:chad-convex, hàm $\delta_\varphi$ là lồi trắc địa.

::: definition def:chad-axial (Trục)
Một phép đẳng cự $\varphi$ của $H$ là một **phép đẳng cự có trục** nếu có một đường trắc địa $c \colon \mathbb{R} \to H$ có tốc độ đơn vị và một số $\ell > 0$ với $\varphi(c(t)) = c(t + \ell)$ với mọi $t$. Khi đó tập $c(\mathbb{R})$ là một *trục* của $\varphi$.
:::

::: proposition prop:chad-axis (Độ dời nhỏ nhất)
Cho $\varphi$ là một phép đẳng cự của $H$.

1. Nếu $\delta_\varphi$ có một giá trị nhỏ nhất dương và đạt giá trị đó tại $x$, thì đường trắc địa qua $x$ và $\varphi(x)$ là một trục của $\varphi$.
2. Nếu $\varphi$ có một trục với số $\ell$, thì $\delta_\varphi \ge \ell$ trên $H$, và dấu bằng xảy ra đúng trên các trục. Vậy $\varphi$ không có điểm bất động, và mọi trục có cùng số $\ell$.
3. Cho $M$ compact và liên thông với $K \le 0$. Mỗi phép biến đổi phủ của phủ phổ dụng, trừ $\mathrm{id}$, đều có trục.
:::

::: proof
Với phần 1, đặt $\ell = \delta_\varphi(x) > 0$, và cho $c$ là đường trắc địa có tốc độ đơn vị với $c(0) = x$ và $c(\ell) = \varphi(x)$. Đặt $m = c(\frac{\ell}{2})$. Xét đường cong chạy dọc theo $c$ từ $m$ đến $\varphi(x)$, rồi dọc theo $\varphi \circ c$ từ $\varphi(x)$ đến $\varphi(m)$. Nó có độ dài $\frac{\ell}{2} + \frac{\ell}{2} = \ell \le \delta_\varphi(m)$. Vậy nó là một đường cong ngắn nhất, và theo @cor:rgeo-shortest-is-geodesic, nó không có chỗ gãy tại $\varphi(x)$. Do đó $\varphi \circ c$ và $t \mapsto c(t + \ell)$ có cùng vận tốc tại $t = 0$, và chúng trùng nhau.

Với phần 2, cho $x \in H$, cho $c$ là trục, và đặt $D = d(x, c(0))$. Với $k \ge 1$, phép đẳng cự $\varphi^k$ biến $c(0)$ thành $c(k\ell)$. Vậy
$$ k\ell = d(c(0), \varphi^k(c(0))) \le D + d(x, \varphi^k(x)) + D \le 2D + k \, \delta_\varphi(x) . $$
Chia cho $k$ rồi cho $k \to \infty$. Điều này cho $\delta_\varphi(x) \ge \ell$. Trên mỗi trục, $\delta_\varphi$ bằng số của trục đó, nên mọi số này bằng nhau. Nếu $\delta_\varphi(x) = \ell$, thì theo phần 1 có một trục qua $x$.

Với phần 3, lời giải của @exr:hori-deck cho thấy rằng độ dời nhỏ nhất là dương và đạt được. Nó ứng với đường cong đóng ngắn nhất trong một lớp đồng luân tự do. Bây giờ ta dùng phần 1.
:::

::: example ex:chad-plane-isometries (Ba phép đẳng cự của mặt phẳng hyperbolic)
Cho $\mathbb{H}^2$ là nửa mặt phẳng trên với $z = x + iy$. Theo @eq:rmet-half-space-distance, $\sinh^2 \frac{d(z, w)}{2} = \frac{|z - w|^2}{4 \operatorname{Im} z \operatorname{Im} w}$.

Với $\varphi(z) = 4z$, ta được $\sinh \frac{\delta(z)}{2} = \frac{3}{4} \cdot \frac{|z|}{y}$. Giá trị nhỏ nhất $\log 4 \approx 1.386$ đạt được đúng trên đường $x = 0$, và đây là trục duy nhất.

Với $\varphi(z) = z + 1$, ta được $\sinh \frac{\delta(z)}{2} = \frac{1}{2y}$. Độ dời là dương, nhưng nó tiến đến $0$ khi $y \to \infty$. Không có điểm bất động nào và không có trục nào.

Phép đẳng cự $\varphi(z) = -1/z$ có điểm bất động $i$, nên nó không có trục.
:::

Ở ngoài trục, độ dời lớn hơn, như trong @fig:chad-axis.

::: figure fig:chad-axis {fig=g8-chad-axis width=0.8}
Một phép đẳng cự có trục của $\mathbb{H}^2$ với $\ell = 0.9$. Nó dời các điểm $y$ của trục đi $0.9$, và dời điểm $x$ cách trục một khoảng $1$ đi $1.335$. Các điểm $\varphi^k(x)$ nằm trên một đường cong có khoảng cách không đổi đến trục, và đường cong này không phải là một đường trắc địa.
:::

Các thương theo hai phép đầu tiên cũng cho thấy sự khác nhau đó. Mêtric $dr^2 + \cosh^2(r) \, d\theta^2$ trên $\mathbb{R} \times S^1$ có $K = -1$ và có đúng một đường trắc địa đóng, sai khác tham số, là đường tròn $r = 0$. Mêtric $dr^2 + e^{2r} d\theta^2$ có $K = -1$ và không có đường trắc địa đóng nào (@exr:chad-no-closed). Cả hai không gian đều đầy đủ và có nhóm cơ bản $\mathbb{Z}$, và cả hai đều không compact.

## Hai trục

Một phép tịnh tiến của mặt phẳng có vô số trục, và chúng song song với nhau. Bổ đề tiếp theo cho thấy rằng các đường trắc địa song song buộc độ cong phải bằng $0$.

::: lemma lem:chad-flat-strip (Dải phẳng)
Cho $c_0, c_1 \colon \mathbb{R} \to H$ là các đường trắc địa có tốc độ đơn vị sao cho $d(c_0(s), c_1(s))$ bị chặn với $s \in \mathbb{R}$. Khi đó, sau một phép dời tham số của $c_1$, điểm $c_1(s)$ là điểm của $c_1(\mathbb{R})$ gần $c_0(s)$ nhất với mỗi $s$, và khoảng cách $a = d(c_0(s), c_1(s))$ là hằng. Nếu $a > 0$, thì có một ánh xạ $F \colon \mathbb{R} \times [0, a] \to H$ với $F(s, 0) = c_0(s)$, $F(s, a) = c_1(s)$ và
$$ d(F(u), F(v)) = |u - v| \qquad \text{với mọi } u, v \in \mathbb{R} \times [0, a] . $$ {#eq:chad-strip}
Vậy ảnh là một dải phẳng được nhúng và hoàn toàn trắc địa.
:::

Đây là **bổ đề dải phẳng**. *Ý tưởng:* một hàm lồi bị chặn trên $\mathbb{R}$ là hằng. Vậy $E'' = 0$ trong @eq:chad-second, và cả hai số hạng của tích phân đều triệt tiêu.

::: proof
*Phép dời.* Với $b \in \mathbb{R}$, hàm $D_b(s) = d(c_0(s), c_1(s + b))$ là lồi, và $|D_b - D_0| \le |b|$. Vậy nó bị chặn trên $\mathbb{R}$, và vì thế là hằng. Số $D_b$ phụ thuộc liên tục vào $b$, và $D_b \ge |b| - D_0$. Vậy nó đạt một giá trị nhỏ nhất $a$. Ta dời tham số của $c_1$ sao cho điều này xảy ra tại $b = 0$. Khi đó $d(c_0(s), c_1(s')) = D_{s' - s} \ge a = d(c_0(s), c_1(s))$ với mọi $s, s'$. Vậy $c_1(s)$ là điểm của $c_1(\mathbb{R})$ gần $c_0(s)$ nhất, và $c_0(s)$ là điểm của $c_0(\mathbb{R})$ gần $c_1(s)$ nhất. Nếu $a = 0$, thì hai đường trắc địa trùng nhau. Cho $a > 0$.

*Dải.* Cho $F(s, \cdot) \colon [0, a] \to H$ là đường trắc địa có tốc độ đơn vị từ $c_0(s)$ đến $c_1(s)$, với $T = \partial_t F$ và $J = \partial_s F$. Theo @cor:rgeo-perpendicular, $\langle J, T \rangle = 0$ tại $t = 0$ và $t = a$. Khoảng cách là hằng, nên $E'' = 0$ trong @eq:chad-second, áp dụng cho $F(s, at)$. Cả hai số hạng dưới dấu tích phân đều không nhỏ hơn $0$, nên $D_t J = 0$ và $\langle R(J, T)T, J \rangle = 0$. Từ $D_t J = 0$ và $D_t T = 0$, ta suy ra rằng $|J|$ và $\langle J, T \rangle$ không phụ thuộc vào $t$. Vậy $J, T$ là trực chuẩn tại mỗi điểm.

*Các đường thẳng biến thành các đường trắc địa.* Ta có $D_t T = 0$ và $D_s T = D_t J = 0$. Còn phải chứng minh rằng $D_s J = 0$. Tại một điểm cố định, dạng $w \mapsto \langle R(w, J)J, w \rangle$ là đối xứng và không lớn hơn $0$, vì $K \le 0$, và nó bằng $0$ tại $w = T$. Một vectơ mà tại đó một dạng như vậy bằng $0$ thì nằm trong hạt nhân của dạng, nên $R(T, J)J = 0$. Theo @eq:jac-commute,
$$ D_t D_s J = D_s D_t J + R(T, J)J = 0 . $$
Vậy $D_s J$ song song dọc theo $F(s, \cdot)$. Tại $t = 0$, nó là $D_s c_0' = 0$, nên nó bằng $0$ ở mọi nơi. Bây giờ cho $u(\tau) = (s_0 + \alpha\tau, t_0 + \beta\tau)$ là một đường thẳng trong dải. Vận tốc của $F \circ u$ là $\alpha J + \beta T$, có độ dài không đổi $|(\alpha, \beta)|$, và đạo hàm hiệp biến của nó bằng $0$. Vậy $F \circ u$ là một đường trắc địa, và mỗi đường trắc địa của $H$ đều ngắn nhất. Đây là @eq:chad-strip.
:::

Trong @fig:chad-strip có một dải đến từ một mặt trụ.

::: figure fig:chad-strip {fig=g8-chad-strip width=1.0}
(a) Một mặt tròn xoay với $K \le 0$. Hai đường tròn đậm là các đường trắc địa đóng, và phần giữa chúng là một mặt trụ phẳng. (b) Dải giữa hai nâng $c_0$ và $c_1$ của hai đường tròn trong phủ phổ dụng. Cả hai đều là trục của cùng một phép biến đổi phủ. Bên ngoài dải, $K < 0$. Các đường mảnh ở đó có khoảng cách không đổi đến dải. Chúng không phải là các đường trắc địa.
:::

::: corollary cor:chad-one-axis (Hai trục)
Hai trục khác nhau của một phép đẳng cự của $H$ bao một dải phẳng. Nếu $K < 0$ trên $H$, thì mỗi phép đẳng cự có trục có đúng một trục.
:::

::: proof
Cho $\varphi(c_i(t)) = c_i(t + \ell)$ với $i = 0, 1$, với cùng số $\ell$ theo @prop:chad-axis. Khi đó $d(c_0(s), c_1(s))$ có chu kỳ $\ell$ theo $s$. Nó liên tục, nên nó bị chặn, và @lem:chad-flat-strip áp dụng được. Một dải có chiều rộng $a > 0$ có một mặt phẳng với $K = \langle R(J, T)T, J \rangle = 0$ tại mỗi điểm của nó.
:::

::: check chk:chad-axes
1. Những phép tịnh tiến nào của $\mathbb{R}^2$ có trục $x$ là một trục? Mọi trục của chúng là gì?
2. Một phép biến đổi phủ của phủ phổ dụng của một $M$ compact với $K \le 0$ có thể có độ dời $\delta(z)$ của $z \mapsto z + 1$ không?
3. Chứng minh của bổ đề dải phẳng dùng việc $c_0$ và $c_1$ xác định trên cả $\mathbb{R}$ ở đâu?
:::
