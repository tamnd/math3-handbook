---
title: Mặt tham số hóa
source: content/N2-multivariable-calculus/14-surfaces/01-surf-parametrized.md
source_hash: "09bf5565"
translator: agent
reviewed_by: ""
---

Một đường cong có một tham số $t$, chạy trên một khoảng. Một mặt có hai tham số $u$ và $v$, chạy trên một miền $D$ của mặt phẳng. Trong chương này, một miền thuộc loại của Chương 10: một tập đóng, bị chặn và đo được Jordan (@def:jordan-measurable), để các hàm liên tục trên nó có tích phân. Các hình chữ nhật, các hình tròn và các miền nằm giữa hai đồ thị thuộc loại này.

::: definition def:parametrized-surface (Mặt tham số hóa)
Cho $D \subseteq \mathbb{R}^2$ là một tập đóng, bị chặn và đo được Jordan. Một **mặt tham số hóa** với miền tham số $D$ là một ánh xạ $\mathbf{r} \colon U \to \mathbb{R}^3$ thuộc lớp $C^1$ trên một tập mở $U$ chứa $D$, mà ta dùng các giá trị của nó trên $D$. Ta viết
$$ \mathbf{r}(u, v) = \big( x(u, v), \ y(u, v), \ z(u, v) \big) , $$
và ta gọi ảnh $S = \mathbf{r}(D)$ là mặt mà $\mathbf{r}$ tham số hóa.
:::

::: lean def:parametrized-surface
:::

Ta cũng gọi một mặt tham số hóa là một [mảnh]{.idx}, vì ảnh của nó thường là một mảnh của một mặt lớn hơn.

Ta đòi hỏi một tập mở $U$ quanh $D$ vì cùng lý do như trong Chương 13. Khi đó các đạo hàm riêng $\mathbf{r}_u = \partial \mathbf{r} / \partial u$ và $\mathbf{r}_v = \partial \mathbf{r} / \partial v$ cũng tồn tại trên biên của $D$, và chúng liên tục trên $D$. Mỗi tọa độ của $\mathbf{r}_u$ là đạo hàm riêng của tọa độ tương ứng của $\mathbf{r}$, nên $\mathbf{r}_u = (x_u, y_u, z_u)$.

Nếu ta cố định $v = v_0$, ánh xạ $u \mapsto \mathbf{r}(u, v_0)$ là một đường cong trên mặt, và vận tốc của nó là $\mathbf{r}_u(u, v_0)$. Nếu ta cố định $u = u_0$, ta được một đường cong thứ hai, với vận tốc $\mathbf{r}_v(u_0, v)$. Đây là các **đường tọa độ** của phép tham số hóa. Một lưới các đường thẳng trên $D$ trở thành một lưới các đường tọa độ trên $S$, như @fig:surf-patch cho thấy với một phần của mặt cầu.

::: figure fig:surf-patch {fig=n2-surface-patch width=0.95}
Một mặt tham số hóa. Ở bên trái là miền tham số $D = [\pi/6, \pi/2] \times [0, \pi/2]$ trong mặt phẳng $(\varphi, \theta)$ với một lưới các đường thẳng. Ở bên phải là ảnh của nó qua $\mathbf{r}(\varphi, \theta) = (\sin\varphi \cos\theta, \sin\varphi \sin\theta, \cos\varphi)$, một mảnh của mặt cầu đơn vị. Mỗi đường thẳng đứng của lưới trở thành một vĩ tuyến và mỗi đường nằm ngang trở thành một kinh tuyến. Điểm $\mathbf{r}(\varphi_0, \theta_0)$ là ảnh của điểm được đánh dấu $(\varphi_0, \theta_0)$.
:::

Trong chương này, một [mặt]{.idx} là ảnh của một mặt tham số hóa, hoặc hợp của hữu hạn ảnh như vậy, chẳng hạn sáu mặt vuông của một hình lập phương. Ta cần các hợp này vì một số mặt, chẳng hạn biên của một hình lập phương, không phải là ảnh của một ánh xạ thuộc lớp $C^1$ duy nhất mà không có góc.

## Đồ thị

::: example ex:surf-graph (Đồ thị của một hàm)
Cho $f$ là một hàm thuộc lớp $C^1$ trên một tập mở chứa một miền $D$. Ánh xạ
$$ \mathbf{r}(x, y) = \big( x, \ y, \ f(x, y) \big) , \quad (x, y) \in D , $$
tham số hóa đồ thị của $f$ trên $D$. Ở đây các tham số chính là các tọa độ $x$ và $y$. Các đạo hàm riêng là $\mathbf{r}_x = (1, 0, f_x)$ và $\mathbf{r}_y = (0, 1, f_y)$. Các đường tọa độ là các thiết diện của đồ thị bởi các mặt phẳng $y = y_0$ và $x = x_0$, mà ta đã dùng trong Chương 4 để định nghĩa các đạo hàm riêng.
:::

Một mặt phẳng là một đồ thị nếu nó không thẳng đứng. Ta cũng có thể tham số hóa mặt phẳng đi qua một điểm $\mathbf{p}$ với hai vectơ không song song $\mathbf{a}$ và $\mathbf{b}$ bằng $\mathbf{r}(u, v) = \mathbf{p} + u\mathbf{a} + v\mathbf{b}$, như trong A1. Khi đó $\mathbf{r}_u = \mathbf{a}$ và $\mathbf{r}_v = \mathbf{b}$ tại mỗi điểm.

## Mặt cầu, mặt trụ và mặt nón

::: example ex:surf-sphere (Mặt cầu)
Tọa độ cầu (@def:spherical-map) với một bán kính cố định $a > 0$ cho ánh xạ
$$ \mathbf{r}(\varphi, \theta) = \big( a \sin\varphi \cos\theta, \ a \sin\varphi \sin\theta, \ a \cos\varphi \big) , \quad (\varphi, \theta) \in [0, \pi] \times [0, 2\pi] . $$
Ảnh của nó là mặt cầu $x^2 + y^2 + z^2 = a^2$, vì $a^2 \sin^2\varphi (\cos^2\theta + \sin^2\theta) + a^2 \cos^2\varphi = a^2$. Góc $\varphi$ được đo từ chiều dương của trục $z$, như trong Chương 5, và $\theta$ là góc trong mặt phẳng $xy$. Các đường tọa độ là các vĩ tuyến, nơi $\varphi$ không đổi, và các kinh tuyến, nơi $\theta$ không đổi. @fig:surf-sphere-parametrization cho thấy cả hai góc.
:::

::: figure fig:surf-sphere-parametrization {fig=n2-sphere-parametrization width=0.55}
Mặt cầu bán kính $a$ trong tọa độ cầu. Điểm $\mathbf{r}(\varphi, \theta)$ có góc $\varphi$ so với chiều dương của trục $z$ và góc $\theta$ so với chiều dương của trục $x$, đo trong mặt phẳng $xy$. Qua nó có một vĩ tuyến, nơi $\varphi$ không đổi, và một kinh tuyến, nơi $\theta$ không đổi.
:::

Ánh xạ không phải là đơn ánh trên các cạnh của hình chữ nhật. Cả cạnh $\varphi = 0$ đi đến cực bắc $(0, 0, a)$, cạnh $\varphi = \pi$ đi đến cực nam, và các cạnh $\theta = 0$ và $\theta = 2\pi$ cùng đi đến một nửa đường tròn. Ở phần trong của hình chữ nhật, ánh xạ là đơn ánh. Trong @sec:surf-normal, ta sẽ thấy rằng các cạnh này không gây hại gì, vì chúng có diện tích 0.

::: example ex:surf-cylinder-cone (Một mặt trụ và một mặt nón)
Tọa độ trụ với một bán kính cố định $a$ cho mặt trụ $x^2 + y^2 = a^2$ giữa các độ cao $0$ và $h$:
$$ \mathbf{r}(\theta, z) = (a \cos\theta, \ a \sin\theta, \ z) , \quad (\theta, z) \in [0, 2\pi] \times [0, h] . $$
Mặt nón $z = \sqrt{x^2 + y^2}$ với $0 \le z \le h$ có phép tham số hóa
$$ \mathbf{r}(s, \theta) = (s \cos\theta, \ s \sin\theta, \ s) , \quad (s, \theta) \in [0, h] \times [0, 2\pi] , $$
trong đó $s$ là độ cao và cũng là khoảng cách đến trục $z$. Cả cạnh $s = 0$ đi đến đỉnh $\mathbf{0}$ của mặt nón. Mặt nón cũng là đồ thị của $f(x, y) = \sqrt{x^2 + y^2}$ trên hình tròn bán kính $h$. Nhưng $f$ không có đạo hàm riêng tại gốc tọa độ, nên đồ thị này không phải là một mặt tham số hóa theo nghĩa của @def:parametrized-surface.
:::

## Mặt xuyến

Lấy đường tròn bán kính $a$ có tâm $(R, 0, 0)$ trong mặt phẳng $xz$, trong đó $0 < a < R$, và quay nó quanh trục $z$. Mặt mà nó quét ra là một **mặt xuyến**, mặt của một chiếc vòng. Một điểm của đường tròn có các tọa độ $x = R + a \cos v$ và $z = a \sin v$. Khi ta quay nó một góc $u$ quanh trục $z$, nó di chuyển đến
$$ \mathbf{r}(u, v) = \big( (R + a \cos v) \cos u, \ (R + a \cos v) \sin u, \ a \sin v \big) , \quad (u, v) \in [0, 2\pi] \times [0, 2\pi] . $$ {#eq:surf-torus}
Các đường tọa độ với $v$ cố định là các đường tròn nằm ngang quanh trục $z$, có bán kính $R + a \cos v$. Các đường tọa độ với $u$ cố định là các bản sao của đường tròn ban đầu, có bán kính $a$. @fig:surf-torus cho thấy cả hai. Ánh xạ là đơn ánh trên phần trong của hình vuông, và trên biên, nó dán các cạnh đối diện: $\mathbf{r}(0, v) = \mathbf{r}(2\pi, v)$ và $\mathbf{r}(u, 0) = \mathbf{r}(u, 2\pi)$.

::: figure fig:surf-torus {fig=n2-torus width=0.7}
Mặt xuyến @eq:surf-torus với $R = 2$ và $a = 0.7$. Đường tròn nằm ngang có màu có $v = 0$; nó là xích đạo ngoài, có bán kính $R + a$. Đường tròn nhỏ có màu có $u = 0$; nó là đường tròn bán kính $a$ mà ta quay quanh trục $z$.
:::

## Mặt tròn xoay

Mặt cầu, mặt trụ, mặt nón và mặt xuyến đều đến từ một đường cong trong mặt phẳng $xz$ mà ta quay quanh trục $z$. Cho $t \mapsto (g(t), h(t))$ với $c \le t \le d$ là một đường cong thuộc lớp $C^1$ với $g(t) \ge 0$. Quay điểm $(g(t), 0, h(t))$ một góc $\theta$ quanh trục $z$ cho **mặt tròn xoay**
$$ \mathbf{r}(t, \theta) = \big( g(t) \cos\theta, \ g(t) \sin\theta, \ h(t) \big) , \quad (t, \theta) \in [c, d] \times [0, 2\pi] . $$ {#eq:surf-revolution}
Đường cong $(g, h)$ là **đường cong sinh** của mặt, và $g(t)$ là khoảng cách từ điểm đến trục. Các đường tọa độ với $t$ cố định là các đường tròn bán kính $g(t)$ ở độ cao $h(t)$, và các đường tọa độ với $\theta$ cố định là các bản sao của đường cong sinh, như @fig:surf-revolution cho thấy.

::: figure fig:surf-revolution {fig=n2-surface-of-revolution width=0.85}
Một mặt tròn xoay. Ở bên trái là đường cong sinh $(g(t), h(t))$ trong mặt phẳng $xz$, với $g(t) = 1 + 0.4 \sin(2t)$ và $h(t) = t$ với $0 \le t \le 3$. Ở bên phải là mặt mà nó quét ra khi quay quanh trục $z$. Đường tròn có màu có bán kính $g(t)$ ở độ cao $h(t)$ với $t = 2$.
:::

Mặt cầu bán kính $a$ có đường cong sinh $g(t) = a \sin t$, $h(t) = a \cos t$ với $0 \le t \le \pi$. Mặt trụ có $g = a$ và $h(t) = t$, mặt nón có $g(t) = h(t) = t$, và mặt xuyến có $g(v) = R + a \cos v$ và $h(v) = a \sin v$.

::: check chk:surf-parametrized
1. Tham số hóa phần của mặt phẳng $x + y + z = 1$ với $x \ge 0$, $y \ge 0$ và $z \ge 0$ như một đồ thị trên một miền của mặt phẳng $xy$.
2. Tham số hóa paraboloid $z = x^2 + y^2$ với $z \le 4$ như một mặt tròn xoay. $g$ và $h$ là gì?
:::
