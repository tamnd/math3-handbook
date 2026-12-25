---
title: Mô hình hyperboloid
source: content/G2-classical-geometry/10-hyperboloid/02-hyb-model.md
source_hash: "22b556b2"
translator: agent
reviewed_by: ""
---

Mặt cầu đơn vị là tập các vectơ với $x \cdot x = 1$. Họ hàng của nó với dạng Lorentz là tập với $\langle x, x \rangle = -1$. Tập này có hai tầng, và ta giữ một tầng.

::: definition def:hyb-hyperboloid (Mô hình hyperboloid)
**Mô hình hyperboloid** của mặt phẳng hyperbolic là tập
$$\mathbf{H}^2 = \{ x \in \mathbb{R}^3 : \langle x, x \rangle = -1, \ x_3 > 0 \},$$
với khoảng cách của @def:hyb-distance và các đường thẳng của @def:hyb-line.
:::

::: lean def:hyb-hyperboloid
:::

Phía trên mỗi điểm $(x_1, x_2)$ của mặt phẳng có đúng một điểm $(x_1, x_2, \sqrt{1 + x_1^2 + x_2^2})$ của $\mathbf{H}^2$. Điểm thấp nhất $e_3 = (0, 0, 1)$ đóng vai trò gốc tọa độ.

## Khoảng cách

Cho $x$ và $y$ nằm trong $\mathbf{H}^2$. Theo @thm:hyb-reverse-cauchy-schwarz, $\langle x, y \rangle^2 \ge 1$ và $\langle x, y \rangle < 0$, nên $-\langle x, y \rangle \ge 1$. Hàm $\cosh$ biến $[0, \infty)$ lên $[1, \infty)$ và đồng biến ở đó (@def:cosh). Hàm ngược của nó là $\operatorname{arcosh}$.

::: definition def:hyb-distance (Khoảng cách)
Khoảng cách của hai điểm $x$ và $y$ của $\mathbf{H}^2$ là số $d(x, y) \ge 0$ với
$$\cosh d(x, y) = -\langle x, y \rangle.$$
:::

::: lean def:hyb-distance
:::

Khoảng cách bằng $0$ khi và chỉ khi dấu bằng xảy ra trong @thm:hyb-reverse-cauchy-schwarz. Khi đó $y = a x$, và $\langle y, y \rangle = -1$ cùng $y_3 > 0$ buộc $a = 1$. Bất đẳng thức tam giác là @thm:hyb-triangle-inequality dưới đây.

::: example ex:hyb-distance (Các điểm dọc theo một nhánh)
Cho $p(t) = (\sinh t, 0, \cosh t)$, là một điểm của $\mathbf{H}^2$ với mỗi số thực $t$. Khi đó
$$-\langle p(s), p(t) \rangle = \cosh s \cosh t - \sinh s \sinh t = \cosh(t - s),$$
nên $d(p(s), p(t)) = |t - s|$. Nhánh của @fig:hyb-light-cone được vạch ra với tốc độ đơn vị.
:::

## Đường thẳng

Trên mặt cầu, một đường tròn lớn được cắt ra bởi một mặt phẳng qua $0$. Ở đây ta lấy cùng các đường thẳng như vậy.

::: definition def:hyb-line (Đường thẳng hyperbolic)
Một **đường thẳng hyperbolic** là một tập khác rỗng $\mathbf{H}^2 \cap W$, trong đó $W$ là một mặt phẳng qua $0$.
:::

::: lean def:hyb-line
:::

Một mặt phẳng qua $0$ là $\{ x : a \cdot x = 0 \}$ với một $a \ne 0$ nào đó. Với $n = J a$, nó là $n^{\perp}$, và ta gọi $n$ là một pháp vectơ của đường thẳng $\mathbf{H}^2 \cap n^{\perp}$.

::: proposition prop:hyb-line-normal (Pháp vectơ của đường thẳng) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $n \ne 0$. Mặt phẳng $n^{\perp}$ gặp $\mathbf{H}^2$ khi và chỉ khi $n$ có kiểu không gian.
:::

::: proof
Nếu $n^{\perp}$ chứa một điểm $x$ của $\mathbf{H}^2$, thì $n$ nằm trong $x^{\perp}$, và $n$ có kiểu không gian theo @lem:hyb-complement. Ngược lại, cho $n$ có kiểu không gian. Một cơ sở trực giao của $n^{\perp}$ (@thm:form-orthogonal-basis), cùng với $n$, là một cơ sở trực giao của $\mathbb{R}^3$. Theo luật quán tính Sylvester, nó có một vectơ $v$ với $\langle v, v \rangle < 0$, và $v \ne n$. Một bội của $v$ là một điểm của $\mathbf{H}^2$ nằm trong $n^{\perp}$.
:::

Từ đây, một pháp vectơ là một pháp vectơ đơn vị, với $\langle n, n \rangle = 1$. Nó được xác định sai khác dấu, và ta viết $L_n$ cho đường thẳng có pháp vectơ $n$ (@fig:hyb-lines).

::: figure fig:hyb-lines {fig=g2-hyb-lines width=0.72}
Mặt phẳng có pháp vectơ $m = (\cosh 0.6, 0, \sinh 0.6)$ cắt tầng theo một đường thẳng hyperbolic qua $p = (\sinh 0.6, 0, \cosh 0.6)$. Pháp vectơ nằm ngoài nón ánh sáng. Theo nghĩa Euclid, nó không vuông góc với mặt phẳng.
:::

Cho $p$ nằm trên $L_n$. Đường thẳng $n^{\perp} \cap p^{\perp}$ chứa một vectơ $u$ với $\langle u, u \rangle = 1$, theo @lem:hyb-complement, và $p$ và $u$ sinh ra $n^{\perp}$. Một vectơ $a p + b u$ nằm trong $\mathbf{H}^2$ khi $b^2 - a^2 = -1$ và $a > 0$, theo phần 2 của @thm:hyb-reverse-cauchy-schwarz. Vậy
$$L_n = \{ \gamma(t) = \cosh t \, p + \sinh t \, u : t \in \mathbb{R} \},$$
và như trong @ex:hyb-distance, $d(\gamma(s), \gamma(t)) = |t - s|$. Mỗi đường thẳng là một bản sao của $\mathbb{R}$.

::: proposition prop:hyb-unique-line (Đường thẳng qua hai điểm) {lean="none: thư viện này chưa phát biểu kết quả này"}
Qua hai điểm phân biệt $x$ và $y$ của $\mathbf{H}^2$ có đúng một đường thẳng hyperbolic. Một pháp vectơ của nó là $J(x \times y)$, chuẩn hóa để $\langle n, n \rangle = 1$.
:::

::: proof
Hai điểm không phải là bội của nhau, nên chúng sinh ra một mặt phẳng qua $0$. Với $n = J(x \times y)$, ta có $\langle n, x \rangle = (x \times y) \cdot x = 0$, và tương tự $\langle n, y \rangle = 0$. Tích có hướng khác $0$ (@def:cross-product).
:::

## Góc và bất đẳng thức tam giác

Cho $x \ne y$ là hai điểm cách nhau một khoảng $a$. Vectơ $x + \langle x, y \rangle y$ nằm trong $y^{\perp}$, và dạng của nó với chính nó là $\langle x, y \rangle^2 - 1 = \sinh^2 a$. Vậy
$$x = \cosh a \, y + \sinh a \, u$$
với một vectơ đơn vị $u$ của $y^{\perp}$, là hướng từ $y$ tới $x$. Trên $y^{\perp}$, dạng là một tích trong.

::: definition def:hyb-angle (Góc)
Cho $x$ và $z$ là các điểm khác $y$, với các hướng $u$ và $v$ từ $y$. Góc tại $y$ giữa các đoạn thẳng tới $x$ và tới $z$ là số $\theta$ trong $[0, \pi]$ với $\cos \theta = \langle u, v \rangle$.
:::

::: lean def:hyb-angle
:::

::: theorem thm:hyb-triangle-inequality (Bất đẳng thức tam giác) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với các điểm $x$, $y$, $z$ của $\mathbf{H}^2$, với $a = d(y, x)$, $b = d(y, z)$ và góc $\theta$ tại $y$,
$$\cosh d(x, z) = \cosh a \cosh b - \sinh a \sinh b \cos \theta.$$
Vậy $d(x, z) \le d(x, y) + d(y, z)$, với dấu bằng khi và chỉ khi $y$ nằm trên đường thẳng qua $x$ và $z$, ở giữa chúng.
:::

::: proof
Với $a, b > 0$, viết $x = \cosh a \, y + \sinh a \, u$ và $z = \cosh b \, y + \sinh b \, v$. Vì $u$ và $v$ nằm trong $y^{\perp}$, tích $-\langle x, z \rangle$ bằng vế phải. Bây giờ $\langle u, v \rangle \ge -1$, với dấu bằng chỉ khi $v = -u$. Vậy $\cosh d(x, z) \le \cosh(a + b)$. Dấu bằng đặt $x$ và $z$ trên đường thẳng $\cosh t \, y + \sinh t \, u$, tại $t = a$ và $t = -b$.
:::

Vậy $d$ là một mêtric. Công thức trên là định lý côsin hyperbolic, nền tảng của @sec:hyb-trigonometry.

::: check chk:hyb-model
1. Tìm điểm của $\mathbf{H}^2$ phía trên $(0, 1)$, và khoảng cách của nó tới $e_3$.
2. Tìm một pháp vectơ đơn vị của đường thẳng qua $e_3$ và $(\sinh 1, 0, \cosh 1)$.
3. $(0, 0, 1)$ có phải là pháp vectơ của một đường thẳng hyperbolic không? Còn $(1, 1, 1)$ thì sao?
:::
