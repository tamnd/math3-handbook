---
title: Lời giải
source: content/N2-multivariable-calculus/14-surfaces/solutions.md
source_hash: "3a52acd7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:surf-parametrized
1. $\mathbf{r}(x, y) = (x, \ y, \ 1 - x - y)$ trên tam giác $x \ge 0$, $y \ge 0$, $x + y \le 1$.
2. Đường cong sinh là $g(t) = t$ và $h(t) = t^2$ với $0 \le t \le 2$, nên $\mathbf{r}(t, \theta) = (t \cos\theta, \ t \sin\theta, \ t^2)$ trên $[0, 2] \times [0, 2\pi]$.
:::

::: answer chk:surf-normal
1. $\mathbf{r}_u = (1, 0, 2u)$ và $\mathbf{r}_v = (0, 1, -2v)$, nên $\mathbf{N} = (-2u, 2v, 1)$, và vectơ này bằng $(-2, 2, 1)$ tại $(1, 1)$. Điểm tương ứng là $(1, 1, 0)$, và mặt phẳng tiếp xúc là $-2(x - 1) + 2(y - 1) + z = 0$, tức là $z = 2x - 2y$.
2. $\mathbf{r}_\theta = (-a \sin\theta, a \cos\theta, 0)$ và $\mathbf{r}_z = (0, 0, 1)$ cho $\mathbf{N} = (a \cos\theta, a \sin\theta, 0)$. Đó là vectơ vị trí của điểm khi bỏ tọa độ $z$, nên nó chỉ ra ngoài mặt trụ.
:::

::: answer chk:surf-area
1. Mặt phẳng là đồ thị của $1 - x - y$, với $\sqrt{1 + 1 + 1} = \sqrt{3}$. Tam giác nằm dưới nó có diện tích $1/2$, nên diện tích bằng $\sqrt{3}/2$.
2. $A(4, 1) = 8 \sin(\pi/4) \sqrt{1 + (1 - \cos(\pi/4))^2} \approx 5.6569 \cdot 1.0420 \approx 5.8945$. Giá trị này nhỏ hơn $2\pi \approx 6.2832$. Một đèn lồng thô có diện tích nhỏ hơn mặt trụ, cũng như một đa giác nội tiếp ngắn hơn đường tròn.
:::

::: answer chk:surf-integral
1. Theo tính đối xứng, $\iint_S x^2 \, dS = \iint_S y^2 \, dS = 4\pi a^4/3$, nên tích phân bằng $8\pi a^4/3$.
2. Trên mặt bên, $dS = d\theta \, dz$ và $\int_0^{2\pi} \int_0^2 z \, dz \, d\theta = 4\pi$. Hình tròn đáy trên có $z = 2$ và diện tích $\pi$, nên nó cho $2\pi$. Hình tròn đáy dưới có $z = 0$. Tổng bằng $6\pi$.
:::

::: answer chk:surf-flux
1. Trên mặt cầu $\mathbf{F} \cdot \mathbf{n} = z \cdot z/a$, nên thông lượng bằng $\frac{1}{a} \iint_S z^2 \, dS = \frac{1}{a} \cdot \frac{4\pi a^4}{3} = \frac{4\pi a^3}{3}$.
2. $\mathbf{F} \cdot \mathbf{x} = yx - xy = 0$, nên $\mathbf{F}$ tiếp xúc với mặt cầu tại mỗi điểm và thông lượng bằng 0. Trường quay quanh trục $z$, và không có chất lỏng nào đi qua mặt cầu.
:::

::: answer chk:surf-reparametrization
1. $\tilde{\mathbf{r}}(r, \theta) = (r\cos\theta, \ r\sin\theta, \ r^2)$, nên $\tilde{\mathbf{r}}_r = (\cos\theta, \sin\theta, 2r)$ và $\tilde{\mathbf{r}}_\theta = (-r\sin\theta, r\cos\theta, 0)$. Tích có hướng của chúng là $(-2r^2 \cos\theta, \ -2r^2 \sin\theta, \ r)$. Mảnh đồ thị có $\mathbf{N} = (-2x, -2y, 1)$, và tại $(r\cos\theta, r\sin\theta)$ vectơ này bằng $(-2r\cos\theta, -2r\sin\theta, 1)$. Nhân nó với $\det D\boldsymbol{\phi} = r$, ta được đúng vectơ trên.
2. Tọa độ thứ ba $r$ dương khi $r > 0$, nên $\tilde{\mathbf{r}}$ cảm sinh định hướng lên trên.
:::

## Bài tập

::: solution exr:surf-normal-compute
1. $\mathbf{r}_u = (1, 0, 2)$ và $\mathbf{r}_v = (0, 1, 3)$, nên $\mathbf{N} = (-2, -3, 1)$ và $\lVert \mathbf{N} \rVert = \sqrt{14}$. Mặt phẳng là đồ thị của $2x + 3y$, và kết quả khớp với @eq:surf-graph-normal.
2. $\mathbf{r}_u = (\cos v, \sin v, 2u)$ và $\mathbf{r}_v = (-u \sin v, u \cos v, 0)$, nên $\mathbf{N} = (-2u^2 \cos v, \ -2u^2 \sin v, \ u)$ và $\lVert \mathbf{N} \rVert = |u| \sqrt{1 + 4u^2}$.
3. $\mathbf{r}_u = (\cos v, \sin v, 0)$ và $\mathbf{r}_v = (-u \sin v, u \cos v, 1)$, nên $\mathbf{N} = (\sin v, \ -\cos v, \ u)$ và $\lVert \mathbf{N} \rVert = \sqrt{1 + u^2}$.
:::

::: solution exr:surf-cone-area
1. Theo @ex:surf-revolution-normal, $\lVert \mathbf{N} \rVert = \sqrt{2} \, s$, nên diện tích bằng $\int_0^{2\pi} \int_0^h \sqrt{2} \, s \, ds \, d\theta = \sqrt{2} \pi h^2$.
2. Hình quạt có bán kính $\ell$ và độ dài cung $2\pi\rho$, bằng độ dài của đường tròn đáy. Diện tích của một hình quạt bằng $\tfrac{1}{2}$ nhân bán kính nhân độ dài cung, nên diện tích bằng $\pi\rho\ell$. Với mặt nón ở phần 1, $\rho = h$ và $\ell = \sqrt{2} h$, và ta lại được $\sqrt{2}\pi h^2$.
3. Đường cong sinh $g(t) = a \sin t$, $h(t) = a \cos t$ có $\sqrt{g'^2 + h'^2} = a$, nên diện tích bằng $2\pi \int_0^\pi a \sin t \cdot a \, dt = 4\pi a^2$.
:::

::: solution exr:surf-graph-area
1. $\sqrt{1 + 4 + 4} = 3$, và hình vuông có diện tích 1, nên diện tích bằng 3.
2. $\sqrt{1 + y^2 + x^2}$, và trong tọa độ cực ta có $\int_0^{2\pi} \int_0^1 \sqrt{1 + r^2} \, r \, dr \, d\theta = 2\pi \cdot \tfrac{1}{3} \big( 2^{3/2} - 1 \big) = \tfrac{2\pi}{3} \big( 2\sqrt{2} - 1 \big) \approx 3.829$.
3. $f_x = \sqrt{x}$ và $f_y = \sqrt{y}$, nên diện tích bằng $\int_0^1 \int_0^1 \sqrt{1 + x + y} \, dx \, dy$. Tích phân trong bằng $\tfrac{2}{3} \big( (2 + y)^{3/2} - (1 + y)^{3/2} \big)$, và tích phân ngoài cho
$$ \tfrac{2}{3} \cdot \tfrac{2}{5} \Big( \big( 3^{5/2} - 2^{5/2} \big) - \big( 2^{5/2} - 1 \big) \Big) = \tfrac{4}{15} \big( 9\sqrt{3} - 8\sqrt{2} + 1 \big) \approx 1.4066 . $$
:::

::: solution exr:surf-regular
1. $\mathbf{r}_u = (1, 1, v)$ và $\mathbf{r}_v = (1, -1, u)$ cho $\mathbf{N} = (u + v, \ v - u, \ -2)$, vectơ này không bao giờ bằng $\mathbf{0}$. Hai tọa độ đầu $u + v$ và $u - v$ xác định $u$ và $v$, nên ánh xạ là đơn ánh. Đây là một mảnh mặt chính quy.
2. $\mathbf{N} = (\cos u, \sin u, 0) \ne \mathbf{0}$, nhưng ánh xạ không đơn ánh ở bên trong miền: $\mathbf{r}(\pi/2, 1/2) = \mathbf{r}(5\pi/2, 1/2)$. Nó phủ mặt trụ hai lần.
3. $\mathbf{r}_u = (2u, 0, 0)$ và $\mathbf{r}_v = (0, 1, 0)$ cho $\mathbf{N} = (0, 0, 2u)$, vectơ này bằng $\mathbf{0}$ trên đoạn thẳng $u = 0$ nằm bên trong miền. Ánh xạ cũng không đơn ánh, vì $\mathbf{r}(u, v) = \mathbf{r}(-u, v)$.
:::

::: solution exr:surf-torus-area
Theo @ex:surf-torus-normal, nửa ngoài có diện tích
$$ \int_0^{2\pi} \int_{-\pi/2}^{\pi/2} a (R + a \cos v) \, dv \, du = 2\pi a (\pi R + 2a) , $$
và nửa trong có diện tích $2\pi a (\pi R - 2a)$, vì $\int_{\pi/2}^{3\pi/2} \cos v \, dv = -2$. Nửa ngoài lớn hơn $8\pi a^2$. Các điểm của nó ở xa trục hơn, nên các đường tròn quanh trục đi qua chúng dài hơn. Tổng bằng $4\pi^2 a R$.
:::

::: solution exr:surf-radial-flux
1. Trên mặt cầu, $\mathbf{F} \cdot \mathbf{n} = (\mathbf{x}/a^p) \cdot (\mathbf{x}/a) = a^{1 - p}$, nên thông lượng bằng $a^{1 - p} \cdot 4\pi a^2 = 4\pi a^{3 - p}$. Thông lượng không phụ thuộc vào $a$ khi và chỉ khi $p = 3$, đó là trường nghịch đảo bình phương của @ex:surf-inverse-square.
2. Trên mặt bên $\mathbf{n} = (x, y, 0)/a$ và $\mathbf{F} \cdot \mathbf{n} = a$, nên mặt bên cho $a \cdot 2\pi a h = 2\pi a^2 h$. Trên đáy trên $\mathbf{n} = \mathbf{e}_3$ và $\mathbf{F} \cdot \mathbf{n} = h$, và đáy này cho $\pi a^2 h$. Trên đáy dưới $\mathbf{n} = -\mathbf{e}_3$ và $\mathbf{F} \cdot \mathbf{n} = -z = 0$. Tổng bằng $3\pi a^2 h$, gấp ba lần thể tích, như với hình lập phương của @ex:surf-cube-flux.
:::

::: solution exr:surf-integral-practice
1. $x^2 + y^2 = a^2 \sin^2\varphi$, nên tích phân bằng $\int_0^{2\pi} \int_0^\pi a^2 \sin^2\varphi \cdot a^2 \sin\varphi \, d\varphi \, d\theta = 2\pi a^4 \cdot \tfrac{4}{3} = \tfrac{8\pi a^4}{3}$, như trong @chk:surf-integral.
2. Với mảnh của @ex:surf-cylinder-cone, $z = s$ và $dS = \sqrt{2} \, s \, ds \, d\theta$, nên tích phân bằng $2\pi \sqrt{2} \int_0^1 s^2 \, ds = \tfrac{2\sqrt{2}\pi}{3}$.
3. $\sqrt{x^2 + y^2} = u$ và $dS = \sqrt{1 + u^2} \, du \, dv$, nên tích phân bằng $2\pi \int_0^1 u \sqrt{1 + u^2} \, du = \tfrac{2\pi}{3} \big( 2\sqrt{2} - 1 \big)$.
:::

::: solution exr:surf-flux-graph
1. Ở đây $f_x = -2x$ và $f_y = -2y$, nên $-P f_x - Q f_y + R = 2x^2 + 2y^2 + (1 - x^2 - y^2) = 1 + x^2 + y^2$. Trên hình tròn đơn vị, $\int_0^{2\pi} \int_0^1 (1 + r^2) \, r \, dr \, d\theta = 2\pi \big( \tfrac{1}{2} + \tfrac{1}{4} \big) = \tfrac{3\pi}{2}$.
2. Trên hình tròn $\mathbf{n} = -\mathbf{e}_3$ và $\mathbf{F} \cdot \mathbf{n} = -z = 0$, nên thông lượng bằng 0.
3. Tổng thông lượng hướng ra ngoài là $3\pi/2$, gấp ba lần thể tích $\pi/2$ của khối.
:::

::: solution exr:surf-helicoid-area
Theo @exr:surf-normal-compute, $\lVert \mathbf{N} \rVert = \sqrt{1 + u^2}$, nên diện tích bằng
$$ 2\pi \int_0^1 \sqrt{1 + u^2} \, du = \pi \big( \sqrt{2} + \ln(1 + \sqrt{2}) \big) \approx 7.2118 . $$
:::

::: solution exr:surf-area-compute
1. Phần kiểm thử của `Area` in ra các sai số $2.09 \cdot 10^{-1}$, $5.18 \cdot 10^{-2}$, $1.29 \cdot 10^{-2}$ và $3.23 \cdot 10^{-3}$ với $m = 10, 20, 40, 80$. Mỗi lần $m$ tăng gấp đôi thì sai số giảm khoảng 4 lần, nên sai số gần bằng $21/m^2$.
2. Hàm $\sqrt{1 + \cos^2 x \sin^2 y + \sin^2 x \cos^2 y}$ trên $[0, \pi]^2$ cho diện tích $12.045$, chính xác đến ba chữ số thập phân, với vài trăm ô trên mỗi cạnh. Hình vuông có diện tích $\pi^2 \approx 9.870$.
:::

::: hint exr:surf-schwarz-lantern
1. Dùng $\sqrt{1 + k^2} \ge k$. Với $n = m^3$, viết $1 - \cos(\pi/m) = 2 \sin^2(\pi/(2m))$. Khi đó $m^2 (1 - \cos(\pi/m)) \to \pi^2/2$, nên $n (1 - \cos(\pi/m))$ gần bằng $\pi^2 m/2$, đại lượng này dần tới $\infty$, trong khi $2m \sin(\pi/m) \to 2\pi$.
2. $n_m / m^2 \to c$, nên $n_m (1 - \cos(\pi/m)) \to c \pi^2/2$. Hàm $c \mapsto 2\pi\sqrt{1 + c^2\pi^4/4}$ liên tục và tăng trên $[0, \infty)$, có giá trị $2\pi$ tại $c = 0$, và dần tới $\infty$. Với chính giá trị $2\pi$, hãy lấy $n = m$.
3. Trong chứng minh của @prop:schwarz-lantern, cạnh đáy có phương nằm ngang $\mathbf{t}$ và vectơ chiều cao là $(1 - \cos(\pi/m)) \mathbf{e} + \tfrac{1}{n} \mathbf{e}_3$, trong đó $\mathbf{e}$ là vectơ đơn vị nằm ngang đi từ trục đến trung điểm của cạnh đáy. Pháp tuyến của mặt tam giác là một bội của $\tfrac{1}{n} \mathbf{e} - (1 - \cos(\pi/m)) \mathbf{e}_3$, và pháp tuyến của mặt trụ tại đó là $\mathbf{e}$. Vậy $\cos\alpha_m = 1 / \sqrt{1 + n^2 (1 - \cos(\pi/m))^2}$, đại lượng này dần tới 0 khi $n = m^3$.
:::

::: hint exr:surf-pappus
1. Theo @eq:surf-revolution-area, diện tích bằng $2\pi \int_c^d g \sqrt{g'^2 + h'^2} \, dt = 2\pi \ell \bar{g}$.
2. Đường tròn bán kính $a$ tâm $(R, 0)$ có độ dài $2\pi a$, và theo tính đối xứng, trọng tâm của nó cách trục một khoảng $\bar{g} = R$. Diện tích bằng $2\pi R \cdot 2\pi a$.
3. Đường cong sinh là một đoạn thẳng có độ dài $\ell$, có trung điểm cách trục một khoảng $(\rho_1 + \rho_2)/2$. Diện tích bằng $\pi (\rho_1 + \rho_2) \ell$.
:::

::: hint exr:surf-level-set-normal
1. Theo quy tắc dây chuyền, đạo hàm của $G(x, y, f(x, y))$ theo $x$ là $G_x + G_z f_x = 0$.
2. Theo phần 1, $(-f_x, -f_y, 1) = (G_x, G_y, G_z)/G_z$. Độ dài của vectơ này là $\lVert \nabla G \rVert / |G_z|$, và @prop:graph-surface-area cho phần tử diện tích.
3. $\nabla G = 2(x, y, z)$ có độ dài $2a$, và $G_z = 2z$. Vậy $dS = (a/z) \, dx \, dy = a / \sqrt{a^2 - x^2 - y^2} \, dx \, dy$ trên nửa trên, như trong @ex:surf-hemisphere-graph.
:::

::: hint exr:surf-full-twist
1. $\cos 2\pi = 1$ và $\sin 2\pi = 0$.
2. Tại $v = 0$, $\mathbf{r}_u = (-2\sin u, 2\cos u, 0)$ và $\mathbf{r}_v = (\cos^2 u, \ \cos u \sin u, \ \sin u)$. Khi đó $\mathbf{N}(u, 0) = 2 \big( \sin u \cos u, \ \sin^2 u, \ -\cos u \big)$, vectơ này bằng $(0, 0, -2)$ với $u = 0$ và với $u = 2\pi$.
3. Công thức của $\mathbf{r}$ có chu kỳ $2\pi$ theo $u$, và các đạo hàm riêng của nó cũng vậy. Vậy $\mathbf{N}(2\pi, v) = \mathbf{N}(0, v)$, và hai điểm tham số của đường nối cho cùng một vectơ pháp tuyến đơn vị. Trong chứng minh của @prop:mobius-not-orientable, bước $\mathbf{N}(2\pi, 0) = -\mathbf{N}(0, 0)$ không còn đúng.
:::

::: hint exr:surf-cross-lean
Với phần 1, `cross_anticomm u v` cho `-(u ⨯₃ v) = v ⨯₃ u`; hãy dùng dạng đối xứng của nó. `dot_self_cross` cho ngay khẳng định thứ hai. Với phần 2, `cross_dot_cross u v u v` cho $(\mathbf{u} \cdot \mathbf{u})(\mathbf{v} \cdot \mathbf{v}) - (\mathbf{u} \cdot \mathbf{v})(\mathbf{v} \cdot \mathbf{u})$; hãy viết lại $\mathbf{v} \cdot \mathbf{u}$ bằng `dotProduct_comm` và kết thúc bằng `ring`. Phần 3 chính là `crossProduct_ne_zero_iff_linearIndependent` trên trường `ℝ`, trong đó hai vectơ tạo thành họ `![u, v]`.
:::

::: hint exr:surf-hat-box
Tham số hóa mặt cầu bỏ hai cực bằng góc $\theta$ và độ cao $z$: $\mathbf{r}(\theta, z) = \big( \sqrt{a^2 - z^2} \cos\theta, \ \sqrt{a^2 - z^2} \sin\theta, \ z \big)$ với $-a < z < a$. Đây là một mặt tròn xoay với $g(z) = \sqrt{a^2 - z^2}$ và $h(z) = z$. Theo @eq:surf-revolution-normal, $\lVert \mathbf{N} \rVert = g \sqrt{g'^2 + 1} = a$. Mặt trụ có mảnh $(a\cos\theta, a\sin\theta, z)$, cũng với $\lVert \mathbf{N} \rVert = a$, và $T$ biến điểm có tham số $(\theta, z)$ trên mặt cầu thành điểm có cùng tham số trên $Z$. Vậy một miền của mặt cầu với tập tham số $E$ và ảnh của nó đều có diện tích $\iint_E a \, dA$. Với đới cầu, $E = [0, 2\pi] \times [c, d]$. Khi $c = -a$ hoặc $d = a$, mảnh không thuộc lớp $C^1$ tại các cực, và bạn lấy giới hạn như trong @ex:surf-hemisphere-graph.
:::
