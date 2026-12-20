---
title: Tích phân mặt của hàm
source: content/N2-multivariable-calculus/14-surfaces/04-surf-integral.md
source_hash: "69e72110"
translator: agent
reviewed_by: ""
---

Một vỏ kim loại mỏng có hình dạng của một mặt $S$, và mật độ của nó tại điểm $\mathbf{x}$ là $f(\mathbf{x})$, tính bằng gam trên centimét vuông. Một mảnh nhỏ của vỏ quanh $\mathbf{r}(u, v)$ có diện tích gần với $\lVert \mathbf{N}(u, v) \rVert \, \Delta u \, \Delta v$ và khối lượng gần với $f(\mathbf{r}(u, v)) \, \lVert \mathbf{N}(u, v) \rVert \, \Delta u \, \Delta v$. Tổng trên mọi mảnh là một tổng Riemann, và giới hạn của nó là khối lượng của vỏ.

::: definition def:surface-integral-scalar (Tích phân mặt của một hàm)
Cho $\mathbf{r}$ là một mảnh mặt chính quy với miền tham số $D$, cho $S = \mathbf{r}(D)$, và cho $f$ là một hàm liên tục trên $S$. **Tích phân mặt** của $f$ trên $S$ là
$$ \iint_S f \, dS = \iint_D f\big( \mathbf{r}(u, v) \big) \, \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert \, dA . $$ {#eq:surf-integral}
Với một mặt gồm hữu hạn mảnh có các ảnh chỉ gặp nhau dọc theo các cạnh của chúng, nó là tổng các tích phân trên các mảnh.
:::

::: lean def:surface-integral-scalar
:::

Hàm dưới dấu tích phân ở vế phải liên tục trên $D$, nên tích phân tồn tại. Với $f = 1$, ta được diện tích của @def:surface-area. Tích phân mặt có các quy tắc của tích phân trong Chương 10. Nó tuyến tính theo $f$, nó không âm khi $f \ge 0$, và nó nằm giữa $\min f \cdot \operatorname{area}(S)$ và $\max f \cdot \operatorname{area}(S)$. Trong @sec:surf-reparametrization, ta chứng minh rằng nó không phụ thuộc vào mảnh.

Với tích phân mặt, ta định nghĩa các đại lượng giống như với một miền của mặt phẳng. [Giá trị trung bình]{.idx} của $f$ trên $S$ là $\iint_S f \, dS / \operatorname{area}(S)$. Một vỏ có mật độ $\rho$ có khối lượng $M = \iint_S \rho \, dS$, và khối tâm của nó có các tọa độ
$$ \bar{x} = \frac{1}{M} \iint_S x \, \rho \, dS , \qquad \bar{y} = \frac{1}{M} \iint_S y \, \rho \, dS , \qquad \bar{z} = \frac{1}{M} \iint_S z \, \rho \, dS . $$

## Ví dụ

::: example ex:surf-sphere-z2 (Một tích phân trên mặt cầu)
Cho $S$ là mặt cầu bán kính $a$ quanh gốc tọa độ. Ta tính $\iint_S z^2 \, dS$ theo hai cách. Với mảnh của @ex:surf-sphere, $z = a\cos\varphi$ và $dS = a^2 \sin\varphi \, d\varphi \, d\theta$, nên
$$ \iint_S z^2 \, dS = \int_0^{2\pi} \int_0^\pi a^2 \cos^2\varphi \cdot a^2 \sin\varphi \, d\varphi \, d\theta = 2\pi a^4 \Big[ -\frac{\cos^3\varphi}{3} \Big]_0^\pi = \frac{4\pi a^4}{3} . $$
Cách thứ hai dùng tính đối xứng. Một phép quay không gian hoán đổi các trục biến mặt cầu thành chính nó, nên $\iint_S x^2 \, dS = \iint_S y^2 \, dS = \iint_S z^2 \, dS$. Tổng của ba tích phân là $\iint_S a^2 \, dS = a^2 \cdot 4\pi a^2$, nên mỗi tích phân bằng $4\pi a^4 / 3$.
:::

Cách thứ hai cần sự kiện rằng tích phân không thay đổi khi ta di chuyển mặt bằng một phép quay. Điều này suy ra từ @sec:surf-reparametrization, hoặc trực tiếp: nếu $Q$ là một ma trận trực giao, mảnh $Q\mathbf{r}$ có pháp tuyến với độ dài $\lVert Q\mathbf{r}_u \times Q\mathbf{r}_v \rVert = \lVert \mathbf{r}_u \times \mathbf{r}_v \rVert$, theo @prop:cross-orthogonal, vì $Q$ giữ nguyên độ dài và tích vô hướng.

::: example ex:surf-hemisphere-centroid (Khối tâm của một nửa mặt cầu)
Cho $H$ là nửa trên của mặt cầu bán kính $a$, với mật độ hằng bằng 1. Nó là mảnh của @ex:surf-sphere trên $[0, \pi/2] \times [0, 2\pi]$, và diện tích của nó là $2\pi a^2$. Theo tính đối xứng, $\bar{x} = \bar{y} = 0$. Với độ cao,
$$ \iint_H z \, dS = \int_0^{2\pi} \int_0^{\pi/2} a \cos\varphi \cdot a^2 \sin\varphi \, d\varphi \, d\theta = 2\pi a^3 \cdot \frac{1}{2} = \pi a^3 , $$
nên $\bar{z} = \pi a^3 / (2\pi a^2) = a/2$. Khối tâm của vỏ nằm ở giữa tâm và đỉnh. Nửa quả cầu đặc có khối tâm thấp hơn, ở độ cao $3a/8$.
:::

::: example ex:surf-plane-integral (Một tích phân trên một mảnh mặt phẳng)
Cho $S$ là tam giác được cắt ra từ mặt phẳng $x + y + z = 1$ bởi ba mặt phẳng tọa độ. Nó là đồ thị của $f(x, y) = 1 - x - y$ trên tam giác $T$ có các đỉnh $(0, 0)$, $(1, 0)$ và $(0, 1)$. Ở đây $\sqrt{1 + f_x^2 + f_y^2} = \sqrt{3}$, nên
$$ \iint_S x \, dS = \sqrt{3} \iint_T x \, dA = \sqrt{3} \int_0^1 x (1 - x) \, dx = \frac{\sqrt{3}}{6} . $$
Diện tích của $S$ là $\sqrt{3} \cdot \tfrac{1}{2}$, nên giá trị trung bình của $x$ trên $S$ là $1/3$, tọa độ $x$ của trọng tâm tam giác.
:::

Với một đồ thị $z = g(x, y)$ trên $D$, quy tắc của @prop:graph-surface-area cho tổng quát
$$ \iint_S f \, dS = \iint_D f\big( x, y, g(x, y) \big) \sqrt{1 + g_x^2 + g_y^2} \, dA . $$ {#eq:surf-graph-integral}

::: check chk:surf-integral
1. Dùng lập luận đối xứng của @ex:surf-sphere-z2 để tính $\iint_S (x^2 + y^2) \, dS$ trên mặt cầu bán kính $a$.
2. Một cái hộp kín là mặt trụ $x^2 + y^2 = 1$, $0 \le z \le 2$, cùng với hai hình tròn ở đáy và ở nắp. Tính $\iint z \, dS$ trên toàn bộ cái hộp.
:::
