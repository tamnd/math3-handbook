---
title: "Định lý Hörmander"
source: content/N15-several-complex-variables/05-l2-estimates/07-dbar-theorem.md
source_hash: "c2173c27"
translator: agent
reviewed_by: ""
---

Bây giờ miền tham gia, thông qua hàm vét cạn của miền. Ta bắt đầu với vế phải của đánh giá.

## Độ lớn của f

Cho $\varphi \in C^\infty(\Omega)$ là một hàm thực có dạng Levi xác định dương tại mỗi điểm. Trong trường hợp một biến, vế phải của đánh giá là tích phân của $\lvert f \rvert^2 / \varphi_{z \bar z}$. Trong trường hợp nhiều biến ta chia cho một ma trận. Gọi $\varphi^{j \bar k}$ là các số thỏa mãn $\sum_k \varphi^{j \bar k} \varphi_{l \bar k} = \delta_{jl}$, tức là tổng này bằng 1 khi $j = l$ và bằng 0 trong trường hợp còn lại. Với một dạng $f$ kiểu $(0, 1)$, ta đặt
$$ \lvert f \rvert_\varphi^2 = \sum_{j,k=1}^n \varphi^{j \bar k} \, \bar f_j f_k . $$ {#eq:dbar-levi-norm}
Với $\varphi = t \lvert z \rvert^2$, đại lượng này bằng $\lvert f \rvert^2 / t$.

::: lemma lem:dbar-levi-norm (Chuẩn ứng với một dạng Levi) {lean="none: thư viện không có bổ đề này"}
Tại mỗi điểm và với mọi $g = (g_1, \ldots, g_n) \in \mathbb{C}^n$, ta có
$$ \Big\lvert \sum_{j=1}^n \bar f_j \, g_j \Big\rvert^2 \le \lvert f \rvert_\varphi^2 \; \sum_{j,k=1}^n \varphi_{j \bar k} \, g_j \bar g_k , $$ {#eq:dbar-levi-cauchy}
và $\lvert f \rvert_\varphi^2$ là số nhỏ nhất có tính chất này. Nếu $\Lambda$ là trị riêng lớn nhất của ma trận $(\varphi_{j \bar k})$ thì $\lvert f \rvert^2 \le \Lambda \, \lvert f \rvert_\varphi^2$.
:::

::: proof
Dạng Levi ứng với tích trong $[v, g] = \sum_{j,k} \varphi_{j \bar k} \, g_j \bar v_k$ trên $\mathbb{C}^n$. Gọi $v$ là vectơ có $\bar v_k = \sum_l \varphi^{l \bar k} \bar f_l$. Khi đó $\sum_k \varphi_{j \bar k} \, \bar v_k = \bar f_j$, nên $[v, g] = \sum_j \bar f_j \, g_j$ với mọi $g$. Ma trận nghịch đảo cũng là ma trận Hermite, nên $v_j = \sum_k \varphi^{j \bar k} f_k$ và
$$ [v, v] = \sum_{j=1}^n \bar f_j \, v_j = \lvert f \rvert_\varphi^2 . $$
Bây giờ @eq:dbar-levi-cauchy là bất đẳng thức Cauchy-Schwarz $\lvert [v, g] \rvert^2 \le [v, v] \, [g, g]$. Với $g = v$, hai vế bằng nhau. Với $g = f$, ta được $\lvert f \rvert^4 \le \lvert f \rvert_\varphi^2 \, \Lambda \, \lvert f \rvert^2$.
:::

Vậy $\lvert f \rvert_\varphi^2$ cũng là giá trị lớn nhất của $\lvert \sum \bar f_j g_j \rvert^2 / L_\varphi(z; g)$ trên các $g \ne 0$. Do đó $\lvert f \rvert_\varphi$ nhỏ đi nếu dạng Levi lớn lên.

## Định lý

::: theorem thm:dbar-hormander (Định lý $L^2$ của Hörmander) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở giả lồi, và cho $\varphi \in C^\infty(\Omega)$ là một hàm thực có dạng Levi xác định dương tại mỗi điểm. Cho $f$ là một dạng kiểu $(0, 1)$ có hệ số đo được và thỏa mãn, với $\lvert f \rvert_\varphi$ của @lem:dbar-levi-norm,
$$ \int_\Omega \lvert f \rvert_\varphi^2 \, e^{-\varphi} \, d\lambda < \infty , \qquad \bar\partial f = 0 \ \text{ theo nghĩa phân bố.} $$
Khi đó tồn tại $u \in L^2(\Omega, \varphi)$ sao cho $\bar\partial u = f$ theo nghĩa phân bố và
$$ \int_\Omega \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \int_\Omega \lvert f \rvert_\varphi^2 \, e^{-\varphi} \, d\lambda . $$ {#eq:dbar-hormander}
:::

Đây là **định lý $L^2$ của Hörmander** [@hormander1965; @hormander1990]. Tập $\Omega$ không nhất thiết liên thông hay bị chặn, và trường hợp $\Omega = \mathbb{C}^n$ được phép. Theo @lem:dbar-levi-norm, các hệ số của $f$ thuộc $L^2_{\mathrm{loc}}(\Omega)$, vì $\Lambda$ và $e^\varphi$ bị chặn trên các tập compact. Vậy $\bar\partial f$ có nghĩa. Chứng minh gồm bốn bước.

1. Lấy một hàm vét cạn trơn $p$, các tập $\Omega_a = \{ z \in \Omega : p(z) < a \}$, và các hàm cắt với $\psi = 0$ trên $\Omega_{a+1}$.
2. Thay $\varphi$ bằng $\varphi + \chi(p)$, trong đó $\chi$ là một hàm lồi bằng 0 cho đến $a$ và sau đó tăng nhanh, như trong @fig:dbar-layers.
3. Dùng đánh giá cơ bản và @lem:dbar-functional. Bước này cho ta một nghiệm $u_a$ trên $\Omega$ cùng với một cận cho $u_a$ trên tập $\Omega_a$.
4. Cho $a \to \infty$ và lấy một giới hạn yếu.

::: figure fig:dbar-layers {fig=n15-dbar-layers width=0.8}
Các tập $\Omega_a$ và $\Omega_{a+1}$ trong $\Omega$. Trên $\Omega_a$, trọng là $\varphi$. Ở ngoài $\Omega_a$, hàm $\chi(p)$ tăng, và ở ngoài $\Omega_{a+1}$, cả hàm $\psi$ cũng có thể dương.
:::

::: proof
Gọi $N^2$ là vế phải của @eq:dbar-hormander, và trước hết cố định $a > 0$ và $\varepsilon > 0$.

**Bước 1.** Theo @thm:plsh-exhaustion, tồn tại $p \in C^\infty(\Omega)$ có dạng Levi xác định dương sao cho $\{ p \le c \}$ compact với mỗi $c$. Lấy $\eta_\nu$ và $\psi$ từ @lem:dbar-cutoffs với $K = \{ p \le a + 1 \}$. Vậy $\psi = 0$ trên $\Omega_{a+1}$, như trong @fig:dbar-layers.

**Bước 2.** Gọi $\Lambda(z)$ là trị riêng lớn nhất của $(\varphi_{j \bar k}(z))$, và gọi $\mu(z) > 0$ là trị riêng nhỏ nhất của ma trận tương ứng của $p$. Cả hai hàm này đều liên tục. Ta tìm $\chi \in C^\infty(\mathbb{R})$ thỏa mãn $\chi = 0$ trên $(-\infty, a]$, $\chi' \ge 0$, $\chi'' \ge 0$ và, tại mọi điểm có $p \ge a + 1$,
$$ \chi(p) \ge 2 \psi + \log(1 + \Lambda) , \qquad \chi'(p) \, \mu \ge \Big( 1 + \frac1\varepsilon \Big) \lvert \partial \psi \rvert^2 . $$ {#eq:dbar-chi}
Với $t \in \mathbb{R}$, gọi $m(t)$ là tổng của giá trị lớn nhất của $2\psi + \log(1 + \Lambda)$ và giá trị lớn nhất của $(1 + \frac1\varepsilon) \lvert \partial \psi \rvert^2 / \mu$ trên tập compact $\{ p \le t \}$, và đặt $m(t)$ bằng 0 nếu tập này rỗng. Đây là một hàm tăng và hữu hạn của $t$. Tồn tại một hàm tăng $h \in C^\infty(\mathbb{R})$ thỏa mãn $h = 0$ trên $(-\infty, a]$ và $h(t) \ge 2 m(t + 1)$ với $t \ge a + \frac12$: ta cộng các bậc trơn, mỗi khoảng độ dài $\frac12$ một bậc. Đặt $\chi(t) = \int_a^t h(s) \, ds$ với $t \ge a$ và $\chi(t)$ bằng 0 với $t < a$. Với $t \ge a + 1$, ta có $\chi'(t) = h(t) \ge m(t)$, và $\chi(t) \ge \int_{t - 1/2}^t h \ge m(t)$. Từ đó suy ra @eq:dbar-chi.

Đặt $\Phi = \varphi + \chi(p)$. Ta lấy các trọng
$$ \varphi_1 = \Phi - 2 \psi , \qquad \varphi_2 = \Phi - \psi , \qquad \varphi_3 = \Phi $$
và các toán tử $T$ và $S$ ứng với các trọng đó, với $q = 1$. Theo @eq:plsh-levi-chi, dạng Levi của $\chi(p)$ không nhỏ hơn $\chi'(p) \, \mu \, \lvert w \rvert^2$. Ở những điểm có $p < a + 1$, ta có $\psi = 0$ và $\partial \psi = 0$. Vậy trên toàn bộ $\Omega$
$$ L_\Phi(z; w) - \Big( 1 + \frac1\varepsilon \Big) \lvert \partial \psi \rvert^2 \lvert w \rvert^2 \ge L_\varphi(z; w) \ge 0 . $$ {#eq:dbar-absorbed}

**Bước 3.** *Dạng $f$ thuộc $\ker S$.* Trên $\{ p \ge a + 1 \}$ ta có $\lvert f \rvert^2 e^{-\varphi_2} \le \Lambda \, \lvert f \rvert_\varphi^2 \, e^{-\varphi} \, e^{\psi - \chi(p)} \le \lvert f \rvert_\varphi^2 \, e^{-\varphi}$ theo @eq:dbar-chi. Trên tập compact $\{ p \le a + 1 \}$, hàm $\Lambda$ bị chặn. Vậy $f \in L^2_{(0,1)}(\Omega, \varphi_2)$, và $\bar\partial f = 0$ có nghĩa là $f \in \operatorname{dom} S$ và $S f = 0$.

*Bất đẳng thức đối ngẫu.* Cho $g \in \operatorname{dom} T^* \cap \ker S$. Theo phần 2 của @cor:dbar-estimate, áp dụng cho trọng $\Phi$, và theo @eq:dbar-absorbed,
$$ \int_\Omega L_\varphi(z; g(z)) \, e^{-\Phi} \, d\lambda \le (1 + \varepsilon) \, \lVert T^* g \rVert_{\varphi_1}^2 . $$
Vì $2\psi \le \chi(p)$ trên $\Omega$, ta có $e^{-\varphi_2} = e^{-\varphi - \chi(p) + \psi} \le e^{-\varphi/2} \, e^{-\Phi/2}$. Theo @eq:dbar-levi-cauchy và bất đẳng thức Cauchy-Schwarz cho tích phân,
$$ \lvert (f, g)_{\varphi_2} \rvert^2 \le \left( \int_\Omega \lvert f \rvert_\varphi \, L_\varphi(z; g)^{1/2} \, e^{-\varphi/2} e^{-\Phi/2} \, d\lambda \right)^2 \le N^2 \int_\Omega L_\varphi(z; g) \, e^{-\Phi} \, d\lambda \le (1 + \varepsilon) \, N^2 \, \lVert T^* g \rVert_{\varphi_1}^2 . $$ {#eq:dbar-dual-hormander}
Theo @lem:dbar-functional, tồn tại $u_a$ trên $\Omega$ sao cho $\bar\partial u_a = f$ và $\lVert u_a \rVert_{\varphi_1}^2 \le (1 + \varepsilon) N^2$. Trên $\Omega_a$ ta có $\varphi_1 = \varphi$, nên
$$ \int_{\Omega_a} \lvert u_a \rvert^2 e^{-\varphi} \, d\lambda \le (1 + \varepsilon) \, N^2 . $$ {#eq:dbar-local-bound}

**Bước 4.** Với $m = 1, 2, \ldots$, lấy $a = m$ và $\varepsilon = \frac1m$, và ký hiệu nghiệm thu được là $u_m$. Cố định $b \in \mathbb{N}$. Với $m \ge b$, các hàm $u_m$ bị chặn trong không gian Hilbert khả li $L^2(\Omega_b, \varphi)$. Theo @prop:wtop-sequential, một dãy con hội tụ yếu trong không gian đó. Một dãy đường chéo $(u_{m_i})$ có tính chất này với mọi $b$. Các giới hạn ứng với $b$ và $b + 1$ trùng nhau trên $\Omega_b$, nên các giới hạn này là cùng một hàm $u$ trên $\Omega$. Theo @cor:wtop-lower-semicontinuous,
$$ \int_{\Omega_b} \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \liminf_{i \to \infty} \int_{\Omega_b} \lvert u_{m_i} \rvert^2 e^{-\varphi} \, d\lambda \le N^2 . $$
Cho $b \to \infty$ và dùng @thm:mct-monotone: ta được @eq:dbar-hormander.

*Phương trình.* Cho $\beta \in C^\infty_c(\Omega)$. Giá của $\beta$ là tập con của một $\Omega_b$ nào đó, và $\bar\partial_j \beta$ là tích của $e^{-\varphi}$ và một hàm thuộc $L^2(\Omega_b, \varphi)$. Vậy đẳng thức $- \int u_{m_i} \, \bar\partial_j \beta \, d\lambda = \int f_j \, \beta \, d\lambda$ vẫn đúng cho giới hạn yếu.
:::

Trong @fig:dbar-limit, các nghiệm bị chặn trên những tập ngày càng lớn. Nghiệm có chuẩn nhỏ nhất của @def:dbar-minimal cũng thỏa mãn cận này.

::: figure fig:dbar-limit {fig=n15-dbar-limit width=0.75}
Hình phác họa: ba nghiệm $u_1, u_2, u_3$ trên một khoảng đại diện cho $\Omega$. Nghiệm $u_m$ có thể lớn ở ngoài $\Omega_m$.
:::

## Trường hợp dạng Levi suy biến

Nếu trọng chỉ là đa điều hòa dưới thì dạng Levi của trọng có thể bằng 0 theo một số hướng, và không có ma trận nghịch đảo. Ta dùng cách mô tả thứ hai của $\lvert f \rvert_\varphi^2$.

::: corollary cor:dbar-degenerate (Trọng có dạng Levi nửa xác định dương) {lean="none: thư viện không có hệ quả này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở giả lồi và $\varphi \in C^\infty(\Omega)$ là một hàm đa điều hòa dưới. Cho $f$ là một dạng kiểu $(0, 1)$ có hệ số đo được, và cho $H \ge 0$ là một hàm đo được trên $\Omega$ sao cho với hầu hết $z$
$$ \Big\lvert \sum_{j=1}^n \bar f_j(z) \, w_j \Big\rvert^2 \le H(z) \sum_{j,k=1}^n \varphi_{j \bar k}(z) \, w_j \bar w_k \qquad \text{với mọi } w \in \mathbb{C}^n . $$ {#eq:dbar-h-condition}
Nếu $\int_\Omega H e^{-\varphi} d\lambda < \infty$ và $\bar\partial f = 0$ theo nghĩa phân bố, thì tồn tại $u \in L^2(\Omega, \varphi)$ sao cho
$$ \bar\partial u = f \qquad \text{và} \qquad \int_\Omega \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \int_\Omega H \, e^{-\varphi} \, d\lambda . $$
:::

::: proof
Với $w = f(z)$, ta được $\lvert f \rvert^2 \le \Lambda H$. Vậy các hệ số thuộc $L^2_{\mathrm{loc}}(\Omega)$. Với $s > 0$, đặt $\varphi_s = \varphi + s \lvert z \rvert^2$. Dạng Levi của hàm này là dạng Levi của $\varphi$, vốn $\ge 0$ theo @prop:plsh-levi-form, cộng với $s \lvert w \rvert^2$. Vậy dạng Levi đó xác định dương, và $\lvert f \rvert_{\varphi_s}^2 \le H$ theo @lem:dbar-levi-norm. @thm:dbar-hormander cho ta $u_s$ thỏa mãn $\bar\partial u_s = f$ và
$$ \int_\Omega \lvert u_s \rvert^2 e^{-\varphi - s \lvert z \rvert^2} \, d\lambda \le \int_\Omega H \, e^{-\varphi - s \lvert z \rvert^2} \, d\lambda \le \int_\Omega H \, e^{-\varphi} \, d\lambda . $$
Vậy các hàm $v_s = u_s \, e^{-s \lvert z \rvert^2 / 2}$ bị chặn trong $L^2(\Omega, \varphi)$. Với một dãy $s \to 0$, các hàm này hội tụ yếu đến một hàm $u$ có chuẩn thỏa mãn cùng cận đó. Với $\beta \in C^\infty_c(\Omega)$, ta có $\int u_s \, \bar\partial_j \beta \, d\lambda = \int v_s \, e^{s \lvert z \rvert^2 / 2} \, \bar\partial_j \beta \, d\lambda \to \int u \, \bar\partial_j \beta \, d\lambda$, vì $e^{s \lvert z \rvert^2/2} \to 1$ đều trên giá của $\beta$. Vậy $\bar\partial u = f$.
:::

Theo ngôn ngữ của các dạng kiểu $(1, 1)$, điều kiện @eq:dbar-h-condition nói rằng $i \bar f \wedge f \le H \, i \partial \bar\partial \varphi$. Với $n = 1$, điều kiện này là $\lvert f \rvert^2 \le H \varphi_{z \bar z}$.

::: check chk:dbar-theorem
1. Chứng minh của @thm:dbar-hormander dùng giả thiết $\Omega$ giả lồi ở chỗ nào?
2. Vì sao ta cần số hạng $\log(1 + \Lambda)$ trong @eq:dbar-chi?
3. Cho $n = 2$ và $\varphi = \lvert z_1 \rvert^2 + 2 \lvert z_2 \rvert^2$. Tính $\lvert f \rvert_\varphi^2$ với $f = 3 \, d\bar z_1 + 4 \, d\bar z_2$.
4. Cho $n = 2$ và $\varphi = \lvert z_1 \rvert^2$. Với những dạng hằng $f$ nào thì tồn tại một hàm $H$ như trong @cor:dbar-degenerate?
:::
