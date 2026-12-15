---
title: Lời giải
source: content/N2-multivariable-calculus/04-total-derivative/solutions.md
source_hash: "153b956c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tot-partial
$f_x = e^x \cos y$ và $f_y = -e^x \sin y$. Với đạo hàm theo hướng, đặt $\varphi(t) = f(t\cos\theta, t\sin\theta) = e^{t\cos\theta} \cos(t\sin\theta)$. Khi đó $\varphi'(t) = \cos\theta \, e^{t\cos\theta} \cos(t\sin\theta) - \sin\theta \, e^{t\cos\theta} \sin(t\sin\theta)$, nên $D_{\mathbf{u}} f(0, 0) = \varphi'(0) = \cos\theta$.
:::

::: answer chk:tot-not-enough
Với $\mathbf{u} = (1, -1)$ ta được $u_1^2/u_2 = -1$, và với $\mathbf{u} = (2, 1)$ ta được $4/1 = 4$. Trên đường thẳng $y = 0$ hàm $g$ bằng 0 tại mọi điểm, nên thu hẹp của nó trên đường thẳng này không đổi và liên tục. Hàm $g$ trên $\mathbb{R}^2$ vẫn không liên tục tại gốc tọa độ.
:::

::: answer chk:tot-derivative
$f(1 + h, 2 + k) - f(1, 2) = 2h + 4k + h^2 + k^2$. Với $T(h, k) = 2h + 4k$ sai số là $h^2 + k^2 = \lVert (h, k) \rVert^2$, và khi chia cho $\lVert (h, k) \rVert$ nó dần tới 0. Vậy $Df(1, 2)(h, k) = 2h + 4k$. Hàm $g$ không liên tục tại gốc tọa độ, nên theo @prop:differentiable-continuous-rn nó không khả vi tại đó.
:::

::: answer chk:tot-jacobian
Các hàng là các đạo hàm riêng của $x + y$, $xy$ và $e^x$: $(1 \;\; 1)$, $(y \;\; x)$ và $(e^x \;\; 0)$. Tại $(0, 1)$ ma trận là
$$ \begin{pmatrix} 1 & 1 \\ 1 & 0 \\ 1 & 0 \end{pmatrix} . $$
:::

::: answer chk:tot-c1
$f_x = 2xy\cos(x^2 y) + e^{x - y}$ và $f_y = x^2 \cos(x^2 y) - e^{x - y}$. Cả hai đều liên tục trên $\mathbb{R}^2$, nên $f$ thuộc lớp $C^1$ và khả vi tại mọi điểm theo @thm:c1-implies-differentiable. Tại gốc tọa độ $f_x = 1$ và $f_y = -1$, nên $Df(0, 0)(h, k) = h - k$.
:::

::: answer chk:tot-gradient
$\nabla f = (2x, 4y)$, bằng $(2, 2)$ tại $(1, 0.5)$. Hướng tăng nhanh nhất là $(1, 1)/\sqrt{2}$, và tốc độ lớn nhất là $\lVert (2, 2) \rVert = 2\sqrt{2}$. Vì $f(1, 0.5) = 1.5$, mặt phẳng tiếp xúc là $z = 1.5 + 2(x - 1) + 2(y - 0.5)$, hay $z = 2x + 2y - 1.5$.
:::

## Bài tập

::: solution exr:tot-partial-practice
1. $f_x = 3x^2 y^2 - 4y$ và $f_y = 2x^3 y - 4x + 5y^4$.
2. Theo quy tắc dây chuyền của N1, $f_x = \dfrac{1}{1 + y^2/x^2} \cdot \Big(-\dfrac{y}{x^2}\Big) = -\dfrac{y}{x^2 + y^2}$ và $f_y = \dfrac{1}{1 + y^2/x^2} \cdot \dfrac{1}{x} = \dfrac{x}{x^2 + y^2}$.
3. $\partial_1 f = 2xz \, e^{x^2 + y^2}$, $\partial_2 f = 2yz \, e^{x^2 + y^2}$ và $\partial_3 f = e^{x^2 + y^2}$.
4. $f(\mathbf{x}) = c_1 x_1 + \dots + c_n x_n$, nên $\partial_i f = c_i$ tại mọi điểm.
:::

::: solution exr:tot-gradient-practice
1. $f_x = 2xy + 1/(x + y)$ và $f_y = x^2 + 1/(x + y)$, nên $\nabla f(1, 1) = (5/2, \, 3/2)$.
2. $\nabla f = (y + z, \, x + z, \, x + y) = (5, 4, 3)$ tại $(1, 2, 3)$. Hàm này là một đa thức, nên nó khả vi, và @prop:directional-from-gradient áp dụng được với vectơ đơn vị $\mathbf{u} = (1, 1, 1)/\sqrt{3}$. Tốc độ là $(5 + 4 + 3)/\sqrt{3} = 4\sqrt{3}$.
3. $\nabla f = (3x^2 - 3, \, 2y)$, bằng $\mathbf{0}$ đúng tại $(1, 0)$ và $(-1, 0)$.
:::

::: solution exr:tot-tangent-plane-practice
1. $f(2, 1) = 3$, $f_x = 2x = 4$ và $f_y = -2y = -2$. Mặt phẳng là $z = 3 + 4(x - 2) - 2(y - 1)$.
2. $f(0, \pi/2) = 1$, $f_x = e^x \sin y = 1$ và $f_y = e^x \cos y = 0$. Mặt phẳng là $z = 1 + x$.
3. $f_x = y$ và $f_y = x$, nên mặt phẳng là $z = ab + b(x - a) + a(y - b) = bx + ay - ab$. Tại $(0, 0)$ nó là $z = 0$. Đồ thị cắt mặt phẳng này tại những nơi $xy = 0$, là hợp của trục $x$ và trục $y$.
:::

::: solution exr:tot-jacobian-practice
1. $J_{\mathbf{f}} = \begin{pmatrix} 2x & -2y \\ 2y & 2x \end{pmatrix}$, với định thức $4x^2 + 4y^2$.
2. $J_{\mathbf{f}} = \begin{pmatrix} 1 & 2 & 3 \\ yz & xz & xy \end{pmatrix}$.
3. $J_{\mathbf{f}}(t)$ là cột $(-\sin t, \, \cos t, \, 1)$, vận tốc của đường đinh ốc.
:::

::: solution exr:tot-polar-spherical
1. Theo @ex:tot-polar-jacobian,
$$ J_{\mathbf{P}}(2, \pi/3) = \begin{pmatrix} 1/2 & -\sqrt{3} \\ \sqrt{3}/2 & 1 \end{pmatrix} , \qquad \mathbf{P}(2, \pi/3) = (1, \sqrt{3}) . $$
Với $\mathbf{h} = (0.01, 0.02)$ ta được $J_{\mathbf{P}}\mathbf{h} \approx (-0.02964, \, 0.02866)$, nên $\mathbf{P}(2.01, \pi/3 + 0.02) \approx (0.97036, \, 1.76071)$. Giá trị đúng là $(0.96999, \, 1.76046)$.
2. Các cột của $J_{\mathbf{S}}$ là các đạo hàm riêng theo $\rho$, $\varphi$ và $\theta$:
$$ \partial_\rho \mathbf{S} = (\sin\varphi\cos\theta, \, \sin\varphi\sin\theta, \, \cos\varphi) , \qquad \partial_\varphi \mathbf{S} = (\rho\cos\varphi\cos\theta, \, \rho\cos\varphi\sin\theta, \, -\rho\sin\varphi) , $$
$$ \partial_\theta \mathbf{S} = (-\rho\sin\varphi\sin\theta, \, \rho\sin\varphi\cos\theta, \, 0) . $$
Ta khai triển định thức theo hàng thứ ba $(\cos\varphi, \, -\rho\sin\varphi, \, 0)$. Định thức con của phần tử thứ nhất là $\rho^2 \cos\varphi \sin\varphi (\cos^2\theta + \sin^2\theta) = \rho^2 \cos\varphi\sin\varphi$, và định thức con của phần tử thứ hai là $\rho \sin^2\varphi$. Vậy định thức là $\cos\varphi \cdot \rho^2 \cos\varphi\sin\varphi + \rho\sin\varphi \cdot \rho\sin^2\varphi = \rho^2 \sin\varphi$.
3. $\partial_\rho \mathbf{S} \cdot \partial_\varphi \mathbf{S} = \rho\sin\varphi\cos\varphi - \rho\cos\varphi\sin\varphi = 0$, và hai tích vô hướng còn lại triệt tiêu theo cùng cách, vì các số hạng chứa $\sin\theta\cos\theta$ triệt tiêu nhau. Các độ dài là 1, $\rho$ và $\rho|\sin\varphi|$. Tích của chúng $\rho^2 \sin\varphi$ là giá trị tuyệt đối của định thức với $0 \le \varphi \le \pi$, như phải thế với các cột trực giao.
:::

::: solution exr:tot-differentiable-not-c1
1. $|f(\mathbf{h})| \le \lVert \mathbf{h} \rVert^2$, nên $|f(\mathbf{h}) - f(\mathbf{0}) - 0| / \lVert \mathbf{h} \rVert \le \lVert \mathbf{h} \rVert \to 0$. Vậy @eq:tot-derivative đúng với $T = 0$.
2. Viết $r = \sqrt{x^2 + y^2}$, để $\partial r / \partial x = x/r$. Khi đó
$$ f_x(x, y) = 2x \sin(1/r) + r^2 \cos(1/r) \cdot \Big(-\frac{1}{r^2}\Big) \cdot \frac{x}{r} = 2x\sin(1/r) - \frac{x}{r}\cos(1/r) . $$
Với $x > 0$ và $y = 0$ biểu thức này là $2x\sin(1/x) - \cos(1/x)$. Tại $x = 1/(2k\pi)$ nó bằng $-1$, và tại $x = 1/((2k + 1)\pi)$ nó bằng $1$. Cả hai dãy đều dần tới 0, nên $f_x(x, 0)$ không có giới hạn khi $x \to 0^+$.
3. Trên tập mở $\mathbb{R}^2 \setminus \{\mathbf{0}\}$ cả hai đạo hàm riêng đều liên tục, theo công thức của phần 2 và công thức tương tự cho $f_y$. Vậy $f$ khả vi ở đó theo @thm:c1-implies-differentiable, và tại $\mathbf{0}$ theo phần 1. Theo phần 2 hàm $f_x$ không liên tục tại $\mathbf{0}$, nên $f$ không thuộc lớp $C^1$ trên $\mathbb{R}^2$.
:::

::: solution exr:tot-square-root
1. Trên cả hai trục $f = 0$, nên các tỉ sai phân tại gốc tọa độ bằng 0, và $f_x(0, 0) = f_y(0, 0) = 0$. Vì $|xy| \le (x^2 + y^2)/2$, ta có $f(x, y) \le \lVert (x, y) \rVert / \sqrt{2}$, dần tới 0.
2. Nếu $f$ khả vi tại gốc tọa độ, thì $Df(0, 0) = 0$ theo @thm:jacobian-represents-derivative, và $f(\mathbf{h}) / \lVert \mathbf{h} \rVert$ phải dần tới 0. Tại $\mathbf{h} = (t, t)$ với $t \ne 0$ ta được $f(\mathbf{h}) = |t|$ và $\lVert \mathbf{h} \rVert = \sqrt{2}\,|t|$. Thương bằng $1/\sqrt{2}$ với mọi $t$, nên nó không dần tới 0.
:::

::: solution exr:tot-norm-derivative
1. Trên tập mở $\mathbb{R}^n \setminus \{\mathbf{0}\}$ ta có $f = (x_1^2 + \dots + x_n^2)^{1/2}$, và theo quy tắc dây chuyền của N1 $\partial_i f(\mathbf{x}) = x_i / \lVert \mathbf{x} \rVert$. Các hàm này liên tục ở đó, nên $f$ khả vi tại mọi $\mathbf{a} \ne \mathbf{0}$ với $\nabla f(\mathbf{a}) = \mathbf{a} / \lVert \mathbf{a} \rVert$.
2. $\big(f(t\mathbf{e}_i) - f(\mathbf{0})\big)/t = |t|/t$, bằng $1$ với $t > 0$ và $-1$ với $t < 0$. Nó không có giới hạn, nên $\partial_i f(\mathbf{0})$ không tồn tại, và theo @thm:jacobian-represents-derivative $f$ không khả vi tại $\mathbf{0}$.
3. Gradient là vectơ đơn vị chỉ từ gốc tọa độ tới $\mathbf{a}$. Vậy $f$ tăng nhanh nhất theo hướng đi thẳng ra xa gốc tọa độ, với tốc độ 1. Các tập mức $\{f = c\}$ với $c > 0$ là các mặt cầu bán kính $c$ tâm tại gốc tọa độ, và gradient trực giao với chúng.
:::

::: solution exr:tot-product-rule
Theo @eq:tot-remainder, $f(\mathbf{a} + \mathbf{h}) = A + B + C$ và $g(\mathbf{a} + \mathbf{h}) = A' + B' + C'$, với $A = f(\mathbf{a})$, $B = Df(\mathbf{a})\mathbf{h}$, $C = \lVert \mathbf{h} \rVert \varepsilon_1(\mathbf{h})$, và $A'$, $B'$, $C'$ là các số hạng tương ứng của $g$. Tích là $AA' + (AB' + BA') + R$ với
$$ R = BB' + AC' + CA' + BC' + CB' + CC' . $$
Ánh xạ $\mathbf{h} \mapsto AB' + BA'$ tuyến tính. Ta chứng minh rằng $R / \lVert \mathbf{h} \rVert \to 0$. Với các chuẩn toán tử, $|B| \le \lVert Df(\mathbf{a}) \rVert \, \lVert \mathbf{h} \rVert$ và $|B'| \le \lVert Dg(\mathbf{a}) \rVert \, \lVert \mathbf{h} \rVert$. Vậy $|BB'| / \lVert \mathbf{h} \rVert \le \lVert Df(\mathbf{a}) \rVert \, \lVert Dg(\mathbf{a}) \rVert \, \lVert \mathbf{h} \rVert \to 0$. Tiếp theo, $AC' / \lVert \mathbf{h} \rVert = f(\mathbf{a}) \varepsilon_2(\mathbf{h}) \to 0$, và $CA'$ tương tự. Mỗi số hạng $BC'$, $CB'$ và $CC'$ bằng $\lVert \mathbf{h} \rVert$ nhân với một thừa số bị chặn nhân với $\varepsilon_1$ hoặc $\varepsilon_2$, và cùng lập luận đó áp dụng được. Điều này cho công thức của $D(fg)(\mathbf{a})$. Ma trận của nó là $f(\mathbf{a}) J_g(\mathbf{a}) + g(\mathbf{a}) J_f(\mathbf{a})$, cho công thức của gradient.
:::

::: solution exr:tot-product-lean
Mathlib có đạo hàm của các phép chiếu, `hasFDerivAt_fst` và `hasFDerivAt_snd`, và quy tắc tích `HasFDerivAt.mul`. Với $c = \mathrm{fst}$ và $d = \mathrm{snd}$ quy tắc tích cho đạo hàm $c(\mathbf{p}) \, d' + d(\mathbf{p}) \, c' = p_1 \, \mathrm{snd} + p_2 \, \mathrm{fst}$:

```lean
example (p : ℝ × ℝ) :
    HasFDerivAt (fun q : ℝ × ℝ => q.1 * q.2)
      (p.1 • ContinuousLinearMap.snd ℝ ℝ ℝ + p.2 • ContinuousLinearMap.fst ℝ ℝ ℝ) p :=
  hasFDerivAt_fst.mul hasFDerivAt_snd

example (p h : ℝ × ℝ) :
    (p.1 • ContinuousLinearMap.snd ℝ ℝ ℝ + p.2 • ContinuousLinearMap.fst ℝ ℝ ℝ) h
      = p.1 * h.2 + p.2 * h.1 := by
  simp
```

Mệnh đề thứ hai khai triển tổng và các bội của các ánh xạ tuyến tính liên tục, điều mà `simp` làm với các bổ đề cho `add_apply`, `smul_apply`, `fst` và `snd`. Kết quả $p_1 k + p_2 h$ là đạo hàm của @ex:tot-derivative-examples. Ma trận của ánh xạ này là hàng $(p_2 \;\; p_1)$, và với các ánh xạ giữa các không gian `Fin n → ℝ` Mathlib tính các ma trận như vậy bằng `LinearMap.toMatrix'`.
:::

::: hint exr:tot-weaker-c1
Viết $f(a + h, b + k) - f(a, b) = \big[f(a + h, b + k) - f(a + h, b)\big] + \big[f(a + h, b) - f(a, b)\big]$. Trong ngoặc thứ nhất chỉ có $y$ thay đổi, nên định lý giá trị trung bình cho $k \, f_y(a + h, b + \theta k)$ với $0 < \theta < 1$, và tính liên tục của $f_y$ tại $(a, b)$ kiểm soát $f_y(a + h, b + \theta k) - f_y(a, b)$. Ngoặc thứ hai bằng $h f_x(a, b) + h \, \varepsilon(h)$ theo @prop:linear-approximation. Cộng hai sai số và chia cho $\lVert (h, k) \rVert$.
:::

::: hint exr:tot-gradient-level
1. Đặt $\mathbf{k}(t) = \boldsymbol{\gamma}(t) - \mathbf{a}$. Theo @eq:tot-remainder, $f(\boldsymbol{\gamma}(t)) - f(\mathbf{a}) = \nabla f(\mathbf{a}) \cdot \mathbf{k}(t) + \lVert \mathbf{k}(t) \rVert \, \varepsilon(\mathbf{k}(t))$, kể cả khi $\mathbf{k}(t) = \mathbf{0}$, vì $\varepsilon(\mathbf{0}) = 0$. Chia cho $t$. Thương $\mathbf{k}(t)/t$ dần tới $\boldsymbol{\gamma}'(0)$, nên $\lVert \mathbf{k}(t) \rVert / |t|$ bị chặn, và $\varepsilon(\mathbf{k}(t)) \to 0$ vì $\mathbf{k}(t) \to \mathbf{0}$.
2. Hàm $t \mapsto f(\boldsymbol{\gamma}(t))$ không đổi.
3. $f(\cos t, \sin(t)/\sqrt{2}) = \cos^2 t + \sin^2 t = 1$. Tại $t = 0$ điểm là $(1, 0)$, $\nabla f = (2, 0)$ và $\boldsymbol{\gamma}'(0) = (0, 1/\sqrt{2})$.
:::

::: hint exr:tot-mean-value
1. Tỉ sai phân của $\varphi$ tại $t$ là tỉ sai phân của $f$ tại $\mathbf{x} + t(\mathbf{y} - \mathbf{x})$ dọc theo vectơ $\mathbf{y} - \mathbf{x}$. Hãy dùng @prop:directional-from-gradient.
2. Áp dụng định lý giá trị trung bình cho $\varphi$ trên $[0, 1]$ rồi dùng bất đẳng thức Cauchy-Schwarz.
3. Góc $\theta \in (-\pi, \pi)$ có gradient $(-y, x)/(x^2 + y^2)$, có chuẩn $1/\lVert \mathbf{x} \rVert \le 1$ trên hình vành khăn. Hãy so sánh các điểm $(-1.5, \pm\varepsilon)$ với $\varepsilon > 0$ nhỏ.
:::

::: hint exr:tot-zero-gradient
Trên mỗi hình cầu nằm trong $U$ hàm $f$ không đổi, theo @exr:tot-mean-value với $M = 0$. Với một đường đi $\boldsymbol{\gamma} \colon [0, 1] \to U$ từ $\mathbf{x}$ tới $\mathbf{y}$, cho $s$ là cận trên đúng của các $t$ sao cho $f(\boldsymbol{\gamma}(u)) = f(\mathbf{x})$ với mọi $u \in [0, t]$. Hãy dùng một hình cầu quanh $\boldsymbol{\gamma}(s)$ và tính liên tục của $\boldsymbol{\gamma}$ để chứng minh rằng $s = 1$ và cận trên đúng được đạt tới.
:::

::: hint exr:tot-frechet-example
1. $|x^3 y| = |x| \cdot |x^2 y| \le |x| \, (x^4 + y^2)/2$.
2. Với $u_2 \ne 0$ tỉ sai phân là $t u_1^3 u_2 / (t^2 u_1^4 + u_2^2)$.
3. Theo @prop:tot-directional-linear ứng viên duy nhất là $Df(\mathbf{0}) = 0$. Hãy thử thương $f(\mathbf{h}) / \lVert \mathbf{h} \rVert$ trên parabol $\mathbf{h} = (x, x^2)$, nơi $f = x/2$.
:::
