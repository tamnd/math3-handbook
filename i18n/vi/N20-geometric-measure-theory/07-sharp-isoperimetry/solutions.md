---
title: "Lời giải"
source: content/N20-geometric-measure-theory/07-sharp-isoperimetry/solutions.md
source_hash: "540b22b9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:isop-opening
1. Chúng bằng nhau. Nếu các độ dài được nhân với $s$ thì $A$ và $L^2$ đều được nhân với $s^2$.
2. Nó chứng minh rằng không hình nào khác hình tròn là tốt nhất. Nó còn cần thêm rằng có một hình tốt nhất.
3. Một hình trụ mảnh có chiều dài $\ell$ và bán kính $\varepsilon$ có chu vi $2\pi\varepsilon\ell + 2\pi\varepsilon^2$. Với $\ell = \frac{1}{\varepsilon}$, số này gần $2\pi$, còn đường kính tiến đến $\infty$.
:::

::: answer chk:isop-steiner
1. Trên hình chiếu mở, mỗi lát cắt có hai khoảng, nên $N(z) = 4$. Lát cắt có độ dài $v(z) = 4\sqrt{1 - z^2}$. Vậy $E^s = \{ |t| < 2\sqrt{1 - z^2} \}$ là một hình elip có các bán trục $1$ và $2$. Chu vi của nó là $9.688$, còn $P(E) = 4\pi = 12.566$.
2. Hai hình tròn bán kính $1$ có tâm nằm trên trục $\{t = 0\}$. Chỉ có độ cao của các hình tròn thay đổi.
3. Trong ước lượng cuối cùng: hàm $g = 1_{\{v > 0\}}$ phải khả tích để $\int |g - g_\varepsilon| \to 0$.
:::

::: answer chk:isop-inequality
1. Tất cả. Ta có $T \cdot \nu_E = 1$ trên biên, và $DT = \frac1r I$ có các phần tử trên đường chéo bằng nhau.
2. Với mật độ đều, $S_f$ là ánh xạ đồng nhất. Với $4xy$, ta có $f_1(x) = 2x$. Vậy $S_1 = x^2$ và $S_2 = \frac{1}{2x} \int_0^y 4xs \, ds = y^2$.
3. Tập $E$ được cho trước với dấu bằng. Ta biết là có những tập như vậy, vì hình cầu cho dấu bằng.
:::

::: answer chk:isop-brunn-minkowski
1. Tập $A + B$ là một hình vuông có cạnh $1 + b$ và diện tích $(1 + b)^2$. Căn bậc hai là $1 + b = |A|^{1/2} + |B|^{1/2}$, nên có dấu bằng.
2. Nếu $B$ rỗng thì $A + B$ rỗng, và khẳng định $0 \ge |A|^{1/n}$ sai với $|A| > 0$.
3. Phép tịnh tiến $B$ phải cho tỉ số $\frac{|B^+|}{|B|} = \theta^+$. Tỉ số này đi từ $0$ đến $1$ và nhận mỗi giá trị nằm giữa chúng, vì nó liên tục.
:::

::: answer chk:isop-sobolev
1. Bất đẳng thức Hölder trên $\{u > t\}$ cho hàm $g$ ứng với $u$, và bất đẳng thức đẳng chu cho $\{u > t\}$. Cả hai phải là đẳng thức với hầu hết mọi $t > 0$.
2. Ta có $\lVert u \rVert_2^2 = 2\pi \int_0^1 (1 - r)^2 r \, dr = \frac\pi6$ và $\int |\nabla u| = \pi$. Khẳng định là $0.7236 \le 0.2821 \cdot \pi = 0.8862$.
3. Không. Vế trái là $(2 |B|)^{(n-1)/n}$, còn vế phải là $\frac{2 P(B)}{n \omega_n^{1/n}} = 2 |B|^{(n-1)/n}$.
:::

::: answer chk:isop-rearrangement
1. Ta có $u^* = 1_{A^*} + 1_{B^*}$, trong đó $A^*$ và $B^*$ là các hình cầu mở quanh $0$ có thể tích $|A|$ và $|B|$.
2. Tất cả. Các tập mức là các mặt cầu, $|\nabla u|$ là hằng trên mỗi mặt cầu đó, và $\nabla u \ne 0$ hầu khắp nơi trên $\{u > 0\}$.
3. Nếu một tập được phóng to $2$ lần thì trị riêng được chia cho $4$. Vậy $\lambda_1(U) \ge \frac{\pi j_{0,1}^2}{4} = 4.54$.
:::

::: answer chk:isop-first-variation
1. Ta có $\operatorname{div}_E X = n - 1$ và $X \cdot \nu_E = r$. Các đạo hàm là $(n - 1) P(B(0, r))$ và $r P(B(0, r)) = n |B(0, r)|$. Điều này phù hợp với $P(B(0, (1 + t) r)) = (1 + t)^{n-1} P(B(0, r))$.
2. Không. Trên đường tròn ngoài, $H = \frac12$. Trên đường tròn trong, pháp tuyến ngoài của hình vành khăn hướng về $0$, nên $H = -1$.
3. Cho $X = x - a$ ở gần hình cầu thứ nhất có tâm $a$, và $X = -\mu (x - b)$ ở gần hình cầu thứ hai có tâm $b$. Trong mặt phẳng, thể tích không thay đổi khi $2\pi = \mu \cdot 8\pi$, nên $\mu = \frac14$. Chu vi có đạo hàm $2\pi - \frac14 \cdot 4\pi = \pi \ne 0$. Trong $\mathbb{R}^n$, cách này cũng dùng được với $\mu = 2^{-n}$, và đạo hàm là $(n - 1) n \omega_n (1 - \frac12)$.
:::

::: answer chk:isop-neighbors
1. Tập $W$ là hình tròn $B(0, 2)$, và $P_f(W) = 2 \cdot 4\pi = 8\pi$.
2. Trong @prop:isop-functions, nơi ánh xạ Knothe phải có ánh xạ ngược trên tập đích. Với dấu bằng, nó cho $P(W) < \infty$.
3. Hai diện tích bằng nhau, nên hình đối xứng và $r_1 = r_2$. Khi đó $\frac{1}{r_3} = 0$, và vách là một đoạn thẳng.
:::

::: answer chk:isop-computing
1. Các lát cắt có độ dài $x$ với $0 \le x \le 1$ và $2 - x$ với $1 \le x \le 2$. Vậy ta được hình thoi có các đỉnh $(0, 0), (1, -\frac12), (2, 0), (1, \frac12)$. Chu vi giảm từ $2 + 2\sqrt2 = 4.828$ xuống $2\sqrt5 = 4.472$.
2. @thm:isop-steiner nói rằng chu vi không tăng. Các phép quay không làm thay đổi nó.
3. Đa giác được phóng to $2$ lần, nên trị riêng được chia cho $4$. Điều này cho $\frac{18.59}{4} = 4.65$.
:::

## Bài tập

::: solution exr:isop-rectangle
Với $A = ab$ và $L = 2(a + b)$, số đó là $\frac{\pi ab}{(a + b)^2}$. Khi $b \to 0$, nó tiến đến $0$. Với $a = b$, nó là $\frac\pi4 = 0.785$.
:::

::: solution exr:isop-best-rectangle
Ta có $\sqrt{ab} \le \frac{a + b}{2} = \frac L4$, nên $A = ab \le \frac{L^2}{16}$. Dấu bằng chỉ xảy ra khi $a = b$. Vậy hình vuông có cạnh $\frac L4$ là tốt nhất.
:::

::: solution exr:isop-parallelogram
Lát cắt ở độ cao $y \in (0, h)$ là một khoảng có độ dài $b$. Vậy tập mới là hình chữ nhật $\{ |x| < \frac b2, \ 0 < y < h \}$, sai khác một tập có độ đo không. Nếu $s \ne 0$ thì chu vi giảm từ $2b + 2h\sqrt{1 + s^2}$ xuống $2b + 2h$. Các lát cắt vốn đã là các khoảng. Vậy điều kiện cuối cùng trong @thm:isop-steiner không đủ để có dấu bằng.
:::

::: solution exr:isop-segments
Tập $A + B = \{ sp + tq : 0 \le s, t \le 1 \}$ là hình bình hành sinh bởi $p$ và $q$. Diện tích của nó là $|\det(p, q)|$. Định lý chỉ nói rằng $|A + B| \ge 0$, vì $|A| = |B| = 0$. Vậy tổng có thể lớn hơn cận này rất nhiều.
:::

::: solution exr:isop-wirtinger
Tốc độ là $1$, nên $2\pi = \int (x'^2 + y'^2)$. Do đó
$$ 2\pi - 2\mathcal{A} = \int \big( x'^2 + y'^2 - 2xy' \big) \, d\theta = \int (x'^2 - x^2) \, d\theta + \int (y' - x)^2 \, d\theta . $$
Tích phân thứ nhất ít nhất là $0$ theo @thm:fwrk-wirtinger, vì $x$ có trung bình $0$.

Cho một đường cong đơn kín có độ dài $L$. Dùng phép vị tự đưa nó về độ dài $2\pi$, dùng tham số có tốc độ $1$, và dời nó sao cho $\int x = 0$. Theo công thức Green, $\mathcal{A}$ là diện tích với một trong hai chiều của đường cong. Vậy $2A \le 2\pi$, tức là $4\pi A \le L^2$ với $L = 2\pi$. Dạng này không thay đổi qua phép vị tự.

Khi có dấu bằng, cả hai tích phân bằng $0$. Theo trường hợp dấu bằng trong bất đẳng thức Wirtinger, $x = a \cos \theta + b \sin \theta$. Khi đó $y' = x$ cho $y = a \sin \theta - b \cos \theta + c$. Đây là một đường tròn có tâm $(0, c)$. Bán kính của nó là $1$, vì độ dài là $2\pi$.
:::

::: solution exr:isop-constants
Với $n = 2$, tỉ số là $\frac{2\sqrt\pi}{2\sqrt2} = \sqrt{\pi/2} = 1.2533$. Với $n = 3$, ta có $\kappa_3 = 3 \big( \frac{4\pi}{3} \big)^{1/3} = 4.8360$, và tỉ số là $\frac{4.8360}{3.4641} = 1.3960$. Nói chung, $\omega_n = \frac{\pi^{n/2}}{\Gamma(\frac n2 + 1)}$. Theo công thức Stirling, $\Gamma \big( \frac n2 + 1 \big)^{1/n}$ chia cho $\sqrt{\frac{n}{2e}}$ tiến đến $1$. Vậy
$$ \frac{\kappa_n}{2\sqrt n} = \frac{\sqrt n}{2} \, \omega_n^{1/n} \to \frac{\sqrt n}{2} \cdot \sqrt{\frac{2\pi e}{n}} = \frac{\sqrt{2\pi e}}{2} = 2.0664 . $$
Vậy chứng minh đơn giản của N11 làm mất nhiều nhất một thừa số bị chặn trong mọi số chiều.
:::

::: solution exr:isop-concave
Gọi $K_t \subset \mathbb{R}^{n-1}$ là lát cắt ở độ cao $t$, và cho $K_s$ và $K_t$ khác rỗng. Vì $K$ lồi, $(1 - \lambda) K_s + \lambda K_t \subset K_{(1 - \lambda) s + \lambda t}$ với $0 < \lambda < 1$. Theo @thm:isop-brunn-minkowski trong $\mathbb{R}^{n-1}$ và cách thể tích thay đổi qua phép vị tự, ta có
$$ v \big( (1 - \lambda) s + \lambda t \big)^{1/(n-1)} \ge (1 - \lambda) v(s)^{1/(n-1)} + \lambda v(t)^{1/(n-1)} . $$
:::

::: solution exr:isop-box
Hai mặt trực giao với $e_i$ có diện tích $\frac{|E|}{a_i}$ mỗi mặt. Vậy theo @prop:lag-am-gm, ta có
$$ P(E) = 2 |E| \sum_i \frac{1}{a_i} \ge 2n |E| \Big( \prod_i \frac{1}{a_i} \Big)^{1/n} = 2n |E|^{(n-1)/n} . $$
Dấu bằng chỉ xảy ra nếu mọi cạnh bằng nhau, tức là với một hình lập phương. Hình cầu đơn vị nằm trong một hình lập phương có cạnh $2$. Vậy $\omega_n \le 2^n$ và $\kappa_n = n \omega_n^{1/n} \le 2n$. Cận cho các hình hộp mạnh hơn cận cho mọi tập.
:::

::: solution exr:isop-extremal
*Hàm $w = |u|$.* Đặt $p = \frac{n}{n-1}$. Chứng minh của @thm:isop-sobolev cho thấy $\lVert w \rVert_p \le \frac{1}{\kappa_n} |Dw|(\mathbb{R}^n) \le \frac{1}{\kappa_n} |Du|(\mathbb{R}^n)$, nên có dấu bằng ở cả hai bước. Lấy $g = w^{p-1} / \lVert w \rVert_p^{p-1}$ trong @eq:isop-layers. Số hạng đầu tiên là $\lVert w \rVert_p$, và số hạng cuối cùng cũng là số đó. Vậy với hầu hết mọi $t > 0$, tập $A_t = \{w > t\}$ có
$$ \int_{A_t} g \, dx = |A_t|^{1/p} \qquad \text{và} \qquad P(A_t) = \kappa_n |A_t|^{(n-1)/n} . $$
Cố định một $t$ như vậy với $|A_t| > 0$. Đẳng thức thứ nhất là dấu bằng trong bất đẳng thức Hölder cho $1_{A_t}$ và $g$. Theo @thm:lsp-holder, $g^n$ là một bội của $1_{A_t}$ hầu khắp nơi. Vậy $w$ có một giá trị $c > 0$ trên $A_t$ và bằng $0$ ở những nơi khác. Đẳng thức thứ hai và @thm:isop-equality cho thấy $A_t$ là một hình cầu $B$, sai khác một tập có độ đo không.

*Dấu của hàm.* Vậy $u = c (1_{A^+} - 1_{A^-})$ với các tập rời nhau $A^\pm$ và $|(A^+ \cup A^-) \Delta B| = 0$. Theo @thm:fper-coarea, $|Du|(\mathbb{R}^n) = c P(A^+) + c P(A^-)$. Cùng với @thm:isop-inequality, dấu bằng đối với $u$ dẫn đến
$$ \big( |A^+| + |A^-| \big)^{1/p} \ge |A^+|^{1/p} + |A^-|^{1/p} . $$
Với $a, b > 0$ và $p > 1$, ta có $(a + b)^{1/p} < a^{1/p} + b^{1/p}$. Vậy một trong hai tập có độ đo không, và $u = \pm c \, 1_B$ hầu khắp nơi.
:::

::: solution exr:isop-lp
Theo công thức bánh nhiều tầng, $\int |u|^p = \int_0^\infty p t^{p-1} |\{|u| > t\}| \, dt$. Độ đo của các tập trên mức của $u^*$ cũng như vậy, nên các chuẩn bằng nhau.

Với khẳng định thứ hai, ta có thể lấy $u, v \ge 0$, vì $\big| |u| - |v| \big| \le |u - v|$. Trước hết cho $p > 1$. Với các số $a, b \ge 0$, ta có
$$ \big( (a - b)^+ \big)^p = p (p - 1) \int_0^\infty \int_0^\infty \tau^{p-2} \, 1_{\{ a > s + \tau, \ b \le s \}} \, ds \, d\tau . $$
Thật vậy, với $a > b$ và $\tau < a - b$, tập các $s$ là một khoảng có độ dài $a - b - \tau$, và $\int_0^c \tau^{p-2} (c - \tau) \, d\tau = \frac{c^p}{p(p-1)}$. Đặt $A = \{u > s + \tau\}$ và $B = \{v > s\}$. Khi đó
$$ |\{ u > s + \tau, \ v \le s \}| = |A| - |A \cap B| \ge |A| - \min(|A|, |B|) = |\{ u^* > s + \tau, \ v^* \le s \}| . $$
Bước cuối cùng đúng vì các tập trên mức của $u^*$ và $v^*$ là các hình cầu quanh $0$, nên một tập chứa tập kia. Ta lấy tích phân và được $\int ((u^* - v^*)^+)^p \le \int ((u - v)^+)^p$. Đổi chỗ $u$ và $v$, rồi cộng lại. Với $p = 1$, dùng $(a - b)^+ = \int_0^\infty 1_{\{a > s \ge b\}} \, ds$ theo cùng một cách.
:::

::: solution exr:isop-product
Theo định lý Tonelli, $\int uv = \int_0^\infty \int_0^\infty |\{u > s\} \cap \{v > t\}| \, ds \, dt$. Độ đo của giao không quá $\min(|\{u > s\}|, |\{v > t\}|)$. Với $u^*$ và $v^*$, hai tập là các hình cầu quanh $0$, nên giá trị nhỏ nhất này là độ đo của giao. Do đó $\int uv \le \int u^* v^*$.
:::

::: solution exr:isop-rope
Lấy đối xứng miền qua bờ nước. Miền này và ảnh của nó cùng nhau có biên với độ dài không quá $2L$, vì bờ nước nằm ở trong. Nếu diện tích của miền là $A$ thì @thm:isop-inequality với $n = 2$ cho $4\pi \cdot 2A \le (2L)^2$, nên $A \le \frac{L^2}{2\pi}$. Một nửa hình tròn có tâm trên bờ nước và bán kính $\frac L\pi$ có diện tích $\frac\pi2 \cdot \frac{L^2}{\pi^2} = \frac{L^2}{2\pi}$. Theo @thm:isop-equality, chỉ có các nửa hình tròn loại này cho dấu bằng. Miền tốt nhất có diện tích gấp đôi diện tích $\frac{L^2}{4\pi}$ mà sợi dây bao quanh được khi không có bờ nước.
:::

::: solution exr:isop-random
Các thương cho các hạt giống từ $1$ đến $5$ là $0.9944$, $0.9992$, $0.9997$, $0.9990$ và $0.9916$. Thương của chính đa giác hình chữ L là $\frac{4\pi \cdot 5}{144} = 0.4363$.

Nếu ta chỉ dùng hai trục thì sau một bước theo mỗi hướng, tập này đối xứng qua cả hai trục. Nó là một dấu cộng có $12$ đỉnh. Các lát cắt của nó theo cả hai hướng là các khoảng có trung điểm $0$, nên các bước tiếp theo không làm nó thay đổi. Chu vi vẫn là $12$, và thương là $0.4363$. Vậy một tập mà không bước nào theo hai hướng làm thay đổi có thể khác xa một hình tròn.
:::

::: solution exr:isop-wulff-max
Điều kiện $x \cdot \nu < \max(|\nu_1|, |\nu_2|)$ với mọi $\nu$ có nghĩa là $|x_1| + |x_2| < 1$. Nếu điều này đúng thì $x \cdot \nu \le (|x_1| + |x_2|) \max(|\nu_1|, |\nu_2|)$. Với chiều ngược lại, lấy bốn hướng $\nu = \frac{1}{\sqrt2} (\pm1, \pm1)$. Vậy $W$ là một hình vuông đứng trên một đỉnh của nó và có diện tích $2$. Nó có bốn cạnh với độ dài $\sqrt2$, trên đó $f = \frac{1}{\sqrt2}$, nên $P_f(W) = 4 = 2|W|$.

@thm:isop-wulff nói rằng $P_f(E) \ge 2\sqrt2 \, |E|^{1/2}$. Với hình tròn đơn vị, $P_f = 8 \int_0^{\pi/4} \cos \theta \, d\theta = 4\sqrt2 = 5.657$, và cận là $2\sqrt{2\pi} = 5.013$. Với hình vuông có cạnh $1$ và các cạnh song song với các trục, $P_f = 4$, và cận là $2.828$. Với trọng số này, hình vuông đó kém hơn hình tròn.
:::

::: solution exr:isop-half-space
Gọi $R$ là phép đối xứng qua $\partial H$, và đặt $F = E \cup R(E)$, nên $|F| = 2|E|$. Ta có thể giả sử $P(E; H) < \infty$. Cho $X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$ với $|X| \le 1$, và đặt $Y = X + R \circ X \circ R$. Divergence của $R \circ X \circ R$ là $(\operatorname{div} X) \circ R$. Vậy $\int_F \operatorname{div} X = \int_E \operatorname{div} Y$. Ta có $|Y| \le 2$, và $Y_n(x) = X_n(x) - X_n(Rx)$. Vậy có một số $C$ với $|Y_n(x)| \le C x_n$ trên $H$.

Với $\varepsilon > 0$, đặt $\eta_\varepsilon(x) = \min \big( (\frac{x_n}{\varepsilon} - 1)^+, 1 \big)$. Trường $\eta_\varepsilon Y$ trên $H$ là Lipschitz với giá compact trong $H$, và độ dài của nó không quá $2$. Vậy
$$ 2 P(E; H) \ge \int_E \operatorname{div}(\eta_\varepsilon Y) \, dx = \int_E \eta_\varepsilon \operatorname{div} Y \, dx + \frac1\varepsilon \int_{E \cap \{\varepsilon < x_n < 2\varepsilon\}} Y_n \, dx . $$
Trong tích phân cuối cùng, $\frac1\varepsilon |Y_n| \le 2C$, và $Y$ có giá bị chặn, nên nó tiến đến $0$ cùng với $\varepsilon$. Tích phân trước nó tiến đến $\int_E \operatorname{div} Y = \int_F \operatorname{div} X$. Cận trên đúng trên các $X$ cho $P(F) \le 2 P(E; H)$. Dùng @thm:isop-inequality, ta được
$$ P(E; H) \ge \tfrac12 \kappa_n (2|E|)^{(n-1)/n} = 2^{-1/n} \kappa_n |E|^{(n-1)/n} . $$
Với nửa hình cầu $E = B(0, r) \cap H$, tập $F$ là một hình cầu, sai khác một tập có độ đo không, và $P(E; H) = \frac12 P(F)$. Vậy có dấu bằng.
:::

::: solution exr:isop-double-bubble
Cho mỗi cung $\gamma_i$ có tốc độ $1$ từ $p$ đến $q$. Đặt $\tau_i = \gamma_i'$, gọi $N_i$ là $\tau_i$ quay một góc $90°$ sang trái, và viết $\gamma_i'' = k_i N_i$. Cho $\Gamma_1$ là cung bên trái, $\Gamma_3$ là vách và $\Gamma_2$ là cung bên phải. Nếu các điểm chuyển động theo trường $X$ thì độ dài của $\Gamma_i$ có đạo hàm $\int \tau_i \cdot (X \circ \gamma_i)' \, ds$. Ta lấy tích phân từng phần. Vậy độ dài tổng cộng có đạo hàm
$$ \delta L = \sum_i \big( X(q) \cdot \tau_i(q) - X(p) \cdot \tau_i(p) \big) - \sum_i \int_{\Gamma_i} k_i \, X \cdot N_i \, ds . $$
Đặt $I_i = \int_{\Gamma_i} X \cdot N_i \, ds$. Theo @eq:isop-volume-variation, diện tích của miền bên trái và của miền bên phải có các đạo hàm $\delta A_1 = I_1 - I_3$ và $\delta A_2 = I_3 - I_2$. Phiếm hàm tuyến tính $\delta L$ bằng $0$ ở những nơi $\delta A_1$ và $\delta A_2$ bằng $0$. Vậy theo đại số tuyến tính, $\delta L = \lambda_1 \, \delta A_1 + \lambda_2 \, \delta A_2$ với hai số $\lambda_1, \lambda_2$ và với mọi $X$.

*Các cung.* Lấy các trường bằng $0$ ở gần $p$ và $q$ mà giá chỉ gặp một cung. Ta được $-k_1 = \lambda_1$, $-k_3 = \lambda_2 - \lambda_1$ và $-k_2 = -\lambda_2$. Vậy các độ cong là hằng, mỗi cung là một phần của một đường tròn hay của một đường thẳng, và $k_1 + k_2 + k_3 = 0$.

*Các đỉnh.* Bây giờ các tích phân ở hai vế bằng nhau với mọi $X$. Phần còn lại là $X(q) \cdot \sum_i \tau_i(q) - X(p) \cdot \sum_i \tau_i(p) = 0$ với mọi $X$. Vậy $\sum_i \tau_i(p) = 0$ và $\sum_i \tau_i(q) = 0$. Từ $|\tau_1 + \tau_2|^2 = |\tau_3|^2 = 1$ ta được $\tau_1 \cdot \tau_2 = -\frac12$, và điều tương tự đúng cho các cặp khác. Vậy mọi góc là $120°$.

*Các bán kính.* Các bán kính là $r_i = \frac{1}{|k_i|}$. Trong ba số có tổng $0$, có một số mà giá trị tuyệt đối bằng tổng các giá trị tuyệt đối của hai số kia. Tại $p$, cho vách tạo góc $\theta$ với đoạn thẳng từ $p$ đến $q$. Các cung ngoài tạo các góc $\theta + 120°$ và $\theta - 120°$. Cả ba góc nằm giữa $-180°$ và $180°$, nên $|\theta| < 60°$, và hai góc ngoài có dấu ngược nhau. Một cung tròn bắt đầu ở bên trái đoạn thẳng thì cong về bên phải, và ngược lại. Vậy $k_1$ và $k_2$ có dấu ngược nhau. Cho $r_1 \le r_2$. Khi đó $|k_3| = |k_1| - |k_2|$. Đây là @eq:isop-bubble-radii.
:::

::: solution exr:isop-lean
Nếu một thừa số bằng $0$ thì vế trái bằng $0$. Trong trường hợp còn lại, logarit là hàm lõm, nên $\frac1n \sum_i \log a_i \le \log \big( \frac1n \sum_i a_i \big)$. Lấy hàm mũ của cả hai vế và nhân với $n$. Mathlib có bất đẳng thức có trọng số, và ta dùng nó với các trọng số $\frac1n$.

```lean
import Mathlib.Analysis.MeanInequalities

theorem mul_geom_mean_le_sum {ι : Type*} [Fintype ι] [Nonempty ι]
    (a : ι → ℝ) (ha : ∀ i, 0 ≤ a i) :
    Fintype.card ι * (∏ i, a i) ^ (1 / (Fintype.card ι : ℝ)) ≤ ∑ i, a i := by
  have hn : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  have h := Real.geom_mean_le_arith_mean_weighted Finset.univ
    (fun _ => 1 / (Fintype.card ι : ℝ)) a (fun _ _ => by positivity)
    (by simp [hn.ne']) (fun i _ => ha i)
  rw [Real.finsetProd_rpow _ _ (fun i _ => ha i), ← Finset.mul_sum] at h
  calc Fintype.card ι * (∏ i, a i) ^ (1 / (Fintype.card ι : ℝ))
      ≤ Fintype.card ι * (1 / (Fintype.card ι : ℝ) * ∑ i, a i) :=
        mul_le_mul_of_nonneg_left h hn.le
    _ = ∑ i, a i := by field_simp
```
:::

::: solution exr:isop-fuglede
Đặt $a = \int_0^{2\pi} u^2 \, d\theta$ và $b = \int_0^{2\pi} u'^2 \, d\theta$. Viết $u = \sum_k c_k e^{ik\theta}$, nên $a = 2\pi \sum_k |c_k|^2$ và $b = 2\pi \sum_k k^2 |c_k|^2$. Vì $|u| \le \frac1{10}$, ta có $a \le \frac{2\pi}{100}$.

*Bước 1: các hệ số $c_0$ và $c_{\pm1}$ nhỏ.* Diện tích là $\frac12 \int (1 + u)^2 = \pi$, nên $\int u = -\frac a2$ và $2\pi |c_0|^2 = \frac{a^2}{8\pi} \le 0.0025 \, a$. Khối tâm là $0$, nên $\int (1 + u)^3 e^{-i\theta} \, d\theta = 0$. Điều này cho $3 \int u e^{-i\theta} = -\int (3u^2 + u^3) e^{-i\theta}$, và
$$ 2\pi |c_1| \le \int \Big( u^2 + \frac{|u|^3}{3} \Big) \, d\theta \le \frac{31}{30} \, a , \qquad 2\pi \big( |c_1|^2 + |c_{-1}|^2 \big) \le \frac1\pi \Big( \frac{31}{30} \Big)^2 a^2 \le 0.0214 \, a . $$

*Bước 2: số $a$ nhỏ hơn một số gần bằng $\frac b4$.* Các hệ số khác có $k^2 \ge 4$. Vậy $b \ge 4 (1 - 0.0025 - 0.0214) \, a \ge 3.9 \, a$.

*Bước 3: độ dài.* Với $x \ge 0$, ta có $\sqrt{1 + x} \ge 1 + \frac x2 - \frac{x^2}{8}$. Với $\rho = 1 + u$, $0.9 \le \rho \le 1.1$ và $u'^2 \le 0.01$, ta có
$$ \sqrt{\rho^2 + u'^2} \ge \rho + \frac{u'^2}{2\rho} - \frac{u'^4}{8 \rho^3} \ge 1 + u + \Big( \frac{1}{2.2} - \frac{0.01}{8 \cdot 0.9^3} \Big) u'^2 \ge 1 + u + 0.452 \, u'^2 . $$
Ta lấy tích phân và dùng $\int u = -\frac a2 \ge -\frac{b}{7.8}$. Vậy $P(E) - 2\pi \ge \big( 0.452 - \frac{1}{7.8} \big) b \ge 0.32 \, b \ge \frac b4$.

*Bước 4: diện tích của phần khác nhau.* Ta có
$$ |E \Delta D| = \int_0^{2\pi} \Big| u + \frac{u^2}{2} \Big| \, d\theta \le 1.05 \int_0^{2\pi} |u| \, d\theta \le 1.05 \sqrt{2\pi a} . $$
Vậy $|E \Delta D|^2 \le 6.93 \, a \le \frac{6.93}{3.9} \, b \le 1.78 \, b \le \frac{1.78}{0.32} (P(E) - 2\pi) \le 8 \, (P(E) - 2\pi)$.
:::
