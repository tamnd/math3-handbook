---
title: "Tính lồi"
source: content/G8-riemannian-geometry/08-cartan-hadamard-theorem/03-chad-convexity.md
source_hash: "19ed0f7f"
translator: agent
reviewed_by: ""
---

::: definition def:chad-hadamard-manifold (Đa tạp Hadamard)
Một **đa tạp Hadamard** là một đa tạp Riemann đầy đủ, liên thông và đơn liên với $K \le 0$.
:::

Trong chương này, $H$ là một đa tạp Hadamard có số chiều $n \ge 1$. Các ví dụ là $\mathbb{R}^n$, $\mathbb{H}^n$, các tích của chúng (@exr:chad-product), và phủ phổ dụng của mỗi $M$ đầy đủ, liên thông với $K \le 0$. Theo @thm:chad-cartan-hadamard, giữa hai điểm bất kỳ có đúng một đường trắc địa $[0, 1] \to H$, và $d(p, \exp_p v) = |v|$. Ta gọi đường này là *đường trắc địa từ $x$ đến $y$*. Với $x = y$, nó là hằng. Ánh xạ $(x, v) \mapsto (x, \exp_x v)$ từ $TH$ đến $H \times H$ là song ánh, và đạo hàm của nó khả nghịch. Vậy $\exp_x^{-1}(y)$ phụ thuộc trơn vào $x$ và $y$.

::: definition def:chad-convex-function (Tập lồi và hàm lồi)
Một tập con $C \subseteq H$ là lồi nếu nó chứa đường trắc địa giữa hai điểm bất kỳ của nó. Một hàm $f \colon C \to \mathbb{R}$ trên một tập lồi là một **hàm lồi trắc địa** nếu $f \circ c \colon [0, 1] \to \mathbb{R}$ là lồi với mỗi đường trắc địa $c \colon [0, 1] \to C$.
:::

Mỗi đường trắc địa của $H$ đều ngắn nhất, nên ở đây không phải chọn đường trắc địa. Trên $H = \mathbb{R}^n$, đây là các khái niệm thông thường. Một hàm trơn trên $H$ là lồi trắc địa khi và chỉ khi $\operatorname{Hess} f \ge 0$, vì $(f \circ c)'' = \operatorname{Hess} f(c', c')$.

::: proposition prop:chad-convex (Khoảng cách là lồi)
1. Với $p \in H$, hàm $f = \frac{1}{2} d(p, \cdot)^2$ là trơn, và $\operatorname{Hess} f(w, w) \ge |w|^2$ với mỗi vectơ tiếp xúc $w$.
2. Cho $c_0, c_1 \colon I \to H$ là các đường trắc địa trên một khoảng, mỗi đường có tốc độ không đổi. Khi đó $s \mapsto d(c_0(s), c_1(s))$ là lồi.
3. Hàm $d(p, \cdot)$ là lồi trắc địa, và các hình cầu đóng là lồi.
:::

*Ý tưởng:* gộp các đường trắc địa từ $c_0(s)$ đến $c_1(s)$ vào một ánh xạ $F(s, t)$, rồi lấy đạo hàm của năng lượng của nó hai lần. Độ cong chỉ xuất hiện với một dấu.

::: proof
Cho $F(s, t) = \exp_{c_0(s)}(t \exp_{c_0(s)}^{-1} c_1(s))$ với $t \in [0, 1]$, cho $T = \partial_t F$ và $J = \partial_s F$, và viết $J' = D_t J$. Các đường cong $F(s, \cdot)$ là các đường trắc địa, nên $D_t T = 0$, và $J$ là một trường Jacobi dọc theo mỗi đường. Đặt $D(s) = d(c_0(s), c_1(s)) = |T|$ và $E = \frac{1}{2} D^2$. Theo biến phân bậc nhất (@thm:rgeo-first-variation), $E' = \langle J, T \rangle |_{t=0}^{1}$. Tại $t = 0$ và $t = 1$, trường $J$ là vận tốc của một đường trắc địa, nên $D_s J = 0$ ở đó. Với $D_s T = J'$ và phương trình Jacobi, ta được
$$ E'' = \langle J, J' \rangle \Big|_{t=0}^{1} = \int_0^1 \big( |J'|^2 - \langle R(J, T)T, J \rangle \big) \, dt . $$ {#eq:chad-second}

Với phần 1, cho $c_0 = p$ là hằng và $c_1$ là một đường trắc địa với $c_1'(0) = w$. Khi đó $f(c_1(s)) = E(s)$, và $f$ là trơn. Tại $s = 0$ ta có $J(0) = 0$ và $J(1) = w$, nên $\operatorname{Hess} f(w, w) = E''(0) = \langle J(1), J'(1) \rangle$. Nếu $c_1(0) = p$, thì $J(t) = tw$, và giá trị là $|w|^2$. Nếu không, $u = |J|$ là lồi trên $[0, 1]$ với $u(0) = 0$, theo @prop:jac-nonpositive. Với $w \ne 0$, điều này cho $u'(1) \ge u(1)$, nên $\langle J, J' \rangle(1) = u(1) u'(1) \ge |w|^2$.

Với phần 2, cho $D(s) > 0$. Vì $D_t T = 0$, ta có $E' = \int_0^1 \langle J', T \rangle \, dt$. Vậy $|E'| \le D \, (\int_0^1 |J'|^2 dt)^{1/2}$, và $D' = E'/D$ thỏa mãn $D'^2 \le \int_0^1 |J'|^2 dt$. Từ $E'' = D'^2 + D D''$ suy ra
$$ D D'' \ge - \int_0^1 \langle R(J, T)T, J \rangle \, dt \ge 0 . $$ {#eq:chad-distance}
Vậy $D$ là lồi trên mỗi khoảng mà trên đó nó dương. Giả sử $D > \ell$ tại một điểm giữa $a$ và $b$, với $\ell$ là hàm tuyến tính có các giá trị của $D$ tại $a$ và $b$. Trên khoảng lớn nhất quanh điểm này với $D > \ell$, ta có $D > \ell \ge 0$, nên $D$ là lồi ở đó, và nó bằng $\ell$ tại hai đầu mút. Điều này cho $D \le \ell$, và đây là một mâu thuẫn.

Với phần 3, lấy $c_0 = p$ là hằng. Nếu $d(p, c(0)) \le r$ và $d(p, c(1)) \le r$, thì $d(p, c(t)) \le r$ theo tính lồi.
:::

::: example ex:chad-hessian (Khi nào có dấu bằng)
Trong $\mathbb{R}^n$ ta có $\operatorname{Hess} f(w, w) = |w|^2$. Trong $\mathbb{H}^n$, gọi $\gamma$ là đường trắc địa có tốc độ đơn vị từ $p$ đến một điểm cách nó một khoảng $r$. Với $w \perp \gamma'$, trường Jacobi có $|J|$ tỉ lệ với $\sinh(rt)$ trên $[0, 1]$. Vậy $\operatorname{Hess} f$ có trị riêng $1$ theo hướng $\gamma'$, và trị riêng $r \coth r \ge 1$ trên phần bù của hướng này. Trên mặt cầu đơn vị, $\sin$ thay cho $\sinh$, và trị riêng $r \cot r$ nhỏ hơn $1$. Với $r > \frac{\pi}{2}$, nó âm (@exr:chad-sphere-square).
:::

Trong @fig:chad-convex, ta thấy phát biểu 2 với hai đường trắc địa của $\mathbb{H}^2$.

::: figure fig:chad-convex {fig=g8-chad-convex width=1.0}
(a) Hai đường trắc địa $c_0$ và $c_1$ của $\mathbb{H}^2$ có tốc độ đơn vị và các đoạn giữa $c_0(s)$ và $c_1(s)$ với $s = -2, \dots, 2$. Chúng xuất phát cách nhau một khoảng $1$. (b) Khoảng cách $d(c_0(s), c_1(s))$, nét liền, và khoảng cách với cùng điều kiện ban đầu trong mặt phẳng, nét đứt. Cả hai hàm đều lồi. Tại $s = 2$, các giá trị là $1.333$ và $0.248$.
:::

## Bất đẳng thức cosin

Với ba điểm $x, y, z$, *tam giác* gồm ba đường trắc địa giữa chúng. Góc tại $z$ là góc giữa các vectơ ban đầu của các đường trắc địa từ $z$ đến $x$ và đến $y$, nếu $x, y \ne z$.

::: theorem thm:chad-cosine (Bất đẳng thức cosin và tổng các góc)
Cho $x, y, z \in H$ là ba điểm khác nhau, $a = d(z, x)$, $b = d(z, y)$, $c = d(x, y)$, và cho $\gamma$ là góc tại $z$.

1. Ta có $c^2 \ge a^2 + b^2 - 2ab \cos \gamma$.
2. Ba góc không lớn hơn các góc tương ứng của một tam giác trong mặt phẳng có các cạnh $a, b, c$. Tổng của chúng không lớn hơn $\pi$.
3. Nếu các điểm không nằm trên một đường trắc địa, và có dấu bằng trong 1 hoặc tổng các góc bằng $\pi$, thì tam giác bao một tam giác phẳng. Cụ thể, cho $\Delta$ là tam giác trong mặt phẳng có các cạnh $a, b, c$. Khi đó có một ánh xạ $\Phi \colon \Delta \to H$ với $d(\Phi(u), \Phi(v)) = |u - v|$ biến các đỉnh thành $x, y, z$. Nó là một phép nhúng, và ảnh của nó là hoàn toàn trắc địa.
:::

Chứng minh của 1 cần một bất đẳng thức, chính là @eq:chad-expand cho các điểm thay cho các vectơ:
$$ |\exp_z^{-1}(x) - \exp_z^{-1}(y)| \le d(x, y) \qquad \text{với mọi } x, y, z \in H . $$ {#eq:chad-log}
Thật vậy, cho $c$ là đường trắc địa từ $x$ đến $y$ và $u = \exp_z^{-1} \circ c$. Theo @eq:chad-expand, $|u'| \le |c'|$, nên $u$ là một đường cong có độ dài không quá $d(x, y)$.

::: proof
Với phần 1, các vectơ $v = \exp_z^{-1}(x)$ và $w = \exp_z^{-1}(y)$ có độ dài $a$ và $b$ và tạo với nhau góc $\gamma$. Vậy bình phương của @eq:chad-log là điều cần chứng minh.

Với phần 2, các cạnh thỏa mãn các bất đẳng thức tam giác, nên có một tam giác trong mặt phẳng với các cạnh $a, b, c$. Gọi $\bar{\gamma}$ là góc của nó giữa $a$ và $b$. Khi đó $a^2 + b^2 - 2ab \cos \bar{\gamma} = c^2 \ge a^2 + b^2 - 2ab \cos \gamma$, nên $\gamma \le \bar{\gamma}$. Điều này cũng đúng tại $x$ và $y$, và $\bar{\alpha} + \bar{\beta} + \bar{\gamma} = \pi$.

Với phần 3, tổng bằng $\pi$ cho $\gamma = \bar{\gamma}$, nên có dấu bằng trong 1. Các điểm $0, v, w$ không nằm trên một đường thẳng, vì các điểm $x, y, z$ không nằm trên một đường trắc địa. Cho $\Delta \subset T_zH$ là tam giác có các đỉnh $0, v, w$. Ta chứng minh rằng $\Phi = \exp_z|_\Delta$ có các tính chất đã nêu.

*Cạnh thứ ba.* Cho $c$ là đường trắc địa từ $x$ đến $y$ và $u = \exp_z^{-1} \circ c$. Độ dài của $u$ không quá $d(x, y) = |v - w|$. Vậy $u$ chạy dọc theo đoạn thẳng từ $v$ đến $w$, và $|u'(s)| = |c'(s)|$ với mỗi $s$. Tốc độ không đổi, nên $u(s) = v + s(w - v)$.

*Các điểm khác.* Cho $J(t) = \partial_s \exp_z(t u(s))$ với một $s$ cố định. Đây là một trường Jacobi dọc theo $t \mapsto \exp_z(tu(s))$ với $J(0) = 0$, $J'(0) = u'$ và $|J(1)| = |c'(s)| = |u'|$. Hàm $|J|$ là lồi, nên $|J(t)| \le t|J(1)| = t|u'|$, còn $|J(t)| \ge t|u'|$ thì luôn đúng. Vậy $\exp_z$ bảo toàn độ dài của vectơ $tu'$ tại điểm $tu(s)$. Theo bổ đề Gauss (@thm:rgeo-gauss-lemma), nó bảo toàn độ dài của $u(s)$ ở đó, và tích trong của $u(s)$ và $tu'$. Hai vectơ này sinh ra mặt phẳng của $\Delta$. Vậy $\exp_z$ bảo toàn độ dài của mọi vectơ tiếp xúc với $\Delta$.

*Khoảng cách.* Ảnh của một đoạn thẳng của $\Delta$ có độ dài bằng độ dài của đoạn đó. Vậy $d(\Phi(u_1), \Phi(u_2)) \le |u_1 - u_2|$, và @eq:chad-log cho bất đẳng thức ngược lại. Do đó ảnh của một đoạn thẳng là một đường cong ngắn nhất có tốc độ không đổi, và vì vậy là một đường trắc địa. Vậy $\Phi$ là đơn ánh, và nó biến các đường thẳng của $\Delta$ thành các đường trắc địa của $H$. Điều này nói rằng ảnh là hoàn toàn trắc địa.
:::

Nếu các điểm nằm trên một đường trắc địa, thì các góc là $0$, $0$ và $\pi$, có tổng $\pi$ trong mọi $H$. Trên mặt cầu, bất đẳng thức đổi chiều: một tam giác có ba góc vuông có tổng các góc là $\frac{3\pi}{2}$.

::: example ex:chad-equilateral (Hai tam giác trong mặt phẳng hyperbolic)
Mục 8.9 cho $\cosh c = \cosh a \cosh b - \sinh a \sinh b \cos \gamma$ với $\mathbb{H}^2$. Với $a = b = 1$ và $\gamma = 60°$, cạnh thứ ba là $c = 1.11633$, còn trong mặt phẳng nó là $1$. Tam giác có ba cạnh $1$ có ba góc $52.643°$, với tổng $157.93°$.
:::

::: check chk:chad-convexity
1. Vì sao chứng minh của phần 2 trong @prop:chad-convex cần thêm một lập luận cho hai đường trắc địa gặp nhau?
2. Cho một ví dụ về một đa tạp đầy đủ với $K = 0$ và một điểm $p$ sao cho $\frac{1}{2}d(p, \cdot)^2$ không trơn.
3. Trong $\mathbb{H}^2$, một tam giác có thể có các góc $90°$, $60°$ và $30°$ không?
:::
