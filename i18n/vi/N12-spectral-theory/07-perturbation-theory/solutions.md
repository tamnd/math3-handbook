---
title: "Lời giải"
source: content/N12-spectral-theory/07-perturbation-theory/solutions.md
source_hash: "9bad8e29"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:krel-opening
1. Theo tọa độ cực, $\lVert \psi \rVert^2 = 4\pi \int_0^\infty r^2 e^{-r} \, dr = 8\pi$. Hàm $\frac1r \psi$ thuộc $L^2$, vì $4\pi \int_0^\infty r^{-2} e^{-r} r^2 \, dr = 4\pi$. Vậy $\Delta \psi = (\frac14 - \frac1r) \psi \in L^2$, và $(1 + 4\pi^2 |\xi|^2) \hat\psi \in L^2$ theo định lý Plancherel, tức là $\psi \in H^2(\mathbb{R}^3)$. Có, $\psi / |x| \in L^2$, với chuẩn $2\sqrt\pi$.
2. $\frac{2}{\sqrt\pi \, s} = \frac{3}{2s^2}$ cho $s = \frac{3\sqrt\pi}{4} \approx 1.33$. Tỉ số là $\frac{2}{\sqrt\pi \, s} \cdot \frac{2s^2}{3} = \frac{4s}{3\sqrt\pi}$, dần tới $0$ khi $s \to 0$.
:::

::: answer chk:krel-relative
1. $B (A - i\mu)^{-1} = \lambda f(A)$ với $f(t) = t/(t - i\mu)$, nên $c(\mu) = \lambda \sup_{t \in \sigma(A)} |t| / \sqrt{t^2 + \mu^2}$ theo @prop:ston-calculus-rules. Vì $A$ không bị chặn, $\sigma(A)$ không bị chặn, và cận trên đúng là $1$. Vậy $c(\mu) = \lambda$ với mọi $\mu$, và cận tương đối là $\lambda$ theo phần 3 của @prop:krel-relative-resolvent.
2. $B (A - i\mu)^{-1}$ là phép nhân với $|t|^{1/2} / (t - i\mu)$, có chuẩn $\sup_t (|t| / (t^2 + \mu^2))^{1/2}$. Hàm $s / (s^2 + \mu^2)$ của $s = |t|$ đạt giá trị lớn nhất $1/(2|\mu|)$ tại $s = |\mu|$. Vậy $c(\mu) = (2|\mu|)^{-1/2}$, dần tới $0$.
:::

::: answer chk:krel-kato-rellich
1. $\lVert V_1 \rVert_2^2 = 4\pi \int_0^R r^{-2} r^2 \, dr = 4\pi R$, nên $\lVert V_1 \rVert_2 = 2\sqrt{\pi R}$, và $\lVert V_2 \rVert_\infty = 1/R$.
2. $\lVert B x \rVert \le 0 \cdot \lVert A x \rVert + \lVert B \rVert \lVert x \rVert$, nên $a = 0$ và $b = \lVert B \rVert$. Phần 3 cho $A + B \ge m - \lVert B \rVert$, chính là cận sơ cấp.
:::

::: answer chk:krel-klmn
1. Với $u \in H^1(\mathbb{R})$ và $\varepsilon = 1/|\alpha|$, $q_\alpha(u) \ge \lVert u' \rVert^2 - |\alpha| \big( \varepsilon \lVert u' \rVert^2 + \frac{1}{4\varepsilon} \lVert u \rVert^2 \big) = -\frac{\alpha^2}{4} \lVert u \rVert^2$. Mọi $\varepsilon < 1/|\alpha|$ cho cận theo dạng với $a = |\alpha| \varepsilon < 1$, nên định lý KLMN áp dụng được, và $\langle u, H_\alpha u \rangle = q_\alpha(u) \ge -\frac{\alpha^2}{4} \lVert u \rVert^2$ với $u \in D(H_\alpha)$. Theo @ex:krel-delta-bound-state, cận này đạt được.
2. Trong $\mathbb{R}^5$, hằng số của @eq:krel-hardy là $\frac{4}{9}$, nên $|\beta(u)| \le \frac{4|c|}{9} \lVert \nabla u \rVert^2$. Định lý KLMN áp dụng được với $|c| < \frac94$.
:::

::: answer chk:krel-riesz
1. $R(z) = \operatorname{diag}((z - 1)^{-1}, (z - 2)^{-1}, (z - 5)^{-1})$. Các điểm $1$ và $2$ nằm bên trong $\Gamma$ còn $5$ nằm bên ngoài, nên $P_\Gamma = \operatorname{diag}(1, 1, 0)$.
2. $A_n$ tự liên hợp trên $D(A)$ theo @thm:krel-kato-rellich. Với $y \in \mathcal{H}$, đặt $x = (A - i)^{-1} y$. Khi đó $(A_n - i) x = y + \frac1n K x$, nên $(A_n - i)^{-1} y - (A - i)^{-1} y = -\frac1n (A_n - i)^{-1} K (A - i)^{-1} y$. Cả hai giải thức có chuẩn không quá $1$, và điều này cho cận cần tìm.
:::

::: answer chk:krel-analytic
1. Ở đây $\lambda_0 = 0$, $\psi_0 = e_1$, $\lambda_1 = 1$, $\psi_1 = e_2$ và $B e_1 = e_2$. Vậy $E_1 = \langle e_1, B e_1 \rangle = 0$ và $E_2 = -|\langle e_2, B e_1 \rangle|^2 / 1 = -1$. Trị riêng chính xác là $\frac12 (1 - \sqrt{1 + 4\beta^2}) = \frac12 (1 - 1 - 2\beta^2 + 2\beta^4 - \cdots) = -\beta^2 + \beta^4 - \cdots$, có cùng các số hạng đầu tiên.
2. Bán kính là $\gamma$, nên chuỗi hội tụ với $\beta$ thực mà $|\beta| < \gamma$ và phân kỳ với $|\beta| > \gamma$. Tại $\beta = \pm\gamma$ chuỗi vẫn hội tụ, vì chuỗi nhị thức của $(1 + x)^{1/2}$ hội tụ với $|x| = 1$.
:::

::: answer chk:krel-anharmonic
1. $\langle g_0, H_{osc} g_0 \rangle = \lVert g_0' \rVert^2 + \lVert x g_0 \rVert^2 = \frac12 + \frac12 = 1$, nên năng lượng là $1 + \beta \langle g_0, x^4 g_0 \rangle = 1 + \frac34 \beta$. Đó là tổng riêng bậc $1$, và nó là một cận trên của $E(\beta)$, phù hợp với $E_2 < 0$.
2. Các số hạng là $0.075$, $0.0131$, $0.00520$, $0.00302$ và $0.00224$, nên số hạng nhỏ nhất với $k \le 5$ là số hạng cuối, tại $k = 5$. Tỉ số của hai số hạng liên tiếp vào khoảng $\frac32 k \beta$, lớn hơn $1$ với $k > 2/(3\beta) \approx 6.7$. Với @alg:krel-bender-wu, các số hạng là $0.00200$ tại $k = 6$ và $0.00208$ tại $k = 7$, rồi chúng tăng từ đó.
:::

::: answer chk:krel-convergence
1. $R_n(i) = (i - n)^{-1} I$ có chuẩn $(1 + n^2)^{-1/2} \to 0$. Một giải thức $(i - A)^{-1}$ là đơn ánh, vì nó là nghịch đảo của $i - A$, nên nó không bằng $0$ trên $\mathcal{H} \ne \{ 0 \}$.
2. Với $L \ge 1$, giá của $\varphi$ là một tập con compact của $(-L, L)$, nên $\varphi \in D(H_L)$ và $H_L \varphi = -\varphi'' = A \varphi$. Với $L$ nhỏ hơn, điều này chỉ đúng nếu giá của $\varphi$ đã nằm trong $(-L, L)$.
:::

::: solution exr:krel-bounded
$D(A) \subset \mathcal{H} = D(B)$ và $\lVert B x \rVert \le 0 \cdot \lVert A x \rVert + \lVert B \rVert \lVert x \rVert$, nên mọi $a > 0$, và cả $a = 0$, đều dùng được, và cận tương đối là $0$. Nếu $A$ bị chặn với $D(A) = \mathcal{H}$ thì @eq:krel-relative cho $\lVert B x \rVert \le (a \lVert A \rVert + b) \lVert x \rVert$ trên $\mathcal{H}$, nên $B$ bị chặn.
:::

::: solution exr:krel-derivative
Với $u \in H^2(\mathbb{R})$, $\widehat{u'} = 2\pi i \xi \hat u$ và $\widehat{u''} = -4\pi^2 \xi^2 \hat u$. Với $t \ge 0$, $t \le \varepsilon t^2 + \frac{1}{4\varepsilon}$, vì hiệu của hai vế là $(\sqrt\varepsilon \, t - \frac{1}{2\sqrt\varepsilon})^2$. Với $t = 2\pi |\xi|$, ta được $|2\pi \xi \hat u| \le \varepsilon \, 4\pi^2 \xi^2 |\hat u| + \frac{1}{4\varepsilon} |\hat u|$ theo từng điểm. Lấy chuẩn $L^2$, dùng bất đẳng thức tam giác và định lý Plancherel: $\lVert u' \rVert \le \varepsilon \lVert u'' \rVert + \frac{1}{4\varepsilon} \lVert u \rVert$. Vì $\varepsilon$ tùy ý, cận tương đối là $0$.

Với $u_\lambda(x) = u(\lambda x)$, $\lVert u_\lambda^{(j)} \rVert = \lambda^{j - 1/2} \lVert u^{(j)} \rVert$. Nếu $\lVert u' \rVert \le a \lVert u'' \rVert$ đúng với mọi $u \in H^2$ thì $\lambda^{1/2} \lVert u' \rVert \le a \lambda^{3/2} \lVert u'' \rVert$, tức là $\lVert u' \rVert \le a \lambda \lVert u'' \rVert$ với mọi $\lambda > 0$. Khi $\lambda \to 0$, điều này cho $u' = 0$ với mọi $u \in H^2$, và đó là điều sai.
:::

::: solution exr:krel-riesz-matrix
$$ R(z) = (z - A)^{-1} = \begin{pmatrix} \frac{1}{z - 1} & \frac{1}{(z - 1)(z - 2)} \\ 0 & \frac{1}{z - 2} \end{pmatrix} . $$
Bên trong $|z - 1| = \frac12$, cực điểm duy nhất là $z = 1$. Các thặng dư tại đó là $1$, $\frac{1}{1 - 2} = -1$ và $0$, nên
$$ P_\Gamma = \begin{pmatrix} 1 & -1 \\ 0 & 0 \end{pmatrix} . $$
Nhân trực tiếp cho $P_\Gamma^2 = P_\Gamma$. $P_\Gamma^* = \begin{pmatrix} 1 & 0 \\ -1 & 0 \end{pmatrix} \ne P_\Gamma$, nên phép chiếu này không trực giao. Ảnh của nó sinh bởi $e_1$, và $A e_1 = e_1$. Hạt nhân của nó sinh bởi $(1, 1)$, và $A (1, 1) = (2, 2)$. Đó là các không gian riêng của $1$ và $2$, và chúng không trực giao với nhau.
:::

::: solution exr:krel-linear-series
Ở đây $\lambda_k = 2k + 1$ và $\psi_k = g_k$. Vì $\langle g_{n-1}, x g_n \rangle = \sqrt{n/2}$ và $x$ là ma trận ba đường chéo, $x g_0 = \frac{1}{\sqrt2} g_1$. Vậy $E_1 = \langle g_0, x g_0 \rangle = 0$, và chỉ $k = 1$ đóng góp vào @eq:krel-second-order:
$$ E_2 = - \frac{|\langle g_1, x g_0 \rangle|^2}{\lambda_1 - \lambda_0} = - \frac{1/2}{2} = - \frac14 . $$
:::

::: solution exr:krel-relative-resolvent
Cho $|\mu'| \ge |\mu| > 0$. Toán tử $(A - i\mu)(A - i\mu')^{-1}$ là $f(A)$ với $f(t) = (t - i\mu)/(t - i\mu')$, và $|f(t)|^2 = (t^2 + \mu^2)/(t^2 + \mu'^2) \le 1$. Vậy chuẩn của nó không quá $1$ theo @prop:ston-calculus-rules. Vì
$$ B (A - i\mu')^{-1} = B (A - i\mu)^{-1} \cdot (A - i\mu)(A - i\mu')^{-1} , $$
$c(\mu') \le c(\mu)$. Với $\mu' = -\mu$, $|f| = 1$, nên $c(\mu) = c(-\mu)$, và $c$ là một hàm không tăng của $|\mu|$.

Đặt $c_\infty = \lim_{|\mu| \to \infty} c(\mu)$, giới hạn này tồn tại vì $c$ không tăng, và gọi $a_0$ là cận tương đối. Nếu $B$ không là $A$-bị chặn thì $c(\mu) = \infty$ với mọi $\mu$ theo phần 2, và cả hai vế là $\infty$. Nếu $B$ là $A$-bị chặn, phần 1 cho $c(\mu) \le a + b/|\mu|$ với mọi cặp $(a, b)$ chấp nhận được, nên $c_\infty \le a$, và $c_\infty \le a_0$. Phần 2 cho thấy mỗi $c(\mu)$ là một $a$ chấp nhận được, nên $a_0 \le c(\mu)$ với mọi $\mu$, và $a_0 \le c_\infty$.
:::

::: solution exr:krel-sobolev-infinity
Theo tọa độ cực (@thm:cvar-polar), với $r = \gamma s / 2\pi$,
$$ \int_{\mathbb{R}^3} \frac{d\xi}{(4\pi^2 |\xi|^2 + \gamma^2)^2} = 4\pi \int_0^\infty \frac{r^2 \, dr}{(4\pi^2 r^2 + \gamma^2)^2} = \frac{4\pi}{8\pi^3 \gamma} \int_0^\infty \frac{s^2 \, ds}{(1 + s^2)^2} = \frac{1}{2\pi^2 \gamma} \cdot \frac{\pi}{4} = \frac{1}{8\pi\gamma} . $$
Tích phân cuối là $\frac{\pi}{4}$, nhờ $s = \tan\theta$. Với $u \in H^2(\mathbb{R}^3)$, bất đẳng thức Cauchy-Schwarz và định lý Plancherel cho
$$ \lVert \hat u \rVert_1 = \int \frac{(4\pi^2 |\xi|^2 + \gamma^2) |\hat u|}{4\pi^2 |\xi|^2 + \gamma^2} \, d\xi \le \frac{\lVert \Delta u \rVert + \gamma^2 \lVert u \rVert}{\sqrt{8\pi\gamma}} . $$
Vậy $\hat u \in L^1$, và theo @thm:ftr-inversion, $u$ bằng hầu khắp nơi hàm liên tục bị chặn $\int \hat u(\xi) e^{2\pi i x \xi} \, d\xi$, với $\lVert u \rVert_\infty \le \lVert \hat u \rVert_1$. Chọn $\gamma = 1/(8\pi a^2)$, để $(8\pi\gamma)^{-1/2} = a$. Khi đó $\gamma^{3/2} (8\pi)^{-1/2} = (8\pi)^{-2} a^{-3} = \frac{1}{64\pi^2 a^3}$, chính là @eq:krel-sobolev-infinity.
:::

::: solution exr:krel-delta
*Dạng.* Theo cận ở trước @prop:krel-delta, $\beta(u) = \alpha |u(0)|^2$ thỏa @eq:krel-form-bound với $a = |\alpha| \varepsilon$ và $b = |\alpha| / 4\varepsilon$, với mọi $\varepsilon > 0$. Lấy $\varepsilon < 1/|\alpha|$. Dạng $\lVert u' \rVert^2$ trên $H^1(\mathbb{R})$ là dạng đóng của $-\frac{d^2}{dx^2}$, như đã chứng minh ở sau @thm:krel-klmn với $n = 1$. Vậy $q_\alpha$ đóng và bị chặn dưới theo @thm:krel-klmn.

*Toán tử.* Cho $u \in D(H_\alpha)$ và $f = H_\alpha u$, nên $\int \bar v' u' + \alpha \bar v(0) u(0) = \int \bar v f$ với mọi $v \in H^1(\mathbb{R})$. Với $v \in C_c^\infty(0, \infty)$, điều này nói rằng $u'' = -f$ theo nghĩa yếu trên $(0, \infty)$, nên $u|_{(0, \infty)} \in H^2(0, \infty)$, và điều tương tự đúng trên $(-\infty, 0)$. Với $v \in H^1(\mathbb{R})$ tổng quát, lấy tích phân từng phần trên mỗi nửa đường thẳng. Các hàm $v$ và $u'$ dần tới $0$ tại $\pm\infty$, vì chúng thuộc $H^1$ của các nửa đường thẳng, nên
$$ \int_{\mathbb{R}} \bar v' u' = -\bar v(0) \big( u'(0+) - u'(0-) \big) - \int_{\mathbb{R} \setminus \{0\}} \bar v u'' . $$
Với $u'' = -f$ ngoài $0$, đẳng thức trở thành $\bar v(0) \big( \alpha u(0) - u'(0+) + u'(0-) \big) = 0$ với mọi $v$, chính là điều kiện bước nhảy. Ngược lại, nếu $u$ có các tính chất này thì cùng phép tính đó cho $q_\alpha(v, u) = \langle v, -u'' \rangle$ với mọi $v \in H^1$, nên $u \in D(H_\alpha)$ và $H_\alpha u = -u''$ ngoài $0$, theo @thm:qfrm-representation.

*Các trị riêng âm.* Cho $H_\alpha u = -\kappa^2 u$ với $\kappa > 0$ và $u \ne 0$. Ngoài $0$, $u'' = \kappa^2 u$, và các nghiệm thuộc $L^2$ là $c_+ e^{-\kappa x}$ với $x > 0$ và $c_- e^{\kappa x}$ với $x < 0$. Vì $u \in H^1$ liên tục, $c_+ = c_- = c \ne 0$, và điều kiện bước nhảy cho $-2\kappa c = \alpha c$. Vậy $\alpha < 0$ và $\kappa = -\alpha/2$: trị riêng âm duy nhất là $-\frac{\alpha^2}{4}$, với hàm riêng của @ex:krel-delta-bound-state, và nó là đơn. Với $\alpha \ge 0$, $\langle u, H_\alpha u \rangle = q_\alpha(u) \ge 0$, nên $H_\alpha \ge 0$.
:::

::: solution exr:krel-hellmann-feynman
Cho $\beta, \beta_0 \in U$ thực, và viết $\psi = \psi(\beta)$ và $\psi_0 = \psi(\beta_0)$. Cả hai thuộc $D(A)$. Vì $A + \beta_0 B$ tự liên hợp và $E(\beta_0)$ thực,
$$ E(\beta) \langle \psi_0, \psi \rangle = \langle \psi_0, (A + \beta_0 B) \psi \rangle + (\beta - \beta_0) \langle \psi_0, B \psi \rangle = E(\beta_0) \langle \psi_0, \psi \rangle + (\beta - \beta_0) \langle \psi_0, B \psi \rangle . $$
Chia cho $\beta - \beta_0$:
$$ \frac{E(\beta) - E(\beta_0)}{\beta - \beta_0} \langle \psi_0, \psi \rangle = \langle \psi_0, B \psi \rangle . $$
Khi $\beta \to \beta_0$, $\psi \to \psi_0$ trong $\mathcal{H}$. Theo nhận xét ở sau @thm:krel-rellich, $\psi \to \psi_0$ theo chuẩn đồ thị của $A + \beta_0 B$, tương đương với chuẩn đồ thị của $A$, nên $B \psi \to B \psi_0$ theo @eq:krel-relative. Giới hạn là $E'(\beta_0) \lVert \psi_0 \rVert^2 = \langle \psi_0, B \psi_0 \rangle$.
:::

::: solution exr:krel-strong-functions
Đặt $\dot{\mathbb{R}} = \mathbb{R} \cup \{ \infty \}$, và gọi $\mathcal{A}$ là tập các $f \in C(\dot{\mathbb{R}})$, tức là các hàm $f$ liên tục trên $\mathbb{R}$ có cùng một giới hạn tại $\pm\infty$, sao cho $f(A_n) x \to f(A) x$ với mọi $x$. Ta dùng $\lVert f(A) \rVert \le \sup |f|$ và $(fg)(A) = f(A) g(A)$ với $f, g$ Borel bị chặn (@prop:ston-calculus-rules và @prop:spub-integral).

$\mathcal{A}$ chứa các hằng số và $f_z(t) = (z - t)^{-1}$ với $z \notin \mathbb{R}$, vì $f_z(A_n) = R_n(z)$. Nó là một không gian tuyến tính, và $\overline{f_z} = f_{\bar z}$. Với $f, g \in \mathcal{A}$,
$$ (fg)(A_n) x - (fg)(A) x = f(A_n) \big( g(A_n) x - g(A) x \big) + \big( f(A_n) - f(A) \big) g(A) x \to 0 , $$
vì $\lVert f(A_n) \rVert \le \sup |f|$. Vậy $\mathcal{A}$ là một đại số đóng với phép liên hợp. Nó đóng theo chuẩn đều: nếu $\sup |f_k - f| \to 0$ với $f_k \in \mathcal{A}$ thì $\lVert f(A_n) x - f(A) x \rVert \le 2 \sup |f - f_k| \lVert x \rVert + \lVert f_k(A_n) x - f_k(A) x \rVert$. Hàm $f_i$ tách các điểm của $\dot{\mathbb{R}}$, vì nó là đơn ánh trên $\mathbb{R}$, không bao giờ bằng $0$ ở đó, và bằng $0$ tại $\infty$. $\mathcal{A}$ không triệt tiêu tại điểm nào, vì nó chứa các hằng số. Theo định lý Stone-Weierstrass phức (@thm:sw-complex), $\mathcal{A} = C(\dot{\mathbb{R}})$. Tập này chứa các hàm liên tục triệt tiêu tại vô cực.

Cho $f$ bị chặn và liên tục, và $g_k(t) = g(t/k)$ với $0 \le g \le 1$. Khi đó $f g_k$ và $1 - g_k$ thuộc $C(\dot{\mathbb{R}})$, và
$$ f(A_n) x - f(A) x = \big( (f g_k)(A_n) x - (f g_k)(A) x \big) + f(A_n) (1 - g_k)(A_n) x - f(A) (1 - g_k)(A) x . $$
Theo định lý hội tụ bị trội, $\lVert (1 - g_k)(A) x \rVert^2 = \int |1 - g_k|^2 \, d\mu_x \to 0$. Cho $\varepsilon > 0$, cố định $k$ với $\lVert (1 - g_k)(A) x \rVert < \varepsilon$. Với $n$ lớn, $\lVert (1 - g_k)(A_n) x \rVert < 2\varepsilon$ và ngoặc thứ nhất nhỏ hơn $\varepsilon$. Vậy $\lVert f(A_n) x - f(A) x \rVert \le \varepsilon + 3 \sup |f| \, \varepsilon$ với $n$ lớn.
:::

::: solution exr:krel-bender-wu
Với $\psi = e^{-x^2/2} P$, $\psi'' = e^{-x^2/2} (P'' - 2x P' + (x^2 - 1) P)$, nên $(-\frac{d^2}{dx^2} + x^2 + \beta x^4) \psi = e^{-x^2/2} (L P + P + \beta x^4 P)$. Thay $P = \sum_k \beta^k P_k$ và $E(\beta) = \sum_j E_j \beta^j$ với $E_0 = 1$ vào $H(\beta) \psi = E(\beta) \psi$. Các số hạng bậc $\beta^k$ cho $L P_k + P_k + x^4 P_{k-1} = \sum_{j=0}^{k} E_j P_{k-j}$, và số hạng $j = 0$ triệt tiêu $P_k$. Đó là @eq:krel-bender-wu-recursion, và $L x^{2m} = -2m(2m - 1) x^{2m-2} + 2x \cdot 2m x^{2m-1}$.

*Bậc 1.* $L P_1 = E_1 - x^4$ với $P_1 = c_1 x^2 + c_2 x^4$, và $L P_1 = 8 c_2 x^4 + (4 c_1 - 12 c_2) x^2 - 2 c_1$. Vậy $c_2 = -\frac18$, $c_1 = 3 c_2 = -\frac38$, và $E_1 = -2 c_1 = \frac34$:
$$ P_1 = -\frac38 x^2 - \frac18 x^4 . $$

*Bậc 2.* Vế phải là $E_1 P_1 - x^4 P_1 + E_2 = -\frac{9}{32} x^2 - \frac{3}{32} x^4 + \frac38 x^6 + \frac18 x^8 + E_2$. Từ $m = 4$ trở xuống, $16 c_4 = \frac18$, $12 c_3 - 56 c_4 = \frac38$, $8 c_2 - 30 c_3 = -\frac{3}{32}$ và $4 c_1 - 12 c_2 = -\frac{9}{32}$ cho $c_4 = \frac{1}{128}$, $c_3 = \frac{13}{192}$, $c_2 = \frac{31}{128}$ và $c_1 = \frac{21}{32}$. Vậy $E_2 = -2 c_1 = -\frac{21}{16}$.

*Bậc 3.* Vế phải $E_1 P_2 + E_2 P_1 - x^4 P_2 + E_3$ có $r_0 = 0$ và
$$ r_1 = \tfrac{63}{64} , \quad r_2 = \tfrac{177}{512} , \quad r_3 = -\tfrac{155}{256} , \quad r_4 = -\tfrac{121}{512} , \quad r_5 = -\tfrac{13}{192} , \quad r_6 = -\tfrac{1}{128} . $$
Công thức truy hồi $c_m = (r_m + (2m + 2)(2m + 1) c_{m+1})/(4m)$ cho $c_6 = -\frac{1}{3072}$, $c_5 = -\frac{17}{3072}$, $c_4 = -\frac{47}{1024}$, $c_3 = -\frac{271}{1024}$, $c_2 = -\frac{243}{256}$ và $c_1 = -\frac{333}{128}$. Vậy $E_3 = -2 c_1 = \frac{333}{64}$, như trong @eq:krel-anharmonic-series.
:::

::: solution exr:krel-linear-exact
$x^2 + \beta x = (x + \frac\beta2)^2 - \frac{\beta^2}{4}$. Cho $(W f)(x) = f(x + \frac\beta2)$, một toán tử unita ánh xạ $C_c^\infty(\mathbb{R})$ lên chính nó và giao hoán với $\frac{d}{dx}$. Trên $C_c^\infty$, $W H_{osc} W^{-1} = -\frac{d^2}{dx^2} + (x + \frac\beta2)^2 = H_{osc} + \beta x + \frac{\beta^2}{4}$. Cả hai vế tự liên hợp cốt yếu trên $C_c^\infty$: vế trái vì $W$ đưa lõi $C_c^\infty$ của $H_{osc}$ lên chính nó, vế phải theo phần 2 của @thm:krel-kato-rellich và @ex:krel-oscillator-x. Vậy các bao đóng của chúng trùng nhau, và $H_{osc} + \beta x = W H_{osc} W^{-1} - \frac{\beta^2}{4}$. Các trị riêng là $2n + 1 - \frac{\beta^2}{4}$, với các vectơ riêng $W g_n = g_n(\cdot + \frac\beta2)$. Với $n = 0$, $E(\beta) = 1 - \frac{\beta^2}{4}$: $E_1 = 0$ và $E_2 = -\frac14$ như trong @exr:krel-linear-series, và $E_k = 0$ với $k \ge 3$.
:::

::: solution exr:krel-power
Cho $V = |x|^{-p}$, $V_1 = V \chi_{\{|x| < 1\}}$ và $V_2 = V - V_1$, bị chặn bởi $1$. Theo tọa độ cực, $\lVert V_1 \rVert_2^2 = 4\pi \int_0^1 r^{2 - 2p} \, dr$, hữu hạn đúng khi $p < \frac32$. Với $p \ge \frac32$, không có cách tách nào: nếu $V = W_1 + W_2$ với $\lVert W_2 \rVert_\infty = M$ thì $|W_1| \ge V - M \ge \frac12 V$ trên hình cầu nơi $V \ge 2M$, và $\int V^2$ phân kỳ trên mọi hình cầu quanh $0$. Vậy $|x|^{-p} \in L^2 + L^\infty$ đúng khi $0 < p < \frac32$.

Với các $p$ này và mọi $c$ thực, @thm:krel-kato nói rằng $-\Delta + c |x|^{-p}$ tự liên hợp trên $H^2(\mathbb{R}^3)$, tự liên hợp cốt yếu trên $C_c^\infty(\mathbb{R}^3)$ và bị chặn dưới, với cả hai dấu của $c$. Trường hợp $p = 2$ nằm ngoài khoảng này. @ex:krel-inverse-square xét nó bằng các dạng: với $c < \frac14$, thế hút $-c/|x|^2$ cho một tổng dạng, còn với $c > \frac14$ dạng không bị chặn dưới. Cận tương đối và điều kiện của KLMN chỉ thấy độ lớn của thế. Dấu của thế có vai trò qua cận dưới của dạng: một thế đẩy $c/|x|^2$ với $c > 0$ có dạng dương, và dạng này cộng được với dạng của $-\Delta$ với mọi $c$ theo @exr:qfrm-form-sum.
:::

::: solution exr:krel-half-line
Với $u \in C_c^\infty(0, \infty)$, $\int_0^\infty x^{-1} (|u|^2)' \, dx = \int_0^\infty x^{-2} |u|^2 \, dx$ nhờ tích phân từng phần, không có số hạng biên. Vậy
$$ 0 \le \int_0^\infty \Big| u' - \frac{u}{2x} \Big|^2 dx = \int_0^\infty |u'|^2 + \frac14 \int_0^\infty \frac{|u|^2}{x^2} - \frac12 \int_0^\infty \frac{|u|^2}{x^2} , $$
chính là bất đẳng thức cần chứng minh. Với $c \le \frac14$, nó cho $\langle u, (-\frac{d^2}{dx^2} - \frac{c}{x^2}) u \rangle = \lVert u' \rVert^2 - c \int |u|^2 x^{-2} \ge \min(1, 1 - 4c) \lVert u' \rVert^2 \ge 0$.

Với $c > \frac14$, lấy $\varphi(x) = x^{1/2 + \varepsilon} (1 - x)$ trên $(0, 1)$ và $\varphi = 0$ ở nơi khác. Như trong phép chứng minh @thm:krel-hardy, $\int \varphi^2 x^{-2} = 1/(\varepsilon (2\varepsilon + 1)(2\varepsilon + 2))$ và $\int \varphi'^2 = (\frac12 + \varepsilon)^2 / 2\varepsilon$ cộng với một số hạng bị chặn, nên tỉ số dần tới $\frac14$. Với $\varepsilon$ nhỏ, $\lVert \varphi' \rVert^2 < c \int \varphi^2 x^{-2}$. Việc cắt cụt $\varphi$ ở gần $0$ và $1$ rồi làm trơn nó chỉ thay đổi hai tích phân rất ít, theo bất đẳng thức vừa chứng minh, nên có $u \in C_c^\infty(0, \infty)$ với $\lVert u' \rVert^2 - c \int |u|^2 x^{-2} < 0$. Với $u_\lambda(x) = u(\lambda x)$, cả hai tích phân được nhân với $\lambda$, còn $\lVert u_\lambda \rVert^2$ được nhân với $\lambda^{-1}$, nên thương khi chia cho $\lVert u_\lambda \rVert^2$ được nhân với $\lambda^2$ và dần tới $-\infty$.

Với $q = -c/x^2$, @eq:sadj-inverse-square-exponents trở thành $a_\pm = \frac12 \pm \sqrt{\frac14 - c}$, là các số mũ của các nghiệm $x^a$ của $-u'' - c u / x^2 = 0$. Chúng là thực đúng khi $c \le \frac14$. Với $c > \frac14$, các nghiệm là $x^{1/2} \cos(\kappa \log x)$ và $x^{1/2} \sin(\kappa \log x)$ với $\kappa = \sqrt{c - \frac14}$, dao động vô hạn lần ở gần $0$. Đó cũng chính là ngưỡng này.
:::

::: solution exr:krel-strong-not-spectrum
$R_n(z)$ là phép nhân với $(z - x/n)^{-1}$, hàm này dần tới $z^{-1}$ với mỗi $x$ và bị chặn bởi $1/|\operatorname{Im} z|$. Theo định lý hội tụ bị trội, $R_n(z) f \to z^{-1} f = R(z) f$ với mọi $f \in L^2$, nên $A_n \to 0$ theo nghĩa mạnh của giải thức. Miền giá trị cốt yếu của $x/n$ là $\mathbb{R}$, nên $\sigma(A_n) = \mathbb{R}$, còn $\sigma(0) = \{ 0 \}$. Phần 1 đúng: $0 \in \sigma(A_n)$. Phần 2 không đúng: $1 \notin \sigma(A)$, nhưng $1 \in \sigma(A_n)$ với mọi $n$. Quả vậy, sự hội tụ này không phải theo chuẩn: $\lVert R_n(i) - R(i) \rVert = \sup_x |(i - x/n)^{-1} + i| = \sup_s |s| / \sqrt{1 + s^2} = 1$.
:::

::: solution exr:krel-atoms
*Một số hạng của hạt nhân.* Theo @thm:krel-kato, với mọi $a > 0$ có một $b$ sao cho $\lVert V u \rVert \le a \lVert \Delta u \rVert + b \lVert u \rVert$ với $V = -Z/|x|$ và $u \in H^2(\mathbb{R}^3)$. Cho $u \in C_c^\infty(\mathbb{R}^{3N})$, và viết $x'$ cho các biến khác $x_j$. Áp dụng cận này cho $u(\cdot, x')$ và lấy chuẩn $L^2$ theo $x'$, với bất đẳng thức Minkowski, ta được
$$ \lVert V(x_j) u \rVert \le a \lVert \Delta_j u \rVert + b \lVert u \rVert \le a \lVert \Delta u \rVert + b \lVert u \rVert , $$
vì $\Delta_j$ và $\Delta$ là các nhân tử với $4\pi^2 |\xi_j|^2 \le 4\pi^2 |\xi|^2$.

*Một số hạng tương tác.* Phép đổi biến trực giao $y = (x_j - x_k)/\sqrt2$, $w = (x_j + x_k)/\sqrt2$, với các biến khác cố định, bảo toàn chuẩn $L^2$ và giao hoán với $\Delta$. Theo các biến mới, $|x_j - x_k|^{-1} = (\sqrt2 |y|)^{-1}$, là một thế thuộc loại thứ nhất theo biến $y$. Vậy nó cũng có cận tương đối $0$.

*Tổng.* Tổng hữu hạn $V$ của các số hạng này thỏa @eq:krel-relative với mọi $a > 0$, theo bất đẳng thức tam giác. Theo lập luận về bao đóng của @sec:krel-relative, với lõi $C_c^\infty(\mathbb{R}^{3N})$ của $-\Delta$ trên $H^2(\mathbb{R}^{3N})$ (@prop:ubd-laplacian-core), cận này đúng trên $H^2(\mathbb{R}^{3N})$. $V$ thực, nên $M_V$ đối xứng. @thm:krel-kato-rellich cho biết $H$ tự liên hợp trên $H^2(\mathbb{R}^{3N})$, tự liên hợp cốt yếu trên $C_c^\infty(\mathbb{R}^{3N})$ và bị chặn dưới.
:::

::: solution exr:krel-divergence
1. Các tỉ số $E_{k+1}/E_k$ là $-1.75$, $-3.96$, $-5.80$, $-7.42$ với $k = 1, \ldots, 4$, so với $-2.25$, $-3.75$, $-5.25$, $-6.75$. Thương của hai đại lượng là $1.024$ tại $k = 10$, $1.0041$ tại $k = 20$ và $1.0018$ tại $k = 29$, và nó dần tới $1$. Tỉ số của các vế phải của @eq:krel-bender-wu với $k + 1$ và $k$ đúng bằng $-\frac32 (k + \frac12)$, theo $\Gamma(k + \frac32) = (k + \frac12) \Gamma(k + \frac12)$.
2. Theo @eq:krel-bender-wu, $|E_{k+1} \beta^{k+1}| / |E_k \beta^k| \approx \frac32 (k + \frac12) |\beta| \to \infty$ với mọi $\beta \ne 0$. Vậy các số hạng không dần tới $0$, và chuỗi phân kỳ với mọi $\beta \ne 0$.
3. Với $y = x - t$, $\lVert u_t' \rVert^2 = \lVert g_0' \rVert^2 = \frac12$ và $\lVert x u_t \rVert^2 = \int (y + t)^2 g_0^2 \, dy = \frac12 + t^2$, vì các mômen bậc lẻ của $g_0^2$ bằng $0$. Hơn nữa, $\lVert x^2 u_t \rVert^2 = \int (y + t)^4 g_0^2 \, dy = \frac34 + 6 t^2 \cdot \frac12 + t^4$. Từ đó có công thức cần tìm. Với $\beta < 0$, số hạng $\beta t^4$ lấn át khi $t \to \infty$, và $\lVert u_t \rVert = 1$, nên dạng không bị chặn dưới.
:::

::: solution exr:krel-ground-states
Với $60$ hàm, các giá trị của $E(\beta)$ trên lưới khớp với các giá trị tính bằng $80$ hàm, sai khác không quá $9 \cdot 10^{-15}$. Chẳng hạn $E(0.1) = 1.0652855095437$, $E(0.2) = 1.1182926543670$, $E(0.5) = 1.2418540596515$ và $E(1) = 1.3923516415303$. Các tổng riêng bậc $1$, $2$ và $3$ cách $E(\beta)$ không quá $10^{-3}$ cho tới $\beta = 0.02$, $0.06$ và $0.08$, và lần đầu vượt quá $10^{-3}$ tại $\beta = 0.04$, $0.08$ và $0.10$. Tại $\beta = 0.1$, các sai số là $9.7 \cdot 10^{-3}$, $3.4 \cdot 10^{-3}$ và $1.8 \cdot 10^{-3}$. Mỗi bậc cao hơn mở rộng khoảng dùng được thêm một ít, nhưng tại $\beta = 1$ các sai số là $0.36$, $0.95$ và $4.2$, và chúng tăng theo bậc.
:::

::: solution exr:krel-lean-step
`Real.le_sqrt` biến $x \le \sqrt{s}$ thành $x^2 \le s$ với $x \ge 0$ và $s \ge 0$. Hai cận $x \le S$ và $\mu y \le S$, với $S = \sqrt{x^2 + \mu^2 y^2}$, có được nhờ `nlinarith`. Khi đó $a x + b y = a x + \frac{b}{\mu} (\mu y) \le a S + \frac{b}{\mu} S$.

```lean
import Mathlib

/-- The real step of part 1: `a x + b y ≤ (a + b / μ) √(x² + μ² y²)`. -/
theorem relative_step (a b x y μ : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hx : 0 ≤ x)
    (hy : 0 ≤ y) (hμ : 0 < μ) :
    a * x + b * y ≤ (a + b / μ) * Real.sqrt (x ^ 2 + μ ^ 2 * y ^ 2) := by
  have hs : 0 ≤ x ^ 2 + μ ^ 2 * y ^ 2 := by positivity
  have h1 : x ≤ Real.sqrt (x ^ 2 + μ ^ 2 * y ^ 2) :=
    (Real.le_sqrt hx hs).2 (by nlinarith [sq_nonneg (μ * y)])
  have h2 : μ * y ≤ Real.sqrt (x ^ 2 + μ ^ 2 * y ^ 2) :=
    (Real.le_sqrt (mul_nonneg hμ.le hy) hs).2 (by nlinarith [sq_nonneg x])
  have h3 : b / μ * (μ * y) = b * y := by
    rw [div_mul_eq_mul_div, mul_comm μ y, ← mul_assoc, mul_div_assoc, div_self hμ.ne', mul_one]
  have hbm : 0 ≤ b / μ := div_nonneg hb hμ.le
  rw [← h3, add_mul]
  nlinarith [mul_le_mul_of_nonneg_left h1 ha, mul_le_mul_of_nonneg_left h2 hbm]
```

Với $u \in D(A)$, đặt $x = \lVert A u \rVert$ và $y = \lVert u \rVert$. Khi đó @eq:krel-relative và định lý này cho $\lVert B u \rVert \le a x + b y \le (a + b/\mu) \sqrt{x^2 + \mu^2 y^2}$, và căn bậc hai là $\lVert (A - i\mu) u \rVert$ theo @eq:krel-pythagoras.

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
