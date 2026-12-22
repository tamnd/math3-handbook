---
title: "Lời giải"
source: content/N9-partial-differential-equations/11-fourier-fundamental/solutions.md
source_hash: "f1a64725"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pfs-opening
1. Ký hiệu là $4\pi^2|\xi|^2 + q$. Nó không có không điểm thực khi và chỉ khi $q > 0$. Với $q = 0$, nó triệt tiêu tại $0$, và với $q < 0$, nó triệt tiêu trên một mặt cầu.
2. Ta có $u(x) = \int_0^\pi \sin(x - y) \, dy = \cos(x - \pi) - \cos x = -2\cos x$.
3. Đó là $\frac13 E$, và phân bố phản xạ $E(-x)$.
:::

::: answer chk:pfs-heat
1. Đó là $E(x, t) = K_{\kappa t}(x)$ khi $t > 0$ và $0$ khi $t \le 0$. Biến đổi theo $x$ là $e^{-4\pi^2\kappa t|\xi|^2}$.
2. Đó là $E(x, -t)$, vì phép phản xạ theo $t$ đổi $\partial_t$ thành $-\partial_t$.
3. Chỉ tại $(0, 0)$. Gần $(x, 0)$ với $x \ne 0$, các giá trị $K_t(x)$ dần tới $0$ khi $t \to 0$. Tại $(0, 0)$ ta có $K_t(0) \to \infty$.
:::

::: answer chk:pfs-wave
1. Chỉ khi $n = 1$. Khi $n = 2$, mật độ không bị chặn ở mép, và khi $n = 3$, không có mật độ.
2. Đó là $\int_{\mathbb{R}^3} \frac{\varphi(x - y)}{4\pi|y|} \, dy = (\Phi * \varphi)(x)$. Đây là thế vị Newton, nghiệm dừng của $-\Delta u = \varphi$.
3. Ta có $D = F(x - t)$ với $F = \mathbf{1}_{(0, \infty)}$. Với các biến $p = x - t$ và $q = x + t$, ta có $\Box\varphi = -4\varphi_{pq}$, và tích phân của $\varphi_{pq}$ theo $q$ bằng $0$ với mỗi $p$. Vậy $\Box D = 0$. Nhưng $D$ không bằng $0$ trên $\{ t < 0 \}$, và mệnh đề không áp dụng được.
:::

::: answer chk:pfs-helmholtz
1. Dấu. Hàm $\Phi$ ứng với $-\Delta$, nên $\Delta\Phi = -\delta$.
2. Hàm này là trung bình của $E_k$ và $\overline{E_k}$, nên $-\Delta u - k^2 u = \delta$. Nó không phải là sóng đi ra, vì nó chứa sóng đi vào $\overline{E_k}$.
3. Với $k = 0$, tích phân $J$ không còn chặn được $I$. Điều kiện là $r\partial_r u \to 0$. Hàm $r\partial_r u = x \cdot \nabla u$ cũng điều hòa, nên nó bằng $0$ theo nguyên lý cực đại, và $u$ là hằng. Mọi hằng số đều thỏa mãn điều kiện.
:::

::: answer chk:pfs-malgrange
1. Ở đây $a_0 = 1$ vì là tích rỗng, và thương là hằng số $\bar c/c$ với $T_0 = \frac{\bar c}{c} \delta$. Vậy $E = \frac{1}{\bar c} \cdot \frac{\bar c}{c} \, \delta = \frac1c \delta$.
2. Không. Phần bậc cao nhất là $P_2(z, z_{n+1}) = z_{n+1}^2 - \sum_l z_l^2$, và $P_2(e_1, 1) = 0$. Ta có thể lấy $\eta = (0, 1)$.
3. Ở ký hiệu: với các hệ số phụ thuộc vào $x$, phép biến đổi không đưa $P$ thành một tích. Ngoài ra $\overline P(2\lambda\eta - \partial)\delta$ sẽ có các hệ số phụ thuộc vào $x$.
:::

::: answer chk:pfs-regularity
1. Có. Hàm $H(x) \sin x$ là một nghiệm cơ bản trơn ngoài $0$. Nó không trơn tại $0$, nhưng ở đó vế phải $\delta$ cũng không trơn.
2. Có. Hàm $E_k$ là một nghiệm cơ bản của $-\Delta - k^2$ và trơn ngoài $0$.
3. Không. Trên một tập mở giao với $t = 0$, phân bố $u_t - \Delta u$ không bằng $0$: đó là $\varphi \mapsto \int \varphi(x, 0) \, dx$.
:::

::: answer chk:pfs-dispersion
1. Ta có $(-i\omega)^2 + (ik)^4 = 0$, nên $\omega = \pm k^2$. Tốc độ pha là $\pm k$ và vận tốc nhóm là $\pm 2k$.
2. Khi $1 - 3k^2 < 0$, tức là $|k| > \frac{1}{\sqrt3}$.
3. Ta có $\frac{k}{\omega} \to 0$ khi $k \to 0$, và $\big| \frac k\omega \big| \to 1$ khi $|k| \to \infty$. Sóng ngắn đi gần như ánh sáng.
:::

::: answer chk:pfs-computing
1. Ta có $\alpha = e^{-ickt}$ và $\beta = 0$. Thừa số này là một số phức, còn chương trình có các thừa số thực.
2. Cần $\ell \ge 20 + 1 + 3 = 24$.
3. Nó không đi bước nào theo $t$. Mỗi hệ số được nhân với thừa số chính xác cho thời điểm $t$, nên không có gì để tích lũy.
:::

## Bài tập

::: solution exr:pfs-symbols
Toán tử $\frac{d}{dx} + 2$ có ký hiệu $2\pi i\xi + 2$ không có không điểm thực. Toán tử $\Delta^2$ có $16\pi^4|\xi|^4$ với không điểm $0$. Toán tử $\partial_x\partial_y$ có $-4\pi^2\xi_1\xi_2$, triệt tiêu trên hai trục. Toán tử $\partial_x + i\partial_y$ có $2\pi i(\xi_1 + i\xi_2)$ với không điểm $0$. Toán tử $i\partial_t + \Delta$ có $-2\pi\tau - 4\pi^2|\xi|^2$, triệt tiêu trên paraboloid $\tau = -2\pi|\xi|^2$. Toán tử $\partial_t^2 - \Delta + \mu^2$ có $-4\pi^2\tau^2 + 4\pi^2|\xi|^2 + \mu^2$, triệt tiêu trên hyperboloid $\tau^2 = |\xi|^2 + \frac{\mu^2}{4\pi^2}$.
:::

::: solution exr:pfs-first-order
Cho $E = H(x)e^{-ax}$. Khi đó $E' = \delta - aE$, vì $e^0 = 1$. Nghiệm kia là $E - e^{-ax} = -H(-x)e^{-ax}$. Nghiệm thứ nhất ôn hòa khi và chỉ khi $a \ge 0$ và nghiệm thứ hai ôn hòa khi và chỉ khi $a \le 0$.
:::

::: solution exr:pfs-third-order
Từ $-i\omega + (ik)^3 = 0$ ta được $\omega = -k^3$. Tốc độ pha là $-k^2$ và vận tốc nhóm là $-3k^2$. Mọi bó sóng đều đi sang trái, và sóng ngắn đi nhanh hơn.
:::

::: solution exr:pfs-heat-semigroup
Theo @thm:ftr-gaussian, $\hat K_t(\xi) = e^{-4\pi^2 t|\xi|^2}$. Tại $\xi = 0$, đây là $\int K_t \, dx = 1$. Biến đổi của $K_s * K_t$ là $\hat K_s \hat K_t = e^{-4\pi^2(s + t)|\xi|^2} = \hat K_{s+t}$ (@thm:ftr-convolution). Cả hai hàm khả tích và liên tục, nên chúng bằng nhau theo công thức nghịch đảo.
:::

::: solution exr:pfs-exponential
Với $E = -\frac{1}{2a} e^{-a|x|}$, ta có $E' = \frac12 e^{-a|x|}$ khi $x > 0$ và $E' = -\frac12 e^{-a|x|}$ khi $x < 0$. Bước nhảy của $E'$ tại $0$ bằng $1$, nên $E'' = \delta - \frac a2 e^{-a|x|} = \delta + a^2 E$. Nghiệm kia là $H(x) \frac{\sinh ax}{a}$, với giá trị $0$ và độ dốc $1$ tại $0+$. Nghiệm thứ hai trừ nghiệm thứ nhất bằng $\frac{e^{ax}}{2a}$ ở cả hai phía của $0$. Hàm này là nghiệm của $u'' = a^2 u$.

Không có nghiệm nào khác dần tới $0$ ở cả hai đầu, vì $c_1 e^{ax} + c_2 e^{-ax}$ chỉ như vậy khi $c_1 = c_2 = 0$.
:::

::: solution exr:pfs-heat-proof
Cho $\varphi \in C_c^\infty(\mathbb{R}^n \times \mathbb{R})$ và cho $\hat\varphi(\xi, t)$ là biến đổi của nó theo $x$. Hàm này giảm nhanh hơn mỗi lũy thừa của $|\xi|$, đều theo $t$, cùng với đạo hàm của nó theo $t$. Ta viết $\varphi$ bằng công thức nghịch đảo và dùng $\hat K_t(-\xi) = \hat K_t(\xi)$. Điều này cho $\int K_t(x) \varphi(x, t) \, dx = \int e^{-4\pi^2 t|\xi|^2} \hat\varphi(\xi, t) \, d\xi$ với $t > 0$. Hàm $-\varphi_t - \Delta\varphi$ có biến đổi $-\hat\varphi_t + 4\pi^2|\xi|^2 \hat\varphi$. Theo định lý Fubini
$$ \langle E, -\varphi_t - \Delta\varphi \rangle = \int_{\mathbb{R}^n} \int_0^\infty e^{-4\pi^2 t|\xi|^2} \big( -\hat\varphi_t + 4\pi^2|\xi|^2 \hat\varphi \big) \, dt \, d\xi . $$
Hàm dưới dấu tích phân bên trong là $-\frac{\partial}{\partial t} \big( e^{-4\pi^2 t|\xi|^2} \hat\varphi \big)$, và $\hat\varphi = 0$ khi $t$ lớn. Vậy tích phân bên trong là $\hat\varphi(\xi, 0)$, và kết quả là $\int \hat\varphi(\xi, 0) \, d\xi = \varphi(0, 0)$.
:::

::: solution exr:pfs-complex
Hàm $E$ khả tích địa phương, vì $|E| = \frac{1}{2\pi r}$. Cho $\varphi$ là một hàm thử. Chuyển vị của $L = \partial_x + i\partial_y$ là $-L$. Trong tọa độ cực, $x + iy = re^{i\theta}$ và $L = e^{i\theta} \big( \partial_r + \frac ir \partial_\theta \big)$. Vậy
$$ \langle LE, \varphi \rangle = -\lim_{\varepsilon \to 0} \int_\varepsilon^\infty \int_0^{2\pi} \frac{e^{-i\theta}}{2\pi r} \, e^{i\theta} \Big( \varphi_r + \frac ir \varphi_\theta \Big) r \, d\theta \, dr . $$
Tích phân của $\varphi_\theta$ trên một đường tròn bằng $0$. Tích phân của $\varphi_r$ trên $r > \varepsilon$ là $-\varphi$ tại bán kính $\varepsilon$. Vậy ta được trung bình của $\varphi$ trên đường tròn bán kính $\varepsilon$, và trung bình này dần tới $\varphi(0)$.
:::

::: solution exr:pfs-difference
1. Ta có $P(\partial)(E_1 - E_2) = \delta - \delta = 0$, và $P(\partial)(E + u) = \delta$ nếu $P(\partial)u = 0$. Hàm $xH(x)$ là một nghiệm cơ bản của $\frac{d^2}{dx^2}$, vì đạo hàm của nó là $H$. Một phân bố với $u'' = 0$ có dạng $a + bx$. Vậy mọi nghiệm cơ bản đều có dạng $xH(x) + a + bx$, và $\frac12|x|$ là nghiệm với $a = 0$, $b = -\frac12$.
2. Cho $D$ là hiệu của hai nghiệm cơ bản tiến ôn hòa. Khi đó $(2\pi i\tau + 4\pi^2|\xi|^2)\hat D = 0$. Thừa số này trơn và chỉ triệt tiêu tại $(0, 0)$. Một hàm thử $\chi$ có giá tránh $(0, 0)$ bằng thừa số này nhân với một hàm thử khác, nên $\hat D(\chi) = 0$. Vậy giá của $\hat D$ là tập rỗng hoặc là gốc tọa độ. Theo @prop:lcvx-point-support, $\hat D$ là một tổng hữu hạn các đạo hàm của $\delta$, và $D$ là một đa thức. Vì $D = 0$ khi $t < 0$, nó là đa thức không.
:::

::: solution exr:pfs-tensor
Hàm $E_1(x)E_2(y)$ khả tích địa phương. Với một hàm thử $\varphi(x, y)$ và $x$ cố định, hàm $y \mapsto P_1(-\partial_x)\varphi(x, y)$ là một hàm thử. Vậy
$$ \int E_1(x) \int E_2(y) \, P_2(-\partial_y) P_1(-\partial_x) \varphi(x, y) \, dy \, dx = \int E_1(x) \, (P_1(-\partial_x)\varphi)(x, 0) \, dx = \varphi(0, 0) . $$
Với $\partial_x\partial_y$, ta được $H(x)H(y)$, hàm chỉ thị của một góc phần tư.
:::

::: solution exr:pfs-laplace-proof
Cho $n \ge 3$ và cho $\varphi$ là một hàm thử. Với $t > 0$, đặt $m(t) = \int K_t\varphi \, dx$, là giá trị của $K_t * \varphi$ tại $0$ (vì $K_t$ chẵn). Theo @thm:pht-cauchy, $m(t) \to \varphi(0)$ khi $t \to 0$. Vì $K_t \le (4\pi t)^{-n/2}$, ta cũng có $m(t) \to 0$ khi $t \to \infty$. Vì $\partial_t K_t = \Delta K_t$, hai lần tích phân từng phần cho $m'(t) = \int K_t \, \Delta\varphi \, dx$.

Theo phần 1 và định lý Tonelli, $\int_0^\infty \int K_t|\Delta\varphi| \, dx \, dt = \int \Phi|\Delta\varphi| \, dx$. Số này hữu hạn, vì $\Phi$ khả tích địa phương. Vậy theo định lý Fubini
$$ \langle -\Delta\Phi, \varphi \rangle = -\int \Phi \, \Delta\varphi \, dx = -\int_0^\infty m'(t) \, dt = \varphi(0) . $$
:::

::: solution exr:pfs-bilaplacian
Với $r = |x| > 0$ trong $\mathbb{R}^n$, ta có $\Delta r^p = p(p + n - 2) r^{p - 2}$. Khi $n = 3$, điều này cho $\Delta r = \frac2r$. Đẳng thức này cũng đúng theo nghĩa phân bố. Với một hàm thử $\varphi$, ta áp dụng công thức Green cho $\int_{|x| > \varepsilon} r\Delta\varphi \, dx$. Các số hạng trên mặt cầu $|x| = \varepsilon$ chứa $r$ và $\partial_r r = 1$, và diện tích là $4\pi\varepsilon^2$, nên chúng dần tới $0$. Vậy $\Delta^2\big( -\frac{r}{8\pi} \big) = -\Delta \frac{1}{4\pi r} = -\Delta\Phi = \delta$.

Khi $n = 5$, ta có $\Delta r^{-1} = -2r^{-3}$, cũng không có số hạng tại $0$, vì các số hạng trên mặt cầu có độ lớn cỡ $\varepsilon^4 \cdot \varepsilon^{-2}$. Theo @eq:pfs-laplace, $\Phi = \frac{\Gamma(3/2)}{4\pi^{5/2}} r^{-3} = \frac{1}{8\pi^2} r^{-3}$. Vậy $\Delta^2(cr^{-1}) = -2c\Delta r^{-3} = 16\pi^2 c \, \delta$ và $c = \frac{1}{16\pi^2}$.
:::

::: solution exr:pfs-three-weights
1. Đặt $D = (\lambda_0 - \lambda_1)(\lambda_0 - \lambda_2)(\lambda_1 - \lambda_2)$. Khi đó $a_0 = \frac{\lambda_1 - \lambda_2}{D}$, $a_1 = -\frac{\lambda_0 - \lambda_2}{D}$ và $a_2 = \frac{\lambda_0 - \lambda_1}{D}$. Các tử số có tổng bằng $0$. Với các thừa số $\lambda_j$, tổng là $\lambda_0\lambda_1 - \lambda_0\lambda_2 - \lambda_1\lambda_0 + \lambda_1\lambda_2 + \lambda_2\lambda_0 - \lambda_2\lambda_1 = 0$. Với các thừa số $\lambda_j^2$, tổng là $\lambda_0^2(\lambda_1 - \lambda_2) - \lambda_1^2(\lambda_0 - \lambda_2) + \lambda_2^2(\lambda_0 - \lambda_1)$, đúng bằng $D$ khi ta khai triển $D$. Mỗi $\lambda_j$ là một nghiệm của $\lambda^3 = \sigma_1\lambda^2 - \sigma_2\lambda + \sigma_3$ với $\sigma_1 = \lambda_0 + \lambda_1 + \lambda_2$ và các tổng đối xứng còn lại $\sigma_2$, $\sigma_3$. Ta nhân với $a_j$ rồi cộng lại. Ba tổng đầu cho $\sigma_1$.
2. Với $s = 2\pi i\xi + \lambda$, thương là $\frac{(2\lambda - s)^2}{s^2} = 1 - \frac{4\lambda}{s} + \frac{4\lambda^2}{s^2}$. Các hàm $\frac1s$ và $\frac{1}{s^2}$ là biến đổi của $H(x)e^{-\lambda x}$ và $xH(x)e^{-\lambda x}$. Vậy $e^{\lambda x}T = \delta - 4\lambda H(x) + 4\lambda^2 xH(x)$. Các trọng số giữ lại $4xH(x)$, và $P_2(2) = 4$. Vậy $E = xH(x)$.
:::

::: solution exr:pfs-plane-wave
Mật độ của $W_t$ chỉ phụ thuộc vào $|x|$, nên ta có thể lấy $\xi = (|\xi|, 0)$. Cho $|x_1| < t$ và $b = \sqrt{t^2 - x_1^2}$. Khi đó
$$ \int_{-b}^b \frac{dx_2}{2\pi\sqrt{b^2 - x_2^2}} = \frac{1}{2\pi} \Big[ \arcsin\frac{x_2}{b} \Big]_{-b}^b = \frac12 . $$
Vậy biến đổi là $\frac12 \int_{-t}^t e^{-2\pi i x_1|\xi|} \, dx_1 = S_t(\xi)$ theo Bước 1 của chứng minh, và khối lượng là $S_t(0) = t$.

Nghiệm có $\hat u = \partial_t S_t \, \hat g + S_t \, \hat h$ (@thm:fpde-wave). Vậy
$$ u(x, t) = \frac{\partial}{\partial t} \int_{|y| < t} \frac{g(x - y)}{2\pi\sqrt{t^2 - |y|^2}} \, dy + \int_{|y| < t} \frac{h(x - y)}{2\pi\sqrt{t^2 - |y|^2}} \, dy , $$
chính là công thức Poisson @eq:pwv-poisson.
:::

::: solution exr:pfs-liouville
1. Ta có $P(2\pi i\xi)\hat u = 0$. Nếu $\chi \in C_c^\infty(\mathbb{R}^n \setminus \{ 0 \})$ thì $\chi/P(2\pi i\xi)$ cũng là một hàm thử, nên $\hat u(\chi) = 0$. Vậy giá của $\hat u$ là tập rỗng hoặc là $\{ 0 \}$, và $\hat u$ là một tổng hữu hạn các đạo hàm của $\delta$ (@prop:lcvx-point-support). Biến đổi ngược của một tổng như vậy là một đa thức.
2. Hàm $u$ ôn hòa nhờ chặn của nó, và ký hiệu $-4\pi^2|\xi|^2$ chỉ triệt tiêu tại $0$. Vậy $u$ là một đa thức, $u = \sum_j u_j$ với $u_j$ thuần nhất bậc $j$. Với $x$ cố định, đa thức $u(rx) = \sum_j r^j u_j(x)$ theo $r$ không vượt quá $C(1 + r|x|)^N$. Vậy $u_j(x) = 0$ khi $j > N$.

Phần 1 cũng áp dụng cho toán tử nhiệt. Một nghiệm ôn hòa của $u_t = \Delta u$ trên toàn bộ $\mathbb{R}^n \times \mathbb{R}$ là một đa thức, chẳng hạn $|x|^2 + 2nt$.
:::

::: solution exr:pfs-malgrange1956
1. Cho $p(z) = \sum_q c_q z^q$ với $c_m = a$, và $p^*(z) = z^m \, \overline{p(1/\bar z)} = \sum_q \overline{c_q} z^{m - q}$. Đây là một đa thức với $p^*(0) = \bar a$, và $|p^*| = |p|$ khi $|z| = 1$. Theo tính chất giá trị trung bình, $\bar aF(0) = \frac{1}{2\pi} \int p^*(e^{i\theta})F(e^{i\theta}) \, d\theta$. Lấy môđun.
2. Hệ số của $z^m$ trong $p$ là $P_m(\eta)$, và $F(0) = \hat\varphi(\xi)$. Tích $p(z)F(z)$ là biến đổi của $e^{-z\eta \cdot x} P(\partial)\varphi$ tại $\xi$, nhờ một phép tích phân từng phần. Vậy $|P_m(\eta)\hat\varphi(\xi)|$ không vượt quá trung bình theo $\theta$ của môđun các biến đổi này với $z = e^{i\theta}$. Ta lấy chuẩn trong $L^2$ theo $\xi$, dùng bất đẳng thức Minkowski cho tích phân và định lý Plancherel, và chú ý rằng $|e^{-z\eta \cdot x}| \le e^{|\eta|R}$ khi $|x| \le R$ và $|z| = 1$.
3. Toán tử $P(-\partial)$ có phần bậc cao nhất $(-1)^m P_m$. Vậy $\lVert\varphi\rVert \le C\lVert P(-\partial)\varphi \rVert$ với mọi $\varphi \in C_c^\infty(U)$. Trên không gian con gồm mọi $P(-\partial)\varphi$ trong $L^2(U)$, ánh xạ $P(-\partial)\varphi \mapsto \int f\varphi \, dx$ xác định tốt, tuyến tính, và bị chặn bởi $C\lVert f \rVert$. Theo định lý Hahn-Banach và định lý Riesz, có một $u \in L^2(U)$ sao cho $\int u \, P(-\partial)\varphi \, dx = \int f\varphi \, dx$ với mọi $\varphi$. Đây là $P(\partial)u = f$.
:::

::: solution exr:pfs-lewy1957
1. Theo định lý Green, $\int_{|z| = r} u \, dz = i \int_{|z| < r} (u_x + iu_y) \, dx \, dy$. Đạo hàm theo $r$ là $i \int_0^{2\pi} (u_x + iu_y) \, r \, d\theta = i \int_0^{2\pi} (\psi' + 2izu_t) \, r \, d\theta = 2\pi ir\psi' - 2r \int_0^{2\pi} zu_t \, d\theta$. Trên đường tròn, $dz = iz \, d\theta$, nên tích phân cuối là $-iV_t$. Đạo hàm theo $r$ là $2\pi ir\psi' + 2irV_t$. Ta chia cho $\frac{ds}{dr} = 2r$.
2. Đặt $U = V + \pi\psi$. Theo phần 1, $U_s = i(\pi\psi' + V_t) = iU_t$, tức là $U_t + iU_s = 0$. Đây là phương trình Cauchy-Riemann với $t + is$. Khi $s \to 0$, $V \to 0$ và $U \to \pi\psi$, là hàm thực. Theo nguyên lý phản xạ Schwarz, $U$ thác triển thành một hàm chỉnh hình gần $0$, và $\pi\psi$ là thu hẹp của nó lên trục thực.
3. Lấy $f = \psi'(t)$ với $\psi'(t) = e^{-1/t}$ khi $t > 0$ và $0$ khi $t \le 0$. Hàm này trơn và thực. Mọi đạo hàm tại $0$ bằng $0$, nhưng $\psi'$ không đồng nhất bằng $0$ gần $0$. Vậy $\psi$ không giải tích gần $0$, và không có nghiệm $u$ nào.
:::

::: solution exr:pfs-period
1. Các sai số lớn nhất nằm ở hai đầu của chu kỳ.

   | $\ell$ | $8$ | $12$ | $16$ | $20$ |
   | --- | --- | --- | --- | --- |
   | sai số | $1.8 \cdot 10^{-2}$ | $3.3 \cdot 10^{-4}$ | $1.2 \cdot 10^{-6}$ | $9.2 \cdot 10^{-10}$ |

   Công thức @eq:pfs-period-error cho đúng các chữ số này.
2. Sai số là $2.5 \cdot 10^{-6}$. Nó đến từ hai bản tịnh tiến gần nhất, có tâm $\pm 8$, và $\frac{2}{\sqrt5} e^{-64/5}$ là số này.
3. Ta cần $\frac{1}{\sqrt{17}} e^{-\ell^2/68} < 10^{-6}$, tức là $\ell > 29.04$. Với $\ell = 30$, chương trình cho $4.3 \cdot 10^{-7}$.
:::

::: solution exr:pfs-lean
Các hiệu khác $0$ theo `sub_ne_zero`, và khi đó tổng là một đồng nhất thức của các đa thức.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

example (x y z : ℝ) (hxy : x ≠ y) (hxz : x ≠ z) (hyz : y ≠ z) :
    1 / ((x - y) * (x - z)) + 1 / ((y - x) * (y - z))
      + 1 / ((z - x) * (z - y)) = 0 := by
  have h1 := sub_ne_zero.mpr hxy
  have h2 := sub_ne_zero.mpr hxz
  have h3 := sub_ne_zero.mpr hyz
  have h4 := sub_ne_zero.mpr hxy.symm
  have h5 := sub_ne_zero.mpr hxz.symm
  have h6 := sub_ne_zero.mpr hyz.symm
  field_simp
  ring
```
:::
