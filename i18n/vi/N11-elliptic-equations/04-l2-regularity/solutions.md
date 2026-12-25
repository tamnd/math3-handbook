---
title: "Lời giải"
source: content/N11-elliptic-equations/04-l2-regularity/solutions.md
source_hash: "ccf48378"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:edq-opening
1. Hàm này không có giá compact. Trong các phép tích phân từng phần xuất hiện các số hạng biên, và ở đây chúng khác $0$.
2. $\Delta u = -5u$ và $\int u^2 \, dx = \pi^2$, nên vế phải là $25 \pi^2$. Ở vế trái, bình phương của $\partial_{11} u$ và $\partial_{22} u$ cho $\pi^2$ và $16 \pi^2$, và đạo hàm hỗn hợp $2 \cos x \cos 2y$ cho $2 \cdot 4 \pi^2$. Tổng là $25 \pi^2$. Hàm này tuần hoàn, nên các số hạng biên trên hai cạnh đối diện triệt tiêu nhau.
3. Không. $u' = \frac qA$ với một hằng số $q \ne 0$, và ở gần $0$ đạo hàm $u''$ có độ lớn $\frac{|q|}{2 \sqrt{|x|}}$. Bình phương của nó không khả tích.
:::

::: answer chk:edq-quotients
1. $D^h u(x) = 2x + h$, và giới hạn là $2x$.
2. Mọi tập mở $V \subset U$, cả $V = U$.
3. Trong bước cuối cùng. Với $p > 1$ ta có $p' < \infty$, nên các hàm thử trù mật trong $L^{p'}$, và mỗi phiếm hàm bị chặn trên $L^{p'}$ là một hàm trong $L^p$.
4. Có. Chứng minh lấy giới hạn $h \to 0$, và một dãy là đủ cho việc này.
:::

::: answer chk:edq-caccioppoli
1. $\zeta^2 (u - m)$ thuộc $H^1$ và có giá compact trong $B_R$, nên nó thuộc $H_0^1(B_R)$. Hàm $u - m$ không nhất thiết bằng $0$ trên $\partial B_R$.
2. Trung bình của $u$ trên $B_R$.
3. $\int |\nabla u_k|^2 \, dx = \int_{\partial B_1} u_k \, \partial_r u_k \, dS = k \int_0^{2\pi} \cos^2 k\theta \, d\theta = \pi k$, vì $u_k$ điều hòa.
:::

::: answer chk:edq-interior
1. Với $n = 3$ thì có: $u \in H^2$ trên mỗi hình cầu, và $H^2 \subset C^{0,1/2}$. Với $n = 4$ ta ở trong trường hợp giới hạn $kp = n$ của @thm:esm-embedding. Khi đó $u$ thuộc mọi $L^q$ với $q < \infty$ trên các hình cầu, nhưng không nhất thiết liên tục.
2. Trong cận $|D_k^h A| \le K$ ở số hạng thứ hai của vế phải trong @eq:edq-main.
3. $f$ thuộc $L^2$ và không thuộc $H^1$. Vậy ta được $u \in H^2$ trên mỗi đĩa nhỏ hơn. Trong mỗi nửa đĩa mở, $f$ trơn, nên $u$ trơn ở đó.
4. Hàm thứ hai không có giá compact, nên nó không phải là một hàm thử được phép.
:::

::: answer chk:edq-boundary
1. Phép tịnh tiến dịch chuyển mặt đáy phẳng. Hàm tịnh tiến không bằng $0$ ở đó, và với một dấu của $h$ nó không xác định ở gần mặt đáy phẳng.
2. $D\Phi^{-1} = \begin{pmatrix} 1 & 0 \\ -y_1 & 1 \end{pmatrix}$, nên $\tilde A = \begin{pmatrix} 1 & -y_1 \\ -y_1 & 1 + y_1^2 \end{pmatrix}$. Tại $y_1 = 0$ nó là ma trận đơn vị.
3. $\tilde A$ phải là Lipschitz, và quy tắc dây chuyền cho $u = w \circ \Phi^{-1}$ cần các đạo hàm cấp hai của $\Phi^{-1}$ bị chặn. Gradient của $\psi$ là Lipschitz thì đủ cho cả hai.
4. Với mọi $\gamma < 1$, vì trong mặt phẳng $H^2(U) \subset C^{0,\gamma}(\bar U)$.
:::

::: answer chk:edq-classical
1. Có: $u = \frac{1}{2\pi^2} \sin \pi x_1 \sin \pi x_2$. Một góc gây rắc rối với phần lớn dữ liệu, không phải với mọi dữ liệu.
2. $u = \frac14 (1 - |x|^2)$, một đa thức.
3. Trong chứng minh, ta trừ đi $G$ ở bên trong $U$, và $LG$ phải trơn tới biên. Với một biên trơn, mỗi hàm trơn trên $\partial U$ có một thác triển như vậy.
:::

::: answer chk:edq-corners
1. Miền có góc $\frac{3\pi}{2}$ tại các đỉnh của lỗ. Vậy số mũ nhỏ nhất là $\frac23$. Tại các đỉnh của lục giác, số mũ là $\frac32$.
2. Với $\alpha \ge 1$, gradient bị chặn, và mọi $p$ đều được phép. Với $\alpha < 1$ ta cần $p(1 - \alpha) < 2$. Các đạo hàm cấp hai có độ lớn $r^{\alpha - 2}$, với $\alpha \ne 1$. Với $\alpha < 2$, $\alpha \ne 1$, ta cần $p < \frac{2}{2 - \alpha}$. Với $\alpha \ge 2$ mọi $p$ đều được phép.
3. $\Delta v = -2n$, $|D^2 v|^2 = 4n$, $\partial_\nu v = -2$ và $H = n - 1$. Với $|\partial B_1| = n |B_1|$, cả hai vế là $4n^2 |B_1|$.
4. Hàm $s$ không triệt tiêu ở gần biên của $S_\omega$. Nếu ta nhân nó với $\eta$, thì Laplacian không còn bằng $0$ nữa. Hơn nữa $\eta s \notin H^2$, còn đồng nhất thức cần $H_0^2$.
:::

::: answer chk:edq-fem
1. $\alpha = \frac12$. Vậy cấp là $\frac12$ trong chuẩn năng lượng và $1$ trong $L^2$. Mỗi $g > 2$ khôi phục được chúng.
2. Một lần cho $u$ trong cận thứ nhất, và một lần cho $z$ trong cận thứ hai.
3. $z$ vẫn có vế phải $e \in L^2(U)$. Vậy $\lVert e \rVert \le C h \lVert \nabla e \rVert$. Sai số trong $L^2$ tốt hơn sai số năng lượng một thừa số $h$, dù bản thân sai số năng lượng có thể không có cấp nào cả.
:::

## Bài tập

::: solution exr:edq-square-root
Với $x \ge 0$ thương là $2x + h$, và với $x \le -h$ nó là $-2x - h$. Với $x = -\tau h$, $0 < \tau < 1$, nó là $h ((1 - \tau)^2 + \tau^2)$, và hiệu của nó với $2|x| = 2 \tau h$ là $h (1 - 4\tau + 2\tau^2)$. Vậy ở mọi nơi $|D^h u - 2|x|| \le h$. Đạo hàm yếu cấp hai là $2 \operatorname{sign} x$. Nó bị chặn, nên $u \in H^2$ trên mỗi khoảng bị chặn, và $u$ không thuộc lớp $C^2$.
:::

::: solution exr:edq-angles
Mỗi đạo hàm cấp $k$ có độ lớn $r^{\alpha - k}$ với thừa số $\alpha (\alpha - 1) \cdots (\alpha - k + 1)$. Gradient liên tục tại $0$ khi $\alpha \ge 1$, tức là khi $\omega \le \pi$. Bình phương của các đạo hàm cấp ba khả tích nếu $2(\alpha - 3) > -2$, tức là khi $\alpha > 2$ và $\omega < \frac\pi2$, hoặc nếu thừa số bằng $0$. Thừa số bằng $0$ khi $\alpha = 1$ và $\alpha = 2$: $s = x_2$ và $s = 2 x_1 x_2$. Vậy $s \in H^3$ khi $\omega \le \frac\pi2$ và khi $\omega = \pi$.
:::

::: solution exr:edq-saddle
$|\nabla u|^2 = 4 |x|^2$, nên vế trái là $4 \int_0^r 2\pi t^3 \, dt = 2 \pi r^4$. Với $u = |x|^2 \cos 2\theta$ ta được $\int_{B_{2r}} u^2 \, dx = \pi \int_0^{2r} t^5 \, dt = \frac{32}{3} \pi r^6$. Với $A = I$ hằng số là $17$, nên vế phải là $\frac{544}{3} \pi r^4$. Nó lớn hơn $\frac{272}{3} \approx 91$ lần.
:::

::: solution exr:edq-line
Phương trình yếu $\int_0^1 u' \varphi' \, dx = \int_0^1 f \varphi \, dx$ với mọi hàm thử $\varphi$ chính là định nghĩa của $(u')' = -f$. Vì $u'$ và $f$ thuộc $L^2(0, 1)$, ta có $u' \in H^1(0, 1)$.

Với $f = x^{-1/4}$, hai lần lấy tích phân cho $u = -\frac{16}{21} x^{7/4} + c x$, và $u(1) = 0$ cho $u = \frac{16}{21} ( x - x^{7/4} )$. Hàm $u'' = -x^{-1/4}$ không bị chặn, nên $u \notin C^2[0, 1]$.
:::

::: solution exr:edq-fourier
Biến đổi Fourier của $D_k^h u$ là $m_h \hat u$ với $m_h(\xi) = \frac1h ( e^{2\pi i h \xi_k} - 1 )$. Ta có $|m_h(\xi)| \le 2\pi |\xi_k|$ và $m_h(\xi) \to 2\pi i \xi_k$ khi $h \to 0$. Theo định lý Plancherel và bổ đề Fatou,
$$ \int |2\pi \xi_k|^2 \, |\hat u|^2 \, d\xi \le \liminf_j \int |m_{h_j}|^2 \, |\hat u|^2 \, d\xi = \liminf_j \lVert D_k^{h_j} u \rVert^2 \le K^2 . $$
Vậy $2\pi i \xi_k \hat u \in L^2$. Đây là biến đổi Fourier của đạo hàm yếu $\partial_k u$, và chuẩn của nó không vượt quá $K$. Nếu $\partial_k u \in L^2$, thì $|2\pi \xi_k|^2 |\hat u|^2$ khả tích và là hàm trội của $|m_h|^2 |\hat u|^2$. Vậy $\lVert D_k^h u \rVert \to \lVert \partial_k u \rVert$ theo định lý hội tụ bị trội.
:::

::: solution exr:edq-rectangle
*Các tổng hữu hạn.* Cho $v = \sum c_{jk} \sin \frac{j\pi x_1}{a} \sin \frac{k\pi x_2}{b}$ là một tổng hữu hạn, và đặt $p = \frac{j\pi}{a}$, $q = \frac{k\pi}{b}$. Các tích của hàm sin trực giao với nhau, và các tích của hàm cosin trong $\partial_{12} v$ cũng vậy. Tất cả đều có bình phương của chuẩn bằng $\frac{ab}{4}$. Vậy
$$ \int_U |D^2 v|^2 \, dx = \frac{ab}{4} \sum c_{jk}^2 ( p^4 + 2 p^2 q^2 + q^4 ) = \frac{ab}{4} \sum c_{jk}^2 (p^2 + q^2)^2 = \int_U (\Delta v)^2 \, dx . $$

*Giới hạn.* Cho $f = -\Delta u \in L^2(U)$. Các tích của hàm sin là một hệ trực giao đầy đủ, nên các tổng riêng $f_N$ của chuỗi sin hội tụ tới $f$ trong $L^2(U)$. Chia các hệ số của $f_N$ cho $p^2 + q^2$, ta được các tổng hữu hạn $v_N$ với $-\Delta v_N = f_N$. Theo phần thứ nhất, áp dụng vào $v_N - v_M$, và theo @eq:ewk-estimate-zero, chúng là một dãy Cauchy trong $H^2(U)$. Giới hạn $v \in H^2(U) \cap H_0^1(U)$ thỏa mãn $-\Delta v = f$. Nghiệm yếu là duy nhất, nên $v = u$. Đồng nhất thức vẫn đúng khi lấy giới hạn.
:::

::: solution exr:edq-liouville
Cho $|u| \le M$. Mọi đạo hàm của $u$ đều điều hòa. Với một hàm điều hòa $v$, bất đẳng thức @eq:edq-caccioppoli cho $\int_{B_r} |\nabla v|^2 \, dx \le \frac{17}{r^2} \int_{B_{2r}} v^2 \, dx$. Ta dùng nó $k$ lần, lần đầu cho các đạo hàm cấp $k - 1$ và lần cuối cho $u$ trong hình cầu lớn nhất:
$$ \int_{B_r} |D^k u|^2 \, dx \le \frac{C}{r^{2k}} \int_{B_{2^k r}} u^2 \, dx \le C' M^2 r^{n - 2k} . $$
Lấy $2k > n$ và cho $r \to \infty$. Khi đó $D^k u = 0$, nên $u$ là một đa thức. Một đa thức bị chặn là hằng số.
:::

::: solution exr:edq-lipschitz-wall
Thông lượng $q = a u'$ là hằng số, và $1 = \int_0^1 u' \, dx = q \int_0^1 \frac{dx}{a} = 2 q \ln \frac32$. Vậy $u' = \frac{q}{a}$ với $q = 1.233$. Hàm này là Lipschitz, nên $u \in H^2(0, 1)$. Ta có $u'' = -\frac{q a'}{a^2}$, tức là $\frac{q}{a^2}$ khi $x < \frac12$ và $-\frac{q}{a^2}$ khi $x > \frac12$. Tại $x = \frac12$ nó nhảy từ $q$ tới $-q$. Vậy $u$ không thuộc lớp $C^2$, và $u''$ không có đạo hàm yếu trong $L^2$.

Ví dụ này bổ sung cho @thm:edq-interior-smooth: để có $u \in H^3$, một hệ số Lipschitz là không đủ, dù $f = 0$.
:::

::: solution exr:edq-neumann
*Phần 1.* Một phép tịnh tiến dọc theo mặt phẳng đưa $U$ vào chính nó, nên $v \in H^1(U)$, và @eq:edq-parts đúng trên $U$ với hướng $l$. Với $w = D_l^h u$ phương trình cho
$$ \lVert \nabla w \rVert^2 + \lVert w \rVert^2 = -\int_U f \, D_l^{-h} w \, dx \le \lVert f \rVert \, \lVert \partial_l w \rVert \le \lVert f \rVert \, \lVert \nabla w \rVert , $$
trong đó ta đã dùng @eq:edq-easy. Vậy $\lVert D_l^h \nabla u \rVert \le \lVert f \rVert$ với mọi $h$. Theo @prop:edq-quotients, $\partial_l \nabla u \in L^2(U)$. Nó là giới hạn yếu của các tỉ sai phân, nên chuẩn của nó không vượt quá $\lVert f \rVert$.

*Phần 2.* Với các hàm thử, phương trình nói rằng $-\Delta u + u = f$ theo nghĩa yếu. Vậy $\partial_{nn} u = u - f - \sum_{l < n} \partial_{ll} u \in L^2(U)$, và $u \in H^2(U)$. Bây giờ cho $v$ là hạn chế của một hàm trong $C_c^\infty(\mathbb{R}^n)$. Theo @cor:esb-green trong một nửa hình cầu chứa giá của $v$, với $\nu = -e_n$ trên mặt đáy phẳng,
$$ \int_U f v \, dx = \int_U (\nabla u \cdot \nabla v + u v) \, dx = \int_U (-\Delta u + u) v \, dx - \int_{\partial U} v \, \partial_n u \, dS . $$
Vậy $\int_{\partial U} v \, \partial_n u \, dS = 0$ với mọi $v$ như vậy, và $\partial_n u = 0$ trên $\partial U$.
:::

::: solution exr:edq-hole
*Phần 1.* Cho $Q = B_{2\rho} \setminus \bar B_\rho$. Theo câu cuối cùng của @prop:edq-caccioppoli với $m = u_Q$, $\int_{B_\rho} |\nabla u|^2 \, dx \le \frac{C}{\rho^2} \int_Q |u - u_Q|^2 \, dx$. Với $n \ge 2$, vành $Q$ là một miền Lipschitz liên thông. Theo @thm:esm-poincare-wirtinger và phép co giãn, tích phân cuối không vượt quá $C' \rho^2 \int_Q |\nabla u|^2 \, dx$, trong đó $C'$ chỉ phụ thuộc vào $n$.

*Phần 2.* Cho $\varphi(\rho) = \int_{B_\rho} |\nabla u|^2 \, dx$. Sau phép cộng, $(1 + C_1) \, \varphi(\rho) \le C_1 \, \varphi(2\rho)$. Vậy $\varphi(\rho) \le \vartheta \, \varphi(2\rho)$ với $\vartheta = \frac{C_1}{1 + C_1} < 1$. Viết $\vartheta = 2^{-2\alpha}$. Với $r \le R$ chọn $k \ge 0$ sao cho $2^{-k-1} R < r \le 2^{-k} R$. Khi đó
$$ \varphi(r) \le \varphi(2^{-k} R) \le \vartheta^k \varphi(R) = 2^{-2\alpha k} \varphi(R) \le \Big( \frac{2r}{R} \Big)^{2\alpha} \varphi(R) . $$
Vậy $C = 2^{2\alpha} = \frac1\vartheta$. Số mũ $\alpha$ nhỏ nếu $\frac{a_1}{a_0}$ lớn.
:::

::: solution exr:edq-curvature-neumann
Trong chứng minh của @lem:edq-curvature chỉ có số hạng biên thay đổi. Gọi $\tau$ là vectơ tiếp tuyến đơn vị. Khi đó $\partial_\tau \nu = H \tau$: với một đĩa bán kính $R$, cả hai vế là $\frac1R \tau$. Bây giờ $\nabla v = (\partial_\tau v) \, \tau$ trên $\partial U$, nên
$$ X \cdot \nu = \Delta v \, \partial_\nu v - (D^2 v) \nabla v \cdot \nu = -\partial_\tau v \, (D^2 v) \tau \cdot \nu . $$
Lấy đạo hàm $\nabla v \cdot \nu = 0$ dọc theo biên: $(D^2 v) \tau \cdot \nu + \nabla v \cdot H \tau = 0$. Vậy $(D^2 v) \tau \cdot \nu = -H \, \partial_\tau v$ và $X \cdot \nu = H (\partial_\tau v)^2$.

Trong một miền lồi trơn, từ đó suy ra $\lVert D^2 v \rVert \le \lVert \Delta v \rVert$ cho các nghiệm của bài toán Neumann thuộc lớp $C^3$ trên $\bar U$. Như trong @thm:edq-convex, ta có thể dự đoán $H^2$ với mọi miền lồi, và điều này đúng.
:::

::: solution exr:edq-mixed
Hàm $r^\beta g(\theta)$ điều hòa nếu $g'' = -\beta^2 g$. Với $g(0) = 0$ ta được $g = \sin \beta\theta$, và $g'(\omega) = 0$ cho $\cos \beta\omega = 0$. Số $\beta$ nhỏ nhất là $\frac{\pi}{2\omega}$. Như trong @prop:edq-corner, $r^\beta \sin \beta\theta \in H^2$ khi và chỉ khi $\beta \ge 1$, tức là $\omega \le \frac\pi2$.

Trên một cạnh thẳng, $\omega = \pi$ và $\beta = \frac12$. Gradient tăng như $r^{-1/2}$, giống như tại đầu một vết nứt, dù biên không có góc nào cả. Chỗ đổi loại điều kiện biên gây kỳ dị mạnh như một khe.
:::

::: solution exr:edq-drift
Theo @thm:edq-interior, $u \in H^2(B_\rho)$ với $\rho < R$, và $\Delta u = b \cdot \nabla u$ hầu khắp nơi. Cho $\zeta \in C_c^\infty(B_R)$ với $\zeta = 1$ trên $B_{R/2}$, $|\nabla \zeta| \le \frac CR$ và $|\Delta \zeta| \le \frac{C}{R^2}$. Cho $m$ là trung bình của $u$ trên $B_R$, và $w = \zeta (u - m)$. Hàm này có giá compact trong $B_R$, nên $w \in H_0^2(B_R)$, và
$$ \Delta w = \zeta \, b \cdot \nabla u + 2 \nabla \zeta \cdot \nabla u + (u - m) \, \Delta \zeta . $$
Theo @cor:esm-sobolev-poincare, $\lVert u - m \rVert \le C R \lVert \nabla u \rVert$. Vậy @lem:ewk-hessian cho
$$ \lVert D^2 u \rVert_{L^2(B_{R/2})} \le \lVert D^2 w \rVert = \lVert \Delta w \rVert \le \Big( M + \frac CR \Big) \lVert \nabla u \rVert_{L^2(B_R)} . $$

*Ví dụ.* Với $n = 1$ và $b = \operatorname{sign} x$, phương trình là $u'' = b u'$, và $u' = e^{|x|}$ là một nghiệm. Khi đó $u'' = \operatorname{sign}(x) \, e^{|x|}$ có bước nhảy tại $0$, nên $u \notin H^3$.
:::

::: solution exr:edq-plate
Phương trình yếu nói rằng $\int_U w \, \Delta \varphi \, dx = \int_U f \varphi \, dx$ với các hàm thử, nên $\Delta w = f$ theo nghĩa phân bố. Cho $V \Subset W \Subset U$, và cho $w_\varepsilon = w * \rho_\varepsilon$. Với $\varepsilon$ nhỏ, hàm này trơn trên $\bar W$ với $\Delta w_\varepsilon = f * \rho_\varepsilon$. Theo @eq:edq-interior trên $V \Subset W$,
$$ \lVert w_\varepsilon \rVert_{H^2(V)} \le C \big( \lVert f * \rho_\varepsilon \rVert_{L^2(W)} + \lVert w_\varepsilon \rVert_{L^2(W)} \big) \le C ( \lVert f \rVert + \lVert w \rVert ) . $$
Một dãy con hội tụ yếu trong $H^2(V)$, và giới hạn của nó là $w$. Vậy $w \in H^2(V)$ với mỗi $V \Subset U$. Bây giờ $u$ là một nghiệm yếu của $-\Delta u = -w$, và @thm:edq-interior-smooth với $k = 2$ cho $u \in H^4(V)$.
:::

::: solution exr:edq-nirenberg
*Phần 1.* Theo quy tắc đạo hàm của tích, $a(\zeta u, v) - a(u, \zeta v)$ là một tổng của hai loại số hạng. Loại thứ nhất là $\int a_{\alpha\gamma} \, \partial^\alpha u \, \eta \, \partial^\delta v \, dx$ với $|\delta| \le m - 1$ và một đạo hàm $\eta$ của $\zeta$. Nó không vượt quá $C \lVert u \rVert_{H^m} \lVert v \rVert_{H^{m-1}}$. Loại thứ hai là $\int a_{\alpha\gamma} \, \eta \, \partial^\beta u \, \partial^\gamma v \, dx$ với $|\beta| \le m - 1$ và $|\gamma| = m$. Hàm $a_{\alpha\gamma} \, \eta \, \partial^\beta u$ thuộc $H_0^1(W)$ vì $a_{\alpha\gamma}$ là Lipschitz. Vậy ta có thể chuyển một đạo hàm từ $v$ sang hàm này, và được cùng cận đó. Cuối cùng, $a(u, \zeta v) = \int f \zeta v \, dx$ không vượt quá $C \lVert f \rVert \, \lVert v \rVert_{H^{m-1}}$.

*Phần 2.* Cho $z = D_k^h w$ và $v = D_k^{-h} z$. Với $h$ nhỏ, cả hai có giá compact trong $W$. Theo @eq:edq-parts và quy tắc 1 của @lem:edq-rules,
$$ -a(w, v) = \sum_{\alpha, \gamma} \int a_{\alpha\gamma}^h \, \partial^\alpha z \, \partial^\gamma z \, dx + \sum_{\alpha, \gamma} \int (D_k^h a_{\alpha\gamma}) \, \partial^\alpha w \, \partial^\gamma z \, dx . $$
Một phép tịnh tiến biến số đưa tổng thứ nhất về $a(z^{-h}, z^{-h})$ với hàm tịnh tiến $z^{-h}(x) = z(x - h e_k)$. Theo bất đẳng thức Gårding, tổng này ít nhất là $c_0 \lVert z \rVert_{H^m}^2 - C_0 \lVert z \rVert^2$. Tổng thứ hai không vượt quá $C \lVert w \rVert_{H^m} \lVert z \rVert_{H^m}$. Theo @eq:edq-easy, $\lVert v \rVert_{H^{m-1}} \le \lVert z \rVert_{H^m}$ và $\lVert z \rVert \le \lVert \partial_k w \rVert \le C K$. Cùng với phần 1,
$$ c_0 \lVert z \rVert_{H^m}^2 \le C K \lVert z \rVert_{H^m} + C K^2 , $$
và do đó $\lVert z \rVert_{H^m} \le C K$.

*Phần 3.* Lấy $\zeta = 1$ trên $V$. Theo @prop:edq-quotients, áp dụng vào $\partial^\alpha w$ với $|\alpha| = m$, mọi $\partial_k \partial^\alpha u$ đều thuộc $L^2(V)$.
:::

::: solution exr:edq-polygon
*Phần 1.* Thác triển $u$ và $f$ bằng $0$ ra $r \ge 1$. Khi đó $-\Delta u = f$ đúng trong toàn bộ hình quạt vô hạn, vì $u = 0$ khi $r > \frac12$. Các hàm $\sin \beta_j \theta$ trực giao trên $(0, \omega)$. Lấy $\varphi(r) \sin \beta_j \theta$ làm hàm thử trong phương trình, ta được $(r \partial_r)^2 u_j - \beta_j^2 u_j = -r^2 f_j$. Theo biến $t$ ta có $r \partial_r = \partial_t$, và $\partial_t (e^t y_j) = e^t (\partial_t + 1) y_j$. Chia cho $r$. Hơn nữa $\int |f|^2 \, dx = \frac\omega2 \sum_j \int f_j^2 \, r \, dr = \frac\omega2 \sum_j \int g_j^2 \, dt$.

*Phần 2.* Cho $\tau$ là biến của biến đổi Fourier, trong đó $\partial_t$ trở thành $i\tau$. Ta cần $\hat{\tilde y}_j = m_j \hat g_j$ với
$$ m_j(\tau) = \frac{-1}{(1 + i\tau)^2 - \beta_j^2} , \qquad |m_j|^{-1} = |\beta_j - 1 - i\tau| \; |\beta_j + 1 + i\tau| . $$
Tích này ít nhất là $|\beta_j - 1| (\beta_j + 1)$, ít nhất là $|\tau| (\beta_j + 1)$, và ít nhất là $\tau^2$. Ở đây $\beta_1 = \alpha < 1$, và $\beta_j \ge 2\alpha > 1$ với $j \ge 2$, vì $\omega < 2\pi$. Vậy $\frac{\beta_j}{|\beta_j - 1|}$ bị chặn bởi một hằng số chỉ phụ thuộc vào $\alpha$. Do đó $\beta_j^2 |m_j|$, $\beta_j |\tau| |m_j|$ và $\tau^2 |m_j|$ bị chặn đều theo $j$ và $\tau$. Theo định lý Plancherel, ba hàm này có chuẩn không vượt quá $C \lVert g_j \rVert$.

*Phần 3.* Hiệu $d = y_j - \tilde y_j$ là nghiệm của phương trình với vế phải $0$, nên $d = a e^{(\beta_j - 1)t} + b e^{-(\beta_j + 1)t}$. Vì $\nabla u \in L^2$, tích phân $\int \beta_j^2 u_j^2 \, dt = \int \beta_j^2 \frac{u_j^2}{r^2} \, r \, dr$ hữu hạn. Vậy $e^t y_j$ thuộc $L^2(-\infty, 0)$, và $e^t \tilde y_j$ cũng vậy. Khi đó $a e^{\beta_j t} + b e^{-\beta_j t}$ thuộc không gian này, và $b = 0$. Với $t > 0$ ta có $y_j = 0$, nên $d = -\tilde y_j \in L^2(0, \infty)$. Nếu $\beta_j > 1$, điều này cho $a = 0$. Với $j = 1$, số mũ $\alpha - 1$ âm, và $a$ có thể là một số bất kỳ. Vậy $u_1 = r \tilde y_1 + a r^\alpha$, và ta đặt $c = a$.

Bây giờ $u - cs = \sum_j r \tilde y_j \sin \beta_j \theta$ trong $S_\omega$. Áp dụng $\partial_{rr}$, $\frac1r \partial_r$, $\frac{1}{r^2} \partial_{\theta\theta}$, $\frac1r \partial_{r\theta}$ và $\frac{1}{r^2} \partial_\theta$ vào hàm này, ta được các chuỗi có hệ số bằng $\frac1r$ nhân với các tổ hợp của $\tilde y_j''$, $\beta_j \tilde y_j'$, $\beta_j^2 \tilde y_j$ và các số hạng cấp thấp. Theo phần 2, tổng các bình phương của chuẩn của chúng không vượt quá $C \sum_j \lVert g_j \rVert^2 \le C \lVert f \rVert^2$. Các đạo hàm cấp hai theo $x_1$ và $x_2$ là các tổ hợp của năm hàm này với các hệ số bị chặn. Vậy $u - cs \in H^2(S_\omega)$.
:::

::: solution exr:edq-grading
*Phần 1.* Cấp trong chuẩn năng lượng là $\alpha$. Hai hàng cuối cho $\log_2 \frac{0.0502}{0.0318} = 0.66$, và dãy $0.65$, $0.65$, $0.66$ tăng chậm tới $\frac23$.

*Phần 2.* Các tam giác ở góc có cỡ $h^g$, nên sai số năng lượng của chúng có cấp $h^{g\alpha}$. Với $g < \frac32$, đó là $h^{2g/3}$. Tích phân @eq:edq-graded, lấy từ $r = h^g$ trở đi, cho cùng cấp đó. Với $g = 1.25$ ta dự đoán $0.83$. Với $g = 1.5$ ta dự đoán cấp $1$, với thêm một thừa số $\sqrt{|\log h|}$, vì tích phân tăng như một lôgarit.

| $m$ | $g = 1.25$ | cấp | $g = 1.5$ | cấp |
| --- | --- | --- | --- | --- |
| $8$ | $0.0992$ | | $0.0854$ | |
| $16$ | $0.0579$ | $0.78$ | $0.0469$ | $0.87$ |
| $32$ | $0.0335$ | $0.79$ | $0.0254$ | $0.89$ |
| $64$ | $0.0193$ | $0.80$ | $0.0136$ | $0.90$ |

Các cấp tăng chậm tới các giá trị dự đoán.
:::

::: solution exr:edq-lean-parts
Tách hiệu, tịnh tiến tổng thứ nhất đi $1$, rồi ghép các tổng lại. Mỗi bước cần các tổng chỉ có hữu hạn số hạng, và giá của $v$ cho điều này.

```lean
import Mathlib

theorem sum_by_parts (u v : ℤ → ℝ) (hv : v.support.Finite) :
    ∑ᶠ x, u x * (v (x + 1) - v x) = ∑ᶠ x, v x * (u (x - 1) - u x) := by
  have h₁ : (Function.support fun x => u x * v x).Finite :=
    hv.subset fun x hx => right_ne_zero_of_mul hx
  have h₂ : (Function.support fun x => u (x - 1) * v x).Finite :=
    hv.subset fun x hx => right_ne_zero_of_mul hx
  have h₃ : (Function.support fun x => u x * v (x + 1)).Finite := by
    refine (hv.preimage (f := fun x : ℤ => x + 1) (by intro a _ b _ h; simpa using h)).subset ?_
    intro x hx
    exact right_ne_zero_of_mul hx
  have shift : ∑ᶠ x, u x * v (x + 1) = ∑ᶠ x, u (x - 1) * v x := by
    rw [← finsum_comp_equiv (Equiv.addRight (1 : ℤ)) (f := fun x => u (x - 1) * v x)]
    simp
  calc ∑ᶠ x, u x * (v (x + 1) - v x)
      = ∑ᶠ x, (u x * v (x + 1) - u x * v x) := by simp only [mul_sub]
    _ = ∑ᶠ x, u (x - 1) * v x - ∑ᶠ x, u x * v x := by
        rw [finsum_sub_distrib h₃ h₁, shift]
    _ = ∑ᶠ x, (u (x - 1) * v x - u x * v x) := (finsum_sub_distrib h₂ h₁).symm
    _ = ∑ᶠ x, v x * (u (x - 1) - u x) := by congr 1; ext x; ring
```
:::
