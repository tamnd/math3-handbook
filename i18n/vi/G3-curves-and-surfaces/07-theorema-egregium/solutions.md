---
title: Lời giải
source: content/G3-curves-and-surfaces/07-theorema-egregium/solutions.md
source_hash: "e4a96c3c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:egr-christoffel
1. Cả hai bản đồ có $E = G = 1$ và $F = 0$, với các hệ số hằng. Vậy vế phải của @eq:egr-christoffel-systems bằng không, và cả sáu ký hiệu bằng $0$ cho cả hai bản đồ. Với mặt trụ, $\mathbf{x}_{uu} = (-\cos u, -\sin u, 0)$ là pháp tuyến và $\mathbf{x}_{uv} = \mathbf{x}_{vv} = \mathbf{0}$, phù hợp với điều đó.
2. Theo @eq:egr-christoffel-orthogonal với $E = G = \lambda$: $\Gamma^1_{11} = \lambda_u/(2\lambda)$, $\Gamma^2_{11} = -\lambda_v/(2\lambda)$, $\Gamma^1_{12} = \lambda_v/(2\lambda)$, $\Gamma^2_{12} = \lambda_u/(2\lambda)$, $\Gamma^1_{22} = -\lambda_u/(2\lambda)$ và $\Gamma^2_{22} = \lambda_v/(2\lambda)$.
:::

::: answer chk:egr-compatibility
1. Các ký hiệu khác không duy nhất là $\Gamma^2_{12} = 1/r$ và $\Gamma^1_{22} = -r$. Vế trái của @eq:egr-gauss là $(1/r)_r + (1/r)^2 = -1/r^2 + 1/r^2 = 0$, và vế phải là $-E \cdot 0 = 0$.
2. Mọi ký hiệu Christoffel bằng không, nên @eq:egr-codazzi nói rằng $e_v = f_u$ và $f_v = g_u$.
:::

::: answer chk:egr-theorem
1. Ở đây $\sqrt{EG} = r$, $E_v = 0$ và $G_u/\sqrt{EG} = 2r/r = 2$. Đạo hàm của $2$ là $0$, nên $K = 0$, như với mặt phẳng trong tọa độ cực.
2. Với $\lambda = e^{2\mu}$, $\log\lambda = 2\mu$, và @eq:egr-isothermal cho $K = -e^{-2\mu}\Delta\mu$. Vậy $K = 0$ khi và chỉ khi $\Delta\mu = 0$, tức là khi $\mu$ là một hàm điều hòa.
:::

::: answer chk:egr-consequences
1. Không. Theo @eq:gcv-torus, trên mặt xuyến $K = 0$ chỉ trên hai đường tròn $v = \pm\pi/2$. Vậy mỗi tập mở của mặt xuyến có những điểm với $K \ne 0$, nhưng mặt trụ có $K = 0$ tại mọi điểm. Một phép đẳng cự địa phương sẽ giữ nguyên $K$.
2. $k_1k_2 = 0$, nên một trong hai bằng $0$, và cái còn lại là $k_1 + k_2 = 2H$.
:::

::: answer chk:egr-bonnet
1. Cho $\rho$ là phép phản xạ qua một mặt phẳng đi qua gốc tọa độ. Với một ma trận trực giao $Q$, $Q\mathbf{a} \times Q\mathbf{b} = (\det Q)\,Q(\mathbf{a} \times \mathbf{b})$. Vậy bản đồ $\rho \circ \mathbf{x}$ có cùng $E$, $F$, $G$ với $\mathbf{x}$, pháp tuyến bản đồ $-\rho\mathbf{N}$, và các hệ số $-e$, $-f$, $-g$. Theo @thm:egr-bonnet-unique bản đồ thứ hai là $T \circ \rho \circ \mathbf{x}$ với một phép dời hình $T$: nó là ảnh gương của bản đồ thứ nhất, được dời đi trong không gian.
2. Tập $A$ của chứng minh vẫn mở và đóng, nhưng nó có thể là một trong hai đĩa. Trên mỗi đĩa có một phép dời hình, và hai phép dời hình có thể khác nhau. Chẳng hạn, cho $\mathbf{x}(u, v) = (u, v, 0)$ trên cả hai đĩa, và cho $\bar{\mathbf{x}} = \mathbf{x}$ trên đĩa thứ nhất và $\bar{\mathbf{x}} = \mathbf{x} + (0, 0, 1)$ trên đĩa thứ hai.
:::

::: answer chk:egr-intrinsic
1. Cả hai đều nội tại. Biên là một đường cong, và độ dài của đường cong là nội tại. Tích phân là $\iint K\sqrt{EG - F^2}\,du\,dv$, và $K$ cùng $E$, $F$, $G$ được giữ nguyên bởi một phép đẳng cự địa phương.
2. Với $E = 1$ và $F = 0$, @eq:egr-orthogonal trở thành $K = -(\sqrt G)_{uu}/\sqrt G$, vì $G_u/\sqrt G = 2(\sqrt G)_u$. Với $\sqrt G = \cosh u$ điều này cho $K = -1$, và với $\sqrt G = \sin u$ nó cho $K = 1$.
:::

## Bài tập

::: solution exr:egr-sphere-symbols
1. $\mathbf{x}_u = r\cos v\,(-\sin u, \cos u, 0)$ và $\mathbf{x}_v = r(-\sin v\cos u, -\sin v\sin u, \cos v)$, nên $E = r^2\cos^2 v$, $F = 0$, $G = r^2$. Trong các đạo hàm chỉ có $E_v = -2r^2\sin v\cos v$ khác không. Theo @eq:egr-christoffel-orthogonal, $\Gamma^2_{11} = -E_v/(2G) = \sin v\cos v$ và $\Gamma^1_{12} = E_v/(2E) = -\tan v$, và bốn ký hiệu còn lại bằng $0$.
2. Vế trái của @eq:egr-gauss là $-(\sin v\cos v)_v + (-\tan v)\sin v\cos v = -\cos^2 v + \sin^2 v - \sin^2 v = -\cos^2 v$. Vậy $-\cos^2 v = -r^2\cos^2 v\,K$, và $K = 1/r^2$.
3. $\sqrt{EG} = r^2\cos v$, $E_v/\sqrt{EG} = -2\sin v$ và $G_u = 0$. Vậy $K = -\frac{1}{2r^2\cos v}(-2\cos v) = 1/r^2$.
:::

::: solution exr:egr-half-plane-symbols
1. Ở đây $\lambda = v^{-2}$, $\lambda_u = 0$ và $\lambda_v/\lambda = -2/v$. Theo @chk:egr-christoffel, $\Gamma^2_{11} = 1/v$, $\Gamma^1_{12} = -1/v$, $\Gamma^2_{22} = -1/v$, và $\Gamma^1_{11} = \Gamma^2_{12} = \Gamma^1_{22} = 0$.
2. Vế trái của @eq:egr-gauss là $-(1/v)_v + (-1/v)(1/v) - (1/v)(-1/v) = 1/v^2$. Vậy $1/v^2 = -K/v^2$, và $K = -1$.
3. Với $E = 1$, $F = 0$ và $\sqrt G = e^u$, @chk:egr-intrinsic cho $K = -e^u/e^u = -1$. Nếu $w = e^{-u}$, thì $dw = -w\,du$, nên $du^2 = dw^2/w^2$, và $e^{2u} = 1/w^2$. Mêtric trở thành $(dw^2 + dv^2)/w^2$, và $w$ chạy khắp $(0, \infty)$ khi $u$ chạy khắp $\mathbb{R}$.
:::

::: solution exr:egr-parabolic
1. $\mathbf{x}_u = (2u, 2v, 0)$ và $\mathbf{x}_v = (-2v, 2u, 0)$, nên $E = G = 4(u^2 + v^2)$ và $F = -4uv + 4uv = 0$.
2. Đặt $\rho = u^2 + v^2$. Khi đó $\lambda = 4\rho$, $\lambda_u/(2\lambda) = u/\rho$ và $\lambda_v/(2\lambda) = v/\rho$. Theo @chk:egr-christoffel, $\Gamma^1_{11} = \Gamma^2_{12} = u/\rho$, $\Gamma^1_{22} = -u/\rho$, $\Gamma^1_{12} = \Gamma^2_{22} = v/\rho$ và $\Gamma^2_{11} = -v/\rho$. Không ký hiệu nào bằng không trên toàn bộ $U$, dù mặt là một mặt phẳng.
3. $\log\lambda = \log 4 + \log\rho$, và $(\log\rho)_{uu} = 2(v^2 - u^2)/\rho^2$, $(\log\rho)_{vv} = 2(u^2 - v^2)/\rho^2$. Vậy $\Delta(\log\lambda) = 0$ và $K = 0$, như phải thế với một mảnh mặt phẳng.
:::

::: solution exr:egr-torus-brioschi
1. Đặt $\varphi = A + R\cos v$. Khi đó $\sqrt{EG} = R\varphi$, $E_v = 2\varphi\varphi' = -2R\varphi\sin v$ và $G_u = 0$. Vậy $E_v/\sqrt{EG} = -2\sin v$, và @eq:egr-orthogonal cho $K = -\frac{1}{2R\varphi}(-2\cos v) = \cos v/(R\varphi)$. Đây là @eq:gcv-torus.
2. Với $F = 0$, $E_u = 0$ và $G$ hằng, định thức thứ nhất có các hàng $(-\frac12E_{vv}, 0, -\frac12E_v)$, $(0, E, 0)$, $(0, 0, G)$, và giá trị của nó là $-\frac12E_{vv}EG$. Định thức thứ hai có các hàng $(0, \frac12E_v, 0)$, $(\frac12E_v, E, 0)$, $(0, 0, G)$, và giá trị của nó là $-\frac14E_v^2G$. Vậy $K = -E_{vv}/(2EG) + E_v^2/(4E^2G)$. Với $E_v = 2\varphi\varphi'$ và $E_{vv} = 2\varphi'^2 + 2\varphi\varphi''$ điều này là $-(\varphi'^2 + \varphi\varphi'')/(\varphi^2G) + \varphi'^2/(\varphi^2G) = -\varphi''/(\varphi G)$. Vì $\varphi'' = -R\cos v$ và $G = R^2$, ta lại được phần 1.
3. $K = 0$ đúng tại những nơi $\cos v = 0$, trên đường tròn đỉnh $v = \pi/2$ và đường tròn đáy $v = -\pi/2$. Trên đường tròn $v = 0$, $K = 1/(R(A + R)) > 0$, và theo tính liên tục $K > 0$ gần nó. Một phép đẳng cự địa phương lên một tập mở của mặt phẳng sẽ cho $K = 0$ ở đó theo @eq:egr-keeps-k.
:::

::: solution exr:egr-codazzi-revolution
1. $\mathbf{x}_u = \varphi(-\sin u, \cos u, 0)$ và $\mathbf{x}_v = (\varphi'\cos u, \varphi'\sin u, \psi')$ cho $\mathbf{x}_u \times \mathbf{x}_v = \varphi(\psi'\cos u, \psi'\sin u, -\varphi')$, có độ dài $\varphi$. Vậy $\mathbf{N} = (\psi'\cos u, \psi'\sin u, -\varphi')$. Với $\mathbf{x}_{uu} = -\varphi(\cos u, \sin u, 0)$, $\mathbf{x}_{uv} = \varphi'(-\sin u, \cos u, 0)$ và $\mathbf{x}_{vv} = (\varphi''\cos u, \varphi''\sin u, \psi'')$ ta được $e = -\varphi\psi'$, $f = 0$ và $g = \varphi''\psi' - \varphi'\psi''$.
2. Với $\Gamma^1_{12} = \varphi'/\varphi$ và $\Gamma^2_{11} = -\varphi\varphi'$, dòng thứ nhất trở thành
$$ -\varphi'\psi' - \varphi\psi'' = -\varphi'\psi' + \varphi\varphi'(\varphi''\psi' - \varphi'\psi'') . $$
Chia cho $\varphi$ và dùng $1 - \varphi'^2 = \psi'^2$: nó trở thành $-\psi'^2\psi'' = \varphi'\varphi''\psi'$, tức là $\psi'(\varphi'\varphi'' + \psi'\psi'') = 0$. Nó đúng vì $\varphi'\varphi'' + \psi'\psi''$ bằng một nửa đạo hàm của $\varphi'^2 + \psi'^2 = 1$.
3. $f = 0$, $g$ không phụ thuộc vào $u$, và $\Gamma^1_{22} = \Gamma^2_{12} = 0$. Vậy cả hai vế của dòng thứ hai đều bằng $0$.
:::

::: solution exr:egr-flat-metrics
1. $E$, $F$, $G$ là hằng, nên mọi ký hiệu Christoffel bằng $0$, và @eq:egr-gauss cho $-EK = 0$. Bản đồ có $\mathbf{x}_u = (1, 0, 0)$ và $\mathbf{x}_v = (\cos\alpha, \sin\alpha, 0)$, nên $E = 1$, $F = \cos\alpha$, $G = 1$.
2. Theo @chk:egr-theorem, $K = 0$. Đặt $w = v/\sin a$. Khi đó $\mathbf{x}_u = (\sin a\cos w, \sin a\sin w, \cos a)$ và $\mathbf{x}_v = u(-\sin w, \cos w, 0)$. Vậy $E = \sin^2 a + \cos^2 a = 1$, $F = 0$ và $G = u^2$. Các điểm thỏa mãn $z = \cot a\,\sqrt{x^2 + y^2}$, một mặt nón có nửa góc ở đỉnh $a$.
3. $\log\lambda = 2u$ là hàm điều hòa, nên $K = 0$ theo @eq:egr-isothermal. Bản đồ có $\mathbf{x}_u = e^u(\cos v, \sin v, 0)$ và $\mathbf{x}_v = e^u(-\sin v, \cos v, 0)$, nên $E = G = e^{2u}$ và $F = 0$. Nó là mặt phẳng trong tọa độ cực với $r = e^u$.
:::

::: solution exr:egr-log-helicoid
1. $h_x = x/r^2$, $h_y = y/r^2$, $h_{xx} = (y^2 - x^2)/r^4$, $h_{yy} = (x^2 - y^2)/r^4$ và $h_{xy} = -2xy/r^4$. Vậy $h_{xx}h_{yy} - h_{xy}^2 = -(x^2 + y^2)^2/r^8 = -1/r^4$, và $w^2 = 1 + 1/r^2$. Theo @prop:gcv-graph, $K = -1/(r^4(1 + 1/r^2)^2) = -1/(1 + r^2)^2$.
2. $\mathbf{y}_u \times \mathbf{y}_v = (\sin v, -\cos v, u)$ có độ dài $\sqrt{1 + u^2}$. Với $\mathbf{y}_{uu} = \mathbf{0}$, $\mathbf{y}_{uv} = (-\sin v, \cos v, 0)$ và $\mathbf{y}_{vv} = -u(\cos v, \sin v, 0)$ ta được $e = 0$, $f = -1/\sqrt{1 + u^2}$ và $g = 0$. Với $EG - F^2 = 1 + u^2$, @eq:gcv-formulas cho $K = -f^2/(1 + u^2) = -1/(1 + u^2)^2$.
3. Trên $S_1$ độ dài là $\int_1^2 \sqrt{1 + 1/u^2}\,du = \big[\sqrt{1 + u^2} - \operatorname{arsinh}(1/u)\big]_1^2 = (\sqrt5 - \operatorname{arsinh}\tfrac12) - (\sqrt2 - \operatorname{arsinh}1) \approx 1.2220$. Trên mặt đinh ốc $E = 1$, nên độ dài là $1$. Một phép đẳng cự địa phương giữ nguyên độ dài của các đường cong, nên nó không thể biến đường cong thứ nhất thành một đường cong có độ dài $1$.
:::

::: solution exr:egr-isothermal-gauss
1. Đây là @eq:egr-christoffel-orthogonal với $E = G = \lambda$, như trong @chk:egr-christoffel.
2. Vế trái của @eq:egr-gauss là
$$ a_u - (-b)_v + b(-b) + a^2 - a \cdot a - (-b)\,b = a_u + b_v . $$
Vì $a = \frac12(\log\lambda)_u$ và $b = \frac12(\log\lambda)_v$, $a_u + b_v = \frac12\Delta(\log\lambda)$. Phương trình Gauss nói rằng $\frac12\Delta(\log\lambda) = -\lambda K$, chính là @eq:egr-isothermal.
3. Vế trái của @eq:egr-gauss-f là $b_u - a_v + ab - (-b)(-a) = b_u - a_v$. Cả $b_u$ và $a_v$ đều bằng $\frac12(\log\lambda)_{uv}$, nên vế trái bằng $0$, và $FK$ cũng vậy.
4. Ở đây $\log\lambda = \log 4 - 2\log(1 - r^2)$ với $r^2 = u^2 + v^2$. Như trong @ex:egr-sphere-stereo, $\Delta\log(1 - r^2) = \frac1r\big( -2r^2/(1 - r^2) \big)' = -4/(1 - r^2)^2$. Vậy $\Delta(\log\lambda) = 8/(1 - r^2)^2$, và $K = -\frac{8}{(1 - r^2)^2} \cdot \frac{(1 - r^2)^2}{8} = -1$. Việc đổi $1 + r^2$ thành $1 - r^2$ đổi $K = 1$ thành $K = -1$. Đây là đĩa Poincaré, mà Chương 12 gọi là một hình ảnh thứ hai của nửa mặt phẳng của @ex:egr-half-plane.
:::

::: solution exr:egr-gradient-k
1. Viết $\nabla K = \alpha\mathbf{x}_u + \beta\mathbf{x}_v$. Vì $dK(\mathbf{x}_u) = K_u$ và $dK(\mathbf{x}_v) = K_v$, ta có $E\alpha + F\beta = K_u$ và $F\alpha + G\beta = K_v$. Vậy $\alpha = (GK_u - FK_v)/D$ và $\beta = (EK_v - FK_u)/D$ với $D = EG - F^2$, và
$$ \lVert \nabla K \rVert^2 = \langle \nabla K, \alpha\mathbf{x}_u + \beta\mathbf{x}_v \rangle = \alpha K_u + \beta K_v = \frac{GK_u^2 - 2FK_uK_v + EK_v^2}{D} . $$
Nếu $\boldsymbol{\varphi}$ là một phép đẳng cự địa phương và $\mathbf{x}$ là một bản đồ, thì $\boldsymbol{\varphi} \circ \mathbf{x}$ có cùng $E$, $F$, $G$, và theo @eq:egr-keeps-k có cùng hàm $K(u, v)$. Vậy công thức cho cùng một giá trị tại các điểm tương ứng.
2. Trên cả hai mặt $K = -(1 + u^2)^{-2}$, $K_u = 4u/(1 + u^2)^3$, $K_v = 0$ và $F = 0$, nên $\lVert \nabla K \rVert^2 = K_u^2/E$. Trên $S_1$, $E = (1 + u^2)/u^2$ và $\lVert \nabla K \rVert^2 = 16u^4/(1 + u^2)^7$. Trên $S_2$, $E = 1$ và $\lVert \nabla K \rVert^2 = 16u^2/(1 + u^2)^6$.
3. Như trong chứng minh của @prop:egr-same-k-not-isometric, một phép đẳng cự địa phương biến $\mathbf{x}(u, v)$ thành một điểm $\mathbf{y}(u, b)$ với cùng $u$, vì nó giữ nguyên $K$. Theo phần 1 nó cũng giữ nguyên $\lVert \nabla K \rVert^2$, nên $16u^4/(1 + u^2)^7 = 16u^2/(1 + u^2)^6$, tức là $u^2 = 1 + u^2$. Điều này sai tại mọi điểm.
:::

::: solution exr:egr-constant-principal
1. Theo @ex:egr-codazzi-lines, $0 = (k_1)_v = \frac{E_v}{2E}(k_2 - k_1)$, và $k_2 \ne k_1$. Vậy $E_v = 0$.
2. Theo @thm:gmap-weingarten với $F = f = 0$, $a_{11} = -e/E = -c$ và $a_{21} = 0$, nên $\mathbf{N}_u = -c\,\mathbf{x}_u$. Khi đó $(\mathbf{x} + \mathbf{N}/c)_u = \mathbf{x}_u - \mathbf{x}_u = \mathbf{0}$.
3. Vì $E$ chỉ phụ thuộc vào $u$, $s = \int\sqrt{E}\,du$ là một tọa độ mới, và bản đồ theo $s$, $v$ có $E = 1$, $F = 0$, $f = 0$, và vẫn có $e/E = c$. Bây giờ $E_u = E_v = 0$, nên $\Gamma^1_{11} = \Gamma^2_{11} = 0$ theo @eq:egr-christoffel-orthogonal, và @eq:egr-frame cho $\mathbf{x}_{uu} = e\mathbf{N} = c\mathbf{N}$. Theo phần 2, $\mathbf{N} = c(\mathbf{m} - \mathbf{x})$, nên $\mathbf{x}_{uu} = -c^2(\mathbf{x} - \mathbf{m})$. Đặt $\mathbf{y} = \mathbf{x} - \mathbf{m}$ dọc theo đường cong. Khi đó $\mathbf{y}'' = -c^2\mathbf{y}$, nên $\mathbf{y}(u) = \mathbf{y}_0\cos cu + (\mathbf{y}_0'/c)\sin cu$. Ở đây $\mathbf{y}_0 = -\mathbf{N}/c$ có độ dài $1/\lvert c \rvert$ và $\mathbf{y}_0' = \mathbf{x}_u$ là một vectơ đơn vị trực giao với nó. Vậy $\mathbf{y}$ chạy trên một đường tròn bán kính $1/\lvert c \rvert$ tâm $\mathbf{0}$, và $\mathbf{x}$ chạy trên đường tròn tâm $\mathbf{m}$.
4. Theo @eq:gmap-torus, $g/G = -1/R$ là hằng và $e/E = -\cos v/(A + R\cos v)$ không bao giờ bằng nó, vì $A > 0$. Khi đổi vai trò của $u$ và $v$, phần 3 cho các đường tròn $u = u_0$ bán kính $R$, tức các kinh tuyến. Tâm $\mathbf{x} - R\mathbf{N}$ của chúng nằm trên đường tròn bán kính $A$ trong mặt phẳng $xy$.
:::

::: solution exr:egr-normal-mixed
1. Lấy đạo hàm $\langle \mathbf{N}_u, \mathbf{x}_u \rangle = -e$ theo $v$ và $\langle \mathbf{N}_v, \mathbf{x}_u \rangle = -f$ theo $u$:
$$ \langle \mathbf{N}_{uv}, \mathbf{x}_u \rangle = -e_v - \langle \mathbf{N}_u, \mathbf{x}_{uv} \rangle , \qquad \langle \mathbf{N}_{vu}, \mathbf{x}_u \rangle = -f_u - \langle \mathbf{N}_v, \mathbf{x}_{uu} \rangle . $$
Theo @eq:egr-frame và $\langle \mathbf{N}_u, \mathbf{N} \rangle = 0$, $\langle \mathbf{N}_u, \mathbf{x}_{uv} \rangle = -e\Gamma^1_{12} - f\Gamma^2_{12}$ và $\langle \mathbf{N}_v, \mathbf{x}_{uu} \rangle = -f\Gamma^1_{11} - g\Gamma^2_{11}$. Hiệu của chúng là biểu thức cần tìm.
2. Theo cùng cách, từ $\langle \mathbf{N}_u, \mathbf{x}_v \rangle = -f$ và $\langle \mathbf{N}_v, \mathbf{x}_v \rangle = -g$,
$$ \langle \mathbf{N}_{uv} - \mathbf{N}_{vu}, \mathbf{x}_v \rangle = g_u - f_v + e\,\Gamma^1_{22} + f\,(\Gamma^2_{22} - \Gamma^1_{12}) - g\,\Gamma^2_{12} . $$
3. Lấy đạo hàm $\langle \mathbf{N}_u, \mathbf{N} \rangle = 0$ theo $v$: $\langle \mathbf{N}_{uv}, \mathbf{N} \rangle = -\langle \mathbf{N}_u, \mathbf{N}_v \rangle$. Tương tự $\langle \mathbf{N}_{vu}, \mathbf{N} \rangle = -\langle \mathbf{N}_v, \mathbf{N}_u \rangle$, cùng một số. Vì $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$ là một cơ sở, $\mathbf{N}_{uv} - \mathbf{N}_{vu} = \mathbf{0}$ đúng khi và chỉ khi các biểu thức của phần 1 và phần 2 bằng không, và đó là hai dòng của @eq:egr-codazzi. Vậy @thm:schwarz cho $\mathbf{N}$ cho các phương trình Codazzi-Mainardi lần thứ hai và không gì hơn.
:::

::: solution exr:egr-gauss1827
1. Với $F = 0$, công thức Gauss trở thành $4E^2G^2k = E(E_qG_q + G_p^2) + G(E_pG_p + E_q^2) - 2EG(E_{qq} + G_{pp})$. Chia cho $4E^2G^2$ và đặt $p = u$, $q = v$:
$$ k = -\frac{E_{vv} + G_{uu}}{2EG} + \frac{E_vG_v + G_u^2}{4EG^2} + \frac{E_uG_u + E_v^2}{4E^2G} . $$
Đây là biểu thức hiển thị thứ hai trong chứng minh của @thm:egr-orthogonal sau khi nhân phần trong ngoặc ra.
2. Đặt $D = EG - F^2$. Khai triển định thức thứ nhất của @eq:egr-brioschi theo hàng thứ nhất của nó:
$$ \big( -\tfrac12E_{vv} + F_{uv} - \tfrac12G_{uu} \big)D - \tfrac12E_u\big( (F_v - \tfrac12G_u)G - \tfrac12FG_v \big) + (F_u - \tfrac12E_v)\big( (F_v - \tfrac12G_u)F - \tfrac12EG_v \big) . $$
Định thức thứ hai là $-\frac14E_v^2G + \frac12FE_vG_u - \frac14EG_u^2$. Bốn lần hiệu của chúng là
$$ \begin{aligned} &{-2}D(E_{vv} - 2F_{uv} + G_{uu}) + E(E_vG_v - 2F_uG_v + G_u^2) \\ &\quad + G(E_uG_u - 2E_uF_v + E_v^2) + F(E_uG_v - E_vG_u - 2E_vF_v + 4F_uF_v - 2F_uG_u) . \end{aligned} $$
Với $p = u$ và $q = v$ đây là vế phải của công thức Gauss, từng số hạng một.
3. Cho $\boldsymbol{\varphi}$ là một phép đẳng cự địa phương đơn ánh trên một miền $R = \mathbf{x}(Q)$ trong một bản đồ $\mathbf{x}$. Khi đó $\boldsymbol{\varphi}(R) = (\boldsymbol{\varphi} \circ \mathbf{x})(Q)$, và bản đồ $\boldsymbol{\varphi} \circ \mathbf{x}$ có cùng $E$, $F$, $G$. Theo @eq:egr-keeps-k nó cũng có cùng hàm $K(u, v)$. Vậy $\iint_R K\,dA$ và $\iint_{\boldsymbol{\varphi}(R)} \bar K\,dA$ là cùng một tích phân $\iint_Q K\sqrt{EG - F^2}\,du\,dv$.
:::

::: solution exr:egr-brioschi1852
1. Pháp tuyến bản đồ là $\mathbf{N} = \mathbf{x}_u \times \mathbf{x}_v/\sqrt{EG - F^2}$, nên $e = \langle \mathbf{x}_{uu}, \mathbf{x}_u \times \mathbf{x}_v \rangle/\sqrt{EG - F^2} = D/\sqrt{EG - F^2}$, và tương tự cho $f$ và $g$. Khi đó $(DD_1 - D'^2)/(EG - F^2)^2 = (eg - f^2)/(EG - F^2)$, chính là $K$ theo @eq:gcv-formulas. Các bán kính cong là $1/\lvert k_i \rvert$, và $1/(R_1R_2)$ mang dấu của $K$.
2. Với $\mathbf{x} = (u, v, h)$, các hàng $\mathbf{x}_u = (1, 0, h_u)$ và $\mathbf{x}_v = (0, 1, h_v)$ cùng các đạo hàm cấp hai $(0, 0, h_{uu})$, $(0, 0, h_{uv})$, $(0, 0, h_{vv})$ cho $D = h_{uu}$, $D' = h_{uv}$, $D_1 = h_{vv}$. Ngoài ra $EG - F^2 = (1 + h_u^2)(1 + h_v^2) - h_u^2h_v^2 = 1 + h_u^2 + h_v^2 = w^2$. Vậy $K = (h_{uu}h_{vv} - h_{uv}^2)/w^4$.
3. Vì $s_u = s_v = 1/\sqrt2$ và $t_u = -t_v = 1/\sqrt2$, bản đồ mặt phẳng có $\mathbf{x}_u = (1, 1, 0)/\sqrt2$ và $\mathbf{x}_v = (1, -1, 0)/\sqrt2$, còn bản đồ mặt trụ có $\mathbf{y}_u = (-\sin s, \cos s, 1)/\sqrt2$ và $\mathbf{y}_v = (-\sin s, \cos s, -1)/\sqrt2$. Cả hai có $E = G = 1$ và $F = 0$. Bản đồ mặt phẳng có mọi đạo hàm cấp hai bằng không, nên $\langle \mathbf{x}_{uu}, \mathbf{x}_{vv} \rangle = \lvert \mathbf{x}_{uv} \rvert^2 = 0$. Bản đồ mặt trụ có $\mathbf{y}_{uu} = \mathbf{y}_{uv} = \mathbf{y}_{vv} = -\frac12(\cos s, \sin s, 0)$, nên cả hai số đều bằng $\frac14$. Hiệu bằng $0$ với cả hai bản đồ, đúng như công thức $-\frac12E_{vv} + F_{uv} - \frac12G_{uu} = 0$ nói.
:::

::: solution exr:egr-codazzi1868
1. Theo @eq:egr-christoffel-orthogonal, vế phải của dòng thứ nhất của @eq:egr-codazzi là
$$ e\frac{E_v}{2E} + f\Big( \frac{G_u}{2G} - \frac{E_u}{2E} \Big) + g\frac{E_v}{2G} , $$
chính là dòng thứ nhất cần chứng minh. Vế phải của dòng thứ hai là $-e\frac{G_u}{2E} + f\big( \frac{G_v}{2G} - \frac{E_v}{2E} \big) - g\frac{G_u}{2G}$, và dòng thứ hai cần chứng minh là phương trình này nhân với $-1$.
2. Với $f = 0$ các dòng là $e_v = \frac{E_v}{2}(k_1 + k_2)$ và $g_u = \frac{G_u}{2}(k_1 + k_2)$. Với $e = k_1E$ và $g = k_2G$ chúng trở thành $(k_1)_v = \frac{E_v}{2E}(k_2 - k_1)$ và $(k_2)_u = \frac{G_u}{2G}(k_1 - k_2)$.
3. Vì $k_1$ và $k_2$ là hằng, phần 2 cho $E_v(k_2 - k_1) = 0$ và $G_u(k_1 - k_2) = 0$, nên $E_v = G_u = 0$. Khi đó cả hai số hạng của @eq:egr-orthogonal bằng không, và $k_1k_2 = K = 0$. Vậy một độ cong chính bằng $0$ và độ cong kia là một hằng số $c \ne 0$. Bây giờ $E$ chỉ phụ thuộc vào $u$ và $G$ chỉ phụ thuộc vào $v$, nên các tọa độ mới $\int\sqrt E\,du$ và $\int\sqrt G\,dv$ cho $E = G = 1$, $F = 0$. Giả sử $k_2 = 0$. Khi đó $e = c$ và $f = g = 0$, là các dạng của một mặt trụ bán kính $1/\lvert c \rvert$ (@exr:egr-bonnet1867). Theo @thm:egr-bonnet-unique các bản đồ như vậy là những mảnh của mặt trụ tròn.
:::

::: solution exr:egr-bonnet1867
1. $E$, $F$, $G$ là hằng, nên mọi ký hiệu Christoffel bằng không, và $eg - f^2 = 0$. Vậy cả hai vế của @eq:egr-gauss bằng $0$. Các phương trình Codazzi-Mainardi rút gọn thành $e_v = f_u = 0$ và $f_v = g_u$, điều này đúng. Vậy chúng đúng khi và chỉ khi $e_v = 0$, tức là khi $e$ chỉ phụ thuộc vào $u$, vì đĩa cắt mỗi đường thẳng $u = u_0$ theo một đoạn.
2. Theo @thm:gmap-weingarten, $a_{11} = -c$ và $a_{12} = a_{21} = a_{22} = 0$. Vậy hệ khung thỏa mãn $\mathbf{x}_{uu} = c\mathbf{N}$, $\mathbf{x}_{uv} = \mathbf{x}_{vv} = \mathbf{0}$, $\mathbf{N}_u = -c\,\mathbf{x}_u$ và $\mathbf{N}_v = \mathbf{0}$. Vì cả hai đạo hàm của $\mathbf{x}_v$ bằng không, $\mathbf{x}_v = \mathbf{b}$ là hằng, với $\lvert \mathbf{b} \rvert^2 = G = 1$. Ngoài ra $\mathbf{x}_{uuu} = c\mathbf{N}_u = -c^2\mathbf{x}_u$, và $\mathbf{x}_u$ chỉ phụ thuộc vào $u$. Vậy $\mathbf{x}_u = \mathbf{p}\cos cu + \mathbf{q}\sin cu$, trong đó $\mathbf{p}$ và $c\mathbf{q}$ là giá trị của $\mathbf{x}_u$ và $\mathbf{x}_{uu} = c\mathbf{N}$ tại $u = 0$. Khi đó $\mathbf{p}$, $\mathbf{q}$, $\mathbf{b}$ trực chuẩn, và
$$ \mathbf{x}(u, v) = \mathbf{m} + \frac1c\big( \mathbf{p}\sin cu - \mathbf{q}\cos cu \big) + v\,\mathbf{b} $$
với một điểm cố định $\mathbf{m}$. Đây là mặt trụ bán kính $1/\lvert c \rvert$ với trục $\mathbf{m} + v\mathbf{b}$.
3. Như trong phần 2, $\mathbf{x}_v = \mathbf{b}$ là một vectơ đơn vị hằng, $\mathbf{x}_u = \mathbf{T}(u)$ chỉ phụ thuộc vào $u$, $\mathbf{N}$ chỉ phụ thuộc vào $u$, và $\mathbf{T}' = e\mathbf{N}$, $\mathbf{N}' = -e\mathbf{T}$. Vậy $\mathbf{x}(u, v) = \boldsymbol{\gamma}(u) + v\mathbf{b}$ với $\boldsymbol{\gamma}(u) = \mathbf{x}(u, 0)$. Vì $\langle \boldsymbol{\gamma}, \mathbf{b} \rangle' = \langle \mathbf{T}, \mathbf{b} \rangle = F = 0$, đường cong $\boldsymbol{\gamma}$ nằm trong một mặt phẳng trực giao với $\mathbf{b}$. Nó có tốc độ đơn vị, và $\mathbf{T}' = e\mathbf{N}$ với một vectơ đơn vị $\mathbf{N}$ trong mặt phẳng đó, nên độ cong của nó là $\lvert e(u) \rvert$. Với $e(u) = u$, độ cong tại độ dài cung $u$ là $\lvert u \rvert$, và đường cong là đường clothoid.
:::

::: solution exr:egr-brioschi-compute
1. Các sai số là:

| $v$ | $h = 10^{-3}$ | $h = 10^{-4}$ | $h = 10^{-3}v$ |
|---|---|---|---|
| $1$ | $3.00 \cdot 10^{-6}$ | $3.16 \cdot 10^{-8}$ | $3.00 \cdot 10^{-6}$ |
| $0.1$ | $3.00 \cdot 10^{-4}$ | $3.00 \cdot 10^{-6}$ | $3.00 \cdot 10^{-6}$ |
| $0.01$ | $3.13 \cdot 10^{-2}$ | $3.00 \cdot 10^{-4}$ | $3.00 \cdot 10^{-6}$ |

Chúng khớp với $3(h/v)^2$. Ánh xạ $(u, v) \mapsto (cu, cv)$ nhân $E$ và $G$ với $1/c^2$ và giữ nguyên dạng của mêtric. Chín mẫu tại $(0, cv)$ với bước $ch$ là các mẫu tại $(0, v)$ với bước $h$ chia cho $c^2$, và công thức của `BrioschiK` cho cùng một số với cả hai, sai khác do làm tròn. Vậy sai số chỉ phụ thuộc vào $h/v$. Gần biên $v = 0$ bước phải co lại cùng với $v$.

2. Giá trị chính xác là $K = 0.2633693$. Các sai số là:

| $h_1$ | $h_2 = 10^{-2}$ | $h_2 = 10^{-3}$ | $h_2 = 10^{-4}$ |
|---|---|---|---|
| $10^{-3}$ | $2.1 \cdot 10^{-6}$ | $5.7 \cdot 10^{-8}$ | $8.1 \cdot 10^{-7}$ |
| $10^{-5}$ | $2.0 \cdot 10^{-6}$ | $5.1 \cdot 10^{-6}$ | $9.4 \cdot 10^{-4}$ |
| $10^{-7}$ | $3.4 \cdot 10^{-6}$ | $3.2 \cdot 10^{-4}$ | $5.5 \cdot 10^{-3}$ |

Cặp tốt nhất là $h_1 = h_2 = 10^{-3}$. `Induced` tính $\mathbf{x}_u$ và $\mathbf{x}_v$ bằng sai phân trung tâm, nên mêtric có một sai số cỡ $h_1^2$ thay đổi trơn theo điểm, và một sai số làm tròn cỡ $\varepsilon/h_1$ thì không. Các sai phân cấp hai của `BrioschiK` chia phần thứ hai cho $h_2^2$, nên nó cho một sai số cỡ $\varepsilon/(h_1h_2^2)$, tăng lên khi cả hai bước co lại. Với $h_2 = 10^{-2}$, sai số $h_2^2$ của các sai phân cấp hai lớn hơn sai số này. Toán tử hình dạng của @alg:gcv-curvatures chỉ lấy đạo hàm bản đồ hai lần và có sai số $4.9 \cdot 10^{-9}$ tại điểm này. `BrioschiK` của một mêtric cảm sinh thực chất lấy đạo hàm bản đồ ba lần, và vì lý do này nó mất độ chính xác.
:::

::: solution exr:egr-lean
Trong ví dụ thứ nhất, đưa cả hai vế về mẫu số $D = EG - F^2$ bằng `field_simp` và so sánh các tử số bằng `ring`. Đây là phép tính trong chứng minh của @thm:egr-gauss-equation và đồng nhất thức $e\,a_{12} - f\,a_{11} = FK$ sau nó. Trong ví dụ thứ hai, `Matrix.det_fin_three` khai triển cả hai định thức, và `ring` hoàn tất.

```lean
example (E F G e f g : ℝ) (hD : E * G - F ^ 2 ≠ 0) :
    e * ((f * F - g * E) / (E * G - F ^ 2)) - f * ((e * F - f * E) / (E * G - F ^ 2))
        = -E * ((e * g - f ^ 2) / (E * G - F ^ 2)) ∧
      e * ((g * F - f * G) / (E * G - F ^ 2)) - f * ((f * F - e * G) / (E * G - F ^ 2))
        = F * ((e * g - f ^ 2) / (E * G - F ^ 2)) := by
  constructor
  · field_simp
    ring
  · field_simp
    ring

example (E G Eu Ev Gu Gv Evv Guu : ℝ) :
    Matrix.det !![-Evv / 2 - Guu / 2, Eu / 2, -Ev / 2; -Gu / 2, E, 0; Gv / 2, 0, G]
        - Matrix.det !![0, Ev / 2, Gu / 2; Ev / 2, E, 0; Gu / 2, 0, G]
      = -(Evv + Guu) * E * G / 2 + (Eu * Gu * G + Ev * Gv * E + Ev ^ 2 * G + Gu ^ 2 * E) / 4 := by
  simp [Matrix.det_fin_three]
  ring
```
:::
