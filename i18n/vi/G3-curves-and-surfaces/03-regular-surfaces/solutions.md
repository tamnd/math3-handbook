---
title: Lời giải
source: content/G3-curves-and-surfaces/03-regular-surfaces/solutions.md
source_hash: "e783cbf6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rsf-definition
1. Ánh xạ $\mathbf{x}(u, v) = (u, v, 0)$ trên $\mathbb{R}^2$ trơn, nghịch đảo của nó là thu hẹp của phép chiếu $(x, y, z) \mapsto (x, y)$, và $\mathbf{x}_u \times \mathbf{x}_v = \mathbf{e}_3 \ne \mathbf{0}$. Các tập mở của $\mathbb{R}^3$ cắt mặt phẳng theo đĩa đơn vị mở là các tập mở $V$ với $V \cap \{ z = 0 \} = \{ x^2 + y^2 < 1, \ z = 0 \}$, chẳng hạn hình cầu đơn vị mở và khối trụ đặc $x^2 + y^2 < 1$.
2. Ở đây $1 - z = \frac95$, nên $\pi_{\mathbf{n}}(\mathbf{p}) = (0, \frac13)$. Trong @eq:rsf-stereo-inverse, $u = 0$ và $v = \frac13$ cho $u^2 + v^2 + 1 = \frac{10}{9}$ và $\frac{9}{10}(0, \frac23, -\frac89) = (0, \frac35, -\frac45)$.
3. $\mathbf{x}_u \times \mathbf{x}_v = (3u^2, 0, 0) \times (0, 1, 0) = (0, 0, 3u^2)$, bằng $\mathbf{0}$ trên đường thẳng $u = 0$. Vậy điều kiện về vi phân không thỏa mãn ở đó. Mặt phẳng vẫn là một mặt chính quy, vì định nghĩa chỉ đòi hỏi có một bản đồ nào đó quanh mỗi điểm, và $(u, v, 0)$ là một bản đồ như vậy.
:::

::: answer chk:rsf-graphs-levels
1. $\nabla F = (2x, 2y, 0)$ chỉ bằng $\mathbf{0}$ trên trục $z$, nơi $F = 0 \ne 1$. Vậy $1$ là một giá trị chính quy, và tập mức là mặt trụ $x^2 + y^2 = 1$.
2. Nó là đồ thị $x = z^3$ trên mặt phẳng $yz$, chính quy theo @thm:rsf-graph sau khi đổi tên các tọa độ. Nó cũng là tập mức $F = 0$ của $F = x - z^3$, với $\nabla F = (1, 0, -3z^2) \ne \mathbf{0}$.
3. $\nabla F = 2(x, y, -z)$ chỉ bằng $\mathbf{0}$ tại gốc tọa độ, nơi $F = 0$. Vậy mỗi $c \ne 0$ là một giá trị chính quy. Với $c = 0$ định lý không nói gì, và tập mức là mặt nón của @prop:rsf-cone.
:::

::: answer chk:rsf-change-of-parameters
1. Bản đồ từ cực nam có nghịch đảo $\pi_{-\mathbf{n}}(x, y, z) = (x, y)/(1 + z)$. Với $\mathbf{p} = \pi_{\mathbf{n}}^{-1}(u, v)$ và $r^2 = u^2 + v^2 > 0$, ta được $1 + z = 2r^2/(r^2 + 1)$, nên $\pi_{-\mathbf{n}}(\mathbf{p}) = \frac{(2u, 2v)}{r^2 + 1} \cdot \frac{r^2 + 1}{2r^2} = \frac{(u, v)}{r^2}$.
2. $f \circ \mathbf{x}(u, v) = (u^2 + v^2 - 1)/(u^2 + v^2 + 1)$, một thương của các đa thức với mẫu số ít nhất bằng $1$, nên nó trơn. Tại $\mathbf{n}$, bản đồ từ cực nam cho $(1 - r^2)/(1 + r^2)$, cũng trơn.
3. Tính liên tục làm cho $\boldsymbol{\varphi}^{-1}(\mathbf{y}(V))$ mở trong $S_1$. Vậy biểu diễn địa phương được xác định trên một tập mở của $\mathbb{R}^2$, nơi tính trơn có nghĩa.
:::

::: answer chk:rsf-tangent-plane
1. Với $F = x^2 + y^2 - z^2$, $\nabla F(\mathbf{p}) = (2, 2, -2)$. Theo @cor:rsf-level-tangent, $T_{\mathbf{p}}S = \{ \mathbf{w} : w_1 + w_2 - w_3 = 0 \}$, và mặt phẳng tiếp xúc afin là $x + y - z = 1$.
2. $\boldsymbol{\varphi}$ là thu hẹp của ánh xạ tuyến tính $-I$, nên $d\boldsymbol{\varphi}_{\mathbf{p}}(\mathbf{w}) = -\mathbf{w}$. Nó ánh xạ $T_{\mathbf{p}}S^2 = \mathbf{p}^\perp$ lên $T_{-\mathbf{p}}S^2 = \mathbf{p}^\perp$ và khả nghịch. Theo @thm:rsf-inverse-function, $\boldsymbol{\varphi}$ là một vi phôi địa phương tại mọi điểm. Nó cũng là một vi phôi, vì nó là nghịch đảo của chính nó.
3. Bản đồ $\mathbf{x}(u, v) = (u, v, f(u, v))$ có $\mathbf{x}_u = (1, 0, f_x)$ và $\mathbf{x}_v = (0, 1, f_y)$. Theo @thm:rsf-tangent-plane, chúng sinh ra $T_{\mathbf{p}}S$.
:::

::: answer chk:rsf-orientation
1. $\mathbf{N}(x, y, z) = (x, y, 0)$. Nó liên tục, có độ dài $1$ trên mặt trụ, và là $\nabla F / \lVert \nabla F \rVert$ với $F = x^2 + y^2$.
2. $\mathbf{x}_u \times \mathbf{x}_v = (1, 0, f_u) \times (0, 1, f_v) = (-f_u, -f_v, 1)$. Tọa độ thứ ba của nó dương, nên pháp tuyến bản đồ hướng lên trên.
3. Trên một đĩa, là tập liên thông đường, dấu trong $\mathbf{N} = \pm\mathbf{N}_{\mathbf{x}}$ như nhau tại mọi điểm. Trên một tập mở có hai mảnh, dấu có thể khác nhau trên hai mảnh, và một lần hoán đổi $u$ và $v$ không sửa được cả hai. Phép hoán đổi cũng ánh xạ một đĩa thành một đĩa.
:::

::: answer chk:rsf-gallery
1. Bản đồ là $\mathbf{x}(u, v) = (\cos v\cos u, \ \cos v\sin u, \ \sin v)$ với $-\pi/2 < v < \pi/2$, để $f > 0$. Đó là @eq:rsf-spherical. Các kinh tuyến là các nửa đường tròn lớn từ cực nam tới cực bắc, không kể hai cực. Các vĩ tuyến là các đường tròn vĩ độ, với bán kính $\cos v$ tại độ cao $\sin v$.
2. $\mathbf{x}_t = (1, -v\sin t, v\cos t)$ và $\mathbf{x}_v = (0, \cos t, \sin t)$, nên $\mathbf{x}_t \times \mathbf{x}_v = (-v, -\sin t, \cos t)$. Độ dài của nó là $\sqrt{1 + v^2} \ge 1$, nên mặt chính quy tại mọi điểm.
3. Cho $\boldsymbol{\beta}(s) = A(\cos(s/A), \sin(s/A), 0)$ và $u = s/A$. Khi đó $\mathbf{N} = -(\cos u, \sin u, 0)$ và $\mathbf{B} = \mathbf{e}_3$, nên @eq:rsf-tube cho $\big( (A - r\cos\theta)\cos u, \ (A - r\cos\theta)\sin u, \ r\sin\theta \big)$. Phép đổi $\theta \mapsto \pi - \theta$ biến biểu thức này thành @eq:surf-torus với $a = r$, $R = A$ và $v = \theta$.
:::

::: answer chk:rsf-numeric
1. Phép kiểm tra không nói gì giữa các điểm lưới. Hàm $a$ có thể bằng $0$ tại một điểm nằm giữa chúng, và phép kiểm tra cũng không nói gì về việc bản đồ có đơn ánh hay không. Một chứng minh cần một chặn cho các đạo hàm của $a$, hoặc một phép tính bằng tay.
2. Dữ liệu cho sai số $25.8/n^2$, chẳng hạn $6.46 \cdot 10^{-4} \cdot 200^2 = 25.8$. Nó nhỏ hơn $10^{-6}$ khi $n > 5100$, tức là với khoảng $2n^2 \approx 5 \cdot 10^7$ ô. Ở cỡ này, sai số làm tròn trong tổng cũng bắt đầu đáng kể.
:::

## Bài tập

::: solution exr:rsf-ellipsoid
1. $\mathbf{x}_u = (-a\cos v\sin u, \ b\cos v\cos u, \ 0)$ và $\mathbf{x}_v = (-a\sin v\cos u, \ -b\sin v\sin u, \ c\cos v)$. Tích có hướng có các tọa độ $bc\cos^2 v\cos u$, $ac\cos^2 v\sin u$ và $ab\cos v\sin v$, chính là vectơ đã cho. Trên $U$, $\cos v > 0$. Hai tọa độ đầu của vectơ trong ngoặc đều bằng $0$ chỉ khi $\cos v = 0$, nên vectơ trong ngoặc khác $\mathbf{0}$.
2. $L$ tuyến tính và khả nghịch, và nó ánh xạ $S^2$ lên $E$. Vậy $L \circ \mathbf{y}$ trơn, vi phân $L \circ d\mathbf{y}$ của nó có hạng $2$, và nghịch đảo $\mathbf{y}^{-1} \circ L^{-1}$ của nó liên tục. Ảnh $L(\mathbf{y}(V))$ của nó mở trong $E$, vì $L^{-1}$ liên tục. Hai bản đồ chiếu nổi hợp với $L$ phủ $E$, một bản đồ bỏ sót $(0, 0, c)$ và bản đồ kia bỏ sót $(0, 0, -c)$.
:::

::: solution exr:rsf-graph-tangent
$f(1, 1) = -2$, $f_x = 3x^2 - 3y^2 = 0$ và $f_y = -6xy = -6$ tại $(1, 1)$. Mặt phẳng tiếp xúc là $z = -2 - 6(y - 1) = 4 - 6y$. Theo @chk:rsf-orientation, pháp tuyến hướng lên trên là $(-f_x, -f_y, 1) = (0, 6, 1)$, nên các pháp tuyến đơn vị là $\pm(0, 6, 1)/\sqrt{37}$. Tại gốc tọa độ $f_x = f_y = 0$, và mặt phẳng tiếp xúc là $z = 0$. Mặt cắt mặt phẳng này theo ba đường thẳng $x = 0$ và $x = \pm\sqrt3\,y$, vì $f = x(x - \sqrt3 y)(x + \sqrt3 y)$.
:::

::: solution exr:rsf-level-normal
1. Tại $\mathbf{x}(u, v)$, $\rho = \sqrt{x^2 + y^2} = A + R\cos v > 0$ và $\rho - A = R\cos v$. Vậy $\nabla F = 2\big( (\rho - A)x/\rho, \ (\rho - A)y/\rho, \ z \big) = 2R(\cos v\cos u, \ \cos v\sin u, \ \sin v)$. Độ dài của nó là $2R \ne 0$, nên $R^2$ là một giá trị chính quy.
2. $\mathbf{x}_u = \rho\,(-\sin u, \cos u, 0)$ và $\mathbf{x}_v = R\,(-\sin v\cos u, \ -\sin v\sin u, \ \cos v)$. Tích có hướng của chúng là $R\rho\,(\cos v\cos u, \ \cos v\sin u, \ \sin v) = R(A + R\cos v)\,\nabla F/\lVert \nabla F \rVert$. Thừa số dương, nên hai pháp tuyến đơn vị bằng nhau. Cả hai đều hướng ra xa đường tròn lõi.
:::

::: solution exr:rsf-cylinder
1. $\mathbf{x}_u \times \mathbf{x}_v = (-\sin u, \cos u, 0) \times (0, 0, 1) = (\cos u, \sin u, 0) \ne \mathbf{0}$. Điểm $(\cos u, \sin u)$ xác định $u \in (0, 2\pi)$, nên $\mathbf{x}$ đơn ánh. Ảnh của nó là $C$ bỏ đi đường thẳng $\{ (1, 0, z) \}$, là tập mở trong $C$ vì đường thẳng đóng. Nghịch đảo là $(\theta(x, y), z)$ với hàm góc $\theta$ của @sec:rsf-definition, là hàm liên tục. Bản đồ $\mathbf{y}$ tương tự với vết cắt dọc theo đường thẳng $\{ (-1, 0, z) \}$. Hai ảnh phủ $C$.
2. Phần chung là $C$ bỏ đi cả hai đường thẳng. Với $u \in (0, \pi)$, $\mathbf{h}(u, v) = (u, v)$, và với $u \in (\pi, 2\pi)$, $\mathbf{h}(u, v) = (u - 2\pi, v)$. Trên cả hai mảnh $D\mathbf{h} = I$, với định thức $1$.
3. $\mathbf{N}_{\mathbf{x}} = (\cos u, \sin u, 0) = (x, y, 0)$, là pháp tuyến $\nabla F/\lVert \nabla F \rVert$ của $F = x^2 + y^2$ từ @chk:rsf-orientation. Tập bản đồ $\{ \mathbf{x}, \mathbf{y} \}$ có tính chất của @thm:rsf-orientable-atlas, dù phần chung không liên thông đường.
:::

::: solution exr:rsf-cone-tangent
1. $\mathbf{x}_t = v\,\mathbf{w}'$ và $\mathbf{x}_v = \mathbf{w}$, nên $\mathbf{x}_t \times \mathbf{x}_v = v\,\mathbf{w}' \times \mathbf{w} \ne \mathbf{0}$ với $v > 0$. Mặt phẳng tiếp xúc tại $\mathbf{x}(t, v)$ được sinh bởi $\mathbf{w}(t)$ và $\mathbf{w}'(t)$, không phụ thuộc vào $v$.
2. $\mathbf{p} - \mathbf{a} = v\,\mathbf{w}(t)$ nằm trong $T_{\mathbf{p}}S$, nên $\mathbf{a} = \mathbf{p} - v\,\mathbf{w}(t)$ nằm trong $\mathbf{p} + T_{\mathbf{p}}S$.
3. Với $\mathbf{a} = \mathbf{0}$ và $\mathbf{w}(t) = (\cos t, \sin t, 1)$, ta được $\mathbf{w} \times \mathbf{w}' = (-\cos t, -\sin t, 1) \ne \mathbf{0}$. Với $F = x^2 + y^2 - z^2$, $\nabla F(\mathbf{p}) = 2(x, y, -z)$, và mặt phẳng tiếp xúc afin là $(\mathbf{q} - \mathbf{p}) \cdot (x, y, -z) = 0$. Điểm $\mathbf{q} = \mathbf{0}$ cho $-(x^2 + y^2 - z^2) = 0$, nên nó nằm trên mặt phẳng. Dọc theo đường sinh, $\nabla F(\lambda\mathbf{p}) = \lambda\nabla F(\mathbf{p})$ với $\lambda > 0$, nên mặt phẳng không đổi.
:::

::: solution exr:rsf-saddle-ruled
1. $(a + sd_1)(b + sd_2) = ab + sd_3$ với mọi $s$ nghĩa là $d_1d_2 = 0$ và $d_3 = ad_2 + bd_1$. Sai khác một thừa số, các nghiệm là $(1, 0, b)$ và $(0, 1, a)$. Vậy có đúng hai đường thẳng qua mỗi điểm.
2. $\mathbf{x}(t, v) = (t, 0, 0) + v\,(0, 1, t) = (t, v, tv)$. Ở đây $\boldsymbol{\alpha}' \times \mathbf{w} = (0, -t, 1)$ và $\mathbf{w}' \times \mathbf{w} = (-1, 0, 0)$, nên @eq:rsf-ruled-normal là $(-v, -t, 1) \ne \mathbf{0}$. Họ thứ hai là $(0, t, 0) + v\,(1, 0, t) = (v, t, tv)$, với $\boldsymbol{\alpha}' \times \mathbf{w} + v\,\mathbf{w}' \times \mathbf{w} = (t, v, -1) \ne \mathbf{0}$.
:::

::: solution exr:rsf-helix-tube
Đặt $c^2 = a^2 + b^2$. Khi đó $\boldsymbol{\beta}' \times \boldsymbol{\beta}'' = (ab\sin t, -ab\cos t, a^2)$ có độ dài $ac$, và $\det(\boldsymbol{\beta}', \boldsymbol{\beta}'', \boldsymbol{\beta}''') = a^2 b$. Vậy $\kappa = ac/c^3 = a/c^2$ và $\tau = a^2b/(ac)^2 = b/c^2$. Theo @eq:rsf-tube-normal, mặt ống chính quy tại mọi điểm khi $r\kappa\cos\theta \ne 1$ với mọi $\theta$. Điều này đúng khi và chỉ khi $r\kappa < 1$, tức là với $r < (a^2 + b^2)/a$. Khi $b = 0$, đường đinh ốc là đường tròn bán kính $a$, và điều kiện $r < a$ là điều kiện của mặt xuyến trong @chk:rsf-gallery. Ánh xạ chính quy vẫn có thể tự cắt, chẳng hạn khi $r$ lớn so với khoảng cách $2\pi\lvert b \rvert$ giữa hai vòng.
:::

::: solution exr:rsf-torus-height
1. $h \circ \mathbf{x} = (A + R\cos v)\cos u$, với $\partial_u = -(A + R\cos v)\sin u$ và $\partial_v = -R\sin v\cos u$. Theo @prop:rsf-differential, $dh_{\mathbf{p}} = 0$ đúng khi cả hai bằng $0$. Vì $A + R\cos v > 0$, ta có $\sin u = 0$, nên $\cos u = \pm 1$ và $\sin v = 0$. Bốn điểm có $u, v \in \{ 0, \pi \}$. Bản đồ với $u \in (0, 2\pi)$ bỏ sót $u = 0$, nhưng cùng công thức đúng trong bản đồ với $u \in (-\pi, \pi)$.
2. $dh_{\mathbf{p}}(\mathbf{w}) = w_1$ bằng $0$ trên $T_{\mathbf{p}}S$ đúng khi $T_{\mathbf{p}}S = \mathbf{e}_1^\perp$, tức là khi $\mathbf{N} = \pm\mathbf{e}_1$. Bốn điểm là $(\pm(A + R), 0, 0)$ và $(\pm(A - R), 0, 0)$, với $h = \pm(A + R)$ và $\pm(A - R)$. Giá trị lớn nhất là $A + R$ và giá trị nhỏ nhất là $-(A + R)$. Tại $(A - R, 0, 0)$, hàm $h = (A - R)\cos u$ dọc theo vĩ tuyến có cực đại và $h = A + R\cos v$ dọc theo kinh tuyến có cực tiểu, nên đây không phải là cực trị. Điều tương tự đúng tại $(-(A - R), 0, 0)$.
:::

::: solution exr:rsf-stereo-diffeo
1. Lấy bản đồ $\mathbf{x}$ của @eq:rsf-stereo-inverse trên $S^2 \setminus \{\mathbf{n}\}$ và bản đồ $(u, v) \mapsto (u, v, 0)$ của $P$. Trong các bản đồ này, cả $\pi_{\mathbf{n}}$ và nghịch đảo của nó đều có biểu diễn địa phương $(u, v) \mapsto (u, v)$, là ánh xạ trơn. Vậy $\pi_{\mathbf{n}}$ là một vi phôi.
2. $T_{\mathbf{s}}S^2 = \mathbf{s}^\perp$ là mặt phẳng $z = 0$. Cho $\boldsymbol{\alpha}$ là một đường cong trên $S^2$ với $\boldsymbol{\alpha}(0) = \mathbf{s}$ và $\boldsymbol{\alpha}'(0) = \mathbf{w}$. Khi đó $\pi_{\mathbf{n}} \circ \boldsymbol{\alpha} = (\alpha_1, \alpha_2)/(1 - \alpha_3)$. Vì $\alpha_1(0) = \alpha_2(0) = 0$ và $\alpha_3(0) = -1$, đạo hàm tại $0$ là $(w_1, w_2)/2$. Theo @eq:rsf-stereo-metric, $\mathbf{x}_u = (2, 0, 0)$ và $\mathbf{x}_v = (0, 2, 0)$ tại $(0, 0)$. Vậy $d\mathbf{x}_{\mathbf{0}}$ nhân với $2$, và nghịch đảo $d(\pi_{\mathbf{n}})_{\mathbf{s}}$ của nó chia cho $2$.
:::

::: solution exr:rsf-enneper
1. $\mathbf{x}_u = (1 - u^2 + v^2, \ 2uv, \ 2u)$ và $\mathbf{x}_v = (2uv, \ 1 - v^2 + u^2, \ -2v)$. Khi đó $\mathbf{x}_u \cdot \mathbf{x}_v = 2uv(1 - u^2 + v^2) + 2uv(1 - v^2 + u^2) - 4uv = 0$. Ngoài ra $(1 - u^2 + v^2)^2 + 4u^2v^2 = (1 + u^2 + v^2)^2 - 4u^2$, nên $\lVert \mathbf{x}_u \rVert^2 = (1 + u^2 + v^2)^2$, và $\mathbf{x}_v$ tương tự với $u$ và $v$ đổi chỗ. Phần tử diện tích là $\lVert \mathbf{x}_u \rVert\,\lVert \mathbf{x}_v \rVert = (1 + u^2 + v^2)^2$.
2. Ánh xạ $(u, v) \mapsto (-u, v)$ đổi dấu tọa độ thứ nhất $u(1 - u^2/3 + v^2)$ và giữ nguyên hai tọa độ còn lại. Tọa độ thứ nhất bằng $0$ khi $u^2 = 3(1 + v^2)$, và khi đó $(u, v) \ne (-u, v)$ có cùng ảnh. Các điểm này có $u^2 + v^2 = 3 + 4v^2$, gần $3$ khi $v$ nhỏ. Với $v = 0$, các điểm $(\pm\sqrt3, 0)$ đều có ảnh là $(0, 0, 3)$.
3. Các giá trị xấp xỉ $0.51$, $0.47$, $0.12$, $0.013$ và $0.003$. Giá trị giảm mạnh giữa $s = 1.7$ và $s = 1.75$. Hình vuông chứa cặp $(\pm\sqrt3, 0)$ khi $s \ge \sqrt3 \approx 1.732$. Với $s = 1.7$, khoảng cách nhỏ nhất là khoảng cách giữa ảnh của $(\pm 1.7, 0)$, bằng $2(1.7 - 1.7^3/3) \approx 0.12$. Các giá trị phía trên $\sqrt3$ không bằng $0$, vì lưới bỏ sót các cặp chính xác.
:::

::: solution exr:rsf-lean
Mẫu số dương, `field_simp` khử nó, và `ring` kiểm tra $(2u)^2 + (2v)^2 + (r^2 - 1)^2 = (r^2 + 1)^2$. Với phần thứ hai, vế trái trừ $1$ là $(1 + w^2)(\sin^2 t + \cos^2 t - 1)$, và `linear_combination` kiểm tra điều này bằng đẳng thức `Real.sin_sq_add_cos_sq`.

```lean
example (u v : ℝ) :
    (2 * u / (u ^ 2 + v ^ 2 + 1)) ^ 2 + (2 * v / (u ^ 2 + v ^ 2 + 1)) ^ 2
      + ((u ^ 2 + v ^ 2 - 1) / (u ^ 2 + v ^ 2 + 1)) ^ 2 = 1 ∧
    ∀ t w : ℝ, (Real.cos t - w * Real.sin t) ^ 2 + (Real.sin t + w * Real.cos t) ^ 2 - w ^ 2 = 1 := by
  constructor
  · have hd : u ^ 2 + v ^ 2 + 1 ≠ 0 := by positivity
    field_simp
    ring
  · intro t w
    linear_combination (1 + w ^ 2) * Real.sin_sq_add_cos_sq t
```

Điểm đó là $\boldsymbol{\alpha}(t) + w\,(\boldsymbol{\alpha}'(t) + \mathbf{e}_3)$, nên đường thẳng với $t$ cố định là đường thẳng của @prop:rsf-hyperboloid-ruled với dấu $+$.
:::

::: solution exr:rsf-two-orientations
1. Cho $\mathbf{M}$ là một trường pháp tuyến đơn vị. Tại mỗi điểm, $\mathbf{M}(\mathbf{p})$ và $\mathbf{N}(\mathbf{p})$ là các vectơ đơn vị trên đường thẳng $(T_{\mathbf{p}}S)^\perp$, nên $\mathbf{M} \cdot \mathbf{N} = \pm 1$. Hàm này liên tục trên tập liên thông đường $S$, nên theo @prop:path-connected-ivt nó là hằng. Vậy $\mathbf{M} = \mathbf{N}$ hoặc $\mathbf{M} = -\mathbf{N}$.
2. Hai nửa mặt cầu mở liên thông đường, và trên mỗi nửa, pháp tuyến là $\mathbf{p}$ hoặc $-\mathbf{p}$, theo phần 1. Các lựa chọn là tự do, nên có bốn trường.
:::

::: solution exr:rsf-abs-not-regular
Giả sử $S$ chính quy. Theo @prop:rsf-local-graph, có một tập mở $V \ni \mathbf{0}$ sao cho $V \cap S$ là một đồ thị trên một tập mở $D$ của một mặt phẳng tọa độ.

- Trên mặt phẳng $xy$: với $(x, y)$ nhỏ, điểm duy nhất của $S$ nằm trên $(x, y)$ là $(x, y, \lvert x \rvert)$, và nó nằm trong $V$. Vậy $f(x, y) = \lvert x \rvert$ gần $(0, 0)$, hàm này không có đạo hàm riêng theo $x$ tại $(0, 0)$.
- Trên mặt phẳng $xz$: các điểm $(0, y, 0)$ với $y$ nhỏ nằm trong $V \cap S$, và chúng đều nằm trên $(0, 0)$.
- Trên mặt phẳng $yz$: các điểm $(\varepsilon, 0, \varepsilon)$ và $(-\varepsilon, 0, \varepsilon)$ nằm trong $V \cap S$ với $\varepsilon > 0$ nhỏ, và cả hai đều nằm trên $(0, \varepsilon)$.

Mỗi trường hợp đều không thể xảy ra, nên $S$ không phải là một mặt chính quy.
:::

::: solution exr:rsf-compact-normals
Hàm $h(\mathbf{p}) = \mathbf{p} \cdot \mathbf{w}$ liên tục trên tập compact $S$, nên nó đạt giá trị lớn nhất tại một $\mathbf{p}$ nào đó. Cho $\boldsymbol{\alpha}$ là một đường cong trên $S$ với $\boldsymbol{\alpha}(0) = \mathbf{p}$. Khi đó $h \circ \boldsymbol{\alpha}$ đạt cực đại tại $0$, nên $\boldsymbol{\alpha}'(0) \cdot \mathbf{w} = 0$, như trong @ex:rsf-height. Vậy $T_{\mathbf{p}}S \subseteq \mathbf{w}^\perp$, và cả hai đều là mặt phẳng, nên chúng bằng nhau. Khi đó $\mathbf{w}$ trực giao với $T_{\mathbf{p}}S$, nên nó là một pháp tuyến của $S$ tại $\mathbf{p}$.
:::

::: solution exr:rsf-mobius-surface
1. Đặt $c = \cos\frac{u}{2}$, $s = \sin\frac{u}{2}$, $\rho = 2 + vc$, và dùng hệ khung trực chuẩn $\mathbf{e}_r = (\cos u, \sin u, 0)$, $\mathbf{e}_\theta = (-\sin u, \cos u, 0)$, $\mathbf{e}_3$. Khi đó $\mathbf{r}_u = -\frac{v}{2}s\,\mathbf{e}_r + \rho\,\mathbf{e}_\theta + \frac{v}{2}c\,\mathbf{e}_3$ và $\mathbf{r}_v = c\,\mathbf{e}_r + s\,\mathbf{e}_3$. Tích có hướng của chúng là $\rho s\,\mathbf{e}_r + \frac{v}{2}\,\mathbf{e}_\theta - \rho c\,\mathbf{e}_3$, có độ dài $\sqrt{\rho^2 + v^2/4} \ge \rho \ge 2 - \frac12$.
2. Một điểm của $M$ với $y = 0$ và $x > 0$ có $\sin u = 0$ và $\cos u = 1$, nên nó là $\mathbf{r}(0, v)$. Vậy ảnh của $\mathbf{x}$ là $M$ bỏ đi các điểm của nó trong nửa mặt phẳng đóng $\{ y = 0, \ x \ge 0 \}$, là tập mở trong $M$. Với $\mathbf{q} = \mathbf{r}(u, v)$ ta có $(x, y) = \rho\,(\cos u, \sin u)$ với $\rho > 0$, nên $u \in (0, 2\pi)$ là góc của $(x, y)$. Khi đó $\rho = \sqrt{x^2 + y^2}$, $\rho - 2 = vc$ và $z = vs$, nên $v = (\rho - 2)\cos\frac{u}{2} + z\sin\frac{u}{2}$. Cả hai đều là các hàm liên tục của $\mathbf{q}$. Bản đồ $\mathbf{y}$ tương tự với vết cắt dọc theo đoạn thẳng $\mathbf{r}(\pi, v) = (-2, 0, v)$.
3. Theo phần 1 và 2, $\mathbf{x}$ và $\mathbf{y}$ là các bản đồ. Mỗi điểm của $M$ là $\mathbf{r}(u, v)$ với $0 \le u < 2\pi$, nên nó nằm trong ảnh của $\mathbf{x}$, hoặc của $\mathbf{y}$ khi $u = 0$.
:::

::: solution exr:rsf-gauss-tangent
Mục 3 nói rằng một mặt có độ cong liên tục tại một điểm $A$ khi các đường thẳng từ $A$ tới các điểm lân cận của mặt tiến gần tới một mặt phẳng, là mặt phẳng tiếp xúc. Gauss loại trừ các điểm tại đó điều này không đúng, "chẳng hạn như xảy ra tại đỉnh của một mặt nón", và ghi chú rằng các phương pháp của ông cho các nghiệm không xác định ở đó. @prop:rsf-cone chứng minh rằng mặt nón không chính quy tại đỉnh của nó, và tại đó $\nabla F = \mathbf{0}$, nên các đại lượng $P$, $Q$, $R$ của ông đều triệt tiêu.

Mục 4 lấy pháp tuyến với các cosin chỉ phương $X$, $Y$, $Z$, và tìm được $X\,dx + Y\,dy + Z\,dz = 0$ với mọi phương trên mặt. Đây là $T_{\mathbf{p}}S = \mathbf{N}^\perp$. Cách thứ nhất của ông là một phương trình $W = 0$, với pháp tuyến $\pm(P, Q, R)/\sqrt{P^2 + Q^2 + R^2}$ cho $dW = P\,dx + Q\,dy + R\,dz$. Đây là @thm:rsf-level-set và @cor:rsf-level-tangent. Cách thứ hai của ông cho $x$, $y$, $z$ là các hàm của $p$ và $q$, với $dx = a\,dp + a'\,dq$ và tương tự. Pháp tuyến tỉ lệ với $(bc' - cb', \ ca' - ac', \ ab' - ba') = \mathbf{x}_p \times \mathbf{x}_q$, như trong @eq:rsf-unit-normal. Cách thứ ba của ông là một đồ thị $z(x, y)$ với $dz = t\,dx + u\,dy$, như trong @thm:rsf-graph, với pháp tuyến $\pm(-t, -u, 1)/\sqrt{1 + t^2 + u^2}$. Nó là một trường hợp riêng của cách thứ nhất với $W = z - z(x, y)$, và của cách thứ hai với $p = x$ và $q = y$. Cả hai đều cho vectơ $(-t, -u, 1)$. Gauss không đòi hỏi ánh xạ là đơn ánh, điều mà @def:rsf-regular-surface đòi hỏi.
:::

::: solution exr:rsf-gauss-orientation
Trong Mục 2 (VII), định thức $\Delta$ của ba vectơ đơn vị $L$, $L'$, $L''$ dương khi chúng nằm theo cùng thứ tự với các trục $(1)$, $(2)$, $(3)$, và âm với thứ tự ngược lại. Khi đó $\pm\Delta/6$ là thể tích của hình chóp mà chúng căng cùng với tâm. Trong Mục 5, Gauss gọi hai phía của mặt là miền ngoài và miền trong, và lấy pháp tuyến hướng về miền ngoài.

- Cách thứ nhất: nếu $W$ dương về phía miền ngoài, pháp tuyến hướng ra ngoài là $+(P, Q, R)/\sqrt{P^2 + Q^2 + R^2}$. Quy tắc không đổi chừng nào $P$, $Q$, $R$ không cùng triệt tiêu, theo tính liên tục. Đây là @prop:rsf-level-orientable cho một giá trị chính quy.
- Cách thứ hai: lấy nghiệm thứ nhất khi đường $p$, đường $q$ và pháp tuyến hướng ra ngoài nằm giống như các trục $x$, $y$, $z$, tức là khi $\det(\mathbf{x}_p, \mathbf{x}_q, \mathbf{N}) > 0$. Vì $\det(\mathbf{x}_p, \mathbf{x}_q, \mathbf{N}) = (\mathbf{x}_p \times \mathbf{x}_q) \cdot \mathbf{N}$, điều này nói rằng $\mathbf{N}$ là pháp tuyến bản đồ @eq:rsf-chart-normal.
- Cách thứ ba: lấy nghiệm thứ nhất khi $z$ tăng dẫn tới miền ngoài.

Trong Mục 6, độ đo độ cong dương khi một hình nhỏ trên mặt và ảnh của nó trên mặt cầu nằm ở cùng vị trí, và âm khi chúng nằm ở các vị trí ngược nhau. Gauss ghi chú rằng điều này "chỉ có thể đúng khi trên mỗi mặt ta chọn một phía xác định", là phía từ đó pháp tuyến được vẽ ra. Theo cách nói của chúng ta, dấu cần một định hướng, ít nhất là gần điểm đó. Ông nói thêm rằng dấu không đổi khi cả hình và pháp tuyến cùng chuyển sang phía kia. Chương 6 cho thấy điều này bằng định thức của toán tử hình dạng.
:::
