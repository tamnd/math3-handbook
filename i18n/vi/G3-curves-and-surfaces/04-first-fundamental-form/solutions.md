---
title: "Lời giải"
source: content/G3-curves-and-surfaces/04-first-fundamental-form/solutions.md
source_hash: "a05efa63"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ffm-definition
1. $\mathbf{x}_u = (1, 0, h_u)$ và $\mathbf{x}_v = (0, 1, h_v)$, nên $E = 1 + h_u^2$, $F = h_u h_v$ và $G = 1 + h_v^2$.
2. $\mathbf{x}_r = (\cos\theta, \sin\theta, 1)$ và $\mathbf{x}_\theta = (-r\sin\theta, r\cos\theta, 0)$, nên $E = 2$, $F = 0$ và $G = r^2$. Đây là @prop:ffm-revolution với đường cong sinh $(r, r)$ và các tham số theo thứ tự ngược lại.
:::

::: answer chk:ffm-lengths-angles
1. Vĩ tuyến $v = v_0$ có tốc độ $\sqrt{E} = A + R\cos v_0$ theo $u$, nên độ dài của nó là $2\pi(A + R\cos v_0)$. Kinh tuyến có tốc độ $\sqrt{G} = R$, nên độ dài của nó là $2\pi R$.
2. Đường cong $\theta = \varphi$ có vận tốc $\mathbf{x}_\theta + \mathbf{x}_\varphi$. Trên xích đạo $E = G = 1$ và $F = 0$, nên theo @eq:ffm-angle nó cắt xích đạo, có vận tốc $\mathbf{x}_\theta$, dưới góc với $\cos\vartheta = 1/\sqrt2$, tức là $45^\circ$.
:::

::: answer chk:ffm-area
1. $\mathbf{x}_u = (1, 0, v)$ và $\mathbf{x}_v = (0, 1, u)$ cho $EG - F^2 = (1 + v^2)(1 + u^2) - u^2v^2 = 1 + u^2 + v^2$. Diện tích là $\int_0^1\!\int_0^1 \sqrt{1 + u^2 + v^2}\,du\,dv$. Hàm dưới dấu tích phân lớn hơn $1$ trừ tại một điểm, nên diện tích lớn hơn $1$.
2. Theo @ex:ffm-cap, đới này có diện tích $2\pi(\sin 30^\circ + \sin 30^\circ) = 2\pi$, tức là một nửa của $4\pi$.
:::

::: answer chk:ffm-isometries
1. Có. Ánh xạ này là thu hẹp của một ánh xạ tuyến tính có ma trận trực giao, nên vi phân của nó giữ nguyên tích trong, và nó là nghịch đảo của chính nó.
2. Đoạn thẳng từ $(0, 0, 0)$ đến $(2\pi, 0, 0)$ được ánh xạ lên đường tròn $v = 0$ của mặt trụ, một đường cong đóng. Độ dài của nó là $2\pi$.
:::

::: answer chk:ffm-conformal
1. Vi phân của nó là $2I$, nên $\langle d\boldsymbol{\varphi}(\mathbf{w}_1), d\boldsymbol{\varphi}(\mathbf{w}_2) \rangle = 4\langle \mathbf{w}_1, \mathbf{w}_2 \rangle$, và ánh xạ là bảo giác với $\lambda = 2$. Nó nhân diện tích với $4$, nên nó không bảo toàn diện tích.
2. $\lambda = 1/\cos 45^\circ = \sqrt2$. Diện tích được nhân với $\lambda^2 = 2$.
:::

::: answer chk:ffm-maps
1. Ma trận $\operatorname{diag}(2, 1)$ có các giá trị kỳ dị $2$ và $1$. Chỉ đồ là đường elip $x^2/4 + y^2 = 1$, có chiều rộng gấp đôi chiều cao.
2. Theo bảng, $\sigma = 1/\cos 60^\circ = 2$ dọc theo các vĩ tuyến và bằng $1$ dọc theo các kinh tuyến. Diện tích được nhân với $\sigma_1\sigma_2 = 2$.
:::

## Bài tập

::: solution exr:ffm-ellipsoid
Ta có $\mathbf{x}_u = (-a\cos v\sin u, \ b\cos v\cos u, \ 0)$ và $\mathbf{x}_v = (-a\sin v\cos u, \ -b\sin v\sin u, \ c\cos v)$. Vậy
$$ \begin{gathered} E = \cos^2 v\,(a^2\sin^2 u + b^2\cos^2 u) , \qquad F = (a^2 - b^2)\sin u\cos u\sin v\cos v , \\ G = \sin^2 v\,(a^2\cos^2 u + b^2\sin^2 u) + c^2\cos^2 v . \end{gathered} $$
Thừa số $\sin u\cos u\sin v\cos v$ khác $0$ trên một phần mở của bản đồ, nên $F = 0$ khắp nơi đúng khi $a = b$, tức là khi ellipsoid là một mặt tròn xoay quanh trục $z$.
:::

::: solution exr:ffm-loxodrome-length
Với vĩ độ làm tham số, $\theta' = \tan\beta/\cos\varphi$, và theo @eq:ffm-sphere tốc độ là $\sqrt{\cos^2\varphi\,\theta'^2 + 1} = \sqrt{\tan^2\beta + 1} = 1/\cos\beta$. Vậy độ dài là $(\varphi_1 - \varphi_0)/\cos\beta$. Từ cực này đến cực kia, vĩ độ chạy trên một khoảng có độ dài $\pi$, và độ dài là $\pi/\cos 75^\circ \approx 12.14$, khoảng $3.9$ lần độ dài của một kinh tuyến từ cực này đến cực kia. Vì $\psi(\varphi) \to \pm\infty$ tại các cực, $\theta$ không bị chặn, và đường tà hành quay quanh mỗi cực vô hạn lần.
:::

::: solution exr:ffm-band
Theo @eq:ffm-sphere, diện tích là $\int_0^{2\pi}\!\int_{\varphi_0}^{\varphi_1} \cos\varphi\,d\varphi\,d\theta = 2\pi(\sin\varphi_1 - \sin\varphi_0)$. Giữa hai chí tuyến, giá trị này là $4\pi\sin 23.44^\circ$, nên tỉ lệ là $\sin 23.44^\circ \approx 0.398$, khoảng hai phần năm.
:::

::: solution exr:ffm-cone
1. $\mathbf{x}_r = (\sin\alpha\cos\theta, \sin\alpha\sin\theta, \cos\alpha)$ là một vectơ đơn vị, và $\mathbf{x}_\theta = r\sin\alpha\,(-\sin\theta, \cos\theta, 0)$ trực giao với nó. Vậy $E = 1$, $F = 0$ và $G = r^2\sin^2\alpha$.
2. Đặt $s = \sin\alpha$. Khi đó $\bar{\mathbf{x}}_r = (\cos s\theta, \sin s\theta, 0)$ và $\bar{\mathbf{x}}_\theta = rs\,(-\sin s\theta, \cos s\theta, 0)$, nên $\bar E = 1$, $\bar F = 0$ và $\bar G = r^2 s^2$. Trên $U = (0, \infty) \times (\theta_0, \theta_0 + 2\pi)$, cả hai ánh xạ đều là bản đồ, vì $s < 1$ giữ cho $\bar{\mathbf{x}}$ là đơn ánh. Theo @thm:ffm-isometry-criterion, $\bar{\mathbf{x}} \circ \mathbf{x}^{-1}$ là một phép đẳng cự từ $\mathbf{x}(U)$ lên $\bar{\mathbf{x}}(U)$. Mỗi điểm của $C$ nằm trong một tập như vậy.
3. Ảnh là hình quạt mở của mặt phẳng với góc $2\pi\sin\alpha$ tại gốc tọa độ. Một mặt nón bằng giấy cắt dọc theo một đường sinh nằm phẳng thành một hình quạt tròn với góc này, và khoảng cách đến đỉnh được giữ nguyên.
:::

::: solution exr:ffm-meridians
1. Kinh tuyến $\varphi \mapsto \mathbf{x}(\theta_i, \varphi)$ có vận tốc $(-\sin\varphi\cos\theta_i, -\sin\varphi\sin\theta_i, \cos\varphi)$, bằng $(-\cos\theta_i, -\sin\theta_i, 0)$ tại $\varphi = \pi/2$. Đây là các vectơ đơn vị có tích trong $\cos\theta_1\cos\theta_2 + \sin\theta_1\sin\theta_2 = \cos(\theta_2 - \theta_1)$, nên góc là $\theta_2 - \theta_1$.
2. Cực không nằm trong ảnh của bản đồ. Tại $\varphi = \pi/2$, công thức cho $E = 0$ và $\mathbf{x}_\theta = \mathbf{0}$, nên bản đồ không chính quy tại đó và không thể dùng @eq:ffm-angle.
3. Các vectơ $\mathbf{x}_\theta/\cos\varphi$ và $\mathbf{x}_\varphi$ là một cơ sở trực chuẩn của mặt phẳng tiếp xúc. Vận tốc tạo góc $\beta$ với vectơ thứ hai, nên nó tạo góc $\pi/2 - \beta$ với vectơ thứ nhất, vốn là phương của vĩ tuyến.
:::

::: solution exr:ffm-revolution-area
1. Theo @prop:ffm-revolution, $EG - F^2 = f^2$. Vậy diện tích là $\int_c^d\!\int_0^{2\pi} f(s)\,du\,ds = 2\pi\int_c^d f\,ds$. Với $L = d - c$ và $\bar f = \frac{1}{L}\int_c^d f\,ds$, giá trị này là $2\pi\bar f L$.
2. Mặt xuyến có đường cong sinh $f = A + R\cos(s/R)$, $0 \le s \le 2\pi R$, với $L = 2\pi R$ và $\bar f = A$. Diện tích của nó là $4\pi^2 AR$. Mặt cầu có $f = \cos s$ trên $[-\pi/2, \pi/2]$, và $2\pi\int\cos s\,ds = 4\pi$.
:::

::: solution exr:ffm-mercator-formulas
1. $e^{Y} = \tan(\pi/4 + \varphi/2)$ cho $\varphi = 2\arctan e^{Y} - \pi/2$. Các độ cao là $\psi(30^\circ) = 0.5493$, $\psi(60^\circ) = 1.3170$ và $\psi(80^\circ) = 2.4362$. Vĩ tuyến ở $80^\circ$ cao hơn bốn lần vĩ tuyến ở $30^\circ$.
2. Diện tích được nhân với $\lambda^2 = 1/\cos^2 72^\circ \approx 10.5$.
3. Ảnh là đường thẳng từ $(0, 0)$ đến $(\pi/2, \psi(60^\circ)) = (1.5708, 1.3170)$. Góc của nó với phương thẳng đứng có $\tan\beta = 1.5708/1.3170 = 1.1927$, nên $\beta \approx 50.0^\circ$. Theo @exr:ffm-loxodrome-length, đường đi có độ dài $(\pi/3)/\cos\beta \approx 1.6299$ trên mặt cầu đơn vị, tức là khoảng $10\,384$ km trên Trái Đất.
:::

::: solution exr:ffm-isometry-revolution
1. $\bar f'^2 + \bar g'^2 = c^2 f'^2 + 1 - c^2 f'^2 = 1$.
2. Theo @prop:ffm-revolution, $\mathbf{x}$ có $E = f^2$, $F = 0$, $G = 1$, và $\bar{\mathbf{x}}$ có $\bar E = c^2 f^2$, $\bar F = 0$, $\bar G = 1$. Ánh xạ $\mathbf{y}(u, s) = \bar{\mathbf{x}}(u/c, s)$ có $\mathbf{y}_u = \bar{\mathbf{x}}_u/c$ và $\mathbf{y}_s = \bar{\mathbf{x}}_s$, nên các hệ số của nó là $f^2$, $0$, $1$. Trên một dải theo $u$ có độ rộng nhỏ hơn $2\pi\min(1, c)$, cả $\mathbf{x}$ và $\mathbf{y}$ đều là bản đồ, và @thm:ffm-isometry-criterion áp dụng được.
3. Ở đây $f = \cos s$ và $\lvert f' \rvert = \lvert \sin s \rvert$. Với $c = \frac12$, điều kiện đúng với mọi $s \in (-\pi/2, \pi/2)$, nên toàn bộ mặt cầu bỏ đi hai cực đẳng cự địa phương với mặt có $\bar f = \frac12\cos s$. Đường cong sinh gặp trục ở hai đầu dưới một góc, vì $\bar f' \to \mp\frac12$, nên mặt này có hình con suốt với một điểm nón ở mỗi đầu. Các vĩ tuyến của nó chỉ dài bằng một nửa, và mặt cầu quấn quanh nó hai lần. Với $c = 2$, điều kiện là $\lvert \sin s \rvert < \frac12$, tức đới giữa các vĩ độ $\pm 30^\circ$. Mặt mới có $\bar f = 2\cos s$, một hình thùng có đường cong sinh trở thành nằm ngang ở các mép, và đới đó phủ một nửa của nó.
:::

::: solution exr:ffm-angle-linear
Các vectơ $\mathbf{e}_1 + \mathbf{e}_2$ và $\mathbf{e}_1 - \mathbf{e}_2$ trực giao, nên $0 = \langle L\mathbf{e}_1 + L\mathbf{e}_2, L\mathbf{e}_1 - L\mathbf{e}_2 \rangle = \lVert L\mathbf{e}_1 \rVert^2 - \lVert L\mathbf{e}_2 \rVert^2$. Đặt $\lambda = \lVert L\mathbf{e}_1 \rVert = \lVert L\mathbf{e}_2 \rVert > 0$. Vì $L\mathbf{e}_1 \perp L\mathbf{e}_2$, với $\mathbf{w}_i = a_i\mathbf{e}_1 + b_i\mathbf{e}_2$ ta được $\langle L\mathbf{w}_1, L\mathbf{w}_2 \rangle = \lambda^2(a_1a_2 + b_1b_2) = \lambda^2\langle \mathbf{w}_1, \mathbf{w}_2 \rangle$.

Cho $\boldsymbol{\varphi}$ giữ nguyên góc giữa các đường cong. Mỗi vectơ tiếp xúc tại $\mathbf{p}$ là vận tốc của một đường cong, nên $d\boldsymbol{\varphi}_{\mathbf{p}}$ biến các vectơ trực giao thành các vectơ trực giao. Theo phần đầu, @eq:ffm-conformal đúng với một $\lambda(\mathbf{p})$ nào đó. Trong một bản đồ, $\lambda^2 = \lVert d\boldsymbol{\varphi}(\mathbf{x}_u) \rVert^2 / E$ là trơn, nên $\boldsymbol{\varphi}$ là bảo giác.
:::

::: solution exr:ffm-stereo-circles
1. Thay $x = 2u/(1 + r^2)$, $y = 2v/(1 + r^2)$, $z = (r^2 - 1)/(r^2 + 1)$ vào phương trình của mặt phẳng và nhân với $1 + r^2$. Ta được $2au + 2bv + c(r^2 - 1) = d(r^2 + 1)$, chính là phương trình cần tìm. Vì $\pi_{\mathbf{n}}$ là một song ánh lên mặt phẳng, ảnh đúng bằng tập này.
2. Đường tròn đi qua $\mathbf{n} = (0, 0, 1)$ đúng khi $c = d$. Khi đó phương trình là $au + bv = c$, một đường thẳng, vì $a^2 + b^2 > d^2 - c^2 = 0$. Nếu $c \ne d$, chia cho $c - d$ và đưa về tổng bình phương. Tâm là $-(a, b)/(c - d)$ và bình phương bán kính là
$$ \frac{a^2 + b^2}{(c - d)^2} + \frac{c + d}{c - d} = \frac{a^2 + b^2 + c^2 - d^2}{(c - d)^2} > 0 . $$
3. Gốc tọa độ nằm trên ảnh khi $c + d = 0$, tức là khi mặt phẳng chứa cực nam $(0, 0, -1)$. Cực nam được ánh xạ tới gốc tọa độ.
:::

::: solution exr:ffm-sphere-plane
1. Hợp của các vi phôi địa phương là một vi phôi địa phương. Nếu $\boldsymbol{\varphi}$ và $\boldsymbol{\chi}$ có các hệ số phóng $\lambda$ và $\mu$, quy tắc dây chuyền cho $\langle d\boldsymbol{\chi}\,d\boldsymbol{\varphi}\,\mathbf{w}_1, d\boldsymbol{\chi}\,d\boldsymbol{\varphi}\,\mathbf{w}_2 \rangle = (\mu \circ \boldsymbol{\varphi})^2\lambda^2\langle \mathbf{w}_1, \mathbf{w}_2 \rangle$.
2. $\boldsymbol{\epsilon}_X = e^{Y}(-\sin X, \cos X)$ và $\boldsymbol{\epsilon}_Y = e^{Y}(\cos X, \sin X)$, nên $\bar E = \bar G = e^{2Y}$ và $\bar F = 0$. Bản đồ đồng nhất có $E = G = 1$ và $F = 0$, và @thm:ffm-conformal-criterion cho hệ số phóng $e^{Y}$ trên mỗi tập mà trên đó $\boldsymbol{\epsilon}$ là đơn ánh. Vậy $\boldsymbol{\epsilon}$ là một vi phôi địa phương bảo giác.
3. Điểm $\mathbf{x}(\theta, \varphi)$ được ánh xạ tới $(\theta, \psi)$ rồi tới $e^{\psi}(\cos\theta, \sin\theta)$. Ở đây $e^{\psi} = \tan(\pi/4 + \varphi/2) = (1 + \sin\varphi)/\cos\varphi = \cos\varphi/(1 - \sin\varphi)$. Theo @eq:rsf-stereo, $\pi_{\mathbf{n}}(\mathbf{x}(\theta, \varphi)) = (\cos\varphi\cos\theta, \cos\varphi\sin\theta)/(1 - \sin\varphi)$, cùng một điểm. Vậy $\pi_{\mathbf{n}}$ là bảo giác ở ngoài $C$, với hệ số phóng $e^{\psi}/\cos\varphi = 1/(1 - \sin\varphi)$, như trong @prop:ffm-stereographic-conformal. Theo @prop:rsf-stereographic, nó ánh xạ $S^2 \setminus \{\mathbf{n}\}$ lên mặt phẳng, và cực nam được ánh xạ tới gốc tọa độ. Vậy mặt cầu bỏ đi cả hai cực được ánh xạ lên mặt phẳng bỏ đi gốc tọa độ.
:::

::: solution exr:ffm-mercator-1569
1. Bản đồ giữ các kinh tuyến thẳng đứng và cách nhau theo kinh độ, nên một vĩ tuyến có độ dài $2\pi\cos\varphi$ được vẽ với độ dài $2\pi$, và tỉ lệ theo phương ngang là $\sec\varphi$. Theo @eq:ffm-loxodrome, một đường tà hành có $d\theta/d\varphi = \tan\beta\sec\varphi$, nên trên một bản đồ có độ cao $Y(\varphi)$, hệ số góc của nó là $dY/dX = Y'(\varphi)\cos\varphi/\tan\beta$. Hệ số góc này không đổi dọc theo mỗi đường tà hành chỉ khi $Y'\cos\varphi$ không đổi, và tỉ lệ $1$ trên xích đạo cho $Y' = \sec\varphi$. Khi đó tổng của Wright là một tổng Riemann của $\int_0^{n\Delta}\sec\varphi\,d\varphi = \psi(n\Delta)$.
2. Với $\Delta = 1^\circ$, tổng lấy tại các đầu mút phải là $1.32577$, và tổng lấy tại các trung điểm là $1.31691$. Giá trị $\psi(60^\circ) = 1.31696$ nằm giữa hai tổng đó. Sai số thứ nhất khoảng $9 \cdot 10^{-3}$ và sai số thứ hai khoảng $4 \cdot 10^{-5}$.
:::

::: solution exr:ffm-lambert
1. Bản đồ $\bar{\mathbf{x}}(\theta, \varphi) = (\theta, \sin\varphi, 0)$ của mặt phẳng có $\bar E = 1$, $\bar F = 0$ và $\bar G = \cos^2\varphi$. Vậy $\bar E\bar G - \bar F^2 = \cos^2\varphi = EG - F^2$ theo @eq:ffm-sphere, và @eq:ffm-equiareal đúng. Ánh xạ này là phép chiếu của @thm:ffm-archimedes tiếp theo là phép đẳng cự địa phương từ mặt trụ lên mặt phẳng của @sec:ffm-isometries.
2. Với khoảng cách $\varepsilon = \pi/2 - \varphi$ từ cực, mặt cầu có bản đồ $(\sin\varepsilon\cos\theta, \sin\varepsilon\sin\theta, \cos\varepsilon)$ với $E = \sin^2\varepsilon$, $F = 0$, $G = 1$. Bản đồ ảnh $\rho(\varepsilon)(\cos\theta, \sin\theta, 0)$ có $\bar E = \rho^2$, $\bar F = 0$, $\bar G = \rho'^2$. Vậy @eq:ffm-equiareal nói rằng $\rho^2\rho'^2 = \sin^2\varepsilon$, tức là $\rho\rho' = \sin\varepsilon$ với $\rho$ tăng. Với $\rho(0) = 0$, điều này cho $\frac12\rho^2 = 1 - \cos\varepsilon = 2\sin^2(\varepsilon/2)$, nên $\rho = 2\sin(\varepsilon/2)$.
3. Khi $\varepsilon$ chạy trên $[0, \pi)$, $\rho$ chạy trên $[0, 2)$. Đĩa bán kính $2$ có diện tích $4\pi$, bằng diện tích mặt cầu.
:::

::: solution exr:ffm-gauss1825
1. $(d\theta + i\,d\psi)(d\theta - i\,d\psi) = d\theta^2 + d\psi^2$, và $d\psi = d\varphi/\cos\varphi$. Vậy vế phải là $\cos^2\varphi\,d\theta^2 + d\varphi^2$. Trong tọa độ $(\theta, \psi)$, điều này nói rằng $E = G = \cos^2\varphi$ và $F = 0$.
2. Với $w^k$, đạo hàm theo $\psi$ bằng $i$ nhân với đạo hàm theo $\theta$, nên $X_\psi + iY_\psi = i(X_\theta + iY_\theta)$, và điều này cho hai phương trình. Bản đồ $(\theta, \psi) \mapsto (X, Y, 0)$ có $\bar E = X_\theta^2 + Y_\theta^2$, $\bar F = X_\theta X_\psi + Y_\theta Y_\psi = -X_\theta Y_\theta + Y_\theta X_\theta = 0$ và $\bar G = Y_\theta^2 + X_\theta^2 = \bar E$. Định thức Jacobi của nó là $X_\theta Y_\psi - X_\psi Y_\theta = \bar E$. Tại nơi $\bar E \ne 0$, ánh xạ là một vi phôi địa phương, và @thm:ffm-conformal-criterion áp dụng được với $\mu^2 = \bar E/\cos^2\varphi$.
3. $f(w) = w$ cho $X = \theta$, $Y = \psi$, tức phép chiếu Mercator. Và $e^{i(\theta - i\psi)} = e^{\psi + i\theta} = e^{\psi}(\cos\theta + i\sin\theta)$, chính là $\pi_{\mathbf{n}}$ theo @exr:ffm-sphere-plane.
:::

::: solution exr:ffm-mesh-area
1. Chương trình in ra các sai số sau.

| $n$ | trung điểm | $\pi^3/(6n^2)$ | lưới | kết hợp |
|---|---|---|---|---|
| $25$ | $8.272 \cdot 10^{-3}$ | $8.268 \cdot 10^{-3}$ | $-4.130 \cdot 10^{-2}$ | $1.03 \cdot 10^{-5}$ |
| $50$ | $2.067 \cdot 10^{-3}$ | $2.067 \cdot 10^{-3}$ | $-1.033 \cdot 10^{-2}$ | $6.46 \cdot 10^{-7}$ |
| $100$ | $5.168 \cdot 10^{-4}$ | $5.168 \cdot 10^{-4}$ | $-2.584 \cdot 10^{-3}$ | $4.04 \cdot 10^{-8}$ |
| $200$ | $1.292 \cdot 10^{-4}$ | $1.292 \cdot 10^{-4}$ | $-6.460 \cdot 10^{-4}$ | $2.52 \cdot 10^{-9}$ |

Sai số của lưới bằng $-4.99$ đến $-5.00$ lần sai số của công thức trung điểm. Hàm dưới dấu tích phân $\cos\varphi$ không phụ thuộc vào $\theta$, và tổng trung điểm theo $\varphi$ là $h/\sin(h/2) = 2 + h^2/12 + \dots$ với $h = \pi/n$. Vậy sai số của công thức trung điểm là $4\pi h^2/24 + \dots = \pi^3/(6n^2) + \dots$.

2. Tổ hợp này loại bỏ các số hạng bậc $1/n^2$. Sai số của nó giảm $16$ lần ở mỗi lần nhân đôi, nên nó có bậc $1/n^4$.
3. Trên mặt xuyến, hàm dưới dấu tích phân $R(A + R\cos v)$ không phụ thuộc vào $u$, và tổng của $\cos v$ trên các trung điểm cách đều của một chu kỳ đầy đủ bằng $0$. Vậy tổng trung điểm bằng tích phân, và sai số chỉ đến từ các sai phân và từ làm tròn.
:::

::: solution exr:ffm-lean
Định thức của một ma trận $2 \times 2$ là $ad - bc$, và khi viết các tổng ra thì cả hai vế đều là đa thức theo sáu tọa độ, nên `ring` đóng được mục tiêu. Với phần thứ hai, vế trái trừ vế phải bằng $(\sin^2 u + \cos^2 u)(\cosh^2 v - \sinh^2 v - 1) + (\sin^2 u + \cos^2 u - 1)$, và `linear_combination` kiểm tra điều đó.

```lean
open Matrix in
example (a b : Fin 3 → ℝ) (u v : ℝ) :
    !![a ⬝ᵥ a, a ⬝ᵥ b; a ⬝ᵥ b, b ⬝ᵥ b].det
        = (a 1 * b 2 - a 2 * b 1) ^ 2 + (a 2 * b 0 - a 0 * b 2) ^ 2 + (a 0 * b 1 - a 1 * b 0) ^ 2 ∧
      (-(Real.cosh v * Real.sin u)) ^ 2 + (Real.cosh v * Real.cos u) ^ 2
        = (-(Real.sinh v * Real.sin u)) ^ 2 + (Real.sinh v * Real.cos u) ^ 2 + 1 := by
  constructor
  · simp only [Matrix.det_fin_two_of, dotProduct, Fin.sum_univ_three]
    ring
  · linear_combination (Real.sin u ^ 2 + Real.cos u ^ 2) * Real.cosh_sq v + Real.sin_sq_add_cos_sq u
```
:::
