---
title: "Lời giải"
source: content/N24-integral-equations/08-riemann-hilbert/solutions.md
source_hash: "15c24f58"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rhpr-opening
1. Trong @eq:rhpr-first, giá trị tại $\infty$ là $c_1$. Vậy $c_1 = 0$, và các nghiệm là $\Phi = c_0$ ở phía trong và $\Phi(z) = \frac{c_0}{z}$ ở phía ngoài.
2. Bây giờ chuỗi ở phía ngoài có thể có thêm số hạng $b_1 z$. Các phương trình là $a_n = b_{n+1}$ với $n \ge 0$ và $b_{n+1} = 0$ với $n < 0$. Vậy $a_0 = b_1 = c$, và mọi hệ số còn lại bằng 0. Các nghiệm là $\Phi = c$ ở phía trong và $\Phi(z) = cz$ ở phía ngoài.
3. Các hệ số của $g$ là $g_3 = 1$ và $g_{-3} = -1$, và $g_{-1} = 0$. Vậy có một nghiệm. Ở phía trong, nghiệm này là $\Phi(z) = z^3$. Ở phía ngoài, $b_{-1} = -g_{-3} = 1$, nên $\Phi(z) = \frac1z$. Kiểm tra: $t^{-2} \cdot t^{-1} + t^3 - t^{-3} = t^3$.
:::

::: answer chk:rhpr-index
1. Các cực điểm là 2 và $-2$. Đường tròn đơn vị không chứa cực điểm nào ở phía trong, nên chỉ số là 0. Đường tròn $|t| = 3$ chứa cả hai cực điểm ở phía trong, nên chỉ số là $-2$.
2. Lôgarit chính liên tục trong nửa mặt phẳng bên phải. Vậy $\operatorname{Log} G$ là một lôgarit liên tục trên $\Gamma$, và phần 5 của @prop:rhpr-index cho chỉ số 0.
3. Theo phần 5 của @prop:rhpr-index, khi đó hàm $t$ sẽ có chỉ số 0. Nhưng chỉ số của hàm này là 1.
:::

::: answer chk:rhpr-homogeneous
1. Chỉ số bằng 0, và $X = 5$ ở phía trong và $X = 1$ ở phía ngoài. Các nghiệm bị chặn ở vô cực là $5c$ ở phía trong và $c$ ở phía ngoài.
2. Không điểm 3 nằm ở phía ngoài, và cực điểm $-\frac12$ nằm ở phía trong. Vậy $\kappa = -1$, và $X(z) \sim z$ khi $|z|$ lớn. Ta viết $G(t) = \frac{t - 3}{2} \cdot \frac{1}{t + 1/2}$. Vậy $X(z) = \frac{z - 3}{2}$ ở phía trong và $X(z) = z + \frac12$ ở phía ngoài.
3. Chỉ khi $\kappa = 0$. Nghiệm là $XP$, và $P$ không có không điểm, nên $P$ là một hằng số $c \ne 0$. Khi đó $z^\kappa \Phi(z) \to c$, và để $\Phi$ có một giới hạn hữu hạn khác 0 thì cần $\kappa = 0$.
:::

::: answer chk:rhpr-nonhomogeneous
1. Theo @thm:rhpr-nonhomogeneous, có $-\kappa - 1 = 3$ điều kiện đối với một nghiệm bị chặn và $-\kappa = 4$ điều kiện đối với một nghiệm có $\Phi(\infty) = 0$.
2. Ở đây $\kappa = -1$, $X = 1$ ở phía trong và $X = z$ ở phía ngoài. Vậy $\frac{g}{X^+} = g$, và $\Psi = z$ ở phía trong và $\Psi(z) = -\frac1z$ ở phía ngoài. Nghiệm là $\Phi = z$ ở phía trong và $\Phi = -1$ ở phía ngoài. Nghiệm này có $\Phi(\infty) = -1 \ne 0$.
3. Có. Đa thức $P$ được phép là hằng số. Vì $X(z_0) \ne 0$, ta lấy $P = -\Psi(z_0)$.
:::

::: answer chk:rhpr-dominant
1. Ta có $a + b = 2t^2$ và $a - b = 2$, nên $G(t) = t^{-2}$ và $\kappa = -2$. Có hai điều kiện đối với $f$.
2. Ở đây $a = t$ và $b = 1$, nên $a^2 - b^2 = t^2 - 1$ không có không điểm trên đường tròn $|t| = \frac12$. Hàm $G(t) = \frac{t - 1}{t + 1}$ có không điểm và cực điểm ở phía ngoài. Vậy $\kappa = 0$. Với mỗi $f$ có đúng một nghiệm.
3. Tại một điểm như vậy, $G = 0$. Nghiệm chính tắc dùng $\log G$, và @exr:rhpr-zero cho thấy rằng các số đếm là sai đối với một hệ số có không điểm.
:::

::: answer chk:rhpr-arcs
1. Từ $e^{2\pi i\gamma} = i$ ta được $\gamma = \frac14$. Trong lớp $\{-1, 1\}$, nghiệm chính tắc là $(z + 1)^{3/4} (z - 1)^{1/4}$. Hàm này bằng 0 tại cả hai đầu mút, và $\kappa = -1$.
2. Ta có thể lấy $h$ là hàm thực. Khi đó $\frac{h(a)}{2\pi i}$ và $\frac{h(b)}{2\pi i}$ là số ảo, nên $\operatorname{Re} \gamma_c = n_c$. Cả hai quy tắc cho $n_c$ đều cho $n_c = 0$. Vậy $\kappa = 0$, và các nghiệm bị chặn ở vô cực là $cX$, một không gian có số chiều 1.
3. Có. Điều kiện là $\int_{-1}^1 \frac{x}{\sqrt{1 - x^2}} \, dx = 0$, và điều kiện này đúng vì hàm dưới dấu tích phân là hàm lẻ.
:::

::: answer chk:rhpr-hilbert
1. Đây là trường hợp $\lambda = 1$ và $c = \operatorname{Re} t^2$. Một nghiệm là $z^2$, và bài toán thuần nhất có các nghiệm $ia$ với $a \in \mathbb{R}$. Vậy $F(z) = z^2 + ia$.
2. Ta có $\kappa = 2$, nên có 5 tham số thực. Với $h_0, h_1 \in \mathbb{C}$ và $h_2 \in i\mathbb{R}$, các nghiệm là $F(z) = h_0 + h_1 z + h_2 z^2 - \overline{h_1} z^3 - \overline{h_0} z^4$.
3. Hàm $\lambda = \bar\ell$ có chỉ số $\kappa = -2$, nên có $-2\kappa - 1 = 3$ điều kiện thực.
:::

::: answer chk:rhpr-matrix
1. Bài toán này gồm hai bài toán riêng lẻ có các chỉ số 1 và $-2$. Đó là các chỉ số riêng. Một phân tích là $X^+ = \operatorname{diag} \big( \frac{2}{t + 3}, 1 \big)$ và $X^- = \operatorname{diag} \big( 1 - \frac{1}{2t}, 1 \big)$, với $\operatorname{diag}(t, t^{-2})$ ở giữa.
2. Theo @eq:rhpr-count với $m = -1$, số chiều là $2 + 0 + 0 = 2$. Trong các biến $u_j$, bài toán thứ ba có chỉ số $-3$, nên có 3 điều kiện đối với $g$.
3. Ma trận $t^k G$ có cùng các nhân tử, với $t^{\kappa_j + k}$ ở giữa. Vậy các chỉ số riêng là $\kappa_j + k$.
:::

::: answer chk:rhpr-small-norm
1. Ta cần $\|\Delta F\| \le \delta \|F\|$, và để có điều này thì $|AB|_F \le |A| \, |B|_F$ là đủ. Vì $|A| \le |A|_F$, điều kiện $|\Delta| < 1$ yếu hơn $|\Delta|_F < 1$. Với $\Delta = \delta I$, số thứ nhất là $\delta$ và số thứ hai là $\delta \sqrt N$.
2. Nghiệm là $\Phi = 1$ ở phía trong và $\Phi(z) = \frac{1}{1 + \delta / z}$ ở phía ngoài. Hàm này chỉnh hình khi $|z| > 1$, vì $|\delta| < 1$. Hai số hạng đầu là 1 và $T1 = -P_-(\frac\delta t) = -\frac\delta t$. Đó là hai số hạng đầu của chuỗi hình học.
3. Theo @eq:rhpr-small-split, các chuẩn $\|\Phi^+ - I\|$ và $\|\Phi^- - I\|$ không quá $\|\Delta\Phi^-\|$. Vậy $\|\Delta\Phi^-\| \le \|\Delta\| + \|\Delta(\Phi^- - I)\| \le \|\Delta\| + \delta \|\Delta\Phi^-\|$, và $\|\Delta\Phi^-\| \le \frac{\|\Delta\|}{1 - \delta}$. Vì $|\Delta|_F \le \sqrt N |\Delta|$, ta có $\|\Delta\|^2 \le \frac{\eta}{2\pi} N\delta^2$. Do đó $\|\Phi^+ - I\| \le \frac{\delta}{1 - \delta} \sqrt{\frac{N\eta}{2\pi}}$.
:::

## Bài tập

::: solution exr:rhpr-index-rational
1. Ta đếm bằng phần 4 của @prop:rhpr-index. Ở phía trong đường tròn đơn vị có không điểm $\frac12$ và cực điểm 0 cấp 3. Vậy $\kappa = 1 - 3 = -2$.
2. Ở phía trong $|t| = 3$ có cả hai không điểm, nên $\kappa = 2 - 3 = -1$.
3. Không. Các hàm $G(rt)$ trên đường tròn đơn vị phụ thuộc liên tục vào $r > 0$. Theo phần 3 của @prop:rhpr-index, chỉ số là hằng số trên mỗi khoảng của $r$ mà trong đó $G(rt)$ không có không điểm. Chỉ số chỉ có thể nhảy tại $r = \frac12$ và $r = 2$: đầu tiên nó là $-3$, sau đó là $-2$, sau đó là $-1$.
:::

::: solution exr:rhpr-t-squared
1. Với @eq:rhpr-two-series, phương trình là $a_n = b_{n-2}$, trong đó $a_n = 0$ với $n < 0$ và $b_n = 0$ với $n > 0$. Vậy $a_n = 0$ với $n \ge 3$, $b_n = 0$ với $n \le -3$, và các số $a_0 = b_{-2}$, $a_1 = b_{-1}$, $a_2 = b_0$ là tự do. Các nghiệm là
$$ \Phi(z) = c_0 + c_1 z + c_2 z^2 \quad \text{ở phía trong} , \qquad \Phi(z) = \frac{c_0}{z^2} + \frac{c_1}{z} + c_2 \quad \text{ở phía ngoài} . $$
Có $3 = \kappa + 1$ hằng số tự do.
2. Ta cần $\Phi(\infty) = c_2 = 0$ và $\Phi(0) = c_0 = 1$. Còn lại một hằng số: $\Phi(z) = 1 + c_1 z$ ở phía trong và $\Phi(z) = \frac{1}{z^2} + \frac{c_1}{z}$ ở phía ngoài.
:::

::: solution exr:rhpr-additive
1. Hàm $\frac{1}{z - 3}$ chỉnh hình trong hình tròn đơn vị. Vậy $\Phi(z) = \frac{1}{z - 3}$ ở phía trong và $\Phi = 0$ ở phía ngoài.
2. Bây giờ $\frac{1}{z - 3}$ chỉnh hình ở phía ngoài đường tròn và tiến tới 0 ở vô cực. Vậy $\Phi = 0$ ở phía trong và $\Phi(z) = -\frac{1}{z - 3}$ ở phía ngoài.

Theo phần 4 của @thm:plem-boundary-values, chỉ có một nghiệm có $\Phi(\infty) = 0$. Vế phải là cùng một hàm trong cả hai phần, nhưng câu trả lời phụ thuộc vào vị trí của cực điểm.
:::

::: solution exr:rhpr-zero
1. Đặt $Q = \Phi$ ở phía trong và $Q(z) = (z - 1)\Phi(z)$ ở phía ngoài. Cả hai giới hạn của $Q$ trên đường tròn đều là $\Phi^+(t) = (t - 1)\Phi^-(t)$. Vậy $Q$ là hàm nguyên theo @lem:plem-glue. Khi $|z|$ lớn, ta có $|Q(z)| \le M|z|$, nên $Q$ là một đa thức bậc không quá 1. Từ phía ngoài, $Q(1) = 0 \cdot \Phi^-(1) = 0$. Vậy $Q(z) = c(z - 1)$, và
$$ \Phi(z) = c(z - 1) \quad \text{ở phía trong} , \qquad \Phi(z) = c \quad \text{ở phía ngoài} . $$
Các hàm này là nghiệm. Số chiều là 1.
2. Hệ số $t - (1 - \varepsilon)$ có không điểm ở phía trong, nên $\kappa = 1$ và số chiều là 2. Hệ số $t - (1 + \varepsilon)$ có không điểm ở phía ngoài, nên $\kappa = 0$ và số chiều là 1. Với $\varepsilon = 0$, đường cong $G(\Gamma)$ đi qua 0, và ở đó không thể định nghĩa chỉ số.
3. Cho $\Phi$ là một nghiệm. Hàm $k(z) = \big( 1 - \frac1z \big)^{1/2}$ chỉnh hình khi $|z| > 1$, vì $\operatorname{Re}(1 - \frac1z) > 0$. Hàm này liên tục đến tận đường tròn và ở đó có các giá trị của $g$. Đặt $Q = \Phi$ ở phía trong và $Q(z) = (z - 1)\Phi(z) + k(z)$ ở phía ngoài. Các giới hạn trên đường tròn trùng nhau, nên $Q$ là hàm nguyên, và $Q$ là một đa thức, vì nó có bậc hữu hạn ở vô cực. Từ phía ngoài, $Q(1) = 0$. Vậy với $z$ ở phía ngoài và gần 1
$$ |k(z)| = |Q(z) - (z - 1)\Phi(z)| \le M|z - 1| . $$
Nhưng $|k(z)| = |z|^{-1/2} |z - 1|^{1/2}$, và số này lớn hơn nếu $z$ đủ gần 1. Vậy không có nghiệm.

Nếu $G$ không có không điểm và $\kappa \ge -1$, thì có nghiệm với mỗi $g$. Không điểm của $G$ trên đường cong làm mất tính chất này, mặc dù bài toán thuần nhất trông có vẻ vô hại.
:::

::: solution exr:rhpr-rational-factor
1. Theo @prop:rhpr-index, $\kappa = m - n$. Đặt
$$ X(z) = c \, \frac{\prod_{j=1}^p (z - c_j)}{\prod_{j=1}^q (z - d_j)} \quad \text{ở phía trong} , \qquad X(z) = \frac{\prod_{j=1}^n (z - b_j)}{\prod_{j=1}^m (z - a_j)} \quad \text{ở phía ngoài} . $$
Khi đó $X^+ = GX^-$. Hàm ở phía trong có các không điểm và cực điểm nằm ở phía ngoài, và hàm ở phía ngoài có các không điểm và cực điểm nằm ở phía trong. Khi $z \to \infty$, ta có $z^{m-n} X(z) \to 1$. Vậy $X$ là nghiệm chính tắc theo tính duy nhất trong @thm:rhpr-canonical.
2. Ta có $G(t) = \frac32 \cdot \frac{t - 1/3}{t (t + 1/2)} \cdot (t - 2)$. Vậy $\kappa = 1 - 2 = -1$, và
$$ X(z) = \tfrac32 (z - 2) \quad \text{ở phía trong} , \qquad X(z) = \frac{z \big( z + \frac12 \big)}{z - \frac13} \quad \text{ở phía ngoài} . $$
3. Ta có $\frac{g}{X^+} = \frac{2}{3t(t - 2)} = \frac13 \big( \frac{1}{t - 2} - \frac1t \big)$. Số hạng thứ nhất ứng với phía trong, và số hạng thứ hai ứng với phía ngoài. Vậy $\Psi(z) = \frac{1}{3(z - 2)}$ ở phía trong và $\Psi(z) = \frac{1}{3z}$ ở phía ngoài. Vì $\kappa = -1$, có đúng một nghiệm, $\Phi = X\Psi$:
$$ \Phi(z) = \tfrac12 \quad \text{ở phía trong} , \qquad \Phi(z) = \frac{2z + 1}{2(3z - 1)} \quad \text{ở phía ngoài} . $$
Kiểm tra: $G\Phi^- + \frac1t = \frac{(3t - 1)(t - 2)}{t(2t + 1)} \cdot \frac{2t + 1}{2(3t - 1)} + \frac1t = \frac{t - 2}{2t} + \frac1t = \frac12$.
:::

::: solution exr:rhpr-conditions
1. Ta có $\kappa = -3$, $X = 1$ ở phía trong và $X = z^3$ ở phía ngoài. Theo @thm:rhpr-nonhomogeneous, các điều kiện là $\int_\Gamma g \, d\tau = 0$ và $\int_\Gamma g \, \tau \, d\tau = 0$.
2. Theo công thức Cauchy, $\frac{1}{2\pi i} \int_\Gamma g \, d\tau = 1 + p$ và $\frac{1}{2\pi i} \int_\Gamma g \, \tau \, d\tau = \frac12 + q$. Vậy $p = -1$ và $q = -\frac12$. Khi đó
$$ g(t) = \frac{1}{t - \frac12} - \frac1t - \frac{1}{2t^2} = \frac{1}{4t^2 \big( t - \frac12 \big)} . $$
Hàm này chỉnh hình ở phía ngoài $\Gamma$ và tiến tới 0 ở vô cực. Vậy $\Psi = 0$ ở phía trong và $\Psi = -g$ ở phía ngoài, và
$$ \Phi = 0 \quad \text{ở phía trong} , \qquad \Phi(z) = -z^3 g(z) = -\frac{z}{4z - 2} \quad \text{ở phía ngoài} . $$
3. Điều kiện thứ ba là $\int_\Gamma g \, \tau^2 \, d\tau = 0$. Ở đây $\frac{1}{2\pi i} \int_\Gamma g \, \tau^2 \, d\tau = \frac14$, nên điều kiện này không đúng. Kết quả này khớp với $\Phi(\infty) = -\frac14$.
:::

::: solution exr:rhpr-exponential
1. Hàm $\log G = t + \frac1t$ liên tục, nên $\kappa = 0$. Như trong @ex:rhpr-exponential, $X(z) = e^z$ ở phía trong và $X(z) = e^{-1/z}$ ở phía ngoài.
2. Ta có $\frac{g}{X^+} = 1$, nên $\Psi = 1$ ở phía trong và $\Psi = 0$ ở phía ngoài. Với một đa thức hằng $c$, các nghiệm là $\Phi(z) = (1 + c) e^z$ ở phía trong và $\Phi(z) = c \, e^{-1/z}$ ở phía ngoài.
3. Ta có $\frac{g(t)}{X^+(t)} = \frac{e^{-t}}{t} = \frac{e^{-t} - 1}{t} + \frac1t$. Số hạng thứ nhất chỉnh hình ở phía trong, và số hạng thứ hai chỉnh hình ở phía ngoài. Vậy
$$ \Phi(z) = \frac{1 - e^z}{z} \quad \text{ở phía trong} , \qquad \Phi(z) = -\frac{e^{-1/z}}{z} \quad \text{ở phía ngoài} . $$
Đây là nghiệm duy nhất có $\Phi(\infty) = 0$. Kiểm tra: $G\Phi^- + g = -\frac{e^t}{t} + \frac1t = \Phi^+$.
:::

::: solution exr:rhpr-real
1. Đường cong $\Gamma$ liên thông, nên $G > 0$ trên $\Gamma$ hoặc $G < 0$ trên $\Gamma$. Hàm $\log |G|$ hoặc hàm $\log |G| + \pi i$ là một lôgarit liên tục. Theo phần 5 của @prop:rhpr-index, $\kappa = 0$.
2. Đặt $h = \log G = \sum_k c_k t^k$. Vì $h$ là hàm thực, $c_{-k} = \overline{c_k}$. Theo @eq:rhpr-fourier, với $|z| < 1$ ta có
$$ X(z) = \exp \Big( \sum_{k \ge 0} c_k z^k \Big) , \qquad \overline{X(1/\bar z)} = \exp \Big( -\sum_{k < 0} \overline{c_k} \, z^{-k} \Big) = \exp \Big( -\sum_{k > 0} c_k z^k \Big) . $$
Tích của hai hàm này là $e^{c_0}$, và $c_0$ là giá trị trung bình của $h$.
3. Khi $z \to t$, phần 2 cho $X^+ \, \overline{X^-} = e^{c_0}$. Vì $c_0$ là số thực, $\frac{1}{X^-} = e^{-c_0} \, \overline{X^+}$. Vậy $G = \frac{X^+}{X^-} = e^{-c_0} |X^+|^2$. Ta lấy $f = e^{-c_0 / 2} X$ trong hình tròn.
:::

::: solution exr:rhpr-segment
1. Theo @thm:rhpr-arcs, $\Phi = XP$ với bốn hàm của @eq:rhpr-roots. Trong lớp $\varnothing$, ta có $zX(z) \to 1$. Vậy $P = 1$, và $\Phi(z) = \frac{1}{\sqrt{z^2 - 1}}$ là nghiệm duy nhất. Trong ba lớp còn lại, $X$ tiến tới 1 hoặc có dáng điệu như $z$. Khi đó $XP \to 0$ chỉ đúng với $P = 0$. Vậy không có nghiệm trong các lớp này.
2. Ở phía trên đoạn thẳng, $\sqrt{z^2 - 1}$ có giới hạn $i\sqrt{1 - x^2}$. Vậy $\Phi^+ = \frac{-i}{\sqrt{1 - x^2}}$, và $\varphi = 2\Phi^+ = \frac{-2i}{\sqrt{1 - x^2}}$. Tích phân là $-2i\pi$. Kết quả này khớp với $\Phi = C\varphi$, vì $z \, (C\varphi)(z) \to -\frac{1}{2\pi i} \int \varphi \, dx = 1$.
3. Hàm $\frac{z^2}{(z^2 - 1)^{3/2}}$ cũng đổi dấu trên đoạn thẳng và thỏa mãn $z\Phi(z) \to 1$. Gần các đầu mút, hàm này lớn cỡ $|z \mp 1|^{-3/2}$. Vậy nó không thuộc lớp nào của @def:rhpr-class.
:::

::: solution exr:rhpr-hilbert-negative
1. Ở đây $\kappa = -1$, $|\lambda| = 1$ và $\omega = 0$. Vậy $q = 0$ và $c_1 = c$. Theo @thm:rhpr-hilbert, có một điều kiện, $\int_0^{2\pi} c(e^{i\theta}) \, d\theta = 0$. Khi đó
$$ F(z) = \frac{K(z)}{z} = 2 \sum_{k=0}^\infty \hat c_{k+1} z^k $$
là nghiệm duy nhất.
2. Các hệ số là $\hat c_1 = \frac12$ và $\hat c_3 = \frac{2}{2i} = -i$. Vậy $F(z) = 1 - 2iz^2$.
3. Với $\ell(t) = t$, công thức @eq:rhpr-oblique nói rằng $F = u_x - iu_y$ là nghiệm của bài toán trong phần 1. Hàm $F$ là đạo hàm của $U(z) = z - \frac{2i}{3} z^3$, và $u = \operatorname{Re} U + C$ với một hằng số thực $C$. Vậy trong tọa độ cực
$$ u = r\cos\theta + \tfrac23 r^3 \sin 3\theta + C . $$
Đạo hàm của $u$ theo $r$ tại $r = 1$ là $\cos\theta + 2\sin 3\theta$.
:::

::: solution exr:rhpr-minus-one
1. Phần 2 của @thm:rhpr-nonhomogeneous với $\kappa = -1$ cho đúng một nghiệm $\Phi = X\Psi$. Khi $z \to \infty$, ta có $\frac{X(z)}{z} \to 1$, và theo @eq:rhpr-moment-series, $z\Psi(z) \to -\frac{\mu_0}{2\pi i}$. Nhân hai giới hạn này, ta được điều phải chứng minh.
2. Ta có $X = 1$ ở phía trong và $X = z$ ở phía ngoài. Số hạng $\frac{1}{t - 3}$ ứng với phía trong. Số hạng $\frac{1}{3t - 1}$ có cực điểm tại $\frac13$, nên nó ứng với phía ngoài. Vậy
$$ \Phi(z) = \frac{1}{z - 3} \quad \text{ở phía trong} , \qquad \Phi(z) = -\frac{z}{3z - 1} \quad \text{ở phía ngoài} , $$
và $\Phi(\infty) = -\frac13$. Mômen là $\mu_0 = \int_\Gamma \frac{d\tau}{3\tau - 1} = \frac{2\pi i}{3}$, và từ đó ta được cùng giá trị ấy.
3. Nghiệm chỉ tồn tại nếu $\mu_0 = 0$. Sai số của $g$ làm thay đổi $\mu_0$, nên nói chung bài toán với dữ kiện đã cho không có nghiệm, ngay cả khi bài toán chính xác có nghiệm. Khi đó một chương trình giải các phương trình tuyến tính có một phần dư không nhỏ đi, hoặc nó dừng lại vì gặp một ma trận suy biến. Một chương trình tốt tính $\mu_0$ trước tiên. Nếu $\mu_0$ nhỏ cỡ các sai số, thì chương trình giải bài toán với $g - \frac{\mu_0}{2\pi i} \frac{X^+}{\tau}$, và mômen ứng với hàm này bằng 0. Nếu $\mu_0$ lớn hơn, thì mô hình sai.
:::

::: solution exr:rhpr-null-space
1. Ở đây $G = \frac{a - b}{a + b} = p$ và $\kappa = m$. Ta viết $p = p_i p_o$, trong đó $p_o$ là một đa thức chỉ có các không điểm ở phía ngoài $\Gamma$. Theo @exr:rhpr-rational-factor, $X = p_o$ ở phía trong và $X = \frac{1}{p_i}$ ở phía ngoài. Vậy $Z = (a + b)X^+ = p_o$. Trong @eq:rhpr-closed với $f = 0$, ta có $a^2 - b^2 = p$, và
$$ \varphi = \frac{b Z Q}{a^2 - b^2} = \frac{b \, p_o \, Q}{p_i p_o} = \frac{bQ}{p_i} , \qquad \deg Q \le m - 1 . $$
Với $m = 0$, hạt nhân là $\{0\}$.
2. Ta có $a = \frac{1 + p}{2} = 2t^2$ và $b = \frac{1 - p}{2} = 1 - 2t^2$. Cả hai không điểm $\pm\frac12$ của $p$ đều ở phía trong, và $p_i(t) = t^2 - \frac14$. Hạt nhân gồm các hàm
$$ \varphi(t) = \frac{(1 - 2t^2)(c_0 + c_1 t)}{t^2 - \frac14} . $$
Với $c_0 = 1$ và $c_1 = 0$, ta có $\varphi(t) = -2 + \frac{1/2}{t^2 - 1/4}$. Hằng số ứng với phía trong và phân thức ứng với phía ngoài. Vậy $P_+\varphi = -2$ và $P_-\varphi = \frac{1/2}{t^2 - 1/4}$. Phương trình là $(a + b)P_+\varphi + (a - b)P_-\varphi = -2 + (4t^2 - 1) \cdot \frac{1/2}{t^2 - 1/4} = -2 + 2 = 0$.
:::

::: solution exr:rhpr-point
1. Hàm $t - z_0$ có chỉ số 1, vì $z_0 \in D$. Vậy $(\tau - z_0)^{-\kappa} G(\tau)$ có chỉ số 0 và có một lôgarit $h_0 \in C^\alpha(\Gamma)$. Đặt $Y = e^{Ch_0}$ ở phía trong và $Y(z) = (z - z_0)^{-\kappa} e^{(Ch_0)(z)}$ ở phía ngoài. Chứng minh của phần 1 và phần 2 của @thm:rhpr-canonical không thay đổi, nên $Y^+ = GY^-$, và $Y$ cùng các giới hạn của nó không có không điểm. Ở vô cực, ta có $(z - z_0)^\kappa Y(z) \to 1$. Vì $\big( \frac{z}{z - z_0} \big)^\kappa \to 1$, ta cũng có $z^\kappa Y(z) \to 1$. Theo tính duy nhất trong @thm:rhpr-canonical, $Y = X$. Vậy cách chọn điểm làm thay đổi công thức, nhưng không làm thay đổi hàm.
2. Nếu $z_0$ ở phía ngoài $\Gamma$, thì $t - z_0$ có chỉ số 0. Vậy $(\tau - z_0)^{-\kappa} G(\tau)$ vẫn có chỉ số $\kappa$, và với $\kappa \ne 0$, hàm này không có lôgarit liên tục trên $\Gamma$.
3. Cho $\Phi$ là một nghiệm như vậy có các cực điểm $w_1, \ldots, w_k$, trong đó mỗi cực điểm xuất hiện số lần bằng cấp của nó. Đặt $p(z) = \prod_j (z - w_j)$. Khi đó $p\Phi$ chỉnh hình ở phía trong và ở phía ngoài $\Gamma$, và $(p\Phi)^+ = G(p\Phi)^-$. Theo @thm:rhpr-homogeneous, $p\Phi = XP$ với một đa thức $P$. Vậy $\Phi = XR$ với $R = \frac Pp$, và $R$ không có cực điểm trên $\Gamma$, vì không có $w_j$ nào nằm trên $\Gamma$. Ngược lại, mỗi hàm $XR$ với một $R$ như vậy là một nghiệm, vì $R$ không có bước nhảy.
4. Theo phần 3, các nghiệm là $\frac{XP}{z - z_1}$ với một đa thức $P$. Chúng bị chặn ở vô cực khi và chỉ khi $\deg P \le \kappa + 1$. Vậy có $\kappa + 2$ nghiệm độc lập, nhiều hơn một nghiệm so với khi không có cực điểm.
:::

::: solution exr:rhpr-transposed
1. Theo @eq:plem-pairing với $b\psi$ thay cho $\psi$, ta có $\int_\Gamma b \, (S\varphi) \, \psi \, d\tau = -\int_\Gamma \varphi \, S(b\psi) \, d\tau$. Ta cộng $\int_\Gamma a\varphi\psi \, d\tau$ vào cả hai vế.
2. Mật độ là $b\psi \in C^\alpha(\Gamma)$, nên $\Theta^+ - \Theta^- = b\psi$ và $\Theta^+ + \Theta^- = S(b\psi) = a\psi$. Nửa tổng và nửa hiệu cho hai công thức. Vậy
$$ \Theta^+ = \frac{a + b}{a - b} \, \Theta^- = G^{-1} \Theta^- , \qquad \Theta(\infty) = 0 . $$
3. Hệ số $G^{-1}$ có chỉ số $-\kappa$ và có nghiệm chính tắc $\frac1X$, theo tính duy nhất trong @thm:rhpr-canonical. Theo @thm:rhpr-homogeneous, $\Theta = \frac PX$ với $\deg P \le -\kappa - 1$, và $\Theta = 0$ nếu $\kappa \ge 0$. Vậy $\psi = \frac{2\Theta^+}{a + b} = \frac{2P}{(a + b)X^+} = \frac{2P}{Z}$. Ngược lại, cho $\Theta = \frac PX$ với $\deg P \le -\kappa - 1$, và đặt $\psi = \frac{2P}{Z}$. Khi đó $\Theta^+ = \frac12 (a + b)\psi$ và $\Theta^- = \frac12 (a - b)\psi$. Vậy $\Theta$ có bước nhảy $b\psi$ và có giới hạn 0 tại $\infty$, và $\Theta = C(b\psi)$ theo phần 4 của @thm:plem-boundary-values. Do đó $S(b\psi) = \Theta^+ + \Theta^- = a\psi$, tức là $A'\psi = 0$. Với $Q = 2P$, đây là khẳng định cần chứng minh.
4. Với $\kappa \ge 0$, luôn có một nghiệm, và chỉ $\psi = 0$ thuộc hạt nhân của $A'$. Với $\kappa < 0$, điều kiện ứng với các hàm $\psi = \frac{\tau^m}{Z}$, trong đó $0 \le m \le -\kappa - 1$, là @eq:rhpr-dominant-conditions. Các hàm này sinh ra hạt nhân của $A'$.
5. Như trong phần 3, các nghiệm là $\Theta = \frac PX$ với $\deg P \le -\kappa - 1$. Vậy đẳng thức $\int_\Gamma g \, \Theta^+ \, d\tau = 0$ đối với mọi nghiệm này nói rằng $\int_\Gamma \frac{g \, \tau^m}{X^+} \, d\tau = \mu_m = 0$ với $m = 0, \ldots, -\kappa - 1$. Đây là các điều kiện trong phần 4 của @thm:rhpr-nonhomogeneous. Với $\kappa \ge 0$, không có điều kiện nào.
:::

::: solution exr:rhpr-jump
1. Với $0 < \theta < 2\pi$, ta có $1 - e^{i\theta} = -2i \sin\frac\theta2 \, e^{i\theta/2} = 2\sin\frac\theta2 \, e^{i(\theta - \pi)/2}$. Góc $\frac{\theta - \pi}{2}$ nằm giữa $-\frac\pi2$ và $\frac\pi2$, nên đó là acgumen chính. Đối với $1 - e^{-i\theta}$, ta lấy số liên hợp. Vậy
$$ X_0^+ = e^{i\pi\beta} \Big( 2\sin\frac\theta2 \Big)^\beta e^{i\beta(\theta - \pi)/2} , \qquad X_0^- = \Big( 2\sin\frac\theta2 \Big)^\beta e^{-i\beta(\theta - \pi)/2} . $$
Thương là $e^{i\pi\beta} e^{i\beta(\theta - \pi)} = e^{i\beta\theta}$.
2. Cho $\Phi$ là một nghiệm như vậy và $q = \frac{\Phi}{X_0}$. Hàm $X_0$ không có không điểm ở phía trong và ở phía ngoài đường tròn, và cũng không có không điểm trên đường tròn khi $t \ne 1$. Vậy $q$ không có bước nhảy, và theo @lem:plem-glue, $q$ chỉnh hình trên $\mathbb{C} \setminus \{1\}$. Gần 1, môđun của $X_0$ không nhỏ hơn một số dương nhân với $|z - 1|^\beta$. Vậy $|z - 1| \, |q(z)| \le M|z - 1|^{1 - \beta} |\Phi(z)| \to 0$, vì $\beta < 1$ và $\Phi$ gần như bị chặn. Điểm kỳ dị tại 1 là bỏ được, và $q$ là hàm nguyên. Vì $X_0 \to 1$ ở vô cực, $q$ bị chặn, nên $q$ là một hằng số. Các nghiệm là $cX_0$. Số chiều là 1, và chỉ số của lớp này là 0.
3. Đặt $X_1(z) = \frac{X_0(z)}{z - 1}$. Gần 1, hàm này lớn cỡ $|z - 1|^{\beta - 1}$, nên có thể lấy $\delta = 1 - \beta < 1$. Với một nghiệm $\Phi$ của lớp này và $q = \frac{\Phi}{X_1}$, ta có $|z - 1| \, |q(z)| \le M|z - 1|^{2 - \beta - \delta} \to 0$, vì $\beta + \delta < 2$. Vậy $q$ là hàm nguyên. Vì $zX_1(z) \to 1$, $q$ là một đa thức bậc không quá 1. Các nghiệm là $X_1(z)(c_0 + c_1 z)$. Số chiều là 2, và chỉ số của lớp này là 1.
4. Khi $\beta \to 1$, hệ số tiến tới $t$, và $X_1$ tiến tới 1 ở phía trong và tiến tới $\frac1z$ ở phía ngoài. Đây là nghiệm chính tắc với $G = t$, và chỉ số 1 là chỉ số đúng. Hàm $X_0$ tiến tới $z - 1$ ở phía trong và tiến tới $\frac{z - 1}{z}$ ở phía ngoài. Với $G = t$, đây là nghiệm bằng 0 tại $t = 1$. Khi $\beta \to 0$, hệ số tiến tới 1 và $X_0$ tiến tới 1, là nghiệm chính tắc với $G = 1$ có chỉ số 0. Hàm $X_1$ tiến tới $\frac{1}{z - 1}$. Hàm này không thuộc lớp nào với $\delta < 1$. Vậy với $\beta$ gần 0, lớp thứ nhất là lớp tự nhiên, và với $\beta$ gần 1, lớp thứ hai là lớp tự nhiên.
:::

::: solution exr:rhpr-determinant
1. Theo @eq:rhpr-birkhoff, $\det G(t) = \det X^+(t) \cdot t^{\kappa_1 + \dots + \kappa_N} \cdot \det X^-(t)$. Hàm $(r, t) \mapsto \det X^+(rt)$ liên tục trên $[0, 1] \times \Gamma$ và không có không điểm. Với $r = 0$, hàm này không phụ thuộc vào $t$, nên chỉ số của nó là 0. Theo phần 3 của @prop:rhpr-index, $\operatorname{wind} \det X^+ = 0$. Đối với $X^-$, ta dùng $\det X^-(\frac tr)$ khi $0 < r \le 1$ và giá trị $\det X^-(\infty)$ khi $r = 0$. Vậy $\operatorname{wind} \det X^- = 0$. Theo phần 1 của cùng mệnh đề đó, chỉ số của $\det G$ là $\kappa_1 + \dots + \kappa_N$.
2. Ta có $\det G = 1$, nên $\kappa_1 + \kappa_2 = 0$ và $\kappa_1 = -\kappa_2 \ge 0$. Theo @eq:rhpr-count với $m = -1$, số $\kappa_1$ là số chiều của không gian các nghiệm có $\Phi(\infty) = 0$. Dòng thứ nhất của hệ là $\Phi_1^+ = t\Phi_1^-$. Vậy $\Phi_1 = c$ ở phía trong và $\Phi_1(z) = \frac cz$ ở phía ngoài. Dòng thứ hai là
$$ \Phi_2^+ = \frac1t \, \Phi_2^- + \frac{c \, p(t)}{t} , \qquad \Phi_2(\infty) = 0 . $$
Hệ số này có chỉ số $-1$ và $X^+ = 1$. Theo phần 4 của @thm:rhpr-nonhomogeneous, có nghiệm khi và chỉ khi $c \int_\Gamma \frac{p(\tau)}{\tau} \, d\tau = 2\pi i \, c \, \hat p_0 = 0$, và khi đó nghiệm là duy nhất. Vậy với $\hat p_0 \ne 0$, ta được $c = 0$ và $\Phi = 0$, và các chỉ số riêng là 0 và 0. Với $\hat p_0 = 0$, hằng số $c$ là tự do, và các chỉ số riêng là 1 và $-1$. Trong @ex:rhpr-partial-indices, $p = \varepsilon$ là hằng số.
:::

::: solution exr:rhpr-near-identity
1. Với $0 \le s \le 1$, ta có $|s\Delta(t)| < 1$. Vậy từ $(I + s\Delta(t))v = 0$ suy ra $|v| = |s\Delta(t)v| < |v|$ trừ khi $v = 0$, và $I + s\Delta(t)$ khả nghịch. Hàm $\det(I + s\Delta(t))$ liên tục trên $[0, 1] \times \Gamma$ và không có không điểm. Theo phần 3 của @prop:rhpr-index, $\operatorname{wind} \det G = \operatorname{wind} 1 = 0$. Theo @thm:rhpr-birkhoff, $G$ có các chỉ số riêng, và theo @exr:rhpr-determinant, tổng của chúng bằng 0.

Giả sử một trong các chỉ số riêng là số dương. Theo @prop:rhpr-partial-indices với $m = -1$, có một nghiệm $\Phi \ne 0$ của $\Phi^+ = G\Phi^-$ với $\Phi(\infty) = 0$, là một cột gồm $N$ hàm liên tục đến tận đường tròn. Theo chuỗi lũy thừa ở phía trong, $\Phi^+$ chỉ có các hệ số Fourier ứng với $n \ge 0$. Theo chuỗi ở phía ngoài, $\Phi^-$ chỉ có các hệ số ứng với $n < 0$, vì $\Phi(\infty) = 0$. Vậy $\Phi^+$ và $\Phi^-$ trực giao trong không gian $L^2$ các cột, và
$$ \|\Phi^+\|^2 + \|\Phi^-\|^2 = \|\Phi^+ - \Phi^-\|^2 = \|\Delta\Phi^-\|^2 \le \delta^2 \|\Phi^-\|^2 . $$
Vì $\delta < 1$, từ đó suy ra $\Phi^- = 0$, rồi $\Phi^+ = G\Phi^- = 0$. Vậy $\Phi = 0$, mâu thuẫn. Do đó mọi chỉ số riêng không quá 0. Tổng của chúng bằng 0, nên tất cả đều bằng 0.

2. Theo phần 1, phân tích Birkhoff là $G = X^+ X^-$. Đặt
$$ \Phi^+ = X^+ \, X^-(\infty) , \qquad \Phi^- = (X^-)^{-1} \, X^-(\infty) . $$
Khi đó $G\Phi^- = X^+ X^-(\infty) = \Phi^+$. Các phần tử có mở rộng vào phía trong và ra phía ngoài là các hàm chỉnh hình, liên tục Hölder đến tận đường tròn, vì $\det X^-$ không có không điểm. Tại $\infty$, giá trị là $I$. Vậy đây là một nghiệm theo nghĩa $L^2$. Theo phần 1 của @thm:rhpr-small-norm, chỉ có một nghiệm.
3. Đặt $M = \max_t |G(t)|$. Với một vectơ $v$ có $|v| = 1$ và với $s > 0$
$$ |(I - sG(t))v|^2 = 1 - 2s \operatorname{Re} \langle G(t)v, v \rangle + s^2 |G(t)v|^2 \le 1 - 2sc + s^2 M^2 . $$
Khi $s = \frac{c}{M^2}$, vế phải là $1 - \frac{c^2}{M^2} < 1$, với mọi $t$. Vậy $sG = I + \Delta$ với $\Delta = sG - I$ và $\sup |\Delta| < 1$. Theo phần 1, các chỉ số riêng của $sG$ bằng 0. Nếu $sG = X^+X^-$, thì $G = \big( \frac1s X^+ \big) X^-$. Vậy các chỉ số riêng của $G$ cũng bằng 0.
:::

::: solution exr:rhpr-fft
1. Ta có $\big( 1 - \frac t2 \big) \big( 1 - \frac{1}{2t} \big) = 1 + \frac14 - \frac12 \big( t + \frac1t \big) = \frac54 - \cos\theta$. Vậy $\kappa = 1$, và
$$ X(z) = \frac{1}{1 - \frac z2} \quad \text{ở phía trong} , \qquad X(z) = \frac1z \Big( 1 - \frac{1}{2z} \Big) \quad \text{ở phía ngoài} . $$
2. Các sai số lớn nhất tại 1000 điểm của đường tròn, lấy từ phép thử của gói:

| $n$ | sai số của $X^+$ | sai số của $X^-$ |
| --- | --- | --- |
| 8 | $3.5 \cdot 10^{-2}$ | $2.4 \cdot 10^{-2}$ |
| 16 | $1.2 \cdot 10^{-3}$ | $7.3 \cdot 10^{-4}$ |
| 32 | $2.4 \cdot 10^{-6}$ | $1.4 \cdot 10^{-6}$ |
| 64 | $1.9 \cdot 10^{-11}$ | $1.1 \cdot 10^{-11}$ |

3. Với $r = 1.01 - \sqrt{1.01^2 - 1} = 0.86823$, ta có $1.01 - \cos\theta = \frac{1}{2r} (1 - rt) \big( 1 - \frac rt \big)$. Vậy $X(z) = \frac{2r}{1 - rz}$ ở phía trong. Các sai số tương đối lớn nhất của $X^+$ là:

| $n$ | 16 | 32 | 64 | 128 | 256 |
| --- | --- | --- | --- | --- | --- |
| sai số | $2.1 \cdot 10^{-1}$ | $3.6 \cdot 10^{-2}$ | $2.0 \cdot 10^{-3}$ | $1.2 \cdot 10^{-5}$ | $7.4 \cdot 10^{-10}$ |

Lôgarit là $h(t) = \log(2r) - \log(1 - rt) - \log \big( 1 - \frac rt \big)$, với $r = \frac12$ trong phần 2 (ở đó hằng số bằng 0). Các hệ số Fourier của lôgarit này là $c_k = \frac{r^{|k|}}{|k|}$ với $k \ne 0$. Với $n$ điểm, chương trình giữ các hệ số có $|k|$ đến khoảng $\frac n2$. Vậy sai số lớn cỡ $r^{n/2}$: nếu $n$ tăng gấp đôi, thì sai số được bình phương, không kể các nhân tử thay đổi chậm. Với $r = \frac12$, cỡ này là $2^{-n/2}$. Với $r = 0.86823$, ta cần số điểm gấp khoảng năm lần, vì $\frac{\log 2}{-\log 0.86823} = 4.9$.
:::

::: solution exr:rhpr-lean
Phần 1: theo ước lượng Cauchy trên đường tròn $|z| = r$, hệ số Taylor thứ $k$ có môđun không quá $C(1 + r)^n r^{-k}$. Số này tiến tới 0 khi $r \to \infty$ nếu $k > n$. Vậy chuỗi Taylor là một đa thức bậc không quá $n$.

Phần 2: các hàm $f(z)$ và $z^n g(\frac1z)$ chỉnh hình khi $z \ne 0$ và trùng nhau trên đường tròn. Theo định lý đồng nhất, chúng trùng nhau với mọi $z \ne 0$. Khi $|z| \ge 1$, hàm $g(\frac1z)$ bị chặn, nên $|f(z)| \le N|z|^n$ ở đó, và ta áp dụng được phần 1.

Phần 3: theo phần 2 với $n = 0$, hàm $z^n f(z)$ là hằng số. Giá trị của hàm này tại 0 là 0.

```lean
import Mathlib.Analysis.Complex.Liouville
import Mathlib.Analysis.Complex.TaylorSeries
import Mathlib.Analysis.Complex.CauchyIntegral
import Mathlib.Analysis.Analytic.Uniqueness
import Mathlib.Analysis.Normed.Module.Connected
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.LinearAlgebra.Complex.FiniteDimensional

open Complex Polynomial Filter Topology

/-- Part 1. -/
theorem poly_of_growth {f : ℂ → ℂ} (hf : Differentiable ℂ f) {A : ℝ} {n : ℕ}
    (h : ∀ z, ‖f z‖ ≤ A * (1 + ‖z‖) ^ n) :
    ∃ p : ℂ[X], p.natDegree ≤ n ∧ ∀ z, f z = p.eval z := by
  have hd (m : ℕ) : iteratedDeriv (n + (m + 1)) f 0 = 0 := by
    set c : ℝ := ((n + (m + 1)).factorial : ℝ)
    have hb (r : ℝ) (hr : 0 < r) :
        ‖iteratedDeriv (n + (m + 1)) f 0‖ ≤
          c * (A * (1 + r) ^ n) / r ^ (n + (m + 1)) :=
      norm_iteratedDeriv_le_of_forall_mem_sphere_norm_le _ hr hf.diffContOnCl
        fun z hz => by simpa [mem_sphere_zero_iff_norm.1 hz] using h z
    have hr (r : ℝ) (hr : 0 < r) : c * (A * (1 + r) ^ n) / r ^ (n + (m + 1)) =
        c * A * (r⁻¹ + 1) ^ n * r⁻¹ ^ (m + 1) := by
      have : r⁻¹ + 1 = (1 + r) * r⁻¹ := by field_simp
      rw [this, mul_pow, pow_add r, inv_pow, inv_pow, div_eq_mul_inv, mul_inv]
      ring
    have hi := tendsto_inv_atTop_zero (𝕜 := ℝ)
    have hl : Tendsto (fun r : ℝ => c * A * (r⁻¹ + 1) ^ n * r⁻¹ ^ (m + 1))
        atTop (𝓝 0) := by
      simpa using (((hi.add_const 1).pow n).const_mul (c * A)).mul (hi.pow (m + 1))
    refine norm_le_zero_iff.1 (ge_of_tendsto hl ?_)
    filter_upwards [eventually_gt_atTop 0] with r h0
    exact (hb r h0).trans_eq (hr r h0)
  refine ⟨∑ k ∈ Finset.range (n + 1),
    Polynomial.C ((k.factorial : ℂ)⁻¹ * iteratedDeriv k f 0) * X ^ k, ?_, fun z => ?_⟩
  · refine natDegree_sum_le_of_forall_le _ _ fun k hk => ?_
    exact (natDegree_C_mul_X_pow_le _ _).trans (by simpa [Nat.lt_succ_iff] using hk)
  · rw [← taylorSeries_eq_of_entire' (c := 0) z hf, eval_finsetSum,
      tsum_eq_sum (s := Finset.range (n + 1))]
    · exact Finset.sum_congr rfl fun k _ => by simp
    · intro k hk
      obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le (not_lt.1 (mt Finset.mem_range.2 hk))
      rw [add_assoc, add_comm 1 m, hd m]
      simp

/-- Two holomorphic functions off 0 that agree on the unit circle are equal. -/
theorem eq_of_circle {F H : ℂ → ℂ} (hF : DifferentiableOn ℂ F {0}ᶜ)
    (hH : DifferentiableOn ℂ H {0}ᶜ) (h : ∀ t : ℂ, ‖t‖ = 1 → F t = H t) :
    ∀ z, z ≠ 0 → F z = H z := by
  have ho : IsOpen ({0}ᶜ : Set ℂ) := isOpen_compl_singleton
  have hc : IsPreconnected ({0}ᶜ : Set ℂ) :=
    (isConnected_compl_singleton_of_one_lt_rank
      (rank_real_complex ▸ Cardinal.one_lt_two) 0).isPreconnected
  have hd : HasDerivAt (fun s : ℝ => cexp (s * I)) I 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).ofReal_comp.mul_const I).cexp
  have ht : Tendsto (fun s : ℝ => cexp (s * I)) (𝓝[≠] 0) (𝓝[≠] 1) := by
    simpa using hd.tendsto_nhdsNE I_ne_zero
  have hf : ∃ᶠ t in 𝓝[≠] (1 : ℂ), F t = H t :=
    ht.frequently
      (Eventually.of_forall fun s : ℝ => h _ (norm_exp_ofReal_mul_I s)).frequently
  intro z hz
  exact (hF.analyticOnNhd ho).eqOn_of_preconnected_of_frequently_eq
    (hH.analyticOnNhd ho) hc (by simp) hf hz

theorem differentiableOn_pow_mul_inv {g : ℂ → ℂ} (hg : Differentiable ℂ g)
    (n : ℕ) :
    DifferentiableOn ℂ (fun z => z ^ n * g z⁻¹) {0}ᶜ :=
  (differentiable_id.pow n).differentiableOn.mul
    (hg.comp_differentiableOn (differentiableOn_id.inv fun _ hz => hz))

/-- Part 2. -/
theorem poly_of_circle {f g : ℂ → ℂ} (hf : Differentiable ℂ f)
    (hg : Differentiable ℂ g) {n : ℕ}
    (h : ∀ t : ℂ, ‖t‖ = 1 → f t = t ^ n * g t⁻¹) :
    ∃ p : ℂ[X], p.natDegree ≤ n ∧ ∀ z, f z = p.eval z := by
  have hfg := eq_of_circle hf.differentiableOn (differentiableOn_pow_mul_inv hg n) h
  obtain ⟨M, hM⟩ := (isCompact_closedBall (0 : ℂ) 1).exists_bound_of_continuousOn
    hf.continuous.continuousOn
  obtain ⟨N, hN⟩ := (isCompact_closedBall (0 : ℂ) 1).exists_bound_of_continuousOn
    hg.continuous.continuousOn
  have hM0 : 0 ≤ M := (norm_nonneg _).trans (hM 0 (by simp))
  have hN0 : 0 ≤ N := (norm_nonneg _).trans (hN 0 (by simp))
  refine poly_of_growth hf (A := M + N) fun z => ?_
  have hp : 1 ≤ (1 + ‖z‖) ^ n := one_le_pow₀ (by linarith [norm_nonneg z])
  rcases le_total ‖z‖ 1 with hz | hz
  · calc ‖f z‖ ≤ M := hM z (by simpa using hz)
      _ ≤ (M + N) * 1 := by linarith
      _ ≤ _ := by gcongr
  · have hz0 : z ≠ 0 := norm_pos_iff.1 (by linarith)
    rw [hfg z hz0, norm_mul, norm_pow, mul_comm]
    gcongr
    · exact (hN _ (by simpa using inv_le_one_of_one_le₀ hz)).trans (by linarith)
    · linarith

/-- Part 3. -/
theorem zero_of_circle {f g : ℂ → ℂ} (hf : Differentiable ℂ f)
    (hg : Differentiable ℂ g) {n : ℕ}
    (hn : n ≠ 0) (h : ∀ t : ℂ, ‖t‖ = 1 → t ^ n * f t = g t⁻¹) : ∀ z, f z = 0 := by
  obtain ⟨p, hp, hpe⟩ := poly_of_circle (n := 0) ((differentiable_id.pow n).mul hf) hg
    (by simpa using h)
  obtain ⟨c, rfl⟩ := natDegree_eq_zero.1 (Nat.le_zero.1 hp)
  have hc : c = 0 := by simpa [hn] using (hpe 0).symm
  have h0 (z : ℂ) (hz : z ≠ 0) : f z = 0 := by simpa [hc, hz, hn] using hpe z
  have : f = fun _ => 0 := hf.continuous.ext_on (dense_compl_singleton 0) continuous_const h0
  exact fun z => congrFun this z
```

*Trên giấy.* Với $G(t) = t^\kappa$, cho $\Phi$ là một nghiệm bị chặn ở vô cực. Ở đây $X = 1$ ở phía trong đường tròn và $X = z^{-\kappa}$ ở phía ngoài. Đặt $f = \Phi$ ở phía trong và $f = z^\kappa \Phi$ ở phía ngoài. Các giới hạn trên đường tròn trùng nhau, vì $\Phi^+ = t^\kappa \Phi^-$. Theo @lem:plem-glue, $f$ là hàm nguyên. Đặt $g(w) = \Phi(\frac1w)$ khi $0 < |w| < 1$ và $g(w) = w^\kappa \Phi(\frac1w)$ khi $|w| > 1$. Các giới hạn này cũng trùng nhau trên đường tròn. Điểm $w = 0$ là một điểm kỳ dị bỏ được, vì $\Phi$ bị chặn ở vô cực. Vậy $g$ là hàm nguyên. Trên đường tròn, $f(t) = \Phi^+(t)$ và $g(\frac1t) = \Phi^-(t)$, và phương trình của bài toán là $f(t) = t^\kappa g(\frac1t)$.

- Với $\kappa = n \ge 0$, phần 2 nói rằng $f$ là một đa thức bậc không quá $n$. Ngược lại, mỗi đa thức như vậy cho nghiệm $\Phi = Xf$. Vậy số chiều là $n + 1 = \kappa + 1$.
- Với $\kappa = -n < 0$, phương trình là $t^n f(t) = g(\frac1t)$. Phần 3 nói rằng $f = 0$, và khi đó $\Phi = 0$. Vậy số chiều là 0.

Đây là số đếm trong phần 2 của @thm:rhpr-homogeneous.
:::
