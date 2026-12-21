---
title: "Bài tập"
source: content/G3-curves-and-surfaces/11-minimal-surfaces/exercises.md
source_hash: "9c05c51d"
translator: agent
reviewed_by: ""
---

::: exercise exr:msf-helicoid {level=1}
Cho $\mathbf{x}(u, v) = (v\cos u, \ v\sin u, \ cu)$ với $c \ne 0$, bản đồ kẻ của mặt đinh ốc.

1. Chứng minh rằng $E = v^2 + c^2$, $F = 0$ và $G = 1$.
2. Tìm pháp tuyến đơn vị, và chứng minh rằng $e = g = 0$ và $f = c/\sqrt{v^2 + c^2}$, sai khác một dấu chung.
3. Chứng minh rằng $H = 0$ và $K = -c^2/(v^2 + c^2)^2$. Ở đâu $\lvert K \rvert$ lớn nhất?
:::

::: exercise exr:msf-catenoid-isothermal {level=1}
Cho $\mathbf{x}(u, z) = \big( a\cosh(z/a)\cos u, \ a\cosh(z/a)\sin u, \ z \big)$ với $a > 0$.

1. Tìm $E$, $F$ và $G$, và chứng minh rằng bản đồ chỉ đẳng nhiệt khi $a = 1$.
2. Đặt $z = av$. Chứng minh rằng bản đồ mới có $E = G = a^2\cosh^2 v$ và $F = 0$.
3. Với phép đổi biến $z = \zeta(v)$ nào thì bản đồ @eq:msf-revolution của một mặt tròn xoay tổng quát là đẳng nhiệt? Viết điều kiện dưới dạng một phương trình vi phân cho $\zeta$.
:::

::: exercise exr:msf-scherk-graph {level=1}
Cho $h$ là hàm Scherk @eq:msf-scherk trên hình vuông $Q = (-\pi/2, \pi/2)^2$.

1. Chứng minh rằng $h(y, x) = -h(x, y)$ và $h(-x, y) = h(x, -y) = h(x, y)$.
2. Chứng minh rằng $h = 0$ trên cả hai đường chéo của $Q$, nên đồ thị chứa hai đường thẳng. Tìm mặt phẳng tiếp xúc tại gốc tọa độ.
3. Tìm các giới hạn của $h(x, y)$ khi $(x, y)$ tiến tới trung điểm của mỗi cạnh, và khi nó tiến tới một góc dọc theo một đường chéo.
:::

::: exercise exr:msf-catenoid-harmonic {level=2}
1. Chứng minh rằng ba tọa độ của $\mathbf{c}(u, v) = (\cosh v\cos u, \ \cosh v\sin u, \ v)$ là điều hòa.
2. Bản đồ mặt trụ $(\cos u, \sin u, v)$ là đẳng nhiệt. Tìm $\Delta\mathbf{x}$ và $H$, và kiểm tra @eq:msf-laplace.
3. Cho $\mathbf{x}$ là một bản đồ đẳng nhiệt của một mặt tròn xoay quanh trục $z$ có tọa độ thứ ba là $z = \zeta(v)$. Chứng minh rằng $\mathbf{x}$ chỉ cực tiểu khi $\zeta$ là afin, và dùng điều này cùng @exr:msf-catenoid-isothermal để tìm lại mọi mặt cực tiểu tròn xoay.
:::

::: exercise exr:msf-catenoid-data {level=2}
Cho $w = u + iv$, và cho $\mathbf{c}$ là bản đồ mặt dây xích của @exr:msf-catenoid-harmonic.

1. Chứng minh rằng các số @eq:msf-phi của $\mathbf{c}$ là $\phi = (-\sin w, \ \cos w, \ -i)$, với $\sin w$ và $\cos w$ cho bởi chuỗi lũy thừa của chúng.
2. Cho $\phi$ thỏa mãn @eq:msf-isotropic với $\phi_1 - i\phi_2 \ne 0$. Chứng minh rằng $f = \phi_1 - i\phi_2$ và $g = \phi_3/f$ cho lại $\phi$ theo @eq:msf-weierstrass.
3. Chứng minh rằng mặt dây xích có $f = -ie^{-iw}$ và $g = e^{iw}$, và rằng @eq:msf-normal cho một pháp tuyến đơn vị của $\mathbf{c}$.
4. Chứng minh của @prop:msf-curvature-data chỉ dùng $\partial_u g = g'$ và $\partial_v g = ig'$, vốn cũng đúng với $g = e^{iw}$. Tìm $K$ của mặt dây xích từ @eq:msf-curvature, và tìm độ cong toàn phần của nó.
:::

::: exercise exr:msf-critical-distance {level=2}
1. Chứng minh rằng $\tau(t) = t/\cosh t$ tăng trên $[0, t^*]$ và giảm trên $[t^*, \infty)$, trong đó $t^*$ là nghiệm dương của $t\tanh t = 1$. Tìm $\tau(0)$ và giới hạn của $\tau$ ở vô cực.
2. Suy ra các khẳng định của @sec:msf-plateau về số mặt dây xích đi qua hai vòng tròn bán kính $1$ ở các độ cao $\pm c$.
3. Hai vòng tròn bán kính $R$ nằm cách nhau một khoảng $\ell$. Chứng minh rằng một mặt dây xích nối chúng chỉ khi $\ell \le 2c^* R \approx 1.3255 \, R$.
4. Tại $c = c^*$ hai mặt dây xích gặp nhau. Chứng minh rằng $a^* = c^*/t^*$ thỏa mãn $a^* = 1/\cosh t^*$, và tìm bán kính $a^*$ của chỗ eo.
:::

::: exercise exr:msf-graph-equation {level=2}
Cho $h$ trơn trên một tập mở $V$, với $p = h_x$, $q = h_y$, $W = \sqrt{1 + p^2 + q^2}$, và gọi $M$ là vế trái của @eq:msf-minimal-equation.

1. Chứng minh rằng $W^3 \big( \partial_x(p/W) + \partial_y(q/W) \big) = M$.
2. Cho $D$ là một đĩa với $\overline D \subseteq V$, cho $\psi$ trơn và bằng $0$ gần biên của $D$, và đặt $J(s) = \iint_D \sqrt{1 + (h_x + s\psi_x)^2 + (h_y + s\psi_y)^2} \, dx \, dy$. Chứng minh rằng $J'(0) = -\iint_D \psi \operatorname{div}(\nabla h / W) \, dx \, dy$.
3. Suy ra rằng $J'(0) = 0$ với mọi $\psi$ như vậy khi và chỉ khi đồ thị của $h$ trên $D$ là cực tiểu. So sánh với @cor:msf-critical: bài tập này dùng những biến phân nào?
:::

::: exercise exr:msf-catenoid-proof {level=3}
Bài tập này chứng minh bước chính của @thm:msf-catenoid mà không dùng tính duy nhất nghiệm.

1. Cho $\rho > 0$ là nghiệm của $\rho\rho'' = 1 + \rho'^2$ trên một khoảng. Chứng minh rằng $\rho/\sqrt{1 + \rho'^2}$ là hằng số.
2. Gọi hằng số đó là $a$. Chứng minh rằng $a > 0$, và rằng $\rho' = \pm\sqrt{\rho^2 - a^2}/a$ trên khoảng đó.
3. Chứng minh rằng $\rho = a$ tại nhiều nhất một điểm. Tách biến ở mỗi phía của điểm này, và chứng minh rằng $\rho = a\cosh((z - b)/a)$ trên toàn khoảng.
4. Chứng minh rằng mặt phẳng $z = 0$ và một mặt dây xích không thể ghép thành một mặt cực tiểu tròn xoay liên thông, bằng một lập luận không dùng Bước 2 của chứng minh.
:::

::: exercise exr:msf-no-compact-proof {level=3}
Bài tập này cho chứng minh của @thm:msf-no-compact bằng độ cong.

1. Cho $S$ compact, và cho $\mathbf{p}_0 \in S$ có khoảng cách lớn nhất $R$ tới gốc tọa độ. Chứng minh rằng mặt phẳng tiếp xúc tại $\mathbf{p}_0$ vuông góc với $\mathbf{p}_0$.
2. Cho $\alpha$ là một đường cong trong $S$ có tốc độ đơn vị với $\alpha(0) = \mathbf{p}_0$. Dùng $\lVert \alpha(s) \rVert^2 \le R^2$ để chứng minh rằng $\langle \alpha''(0), \mathbf{p}_0 \rangle \le -1$.
3. Suy ra rằng, với pháp tuyến $N = -\mathbf{p}_0/R$ tại $\mathbf{p}_0$, mọi độ cong pháp tuyến ít nhất bằng $1/R$, và rằng $K(\mathbf{p}_0) \ge 1/R^2$.
4. Kết luận bằng @prop:msf-nonpositive.
:::

::: exercise exr:msf-gauss-map-proof {level=3}
Cho $\mathbf{x}$ là mặt của dữ liệu Weierstrass $(f, g)$, và cho $N = \boldsymbol{\sigma} \circ g$ như trong @sec:msf-gauss-map. Bài tập này chứng minh @thm:msf-gauss-map-conformal cho các mặt này mà không dùng độ cong chính.

1. Chứng minh rằng ánh xạ $(u, v) \mapsto (\operatorname{Re} g, \operatorname{Im} g)$ nhân mọi độ dài với $\lvert g' \rvert$ và bảo toàn góc tại nơi $g' \ne 0$.
2. Chứng minh rằng $N \circ \mathbf{x}$, như một ánh xạ của $(u, v)$, là bảo giác với hệ số $2\lvert g' \rvert/(1 + \lvert g \rvert^2)$, và $\mathbf{x}$ là bảo giác với hệ số $\lambda$.
3. Suy ra @eq:msf-gauss-conformal với $-K$ là bình phương của thương hai hệ số.
4. Chứng minh rằng $N$ đảo ngược định hướng: cơ sở $dN(\mathbf{x}_u)$, $dN(\mathbf{x}_v)$ của mặt phẳng tiếp xúc có định hướng ngược với $\mathbf{x}_u$, $\mathbf{x}_v$ đối với $N$.
:::

::: exercise exr:msf-associate-isometry {level=3}
Cho $\mathbf{x}$ là một bản đồ cực tiểu với tọa độ đẳng nhiệt trên một đĩa mở, với các số $\phi$ của @eq:msf-phi, và cho $\mathbf{x}_t$ là họ liên kết của nó như trong @prop:msf-associate-family. Viết $e$, $f$, $g$ cho các hệ số của dạng cơ bản thứ hai của $\mathbf{x}$, và $e_t$, $f_t$, $g_t$ cho các hệ số của $\mathbf{x}_t$.

1. Chứng minh rằng $\langle \partial_u \phi, N \rangle = e - if$, và rằng $g = -e$.
2. Suy ra rằng $e_t - if_t = e^{it}(e - if)$. Với mặt liên hợp, $t = \pi/2$, chứng minh rằng $e_{\pi/2} = f$ và $f_{\pi/2} = -e$.
3. Chứng minh rằng các đường cong chính của $\mathbf{x}$ là các đường tiệm cận của mặt liên hợp, và ngược lại.
4. Kiểm tra câu 3 cho mặt dây xích và mặt đinh ốc của @eq:ffm-family: những đường cong nào của mặt đinh ốc tương ứng với các kinh tuyến và các vĩ tuyến của mặt dây xích?
:::

::: exercise exr:msf-lagrange-source {level=4 source=lagrange1760}
Đọc phần trong tiểu luận năm 1760 của Lagrange về mặt có diện tích nhỏ nhất với biên cho trước [@lagrange1760]. Ông viết diện tích là $\iint \sqrt{1 + p^2 + q^2} \, dx \, dy$ với $p = h_x$, $q = h_y$, $W = \sqrt{1 + p^2 + q^2}$, và ông tìm điều kiện cho diện tích tới hạn dưới dạng một điều kiện về một dạng vi phân.

1. Chứng minh rằng dạng độ phân kỳ $\partial_x (p/W) + \partial_y (q/W) = 0$ của @exr:msf-graph-equation nói rằng dạng $(q \, dx - p \, dy)/W$ là đóng. So sánh với điều kiện trong văn bản của Lagrange.
2. Lagrange chỉ tìm được các mặt phẳng. Chứng minh rằng $h(x, y) = \arctan(y/x)$ trên nửa mặt phẳng $x > 0$ là nghiệm của @eq:msf-minimal-equation, và nhận dạng đồ thị của nó.
3. Giải thích vì sao $h$ không mở rộng được thành một nghiệm trên $\mathbb{R}^2$ bỏ đi gốc tọa độ, và so sánh với @thm:msf-bernstein.
:::

::: exercise exr:msf-meusnier-source {level=4 source=meusnier1785}
Năm 1785 Meusnier chứng minh rằng mặt dây xích và mặt đinh ốc là cực tiểu [@meusnier1785]. Lập luận của ông cho mặt dây xích dùng bán kính cong của đường cong sinh.

1. Với đường dây xích $r = a\cosh(z/a)$, chứng minh rằng bán kính cong tại một điểm bằng độ dài đoạn của đường pháp tuyến từ điểm đó tới trục.
2. Giải thích bằng định lý Meusnier rằng độ cong pháp tuyến của mặt theo hướng của vĩ tuyến là nghịch đảo của độ dài này, và suy ra $k_1 = -k_2$.
3. Cho $h(x, y) = F(r)$ với $r = \sqrt{x^2 + y^2}$. Chứng minh rằng đồ thị là cực tiểu khi và chỉ khi $(rF'/\sqrt{1 + F'^2})' = 0$, và tìm $F(r) = a\operatorname{arcosh}(r/a)$ với $r > a$.
:::

::: exercise exr:msf-douglas-source {level=4 source=douglas1931}
Năm 1931 Douglas giải bài toán Plateau bằng cách cực tiểu hóa một phiếm hàm đơn giản hơn diện tích [@douglas1931]. Với một ánh xạ $\mathbf{x}$ từ đĩa đóng vào $\mathbb{R}^3$, đặt $D(\mathbf{x}) = \frac12 \iint (\lVert \mathbf{x}_u \rVert^2 + \lVert \mathbf{x}_v \rVert^2) \, du \, dv$.

1. Chứng minh rằng $A(\mathbf{x}) \le D(\mathbf{x})$, với dấu bằng khi và chỉ khi $E = G$ và $F = 0$ hầu khắp nơi.
2. Chứng minh rằng $D(\mathbf{x} \circ m) = D(\mathbf{x})$ với mọi vi phôi bảo giác $m$ của đĩa, trong khi diện tích như nhau với mọi vi phôi.
3. Douglas cố định ảnh của ba điểm trên đường tròn. Giải thích vì sao tính bất biến của câu 2 khiến một điều kiện như vậy là cần thiết, và vì sao các điểm cực tiểu của $D$ là đẳng nhiệt nếu mọi mặt đều có tọa độ đẳng nhiệt.
:::

::: exercise exr:msf-costa-source {level=4 source=costa1984}
Đọc bài báo năm 1984 của Costa [@costa1984], và công thức của Jorge và Meeks [@jorge1983]. Một mặt cực tiểu đầy đủ có độ cong toàn phần hữu hạn là một mặt compact $\overline M$ có giống $\gamma$ bỏ đi $r$ điểm, các đầu của nó. Mỗi đầu có một bội $I_j \ge 1$, và $I_j = 1$ với một đầu không tự cắt. Jorge và Meeks chứng minh
$$ \iint K \, dA = 2\pi \Big( 2 - 2\gamma - \sum_{j=1}^r (I_j + 1) \Big) . $$

1. Kiểm tra công thức cho mặt phẳng, mặt dây xích và mặt Enneper, mặt có đầu với bội $3$.
2. Chứng minh rằng một mặt không tự cắt có độ cong toàn phần $-4\pi(\gamma + r - 1)$, và tìm bậc của ánh xạ Gauss của nó bằng @sec:msf-gauss-map.
3. Mặt Costa có giống $1$ và ba đầu không tự cắt. Tìm độ cong toàn phần của nó và bậc của ánh xạ Gauss của nó.
:::

::: exercise exr:msf-relax-compute {level=3 compute=true}
Cho khung là đồ thị của $x^2 - y^2$ trên biên của hình vuông $[-1, 1]^2$.

1. Chứng minh rằng hàm điều hòa $x^2 - y^2$ có các giá trị biên này, và rằng nó không là nghiệm của @eq:msf-minimal-equation.
2. Chạy `Relax` với $n = 16$, $32$ và $64$, bắt đầu từ $0$ bên trong, cho tới khi thay đổi lớn nhất nhỏ hơn $10^{-10}$. Tìm hiệu lớn nhất giữa kết quả và $x^2 - y^2$, và nơi nó xảy ra.
3. Dùng các đối xứng của khung để chứng minh rằng đồ thị cực tiểu có $h(0, 0) = 0$ và $h(y, x) = -h(x, y)$.
4. Hiệu của câu 2 có hội tụ khi $n$ tăng không? Kết quả nói gì về sai số của các sai phân?
:::

::: exercise exr:msf-lean {level=2 lean=true}
Chứng minh của @thm:msf-catenoid kiểm tra rằng đường dây xích là nghiệm của $\rho\rho'' = 1 + \rho'^2$ bằng đồng nhất thức $\cosh^2 - \sinh^2 = 1$, là `Real.cosh_sq_sub_sinh_sq` trong Mathlib. Hoàn thành chứng minh của đồng nhất thức và của công thức cho $\rho'$.

```lean
example (a z : ℝ) (ha : a ≠ 0) :
    a * Real.cosh (z / a) * (Real.cosh (z / a) / a) = 1 + Real.sinh (z / a) ^ 2 ∧
    deriv (fun t => a * Real.cosh (t / a)) z = Real.sinh (z / a) := by
  sorry
```

Phần thứ nhất là $\rho\rho''$ viết ra đầy đủ, vì $\rho'' = \cosh(z/a)/a$. Mathlib cũng có các hàm điều hòa dưới dạng `InnerProductSpace.HarmonicOnNhd`. Một phát biểu của @thm:msf-harmonic trong Mathlib cần gì ngoài điều này?
:::

::: lean exr:msf-lean
:::
