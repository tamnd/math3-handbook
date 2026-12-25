---
title: Bài tập
source: content/N2-multivariable-calculus/14-surfaces/exercises.md
source_hash: "6ffa46fe"
translator: agent
reviewed_by: ""
---

::: exercise exr:surf-normal-compute {level=1}
Tính vectơ pháp tuyến $\mathbf{N} = \mathbf{r}_u \times \mathbf{r}_v$ và độ dài của nó.

1. Mặt phẳng $\mathbf{r}(u, v) = (u, \ v, \ 2u + 3v)$.
2. Paraboloid $\mathbf{r}(u, v) = (u \cos v, \ u \sin v, \ u^2)$.
3. Mặt đinh ốc $\mathbf{r}(u, v) = (u \cos v, \ u \sin v, \ v)$.
:::

::: exercise exr:surf-cone-area {level=1}
1. Dùng mảnh của @ex:surf-cylinder-cone để tính diện tích của mặt nón $z = \sqrt{x^2 + y^2}$, $0 \le z \le h$.
2. Cắt mặt nón dọc theo một đường thẳng đi ra từ đỉnh rồi trải phẳng nó ra. Ta được một hình quạt của hình tròn có bán kính bằng độ dài đường sinh $\ell$ của mặt nón. Chứng minh rằng diện tích của hình quạt bằng $\pi \rho \ell$, trong đó $\rho$ là bán kính của đường tròn đáy, và so sánh với phần 1.
3. Tính diện tích của mặt cầu bán kính $a$ bằng công thức @eq:surf-revolution-area cho mặt tròn xoay.
:::

::: exercise exr:surf-graph-area {level=1}
Tính diện tích của đồ thị.

1. $z = 1 + 2x + 2y$ trên hình vuông $[0, 1]^2$.
2. $z = xy$ trên hình tròn đơn vị.
3. $z = \tfrac{2}{3} \big( x^{3/2} + y^{3/2} \big)$ trên hình vuông $[0, 1]^2$.
:::

::: exercise exr:surf-regular {level=1}
Hãy xác định xem ánh xạ có phải là một mảnh mặt chính quy không. Nếu không, hãy chỉ ra điều kiện nào không thỏa mãn, và tại đâu.

1. $\mathbf{r}(u, v) = (u + v, \ u - v, \ uv)$ trên $[0, 1]^2$.
2. $\mathbf{r}(u, v) = (\cos u, \ \sin u, \ v)$ trên $[0, 4\pi] \times [0, 1]$.
3. $\mathbf{r}(u, v) = (u^2, \ v, \ 0)$ trên $[-1, 1] \times [0, 1]$.
:::

::: exercise exr:surf-torus-area {level=2}
Mặt xuyến @eq:surf-torus có một nửa ngoài, ứng với $-\pi/2 \le v \le \pi/2$, và một nửa trong, ứng với $\pi/2 \le v \le 3\pi/2$. Tính diện tích của mỗi nửa. Nửa nào lớn hơn, và vì sao? Kiểm tra rằng tổng của chúng bằng $4\pi^2 a R$.
:::

::: exercise exr:surf-radial-flux {level=2}
1. Cho $p$ là một số thực và $\mathbf{F}(\mathbf{x}) = \mathbf{x} / \lVert \mathbf{x} \rVert^p$. Tính thông lượng của $\mathbf{F}$ đi ra khỏi mặt cầu bán kính $a$. Với giá trị nào của $p$ thì thông lượng không phụ thuộc vào $a$?
2. Tính thông lượng của $\mathbf{F}(x, y, z) = (x, y, z)$ đi ra khỏi mặt trụ kín $x^2 + y^2 \le a^2$, $0 \le z \le h$, gồm mặt bên và hai hình tròn đáy. So sánh nó với thể tích của khối trụ.
:::

::: exercise exr:surf-integral-practice {level=2}
Tính các tích phân mặt.

1. $\iint_S (x^2 + y^2) \, dS$, trong đó $S$ là mặt cầu bán kính $a$. Dùng mảnh của @ex:surf-sphere, và so sánh với @chk:surf-integral.
2. $\iint_S z \, dS$, trong đó $S$ là mặt nón $z = \sqrt{x^2 + y^2}$, $0 \le z \le 1$.
3. $\iint_S \sqrt{x^2 + y^2} \, dS$, trong đó $S$ là mặt đinh ốc của @exr:surf-normal-compute với $0 \le u \le 1$ và $0 \le v \le 2\pi$.
:::

::: exercise exr:surf-flux-graph {level=2}
Cho $S$ là phần của paraboloid $z = 1 - x^2 - y^2$ với $z \ge 0$, định hướng lên trên, và cho $\mathbf{F}(x, y, z) = (x, y, z)$.

1. Tính $\iint_S \mathbf{F} \cdot d\mathbf{S}$ bằng @eq:surf-graph-flux.
2. Tính thông lượng của $\mathbf{F}$ qua hình tròn đơn vị trong mặt phẳng $z = 0$, định hướng xuống dưới.
3. Hai mặt này cùng bao một khối. So sánh tổng thông lượng hướng ra ngoài với thể tích $\pi/2$ của khối đó.
:::

::: exercise exr:surf-helicoid-area {level=2}
Tính diện tích của mặt đinh ốc $\mathbf{r}(u, v) = (u \cos v, \ u \sin v, \ v)$ với $0 \le u \le 1$ và $0 \le v \le 2\pi$. Bạn có thể dùng
$$ \int \sqrt{1 + u^2} \, du = \tfrac{1}{2} \Big( u \sqrt{1 + u^2} + \ln \big( u + \sqrt{1 + u^2} \big) \Big) . $$
:::

::: exercise exr:surf-area-compute {level=2 compute=true}
Dùng hàm `Area` của các ví dụ, hoặc tự viết một chương trình cho công thức trung điểm.

1. Tính diện tích của ellipsoid $x^2/4 + y^2/4 + z^2 = 1$ với mảnh $(2 \sin\varphi \cos\theta, \ 2 \sin\varphi \sin\theta, \ \cos\varphi)$ cho $m = n = 10, 20, 40, 80$. So sánh với giá trị đúng $34.6875\ldots$, và ước lượng xem sai số phụ thuộc vào $m$ như thế nào.
2. Tính diện tích của đồ thị của $\sin x \sin y$ trên hình vuông $[0, \pi]^2$, chính xác đến ba chữ số thập phân. So sánh nó với diện tích $\pi^2$ của hình vuông.
:::

::: exercise exr:surf-schwarz-lantern {level=3}
Cho $A(m, n)$ là diện tích của đèn lồng Schwarz của @prop:schwarz-lantern.

1. Chứng minh rằng $A(m, n) \ge 2mn \sin(\pi/m) (1 - \cos(\pi/m))$, và suy ra $A(m, m^3) \to \infty$ khi $m \to \infty$.
2. Cho $c > 0$ và cho $n_m$ là số tự nhiên gần $c m^2$ nhất. Chứng minh rằng $A(m, n_m) \to 2\pi \sqrt{1 + c^2 \pi^4/4}$. Suy ra mỗi số $\ge 2\pi$ là giới hạn của diện tích của một dãy đèn lồng có các tam giác nhỏ dần tùy ý.
3. Cho $\alpha_m$ là góc giữa vectơ pháp tuyến đơn vị của một tam giác của $L(m, m^3)$ và pháp tuyến của mặt trụ tại trung điểm cạnh đáy của tam giác đó. Chứng minh rằng $\alpha_m \to \pi/2$.
:::

::: exercise exr:surf-pappus {level=3}
Cho $(g(t), h(t))$ với $c \le t \le d$ là một đường cong chính quy thuộc lớp $C^1$ trong nửa mặt phẳng $x \ge 0$ của mặt phẳng $xz$, có độ dài $\ell$. Trọng tâm của đường cong cách trục một khoảng $\bar{g} = \frac{1}{\ell} \int_c^d g(t) \sqrt{g'^2 + h'^2} \, dt$.

1. Chứng minh định lý Pappus: mặt tròn xoay sinh bởi đường cong có diện tích $2\pi \bar{g} \, \ell$.
2. Dùng định lý này để tìm diện tích của mặt xuyến mà không cần tính tích phân.
3. Tìm diện tích mặt bên của một mặt nón bị cắt cụt (hình nón cụt) có các bán kính $\rho_1$ và $\rho_2$ và độ dài đường sinh $\ell$.
:::

::: exercise exr:surf-level-set-normal {level=3}
Cho $G$ thuộc lớp $C^1$ trên một tập mở của $\mathbb{R}^3$, và giả sử rằng gần một điểm, tập mức $G(x, y, z) = 0$ là đồ thị của một hàm $z = f(x, y)$ thuộc lớp $C^1$, với $G_z \ne 0$ tại đó.

1. Lấy đạo hàm của đẳng thức $G(x, y, f(x, y)) = 0$ để chứng minh rằng $f_x = -G_x/G_z$ và $f_y = -G_y/G_z$.
2. Chứng minh rằng pháp tuyến $(-f_x, -f_y, 1)$ của đồ thị là một bội của $\nabla G$, và $dS = \lVert \nabla G \rVert / |G_z| \, dx \, dy$.
3. Áp dụng điều này cho $G = x^2 + y^2 + z^2 - a^2$, và so sánh với @ex:surf-hemisphere-graph.
:::

::: exercise exr:surf-full-twist {level=3}
Thay đổi dải Möbius @eq:surf-mobius sao cho đoạn thẳng quay trọn một vòng: cho
$$ \mathbf{r}(u, v) = \big( (2 + v \cos u) \cos u, \ (2 + v \cos u) \sin u, \ v \sin u \big) , \quad (u, v) \in [0, 2\pi] \times \big[ -\tfrac{1}{2}, \tfrac{1}{2} \big] . $$

1. Chứng minh rằng $\mathbf{r}(2\pi, v) = \mathbf{r}(0, v)$, nên hai đầu được dán lại mà không bị xoắn.
2. Tính $\mathbf{N}(u, 0)$ trên đường tròn ở giữa, và chứng minh rằng $\mathbf{N}(2\pi, 0) = \mathbf{N}(0, 0)$.
3. Giả sử $\mathbf{N}(u, v) \ne \mathbf{0}$ trên miền xác định. Chứng minh rằng $\mathbf{N}/\lVert \mathbf{N} \rVert$ là một định hướng của dải này. Với dải này, chứng minh của @prop:mobius-not-orientable hỏng ở chỗ nào?
:::

::: exercise exr:surf-cross-lean {level=3 lean=true}
Trong Mathlib, tích có hướng của hai vectơ `u v : Fin 3 → R` là `crossProduct u v` với ký hiệu `u ⨯₃ v` và tích vô hướng có ký hiệu `u ⬝ᵥ v` [@mathlib2026]. Hãy dùng các định lý sau: `cross_anticomm`, `dot_self_cross`, `cross_dot_cross` và `crossProduct_ne_zero_iff_linearIndependent` để phát biểu và chứng minh trong Lean các khẳng định dưới đây, cho các vectơ có tọa độ thực:

1. $\mathbf{v} \times \mathbf{u} = -(\mathbf{u} \times \mathbf{v})$ và $\mathbf{u} \cdot (\mathbf{u} \times \mathbf{v}) = 0$;
2. $(\mathbf{u} \times \mathbf{v}) \cdot (\mathbf{u} \times \mathbf{v}) = (\mathbf{u} \cdot \mathbf{u})(\mathbf{v} \cdot \mathbf{v}) - (\mathbf{u} \cdot \mathbf{v})^2$, đẳng thức làm cơ sở cho @prop:cross-orthogonal;
3. $\mathbf{u} \times \mathbf{v} \ne \mathbf{0}$ khi và chỉ khi $\mathbf{u}$ và $\mathbf{v}$ độc lập tuyến tính, đó là điều kiện của @def:regular-surface-patch.
:::

::: lean exr:surf-cross-lean
:::

::: exercise exr:surf-hat-box {level=4 source=heath1897}
Trong *On the Sphere and Cylinder*, Archimedes đã chứng minh rằng mặt cầu bán kính $a$ có cùng diện tích với mặt bên của hình trụ bán kính $a$ và chiều cao $2a$ bao quanh nó [@heath1897]. Hãy chứng minh dạng sau đây của định lý, mang tên định lý hộp mũ. Cho $Z$ là mặt trụ $x^2 + y^2 = a^2$, $-a \le z \le a$, và cho $T$ đưa mỗi điểm của mặt cầu khác hai cực theo phương nằm ngang ra xa trục $z$ lên $Z$:
$$ T(x, y, z) = \Big( \frac{a x}{\sqrt{x^2 + y^2}}, \ \frac{a y}{\sqrt{x^2 + y^2}}, \ z \Big) . $$
Chứng minh rằng $T$ bảo toàn diện tích: mỗi miền của mặt cầu có cùng diện tích với ảnh của nó trên $Z$. Suy ra một đới cầu nằm giữa hai mặt phẳng $z = c$ và $z = d$ có diện tích $2\pi a (d - c)$.
:::
