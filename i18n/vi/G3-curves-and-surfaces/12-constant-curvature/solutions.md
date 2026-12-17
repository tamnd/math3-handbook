---
title: "Lời giải"
source: content/G3-curves-and-surfaces/12-constant-curvature/solutions.md
source_hash: "2d18b3d7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ccs-revolution
1. Tại $s = \pi/2$ vận tốc của đường cong sinh là $(\varphi', \psi') = (-\frac12, \frac{\sqrt3}{2})$. Góc của nó với hướng của trục $(0, 1)$ có côsin bằng $\frac{\sqrt3}{2}$, nên góc đó là $\pi/6$.
2. Hai đầu ở $s = \pm\operatorname{arsinh} 1$, nơi $\varphi = \cosh(\operatorname{arsinh} 1) = \sqrt{1 + 1} = \sqrt2$.
3. Nửa với $z \ge 0$ là phần với $\pi/2 \le v < \pi$. Ở đó $x = \sin v$ và $\cos v = -\sqrt{1 - x^2}$. Ngoài ra $\tan\frac{v}{2} = (1 - \cos v)/\sin v = (1 + \sqrt{1 - x^2})/x$, và lôgarit của nó là $\operatorname{arcosh}(1/x)$, vì $\operatorname{arcosh} y = \log(y + \sqrt{y^2 - 1})$.
:::

::: answer chk:ccs-minding
1. Các đường trắc địa xuất phát từ cực bắc là các kinh tuyến, và $\rho$ là góc tính từ cực. Điểm là $(\sin\rho\cos\theta, \ \sin\rho\sin\theta, \ \cos\rho)$, với mêtric $d\rho^2 + \sin^2\rho\,d\theta^2$. Vậy $\sqrt{G} = \sin\rho$, trường hợp $K = 1$ của @eq:ccs-polar-metric.
2. Mặt cầu bán kính $2$ có $K = \frac14$ và mặt cầu đơn vị có $K = 1$. Một phép đẳng cự bảo toàn $K$ theo Theorema Egregium.
3. Đường tròn là $\rho = \text{const}$ trong tọa độ cực, với độ dài $\int_0^{2\pi} \sqrt{G}\,d\theta = 2\pi\sinh\rho$. Độ dài này lớn hơn độ dài $2\pi\rho$ trong mặt phẳng.
:::

::: answer chk:ccs-hyperbolic-plane
1. Trên đoạn đó $v = 1$, nên độ dài của nó là $\int_0^a du = a$.
2. Tâm $(c, 0)$ cách đều hai điểm, nên $c = 1$. Đường trắc địa là nửa đường tròn $(u - 1)^2 + v^2 = 2$.
3. Diện tích là $\pi - (\frac{\pi}{2} + \frac{\pi}{4} + \frac{\pi}{6}) = \pi - \frac{11\pi}{12} = \frac{\pi}{12}$.
:::

::: answer chk:ccs-liebmann
1. Mặt hình con suốt bỏ đi các đỉnh thì không compact, còn khi có các đỉnh thì nó không phải là một mặt chính quy. Mặt trụ không compact.
2. Ở đây $k_2 = \cos v/(2 + \cos v)$ lớn nhất tại $v = 0$, trên xích đạo ngoài, nơi $k_2 = \frac13$ và $K = k_1k_2 = \frac13$. Bổ đề cần một cực tiểu của $k_2$, còn đây là một cực đại. Cực tiểu của $k_2$ ở $v = \pi$, nơi $K = -1 \le 0$, như bổ đề nói.
3. Nếu $H$ là hằng, ellipsoid sẽ là một mặt cầu. Vậy $H$ không phải là hằng trên nó.
:::

::: answer chk:ccs-hilbert
1. Cả bốn điều kiện đều không đúng. Với điều kiện 3, đường trắc địa từ $p \ne \mathbf{0}$ hướng về gốc tọa độ là một đoạn thẳng dừng lại tại gốc tọa độ, nên $\exp_p$ không được xác định trên toàn $T_pS$, với mỗi $p$.
2. Nếu $\theta$ là hằng, thì $\theta_{uv} = 0$, trong khi $\sin\theta > 0$ với $0 < \theta < \pi$.
3. Ánh xạ $\mathbf{x}$ là một vi phôi, nên $\mathbf{x}^{-1}$ liên tục và biến đĩa compact thành một tập compact của $\mathbb{R}^2$. Một tập compact thì bị chặn, nên nó nằm trong một hình vuông nào đó.
:::

::: answer chk:ccs-beyond
1. Độ cong tiến tới $0$ khi $v \to \pm\infty$, nên không có $\delta > 0$ nào với $K \le -\delta$ trên toàn mặt đinh ốc.
2. Theo @thm:gcv-compact-elliptic một mặt compact thuộc lớp $C^2$ có một điểm với $K > 0$. Một ảnh đẳng cự của mặt xuyến dẹt có $K = 0$ tại mỗi điểm, theo Theorema Egregium.
3. Không. Mỗi đường cong có độ dài $2\pi$, còn đường tròn có độ dài $2\pi r < 2\pi$. Độ dài không liên tục đối với hội tụ đều.
:::

## Bài tập

::: solution exr:ccs-pseudosphere-curvature
1. Ở đây $\mathbf{x}_v = (\cos v\cos\lambda, \ \cos v\sin\lambda, \ \cos^2 v/\sin v)$, vì $-\sin v + 1/\sin v = \cos^2 v/\sin v$, và $\mathbf{x}_\lambda = \sin v\,(-\sin\lambda, \ \cos\lambda, \ 0)$. Vậy $E = \cos^2 v + \cos^4 v/\sin^2 v = \cos^2 v/\sin^2 v = \cot^2 v$, $F = 0$ và $G = \sin^2 v$.
2. Vectơ $\mathbf{N}$ có độ dài $1$, và $\mathbf{N} \cdot \mathbf{x}_v = \cos^2 v - \cos^2 v = 0$ và $\mathbf{N} \cdot \mathbf{x}_\lambda = 0$. Đạo hàm của $\cos^2 v/\sin v$ là $-\cos v\,(1 + \sin^2 v)/\sin^2 v$. Vậy
$$ e = \mathbf{x}_{vv} \cdot \mathbf{N} = -\sin v\cos v + \frac{\cos v\,(1 + \sin^2 v)}{\sin v} = \frac{\cos v}{\sin v} = \cot v . $$
Ngoài ra $\mathbf{x}_{v\lambda} = \cos v\,(-\sin\lambda, \cos\lambda, 0)$ cho $f = 0$, và $\mathbf{x}_{\lambda\lambda} = -\sin v\,(\cos\lambda, \sin\lambda, 0)$ cho $g = -\sin v\cos v$.
3. $K = (eg - f^2)/(EG - F^2) = -\cos^2 v/(\cot^2 v\sin^2 v) = -1$.
:::

::: solution exr:ccs-tractrix-length
1. Theo công thức cho $\boldsymbol{\beta}'$ trong @sec:ccs-revolution, $\lVert \boldsymbol{\beta}' \rVert = \lvert \cos v \rvert/\sin v$, và $\int_{\pi/2}^{v} \cos t/\sin t\,dt = \log\sin v$. Trên cả hai nửa độ dài là $\lvert \log\sin v \rvert$.
2. Điểm đó là $v = 5\pi/6$, với độ dài $\log 2$. Độ cao là $\cos\frac{5\pi}{6} + \log\tan\frac{5\pi}{12} = -\frac{\sqrt3}{2} + \log(2 + \sqrt3) \approx 0.451$.
3. Ở đây $s = -\log\sin v$ và $\tan\frac{v}{2} = \sin v/(1 + \cos v)$. Với $\sin^2 v = (1 - \cos v)(1 + \cos v)$,
$$ s - z = -2\log\sin v + \log(1 + \cos v) - \cos v = -\log(1 - \cos v) - \cos v , $$
tiến tới $-\log 2 + 1$ khi $\cos v \to -1$. Vậy đường tractrix tiến gần tới tiệm cận của nó, và độ dài vượt trước độ cao một lượng cố định.
:::

::: solution exr:ccs-pseudosphere-area
1. Trong bản đồ của @prop:ccs-pseudosphere, $\sqrt{EG - F^2} = e^{-s}$, nên diện tích là $\int_0^{2\pi}\int_0^\infty e^{-s}\,ds\,d\theta = 2\pi$.
2. Bán kính là $\varphi = e^{-s}$ và độ cao tăng một lượng $dz = \psi'\,ds = \sqrt{1 - e^{-2s}}\,ds$. Với $t = e^{-2s}$ và $ds = -dt/(2t)$,
$$ \int_0^\infty \pi e^{-2s}\sqrt{1 - e^{-2s}}\,ds = \frac{\pi}{2}\int_0^1 \sqrt{1 - t}\,dt = \frac{\pi}{3} . $$
3. Nửa mặt cầu có diện tích $2\pi$ và thể tích $\frac{2\pi}{3}$. Vậy hai mặt có cùng diện tích, và mặt giả cầu bao một nửa thể tích đó.
:::

::: solution exr:ccs-half-circles
1. Với $u = 0$ phương trình thứ nhất đúng. Với $v = e^t$, $v'' + (0 - v'^2)/v = e^t - e^{2t}/e^t = 0$.
2. Phép nghịch đảo là $w = 1/\bar z$. Với $z = 1 + iy$ ta được $w = (1 + iy)/(1 + y^2)$, và
$$ \Big\lvert w - \frac12 \Big\rvert^2 = \frac{(1 - y^2)^2 + 4y^2}{4(1 + y^2)^2} = \frac14 . $$
Với $y > 0$ điểm $w$ có $\operatorname{Im} w > 0$, và mỗi điểm của nửa đường tròn đến từ một $y > 0$.
3. Phép tịnh tiến một đoạn $1$ biến đường trắc địa $u = 0$ thành đường thẳng $u = 1$, nên nửa đường tròn $\lvert z - \frac12 \rvert = \frac12$ mang một đường trắc địa theo phần 2. Phép vị tự với hệ số $2r$ biến nó thành nửa đường tròn tâm $r$ bán kính $r$, và phép tịnh tiến một đoạn $a - r$ dời tâm tới $a$.
:::

::: solution exr:ccs-distance
1. Viết $\boldsymbol{\alpha} = (u, v)$ trên $[a, b]$. Khi đó
$$ \int_a^b \frac{\sqrt{u'^2 + v'^2}}{v}\,dt \ge \int_a^b \frac{\lvert v' \rvert}{v}\,dt \ge \Big\lvert \int_a^b \frac{v'}{v}\,dt \Big\rvert = \log 2 . $$
Dấu bằng xảy ra khi $u' = 0$ và $v' \ge 0$, tức đoạn thẳng đứng.
2. Đường trắc địa là nửa đường tròn tâm $(1, 0)$ bán kính $\sqrt2$ (@chk:ccs-hyperbolic-plane). Với $u = 1 + \sqrt2\cos\phi$ và $v = \sqrt2\sin\phi$, các điểm ở $\phi = 3\pi/4$ và $\phi = \pi/4$. Phần tử độ dài là $d\phi/\sin\phi$, nên độ dài là
$$ \Big[ \log\tan\frac{\phi}{2} \Big]_{\pi/4}^{3\pi/4} = \log\frac{\tan(3\pi/8)}{\tan(\pi/8)} = \log\frac{\sqrt2 + 1}{\sqrt2 - 1} = 2\log(1 + \sqrt2) \approx 1.763 . $$
Đoạn nằm ngang có độ dài $2$, nên nó dài hơn. Đường trắc địa leo lên tới các $v$ lớn hơn, nơi độ dài nhỏ hơn.
:::

::: solution exr:ccs-spindle-axis
1. Mỗi phép quay $R$ quanh trục $z$ giữ cố định $\mathbf{p}$ và biến $S$ thành $S$, nên nó biến $T_{\mathbf{p}}S$ thành chính nó. Một mặt phẳng qua $\mathbf{0}$ được giữ cố định bởi mọi phép quay này là mặt phẳng nằm ngang, vì một phép quay một góc nhỏ làm dịch chuyển mọi mặt phẳng khác.
2. Gần $\mathbf{p}$, $S$ là một đồ thị $z = h(x, y)$ trên mặt phẳng tiếp xúc nằm ngang của nó với $h_x = h_y = 0$ tại $\mathbf{p}$ (@prop:rsf-local-graph). Đường cong sinh là đường cong $z = h(x, 0)$ với $x > 0$, nên tiếp vectơ đơn vị của nó tiến tới $(1, 0)$, và $\lvert \varphi' \rvert \to 1$. Đường cong sinh $C\cos s$ chạm tới trục tại $s = \pm\pi/2$, nơi $\lvert \varphi' \rvert = C$. Vậy $C = 1$.
3. Mặt hình con suốt có $C < 1$, nên các đỉnh của nó sẽ mâu thuẫn với phần 2 nếu chúng là các điểm chính quy. Như với mặt nón của @prop:rsf-cone, mặt gần một đỉnh không phải là một đồ thị trên bất kỳ mặt phẳng nào qua đỉnh.
:::

::: solution exr:ccs-angle-sum
1. Đường trắc địa qua $A$ và $B$ là đường thẳng $u = 0$. Nửa đường tròn qua $A$ và $C$ có tâm trên đường trung trực $u = \frac12$, nên nó có tâm $(\frac12, 0)$ và bán kính $\frac{\sqrt5}{2}$. Tâm $(c, 0)$ của nửa đường tròn qua $B$ và $C$ thỏa $c^2 + 4 = (1 - c)^2 + 1$, nên $c = -1$, và bán kính là $\sqrt5$.
2. Tiếp tuyến của một nửa đường tròn trực giao với bán kính, và các góc trong $\mathbb{H}$ là các góc Euclid. Tại $A$ bán kính là $(-\frac12, 1)$, cạnh hướng về $C$ có hướng $(1, \frac12)$, và cạnh hướng về $B$ có hướng $(0, 1)$. Côsin của góc là $\frac12/\sqrt{5/4} = 1/\sqrt5$, nên góc là $\arctan 2$. Tại $B$ các hướng là $(0, -1)$ và $(2, -1)$, với cùng côsin đó. Tại $C$ các hướng là $(-1, \frac12)$ và $(-1, 2)$, với côsin $2/(\frac{\sqrt5}{2}\sqrt5) = \frac45$.
3. Đặt $\alpha = \arctan 2$. Khi đó $\tan 2\alpha = 4/(1 - 4) = -\frac43$, nên $2\alpha = \pi - \arctan\frac43$. Ngoài ra $\arccos\frac45 = \arctan\frac34$. Diện tích là
$$ \pi - 2\alpha - \arctan\frac34 = \arctan\frac43 - \arctan\frac34 = \arctan\frac{4/3 - 3/4}{1 + 1} = \arctan\frac{7}{24} \approx 0.284 . $$
:::

::: solution exr:ccs-minding-explicit
1. Đặt $w(s) = \tanh s + i\operatorname{sech} s$. Khi đó $\lvert w \rvert = 1$ và $w' = \operatorname{sech}^2 s - i\operatorname{sech} s\tanh s = -i\operatorname{sech} s\,w$. Vậy $dz = e^t w\,(dt - i\operatorname{sech} s\,ds)$ và $\lvert dz \rvert^2 = e^{2t}(dt^2 + \operatorname{sech}^2 s\,ds^2)$. Với $v = \operatorname{Im} z = e^t\operatorname{sech} s$ ta được $\lvert dz \rvert^2/v^2 = \cosh^2 s\,dt^2 + ds^2$, và $dt = C\,d\theta$.
2. Một kinh tuyến có $t$ cố định, nên nó đi tới một cung của nửa đường tròn $\lvert z \rvert = e^t$, một đường trắc địa. Một vĩ tuyến có $s$ cố định, nên nó đi tới một phần của một tia xuất phát từ gốc tọa độ. Vĩ tuyến $s = 0$, đường tròn hẹp nhất, đi tới đường thẳng $u = 0$. Điểm $z$ xác định $t = \log\lvert z \rvert$ và $w = z/\lvert z \rvert$, nên ánh xạ là một đối một trên $0 \le t < 2\pi C$. Các điểm với $\theta = 0$ và $\theta = 2\pi$ có $z(s, 2\pi) = e^{2\pi C}z(s, 0)$.
3. Các đường trắc địa qua $(0, 1)$ là đường thẳng $u = 0$ và các nửa đường tròn qua $(0, 1)$. Hai đường trong số đó chỉ gặp nhau tại $(0, 1)$, mỗi điểm của $\mathbb{H}$ nằm trên một đường, và chúng được xác định với mọi $t$. Vậy $\exp$ tại $(0, 1)$ là một đối một và toàn ánh, và tọa độ cực trắc địa $(\rho, \phi)$ tồn tại với mọi $\rho > 0$, với mêtric $d\rho^2 + \sinh^2\rho\,d\phi^2$ của @eq:ccs-polar-metric. Ánh xạ $(s, \theta) \mapsto (\rho, \phi) = (s, C\theta)$ là một phép đẳng cự địa phương. Nó là một đối một trên $0 \le \theta < 2\pi$ khi $2\pi C \le 2\pi$, điều này đúng với mọi kiểu nón, vì chúng có $C < 1$. Ảnh là một hình quạt với góc $2\pi C$ quanh $(0, 1)$, có hai cạnh được dán với nhau bởi một phép quay quanh $(0, 1)$.
:::

::: solution exr:ccs-codazzi-lines
1. Với $F = 0$ các ký hiệu Christoffel là $\Gamma^1_{12} = E_v/2E$, $\Gamma^2_{11} = -E_v/2G$, $\Gamma^1_{22} = -G_u/2E$ và $\Gamma^2_{12} = G_u/2G$. Với $f = 0$ các phương trình Codazzi-Mainardi trở thành $e_v = e\Gamma^1_{12} - g\Gamma^2_{11}$ và $-g_u = e\Gamma^1_{22} - g\Gamma^2_{12}$, chính là @eq:ccs-codazzi-lines. Với $e = k_1E$ phương trình thứ nhất là $(k_1)_vE + k_1E_v = \frac12 E_v(k_1 + k_2)$, nên $(k_1)_vE = -\frac12 E_v(k_1 - k_2)$. Với $g = k_2G$ phương trình thứ hai là $(k_2)_uG = \frac12 G_u(k_1 - k_2)$.
2. Trong bản đồ $(\bar u, \bar v)$, $\bar E = 1$, $\bar G = (2 + \cos\bar u)^2$, $k_1 = 1$ và $k_2 = \cos\bar u/(2 + \cos\bar u)$. Công thức thứ nhất cho $0 = 0$. Với công thức thứ hai, $\bar G_{\bar u} = -2\sin\bar u\,(2 + \cos\bar u)$, $(k_2)_{\bar u} = -2\sin\bar u/(2 + \cos\bar u)^2$ và $k_1 - k_2 = 2/(2 + \cos\bar u)$. Vậy
$$ \frac{2\bar G\,(k_2)_{\bar u}}{k_1 - k_2} = 2(2 + \cos\bar u)^2 \cdot \frac{-2\sin\bar u}{(2 + \cos\bar u)^2} \cdot \frac{2 + \cos\bar u}{2} = -2\sin\bar u\,(2 + \cos\bar u) = \bar G_{\bar u} . $$
3. Mỗi điểm của mặt cầu là điểm rốn, nên $k_1 > k_2$ không đúng. Khi đó không có bản đồ theo các đường cong chính với @eq:ccs-ev-gu, và chứng minh không bắt đầu được.
:::

::: solution exr:ccs-net-angles
1. Tại $\mathbf{x}(u_1, v_1)$ hai cạnh đi ra theo các hướng $\mathbf{x}_u$ và $\mathbf{x}_v$, với góc $\theta_{11}$. Tại $\mathbf{x}(u_2, v_1)$ chúng đi ra theo các hướng $-\mathbf{x}_u$ và $\mathbf{x}_v$, với góc $\pi - \theta_{21}$. Tại $\mathbf{x}(u_2, v_2)$ các hướng là $-\mathbf{x}_u$ và $-\mathbf{x}_v$, với góc $\theta_{22}$, và tại $\mathbf{x}(u_1, v_2)$ chúng là $\mathbf{x}_u$ và $-\mathbf{x}_v$, với góc $\pi - \theta_{12}$.
2. Tổng là $2\pi + \theta_{11} - \theta_{21} + \theta_{22} - \theta_{12} = 2\pi + A$. Trong mặt phẳng tổng là $2\pi$. Một tứ giác có các cạnh trắc địa trên một mặt với $K = -1$ có tổng $2\pi - A$, nên các cạnh của lưới không phải là đường trắc địa.
3. Các góc ngoài bằng $\pi$ trừ các góc trong, với tổng $4\pi - (2\pi + A) = 2\pi - A$, và $\iint K\,dA = -A$. Vậy $\oint \kappa_g\,ds - A + 2\pi - A = 2\pi$, và $\oint \kappa_g\,ds = 2A$.
:::

::: solution exr:ccs-sine-gordon-gauss
1. Vì $E = 1$, $\mathbf{x}_{uu} \cdot \mathbf{x}_u = \frac12 E_u = 0$, và $\mathbf{x}_{uu} \cdot \mathbf{x}_v = F_u - \frac12 E_v = -\theta_u\sin\theta$. Viết $\mathbf{x}_{uu} = a\mathbf{x}_u + b\mathbf{x}_v + e\mathbf{N}$ với $e = 0$. Khi đó $a + b\cos\theta = 0$ và $a\cos\theta + b = -\theta_u\sin\theta$, nên $b\sin^2\theta = -\theta_u\sin\theta$, $b = -\theta_u/\sin\theta$ và $a = \theta_u\cot\theta$. Với $\mathbf{N}_u = c\mathbf{x}_u + d\mathbf{x}_v$ ta có $\mathbf{N}_u \cdot \mathbf{x}_u = -e = 0$ và $\mathbf{N}_u \cdot \mathbf{x}_v = -f = -\sin\theta$. Các bước tương tự cho $d = -1/\sin\theta$ và $c = \cot\theta$.
2. Theo @eq:ccs-frame, $(\mathbf{x}_{uv})_u = \theta_u\cos\theta\,\mathbf{N} + \sin\theta\,\mathbf{N}_u = \cos\theta\,\mathbf{x}_u - \mathbf{x}_v + \theta_u\cos\theta\,\mathbf{N}$. Trong $(\mathbf{x}_{uu})_v$, đạo hàm của $\theta_u$ cho $\theta_{uv}(\cot\theta\,\mathbf{x}_u - \mathbf{x}_v/\sin\theta)$. Các số hạng còn lại là $\theta_u$ nhân với
$$ -\frac{\theta_v}{\sin^2\theta}\,\mathbf{x}_u + \cot\theta\,\mathbf{x}_{uv} + \frac{\theta_v\cos\theta}{\sin^2\theta}\,\mathbf{x}_v - \frac{\mathbf{x}_{vv}}{\sin\theta} , $$
và với $\mathbf{x}_{uv} = \sin\theta\,\mathbf{N}$ và $\mathbf{x}_{vv} = \theta_v(\cot\theta\,\mathbf{x}_v - \mathbf{x}_u/\sin\theta)$ biểu thức này bằng $\cos\theta\,\mathbf{N}$. Vậy $(\mathbf{x}_{uu})_v = \theta_{uv}(\cot\theta\,\mathbf{x}_u - \mathbf{x}_v/\sin\theta) + \theta_u\cos\theta\,\mathbf{N}$. Hai vectơ bằng nhau, và các thành phần của chúng theo $\mathbf{x}_v$ cho $-\theta_{uv}/\sin\theta = -1$.
:::

::: solution exr:ccs-pseudosphere-net
1. Ở đây $\psi' = \sqrt{1 - e^{-2s}}$, nên $k_p = \sqrt{V^2 - 1}$, và $k_m = -1/\sqrt{V^2 - 1}$. Trong bản đồ, $\mathrm{II} = k_m\,ds^2 + k_p\varphi^2\,d\lambda^2$, và $\mathrm{II} = 0$ cho $(d\lambda/ds)^2 = V^2/(V^2 - 1) = 1/(1 - e^{-2s})$. Với $ds = dV/V$ điều này là $d\lambda = \pm dV/\sqrt{V^2 - 1}$, nên $\lambda = c \pm \operatorname{arcosh} V$.
2. Dọc theo đường cong, $d\sigma^2 = ds^2 + V^{-2}\,d\lambda^2 = ds^2\,V^2/(V^2 - 1)$, nên $d\sigma = dV/\sqrt{V^2 - 1}$, và độ dài tính từ $V = 1$ là $\operatorname{arcosh} V$. Kinh tuyến có tiếp vectơ đơn vị $\mathbf{x}_s$, nên $\cos\alpha = ds/d\sigma = \sqrt{V^2 - 1}/V$ và $\sin\alpha = 1/V$.
3. Trên một đường cong $\lambda = c + \operatorname{arcosh} V$ giá trị $v = c/2$ cố định và $du = -d\operatorname{arcosh} V = -d\sigma$. Trên một đường cong $\lambda = c - \operatorname{arcosh} V$ giá trị $u = -c/2$ cố định và $dv = -d\sigma$. Vậy $u$ và $v$ là các độ dài cung, và $u + v = -\operatorname{arcosh} V$. Các vectơ $\mathbf{x}_u$ và $\mathbf{x}_v$ đều hướng về phía mép, lệch góc $\alpha$ so với kinh tuyến ở hai phía của nó, nên $\theta = 2\alpha$. Khi đó $\sin\frac{\theta}{2} = 1/V = \operatorname{sech}(u + v)$, chính là giá trị của nghiệm kink trong @ex:ccs-kink. Cả hai nửa góc đều nằm trong $(0, \pi/2)$, nên các góc bằng nhau.
4. Trong bản đồ $(u, v)$ mặt giả cầu có $E = G = 1$, $F = \cos\theta$, $e = g = 0$, và $f = \sin\theta$ với một pháp tuyến, vì $f^2 = EG - F^2$ khi $K = -1$. Mặt của nghiệm kink có cùng sáu hệ số trên nửa mặt phẳng $u + v < 0$, là một tập liên thông. Theo @thm:egr-bonnet-unique hai mặt sai khác nhau một phép dời hình.
:::

::: solution exr:ccs-compute-net
1. Với $z = uv$, $\theta_u = v\,g'(z)$ và $\theta_{uv} = g'(z) + z\,g''(z)$. Tại $z = 0$ phương trình cho $g'(0) = \sin g(0) = 1$.
2. Chương trình cho $\theta(1, 1) \approx 2.51883$, và phương trình vi phân thường của phần 1 cho cùng giá trị tới năm chữ số. Trên đường chéo, $\theta$ đạt tới $\pi$ tại $u = v \approx 1.364$, tức là tại $uv \approx 1.862$. Vượt qua đường cong $uv \approx 1.862$ thì không có mặt nào, vì @alg:ccs-surface cần $0 < \theta < \pi$, và mặt có một mép ở đó.
3. Trên đường thẳng $v = 0$, $\theta = \pi/2$ là hằng, nên $\theta_u = 0$ và $\mathbf{x}_{uu} = 0$ theo @eq:ccs-frame. Vậy $\mathbf{x}_u$ là hằng và đường cong là một đoạn thẳng. Điều tương tự đúng trên $u = 0$, và hai đoạn thẳng gặp nhau với góc $\theta(0, 0) = \pi/2$. Chương trình cho $\mathbf{x}(1.2, 0) = (1.2, 0, 0)$ và $\mathbf{x}(0, 1.2) = (0, 1.2, 0)$ sai khác do làm tròn, và $\lvert K + 1 \rvert < 4 \cdot 10^{-4}$ tại các điểm được lấy mẫu. Vậy một mặt với $K = -1$ có thể chứa các đường thẳng, và chúng là các đường tiệm cận.
:::

::: solution exr:ccs-lean
Hai bất đẳng thức chặn là tổng của tám giả thiết, nên `linarith` chứng minh chúng. Đồng nhất thức là `Real.sin_two_mul` tại $x/2$, sau khi `ring_nf` viết $2 \cdot (x/2)$ thành $x$.

```lean
example (a b c d : ℝ) (ha : 0 < a) (ha' : a < Real.pi) (hb : 0 < b) (hb' : b < Real.pi)
    (hc : 0 < c) (hc' : c < Real.pi) (hd : 0 < d) (hd' : d < Real.pi) :
    -(2 * Real.pi) < a - b - c + d ∧ a - b - c + d < 2 * Real.pi ∧
    ∀ x : ℝ, 2 * Real.sin (x / 2) * Real.cos (x / 2) = Real.sin x := by
  refine ⟨by linarith, by linarith, fun x => ?_⟩
  rw [← Real.sin_two_mul]
  ring_nf
```

Bất đẳng thức chặn trên dùng $a < \pi$, $d < \pi$, $b > 0$ và $c > 0$. Bất đẳng thức chặn dưới dùng $a > 0$, $d > 0$, $b < \pi$ và $c < \pi$.
:::

::: solution exr:ccs-minding-source
Trong @thm:ccs-minding điểm $\bar p$ tự do trong $\bar S$, cho hai tham số. Với $p$ và $\bar p$ cố định các phép đẳng cự tuyến tính $L$ là các phép quay và các phép đối xứng của mặt phẳng, gồm một góc và một lựa chọn hướng. Vậy các phép đẳng cự từ một lân cận của $p$ vào $\bar S$ tạo thành một họ ba tham số, giống như các phép dời hình của mặt phẳng và các phép quay của mặt cầu. Đây là nghĩa của cụm “theo vô số cách”. Với các mặt có độ cong không phải là hằng thì họ này nhỏ hơn, vì một phép đẳng cự phải biến mỗi đường cong $K = c$ thành một đường cong có cùng giá trị. Mặt tròn xoay của đường tractrix là trường hợp $\varphi = e^{-s}$ của @thm:ccs-revolution. Vì @eq:ccs-profile là tuyến tính, mỗi mặt tròn xoay với $K = -1$ thuộc một trong ba kiểu, và các ví dụ của Minding nằm trong số đó.
:::

::: solution exr:ccs-beltrami-source
1. Đường thẳng $u = 0$ đi qua tâm của $\gamma$, nên nó gặp $\gamma$ tại $(0, 1)$ theo một góc vuông. Khoảng cách từ $(0, 1)$ tới $P$ dọc theo nó là $\log(e^\delta/1) = \delta$, theo @exr:ccs-distance.
2. Đường trắc địa là một nửa đường tròn qua $P$ và $(1, 0)$ với tâm $(c, 0)$ trên trục $u$. Khi đó $(1 - c)^2 = c^2 + e^{2\delta}$, nên $c = (1 - e^{2\delta})/2 < 0$. Bán kính của nó tại $P$ có hướng $(\lvert c \rvert, e^\delta)$, và tiếp tuyến hướng về $(1, 0)$ có hướng $(e^\delta, -\lvert c \rvert)$. Góc $\Delta$ của nó với phương thẳng đứng hướng xuống thỏa $\tan\Delta = e^\delta/\lvert c \rvert = 2/(e^\delta - e^{-\delta}) = 1/\sinh\delta$. Với $t = e^{-\delta}$, cũng có $\tan 2\arctan t = 2t/(1 - t^2) = 1/\sinh\delta$, nên $\tan\frac{\Delta}{2} = e^{-\delta}$. Các đường trắc địa qua $P$ tạo với phương thẳng đứng hướng xuống một góc nhỏ hơn thì gặp $\gamma$, còn các đường tạo góc lớn hơn thì không.
3. Theo @ex:ccs-pseudosphere-map mặt giả cầu ứng với miền $v > 1$ của $\mathbb{H}$, là một phần của toàn mặt phẳng. Ánh xạ $\Phi$ có $\Phi(u + 2\pi k, v) = \Phi(u, v)$ với mỗi số nguyên $k$, nên mỗi điểm của mặt giả cầu ứng với vô số điểm của miền này.
:::

::: solution exr:ccs-liebmann-source
1. Gọi $S_t$ là một phép uốn của mặt cầu đơn vị $S_0$. Mỗi $S_t$ đẳng cự với $S_0$, nên nó compact và liên thông, và nó có $K = 1$ theo Theorema Egregium (@thm:egr-theorema-egregium). Theo @thm:ccs-liebmann nó là một mặt cầu bán kính $1$, nên nó sai khác $S_0$ một phép dời hình. Vậy phép uốn không làm thay đổi hình dạng.
2. Gọi $P$ là phần của mặt cầu đơn vị với $\lvert s \rvert < s_0$ và $0 < \lambda < \beta$, với $s_0 < \pi/2$ và $\beta < 2\pi$ nào đó. Với $\beta/2\pi < C < 1/\sin s_0$, ánh xạ $\boldsymbol{\sigma}(s, \lambda) \mapsto \mathbf{x}(s, \lambda/C)$ của @ex:ccs-spindle là một phép đẳng cự từ $P$ lên một phần của mặt hình con suốt hoặc mặt phình với tham số $C$. Khi $C$ dời xa $1$, các phần này uốn $P$. Tại $s = 0$ kinh tuyến có độ cong $C$, nên với $C \ne 1$ phần đó không tương đẳng với $P$.
3. Theo @thm:gcv-compact-elliptic mỗi mặt compact có một điểm với $K > 0$. Vậy độ cong hằng của một mặt compact là $1/r^2$ với $r > 0$ nào đó. Phép vị tự với hệ số $1/r$ cho $K = 1$, và theo @thm:ccs-liebmann mặt là một mặt cầu bán kính $r$.
:::

::: solution exr:ccs-hilbert-source
1. Bước 1 và 2 chỉ dùng dạng cơ bản thứ nhất, qua @thm:ccs-hadamard và @eq:ccs-polar-metric. Bước 3 dùng ánh xạ vào $\mathbb{R}^3$: các đường tiệm cận đến từ dạng cơ bản thứ hai, và @lem:ccs-global-net cần chúng. Bước 4 dùng @prop:ccs-net-area cho lưới này. Mặt phẳng $\mathbb{H}$ đầy đủ với $K = -1$ (@thm:ccs-hyperbolic-geodesics), và nó không có lưới tiệm cận, nên chứng minh dừng lại ở Bước 3.
2. Nó cần một mặt chính quy theo nghĩa của @def:rsf-regular-surface, với các bản đồ trơn. Chứng minh chỉ dùng các đạo hàm của bản đồ tới một cấp cố định, trong các phương trình Codazzi-Mainardi và các công thức cho $K$.
3. Các kinh tuyến là các đường trắc địa với độ dài cung $s$, và một kinh tuyến xuất phát từ vĩ tuyến $s_1$ tới mép $s = 0$ sau độ dài $s_1$. Vậy với mỗi $p$ đường trắc địa từ $p$ đi xuống theo kinh tuyến không được xác định với mọi $t$, điều kiện 3 của @thm:ccs-hopf-rinow không đúng, và mặt giả cầu không đầy đủ. Theo @exr:ccs-pseudosphere-net độ cong chính $k_m = -1/\sqrt{V^2 - 1}$ tiến tới $-\infty$ tại mép. Trên một mặt chính quy các độ cong chính liên tục, theo @prop:gcv-principal-from-kh, nên chúng bị chặn gần mỗi điểm. Vậy không có mặt chính quy nào chứa mặt giả cầu cùng một điểm trên mép của nó.
:::

::: solution exr:ccs-flat-torus-source
1. Theo @thm:gcv-compact-elliptic một mặt chính quy compact có một điểm với $K > 0$. Một ảnh đẳng cự của mặt xuyến dẹt có $K = 0$ theo Theorema Egregium. Phép nhúng của bài báo chỉ thuộc lớp $C^1$. Độ cong Gauss cần các đạo hàm cấp hai, nên không định lý nào áp dụng được cho nó.
2. Một số hạng $c\,\ell^2$ là một dạng toàn phương hạng $1$. Nó bằng $0$ trên phương mà $\ell = 0$, còn $\varepsilon(du^2 + dv^2)$ thì không. Vậy một nếp gợn không thể sửa được độ hụt này. Bình phương của ba dạng tuyến tính theo các phương cố định sinh ra không gian ba chiều của các dạng toàn phương theo $du$ và $dv$. Vậy một độ hụt dương gần một độ hụt cho trước là tổng của ba số hạng như vậy với $c > 0$, và các tác giả tạo nếp gợn theo ba phương ở mỗi giai đoạn.
3. Giới hạn thuộc lớp $C^1$, nên nó có một mặt phẳng tiếp xúc tại mỗi điểm, và pháp tuyến của nó liên tục. Mỗi giai đoạn thêm các nếp gợn có kích thước nhỏ hơn, nên pháp tuyến dao động ở mọi tỉ lệ. Nó không có đạo hàm, và ảnh của nó trông giống một fractal.
:::
