---
title: "Các dạng kiểu (1, 0) và (0, 1)"
source: content/G6-riemann-surfaces/03-forms-on-surfaces/02-sdf-forms.md
source_hash: "1b2299e7"
translator: agent
reviewed_by: ""
---

Một mặt Riemann là một mặt trơn, nên nó có các dạng vi phân của G4. Cấu trúc phức tách mỗi $1$-dạng phức thành hai phần, một phần hành xử như $dz$ và một phần hành xử như $d\bar{z}$. Đạo hàm ngoài cũng tách theo cùng cách đó.

## Các dạng phức

Cho $X$ là một mặt Riemann. Theo @prop:rsurf-orientable, nó là một mặt trơn có định hướng, trên đó mọi bản đồ phức $z = x + i y$ đều dương. Một $k$-dạng phức trên $X$ là một tổng $\omega = \alpha + i \beta$ của hai $k$-dạng $\alpha$ và $\beta$ theo nghĩa của @def:dfm-k-form. Với $k = 1$, giá trị $\omega_p$ của nó tại một điểm là một ánh xạ $\mathbb{R}$-tuyến tính $T_p X \to \mathbb{C}$, tức là một tổ hợp của các [[cotangent-space|đối vectơ]] với hệ số phức (@def:tgt-cotangent-space). Tích ngoài, đạo hàm ngoài (@def:dfm-exterior-derivative), kéo lùi và tích phân được mở rộng theo tính $\mathbb{C}$-tuyến tính, và $\bar{\omega} = \alpha - i \beta$. Trong chương này các dạng đều trơn và phức, trừ khi ta nói khác.

Trong một bản đồ $z = x + i y$, đặt $dz = dx + i \, dy$ và $d\bar{z} = dx - i \, dy$. Khi đó $dx = \frac{1}{2} (dz + d\bar{z})$ và $dy = \frac{1}{2i} (dz - d\bar{z})$. Vậy trên miền của bản đồ, mỗi $1$-dạng là
$$ P \, dx + Q \, dy = \tfrac{1}{2} (P - i Q) \, dz + \tfrac{1}{2} (P + i Q) \, d\bar{z} . $$ {#eq:sdf-type-split}
Với các $2$-dạng, từ $dx \wedge dx = 0 = dy \wedge dy$ ta được
$$ dz \wedge d\bar{z} = -2 i \, dx \wedge dy , \qquad dx \wedge dy = \tfrac{i}{2} \, dz \wedge d\bar{z} . $$ {#eq:sdf-area}

Cho $w$ là một bản đồ khác. Trên phần giao, $w$ là một hàm chỉnh hình của $z$ với đạo hàm $w' = dw/dz$, và các phương trình Cauchy-Riemann cho
$$ dw = w' \, dz , \qquad d\bar{w} = \overline{w'} \, d\bar{z} , \qquad dw \wedge d\bar{w} = |w'|^2 \, dz \wedge d\bar{z} . $$ {#eq:sdf-chart-change}
Vậy một bội của $dz$ là một bội của $dw$, và một bội của $d\bar{z}$ là một bội của $d\bar{w}$.

::: definition def:sdf-type (Kiểu của một 1-dạng) {lean="none: Mathlib không có dạng vi phân trên đa tạp, nên không có các dạng kiểu (1, 0) và (0, 1)"}
Một $1$-dạng $\omega$ trên $X$ là một **dạng kiểu (1, 0)** nếu trong mỗi bản đồ nó bằng $f \, dz$ với một hàm trơn $f$. Nó là một **dạng kiểu (0, 1)** nếu trong mỗi bản đồ nó bằng $f \, d\bar{z}$. Ta cũng nói $\omega$ có kiểu $(1, 0)$ hay $(0, 1)$. Theo @eq:sdf-chart-change, chỉ cần kiểm tra các bản đồ của một tập bản đồ.
:::

Theo @eq:sdf-type-split, mỗi $1$-dạng là $\omega = \omega^{1,0} + \omega^{0,1}$ với hai phần thuộc hai kiểu. Hai phần này là duy nhất, vì tại mỗi điểm $dz$ và $d\bar{z}$ độc lập tuyến tính trên $\mathbb{C}$. Vậy chúng không phụ thuộc vào bản đồ. Nếu $\omega$ có kiểu $(1, 0)$ thì $\bar{\omega}$ có kiểu $(0, 1)$. Nếu $\omega$ và $\eta$ có cùng kiểu thì $\omega \wedge \eta = 0$, vì $dz \wedge dz = 0$.

Có thể đọc ra kiểu mà không cần bản đồ. Trong một bản đồ, vectơ tiếp xúc $a \, \partial_x + b \, \partial_y$ ứng với số phức $a + i b$, và theo @eq:sdf-chart-change phép nhân với $i$ không phụ thuộc vào bản đồ. Ta viết $J \colon T_p X \to T_p X$ cho phép nhân này, nên $J \partial_x = \partial_y$ và $J \partial_y = -\partial_x$. Khi đó $dz(J v) = i \, dz(v)$ và $d\bar{z}(J v) = - i \, d\bar{z}(v)$. Vậy $\omega$ có kiểu $(1, 0)$ khi mỗi $\omega_p$ là $\mathbb{C}$-tuyến tính, và có kiểu $(0, 1)$ khi mỗi $\omega_p$ là phản tuyến tính (@fig:sdf-type).

::: figure fig:sdf-type {fig=g6-sdf-type width=0.95}
Đối vectơ thực $\alpha = 1.2 \, dx + 0.8 \, dy$ và hai phần của nó, xem như các ánh xạ từ đường tròn đơn vị các vectơ tiếp xúc $v = e^{it}$ vào $\mathbb{C}$. (a) $\alpha^{1,0}(v) = a e^{it}$ với $a = 0.6 - 0.4 i$ quay cùng chiều với $v$. (b) $\alpha^{0,1}(v) = \bar{a} e^{-it}$ quay ngược chiều với $v$. (c) Tổng của chúng $\alpha(v) = 2 \operatorname{Re}(a e^{it})$ luôn nằm trên trục thực, giữa $-2|a|$ và $2|a|$. Các chấm là các giá trị tại $t = 0$, $\pi/4$ và $\pi/2$.
:::

## Các toán tử ∂ và ∂̄

Cho $f$ là một hàm trơn trên $X$. Trong một bản đồ, hai phần của $df$ được cho bởi các [[wirtinger-derivatives|đạo hàm Wirtinger]] (@def:hol-wirtinger): với $P = f_x$ và $Q = f_y$, đẳng thức @eq:sdf-type-split trở thành
$$ df = \frac{\partial f}{\partial z} \, dz + \frac{\partial f}{\partial \bar{z}} \, d\bar{z} . $$ {#eq:sdf-df-split}

::: definition def:sdf-dolbeault (Các toán tử $\partial$ và $\bar{\partial}$) {lean="none: Mathlib không có dạng vi phân trên đa tạp và không có đạo hàm ngoài của các dạng đó"}
Với một hàm $f$ trên $X$, $\partial f$ là phần kiểu $(1, 0)$ của $df$, và $\bar{\partial} f$ là phần kiểu $(0, 1)$. Với một $1$-dạng $\omega$, đặt
$$ \partial \omega = d(\omega^{0,1}) , \qquad \bar{\partial} \omega = d(\omega^{1,0}) . $$ {#eq:sdf-dolbeault}
Toán tử $\bar{\partial}$ là **toán tử Dolbeault** của $X$.
:::

Vậy $d = \partial + \bar{\partial}$ trên các hàm và trên các $1$-dạng. Trong một bản đồ, cho $\omega = f \, dz + g \, d\bar{z}$ và viết $f_{\bar{z}} = \partial f/\partial \bar{z}$, $g_z = \partial g/\partial z$. Khi đó $\bar{\partial} \omega = df \wedge dz = f_{\bar{z}} \, d\bar{z} \wedge dz$ và $\partial \omega = dg \wedge d\bar{z} = g_z \, dz \wedge d\bar{z}$. Theo định nghĩa $\partial \partial f = d((\partial f)^{0,1}) = 0$, và tương tự $\bar{\partial} \bar{\partial} f = 0$. Vì $d(df) = 0$ (@thm:dfm-dd-zero), ta suy ra $\partial \bar{\partial} f = - \bar{\partial} \partial f$. Trong một bản đồ
$$ \partial \bar{\partial} f = \frac{\partial^2 f}{\partial z \, \partial \bar{z}} \, dz \wedge d\bar{z} = - \frac{i}{2} \Big( \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} \Big) \, dx \wedge dy , $$ {#eq:sdf-laplace}
vì $4 \, \partial^2 f/\partial z \, \partial \bar{z}$ là toán tử Laplace $\Delta f = f_{xx} + f_{yy}$. Hàm $\Delta f$ phụ thuộc vào bản đồ, nhưng dạng $\partial \bar{\partial} f$ thì không. Vì vậy ta có thể nói đến các hàm điều hòa trên một mặt Riemann.

::: proposition prop:sdf-holomorphic-dbar (Hàm chỉnh hình) {lean="none: phát biểu dùng các toán tử Dolbeault trên các dạng trên một mặt, mà Mathlib không có"}
Cho $f$ là một hàm trơn trên một mặt Riemann $X$. Khi đó $f$ chỉnh hình khi và chỉ khi $\bar{\partial} f = 0$, và trong trường hợp đó $df = \partial f$.
:::

::: proof
Theo @eq:sdf-df-split, $\bar{\partial} f = 0$ khi và chỉ khi $\partial f/\partial \bar{z} = 0$ trong mỗi bản đồ. Với $f$ trơn, đây chính là cặp phương trình Cauchy-Riemann, nên nó nói rằng $f$ chỉnh hình trong mỗi bản đồ (@thm:hol-cauchy-riemann). Khi đó $df = \partial f + \bar{\partial} f = \partial f$.
:::

Một ánh xạ chỉnh hình $F \colon X \to Y$ tôn trọng tất cả những điều này. Trong các bản đồ ta có $w = F(z)$, nên $F^* dw = F'(z) \, dz$ và $F^* d\bar{w} = \overline{F'(z)} \, d\bar{z}$. Vậy $F^*$ bảo toàn kiểu, và vì $F^* d = d F^*$ (@thm:dfm-pullback-d), ta cũng có $F^* \partial = \partial F^*$ và $F^* \bar{\partial} = \bar{\partial} F^*$.

::: check chk:sdf-forms
1. Tách $dx$ và $x \, dx + y \, dy$ thành các phần kiểu $(1, 0)$ và $(0, 1)$ trên $\mathbb{C}$.
2. Tính $\bar{\partial} f$ và $\partial \bar{\partial} f$ với $f = |z|^2$.
3. Cho $f$ trơn với $\partial f = 0$. Chứng minh rằng $\bar{f}$ chỉnh hình.
:::
