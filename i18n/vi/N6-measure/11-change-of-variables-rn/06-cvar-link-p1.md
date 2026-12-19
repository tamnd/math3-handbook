---
title: "Liên kết: mật độ của các biến sau phép biến đổi"
source: content/N6-measure/11-change-of-variables-rn/06-cvar-link-p1.md
source_hash: "1ea10253"
translator: agent
reviewed_by: ""
---

P1 đã tìm mật độ của $T(X, Y)$ cho một phép đổi biến trong mặt phẳng (@thm:jd-change-of-variables), mật độ của một tổng dưới dạng một tích chập (@thm:convolution-density), và phương pháp Box-Muller (@thm:box-muller). Mục này chứng minh cả ba bằng @thm:cvar-change-of-variables, trong mọi số chiều.

## Mật độ của $\varphi(X)$ {#sec:cvar-probability link=P1}

Một [[random-vector|vectơ ngẫu nhiên]] $X$ trong $\mathbb{R}^n$ có [[joint-density|mật độ]] $f$ khi $\mathbb{P}(X \in B) = \int_B f \, dm$ với mọi tập Borel $B$. Các hộp tạo thành một π-hệ sinh ra các tập Borel, nên theo @prop:salg-sigma-finite-uniqueness chỉ cần điều này đúng với các hộp, như trong @def:joint-density.

::: proposition prop:cvar-density (Mật độ của một vectơ sau phép biến đổi)
Cho $U, V \subseteq \mathbb{R}^n$ là tập mở, cho $\varphi : U \to V$ là một vi phôi lớp $C^1$, và cho $X$ có một mật độ $f$ bằng $0$ ngoài $U$. Khi đó $Y = \varphi(X)$ có mật độ
$$ g(y) = f(\varphi^{-1}(y)) \, |\det D\varphi^{-1}(y)| \quad (y \in V) , \qquad g = 0 \text{ ngoài } V . $$
:::

::: proof
Vì $f = 0$ ngoài $U$, $\mathbb{P}(X \notin U) = 0$. Vậy $X \in U$ hầu chắc chắn, và $Y = \varphi(X)$ được xác định hầu chắc chắn. Cho $\psi = \varphi^{-1}$ và cho $B$ là một tập Borel. Khi đó $\mathbb{P}(Y \in B) = \mathbb{P}(X \in \psi(B \cap V)) = \int_U f \, \mathbf{1}_{\psi(B \cap V)} \, dm$. Áp dụng @eq:cvar-cov cho vi phôi $\psi : V \to U$. Vì $\mathbf{1}_{\psi(B \cap V)} \circ \psi = \mathbf{1}_{B \cap V}$, tích phân bằng $\int_{B \cap V} (f \circ \psi) |\det D\psi| \, dm = \int_B g \, dm$.
:::

Cho $X$ và $Y$ [[independent-random-variables|độc lập]] với các mật độ $f_X$ và $f_Y$. Vectơ $(X, Y)$ có mật độ $f_X(x) f_Y(y)$ theo @thm:independence-product-density. Ánh xạ tuyến tính $\varphi(x, y) = (x + y, y)$ có $\det D\varphi = 1$ và ánh xạ ngược $(s, y) \mapsto (s - y, y)$. Vậy $(X + Y, Y)$ có mật độ $f_X(s - y) f_Y(y)$, và theo định lý Tonelli $X + Y$ có mật độ
$$ f_{X+Y}(s) = \int_{\mathbb{R}} f_X(s - y) f_Y(y) \, dy = (f_X * f_Y)(s) , $$
tức là [[convolution|tích chập]] của @def:fub-convolution. Điều này chứng minh @thm:convolution-density cho mọi mật độ.

::: proposition prop:cvar-box-muller (Phương pháp Box-Muller)
Cho $U_1$ và $U_2$ độc lập và có phân phối đều trên $(0, 1)$, và đặt
$$ X = \sqrt{-2 \ln U_1} \, \cos(2\pi U_2) , \qquad Y = \sqrt{-2 \ln U_1} \, \sin(2\pi U_2) . $$
Khi đó $X$ và $Y$ độc lập và có [[standard-normal-distribution|phân phối chuẩn tắc]].
:::

::: proof
Ánh xạ $\varphi(u_1, u_2) = \sqrt{-2 \ln u_1} \, (\cos 2\pi u_2, \sin 2\pi u_2)$ thu được bằng cách áp dụng $(u_1, u_2) \mapsto (\sqrt{-2 \ln u_1}, 2\pi u_2)$ rồi đến ánh xạ cực $P$. Vậy nó là một vi phôi lớp $C^1$ từ $(0, 1)^2$ lên mặt phẳng bỏ đi nửa đường thẳng $\{ (x, 0) : x \ge 0 \}$, với ánh xạ ngược $u_1 = e^{-(x^2 + y^2)/2}$. Với $\rho = \sqrt{-2 \ln u_1}$ ta có $\frac{d\rho}{du_1} = -\frac{1}{\rho u_1}$, nên
$$ \det D\varphi(u_1, u_2) = \rho \cdot \Big( -\frac{1}{\rho u_1} \Big) \cdot 2\pi = -\frac{2\pi}{u_1} . $$
Mật độ của $(U_1, U_2)$ bằng $1$ trên $(0, 1)^2$. Theo @prop:cvar-density, $(X, Y)$ có mật độ $\frac{u_1}{2\pi} = \frac{1}{2\pi} e^{-(x^2 + y^2)/2}$ ngoài một nửa đường thẳng có độ đo không. Đây là tích của hai mật độ chuẩn tắc, nên $X$ và $Y$ độc lập và có phân phối chuẩn tắc theo @thm:independence-product-density.
:::

@fig:cvar-box-muller cho thấy ánh xạ trên $300$ điểm.

::: figure fig:cvar-box-muller {fig=n6-cvar-box-muller width=0.9}
Bên trái: $300$ điểm $(u_1, u_2)$, phân phối đều trong hình vuông đơn vị, với các đường thẳng $u_1 = \frac12$ và $u_2 = \frac18$. Bên phải: ảnh của chúng qua ánh xạ Box-Muller. Đường thẳng $u_1 = \frac12$ đi tới đường tròn bán kính $\sqrt{2 \ln 2} \approx 1.18$, và đường thẳng $u_2 = \frac18$ đi tới nửa đường thẳng $y = x > 0$. Các điểm có $u_1 > \frac12$ rơi vào bên trong đường tròn.
:::

::: check chk:cvar-link-p1
1. Cho $X$ có phân phối đều trên $(0, 1)$. Tìm mật độ của $Y = e^X$.
2. Cho $X$ và $Y$ độc lập và có phân phối đều trên $(0, 1)$. Tìm mật độ của $X + Y$.
3. Trong phương pháp Box-Muller, tìm $\mathbb{P}(X^2 + Y^2 \le 2 \ln 2)$.
:::
