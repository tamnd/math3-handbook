---
title: Tọa độ trụ và tọa độ cầu
source: content/N2-multivariable-calculus/11-change-of-variables/04-cov-spherical.md
source_hash: "8fc166d8"
translator: agent
reviewed_by: ""
---

Trong không gian, các vật thể có một trục đối xứng là đơn giản trong tọa độ trụ, còn các quả cầu, hình nón và vỏ cầu là đơn giản trong tọa độ cầu. Cả hai đều là những phép đổi biến với định thức Jacobi đã biết từ Chương 5.

## Tọa độ trụ

Ánh xạ tọa độ trụ $\mathbf{C}(r, \theta, z) = (r\cos\theta, \, r\sin\theta, \, z)$ có định thức Jacobi bằng $r$ (@eq:chain-cylindrical). Chứng minh của @thm:polar-integral vẫn đúng mà không cần thay đổi, với một biến thêm $z$. Nếu $E$ là ảnh qua $\mathbf{C}$ của một tập compact đo được Jordan $D$ gồm các điểm $(r, \theta, z)$ với $r \ge 0$, và $\mathbf{C}$ là đơn ánh trên phần trong của $D$, thì
$$ \iiint_E f \, dV = \iiint_D f(r\cos\theta, \, r\sin\theta, \, z) \, r \, dr \, d\theta \, dz . $$ {#eq:cov-cylindrical}
@fig:cov-cylindrical-element cho thấy hộp trụ nhỏ có các cạnh $\Delta r$, $r \, \Delta\theta$ và $\Delta z$.

::: figure fig:cov-cylindrical-element {fig=n2-cylindrical-element width=0.6}
Một hộp trụ nhỏ: các điểm với $r \le \rho \le r + \Delta r$, $\theta \le \phi \le \theta + \Delta\theta$ và $z \le \zeta \le z + \Delta z$. Các cạnh của nó là $\Delta r$, xấp xỉ $r \, \Delta\theta$ và $\Delta z$, nên thể tích của nó xấp xỉ $r \, \Delta r \, \Delta\theta \, \Delta z$.
:::

::: example ex:cov-cylinder-inertia (Một hình trụ đặc)
Cho $E$ là hình trụ đặc $x^2 + y^2 \le R^2$, $0 \le z \le H$, với khối lượng riêng không đổi $\rho_0$ và khối lượng $m = \rho_0 \pi R^2 H$. Mômen quán tính của nó đối với trục $z$ (@def:moment-of-inertia) là
$$ I = \iiint_E (x^2 + y^2) \, \rho_0 \, dV = \rho_0 \int_0^H \int_0^{2\pi} \int_0^R r^2 \cdot r \, dr \, d\theta \, dz = \rho_0 \, H \, 2\pi \, \frac{R^4}{4} = \frac12 m R^2 . $$
Một vành mỏng có cùng khối lượng và bán kính có $I = mR^2$, vì toàn bộ khối lượng của nó ở khoảng cách $R$. Hình trụ đặc chỉ có một nửa giá trị đó, vì phần lớn khối lượng của nó ở gần trục.
:::

## Tọa độ cầu

::: theorem thm:spherical-integral (Tích phân trong tọa độ cầu) {lean="none: Mathlib không có tọa độ cầu"}
Cho $0 \le a < b$, $0 \le \varphi_1 < \varphi_2 \le \pi$ và $\theta_1 < \theta_2 \le \theta_1 + 2\pi$, và cho $E$ là ảnh của hộp $D = [a, b] \times [\varphi_1, \varphi_2] \times [\theta_1, \theta_2]$ qua ánh xạ tọa độ cầu $\mathbf{S}$ (@def:spherical-map). Khi đó với mỗi hàm $f$ liên tục trên $E$,
$$ \iiint_E f \, dV = \int_{\theta_1}^{\theta_2} \int_{\varphi_1}^{\varphi_2} \int_a^b f\big( \mathbf{S}(\rho, \varphi, \theta) \big) \, \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta . $$ {#eq:cov-spherical}
:::

::: proof
Ánh xạ $\mathbf{S}$ thuộc lớp $C^1$ trên $\mathbb{R}^3$, và định thức Jacobi của nó là $\rho^2 \sin\varphi$ (@prop:chain-spherical-determinant). Tại một điểm trong của $D$ ta có $\rho > 0$ và $0 < \varphi < \pi$, nên định thức dương. Ánh xạ là đơn ánh ở đó: $\rho$ là khoảng cách tới gốc tọa độ, $\varphi$ là góc tính từ chiều dương của trục $z$, nằm trong $(0, \pi)$. Góc $\theta$ được xác định sai khác một bội của $2\pi$ bởi hình chiếu của điểm trên mặt phẳng $(x, y)$, hình chiếu này không phải là gốc tọa độ. Vậy @cor:cov-boundary áp dụng được, và định lý Fubini trên hộp $D$ (@cor:mult-iterated) cho tích phân lặp.
:::

Cùng chứng minh đó vẫn đúng khi $\rho$ chạy giữa hai hàm liên tục của $(\varphi, \theta)$. @fig:cov-spherical-element cho thấy thừa số: một hộp cầu nhỏ có các cạnh $\Delta\rho$, $\rho \, \Delta\varphi$ dọc theo một kinh tuyến và $\rho\sin\varphi \, \Delta\theta$ dọc theo một vĩ tuyến, như Chương 5 đã giải thích.

::: figure fig:cov-spherical-element {fig=n2-spherical-element width=0.6}
Một hộp cầu nhỏ, tập các điểm có $\rho$, $\varphi$ và $\theta$ nằm trong những khoảng nhỏ. Ba cạnh của nó là $\Delta\rho$ dọc theo tia từ gốc tọa độ, $\rho \, \Delta\varphi$ dọc theo kinh tuyến, và $\rho \sin\varphi \, \Delta\theta$ dọc theo vĩ tuyến có bán kính $\rho\sin\varphi$. Thể tích của nó xấp xỉ $\rho^2 \sin\varphi \, \Delta\rho \, \Delta\varphi \, \Delta\theta$.
:::

::: example ex:cov-ball-volume (Thể tích của một quả cầu)
Quả cầu bán kính $R$ có tâm tại gốc tọa độ là ảnh của $[0, R] \times [0, \pi] \times [0, 2\pi]$. Thể tích của nó là
$$ \int_0^{2\pi} \int_0^\pi \int_0^R \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = 2\pi \cdot 2 \cdot \frac{R^3}{3} = \frac43 \pi R^3 . $$
Thừa số ở giữa là $\int_0^\pi \sin\varphi \, d\varphi = 2$.
:::

::: example ex:cov-cone (Một cây kem ốc quế)
Cho $E$ là phần của quả cầu đơn vị nằm bên trong hình nón $\varphi \le \pi/6$ quanh chiều dương của trục $z$. Thể tích của nó là
$$ \int_0^{2\pi} \int_0^{\pi/6} \int_0^1 \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = 2\pi \cdot \Big( 1 - \frac{\sqrt3}{2} \Big) \cdot \frac13 \approx 0.2806 . $$
Trong tọa độ trụ, cùng vật thể đó cần hai mảnh, vì mặt trên của nó là một mặt cầu còn mặt bên là một mặt nón.
:::

::: example ex:cov-ball-inertia (Mômen quán tính của một quả cầu)
Một quả cầu đặc bán kính $R$ với khối lượng riêng không đổi và khối lượng $m$ có khối lượng riêng $\rho_0 = 3m/(4\pi R^3)$. Trong tọa độ cầu, bình phương khoảng cách tới trục $z$ là $x^2 + y^2 = \rho^2 \sin^2\varphi$, nên
$$ I = \rho_0 \int_0^{2\pi} \int_0^\pi \int_0^R \rho^2 \sin^2\varphi \cdot \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = \rho_0 \cdot 2\pi \cdot \frac43 \cdot \frac{R^5}{5} = \frac25 m R^2 , $$
vì $\int_0^\pi \sin^3\varphi \, d\varphi = \frac43$. Một quả cầu đặc lăn xuống dốc nhanh hơn một quả cầu rỗng có cùng khối lượng và bán kính, vì phần động năng của nó đi vào chuyển động quay ít hơn.
:::

## Kỳ dị trong không gian

Hàm $\rho^{-p} = (x^2 + y^2 + z^2)^{-p/2}$ trên vỏ cầu $\varepsilon \le \rho \le 1$ có tích phân
$$ \int_0^{2\pi} \int_0^\pi \int_\varepsilon^1 \rho^{-p} \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta = 4\pi \int_\varepsilon^1 \rho^{2 - p} \, d\rho . $$
Khi $\varepsilon \to 0$, đại lượng này có giới hạn hữu hạn khi và chỉ khi $p < 3$. Thế hấp dẫn của một chất điểm tỉ lệ với $1/\rho$ và lực hấp dẫn của nó tỉ lệ với $1/\rho^2$. Cả hai đều có tích phân hữu hạn gần điểm đó, nên thế và lực của một vật rắn có khối lượng riêng bị chặn là hữu hạn, kể cả tại các điểm bên trong vật.

::: check chk:cov-spherical
1. Dùng tọa độ trụ để tìm thể tích của vật thể $x^2 + y^2 \le z \le 1$.
2. Tính $\iiint_B (x^2 + y^2 + z^2) \, dV$ trên quả cầu đơn vị $B$.
3. Tìm thể tích của vỏ cầu $1 \le \rho \le 2$ với $0 \le \varphi \le \pi/2$.
:::
