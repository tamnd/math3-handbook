---
title: "Phương trình Laplace trong một nửa mặt phẳng"
source: content/N8-fourier-analysis/12-applications-to-differential-equations/04-fpde-half-plane.md
source_hash: "99738fb2"
translator: agent
reviewed_by: ""
---

Cho $U = \{ (x, y) : x \in \mathbb{R}, \ y > 0 \}$ là nửa mặt phẳng trên. Ta tìm một hàm điều hòa $u$ trên $U$ với $u = f$ trên đường thẳng $y = 0$: một nhiệt độ dừng với nhiệt độ cho trước ở biên. Thừa số $e^{-2\pi y|\xi|}$ trong bảng là biến đổi của một nhân từ N5, theo phần 4 của @ex:ftr-four và một phép đổi tỉ lệ.

::: definition def:fpde-half-plane-kernel (Nhân Poisson cho nửa mặt phẳng)
Ta gọi là **nhân Poisson cho nửa mặt phẳng** họ các hàm
$$ P_y(x) = \frac{1}{\pi} \, \frac{y}{x^2 + y^2} , \qquad y > 0 , \qquad \text{với } \hat P_y(\xi) = e^{-2\pi y |\xi|} . $$ {#eq:fpde-half-plane-kernel}
:::

::: lean def:fpde-half-plane-kernel
:::

N5 viết $Q_y$ cho nhân này. Ta có $P_y > 0$, $\int P_y = \hat P_y(0) = 1$ và $P_y(x) = y^{-1} P_1(x/y)$. Vậy @lem:fpde-means áp dụng được với $\varepsilon = y$. Tích của các thừa số cho $P_y * P_{y'} = P_{y + y'}$. Với $z = x + iy$ ta có $P_y(x) = -\frac1\pi \operatorname{Im} \frac1z$, và hàm này điều hòa trên $U$. Nhân chỉ giảm như $x^{-2}$ (@fig:fpde-half-plane).

::: figure fig:fpde-half-plane {fig=n8-fpde-half-plane width=0.8}
Nhân Poisson cho nửa mặt phẳng tại các độ cao $y = 0.1$, $0.5$ và $1$. Các giá trị tại $x = 0$ là $\frac{1}{\pi y} = 3.183$, $0.637$ và $0.318$, và mỗi diện tích là $1$.
:::

::: theorem thm:fpde-half-plane (Bài toán Dirichlet trong nửa mặt phẳng) {lean="none: Mathlib has no Poisson integral for the half-plane"}
1. Cho $f$ bị chặn và liên tục trên $\mathbb{R}$. Khi đó $u(x, y) = (P_y * f)(x)$ điều hòa trên $U$ với $|u| \le \sup |f|$, và $u(x, y) \to f(x_0)$ khi $(x, y) \to (x_0, 0)$. Nó là hàm điều hòa bị chặn duy nhất trên $U$ với các giá trị biên này.
2. Cho $f \in L^p(\mathbb{R})$ với $1 \le p < \infty$. Khi đó $u(x, y) = (P_y * f)(x)$ điều hòa trên $U$, $\lVert u(\cdot, y) \rVert_p \le \lVert f \rVert_p$, và $u(\cdot, y) \to f$ trong $L^p$ khi $y \to 0$.
3. Với $f \in L^2(\mathbb{R})$ ta có $\mathcal{F} u(\cdot, y) = e^{-2\pi y|\xi|} \mathcal{F} f$.
:::

::: proof
Với $(x, y)$ trong một tập con compact của $U$, các đạo hàm của $P_y(x - s)$ theo $x$ và $y$ nhiều nhất là $\frac{C}{1 + s^2}$, và hàm này của $s$ nằm trong mọi $L^q$. Vậy với $f$ bị chặn và với $f \in L^p$ ta có thể lấy đạo hàm dưới dấu tích phân, và $u$ điều hòa giống như nhân. Các cận và các giới hạn là @lem:fpde-means.

Với tính duy nhất cho $w$ là hiệu của hai nghiệm bị chặn có cùng các giá trị biên. Ta có thể lấy $w$ thực. Với $w = 0$ tại $y = 0$ nó liên tục trên nửa mặt phẳng đóng. Theo @thm:harm-schwarz-reflection nó mở rộng được thành một hàm điều hòa trên $\mathbb{C}$ bởi $w(x, -y) = -w(x, y)$. Mở rộng này bị chặn, nên nó là hằng số theo @cor:harm-liouville, và hằng số ấy là $0$.

Với phần 3, @thm:ftr-convolution cho công thức với $f \in \mathcal{S}(\mathbb{R})$. Cả hai vế liên tục theo $f$ đối với chuẩn của $L^2$, và $\mathcal{S}(\mathbb{R})$ trù mật ở đó.
:::

Không thể bỏ tính bị chặn: $u(x, y) = y$ điều hòa, và nó bằng $0$ trên đường thẳng.

::: remark rem:fpde-corner (Vì sao không phải mọi dữ kiện ôn hòa)
Hàm $e^{-2\pi y|\xi|}$ có một điểm gãy tại $\xi = 0$, nên nó không phải là hàm tăng ôn hòa. Tích của nó với một $\hat f \in \mathcal{S}'(\mathbb{R})$ tổng quát không được định nghĩa. Tích phân cho thấy cùng giới hạn ấy: với $f(x) = x^2$ tích $P_y(x - s) \, s^2$ dần đến $\frac y\pi$ khi $|s| \to \infty$, và tích phân phân kỳ.
:::

## Từ hình tròn đến nửa mặt phẳng

N5 tìm các hàm điều hòa trong hình tròn đơn vị bằng @thm:harm-poisson-formula. Ánh xạ $\phi(z) = \frac{z - i}{z + i}$ đưa $U$ lên hình tròn, $i$ đến $0$, và đường thẳng lên đường tròn bỏ đi điểm $1$. Một điểm $s$ của đường thẳng đi đến $e^{i\theta} = \phi(s)$, với $\frac{d\theta}{ds} = \frac{\phi'(s)}{i \, \phi(s)} = \frac{2}{(s + i)(s - i)} = \frac{2}{1 + s^2}$. Với $z \in U$ ta có $1 - |\phi(z)|^2 = \frac{4y}{|z + i|^2}$ và $|\phi(s) - \phi(z)|^2 = \frac{4 |s - z|^2}{(1 + s^2) |z + i|^2}$. Vậy nhân của hình tròn trở thành nhân của ta:
$$ \frac{1}{2\pi} \, \frac{1 - |\phi(z)|^2}{|\phi(s) - \phi(z)|^2} \, d\theta = \frac1\pi \, \frac{y}{|s - z|^2} \, ds = P_y(x - s) \, ds . $$
Một hàm điều hòa vẫn điều hòa sau một phép đổi biến chỉnh hình.

## Hàm liên hợp

Trên $U$ một hàm điều hòa thực $u$ là phần thực của một hàm chỉnh hình $u + iv$. Các giá trị biên của $v$ là gì? Cho
$$ \tilde P_y(x) = \frac1\pi \, \frac{x}{x^2 + y^2} , \qquad \text{sao cho} \qquad P_y(x) + i \tilde P_y(x) = \frac{i}{\pi z} , \quad z = x + iy . $$

::: proposition prop:fpde-conjugate (Biến đổi Hilbert như một giá trị biên) {lean="none: Mathlib has no Hilbert transform and no conjugate Poisson kernel"}
Cho $f \in L^2(\mathbb{R})$ thực, $u(\cdot, y) = P_y * f$ và $v(\cdot, y) = \tilde P_y * f$. Khi đó $u + iv$ chỉnh hình trên $U$, $v(\cdot, y) = P_y * (Hf)$, và $v(\cdot, y) \to Hf$ trong $L^2$ khi $y \to 0$.
:::

::: proof
Ta có $(u + iv)(z) = \frac i\pi \int \frac{f(s)}{z - s} \, ds$. Hàm này chỉnh hình trên $U$, vì ta có thể lấy đạo hàm dưới dấu tích phân. Hàm $\tilde P_y$ nằm trong $L^2(\mathbb{R})$. Biến đổi của nó là $-i \operatorname{sgn}(\xi) \, e^{-2\pi y|\xi|}$, vì biến đổi ngược của hàm ấy là
$$ 2 \operatorname{Re} \Big( -i \int_0^\infty e^{-2\pi(y - ix)\xi} \, d\xi \Big) = \operatorname{Re} \frac{-i}{\pi (y - ix)} = \frac1\pi \, \frac{x}{x^2 + y^2} . $$
Theo @prop:plch-product, $\tilde P_y * f$ là biến đổi ngược của $-i \operatorname{sgn}(\xi) e^{-2\pi y|\xi|} \mathcal{F} f = e^{-2\pi y|\xi|} \mathcal{F}(Hf)$. Theo @thm:fpde-half-plane đây là $P_y * (Hf)$, và nó dần đến $Hf$ trong $L^2$.
:::

::: example ex:fpde-conjugate (Một cặp hàm liên hợp)
Cho $f(x) = \frac{1}{1 + x^2} = \pi P_1(x)$. Khi đó $P_y * f = \pi P_{1 + y}$, nên
$$ u(x, y) = \frac{1 + y}{x^2 + (1 + y)^2} , \qquad v(x, y) = \frac{x}{x^2 + (1 + y)^2} , \qquad u + iv = \frac{i}{z + i} . $$
Tại $y = 0$ ta đọc ra $Hf(x) = \frac{x}{1 + x^2}$, không cần một giá trị chính.
:::

::: check chk:fpde-half-plane
1. Tìm hàm điều hòa bị chặn trên $U$ với các giá trị biên $\cos x$.
2. Những hàm điều hòa nào trên $U$ có các giá trị biên $0$ và thỏa mãn $0 \le u \le y$?
3. Cho $f \in L^2(\mathbb{R})$ thực. So sánh $\lVert u(\cdot, y) \rVert_2$ và $\lVert v(\cdot, y) \rVert_2$.
:::
