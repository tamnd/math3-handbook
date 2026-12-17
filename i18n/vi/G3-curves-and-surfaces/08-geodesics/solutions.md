---
title: Lời giải
source: content/G3-curves-and-surfaces/08-geodesics/solutions.md
source_hash: "c210a8f3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:geo-covariant
1. Pháp tuyến của mặt phẳng là $(0, 0, 1)$ tại mọi điểm. Trường $\mathbf{w}$ nằm trong mặt phẳng $xy$, nên $\mathbf{w}'$ cũng vậy, và thành phần pháp tuyến của nó bằng không. Vậy $D\mathbf{w}/dt = \mathbf{w}'$.
2. Trường $\mathbf{x}_v$ có $a = 0$ và $b = 1$. Trên xích đạo $v_0 = 0$, hệ của @ex:geo-transport-latitude cho $a' = \tan 0 = 0$ và $b' = 0$, nên $\mathbf{x}_v$ là song song. Trên $v = \pi/4$ hệ cho $a' = \tan(\pi/4) = 1 \ne 0$, nên ở đó $\mathbf{x}_v$ không song song.
3. Vectơ quay một góc $-2\pi\sin v_0$. Nó trở thành vectơ đối của chính nó khi $2\pi\sin v_0 = \pi$, tức là tại vĩ độ $v_0 = \pi/6$.
:::

::: answer chk:geo-geodesic-curvature
1. Gia tốc của đường tròn nằm trong mặt phẳng, nên $k_n = 0$. Khi đó $\kappa_g = \pm 1/r$, với $+1/r$ khi đường tròn chạy ngược chiều kim đồng hồ nhìn từ $(0, 0, 1)$, vì khi đó $\mathbf{N} \times \mathbf{T}$ hướng vào tâm.
2. Mọi đường cong trên mặt cầu đơn vị có $\lvert k_n \rvert = 1$. Theo @eq:geo-split, $\kappa_g^2 = \kappa^2 - k_n^2 = 4 - 1 = 3$, nên $\lvert \kappa_g \rvert = \sqrt{3}$.
3. Ở đây $u = r$, $v = \theta$, $E = 1$ và $G = r^2$, và pháp tuyến bản đồ là $(0, 0, 1)$. Các tia là các đường $u$, và $E_v = 0$ cho $\kappa_g = 0$. Các đường tròn là các đường $v$, và $\kappa_g = 2r/(2r^2) = 1/r$.
:::

::: answer chk:geo-geodesics
1. Không. Tốc độ $2t$ của nó không phải là hằng, nên theo @prop:geo-constant-speed nó không phải là đường trắc địa. Vết của nó là xích đạo, cũng là vết của đường trắc địa $(\cos t, \sin t, 0)$.
2. Với $\Gamma^1_{22} = -r$ và $\Gamma^2_{12} = 1/r$ các phương trình là $r'' - r\theta'^2 = 0$ và $\theta'' + 2r'\theta'/r = 0$. Với $r = \sqrt{1 + t^2}$ ta được $r' = t/r$ và $r'' = (r^2 - t^2)/r^3 = 1/r^3$. Ngoài ra $\theta' = -1/(1 + t^2) = -1/r^2$, nên $r\theta'^2 = 1/r^3 = r''$.
3. Tất cả. Đường tròn $(\cos t, \sin t, c)$ có gia tốc $-(\cos t, \sin t, 0)$, vuông góc với mặt trụ, và tốc độ của nó là $1$.
:::

::: answer chk:geo-clairaut
1. Ở đây $r = \cos v$. Vĩ độ cao nhất ở nơi $\theta = 0$, nên $\cos v = 1/2$ và $v = \pi/3$. Đường trắc địa là một đường tròn lớn có mặt phẳng tạo với mặt phẳng xích đạo một góc $\pi/3$.
2. Trên mặt trụ $r = 1$ tại mọi điểm, nên $\cos\theta$ không đổi. Một đường trắc địa cắt mọi vĩ tuyến dưới cùng một góc, nên nó là một đường tròn, một đường thẳng hoặc một đường đinh ốc.
3. Tại điểm đầu $r = A + R = 2.8$, nên $c = 2.8\cos\theta$. Đường trắc địa ở trong miền $r \ge \lvert c \rvert$, và xích đạo trong có $r = A - R = 1.2$. Nó tới được xích đạo trong đúng khi $\lvert \cos\theta \rvert < 1.2/2.8 = 3/7$. Khi $\lvert \cos\theta \rvert = 3/7$ nó sẽ tiếp xúc với xích đạo trong, vốn là một đường trắc địa, nên theo tính duy nhất nó chỉ tiến lại gần xích đạo trong mãi.
:::

::: answer chk:geo-exponential
1. Các đường trắc địa của mặt phẳng là các đường thẳng $\mathbf{p} + t\mathbf{w}$, nên $\exp_{\mathbf{p}}(\mathbf{w}) = \mathbf{p} + \mathbf{w}$ trên toàn bộ $T_{\mathbf{p}}S$. Tọa độ cực trắc địa là tọa độ cực quanh $\mathbf{p}$, với $G = \rho^2$.
2. Theo @eq:geo-exp-sphere, $\exp_{\mathbf{p}}(\pi/2, 0, 0) = \cos(\pi/2)\,\mathbf{p} + \sin(\pi/2)\,(1, 0, 0) = (1, 0, 0)$, và $\exp_{\mathbf{p}}(2\pi, 0, 0) = \mathbf{p}$.
3. Hai. Một đường trắc địa xuất phát từ $\mathbf{p}$ là một đường đinh ốc, một đường tròn hoặc một đường thẳng. Để kết thúc ở cùng độ cao, nó phải là đường tròn, và nó có thể chạy trên đường tròn theo hai chiều.
:::

::: answer chk:geo-shortest
1. $d(\mathbf{p}, -\mathbf{p}) = \pi$. Mỗi nửa đường tròn lớn từ $\mathbf{p}$ tới $-\mathbf{p}$ là một đường cong ngắn nhất, nên có vô số đường như vậy, mỗi đường ứng với một vectơ đơn vị của $T_{\mathbf{p}}S$.
2. Độ dài là $1 + 2 = 3$. Năng lượng là $\frac12(1 + 4) = 5/2$. Khi đó $L^2 = 9 < 2 \cdot 2 \cdot 5/2 = 10$, vì tốc độ không phải là hằng.
3. Nếu các đầu mút được phép di chuyển, độ dài cũng thay đổi theo các đầu mút, ngay cả dọc theo một đường trắc địa. Trong chứng minh, phép tích phân từng phần cho các số hạng $\langle \mathbf{W}, \boldsymbol{\alpha}' \rangle$ tại $a$ và tại $b$, và chúng chỉ triệt tiêu khi $\mathbf{W}(a) = \mathbf{W}(b) = \mathbf{0}$. Chẳng hạn, một đoạn thẳng của mặt phẳng dài thêm ở cấp một khi ta dịch một đầu mút dọc theo nó.
:::

::: answer chk:geo-polar-curvature
1. $g_{\rho\rho} = -\sin\rho$ và $K = 1$, nên $g_{\rho\rho} + Kg = 0$. Ngoài ra $g(0) = 0$ và $g_\rho(0) = 1$.
2. Ở đây $2\pi r = 0.628319$. Theo @eq:geo-circumference, $K(\mathbf{p}) \approx \frac{3}{\pi} \cdot \frac{0.628319 - 0.6280}{0.001} \approx 0.30$.
3. Ở đây $g = \rho + \rho^2$, nên $g_{\rho\rho} = 2$. Trong tọa độ cực trắc địa $g_{\rho\rho}(0, \theta) = 0$ theo @eq:geo-g-taylor. Cũng thế, @eq:geo-jacobi sẽ cho $K = -2/(\rho + \rho^2)$, không bị chặn gần $\mathbf{p}$.
:::

::: answer chk:geo-numeric
1. Một bước cần bốn giá trị của $\mathbf{f}$, nên cần bốn lần tính các ký hiệu. Một lần lặp của @alg:geo-shooting tích phân năm đường trắc địa, tại $\mathbf{w}$ và tại $\mathbf{w} \pm \delta\mathbf{e}_j$, nên nó cần $20n$ lần tính.
2. Một đường trắc địa có tốc độ không đổi theo @prop:geo-constant-speed. Nghiệm chính xác thì không biết, nhưng độ trôi của tốc độ dọc theo đường cong tính được cho thấy sai số của phép tích phân. Một ký hiệu sai thường cũng phá hỏng tính không đổi của tốc độ.
3. Khi đó $\mathbf{F}(\mathbf{0}) = \mathbf{0}$, nên phương pháp dừng ngay với $\mathbf{w} = \mathbf{0}$ và độ lệch $0$. Đường trắc địa là đường cong hằng tại $\mathbf{p}$.
:::

## Bài tập

::: solution exr:geo-sphere-equations
1. Các ký hiệu khác không là $\Gamma^1_{12} = -\tan v$ và $\Gamma^2_{11} = \sin v\cos v$. Vậy @eq:geo-equations là $u'' - 2\tan v\,u'v' = 0$ và $v'' + \sin v\cos v\,u'^2 = 0$.
2. Trên $(t, 0)$, $u'' = v'' = 0$ và $\sin 0 = 0$. Trên $(u_0, t)$, $u' = 0$ và $v'' = 0$. Cả hai phương trình đều đúng.
3. $(u'\cos^2 v)' = \cos^2 v\,u'' - 2\sin v\cos v\,u'v' = \cos^2 v\,(u'' - 2\tan v\,u'v')$. Vậy phương trình thứ nhất nói rằng $u'\cos^2 v = \varphi^2 u'$ là hằng. Đây là hệ thức Clairaut @eq:geo-clairaut-integral với $\varphi = \cos v$.
:::

::: solution exr:geo-torus-kg
1. Đặt $\varphi = A + R\cos v$. Khi đó $E = \varphi^2$, $G = R^2$ và $E_v = -2R\varphi\sin v$. Theo @eq:geo-kg-lines, $\kappa_g = 2R\varphi\sin v_0/(2\varphi^2R) = \sin v_0/(A + R\cos v_0)$.
2. Các vĩ tuyến có $\sin v_0 = 0$: xích đạo ngoài $v_0 = 0$ và xích đạo trong $v_0 = \pi$.
3. $\kappa = 1/(A + R\cos v_0)$, nên $k_n^2 = \kappa^2 - \kappa_g^2 = \cos^2 v_0/(A + R\cos v_0)^2$. Vậy $\lvert k_n \rvert = \lvert \cos v_0 \rvert/(A + R\cos v_0)$. Các vĩ tuyến là các đường cong chính của mặt xuyến, và đây là giá trị tuyệt đối của độ cong chính theo phương của các vĩ tuyến.
:::

::: solution exr:geo-cylinder-transport
1. $E = G = 1$ và $F = 0$ là hằng, nên theo @prop:egr-christoffel-formulas mọi ký hiệu đều bằng không. Tính trực tiếp, $\mathbf{x}_{uu} = -(\cos u, \sin u, 0)$ vuông góc với mặt và $\mathbf{x}_{uz} = \mathbf{x}_{zz} = \mathbf{0}$.
2. Với các ký hiệu bằng không, @eq:geo-transport-system nói rằng $a' = b' = 0$. Vậy một trường là song song đúng khi các thành phần của nó là hằng. Sau một vòng quanh đường tròn, cơ sở $\mathbf{x}_u$, $\mathbf{x}_z$ trở lại như lúc đầu, nên mỗi vectơ trở về chính nó.
3. Đường đinh ốc là $\mathbf{x}(t, t)$, với tiếp tuyến $\mathbf{x}_u + \mathbf{x}_z$, tức là $a = b = 1$. Trường $\mathbf{x}_z$ có $a = 0$ và $b = 1$. Cả hai trường có các thành phần hằng, nên cả hai đều song song. Điều thứ nhất một lần nữa cho thấy đường đinh ốc là một đường trắc địa.
:::

::: solution exr:geo-helix
1. Một đường trắc địa $(\cos(u_0 + at), \sin(u_0 + at), z_0 + bt)$ với $\boldsymbol{\gamma}(0) = \mathbf{p}$ có $z_0 = 0$ và $u_0 \in 2\pi\mathbb{Z}$, và ta có thể lấy $u_0 = 0$. Khi đó $\boldsymbol{\gamma}(1) = \mathbf{q}$ cho $b = h$ và $a = 2\pi k$ với $k \in \mathbb{Z}$. Tốc độ là $\sqrt{a^2 + b^2}$, nên $L(\boldsymbol{\gamma}_k) = \sqrt{4\pi^2k^2 + h^2}$.
2. Cho $\boldsymbol{\alpha} = (\cos u, \sin u, z)$ với $u$ liên tục và trơn từng khúc. Tốc độ của nó là $\sqrt{u'^2 + z'^2} \ge \lvert z' \rvert$, nên $L(\boldsymbol{\alpha}) \ge \int \lvert z' \rvert \ge z(b) - z(a) = h$. Vì $L(\boldsymbol{\gamma}_0) = h$, đoạn thẳng $\boldsymbol{\gamma}_0$ là ngắn nhất, và các đường còn lại dài hơn. Vậy chỉ có $\boldsymbol{\gamma}_0$ là đường cong ngắn nhất.
3. Bây giờ $a = (2k + 1)\pi$, và các độ dài là $\sqrt{(2k + 1)^2\pi^2 + h^2}$. Độ dài nhỏ nhất là $\sqrt{\pi^2 + h^2}$, ứng với $k = 0$ và $k = -1$. Với một đường cong $\boldsymbol{\alpha}$ từ $\mathbf{p}$ tới $\mathbf{q}'$, đường cong phẳng $(u, z)$ đi từ $(0, 0)$ tới $((2m + 1)\pi, h)$ với một $m \in \mathbb{Z}$ nào đó. Nó có cùng độ dài với $\boldsymbol{\alpha}$, nên $L(\boldsymbol{\alpha}) \ge \sqrt{(2m + 1)^2\pi^2 + h^2} \ge \sqrt{\pi^2 + h^2}$. Dấu bằng đòi hỏi một đoạn thẳng với $m \in \{0, -1\}$, nên có đúng hai đường cong ngắn nhất, là các nửa của hai đường đinh ốc.
:::

::: solution exr:geo-holonomy
1. Cho $\boldsymbol{\gamma}$ là một đường trắc địa và $\mathbf{w}$ song song dọc theo nó. Cả $\boldsymbol{\gamma}'$ và $\mathbf{w}$ đều song song, nên theo @thm:geo-transport-isometry, $\langle \mathbf{w}, \boldsymbol{\gamma}' \rangle$, $\lVert \mathbf{w} \rVert$ và $\lVert \boldsymbol{\gamma}' \rVert$ là hằng. Vậy góc giữa chúng không đổi.
2. Trên cung thứ nhất $(\sin t, 0, \cos t)$, vectơ $(1, 0, 0)$ là tiếp tuyến tại $\mathbf{n}$, nên nó luôn là tiếp tuyến đơn vị và tới $\mathbf{a}$ dưới dạng $(0, 0, -1)$. Cung thứ hai $(\cos t, \sin t, 0)$ có tiếp tuyến $(0, 1, 0)$ tại $\mathbf{a}$, và $(0, 0, -1)$ trực giao với nó. Theo phần 1, trường luôn là một vectơ đơn vị trực giao với tiếp tuyến, và theo tính liên tục nó luôn bằng $(0, 0, -1)$, vectơ này tiếp xúc với mặt cầu dọc theo xích đạo. Trên cung thứ ba $(0, \cos t, \sin t)$, vectơ $(0, 0, -1)$ là vectơ đối của tiếp tuyến tại $\mathbf{b}$. Vậy nó luôn là vectơ đối của tiếp tuyến, và tại $\mathbf{n}$ nó bằng $-(0, -1, 0) = (0, 1, 0)$.
3. Nó đã quay một góc $\pi/2$. Tam giác là một phần tám mặt cầu, nên diện tích của nó cũng là $4\pi/8 = \pi/2$. Chương 9 cho thấy đây không phải là một sự trùng hợp.
:::

::: solution exr:geo-cone-clairaut
1. Ở đây $\varphi = v\sin\alpha$ và $G = 1$, nên @eq:geo-clairaut-integral là $v\sin\alpha\cos\theta = v^2\sin^2\alpha\,u' = c$. Nếu $c = 0$, thì $u' = 0$ tại mọi thời điểm, và đường trắc địa là một đường sinh. Theo phần 1 của @exr:geo-clairaut-region, hoặc vì $\lvert \cos\theta \rvert \le 1$, ta được $v\sin\alpha \ge \lvert c \rvert$.
2. $E\,du^2 = v^2\sin^2\alpha\,du^2 = v^2\,d\psi^2$, và $G = 1$. Vậy ánh xạ $(v, \psi) \mapsto (v\cos\psi, v\sin\psi)$ là một phép đẳng cự địa phương từ mặt trừu tượng này vào mặt phẳng bỏ đi gốc tọa độ. Theo @prop:geo-isometry nó biến các đường trắc địa thành các đường trắc địa, tức là các đường thẳng. Một đường trắc địa không phải là đường sinh được biến thành một đường thẳng không đi qua gốc tọa độ. Trong tọa độ cực, một đường thẳng như vậy là $v\cos(\psi - \psi_0) = d$, trong đó $d > 0$ là khoảng cách từ gốc tọa độ tới nó, và dọc theo nó $\psi - \psi_0$ chạy khắp $(-\pi/2, \pi/2)$.
3. Hai thời điểm của đường trắc địa cho cùng một điểm của mặt nón khi chúng có cùng $v$ và các giá trị của $u$ sai khác nhau $2\pi k$ với $k \ne 0$. Cùng $v$ nghĩa là $\psi = \psi_0 \pm \delta$, nên các giá trị của $u$ sai khác nhau $2\delta/\sin\alpha$. Vậy đường trắc địa tự cắt khi $\delta = \pi k\sin\alpha < \pi/2$ với một số nguyên $k \ge 1$, tức là khi $k < 1/(2\sin\alpha)$. Một $k$ như vậy tồn tại khi và chỉ khi $\sin\alpha < 1/2$. Đường trắc địa tự cắt một lần ứng với mỗi $k$ như vậy, nên số lần tự cắt bằng số các số nguyên $k$ với $1 \le k < 1/(2\sin\alpha)$.
:::

::: solution exr:geo-energy-length
1. Theo bất đẳng thức Cauchy-Schwarz cho các hàm $\lVert \boldsymbol{\alpha}' \rVert$ và $1$, $L^2 = \big( \int_a^b \lVert \boldsymbol{\alpha}' \rVert \cdot 1\,dt \big)^2 \le (b - a)\int_a^b \lVert \boldsymbol{\alpha}' \rVert^2\,dt = 2(b - a)\,\mathcal{E}$. Dấu bằng xảy ra khi và chỉ khi $\lVert \boldsymbol{\alpha}' \rVert$ bằng một hằng số nhân với $1$, trừ tại hữu hạn điểm gãy.
2. Cho $\tilde{\boldsymbol{\alpha}}$ là phép tham số hóa lại của $\boldsymbol{\alpha}$ trên $[a, b]$ với tốc độ không đổi. Nó có cùng độ dài, nên $\mathcal{E}(\tilde{\boldsymbol{\alpha}}) = L^2/(2(b - a)) \le \mathcal{E}(\boldsymbol{\alpha})$. Vì $\boldsymbol{\alpha}$ có năng lượng nhỏ nhất, dấu bằng xảy ra, và theo phần 1, $\boldsymbol{\alpha}$ có tốc độ không đổi. Với mỗi đường cong $\boldsymbol{\beta}$ từ $\mathbf{p}$ tới $\mathbf{q}$ có các khúc chính quy, $L(\boldsymbol{\alpha})^2 = 2(b - a)\,\mathcal{E}(\boldsymbol{\alpha}) \le 2(b - a)\,\mathcal{E}(\tilde{\boldsymbol{\beta}}) = L(\boldsymbol{\beta})^2$.
3. Với mỗi đường cong $\boldsymbol{\beta}$ của phần 2, $\mathcal{E}(\boldsymbol{\alpha}) = L(\boldsymbol{\alpha})^2/(2(b - a)) \le L(\boldsymbol{\beta})^2/(2(b - a)) \le \mathcal{E}(\boldsymbol{\beta})$, theo phần 1 dùng hai lần.
:::

::: solution exr:geo-half-plane
1. Các ký hiệu là $\Gamma^2_{11} = 1/v$, $\Gamma^1_{12} = -1/v$ và $\Gamma^2_{22} = -1/v$, và ba ký hiệu còn lại bằng không. Vậy các phương trình là $u'' - 2u'v'/v = 0$ và $v'' + (u'^2 - v'^2)/v = 0$. Với $(u_0, e^t)$, $u' = 0$ và $v'' = e^t = v'^2/v$. Tốc độ của nó là $\sqrt{v'^2/v^2} = 1$.
2. $(u'/v^2)' = (u''v - 2u'v')/v^3 = (u'' - 2u'v'/v)/v^2 = 0$.
3. Đặt $s = 1/\cosh t$. Khi đó $u' = Rs^2$, $v = Rs$ và $v' = -Rs\tanh t$. Vì $s^2 + \tanh^2 t = 1$, tốc độ là $\sqrt{u'^2 + v'^2}/v = Rs\sqrt{s^2 + \tanh^2 t}/(Rs) = 1$. Ngoài ra $u'/v^2 = 1/R$ là hằng, và $u'' = -2Rs^2\tanh t = 2u'v'/v$. Với phương trình thứ hai, $v'' = Rs(\tanh^2 t - s^2)$, $u'^2/v = Rs^3$ và $v'^2/v = Rs\tanh^2 t$, và tổng bằng không. Vết thỏa mãn $(u - a)^2 + v^2 = R^2(\tanh^2 t + s^2) = R^2$. Qua mỗi điểm $(u_0, v_0)$ và theo mỗi hướng có một trong các đường cong này đi qua. Một hướng thẳng đứng cho nửa đường thẳng, và mọi hướng khác cho nửa đường tròn có tâm trên trục $u$ nằm trên pháp tuyến của hướng đó. Theo tính duy nhất trong @thm:geo-existence, mỗi đường trắc địa chạy trên một trong các đường đó.
:::

::: solution exr:geo-area-proof
1. Bản đồ cực $\mathbf{x}(\rho, \theta)$ trên $(0, r) \times (\theta_0, \theta_0 + 2\pi)$ phủ đĩa trừ $\mathbf{p}$ và một đường trắc địa xuyên tâm. Phần tử diện tích của nó là $\sqrt{EG - F^2} = \sqrt{G} = g$. Tia và điểm là ảnh của một đoạn thẳng qua một ánh xạ trơn, nên chúng có diện tích bằng không, và $A(r) = \int_0^{2\pi}\!\int_0^r g\,d\rho\,d\theta$.
2. Theo @eq:geo-g-taylor, $\int_0^r g\,d\rho = r^2/2 - K(\mathbf{p})r^4/24 + O(r^5)$, đều theo $\theta$. Lấy tích phân theo $\theta$ ta được $A(r) = \pi r^2 - \frac{\pi}{12}K(\mathbf{p})r^4 + O(r^5)$. Ngoài ra $A'(r) = \int_0^{2\pi} g(r, \theta)\,d\theta = C(r)$, vì $g = \lVert \mathbf{x}_\theta \rVert$. Đạo hàm của công thức là $2\pi r - \frac{\pi}{3}K(\mathbf{p})r^3$, chính là @eq:geo-circumference.
3. $2\pi(1 - \cos r) = 2\pi(r^2/2 - r^4/24 + \dots) = \pi r^2 - \pi r^4/12 + \dots$, chính là công thức với $K = 1$.
:::

::: solution exr:geo-clairaut-region
1. Theo @eq:geo-clairaut-angle, $\lvert c \rvert = \varphi\lvert \cos\theta \rvert \le \varphi$. Dấu bằng xảy ra đúng khi $\cos\theta = \pm 1$, tức là khi $\boldsymbol{\gamma}'$ song song với $\mathbf{x}_u$.
2. Ở đây $\varphi = \cosh v$ và $G = \sinh^2 v + 1 = \cosh^2 v$. Tốc độ đơn vị cho $\varphi^2u'^2 + Gv'^2 = 1$, và $\varphi^2u'^2 = c^2/\varphi^2$. Vậy $Gv'^2 = 1 - c^2/\cosh^2 v \ge 1 - c^2 > 0$ với $\lvert c \rvert < 1$. Khi đó $v'$ không bao giờ triệt tiêu, và $v$ đơn điệu, chẳng hạn tăng. Mặt dây xích đóng trong $\mathbb{R}^3$, nên đường trắc địa xác định với mọi $t$. Nếu $v(t)$ có giới hạn hữu hạn $v_\infty$ khi $t \to \infty$, thì $v'^2 \ge (1 - c^2)/\cosh^2 v_\infty$ với $t$ lớn, và $v$ sẽ tăng không bị chặn. Vậy $v \to \infty$, và tương tự $v \to -\infty$ khi $t \to -\infty$.
3. Với $\lvert c \rvert > 1$, phần 1 cho $\cosh v \ge \lvert c \rvert > 1$, nên $v$ không bao giờ bằng không. Giả sử $v \ge v_1 > 0$, với $\cosh v_1 = \lvert c \rvert$. Theo @eq:geo-equations và @eq:geo-revolution-symbols, $v'' = (\varphi\varphi'/G)\,u'^2 - (G'/2G)\,v'^2$. Tại nơi $v' = 0$, biểu thức này bằng $\varphi\varphi'u'^2/G > 0$, nên mỗi không điểm của $v'$ là một cực tiểu chặt của $v$. Hai cực tiểu chặt sẽ cần một cực đại ở giữa chúng, nên $v'$ có nhiều nhất một không điểm. Nếu $v'$ không có không điểm nào, chẳng hạn $v' < 0$, thì $v$ sẽ dần tới một giới hạn $v_\infty \ge v_1$ khi $t \to \infty$. Với $v_\infty > v_1$, hệ thức của phần 2 giữ $v'^2$ cách xa $0$. Với $v_\infty = v_1$ ta được $v' \to 0$ và $v'' \ge \delta > 0$ với $t$ lớn. Cả hai đều không thể xảy ra. Vậy $v'$ đổi dấu đúng một lần: đường trắc địa đi vào từ xa, quay đầu một lần tại vĩ tuyến $v = v_1$, rồi đi ra xa trở lại. Với $\lvert c \rvert = 1$, một đường trắc địa chạm vào cổ thì tiếp xúc với cổ, nên nó chính là cổ, vốn là một đường trắc địa. Mọi đường trắc địa khác với $\lvert c \rvert = 1$ có $v' \ne 0$, và như trong phần 2, ở một đầu nó tiến lại gần cổ mãi trong khi quấn quanh cổ.
:::

::: solution exr:geo-sphere-shortest
1. Vectơ $\mathbf{e} = (\boldsymbol{\alpha} - \cos\psi\,\mathbf{p})/\sin\psi$ trơn trên mỗi khúc. Khi đó $\boldsymbol{\alpha}' = \psi'(-\sin\psi\,\mathbf{p} + \cos\psi\,\mathbf{e}) + \sin\psi\,\mathbf{e}'$. Từ $\langle \mathbf{e}, \mathbf{e} \rangle = 1$ và $\langle \mathbf{e}, \mathbf{p} \rangle = 0$ ta được $\langle \mathbf{e}', \mathbf{e} \rangle = \langle \mathbf{e}', \mathbf{p} \rangle = 0$. Vậy $\mathbf{e}'$ trực giao với vectơ đơn vị $-\sin\psi\,\mathbf{p} + \cos\psi\,\mathbf{e}$, và công thức được suy ra.
2. Cho $t_0$ là thời điểm cuối cùng mà $\psi = 0$. Nếu $\psi = \pi$ tại một thời điểm sau $t_0$, cho $t_1$ là thời điểm đầu tiên như vậy. Giữa hai thời điểm này $0 < \psi < \pi$, và phần 1 cho $L(\boldsymbol{\alpha}) \ge \int_{t_0}^{t_1} \lvert \psi' \rvert\,dt \ge \pi > r$. Nếu không, $0 < \psi < \pi$ trên $(t_0, b]$, và $L(\boldsymbol{\alpha}) \ge \int_{t_0}^b \psi'\,dt = \psi(b) - \psi(t_0) = r$.
3. Nếu $L(\boldsymbol{\alpha}) = r$, trường hợp thứ hai của phần 2 xảy ra, $\boldsymbol{\alpha} = \mathbf{p}$ trên $[a, t_0]$, và trên $(t_0, b]$ ta có $\mathbf{e}' = \mathbf{0}$ và $\psi' \ge 0$. Vậy $\mathbf{e}$ là hằng, và $\boldsymbol{\alpha} = \cos\psi\,\mathbf{p} + \sin\psi\,\mathbf{e}$ chạy dọc theo đường tròn lớn qua $\mathbf{p}$ và $\mathbf{e}$ với $\psi$ tăng từ $0$ tới $r$. Đó là cung ngắn tới $\mathbf{q}$. Với $r = \pi$, cùng chứng minh đó cho $L \ge \pi$, nhưng vectơ $\mathbf{e}$ không được xác định bởi $\mathbf{q} = -\mathbf{p}$, và mỗi nửa đường tròn lớn là một đường cong ngắn nhất.
:::

::: solution exr:geo-clairaut1733
1. Mặt phẳng mật tiếp được căng bởi $\mathbf{T}$ và $\mathbf{n}$. Nếu nó chứa $\mathbf{N}$, vốn trực giao với $\mathbf{T}$, thì $\mathbf{n} = \pm\mathbf{N}$. Vậy $\kappa\mathbf{n}$ vuông góc với mặt, và @eq:geo-split cho $\kappa_g = 0$. Với tốc độ đơn vị, đường cong là một đường trắc địa theo @prop:geo-constant-speed.
2. Phương kinh tuyến $\mathbf{x}_v$ trực giao với $\mathbf{x}_u$. Vậy với $0 \le \theta \le \pi/2$, góc với kinh tuyến là $\psi = \pi/2 - \theta$, và $r\cos\theta = r\sin\psi$.
3. Ở đây $r = \varphi(v) = a\cos v$ và $G = a^2\sin^2 v + b^2\cos^2 v$, nên $b^2 \le G \le a^2$. Tại điểm đầu $\theta = 0$, nên $c = a\cos v_0$. Theo phần 1 của @exr:geo-clairaut-region, $a\cos v \ge a\cos v_0$, tức là $\lvert v \rvert \le v_0$. Các ký hiệu không phụ thuộc vào $u$, và $\lvert u' \rvert = c/r^2 \le 1/(a\cos v_0)$ và $v'^2 \le 1/b^2$, nên trạng thái $(v, u', v')$ nằm trong một tập compact. Theo phần 3 của @thm:geo-existence, với hữu hạn lân cận $V$ của định lý đó phủ miền $\lvert v \rvert \le v_0$, đường trắc địa kéo dài thêm được một thời gian cố định từ mỗi điểm của nó, nên nó được xác định với mọi $t$. Theo @eq:geo-turning, $v''(0) = c^2\varphi'(v_0)/(\varphi^3 G) < 0$, vì $\varphi'(v_0) = -a\sin v_0 < 0$. Vậy có $t_1 > 0$ với $v' < 0$ trên $(0, t_1]$ và $v_1 = v(t_1) < v_0$. Hệ thức tốc độ $Gv'^2 = 1 - c^2/r^2 = 1 - \cos^2 v_0/\cos^2 v$ cho thấy $v' \ne 0$ khi $\lvert v \rvert < v_0$, nên sau $t_1$ ta có $v' < 0$ chừng nào $v > -v_0$. Trên khoảng $\lvert v \rvert \le v_1$, nằm hẳn bên trong $\lvert v \rvert < v_0$, nó cho $v'^2 \ge m^2/a^2$ với $m^2 = 1 - \cos^2 v_0/\cos^2 v_1 > 0$. Vậy $v$ giảm từ $v_1$ xuống $0$ trong thời gian không quá $a v_1/m$ sau $t_1$, và đường trắc địa tới được xích đạo. Ở đó $r = a$ và $\cos\theta = a\cos v_0/a = \cos v_0$, nên nó cắt xích đạo dưới góc $v_0$.
:::

::: solution exr:geo-gauss1827
1. Trong một lân cận chuẩn tắc, các đường trắc địa xuyên tâm từ $\mathbf{p}$ là các đường cong ngắn nhất tới các điểm của chúng, theo @thm:geo-locally-shortest. Các đầu mút của chúng ở độ dài $r$ tạo thành đường tròn trắc địa bán kính $r$. Theo @thm:geo-gauss-lemma, $F = 0$ trong tọa độ cực trắc địa, nên đường tròn trắc địa cắt mỗi đường trắc địa xuyên tâm theo một góc vuông.
2. Theo định lý côsin, $CB'^2 = BC^2 + BB'^2 - 2\,BC \cdot BB'\sin\omega = BC^2 + BC^2\sin^2\omega - 2BC^2\sin^2\omega = BC^2\cos^2\omega$. Vậy $AC + CB' = AB - BC + BC\cos\omega = AB' - BC(1 - \cos\omega)$, ngắn hơn đường ngắn nhất $AB'$. Bước không chính xác là tam giác phẳng $BB'C$. Trên mặt, các cạnh của nó khác các giá trị trong mặt phẳng bởi các số hạng cấp cao hơn theo $BB'$, trong khi phần rút ngắn $BC(1 - \cos\omega)$ là cấp một theo $BB'$, vì $BC = BB'/\sin\omega$ với $\omega$ cố định.
3. Hàm $m$ của Gauss là hàm $g = \sqrt{G}$, và công thức của ông là @eq:geo-jacobi. Các điều kiện của ông tại $p = 0$ là $g(0, \theta) = 0$ và $g_\rho(0, \theta) = 1$, lấy từ chứng minh của @eq:geo-g-taylor. Khi đó $\int_0^P k\,m\,dp = -\int_0^P m_{pp}\,dp = -(m_p(P, q) - m_p(0, q)) = 1 - m_p(P, q)$.
:::

::: solution exr:geo-bertrand1848
1. Một đường trắc địa xuyên tâm $\boldsymbol{\gamma}$ có $\kappa_g = 0$, nên $\boldsymbol{\gamma}'' = k_n\mathbf{N}$ tại $O$ theo @eq:geo-split, và theo @eq:gmap-kn-second, $k_n$ chỉ phụ thuộc vào hướng. Theo công thức Taylor, $\boldsymbol{\gamma}(s) = s\mathbf{T} + \frac{s^2}{2}k_n\mathbf{N} + \frac{s^3}{6}\boldsymbol{\gamma}'''(0) + O(s^4)$. Vì $\langle \boldsymbol{\gamma}'', \mathbf{T} \rangle = 0$ tại mọi thời điểm, $\langle \boldsymbol{\gamma}''', \mathbf{T} \rangle = -\lVert \boldsymbol{\gamma}'' \rVert^2 = -k_n^2$ tại $O$. Vậy hình chiếu là $(s - k_n^2s^3/6)\mathbf{T} + \mu s^3\mathbf{b} + O(s^4)$, với $\mathbf{b} \perp \mathbf{T}$ trong mặt phẳng tiếp xúc. Độ dài của nó là $s - k_n^2s^3/6 + O(s^4)$, và góc cực của nó khác $\omega$ một lượng $O(s^2)$, điều này chỉ làm thay đổi $\rho$ ở cấp $s^5$.
2. Độ dài là $\int \sqrt{\rho^2 + \rho_\omega^2 + h_\omega^2}\,d\omega$, và $\rho_\omega = O(s^3)$, nên tới cấp này nó là $\int (\rho + h_\omega^2/(2s))\,d\omega$. Với $\int_0^{2\pi}\cos^4\omega\,d\omega = \int_0^{2\pi}\sin^4\omega\,d\omega = 3\pi/4$ và $\int_0^{2\pi}\cos^2\omega\sin^2\omega\,d\omega = \pi/4$, ta được $\int k_n^2\,d\omega = \frac{3\pi}{4}(k_1^2 + k_2^2) + \frac{\pi}{2}k_1k_2$. Ngoài ra $\partial_\omega k_n = (k_2 - k_1)\sin 2\omega$, và $\int (\partial_\omega k_n)^2\,d\omega = \pi(k_2 - k_1)^2$. Vậy độ dài là $2\pi s - \frac{s^3}{6}\big( \frac{3\pi}{4}(k_1^2 + k_2^2) + \frac{\pi}{2}k_1k_2 \big) + \frac{\pi s^3}{8}(k_2 - k_1)^2 = 2\pi s - \frac{\pi}{3}k_1k_2\,s^3$. Các bình phương triệt tiêu nhau, và chỉ còn lại tích $k_1k_2 = K$.
3. $2\pi s - 2\pi\sin s = \frac{\pi}{3}s^3 - \frac{\pi}{60}s^5 + O(s^7)$, nên ước lượng là $1 - s^2/20 + O(s^4)$, và sai số của nó là $s^2/20 + O(s^4)$.
:::

::: solution exr:geo-shooting-compute
1. Với điểm đích $(1.5, 2.0 - 2\pi)$, phương pháp Newton dừng sau $9$ bước tại $\mathbf{w} = (0.499762000, -5.219585790)$, với độ lệch $6.8 \cdot 10^{-15}$. Đường trắc địa này đi vòng quanh ống theo chiều ngược lại, và độ dài của nó là $4.398259$, dài hơn độ dài $3.346648$ của phép thử. Với điểm đích $(1.5 - 2\pi, 2.0)$, phương pháp không hội tụ từ giá trị đoán này: sau $20$ bước độ lệch vẫn là $2.10$. Giá trị đoán đòi hỏi một đường trắc địa đi gần trọn một vòng quanh trục, và trên một khoảng như vậy điểm cuối khác xa một hàm tuyến tính của $\mathbf{w}$, nên các bước Newton nhảy lung tung.
2. Khoảng cách tới giá trị ứng với $n = 800$ là:

| $n$ | $25$ | $50$ | $100$ | $200$ | $400$ |
|---|---|---|---|---|---|
| sai số của $\mathbf{w}$ | $2.35 \cdot 10^{-6}$ | $1.49 \cdot 10^{-7}$ | $9.34 \cdot 10^{-9}$ | $5.83 \cdot 10^{-10}$ | $3.43 \cdot 10^{-11}$ |

Các tỉ số là $15.8$, $15.9$, $16.0$ và $17.0$. Phương pháp Runge-Kutta có cấp $4$, nên điểm cuối có sai số cấp $h^4 = n^{-4}$, và nghiệm $\mathbf{w}$ của $\mathbf{F}$ tính được dịch chuyển cùng cấp đó, vì $\mathbf{F}'$ khả nghịch. Tỉ số cuối bị lệch vì giá trị ứng với $n = 800$ có sai số riêng, vào khoảng $2 \cdot 10^{-12}$.
3. Đường trắc địa có tốc độ $3.346648$, nên hằng số ứng với tốc độ đơn vị là $\varphi^2u'/\lVert \boldsymbol{\gamma}' \rVert = 1.570476$. Tại $401$ điểm, nó thay đổi trong phạm vi $2 \cdot 10^{-11}$, và tốc độ thay đổi trong phạm vi $3 \cdot 10^{-11}$.
:::

::: solution exr:geo-lean
Trong cả hai ví dụ, đạo hàm của tích vô hướng bằng không, theo `HasDerivAt.inner` và giả thiết `h`. Khi đó `is_const_of_deriv_eq_zero` cho một hàm hằng. Trong ví dụ thứ nhất hằng số là $\lVert \mathbf{v} \rVert^2$, và `sq_eq_sq₀` lấy căn bậc hai. Các chứng minh dưới đây biên dịch được với Mathlib.

```lean
example (v a : ℝ → EuclideanSpace ℝ (Fin 3)) (hv : ∀ t, HasDerivAt v (a t) t)
    (h : ∀ t, inner ℝ (v t) (a t) = 0) (s t : ℝ) : ‖v s‖ = ‖v t‖ := by
  have hd : ∀ x, HasDerivAt (fun t => inner ℝ (v t) (v t)) 0 x := by
    intro x
    have := (hv x).inner ℝ (hv x)
    have h' : inner ℝ (a x) (v x) = 0 := by rw [real_inner_comm]; exact h x
    simp only [h x, h', add_zero] at this
    exact this
  have hc : ∀ x y, inner ℝ (v x) (v x) = inner ℝ (v y) (v y) := by
    intro x y
    exact is_const_of_deriv_eq_zero (fun x => (hd x).differentiableAt)
      (fun x => (hd x).deriv) x y
  have h2 : ‖v s‖ ^ 2 = ‖v t‖ ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, ← real_inner_self_eq_norm_sq]
    exact hc s t
  exact (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).1 h2

example (v w a b : ℝ → EuclideanSpace ℝ (Fin 3)) (hv : ∀ t, HasDerivAt v (a t) t)
    (hw : ∀ t, HasDerivAt w (b t) t) (h : ∀ t, inner ℝ (a t) (w t) + inner ℝ (v t) (b t) = 0)
    (s t : ℝ) : inner ℝ (v s) (w s) = inner ℝ (v t) (w t) := by
  have hd : ∀ x, HasDerivAt (fun t => inner ℝ (v t) (w t)) 0 x := by
    intro x
    have := (hv x).inner ℝ (hw x)
    rwa [add_comm, h x] at this
  exact is_const_of_deriv_eq_zero (fun x => (hd x).differentiableAt) (fun x => (hd x).deriv) s t
```
:::
