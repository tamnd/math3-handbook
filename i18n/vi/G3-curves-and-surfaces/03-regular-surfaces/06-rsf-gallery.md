---
title: Mặt tròn xoay, mặt kẻ và mặt ống
source: content/G3-curves-and-surfaces/03-regular-surfaces/06-rsf-gallery.md
source_hash: "a84f6e6f"
translator: agent
reviewed_by: ""
---

Ba cách dựng cho ra phần lớn các mặt trong các chương sau. Một đường cong phẳng quay quanh một trục, một đường thẳng di chuyển dọc theo một đường cong, hoặc một đường tròn nhỏ di chuyển dọc theo một đường cong trong không gian. Với mỗi cách, ta tìm nơi mặt nhận được là chính quy.

## Mặt tròn xoay

Cho $\boldsymbol{\beta}(v) = (f(v), g(v))$, $v \in I$, là một đường cong trong nửa mặt phẳng $f > 0$ của mặt phẳng $xz$. Khi nó quay quanh trục $z$, nó quét nên [[surface-of-revolution|mặt tròn xoay]]
$$ \mathbf{x}(u, v) = \big( f(v) \cos u, \ f(v) \sin u, \ g(v) \big) . $$ {#eq:rsf-revolution}
Các đường cong $u = \text{const}$ là các [kinh tuyến]{.idx}, và các đường cong $v = \text{const}$ là các [vĩ tuyến]{.idx}.

::: proposition prop:rsf-revolution (Mặt tròn xoay là chính quy)
Cho $\boldsymbol{\beta}$ chính quy và đơn ánh trên một khoảng mở $I$, với nghịch đảo liên tục trên ảnh của nó. Khi đó ảnh $S$ của @eq:rsf-revolution là một mặt chính quy, và $\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert = f\sqrt{f'^2 + g'^2}$.
:::

::: proof
Chuẩn này là @eq:surf-revolution-normal của N2, và nó dương, vì $f > 0$ và $\boldsymbol{\beta}' \ne \mathbf{0}$. Lấy các thu hẹp của $\mathbf{x}$ lên $(0, 2\pi) \times I$ và lên $(-\pi, \pi) \times I$. Chúng phủ $S$. Với thu hẹp thứ nhất, một điểm $(x, y, z)$ của ảnh xác định $u$ là góc cực của nó trong $(0, 2\pi)$, liên tục bên ngoài nửa mặt phẳng $\{y = 0, x \ge 0\}$, và $v = \boldsymbol{\beta}^{-1}\big( \sqrt{x^2 + y^2}, z \big)$, cũng liên tục. Vậy thu hẹp này đơn ánh với nghịch đảo liên tục, và ảnh của nó, tức $S$ bỏ đi một kinh tuyến, mở trong $S$. Bản đồ thứ hai tương tự.
:::

[[torus|Mặt xuyến]] với $f = A + R\cos v$, $g = R\sin v$ và $A > R > 0$ có đường tròn mặt cắt khép kín. Thu hẹp $v$ lên hai khoảng mở có độ dài nhỏ hơn $2\pi$ phủ đường tròn, và cùng chứng minh đó áp dụng được với bốn bản đồ. Phần tử diện tích của nó là $R(A + R\cos v)$. [Mặt dây xích]{.idx} có $f = \cosh v$ và $g = v$ trên $I = \mathbb{R}$. Nó là mặt tròn xoay của một đường dây xích, và Chương 11 cho thấy nó là một mặt cực tiểu.

## Mặt kẻ

::: definition def:rsf-ruled-surface (Mặt kẻ)
Cho $\boldsymbol{\alpha}$ và $\mathbf{w}$ là các ánh xạ trơn từ một khoảng mở $J$ vào $\mathbb{R}^3$ với $\mathbf{w}(t) \ne \mathbf{0}$. Một **mặt kẻ** là một mặt chính quy được cho gần mỗi điểm bởi một bản đồ có dạng
$$ \mathbf{x}(t, v) = \boldsymbol{\alpha}(t) + v\,\mathbf{w}(t) . $$ {#eq:rsf-ruled}
Các đường thẳng $v \mapsto \boldsymbol{\alpha}(t) + v\,\mathbf{w}(t)$ là các [đường sinh]{.idx}, và $\boldsymbol{\alpha}$ là một [đường chuẩn]{.idx}.
:::

::: lean def:rsf-ruled-surface
:::

Từ @eq:rsf-ruled, $\mathbf{x}_t = \boldsymbol{\alpha}' + v\,\mathbf{w}'$ và $\mathbf{x}_v = \mathbf{w}$, nên ánh xạ chính quy tại nơi
$$ \mathbf{x}_t \times \mathbf{x}_v = \boldsymbol{\alpha}' \times \mathbf{w} + v\,\mathbf{w}' \times \mathbf{w} \ne \mathbf{0} . $$ {#eq:rsf-ruled-normal}

::: example ex:rsf-ruled (Mặt trụ, mặt nón và mặt đinh ốc)
1. Một [mặt trụ tổng quát]{.idx} có $\mathbf{w}$ hằng. Với một đường cong phẳng chính quy $\boldsymbol{\alpha}$ trong $z = 0$ và $\mathbf{w} = \mathbf{e}_3$, @eq:rsf-ruled-normal là $\boldsymbol{\alpha}' \times \mathbf{e}_3 \ne \mathbf{0}$.
2. Một [mặt nón tổng quát]{.idx} có $\boldsymbol{\alpha}$ hằng, là đỉnh. Với một đường cong chính quy $\mathbf{w}$ trên mặt cầu đơn vị và $v > 0$, @eq:rsf-ruled-normal là $v\,\mathbf{w}' \times \mathbf{w} \ne \mathbf{0}$, vì $\mathbf{w}' \perp \mathbf{w}$. Đỉnh $v = 0$ không nằm trên mặt, như @prop:rsf-cone đòi hỏi.
3. [Mặt đinh ốc]{.idx} $\mathbf{x}(t, v) = (v\cos t, v\sin t, ct)$ với $c \ne 0$ có $\boldsymbol{\alpha} = (0, 0, ct)$ và $\mathbf{w} = (\cos t, \sin t, 0)$. Ở đây $\mathbf{x}_t \times \mathbf{x}_v = (-c\sin t, c\cos t, -v)$, có độ dài $\sqrt{c^2 + v^2} > 0$. Một điểm $(x, y, z)$ của ảnh cho lại $t = z/c$ và $v = x\cos t + y\sin t$, cả hai đều liên tục. Vậy $\mathbf{x}$ là một bản đồ duy nhất trên toàn bộ $\mathbb{R}^2$.
:::

Một mặt có thể chứa nhiều hơn một họ đường thẳng.

::: definition def:rsf-doubly-ruled (Mặt kẻ kép)
Một mặt chính quy là một **mặt kẻ kép** khi qua mỗi điểm của nó có hai đường thẳng khác nhau mà các đoạn mở của chúng gần điểm đó nằm trong mặt.
:::

::: lean def:rsf-doubly-ruled
:::

::: proposition prop:rsf-hyperboloid-ruled (Hyperboloid là mặt kẻ kép)
Qua mỗi điểm $\mathbf{p}$ của hyperboloid $S \colon x^2 + y^2 - z^2 = 1$ có đúng hai đường thẳng nằm trong $S$. Với $\boldsymbol{\alpha}(t) = (\cos t, \sin t, 0)$, chúng là các đường thẳng $\boldsymbol{\alpha}(t) + v\,\big( \boldsymbol{\alpha}'(t) \pm \mathbf{e}_3 \big)$.
:::

::: proof
Cho $\mathbf{d} \ne \mathbf{0}$. Vì $\mathbf{p} \in S$, điểm $\mathbf{p} + s\mathbf{d}$ nằm trên $S$ khi và chỉ khi
$$ 2s\,(p_1d_1 + p_2d_2 - p_3d_3) + s^2\,(d_1^2 + d_2^2 - d_3^2) = 0 . $$
Điều này đúng với mọi $s$ khi và chỉ khi cả hai biểu thức trong ngoặc bằng $0$. Nếu $d_3 = 0$ thì biểu thức thứ hai cho $\mathbf{d} = \mathbf{0}$, nên ta có thể co giãn $\mathbf{d}$ để $d_3 = 1$. Khi đó $(d_1, d_2)$ nằm trên đường tròn đơn vị và trên đường thẳng $p_1x + p_2y = p_3$. Khoảng cách từ gốc tọa độ tới đường thẳng này là $|p_3|/\sqrt{p_1^2 + p_2^2} = |p_3|/\sqrt{1 + p_3^2} < 1$, nên nó cắt đường tròn tại đúng hai điểm.

Với khẳng định thứ hai, điểm $\boldsymbol{\alpha}(t) + v\,(\boldsymbol{\alpha}' \pm \mathbf{e}_3) = (\cos t - v\sin t, \ \sin t + v\cos t, \ \pm v)$ có $x^2 + y^2 = 1 + v^2 = 1 + z^2$, nên các đường thẳng này nằm trong $S$. Hai tọa độ đầu của nó là vectơ $(1, v)$ quay một góc $t$. Cho $\mathbf{p} \in S$ và $v = \pm p_3$. Các vectơ $(1, v)$ và $(p_1, p_2)$ có cùng độ dài $\sqrt{1 + p_3^2}$, nên một phép quay một góc $t$ nào đó ánh xạ vectơ này thành vectơ kia. Khi đó $\mathbf{p}$ nằm trên đường thẳng ứng với $t$ này, với mỗi dấu. Hai đường thẳng có các phương $\boldsymbol{\alpha}' \pm \mathbf{e}_3$, nên chúng khác nhau.
:::

::: lean prop:rsf-hyperboloid-ruled
:::

@fig:rsf-ruled cho thấy hai họ đường thẳng trên hyperboloid, cùng với mặt đinh ốc và một mặt ống. Paraboloid hyperbolic $z = xy$ cũng là mặt kẻ kép (@exr:rsf-saddle-ruled), và một mặt phẳng chứa một đường thẳng qua mỗi điểm theo mỗi phương của nó.

## Mặt ống

Cho $\boldsymbol{\beta}$ là một đường cong được tham số hóa theo độ dài cung với độ cong $\kappa > 0$, để nó có một [[frenet-frame|hệ khung Frenet]] $\mathbf{T}, \mathbf{N}, \mathbf{B}$, và cho $r > 0$.

::: definition def:rsf-tube (Mặt ống)
**Mặt ống** bán kính $r$ quanh $\boldsymbol{\beta}$ là ảnh của
$$ \mathbf{x}(s, \theta) = \boldsymbol{\beta}(s) + r\,\big( \cos\theta\,\mathbf{N}(s) + \sin\theta\,\mathbf{B}(s) \big) . $$ {#eq:rsf-tube}
:::

::: lean def:rsf-tube
:::

Đặt $\mathbf{n} = \cos\theta\,\mathbf{N} + \sin\theta\,\mathbf{B}$ và $\mathbf{e} = -\sin\theta\,\mathbf{N} + \cos\theta\,\mathbf{B}$. Các phương trình Frenet @eq:cur-frenet cho
$$ \mathbf{x}_s = (1 - r\kappa\cos\theta)\,\mathbf{T} + r\tau\,\mathbf{e} , \qquad \mathbf{x}_\theta = r\,\mathbf{e} , \qquad \mathbf{x}_s \times \mathbf{x}_\theta = -r\,(1 - r\kappa\cos\theta)\,\mathbf{n} . $$ {#eq:rsf-tube-normal}
Vậy mặt ống chính quy tại nơi $r\kappa\cos\theta \ne 1$, và tại mọi điểm khi $r\kappa < 1$. Pháp tuyến đơn vị là $\pm\mathbf{n}$, hướng từ tâm đường tròn tới điểm đó. Ánh xạ vẫn có thể tự cắt nếu hai cung xa nhau của $\boldsymbol{\beta}$ đến gần nhau. Với một đường cong đóng không có điểm kép và $r$ đủ nhỏ, mặt ống là một mặt chính quy, là một mặt xuyến bị thắt nút nếu $\boldsymbol{\beta}$ bị thắt nút. Ta không chứng minh điều này ở đây.

::: figure fig:rsf-ruled {fig=g3-rsf-ruled width=1.0}
Bên trái: mặt đinh ốc, với các đường sinh của nó. Ở giữa: hyperboloid $x^2 + y^2 - z^2 = 1$ với hai họ đường thẳng của @prop:rsf-hyperboloid-ruled. Bên phải: mặt ống bán kính $r = 0.3$ quanh đường đinh ốc $(\cos t, \sin t, 0.4t)$, $0 \le t \le 4\pi$, với $r\kappa = 0.26$.
:::

::: check chk:rsf-gallery
1. Tìm các kinh tuyến và vĩ tuyến của mặt cầu xem như một mặt tròn xoay với $f = \cos v$, $g = \sin v$.
2. Mặt kẻ $\mathbf{x}(t, v) = (t, 0, 0) + v\,(0, \cos t, \sin t)$ chính quy tại đâu?
3. Chứng tỏ rằng mặt ống quanh một đường tròn bán kính $A > r$ là mặt xuyến của @eq:surf-torus với $a = r$ và $R = A$, sau phép đổi $\theta \mapsto \pi - \theta$.
:::
