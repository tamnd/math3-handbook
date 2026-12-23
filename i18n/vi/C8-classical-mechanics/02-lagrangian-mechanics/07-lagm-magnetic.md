---
title: "Các lực phụ thuộc vào vận tốc"
source: content/C8-classical-mechanics/02-lagrangian-mechanics/07-lagm-magnetic.md
source_hash: "a227fb95"
translator: agent
reviewed_by: ""
---

Lực Coriolis đến từ một số hạng của $L$ tuyến tính theo $\mathbf{v}$. Lực của một từ trường cũng phụ thuộc vào vận tốc và không sinh công. Nó cũng đến từ một số hạng tuyến tính.

## Lagrangian của một điện tích

Một điểm có điện tích $e$ trong một điện trường $\mathbf{E}(\mathbf{x}, t)$ và một từ trường $\mathbf{B}(\mathbf{x}, t)$ chịu lực Lorentz $e(\mathbf{E} + \mathbf{x}' \times \mathbf{B})$. Ta viết chữ đậm $\mathbf{E}$ cho điện trường và $E$ cho năng lượng. Các trường đến từ một thế điện $\phi(\mathbf{x}, t)$ và một [[vector-potential|thế vectơ]] $\mathbf{A}(\mathbf{x}, t)$:
$$ \mathbf{E} = -\nabla\phi - \frac{\partial\mathbf{A}}{\partial t} , \qquad \mathbf{B} = \operatorname{curl}\mathbf{A} . $$ {#eq:lagm-potentials}

::: proposition prop:lagm-lorentz (Lực Lorentz)
Lagrangian
$$ L(\mathbf{x}, \mathbf{v}, t) = \tfrac12 m\lvert\mathbf{v}\rvert^2 + e\,\mathbf{A}(\mathbf{x}, t) \cdot \mathbf{v} - e\,\phi(\mathbf{x}, t) $$ {#eq:lagm-charge-l}
có các phương trình Lagrange $m\mathbf{x}'' = e(\mathbf{E} + \mathbf{x}' \times \mathbf{B})$. Hàm năng lượng của nó là $E = \frac12 m\lvert\mathbf{v}\rvert^2 + e\phi$.
:::

::: lean prop:lagm-lorentz
:::

Bạn chứng minh phần thứ nhất trong @exr:lagm-lorentz. Với phần thứ hai, $\mathbf{v} \cdot \partial L/\partial\mathbf{v} = m\lvert\mathbf{v}\rvert^2 + e\,\mathbf{A} \cdot \mathbf{v}$, và trừ đi $L$ còn lại $\frac12 m\lvert\mathbf{v}\rvert^2 + e\phi$. Thế vectơ vắng mặt, vì lực từ không sinh công. Vậy nếu $\mathbf{A}$ và $\phi$ không phụ thuộc vào $t$, năng lượng là hằng số theo @thm:lagm-energy.

Hãy so sánh @eq:lagm-charge-l với @eq:lagm-frame-l. Số hạng tuyến tính $m(\boldsymbol{\Omega} \times \mathbf{y}) \cdot \mathbf{v}$ là số hạng của một trường không đổi với $e\mathbf{B} = 2m\boldsymbol{\Omega}$. Vậy lực Coriolis tác động như một lực từ.

::: pitfall pit:lagm-canonical-momentum (Đạo hàm theo $v$ không phải là $mv$)
Ở đây $\partial L/\partial\mathbf{v} = m\mathbf{v} + e\mathbf{A}$, chứ không phải $m\mathbf{v}$. Các đạo hàm $p_i = \partial L/\partial v^i$ trở thành các tọa độ của Chương 7. Chúng phụ thuộc vào cách chọn $\mathbf{A}$, còn $m\mathbf{v}$ thì không.
:::

## Các hàm khác nhau, cùng các chuyển động

Thế vectơ của một trường không duy nhất: $\mathbf{A} + \nabla\chi$ có cùng rot với mọi $\chi$ trơn (@prop:curl-grad-zero). Khẳng định tiếp theo cho thấy một cách chọn như vậy không làm thay đổi các chuyển động.

::: proposition prop:lagm-gauge (Cộng thêm một đạo hàm theo thời gian)
Cho $f$ là một hàm trơn trên $Q \times J$, và cho
$$ \tilde{L}(q, v, t) = L(q, v, t) + \frac{\partial f}{\partial t}(q, t) + \sum_{i=1}^n\frac{\partial f}{\partial q^i}(q, t)\,v^i . $$ {#eq:lagm-gauge}
Khi đó $L$ và $\tilde{L}$ có cùng các phương trình Lagrange.
:::

::: lean prop:lagm-gauge
:::

Dọc theo một đường cong số hạng thêm vào là $\frac{d}{dt}f(q(t), t)$. Chứng minh là @exr:lagm-gauge. Với $f = e\chi(\mathbf{x}, t)$, sự thay đổi biến các thế $(\mathbf{A}, \phi)$ của @eq:lagm-charge-l thành $(\mathbf{A} + \nabla\chi, \phi - \partial\chi/\partial t)$, và theo @eq:lagm-potentials các trường giữ nguyên. Ví dụ $L = q^2v$ của @pit:lagm-partial là trường hợp cộng $f = q^3/3$ vào $L = 0$.

## Các trường không đổi

::: example ex:lagm-magnetic (Các đường tròn trong một từ trường)
Cho $\mathbf{B} = (0, 0, B)$ không đổi với $eB > 0$, và $\mathbf{E} = \mathbf{0}$. Lấy $\mathbf{A} = \frac12\mathbf{B} \times \mathbf{x} = \frac{B}{2}(-y, x, 0)$ và $\phi = 0$. Khi đó $\operatorname{curl}\mathbf{A} = (0, 0, B)$ và
$$ L = \tfrac12 m(x'^2 + y'^2 + z'^2) + \tfrac12 eB(xy' - yx') . $$
Phương trình Lagrange cho $x$ là $\frac{d}{dt}(mx' - \frac12 eBy) = \frac12 eBy'$. Cùng với các phương trình cho $y$ và $z$,
$$ x'' = \frac{eB}{m}y' , \qquad y'' = -\frac{eB}{m}x' , \qquad z'' = 0 . $$ {#eq:lagm-magnetic}
Cho $c = eB/m$ và $w = x' + iy'$. Khi đó $w' = -icw$, nên $w(t) = w(0)e^{-ict}$. Vận tốc trong mặt phẳng quay theo chiều kim đồng hồ với tốc độ quay không đổi $c$, và độ dài $s$ của nó không đổi. Vậy điểm chạy trên một đường tròn có bán kính $s/c = ms/(eB)$ với tần số
$$ c = \frac{eB}{m} , $$ {#eq:lagm-cyclotron}
và chuyển động dọc theo $z$ với tốc độ không đổi. Tần số không phụ thuộc vào tốc độ: một điện tích nhanh hơn chạy trên một đường tròn lớn hơn trong cùng thời gian.
:::

::: example ex:lagm-drift (Sự trôi trong các trường vuông góc)
Thêm điện trường không đổi $\mathbf{E} = (0, E_0, 0)$, với $\phi = -E_0y$. Các phương trình là $x'' = cy'$ và $y'' = cE_0/B - cx'$. Cho $u = E_0/B$. Trong tọa độ $\xi = x - ut$ chúng trở thành $\xi'' = cy'$ và $y'' = -c\xi'$, các phương trình không có điện trường. Vậy chuyển động là một đường tròn cộng với một sự trôi với vận tốc $u$ dọc theo $x$, vuông góc với cả hai trường. Từ trạng thái nghỉ tại gốc tọa độ,
$$ x = u\Bigl( t - \frac{\sin ct}{c} \Bigr) , \qquad y = \frac{u}{c}(1 - \cos ct) , $$ {#eq:lagm-drift}
một [[cycloid|đường xicloit]] của một bánh xe có bán kính $u/c$ (@thm:pmc-cycloid). Điện tích không chạy ra xa dọc theo $\mathbf{E}$. @fig:lagm-magnetic cho thấy cả hai trường hợp. Các phép thử Go tìm được tần số $c$ và độ trôi $u$ với sai số $10^{-9}$.
:::

::: figure fig:lagm-magnetic {fig=c8-lagm-magnetic width=1.0}
Một điện tích với $eB/m = 1$; từ trường hướng ra khỏi trang giấy. (a) Ba lần xuất phát tại gốc tọa độ với các tốc độ $0.5$, $1$ và $1.5$ sang bên phải. Cả ba đường tròn đều mất thời gian $2\pi$. (b) Các trường vuông góc với độ trôi $E_0/B = 0.3$ sang bên phải. Điện tích xuất phát từ trạng thái nghỉ (đường cong dưới) và với vận tốc $(0.9, 0)$ (đường cong trên, được dời lên).
:::

::: check chk:lagm-magnetic
1. Một điện tích với $eB/m = 2$ xuất phát với vận tốc $(3, 0, 1)$. Mô tả đường đi của nó.
2. Chứng tỏ rằng $\mathbf{A}_1 = (-By, 0, 0)$ có cùng rot với $\mathbf{A}$ của @ex:lagm-magnetic, và tìm $\chi$ với $\mathbf{A}_1 = \mathbf{A} + \nabla\chi$.
3. Với vận tốc ban đầu nào thì điện tích của @ex:lagm-drift chuyển động trên một đường thẳng?
:::
