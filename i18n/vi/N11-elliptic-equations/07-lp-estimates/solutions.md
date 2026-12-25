---
title: "Lời giải"
source: content/N11-elliptic-equations/07-lp-estimates/solutions.md
source_hash: "fec414d1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ecz-opening
1. $\partial_{11} (xy \log r) = \frac{3xy}{r^2} - \frac{2x^3 y}{r^4}$ và $\partial_{22} (xy \log r) = \frac{3xy}{r^2} - \frac{2xy^3}{r^4}$. Cả hai bị chặn. Chỉ có đạo hàm hỗn hợp là không bị chặn.
2. Tổng của hai đạo hàm này là $\frac{6xy}{r^2} - \frac{2xy}{r^2} = \frac{4xy}{r^2} = 2 \sin 2\theta$. Giá trị tuyệt đối của tổng bằng $2$ trên hai đường chéo.
3. Qua hai lần tích phân từng phần, $\int (\partial_{12} u)^2 = \int \partial_{11} u \, \partial_{22} u$, và $4ab \le (a + b)^2$. Vậy $4 \int (\partial_{12} u)^2 \le \int (\Delta u)^2$.
4. Không. Tập mà trên đó $|\partial_{12} \Phi| > t$ nằm trong $\{ r^2 < \frac{1}{2\pi t} \}$, và độ đo của tập này không vượt quá $\frac{1}{2t}$. Dù vậy, tích phân trên tập đó vẫn là vô cực.
:::

::: answer chk:ecz-cubes
1. Ở cả hai mức có một khoảng, $(0, \frac12)$, với trung bình $1$. Trung bình $\frac12$ trên $(0, 1)$ không lớn hơn $\frac12$.
2. $(0, \frac18)$. Trung bình trên $(0, 2^{-k})$ là $2 \cdot 2^{k/2}$, và $k = 3$ là số $k$ đầu tiên mà với nó trung bình này lớn hơn $4$.
3. Nếu trung bình trên $Q_0$ lớn hơn $t$, thì hình lập phương $Q_0$ sẽ phải dừng, và không có hình lập phương nào lớn hơn để chặn trung bình của nó bởi $2^n t$.
4. Cho $Q$ dừng ở mức $t$. Trung bình trên $Q$ cũng lớn hơn $s$. Vậy trong chuỗi các hình lập phương từ $Q_0$ xuống tới $Q$, có một hình đầu tiên có trung bình lớn hơn $s$. Hình này dừng ở mức $s$. Với $\mathbb{R}^n$, dùng cùng một lưới cho cả hai mức.
:::

::: answer chk:ecz-weak-bound
1. $\omega_2 = \pi$, nên công thức cho ta $\frac{1}{2\pi} \cdot \frac{2xy}{r^4}$. Gradient thuần nhất bậc $-3$ và bị chặn trên đường tròn đơn vị.
2. Trong tọa độ cực, đó là tập $r^2 < \frac{|\cos\theta \sin\theta|}{\pi t}$. Độ đo của tập này là $\frac{1}{\pi t}$. Đây là độ tăng lớn nhất mà định lý cho phép.
3. Trong @lem:ecz-cancellation cho từng $b_k$, với sự giảm được đo từ hình lập phương $Q_k$. Nếu chỉ có $\int b \, dx = 0$, thì các hàm $T b_k$ sẽ không khả tích ngoài $B_k$.
4. Tổng của các nhân tử là $-\sum_i \xi_i^2 / |\xi|^2 = -1$.
:::

::: answer chk:ecz-inequality
1. Biểu thức trong ngoặc là $6 + 12 = 18$. Vậy $\lVert Sf \rVert_{3/2} \le 18^{2/3} \lVert f \rVert_{3/2} \approx 6.87 \, \lVert f \rVert_{3/2}$.
2. $|\Delta u| \le \sqrt n \, |D^2 u|$ tại mỗi điểm, theo bất đẳng thức Cauchy-Schwarz. Với $p = 2$ và $u \in W^{2,2}(\mathbb{R}^n)$, hằng số là $1$ theo @eq:ecz-l2.
3. Không. $u = x_1^2 - x_2^2$ có $\Delta u = 0$, và $D^2 u$ là một hằng số khác $0$. Định lý cần $D^2 u$ thuộc $L^p$ ngay từ đầu.
4. Thác triển lẻ nhảy từ $-1$ lên $1$ tại mặt phẳng. Vậy nó không thuộc $W^{1,p}$.
:::

::: answer chk:ecz-variable
1. @thm:ecz-interior cần $A$ liên tục đều và eliptic, còn $b$ và $c$ bị chặn và đo được. @thm:esc-interior cần tất cả các hệ số thuộc $C^{0,\gamma}$.
2. $D^2 |x|^\alpha = \alpha |x|^{\alpha-2} \big( I + (\alpha - 2) \frac{x \otimes x}{|x|^2} \big)$. Tích với $I$ cho ta $n + \alpha - 2$, và tích với $\beta \frac{x \otimes x}{|x|^2}$ cho ta $\beta(\alpha - 1)$.
3. $\alpha = 1 - \frac28 = \frac34$, và $p < \frac{3}{5/4} = \frac{12}{5}$.
4. Trong các nửa hình lập phương: @lem:ecz-small-support cho các hàm trên $\mathbb{R}^n_+$ cần vết $0$.
:::

::: answer chk:ecz-solvability
1. Với $p < \frac32$. Nghiệm là $u = -\log |x|$, vì $\Delta \log |x| = |x|^{-2}$ trong $\mathbb{R}^3$.
2. Một tập ở xa $0$ và xa toàn bộ biên có khoảng cách dương tới biên. Vậy ta áp dụng được @thm:ecz-interior ở đó, và $u$ bị chặn.
3. $u \in L^6(U)$, nên $u^4 \in L^{3/2}(U)$ và $u \in W^{2,3/2}(U)$. Không gian này nằm trong $L^q(U)$ với mọi $q < \infty$.
:::

::: answer chk:ecz-oscillation
1. $|w - w_Q| \le |w - m| + |m - w_Q|$, và $|m - w_Q|$ không vượt quá trung bình của $|m - w|$.
2. Trung bình của hàm là $\frac12$, và $|w - \frac12| = \frac12$ ở mọi nơi. Vậy dao độ trung bình là $\frac12$. Với một hàm chỉ thị có trung bình $\lambda$, nó là $2\lambda(1 - \lambda) \le \frac12$.
3. Có. Với $x = a e^{-s}$ và $\ell = \log \frac1a$, ta có $\sqrt{\ell + s} - \sqrt\ell \le \sqrt s$. Vậy trung bình của $|w - \sqrt\ell|$ không vượt quá $\int_0^\infty \sqrt s \, e^{-s} \, ds < 1$.
4. $c_1 = \frac14 \log 2$ và $c = \frac18 \log 2 \approx 0.087$.
:::

::: answer chk:ecz-meyers
1. $\big( \frac{1}{|B|} \int_B g \, dx \big)^q \le \frac{1}{|B|} \int_B g^q \, dx$ trên cùng một hình cầu.
2. $s = 1$ và $q = 2$ với $n = 2$, còn $s = \frac65$ và $q = \frac53$ với $n = 3$.
3. $\sqrt2 \cdot \frac34 \approx 1.061$ và $4^{1/3} \cdot \frac34 \approx 1.191$.
4. $1 - \sqrt{a_0/a_1} = \frac23$, nên $\frac{a_1}{a_0} = 9$.
:::

::: answer chk:ecz-computing
1. Trung bình là $3 \le 4$. Sau một lần cắt, các phần là các ô đơn lẻ, và ô có giá trị $9$ dừng. Trung bình trên một ô là giá trị của ô đó. Vậy $g = f$ và $b = 0$.
2. Theo tích phân từng phần, tích phân của $\Delta u$ trên một chu kỳ bằng $0$.
3. Tích phân này nằm giữa $-\int f^2 \, dx$ và $0$, với mọi $f$ có trung bình $0$.
4. $6.1179 + 2 \log 2 \approx 7.504$.
:::

## Bài tập

::: solution exr:ecz-symbol
1. $|m| = |\cos\theta \sin\theta| = \frac12 |\sin 2\theta| \le \frac12$. Theo định lý Plancherel, $\lVert T_{12} f \rVert_2 \le \frac12 \lVert f \rVert_2$. Nếu $\hat f$ bằng $0$ ngoài một hình quạt nhỏ quanh đường chéo $\theta = \frac\pi4$ và hình quạt đối diện với nó, thì thương gần $\frac12$ bao nhiêu tùy ý.
2. Nhân tử là $-\frac{4\pi^2 \xi_1 \xi_2}{1 + 4\pi^2 |\xi|^2}$. Cận trên đúng của giá trị tuyệt đối của nó cũng là $\frac12$, ở vô cực trên các đường chéo. Vậy chuẩn không đổi. Số hạng $u$ chỉ làm thay đổi các tần số thấp.
:::

::: solution exr:ecz-circle-mean
Trên mặt cầu bán kính $r$, tích phân của $x_i x_j$ bằng $0$ với $i \ne j$, theo phép phản xạ $x_i \mapsto -x_i$. Với $i = j$, các tích phân của $x_1^2, \dots, x_n^2$ bằng nhau và có tổng $r^2 \cdot |\partial B_r|$. Vậy tích phân của $\frac{n x_i^2}{r^{n+2}} - \frac{1}{r^n}$ là $|\partial B_r| \, \big( \frac{1}{r^n} - \frac{1}{r^n} \big) = 0$.
:::

::: solution exr:ecz-scaling
1. $D^2 v(x) = \lambda^2 D^2 u(\lambda x)$, và phép đổi biến $y = \lambda x$ cho ta thừa số $\lambda^{-n/p}$. Điều tương tự đúng với $\Delta v$.
2. Với $v$, bất đẳng thức là $\lambda^{2 - n/p} \lVert D^2 u \rVert_p \le C \lambda^{2 - n/q} \lVert \Delta u \rVert_q$. Nếu $p \ne q$, cho $\lambda \to 0$ hoặc $\lambda \to \infty$ sao cho $\lambda^{n/p - n/q} \to 0$. Khi đó $D^2 u = 0$ với mọi $u$, và điều này sai.
:::

::: solution exr:ecz-indicator
Các trung bình trên $(0, 1)$, $(0, \frac12)$, $(0, \frac14)$, $(0, \frac18)$ là $\frac18, \frac14, \frac12, 1$.

Với $t = \frac12$, khoảng $(0, \frac18)$ dừng, và không có khoảng nào khác. Vậy $g = f$ và $b = 0$. Với $t = \frac25$, khoảng $(0, \frac14)$ dừng. Khi đó $g = \frac12$ trên khoảng này và $0$ ở ngoài, còn $b = \frac12$ trên $(0, \frac18)$, $b = -\frac12$ trên $(\frac18, \frac14)$.
:::

::: solution exr:ecz-weak-not-strong
1. Theo @eq:ecz-off-support, $Tf(x) - K(x) = \int_{(0,1)^2} (K(x - y) - K(x)) \, dy$. Với $|y| \le \sqrt2$ và $|x| \ge 4$, đoạn thẳng từ $x - y$ tới $x$ nằm ngoài $B_{|x|/2}$. Vậy hiệu không vượt quá $C|x|^{-3}$, và hàm này khả tích trên $|x| \ge 4$. Nhưng $\int_{|x| > 4} |K| \, dx = \frac2\pi \int_4^\infty \frac{dr}{r} = \infty$.
2. Độ đo của $\{ |K| > t \}$ là $\frac{1}{2\pi t} \int_0^{2\pi} |\cos\theta \sin\theta| \, d\theta = \frac{1}{\pi t}$. Cho $0 < \delta < 1$. Với $|x| \ge R = \big( \frac{C}{\delta t} \big)^{1/3}$ ta có $|Tf - K| \le \delta t$. Vậy ở ngoài $B_R$, tập $\{ |Tf| > t \}$ nằm giữa $\{ |K| > (1 + \delta) t \}$ và $\{ |K| > (1 - \delta) t \}$. Vì $t \, |B_R|$ là một bội của $t^{1/3}$, nó tiến tới $0$, và các giới hạn của $t \, |\{ |Tf| > t \}|$ nằm giữa $\frac{1}{\pi (1 + \delta)}$ và $\frac{1}{\pi (1 - \delta)}$.
:::

::: solution exr:ecz-cubes-maximal
1. Cho $x \in Q_k$, và gọi $s$ là cạnh. Hình cầu $B$ quanh $x$ với bán kính $s \sqrt n$ chứa $Q_k$. Vậy $Mf(x) \ge \frac{|Q_k|}{|B|} \, |f|_{Q_k} > \frac{t}{\omega_n n^{n/2}}$.
2. Cho $x$ nằm ngoài mọi $3Q_k$, và đặt $B = B_r(x)$. Nếu $Q_k$ gặp $B$, thì cạnh của $Q_k$ không vượt quá $r$, vì khoảng cách từ $x$ tới $Q_k$ ít nhất bằng cạnh đó. Vậy $Q_k$ nằm trong hình cầu quanh $x$ với bán kính $(1 + \sqrt n) r$. Ở ngoài các hình lập phương, $|f| \le t$, nên
$$ \int_B |f| \, dx \le t |B| + \sum_{Q_k \cap B \ne \emptyset} 2^n t \, |Q_k| \le \big( 1 + 2^n (1 + \sqrt n)^n \big) \, t \, |B| . $$
3. $|\{ Mf > Ct \}| \le \sum_k 3^n |Q_k| \le \frac{3^n}{t} \lVert f \rVert_1$ theo @eq:ecz-stop-volume.
:::

::: solution exr:ecz-best-l2
1. Biến đổi Fourier của $\partial_{ij} u$ là $-4\pi^2 \xi_i \xi_j \hat u$. Tổng các bình phương là $16\pi^4 |\xi|^4 |\hat u|^2$, tức là bình phương của biến đổi Fourier của $\Delta u$.
2. Nhân tử $\frac{\xi_1^2}{|\xi|^2}$ không vượt quá $1$. Nếu $\hat u$ là hàm thực, chẵn và bằng $0$ ngoài một hình nón nhỏ quanh trục $\xi_1$, thì thương gần $1$. Đẳng thức đòi hỏi $\big( 1 - \frac{\xi_1^4}{|\xi|^4} \big) |\xi|^4 |\hat u|^2 = 0$ hầu khắp nơi. Biểu thức trong ngoặc chỉ bằng $0$ trên trục, và trục là một tập có độ đo không. Vậy $\hat u = 0$.
:::

::: solution exr:ecz-gradient-product
Cắt $\mathbb{R}^n$ thành các hình lập phương có cạnh $2\varepsilon$ và dùng @lem:ecz-tiling với $r = \varepsilon$ trên từng hình. Lấy tổng các lũy thừa bậc $p$ và dùng bất đẳng thức Minkowski, ta được $\lVert \nabla u \rVert_p \le \varepsilon \lVert D^2 u \rVert_p + \frac C\varepsilon \lVert u \rVert_p$ với mọi $\varepsilon > 0$. Nếu $D^2 u = 0$, cho $\varepsilon \to \infty$. Nếu không, lấy $\varepsilon^2 = \lVert u \rVert_p / \lVert D^2 u \rVert_p$. Ta được $\lVert \nabla u \rVert_p^2 \le (1 + C)^2 \lVert u \rVert_p \lVert D^2 u \rVert_p$. Bây giờ dùng @thm:ecz-inequality.

Với $p = 2$: $\int |\nabla u|^2 \, dx = -\int u \, \Delta u \, dx \le \lVert u \rVert_2 \lVert \Delta u \rVert_2$.
:::

::: solution exr:ecz-reverse-power
*$|y| \ge 2r$.* Trên $B$ ta có $\frac12 |y| \le |x| \le \frac32 |y|$. Vậy giá trị lớn nhất của $g$ trên $B$ không vượt quá $3^a$ lần giá trị nhỏ nhất, và $M = 3^{aq}$ là đủ.

*$|y| < 2r$.* Khi đó $B \subset B_{3r}(0)$. Vậy trung bình của $g^q$ trên $B$ không vượt quá $3^n$ lần trung bình của nó trên $B_{3r}(0)$, và trung bình này là $\frac{n}{n - aq} (3r)^{-aq}$. Trung bình của $g$ trên $B$ ít nhất là $(3r)^{-a}$. Vậy $M = \frac{3^n n}{n - aq}$ là đủ.

Với $aq \ge n$, vế trái là vô cực với mỗi hình cầu chứa $0$. Với $a < n$, vế phải hữu hạn, nên không có $M$ nào.
:::

::: solution exr:ecz-helmholtz
1. Đặt $w = -\Phi * \operatorname{div} F$. Hàm này trơn, và $\Delta w = \operatorname{div} F$. Theo phần 2 của @prop:ecz-operator, $\partial_i w = -\sum_j \partial_{ij} (\Phi * F_j) = -\sum_j T_{ij} F_j = G_i$. Vậy $\operatorname{div} H = \operatorname{div} F - \Delta w = 0$. Cận là @eq:ecz-operator-lp.
2. $h = \nabla w_1 - G = H - H_1$ là gradient của $w_1 - w$ và có divergence $0$. Vậy $w_1 - w$ điều hòa theo bổ đề Weyl, và các thành phần của $h$ là các hàm điều hòa trong $L^p$. Theo tính chất giá trị trung bình và bất đẳng thức Hölder, $|h(x)| \le |B_r|^{-1/p} \lVert h \rVert_p \to 0$ khi $r \to \infty$.
3. Ánh xạ $F \mapsto G$ liên tục trong $L^p$ trên một tập trù mật, nên nó có thác triển. Giới hạn trong $L^p$ của các gradient là gradient của một hàm trong $W^{1,p}_{\mathrm{loc}}$: trừ đi các trung bình trên $B_1$ và dùng @cor:esm-sobolev-poincare trên các hình cầu lớn. Phương trình $\operatorname{div} H = 0$ đúng theo nghĩa yếu. Với $p = 2$, ma trận các nhân tử $\frac{\xi_i \xi_j}{|\xi|^2}$ là một phép chiếu trực giao với mọi $\xi$. Vậy $\int G \cdot H \, dx = 0$, và $F \mapsto G$ có chuẩn $1$.
:::

::: solution exr:ecz-neumann
1. Gọi $\tilde u$ là thác triển chẵn của $u$. Như trong chứng minh của @lem:ecz-half-space, nó thuộc $W^{1,p}(\mathbb{R}^n)$. Đạo hàm $\partial_i \tilde u$ là thác triển chẵn của $\partial_i u$ với $i < n$, và $\partial_n \tilde u$ là thác triển lẻ của $\partial_n u$. Các thác triển chẵn luôn thuộc $W^{1,p}$, và thác triển lẻ này cũng vậy, vì $\partial_n u$ có vết $0$. Vậy $\tilde u \in W^{2,p}(\mathbb{R}^n)$, và $\Delta \tilde u$ là thác triển chẵn của $\Delta u$. Dùng @eq:ecz-inequality.
2. Điều kiện là $A_0 \nabla u \cdot e_n = 0$. Đặt $u(x) = v(Sx)$ với $S A_0 S^T = I$. Khi đó $A_0 \nabla u(x) = A_0 S^T \nabla v(Sx) = S^{-1} \nabla v(Sx)$. Vì $S$ biến mặt phẳng $\{ x_n = 0 \}$ thành chính nó, $S^{-T} e_n$ là một bội của $e_n$. Vậy điều kiện trở thành $\partial_n v = 0$. Đây là điều kiện tự nhiên của dạng yếu. Với $\partial_n u = 0$, phép phản xạ không dùng được nếu $A_0 e_n$ không phải là một bội của $e_n$.
:::

::: solution exr:ecz-gradient-continuous
1. Theo @thm:esm-embedding với $k = 2$, ta có $W^{2,p}(U) \subset C^{1,\gamma}(\bar U)$ với $\gamma = 1 - \frac np$, và chuẩn không vượt quá $C \lVert u \rVert_{W^{2,p}(U)} \le C \lVert f \rVert_{L^p(U)}$ theo @eq:ecz-solvability.
2. Đặt $s = -\log r$ và $g = s^\beta$. Theo @exr:esc-product-laplacian với $H = x_1$, ta có $\Delta u = x_1 \big( g'' + \frac{n+1}{r} g' \big)$. Vì $|g'| \le C r^{-1} s^{\beta-1}$ và $|g''| \le C r^{-2} s^{\beta-1}$ ở gần $0$, mọi đạo hàm cấp hai của $u$ không vượt quá $C r^{-1} s^{\beta - 1}$. Tích phân của lũy thừa bậc $n$ là một bội của $\int s^{-n(1-\beta)} \frac{dr}{r} = \int s^{-n(1 - \beta)} \, ds$, và tích phân này hữu hạn vì $n(1 - \beta) > 1$. Nhưng $\partial_1 u = s^\beta + O(1)$. Với một hàm cắt $\zeta$, $\zeta u$ là nghiệm ứng với $f = -\Delta(\zeta u) \in L^n(U)$, nếu $0 \in U$.
:::

::: solution exr:ecz-corner-coefficients
1. Tại $\theta = \frac\pi2$, các giá trị là $\cos \frac{\alpha\pi}{4}$ và $c \sin \frac{\alpha\pi}{4}$. Các tích của $A$ và $\varphi'$ là $-a \alpha \sin \frac{\alpha\pi}{4}$ và $-b c \alpha \cos \frac{\alpha\pi}{4}$. Vậy $c = \cot \frac{\alpha\pi}{4}$ và
$$ \tan^2 \frac{\alpha\pi}{4} = \frac ba , \qquad \alpha = \frac4\pi \arctan \sqrt{b/a} . $$
Tại $\theta = \pi$ ta được cùng hai phương trình đó, vì $\varphi(\pi) = -\varphi(0)$.
2. Trong mỗi góc phần tư, $\varphi'' = -\alpha^2 \varphi$, nên $u$ điều hòa ở đó. Với $\eta \in C_c^\infty(B_1)$, lấy tích phân từng phần trong bốn hình quạt ngoài $B_\varepsilon$. Trên các trục, các số hạng $A \, \partial_\nu u \, \eta$ triệt tiêu nhau, vì tích của $A$ và $\varphi'$ liên tục. Đường tròn $\partial B_\varepsilon$ đóng góp không quá $C \varepsilon^{\alpha - 1} \cdot \varepsilon \to 0$. Vì $|\nabla u| \le C r^{\alpha-1}$ thuộc $L^2$, giới hạn là $\int A \nabla u \cdot \nabla \eta \, dx = 0$. Cũng theo cách đó, gradient theo từng điểm là gradient yếu, nên $u \in H^1(B_1)$.
3. Với $(1 - \alpha) p < 2$. Với $a = 4$ và $b = 1$, ta có $\alpha = 0.5903$ và ngưỡng $4.88$. Trong @eq:ecz-meyers-limit, cùng tỉ số đó cho ta $4$. Điều này phù hợp: $\arctan x \ge \frac\pi4 x$ trên $[0, 1]$, nên $\alpha \ge \sqrt{b/a}$.
4. Nếu $u \in W^{2,p}(B_1)$, thì $\nabla u \in W^{1,p}$ có cùng một vết từ hai phía trên mỗi đoạn của trục $x_2$. Nhưng các giá trị của $\frac1r \partial_\theta u = r^{\alpha-1} \varphi'$ từ hai phía có thương $\frac ba \ne 1$, và chúng khác $0$.
:::

::: solution exr:ecz-meyers-limit
1. Gọi $v(x_1, x_2)$ là hàm của @ex:ecz-radial và đặt $u(x) = v(x_1, x_2)$. Lấy ma trận của ví dụ cho hai biến đầu và $a_0$ trên đường chéo cho các biến khác. Khi đó $u$ là một nghiệm yếu trong $B_1$ với $f = 0$, và $\nabla u$ không thuộc $L^p(B_{1/2})$ với $p \ge 2 / (1 - \sqrt{a_0/a_1})$. Vậy $2 < p_0 < 2 / (1 - \sqrt{a_0/a_1})$, và vế phải tiến tới $2$.
2. Các trị riêng của $\frac{1}{a_1} A$ nằm giữa $\frac{a_0}{a_1}$ và $1$. Vậy $|E\xi| \le \big( 1 - \frac{a_0}{a_1} \big) |\xi|$. Ánh xạ $G \mapsto P(EG) + \frac{1}{a_1} PF$ là một ánh xạ co trong $L^2$, vì $C_2 = 1$, và trong $L^p$ theo giả thiết. Dãy lặp bắt đầu từ $0$ hội tụ trong cả hai không gian. Vậy các giới hạn là cùng một hàm $G \in L^2 \cap L^p$. Hàm này là một gradient, $G = \nabla w$. Với $\varphi \in C_c^\infty$ ta có $\int P(V) \cdot \nabla \varphi \, dx = \int V \cdot \nabla \varphi \, dx$. Vậy $\int (G - EG) \cdot \nabla \varphi \, dx = \frac{1}{a_1} \int F \cdot \nabla \varphi \, dx$, và đây là dạng yếu của $\operatorname{div}(A \nabla w) = \operatorname{div} F$. Gradient của $w$ thuộc $L^p$ nếu $F$ thuộc $L^p$, với $p$ gần $2$. Phần thu được chỉ phụ thuộc vào $\frac{a_0}{a_1}$ và $C_p$.
:::

::: solution exr:ecz-principal-value
1. Ta có $|K(x)| \le C|x|^{-n}$ và $|\nabla K(x)| \le C |x|^{-n-1}$. Với $\xi = 0$, biến đổi Fourier bằng $0$. Cho $\xi \ne 0$ và đặt $\rho = \frac{1}{|\xi|}$. Phần với $|x| < \rho$ là
$$ \Big| \int_{\varepsilon < |x| < \min(\rho, R)} K(x) \big( e^{-2\pi i x \cdot \xi} - 1 \big) \, dx \Big| \le \int_{|x| < \rho} C |x|^{-n} \, 2\pi |x| |\xi| \, dx = C \rho |\xi| = C . $$
Với phần $D = \{ \varepsilon' < |x| < R \}$, trong đó $\varepsilon' = \max(\varepsilon, \rho)$, đặt $z = \frac{\xi}{2|\xi|^2}$. Khi đó $e^{-2\pi i (x - z) \cdot \xi} = -e^{-2\pi i x \cdot \xi}$, nên tích phân $I$ trên $D$ thỏa mãn
$$ 2I = \int_D K(x) \, e^{-2\pi i x \cdot \xi} \, dx - \int_{D + z} K(x - z) \, e^{-2\pi i x \cdot \xi} \, dx . $$
Trên $D \cap (D + z)$, hiệu của các nhân không vượt quá $C |z| |x|^{-n-1}$, vì $|z| = \frac\rho2 \le \frac12 |x|$, và tích phân của nó không vượt quá $\frac{C|z|}{\rho} = C$. Phần còn lại nằm trong các lớp vỏ cầu có độ dày $|z|$ ở các bán kính $\varepsilon'$ và $R$, cả hai ít nhất là $\rho$. Ở đó $|K| \le C r^{-n}$, và một lớp vỏ có thể tích không vượt quá $C r^{n-1} |z|$. Vậy nó đóng góp không quá $C$.
2. Cho $f \in C_c^\infty$. Với $\varepsilon' < \varepsilon$, nhờ trung bình $0$ ta được $\big| \int_{\varepsilon' < |y| < \varepsilon} K(y) (f(x - y) - f(x)) \, dy \big| \le C \varepsilon \sup |\nabla f|$, và đại lượng này bằng $0$ ngoài một hình cầu cố định. Với $R' > R$, phần của $K$ trong $R < |y| < R'$ có cận trên đúng của giá trị tuyệt đối không vượt quá $C R^{-n}$ và có chuẩn trong $L^2$ không vượt quá $C R^{-n/2}$. Vậy tích chập của phần này với $f$ nhỏ đều và nhỏ trong $L^2$. Do đó các tích chập hội tụ đều và hội tụ trong $L^2$. Theo phần 1, các toán tử của chúng trên $L^2$ có chuẩn nhỏ hơn cùng một hằng số. Xấp xỉ $f \in L^2$ bằng các hàm trong $C_c^\infty$, ta được khẳng định.
3. Giới hạn $T$ bị chặn trên $L^2$. Nếu $f \in L^2$ bằng $0$ trên một tập mở $V$, thì với $x \in V$ các tích phân $K_{\varepsilon,R} * f(x)$ hội tụ về $\int K(x - y) f(y) \, dy$. Vậy @eq:ecz-off-support đúng. Và @eq:ecz-kernel-difference suy ra từ cận của $\nabla K$. Vậy chứng minh của @thm:ecz-weak-bound dùng được. @lem:ecz-interpolation cho ta $1 < p < 2$. Với $p > 2$, dùng đối ngẫu: toán tử liên hợp có nhân $K(-x)$, và nhân này thỏa mãn cùng các giả thiết.
:::

::: solution exr:ecz-quasiconformal
1. Gọi $s_1 \ge s_2$ là các giá trị kỳ dị của $Df$ tại một điểm có $J > 0$. Khi đó $J = s_1 s_2$, và các trị riêng của $A$ là $\frac{s_1 s_2}{s_1^2} = \frac{s_2}{s_1}$ và $\frac{s_1}{s_2}$. Giả thiết là $s_1^2 \le \kappa s_1 s_2$, nên $\frac{s_1}{s_2} \le \kappa$.
2. Các cột của $Df^T$ là $\nabla u$ và $\nabla v$. Vậy $A \nabla u = J \, Df^{-1} Df^{-T} Df^T e_1 = J \, Df^{-1} e_1 = (\partial_2 v, -\partial_1 v)$. Cũng theo cách đó, $A \nabla v = (-\partial_2 u, \partial_1 u)$. Ở nơi mà $J = 0$, giả thiết cho ta $Df = 0$, và cả hai vế bằng $0$. Với $\varphi \in C_c^\infty(B_1)$ ta được $\int A \nabla u \cdot \nabla \varphi \, dx = \int (\partial_2 v \, \partial_1 \varphi - \partial_1 v \, \partial_2 \varphi) \, dx = \int v \, (\partial_{12} \varphi - \partial_{12} \varphi) \, dx = 0$.
3. Dùng @thm:ecz-meyers cho $u$ và $v$ với $a_0 = \frac1\kappa$ và $a_1 = \kappa$. Theo bất đẳng thức Hölder, $\int_E J \, dx \le \int_E |Df|^2 \, dx \le \lVert Df \rVert_{L^p(B_{1/2})}^2 \, |E|^{1 - 2/p}$. Tích phân của $J$ trên $E$ là diện tích của $f(E)$ nếu $f$ là một đơn ánh trơn. Vậy $f$ làm méo diện tích nhiều nhất là theo một lũy thừa.
4. Các giá trị kỳ dị là $r^{\alpha-1}$ và $\alpha r^{\alpha-1}$. Vậy $\kappa = \frac1\alpha$. Và $r^{\alpha - 1} \in L^p(B_1)$ khi và chỉ khi $(1 - \alpha) p < 2$, tức là $p < \frac{2\kappa}{\kappa - 1}$. Người ta đã phỏng đoán rằng đây là ngưỡng cho mọi ánh xạ như vậy. Astala đã chứng minh điều đó [@astala1994].
:::

::: solution exr:ecz-power-bound
1. Đặt $g = r^{-\beta}$ với $0 < \beta < \frac2p$. Theo @eq:esc-product-laplacian, $\Delta (xy \, g) = xy \big( g'' + \frac5r g' \big) = -\frac12 \beta (4 - \beta) r^{-\beta} \sin 2\theta$. Một phép tính cho ta $\partial_{12} (xy \, g) = r^{-\beta} \big( 1 - \beta + \beta(\beta + 2) \frac{x^2 y^2}{r^4} \big)$, và $\frac{x^2y^2}{r^4} = \frac14 \sin^2 2\theta$. Lấy $\zeta \in C_c^\infty(\mathbb{R}^2)$ với $\zeta = 1$ trên $B_1$, và đặt $v = \zeta \, xy \, g$. Vì $\beta p < 2$, $v \in W^{2,p}(\mathbb{R}^2)$ và $T_{12}(\Delta v) = -\partial_{12} v$. Tích phân của các lũy thừa bậc $p$ trên $B_1$ là tích phân theo góc nhân với $\int_0^1 r^{1 - \beta p} \, dr = \frac{1}{2 - \beta p}$. Các phần ngoài $B_1$ vẫn bị chặn khi $\beta \to \frac2p$. Vậy thương của các chuẩn tiến tới vế phải của @eq:ecz-power-bound.
2. Với $u = r^{2-\beta}$ ta có $\Delta u = (2 - \beta)^2 r^{-\beta}$ và $\partial_{12} u = -\frac12 \beta (2 - \beta) r^{-\beta} \sin 2\theta$. Thương tiến tới $\frac{\beta}{2(2 - \beta)} \, \mu_p$ với $\beta = \frac2p$, và $\frac{\beta}{2 - \beta} = \frac{1}{p-1}$.
3. Các giá trị là:

| $p$ | $1.1$ | $2$ | $4$ | $16$ |
| --- | --- | --- | --- | --- |
| Phần 1 | $0.438$ | $0.433$ | $0.997$ | $4.172$ |
| Phần 2 | $3.228$ | $0.354$ | $0.130$ | $0.030$ |
| chuẩn | $5$ | $0.5$ | $1.5$ | $7.5$ |

Với $p$ gần $1$, số mũ $\beta$ gần $2$. Trong phần 2, Laplacian dương và gần với một khối lượng điểm, còn $\partial_{12} u$ gần với một bội của $\partial_{12} \Phi$. Đây là trường hợp xấu của @prop:ecz-endpoint với $p = 1$. Trong phần 1 với $p$ lớn, ta ở gần $xy \log r$, trường hợp xấu với $p = \infty$. Với $p < 2$, cận của phần 2 là chuẩn nhân với $\mu_p$, và $\frac2\pi < \mu_p < \frac{1}{\sqrt2}$.
:::

::: solution exr:ecz-lean-cubes
Một nửa trung bình của một phần không vượt quá trung bình của toàn bộ, vì phần kia có trung bình không âm. Từ đó $m \le 2t$, và phần còn lại là phép quy nạp trên cây.

```lean
import Mathlib

namespace Stopping

inductive Tree where
  | leaf : ℚ → Tree
  | node : Tree → Tree → Tree

def mean : Tree → ℚ
  | .leaf v => v
  | .node l r => (mean l + mean r) / 2

def Nonneg : Tree → Prop
  | .leaf v => 0 ≤ v
  | .node l r => Nonneg l ∧ Nonneg r

def stops (t : ℚ) : Tree → List ℚ
  | .leaf _ => []
  | .node l r =>
      (if t < mean l then [mean l] else stops t l) ++
      (if t < mean r then [mean r] else stops t r)

theorem mean_nonneg : ∀ s, Nonneg s → 0 ≤ mean s
  | .leaf _, h => h
  | .node l r, h => by
      have hl := mean_nonneg l h.1
      have hr := mean_nonneg r h.2
      simp only [mean]
      linarith

theorem stops_bound (t : ℚ) : ∀ s, Nonneg s → mean s ≤ t →
    ∀ m ∈ stops t s, t < m ∧ m ≤ 2 * t
  | .leaf _, _, _, m, hm => by simp [stops] at hm
  | .node l r, h, hs, m, hm => by
      have hl := mean_nonneg l h.1
      have hr := mean_nonneg r h.2
      simp only [mean] at hs
      rw [stops, List.mem_append] at hm
      rcases hm with hm | hm
      · split_ifs at hm with c
        · rw [List.mem_singleton] at hm
          subst hm
          exact ⟨c, by linarith⟩
        · exact stops_bound t l h.1 (not_lt.mp c) m hm
      · split_ifs at hm with c
        · rw [List.mem_singleton] at hm
          subst hm
          exact ⟨c, by linarith⟩
        · exact stops_bound t r h.2 (not_lt.mp c) m hm

example : stops 2 (.node (.node (.leaf 5) (.leaf 1)) (.node (.leaf 0) (.leaf 1))) = [3] := by
  norm_num [stops, mean]

end Stopping
```
:::
