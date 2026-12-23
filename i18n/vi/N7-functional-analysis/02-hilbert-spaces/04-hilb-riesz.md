---
title: Định lý Riesz-Fréchet
source: content/N7-functional-analysis/02-hilbert-spaces/04-hilb-riesz.md
source_hash: "46aff9bf"
translator: agent
reviewed_by: ""
---

Bắt đầu trong mặt phẳng. Hàm tuyến tính $f(x) = 3 x_1 + 4 x_2$ là tích trong $\langle y, x \rangle$ với $y = (3, 4)$. Theo bất đẳng thức Cauchy-Schwarz, $|f(x)| \le 5 \lVert x \rVert$, và $x = y / 5$ cho $f(x) = 5$. Vậy chuẩn của $f$ như một ánh xạ tuyến tính bị chặn (@sec:nsp-operators) là $\lVert y \rVert = 5$. Hình bên trái của @fig:hilb-riesz-vector vẽ hạt nhân của $f$, một đường thẳng trực giao với $y$, cùng các đường mức $f = 5$ và $f = 10$. Mỗi phiếm hàm tuyến tính trên $\mathbb{K}^n$ đều có một vectơ $y$ như vậy. Mục này chứng tỏ rằng mỗi phiếm hàm tuyến tính bị chặn trên một không gian Hilbert cũng có một vectơ như thế.

::: figure fig:hilb-riesz-vector {fig=n7-hilb-riesz-vector width=0.95}
Trái: phiếm hàm $f(x) = 3 x_1 + 4 x_2$ trên $\mathbb{R}^2$, với vectơ $y = (3, 4)$ của nó, hạt nhân của nó và các đường mức $f = 5$ và $f = 10$, tất cả đều trực giao với $y$. Phải: các vectơ $G_a$ của các phép lấy giá trị tại điểm $f \mapsto f(a)$ trên $H_0^1$ với $a = \frac14, \frac12, \frac34$. Mỗi $G_a$ là một hàm lều có đỉnh $a (1 - a)$ tại $x = a$.
:::

## Định lý

Một phiếm hàm tuyến tính trên một không gian định chuẩn $X$ trên $\mathbb{K}$ là một ánh xạ tuyến tính $f : X \to \mathbb{K}$ (@def:dual-functional). Nó bị chặn nếu $|f(x)| \le A \lVert x \rVert$ với một $A$ nào đó và mọi $x$. Số $A$ nhỏ nhất như vậy là chuẩn $\lVert f \rVert$ của nó. Với mỗi $y \in H$, phiếm hàm $x \mapsto \langle y, x \rangle$ là tuyến tính, vì tích trong tuyến tính ở vị trí thứ hai. Nó bị chặn, với chuẩn không vượt quá $\lVert y \rVert$, theo bất đẳng thức Cauchy-Schwarz.

::: theorem thm:hilb-riesz-frechet (Định lý Riesz-Fréchet)
Cho $H$ là một không gian Hilbert trên $\mathbb{K}$, và cho $f : H \to \mathbb{K}$ là một phiếm hàm tuyến tính bị chặn. Khi đó có đúng một $y \in H$ với
$$ f(x) = \langle y, x \rangle \qquad \text{với mọi } x \in H , $$
và $\lVert f \rVert = \lVert y \rVert$.
:::

::: proof
Với $\mathbb{K} = \mathbb{R}$, sự tồn tại và tính duy nhất là @prop:lsp-l2-functional. Chứng minh của nó cần một thay đổi cho $\mathbb{K} = \mathbb{C}$. Nếu $f = 0$, lấy $y = 0$. Ngược lại, hạt nhân $M$ của $f$ là một không gian con đóng, vì $f$ liên tục, và $M \ne H$. Theo @thm:hilb-decomposition, có một vectơ $z \ne 0$ trong $M^\perp$. Với mỗi $x$, vectơ $f(x) z - f(z) x$ nằm trong $M$, vì $f$ biến nó thành $0$. Vậy nó trực giao với $z$:
$$ 0 = \langle z, f(x) z - f(z) x \rangle = f(x) \lVert z \rVert^2 - f(z) \langle z, x \rangle . $$
Đặt $y = \overline{f(z)} \, z / \lVert z \rVert^2$. Tích trong tuyến tính liên hợp ở vị trí thứ nhất, nên $\langle y, x \rangle = f(z) \langle z, x \rangle / \lVert z \rVert^2 = f(x)$. Nếu cả $y$ và $y'$ đều biểu diễn $f$, thì $\langle y - y', x \rangle = 0$ với mọi $x$, và $x = y - y'$ cho $y = y'$.

Về chuẩn, bất đẳng thức Cauchy-Schwarz cho $|f(x)| \le \lVert y \rVert \lVert x \rVert$, nên $\lVert f \rVert \le \lVert y \rVert$. Và $f(y) = \langle y, y \rangle = \lVert y \rVert^2$, nên $\lVert f \rVert \ge \lVert y \rVert$ khi $y \ne 0$.
:::

::: lean thm:hilb-riesz-frechet
:::

Đây là **định lý Riesz-Fréchet**. Ta gọi $y$ là vectơ của $f$. Trong mặt phẳng, hạt nhân của $3 x_1 + 4 x_2$ là đường thẳng sinh bởi $(4, -3)$, vectơ $z = (3, 4)$ trực giao với nó, và $f(z) = 25 = \lVert z \rVert^2$, nên $y = z$.

Vectơ $y$ trong định lý nằm ở vị trí thứ nhất, nơi tích trong tuyến tính liên hợp. Trên $\mathbb{C}^2$, phiếm hàm $f(z) = i z_1 + z_2$ có vectơ $y = (-i, 1)$, vì $\langle y, z \rangle = \overline{-i} \, z_1 + z_2 = i z_1 + z_2$.

::: corollary cor:hilb-dual (Các phiếm hàm của một không gian Hilbert)
Cho $H$ là một không gian Hilbert, và cho $J$ biến $y \in H$ thành phiếm hàm $J y = \langle y, \cdot \rangle$. Khi đó $J$ là một song ánh từ $H$ lên tập các phiếm hàm tuyến tính bị chặn trên $H$. Nó tuyến tính liên hợp, $J(a y + b y') = \overline a \, J y + \overline b \, J y'$, và $\lVert J y \rVert = \lVert y \rVert$ với mọi $y$.
:::

::: proof
$J$ là toàn ánh và đơn ánh theo định lý, và nó bảo toàn chuẩn theo định lý. Tính tuyến tính liên hợp chính là tính tuyến tính liên hợp của tích trong ở vị trí thứ nhất.
:::

::: lean cor:hilb-dual
:::

Chương 3 gọi không gian các phiếm hàm này là không gian đối ngẫu của $H$. Vậy không gian đối ngẫu của một không gian Hilbert là một bản sao của chính không gian đó, với các vô hướng được lấy liên hợp khi $\mathbb{K} = \mathbb{C}$.

## Mở rộng phiếm hàm

Một phiếm hàm trên một không gian con đóng có một mở rộng lên toàn không gian với cùng chuẩn, và chỉ có một.

::: proposition prop:hilb-extension (Mở rộng với cùng chuẩn)
Cho $M$ là một không gian con đóng của một không gian Hilbert $H$, và cho $g$ là một phiếm hàm tuyến tính bị chặn trên $M$. Khi đó có đúng một phiếm hàm tuyến tính bị chặn $F$ trên $H$ có $F = g$ trên $M$ và $\lVert F \rVert = \lVert g \rVert$. Đó là $F = g \circ P_M$.
:::

::: proof
$M$ đóng trong một không gian đầy đủ, nên nó là một không gian Hilbert. Cho $y \in M$ là vectơ của $g$ trong $M$. Khi đó $F(x) = \langle y, x \rangle$ trùng với $g$ trên $M$, và $\lVert F \rVert = \lVert y \rVert = \lVert g \rVert$. Vì $y \in M$, ta có $\langle y, x \rangle = \langle y, P_M x \rangle$, nên $F = g \circ P_M$. Cho $F'$ là một mở rộng khác với cùng chuẩn, và $w$ là vectơ của nó trong $H$. Khi đó $\langle w - y, m \rangle = 0$ với mọi $m \in M$, nên $w - y \in M^\perp$. Theo @thm:hilb-decomposition, $\lVert w \rVert^2 = \lVert y \rVert^2 + \lVert w - y \rVert^2$. Vì $\lVert w \rVert = \lVert y \rVert$, ta được $w = y$.
:::

::: lean prop:hilb-extension
:::

Ví dụ, cho $M$ là đường thẳng sinh bởi $(1, 1)$ trong $\mathbb{R}^2$, và $g(t, t) = t$. Vectơ của $g$ trong $M$ là $y = (\frac12, \frac12)$, vì $\langle y, (t, t) \rangle = t$. Vậy $\lVert g \rVert = \frac{1}{\sqrt 2}$, và mở rộng là $F(x) = \frac12 (x_1 + x_2)$. Mở rộng $x \mapsto x_1$ cũng trùng với $g$ trên $M$, nhưng chuẩn của nó là $1$.

## Giá trị tại điểm trong $H_0^1$

Theo @prop:hilb-h01, phiếm hàm $\delta_a(f) = f(a)$ trên $H_0^1$ bị chặn, với $\lVert \delta_a \rVert \le \sqrt{a (1 - a)}$. Vậy nó có một vectơ $G_a \in H_0^1$. Ta tìm vectơ đó, và nhờ nó tìm chuẩn của $\delta_a$.

::: example ex:hilb-green (Vectơ của một phép lấy giá trị tại điểm)
Cố định $a \in (0, 1)$ và đặt $G_a(x) = \min(x, a) - a x$. Hàm lều này bằng $(1 - a) x$ trên $[0, a]$ và $a (1 - x)$ trên $[a, 1]$, nên $G_a \in H_0^1$ và $G_a' = 1 - a$ trên $(0, a)$ và $G_a' = -a$ trên $(a, 1)$. Với $f \in H_0^1$,
$$ \langle G_a, f \rangle = (1 - a) \int_0^a f' - a \int_a^1 f' = (1 - a) f(a) + a f(a) = f(a) . $$
Vậy $G_a$ là vectơ của $\delta_a$, và $\lVert \delta_a \rVert = \lVert G_a \rVert$. Vì $\lVert G_a \rVert^2 = \langle G_a, G_a \rangle = G_a(a) = a (1 - a)$, cận của @prop:hilb-h01 trở thành đẳng thức với $f = G_a$. Với $a = \frac12$, $\lVert \delta_{1/2} \rVert = \frac12$.
:::

Cùng ý tưởng đó biến một tích phân thành một vectơ. Cho $\ell(v) = \int_0^1 v$ trên $H_0^1$. Theo @prop:hilb-h01 và bất đẳng thức Cauchy-Schwarz trong $L^2$, $|\ell(v)| \le \lVert v \rVert_{L^2} \le \frac{1}{\sqrt 6} \lVert v \rVert$, nên $\ell$ bị chặn. Đặt $u(x) = \frac12 x (1 - x)$. Khi đó $u' = \frac12 - x$, và tích phân từng phần cho
$$ \langle u, v \rangle = \int_0^1 \Big( \frac12 - x \Big) v'(x) \, dx = \Big[ \Big( \frac12 - x \Big) v(x) \Big]_0^1 + \int_0^1 v = \ell(v) . $$
Vậy $u$ là vectơ của $\ell$, và $\lVert \ell \rVert = \lVert u \rVert = \big( \int_0^1 (\frac12 - x)^2 \, dx \big)^{1/2} = \frac{1}{\sqrt{12}} \approx 0.289$. Hàm $u$ là nghiệm của $-u'' = 1$ với $u(0) = u(1) = 0$.

Đây không phải là ngẫu nhiên. Cho $f$ là một hàm thực trong $L^2[0, 1]$, cho $\ell_f(v) = \int_0^1 f v$, và cho $u$ là vectơ của $\ell_f$. Vì $H_0^1$ là một không gian Hilbert thực, tích trong của nó đối xứng, và @ex:hilb-green cho
$$ u(x) = \langle G_x, u \rangle = \langle u, G_x \rangle = \ell_f(G_x) = \int_0^1 \big( \min(x, t) - x t \big) f(t) \, dt . $$
Vế phải là $K f$, trong đó $K$ là toán tử của sợi dây trong @sec:bsp-examples, với nhân $\min(x, t) - x t$. Với $f = 1$, nó lại cho $u = \frac12 x (1 - x)$. @sec:hilb-lax-milgram dùng ý tưởng này cho phương trình $-u'' + u = f$.

## Cần tính đầy đủ

Định lý không còn đúng trong một không gian tích trong không đầy đủ. Trên $c_{00}$ với tích trong của $\ell^2$, phiếm hàm $f(x) = \sum_k 2^{-k} x_k$ bị chặn, vì $|f(x)| \le \frac{1}{\sqrt 3} \lVert x \rVert$ theo bất đẳng thức Cauchy-Schwarz. Một vectơ $y$ của $f$ cần có $y_k = \overline{f(e_k)} = 2^{-k}$ với mọi $k$, và vectơ $y$ này không nằm trong $c_{00}$.

::: check chk:hilb-riesz
1. Tìm vectơ $y$ và chuẩn của $f(x) = 2 x_1 - x_2 + 2 x_3$ trên $\mathbb{R}^3$.
2. Tìm vectơ của $f(z) = z_1 + (1 + i) z_2$ trên $\mathbb{C}^2$, và $\lVert f \rVert$.
3. Tìm $\lVert \delta_{1/3} \rVert$ trên $H_0^1$, và hàm $f \in H_0^1$ với $\lVert f \rVert = 1$ và giá trị $f(\frac13)$ lớn nhất.
:::
