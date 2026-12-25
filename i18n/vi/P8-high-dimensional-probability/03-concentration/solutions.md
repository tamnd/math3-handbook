---
title: "Lời giải"
source: content/P8-high-dimensional-probability/03-concentration/solutions.md
source_hash: "0f732ce5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cms-opening
1. Mặt cầu là $\{-1, 1\}$. Với $\varepsilon > 0$, chỏm cầu là điểm $u$, có độ đo $\frac12$. Cận là $e^{-\varepsilon^2/2} \ge e^{-1/2} > 0.6$.
2. $e^{-n/200} \le 10^{-6}$ đúng khi $n \ge 200 \cdot 6 \log 10 = 2763.1$, tức là khi $n \ge 2764$.
3. Hình nón có các điểm gần gốc tọa độ. Khoảng cách từ các điểm đó đến $\varepsilon u$ gần bằng $\varepsilon$, và $\varepsilon > \sqrt{1 - \varepsilon^2}$ khi $\varepsilon > 1/\sqrt2$.
:::

::: answer chk:cms-function
1. Một tập có độ đo ít nhất là $\frac12$ có một hoặc hai điểm. Với một điểm $a$, ta có $\{a\}_t = \{a\}$ nếu $t \le 1$, và $\{a\}_t$ là toàn bộ không gian nếu $t > 1$. Vậy $\alpha(t) = \frac12$ khi $t \le 1$ và $\alpha(t) = 0$ khi $t > 1$.
2. Hàm $f/L$ là $1$-Lipschitz với trung vị $Mf/L$. Vậy $\mu(f \ge Mf + t) = \mu(f/L \ge Mf/L + t/L) \le \alpha(t/L)$.
3. Một hàm hằng bằng chính trung vị của nó, nên cả ba tập đều rỗng, và các cận đều đúng.
:::

::: answer chk:cms-gauss
1. Hằng số đó là $\lVert A \rVert$. Ta có $\big\lvert \lvert Ax \rvert - \lvert Ay \rvert \big\rvert \le \lvert A(x - y) \rvert \le \lVert A \rVert \, \lvert x - y \rvert$, và khi $y = 0$ ta thấy không thể có hằng số nhỏ hơn.
2. Tính độc lập được dùng để $(h, g)$ có phân phối của một vectơ Gauss chuẩn tắc trong $\mathbb{R}^{2n}$, nên cặp sau khi quay có cùng phân phối. Bước 2 lại dùng tính độc lập để tách kỳ vọng của tích.
3. Đó là bước lấy trung bình của $\dot g_\varphi$ với một giá trị cố định của $g_\varphi$. Vận tốc của đường đi thẳng là $g - h$, và các tọa độ của nó có hiệp phương sai $s - (1 - s) = 2s - 1$ với các tọa độ tương ứng của điểm. Vậy điểm và vận tốc chỉ độc lập khi $s = \frac12$.
:::

::: answer chk:cms-sphere
1. Điều kiện này cho $\lvert f \rvert \le 2$, nhờ đó $F$ là hàm Lipschitz; nó cũng cho $\mathbb{E} F(g) = 0$, nên không còn kỳ vọng nào trong số mũ.
2. Cận chỉ nhỏ hơn $1$ khi $t > 3\pi \sqrt{\log2} = 7.8$. Hai giá trị của $f$ sai khác nhau không quá $2$, nên với những $t$ này xác suất đằng nào cũng bằng $0$. Định lý không cho thông tin gì khi $n = 1$.
3. Hàm $\xi \mapsto f(\sqrt n \, \xi)/\sqrt n$ là $1$-Lipschitz trên mặt cầu đơn vị. Vậy xác suất để $f(\sqrt n \, \theta)$ lệch khỏi kỳ vọng của nó ít nhất là $t$ không vượt quá $2e^{-cn(t/\sqrt n)^2} = 2e^{-ct^2}$.
:::

::: answer chk:cms-isoperimetry
1. Ở đây $a = 0.674$, và $A_a = \{ x \ne 0 \}$ có độ đo $1$.
2. Một điểm với $\xi_1 = \sin\varphi > 0$ cách $A$ một khoảng $2\sin\frac\varphi2$. Khoảng này nhỏ hơn $\sqrt2$ khi $\varphi < \frac\pi2$, nên chỉ thiếu điểm $e_1$, và độ đo là $1$.
3. Khoảng cách $t$ là độ dài của một dây cung. Điểm ở khoảng cách này có độ cao $t\sqrt{1 - t^2/4}$, nhỏ hơn $t$ và ít nhất là $t/\sqrt2$ khi $t \le \sqrt2$. Bình phương của $1/\sqrt2$ là nhân tử bị mất.
:::

::: answer chk:cms-spaces
1. Ánh xạ là $\frac a{\sqrt{2\pi}}$-Lipschitz, nên $\mathbb{P}(f(U) - \mathbb{E} f(U) \ge t) \le e^{-4t^2/(\pi a^2)}$.
2. Với $f(x) = x_1$, ta có $\mathbb{P}(\lvert U_1 - \frac12 \rvert \ge t) = 1 - 2t$ khi $t \le \frac12$, trong mọi số chiều.
3. Ma trận trực giao $U^{\mathsf T}V$ có định thức $-1$, nên có giá trị riêng $-1$. Cho $v$ là một vectơ riêng đơn vị. Khi đó $Vv = -Uv$ và $\lvert (U - V)v \rvert = \lvert 2Uv \rvert = 2$. Với một vectơ đơn vị $v$, bất đẳng thức Cauchy-Schwarz cho $\lvert (U - V)v \rvert \le \lvert U - V \rvert$. Vậy hai ma trận có định thức khác nhau cách nhau ít nhất là $2$, và hai định thức sai khác nhau $2$.
:::

::: answer chk:cms-projection
1. Phép chiếu là ánh xạ đồng nhất, nên luôn có $\lvert Px \rvert = \lvert x \rvert$. Định lý chỉ cho một cận của xác suất. Cận này đúng nhưng yếu.
2. Tăng lên $\log 10^6/\log 10^3 = 2$ lần.
3. Không. Ma trận $A$ có hạt nhân khác $0$, vì $m < n$. Nếu $x_1 - x_2 \ne 0$ thuộc hạt nhân thì $Ax_1 = Ax_2$, và cận dưới không đúng.
:::

::: answer chk:cms-limits
1. Có, theo phần 1 của @prop:cms-lp với $L_1 = \sqrt n$.
2. Số mũ là $4 \cdot 10^{-4} \cdot 10^6/\pi^3 = 12.9$, và cận là $2e^{-12.9} = 5.0 \cdot 10^{-6}$.
3. Có: $\lvert f(X) - \mathbb{E} f(X) \rvert \le \sup f - \inf f$. Nhưng cận này đến từ khoảng giá trị của $f$ chứ không từ sự tập trung.
:::

::: answer chk:cms-computing
1. Bước 1 cho $b = \varepsilon$ và $d = \frac14\varepsilon(1 - \varepsilon^2)$, và một bước của vòng lặp cho $b = \varepsilon + \frac12\varepsilon(1 - \varepsilon^2) = \frac{3\varepsilon - \varepsilon^3}2$.
2. Thương của hai số hạng liên tiếp gần với $1 - \varepsilon^2$, nên số bước có cỡ $\varepsilon^{-2} \log(10^{17}/\varepsilon^2)$. Với $\varepsilon = 10^{-3}$, ước lượng này khoảng $5 \cdot 10^7$, và với $n = 10$ vòng lặp thực hiện $3.7 \cdot 10^7$ bước. Với $n = 10$, chỏm cầu chiếm gần một nửa độ đo, nên $(1 - b)/2$ không làm mất chữ số nào.
3. Khoảng cách đến một tập khác rỗng bất kỳ là một hàm $1$-Lipschitz, theo chứng minh phần 2 của @prop:cms-equivalence.
:::

## Bài tập

::: solution exr:cms-cap-bound
1. Cận là $e^{-12.5} = 3.73 \cdot 10^{-6}$. Cận này lớn gấp $13.2$ lần độ đo chính xác.
2. Hai chỏm cầu có cận $7.5 \cdot 10^{-6}$. Cận từ Chương 2 là $2e^{-3 \cdot 25/8} = 1.7 \cdot 10^{-4}$.
3. Từ $n\varepsilon^2/2 = 6\log10$ ta được $\varepsilon = \sqrt{12 \log 10/n} = 0.0526$.
:::

::: solution exr:cms-which-lipschitz
$\lvert x \rvert$: có, theo bất đẳng thức tam giác, và $1$ là hằng số nhỏ nhất ($y = 0$). $\lvert x \rvert^2$: không phải là hàm Lipschitz, vì $\lvert re_1 \rvert^2 - \lvert 0 \rvert^2 = r^2$ không bị chặn bởi một bội của $r$. $\max_i x_i$: có, theo @ex:cms-maximum. Hai điểm $0$ và $e_1$ cách nhau $1$ và có các giá trị $0$ và $1$, nên $1$ là hằng số nhỏ nhất. $\lVert x \rVert_1$: theo bất đẳng thức Cauchy-Schwarz $\big\lvert \lVert x \rVert_1 - \lVert y \rVert_1 \big\rvert \le \sum_i \lvert x_i - y_i \rvert \le \sqrt n \, \lvert x - y \rvert$, và dấu bằng xảy ra khi $x = (1, \ldots, 1)$ và $y = 0$. Vậy hằng số nhỏ nhất là $\sqrt n$, và hàm này chỉ là $1$-Lipschitz khi $n = 1$.
:::

::: solution exr:cms-archimedes
1. Với $n = 3$ và $k = 1$, số mũ của $1 - y^2$ trong @eq:rvd-coordinates là $0$. Vậy mật độ của $\theta_1$ là hằng số trên $(-1, 1)$, và hằng số đó là $\frac12$. Đới cầu có độ đo $\int_a^b \frac12 \, dy$.
2. Độ cao của các điểm này nằm giữa $\sin 30^\circ = \frac12$ và $1$. Vậy tỉ lệ là một phần tư.
3. Thuật toán bắt đầu với $b = \varepsilon$ và $d > 0$. Với $n \ge 5$, thuật toán thực hiện ít nhất một bước, và mỗi bước cộng thêm số dương $2d$.
:::

::: solution exr:cms-uniform-map
1. Hàm $\Phi$ liên tục và tăng từ $0$ đến $1$. Vậy $\mathbb{P}(\Phi(g_1) \le \Phi(x)) = \mathbb{P}(g_1 \le x) = \Phi(x)$ với mọi $x$, và $\Phi(g_1)$ có phân phối đều. Đạo hàm $\frac1{\sqrt{2\pi}} e^{-x^2/2}$ có giá trị lớn nhất $\frac1{\sqrt{2\pi}}$ tại $0$. Theo định lý giá trị trung bình, đây là một hằng số Lipschitz. Các tỉ số sai phân tại $0$ tiến tới giá trị này, nên đây là hằng số nhỏ nhất.
2. Vì $F$ khác hằng số, $L > 0$. Gọi $\alpha'$ là hàm tập trung của phân phối đều. Tập $[0, \frac12]$ cho $\alpha'(t) \ge \frac12 - t$ khi $t \le \frac12$. Hàm tập trung của $\gamma^1$ là $1 - \Phi(t)$ theo @prop:cms-half-measure. Vậy phần 1 của @prop:cms-lipschitz-image cho $\frac12 - t \le 1 - \Phi(t/L)$, tức là $\Phi(t/L) - \Phi(0) \le t$. Chia cho $t$ và cho $t \to 0$. Kết quả là $\frac1{L\sqrt{2\pi}} \le 1$.
:::

::: solution exr:cms-median-mean
1. Tích phân của đuôi (@prop:fub-layer-cake) cho
$$ \mathbb{E} \lvert Y - m \rvert = \int_0^\infty \mathbb{P}(\lvert Y - m \rvert \ge t) \, dt \le \int_0^\infty 2e^{-t^2/K^2} \, dt = \sqrt\pi \, K . $$
Vậy $Y$ khả tích và $\lvert \mathbb{E} Y - m \rvert \le \sqrt\pi \, K$. Giả thiết là phát biểu (1) của @thm:sgv-equivalence cho $Y - m$. Vậy $\lVert Y - m \rVert_{\psi_2} \le \sqrt3 K$. Theo phần 4 của @prop:sgv-norm, biến $Y - \mathbb{E} Y = (Y - m) - \mathbb{E}(Y - m)$ có chuẩn không vượt quá $2\sqrt3 K$. Phát biểu (1) với hằng số này là khẳng định cần chứng minh, vì $(2\sqrt3 K)^2 = 12K^2$.
2. Cho $m$ là một trung vị với $m = \mathbb{E} Y + s$ và $s > 0$. Khi đó $\frac12 \le \mathbb{P}(Y \ge m) = \mathbb{P}(Y - \mathbb{E} Y \ge s) \le 2e^{-s^2/K^2}$, nên $s \le K\sqrt{\log4}$. Với $m < \mathbb{E} Y$, dùng $-Y$. Theo @thm:sgv-equivalence, $\lVert Y - \mathbb{E} Y \rVert_{\psi_2} \le \sqrt3 K$. Theo phần 2 của @prop:sgv-norm, hằng số $\mathbb{E} Y - m$ có chuẩn không vượt quá $K\sqrt{\log4}/\sqrt{\log2} = \sqrt2 K$. Vậy $\lVert Y - m \rVert_{\psi_2} \le (\sqrt3 + \sqrt2)K$, và $(\sqrt3 + \sqrt2)^2 = 5 + 2\sqrt6 < 10$.
:::

::: solution exr:cms-sets-functions
1. Hàm $-f$ là $1$-Lipschitz với trung vị $-Mf$. Cận thứ nhất cho $-f$ là $\mu(-f \ge -Mf + t) \le \alpha(t)$, chính là cận thứ hai cho $f$. Tập $\{ \lvert f - Mf \rvert \ge t \}$ là hợp của hai tập đó, và điều này cho cận thứ ba.
2. Hàm $f/L$ là $1$-Lipschitz với trung vị $Mf/L$. Vậy $\mu(\lvert f - Mf \rvert \ge t) \le 2\alpha(t/L)$.
3. Cho $m < m'$ là hai trung vị, và giả sử $m' - m \ge Lt$. Khi đó $\frac12 \le \mu(f \ge m') \le \mu(f \ge m + Lt) \le \alpha(t) < \frac12$, điều này vô lý.
:::

::: solution exr:cms-great-subspheres
1. Gọi $\eta$ là hình chiếu của $\xi$ lên $V$. Nếu $\eta = 0$ thì $d(\xi, V) = 1$ và mỗi điểm của $S_V$ cách $\xi$ một khoảng $\sqrt2$. Cho $\eta \ne 0$, và gọi $\varphi \in [0, \frac\pi2)$ là góc giữa $\xi$ và $\eta$. Khi đó $d(\xi, V) = \sin\varphi$, và điểm $\eta/\lvert \eta \rvert$ của $S_V$ cách $\xi$ một khoảng $2\sin\frac\varphi2$. Vì $\cos\frac\varphi2 \ge \frac1{\sqrt2}$,
$$ \sin\varphi = 2\sin\tfrac\varphi2 \cos\tfrac\varphi2 \ge \sqrt2 \, \sin\tfrac\varphi2 , \qquad \text{nên} \quad 2\sin\tfrac\varphi2 \le \sqrt2 \sin\varphi . $$
2. Hàm $f(\xi) = d(\xi, V)$ là $1$-Lipschitz, và $\mathbb{E} f(\theta) \le (\mathbb{E} f(\theta)^2)^{1/2} = \sqrt{k/n}$ theo @ex:cms-subspace. Theo phần 1, biến cố này nằm trong $\{ f \ge \sqrt{k/n} + t \} \subseteq \{ f - \mathbb{E} f(\theta) \ge t \}$. Bây giờ dùng cận cho một đuôi trong @thm:cms-sphere.
3. Lấy $t = 0.02$. Xác suất không vượt quá $e^{-400/(9\pi^2)} < 0.012$, và $\delta = \sqrt2(\sqrt{0.001} + 0.02) < 0.0731$.
:::

::: solution exr:cms-psi2-lipschitz
1. Phát biểu (4) của @thm:sgv-equivalence đúng với $f(g) - \mathbb{E} f(g)$ và $K = \frac{\pi L}{2\sqrt2}$. Vậy chuẩn không vượt quá $\frac4{\sqrt3} K = \pi\sqrt{2/3} \, L < 2.57 L$.
2. Với $f(x) = x_1$ và $L = 1$, chuẩn là $\lVert g_1 \rVert_{\psi_2} = \sqrt{8/3}$.
3. Theo @thm:cms-sphere, phát biểu (1) của @thm:sgv-equivalence đúng với $K^2 = \frac{9\pi^2}n$. Vậy chuẩn không vượt quá $\sqrt3 K = \frac{3\sqrt3 \, \pi}{\sqrt n}$.
:::

::: solution exr:cms-l1-norm
1. Ta có $\mathbb{E} \lvert g_1 \rvert = \sqrt{2/\pi}$ và $\mathbb{E} g_1^2 = 1$. Vậy $\mathbb{E} Y = \sqrt{2/\pi} \, n$ và $\operatorname{Var} Y = (1 - \frac2\pi)n$. Tỉ số là $\sqrt{\frac\pi2 - 1}/\sqrt n = 0.756/\sqrt n$. Với $n = 1000$, tỉ số này là $0.024$, như trong @fig:cms-lp.
2. Hằng số nhỏ nhất là $\sqrt n$ theo @exr:cms-which-lipschitz. @thm:cms-gauss với $L^2 = n$ và $t = \varepsilon \, \mathbb{E} Y$ cho số mũ $\frac{2t^2}{\pi^2n} = \frac{4\varepsilon^2n}{\pi^3}$ với mỗi đuôi.
3. Theo phần 4 của @prop:sgv-norm, $\lVert \lvert g_i \rvert - \mathbb{E} \lvert g_i \rvert \rVert_{\psi_2} \le 2\sqrt{8/3}$. Vậy @thm:sgv-hoeffding với $\sum K_i^2 = \frac{32n}3$ cho số mũ
$$ \frac{3t^2}{128n} = \frac{3\varepsilon^2n}{64\pi} = 0.0149 \, \varepsilon^2n . $$
Định lý về các hàm Lipschitz cho $\frac4{\pi^3}\varepsilon^2n = 0.129 \, \varepsilon^2n$, tốt hơn $8.6$ lần. Cả hai số mũ đều có cỡ đúng theo $\varepsilon$ và $n$.
:::

::: solution exr:cms-signs
1. Các hàng độc lập, nên các biến độc lập. Ta có $\mathbb{E} \langle r_i, x \rangle^2 = \sum_j x_j^2 = 1$, vì các số hạng hỗn hợp có kỳ vọng $0$. Theo @eq:sgv-signs, $\lVert \langle r_i, x \rangle \rVert_{\psi_2} \le \sqrt{8/3}$, nên @lem:sgv-product cho $\lVert \langle r_i, x \rangle^2 \rVert_{\psi_1} \le \frac83$. Việc quy tâm làm chuẩn tăng không quá $2$ lần (xem phần giải thích sau @def:sgv-psi1).
2. Ta có $\lvert Ax \rvert^2 - 1 = \sum_{i=1}^m \frac1m (\langle r_i, x \rangle^2 - 1)$. Dùng @eq:sgv-bernstein-weights với $K = \frac{16}3$, $a_i = \frac1m$ và $t = \varepsilon$. Số mũ là số nhỏ hơn trong hai số $\frac{\varepsilon^2m}{4K^2} = \frac{9\varepsilon^2m}{1024}$ và $\frac{\varepsilon m}{2K} = \frac{96\varepsilon m}{1024}$. Với $\varepsilon < 1$, đó là số thứ nhất.
3. Nếu $\lvert z^2 - 1 \rvert < \varepsilon$ với $z \ge 0$ thì $\lvert z - 1 \rvert \le \lvert z - 1 \rvert (z + 1) < \varepsilon$. Với $x_i = x_j$, không có gì phải chứng minh. Với các cặp khác, áp dụng phần 2 cho vectơ đơn vị $\frac{x_i - x_j}{\lvert x_i - x_j \rvert}$. Theo cận hợp, xác suất để @eq:cms-distances không đúng không vượt quá $N^2 e^{-9\varepsilon^2m/1024}$. Đại lượng này không vượt quá $\frac1N$ nếu $m \ge \frac{1024}3 \varepsilon^{-2} \log N$, nên $C = 342$ là đủ. Chứng minh không dùng $m \le n$. Với $m > n$, phát biểu vẫn đúng, nhưng một ánh xạ như vậy không làm giảm số chiều.
:::

::: solution exr:cms-exponent
1. Theo @prop:rvd-gallery, $\mathbb{E}\theta_1^2 = \frac1n$, và $\mathbb{E}\theta_1 = 0$. Vậy
$$ \frac1n = \int_0^\infty 2t \, \mathbb{P}(\lvert \theta_1 \rvert \ge t) \, dt \le \int_0^\infty 4te^{-at^2} \, dt = \frac2a . $$
2. Cố định $s > 0$. Theo giả thiết với $t = s/\sqrt n$, $\mathbb{P}(\lvert \sqrt n \, \theta_1 \rvert \ge s) \le 2e^{-a_ns^2/n}$. Theo @thm:rvd-maxwell, vế trái tiến tới $2(1 - \Phi(s)) > 0$. Vậy $\limsup \frac{a_n}n \le -\frac1{s^2} \log(1 - \Phi(s))$ với mỗi $s > 0$. Mật độ của $N(0, 1)$ giảm trên $[s, s + 1]$, nên $1 - \Phi(s) \ge \frac1{\sqrt{2\pi}} e^{-(s+1)^2/2}$. Do đó
$$ \limsup_{n \to \infty} \frac{a_n}n \le \frac{(s + 1)^2 + \log(2\pi)}{2s^2} \to \frac12 \qquad (s \to \infty) . $$
:::

::: solution exr:cms-two-sets
1. Đặt $f(\xi) = d(\xi, A)$ và $\kappa = \mathbb{E} f(\theta)$. Theo @thm:cms-sphere, tập $D = \{ \lvert f - \kappa \rvert \ge \delta \}$ có độ đo không vượt quá $2e^{-cn\delta^2}$. Vậy cả $A$ và $B$ đều không nằm trọn trong $D$. Có một $a' \in A$ với $\lvert 0 - \kappa \rvert < \delta$, nên $\kappa < \delta$. Có một $b \in B$ với $f(b) < \kappa + \delta < 2\delta$. Theo định nghĩa của khoảng cách, có một $a \in A$ với $\lvert a - b \rvert < 2\delta$.
2. Gọi $B$ là phần bù của $A_{2\delta}$. Mọi điểm của $B$ cách $A$ ít nhất là $2\delta$. Vậy kết luận của phần 1 không đúng với $A$ và $B$, và do đó $\sigma_{n-1}(B) \le 2e^{-cn\delta^2}$.
:::

::: solution exr:cms-average-lipschitz
1. Áp dụng bất đẳng thức Jensen với hàm $\lvert \cdot \rvert^p$ trong @eq:cms-path, ta được
$$ \lvert f(g) - f(h) \rvert^p \le \frac2\pi \int_0^{\pi/2} \Big( \frac\pi2 \Big)^p \lvert \langle \nabla f(g_\varphi), \dot g_\varphi \rangle \rvert^p \, d\varphi . $$
Lấy kỳ vọng và đổi chỗ kỳ vọng với tích phân. Với $\varphi$ cố định và một giá trị cố định $v$ của $\nabla f(g_\varphi)$, biến $\langle v, \dot g_\varphi \rangle$ có cùng phân phối với $\lvert v \rvert Z$. Vậy kỳ vọng của hàm dưới dấu tích phân là $\big( \frac\pi2 \big)^p \, \mathbb{E} \lvert Z \rvert^p \, \mathbb{E} \lvert \nabla f(g_\varphi) \rvert^p$, và $g_\varphi$ có cùng phân phối với $g$.
2. Theo phần 1 và định lý Tonelli, $\mathbb{E} \lvert f(g) - f(y) \rvert^p < \infty$ với hầu hết mọi $y$. Lấy một $y$ như vậy. Khi đó $f(g)$ có mômen cấp $p$ hữu hạn, nên khả tích. Với một giá trị cố định của $g$, biến $f(g) - \mathbb{E} f(h)$ là kỳ vọng của $f(g) - f(h)$ theo $h$. Vậy theo bất đẳng thức Jensen $\mathbb{E} \lvert f(g) - \mathbb{E} f(g) \rvert^p \le \mathbb{E} \lvert f(g) - f(h) \rvert^p$. Áp dụng bất đẳng thức Markov cho lũy thừa bậc $p$, ta được khẳng định cần chứng minh.
3. Ở đây $\lvert \nabla f(g) \rvert^4 = 16 \lvert g \rvert^4$, $\mathbb{E} \lvert g \rvert^4 = n^2 + 2n$ và $\mathbb{E} Z^4 = 3$. Cận là
$$ \frac{\pi^4}{16} \cdot 3 \cdot \frac{16(n^2 + 2n)}{\delta^4n^4} = \frac{3\pi^4(n + 2)}{\delta^4n^3} . $$
Cận này có cỡ $n^{-2}$. Nó tiến tới $0$, nhưng chỉ như một lũy thừa của $n$. Với hàm này, @eq:sgv-chi-squared cho một cận giảm theo hàm mũ.
:::

::: solution exr:cms-second-moment
1. Theo @exr:cms-average-lipschitz với $p = 2$, $f(g)$ có mômen cấp hai hữu hạn, và $\mathbb{E}(f(g) - f(h))^2 \le \frac{\pi^2}4 \, \mathbb{E} \lvert \nabla f(g) \rvert^2$, vì $\mathbb{E} Z^2 = 1$. Vế trái là $2\operatorname{Var} f(g)$, vì $f(g)$ và $f(h)$ độc lập và có cùng phân phối.
2. Các hàm $f_\varepsilon$ của @lem:cms-smoothing có $\lvert \nabla f_\varepsilon \rvert \le L$, nên $\operatorname{Var} f_\varepsilon(g) \le \frac{\pi^2}8 L^2$. Vì $\lvert f_\varepsilon - f \rvert \le \varepsilon L \sqrt n$ ở mọi nơi, các phương sai tiến tới $\operatorname{Var} f(g)$ khi $\varepsilon \to 0$.
3. Với $f(x) = x_1$, phương sai là $1$ và vế phải là $\frac{\pi^2}8 = 1.23$. Với $f(x) = \lvert x \rvert^2$, phương sai là $2n$, và vế phải là $\frac{\pi^2}8 \cdot 4n = 4.93n$. Hàm tuyến tính cho thấy không có hằng số nào nhỏ hơn $1$ dùng được. Chương 5 chứng minh bất đẳng thức với hằng số $1$.
:::

::: solution exr:cms-extension-constant
1. Đặt $a = \lvert x \rvert$, $b = \lvert y \rvert$, và gọi $\varphi$ là góc giữa $x$ và $y$. Khi đó
$$ \lvert x - y \rvert^2 - b^2 \Big\lvert \frac xa - \frac yb \Big\rvert^2 = (a^2 + b^2 - 2ab\cos\varphi) - (2b^2 - 2b^2\cos\varphi) = (a - b)(a + b - 2b\cos\varphi) . $$
Nhân tử cuối ít nhất là $a - b$, nên tích ít nhất là $(a - b)^2 \ge 0$. Dấu bằng xảy ra khi và chỉ khi $a = b$.
2. Với $\xi \in S^{n-1}$ ta có $\lvert f(\xi) \rvert \le \mathbb{E} \lvert \xi - \theta \rvert \le (\mathbb{E} \lvert \xi - \theta \rvert^2)^{1/2}$. Ở đây $\mathbb{E} \lvert \xi - \theta \rvert^2 = 2 - 2\,\mathbb{E}\langle \xi, \theta \rangle = 2$. Khi đó trong chứng minh của @thm:cms-sphere, số hạng thứ nhất không vượt quá $\sqrt2 \, \lvert x - y \rvert$. Số hạng thứ hai không vượt quá $\lvert x - y \rvert$ theo phần 1, và với $y = 0$ ta có $\lvert F(x) \rvert \le \sqrt2 \lvert x \rvert$.
3. Với $L$ thay cho $3$, chứng minh cho $c = \frac1{L^2\pi^2}$. Với $L = 1 + \sqrt2$, hằng số này là $\frac1{(3 + 2\sqrt2)\pi^2} = 0.0174$ thay cho $0.0113$.
4. Tọa độ cực cho $w(r)^n = na \int_0^r s^{n-1} e^{-s^2/2} \, ds$. Nhân tử $e^{-s^2/2}$ nằm giữa $e^{-r^2/2}$ và $1$, và điều này cho hai cận. Vậy $w(r)/r \le a^{1/n}$. Lấy đạo hàm của $w^n$ và dùng cận dưới:
$$ w'(r) = \frac{a \, r^{n-1} e^{-r^2/2}}{w(r)^{n-1}} \le a^{1/n} \exp\Big( -\frac{r^2}2 + \frac{(n-1) r^2}{2n} \Big) \le a^{1/n} . $$
Tại $x \ne 0$, đạo hàm của $F$ là một ma trận đối xứng. Ma trận này có giá trị riêng $w'(\lvert x \rvert)$ theo hướng $x$ và $w(\lvert x \rvert)/\lvert x \rvert$ theo các hướng trực giao với $x$. Vậy chuẩn toán tử của nó không vượt quá $a^{1/n}$. Lấy một đoạn thẳng không đi qua $0$. Theo bất đẳng thức giá trị trung bình (@thm:mean-value-inequality), ảnh của hai đầu mút cách nhau không quá $a^{1/n}$ nhân với độ dài của đoạn. Vì $F$ liên tục, khi lấy giới hạn dọc theo đoạn thẳng, ta được cùng kết luận cho một đoạn có một đầu mút tại $0$. Chia một đoạn đi qua $0$ tại điểm $0$ và cộng hai ước lượng.

Còn phải chặn $a$. Với $x > 0$ ta có $\Gamma(x + 1) \ge \int_x^\infty s^x e^{-s} \, ds \ge x^x e^{-x}$. Theo @prop:cvar-sphere-area, $\omega_n = \pi^{n/2}/\Gamma(\frac n2 + 1) \le (2\pi e/n)^{n/2}$, nên $a^{1/n} \le \sqrt{e/n}$.
:::

::: solution exr:cms-two-point
Chứng minh dựa theo [@benyamini1984]. Phép phản xạ $\rho$ giữ nguyên khoảng cách và độ đo $\sigma$ (@thm:cvar-polar).

1. Các tập $A$, $\rho A$ và $S_+$ đóng, nên $A^u$ đóng. Với một điểm $x$ có $\langle x, u \rangle > 0$, xét cặp $\{ x, \rho x \}$. Hai tập $A$ và $A^u$ có cùng số điểm trong cặp này. Vậy $\mathbf{1}_A(x) + \mathbf{1}_A(\rho x) = \mathbf{1}_{A^u}(x) + \mathbf{1}_{A^u}(\rho x)$. Lấy tích phân theo các $x$ này. Phần nằm trên tập $\langle x, u \rangle = 0$ không thay đổi.

2. Với $x, y \in S_+$ ta có $\langle x, \rho y \rangle = \langle x, y \rangle - 2\langle x, u \rangle \langle y, u \rangle$, nên $\lvert x - \rho y \rvert^2 - \lvert x - y \rvert^2 = 4\langle x, u \rangle\langle y, u \rangle \ge 0$.

Bây giờ cho $x \in (A^u)_{\le t}$. Tập $A^u$ compact, nên có một $y \in A^u$ với $\lvert x - y \rvert \le t$. Trong mỗi trường hợp dưới đây, ta chứng tỏ $x$ thuộc $(A_{\le t})^u$.

*Cả $y$ và $\rho y$ đều thuộc $A$.* Vì $\lvert \rho x - \rho y \rvert = \lvert x - y \rvert$, cả $x$ và $\rho x$ đều thuộc $A_{\le t}$. Vậy $x \in A_{\le t} \cap \rho A_{\le t}$.

*Có đúng một trong hai điểm thuộc $A$, và $x \in S_+$.* Khi đó $y \in S_+$. Nếu $y \in A$ thì $x \in A_{\le t}$. Nếu $\rho y \in A$ thì $\rho x \in A_{\le t}$. Trong cả hai trường hợp $x \in S_+ \cap (A_{\le t} \cup \rho A_{\le t})$.

*Có đúng một trong hai điểm thuộc $A$, và $x \notin S_+$.* Khi đó $y$ và $\rho x$ thuộc $S_+$. Theo khẳng định thứ nhất, $\lvert \rho x - y \rvert \le \lvert \rho x - \rho y \rvert = \lvert x - y \rvert \le t$. Vậy cả $x$ và $\rho x$ đều cách $y$ không quá $t$, và sau một phép phản xạ, cả hai đều cách $\rho y$ không quá $t$. Một trong hai điểm $y$ và $\rho y$ thuộc $A$, nên $x \in A_{\le t} \cap \rho A_{\le t}$.

Tập $A_{\le t}$ đóng, nên phần 1 cho $\sigma((A^u)_{\le t}) \le \sigma((A_{\le t})^u) = \sigma(A_{\le t})$.

3. Lớp $\mathcal{C}$ chứa $A$. Gọi $M$ là cận trên đúng của $\sigma(C \cap B)$ trên $\mathcal{C}$, và lấy $C_k \in \mathcal{C}$ với $\sigma(C_k \cap B) \to M$. Các hàm $f_k = d(\cdot, C_k)$ là $1$-Lipschitz với các giá trị trong $[0, 2]$. Theo @thm:asc-arzela-ascoli, có một dãy con hội tụ đều đến một hàm $f$. Ta vẫn ký hiệu dãy con này là $f_k$. Đặt $C = \{ f = 0 \}$, một tập đóng.

Cho $\delta > 0$. Khi $k$ đủ lớn, $\lvert f_k - f \rvert \le \delta$ ở mọi nơi, nên $C_k \subseteq \{ f \le \delta \}$. Từ đó $\sigma(\{ f \le \delta \}) \ge \sigma(A)$, và khi $\delta \to 0$ ta được $\sigma(C) \ge \sigma(A)$. Nói riêng, $C$ khác rỗng. Tương tự, $\sigma(C \cap B) \ge M$.

Cho $t \ge 0$ và $x \in C_{\le t}$. Có một $y \in C$ với $\lvert x - y \rvert \le t$. Khi $k$ đủ lớn, với ngưỡng không phụ thuộc vào $x$, $f_k(x) \le f_k(y) + t \le t + \delta$. Vậy $C_{\le t} \subseteq (C_k)_{\le t + \delta}$ và $\sigma(C_{\le t}) \le \sigma(A_{\le t + \delta})$. Các tập $A_{\le t + \delta}$ giảm dần về $A_{\le t}$ khi $\delta \to 0$. Vậy $\sigma(C_{\le t}) \le \sigma(A_{\le t})$. Với $t = 0$, ta được $\sigma(C) \le \sigma(A)$. Vậy $C \in \mathcal{C}$, và $\sigma(C \cap B) = M$.

4. *Phần chênh lệch có độ đo $0$.* Giả sử $\sigma(B \setminus C) > 0$. Vì $\sigma(B) = \sigma(C)$, ta cũng có $\sigma(C \setminus B) > 0$. Các hình nón dựng trên hai tập này có thể tích dương. Theo định lý mật độ Lebesgue (@thm:ldiff-density), hầu hết mọi điểm của chúng là điểm mật độ. Cho $K = \{ r\xi : 0 < r \le 1, \ \xi \in E \}$ là một hình nón, và cho $0 < r < 1$. Phép nhân với $\frac1{2r}$ đưa các điểm của $K$ gần $r\xi$ đến đúng các điểm của $K$ gần $\frac12\xi$, vì cả hai điểm đều có độ dài nhỏ hơn $1$. Vậy nếu $r\xi$ là một điểm mật độ của $K$ thì $\frac12\xi$ cũng là một điểm mật độ của $K$. Do đó có $x \in C \setminus B$ và $y \in B \setminus C$ sao cho $\frac12x$ và $\frac12y$ lần lượt là các điểm mật độ của hai hình nón.

Ta có $\langle x, e \rangle < s \le \langle y, e \rangle$. Đặt $u = (y - x)/\lvert y - x \rvert$. Khi đó $\langle u, e \rangle > 0$, $\rho x = y$ vì $\lvert x \rvert = \lvert y \rvert$, và $\langle y, u \rangle = (1 - \langle x, y \rangle)/\lvert y - x \rvert > 0$. Ánh xạ $\rho$ tuyến tính và giữ nguyên khoảng cách. Vậy $\frac12y$ là một điểm mật độ của hình nón dựng trên $\rho(C \setminus B)$ và của hình nón dựng trên $B \setminus C$. Trong một hình cầu nhỏ quanh $\frac12y$, mỗi hình nón trong hai hình nón này chiếm hơn một nửa thể tích. Vậy giao của chúng có thể tích dương, kể cả khi chỉ xét bên trong $\{ \langle \cdot, u \rangle > 0 \}$. Điều này có nghĩa là tập
$$ Z = \{ z : \langle z, u \rangle > 0 , \ z \in B \setminus C , \ \rho z \in C \setminus B \} $$
có độ đo dương.

So sánh $C$ với $C^u$ trên một cặp $\{ z, \rho z \}$ có $\langle z, u \rangle > 0$. Vì $\langle z, e \rangle - \langle \rho z, e \rangle = 2\langle z, u \rangle\langle u, e \rangle > 0$, $\rho z \in B$ kéo theo $z \in B$. Vậy số điểm của cặp thuộc $C^u \cap B$ ít nhất bằng số điểm thuộc $C \cap B$. Với $z \in Z$, không có điểm nào của cặp thuộc $C \cap B$, còn điểm $z$ thuộc $C^u \cap B$. Vậy $\sigma(C^u \cap B) \ge \sigma(C \cap B) + \sigma(Z) > M$. Nhưng $C^u \in \mathcal{C}$ theo phần 1 và phần 2, mâu thuẫn.

*Tập $C$ chứa $B$.* Vì $0 < \sigma(B) < 1$, ta có $-1 < s < 1$. Tập $\{ \langle \xi, e \rangle > s \} \setminus C$ là một tập mở trong mặt cầu và có độ đo $0$, nên là tập rỗng. Vì $B$ là bao đóng của $\{ \langle \xi, e \rangle > s \}$ và $C$ đóng, ta có $B \subseteq C$.

5. Với một tập đóng $A$, phần 4 cho $\sigma(B_{\le t}) \le \sigma(C_{\le t}) \le \sigma(A_{\le t})$ với mọi $t \ge 0$. Bây giờ cho $A$ là một tập Borel. Độ đo $\sigma$ hữu hạn trên mặt cầu compact, nên là chính quy trong (@thm:rmk-regular, @prop:rmk-inner-finite). Vậy có các tập đóng $A_k \subseteq A$ với $\sigma(A_k) > 0$ và $\sigma(A_k) \to \sigma(A)$. Cho $B_k = \{ \langle \xi, e \rangle \ge s_k \}$ có độ đo $\sigma(A_k)$. Độ đo của $\{ \langle \xi, e \rangle \ge s' \}$ liên tục và giảm ngặt theo $s' \in [-1, 1]$. Vậy $s_k \ge s$ và $s_k \to s$.

Cho $x \in B_t$. Có một $y \in B$ với $\lvert x - y \rvert < t$. Vì $B$ là bao đóng của $\{ \langle \xi, e \rangle > s \}$, ta có thể chọn $y$ trong tập mở này. Vậy khi $k$ đủ lớn, ta có $y \in B_k$ và $\lvert x - y \rvert \le t - \frac1k$. Điều này có nghĩa là mỗi điểm của $B_t$ thuộc $(B_k)_{\le t - 1/k}$ với mọi $k$ đủ lớn. Theo định lý hội tụ bị trội
$$ \sigma(B_t) \le \liminf_{k \to \infty} \sigma\big( (B_k)_{\le t - 1/k} \big) \le \liminf_{k \to \infty} \sigma\big( (A_k)_{\le t - 1/k} \big) \le \sigma(A_t) . $$
:::

::: solution exr:cms-least-dimension
1. Chúng tôi chạy `Keeps` với $m = 100, 120, \ldots, 220$ và $50$ phép chiếu cho mỗi $m$. Các tỉ lệ là $0$, $0.02$, $0.22$, $0.62$, $0.96$, $1$ và $1$. Chúng không độc lập, vì mỗi lần chiếu dùng cùng các vectơ cơ sở cho mọi $m$. Số $m$ nhỏ nhất ứng với một nửa số phép chiếu là gần $160$, và ứng với gần như mọi phép chiếu là gần $180$. Các điểm và các phép chiếu là ngẫu nhiên, nên một lần chạy khác có thể làm các kết quả lệch đi một bước.
2. Cận là $24 \cdot 25 \cdot \log 100 = 2763$. Cận này lớn gấp hơn mười lần kết quả. Nó thậm chí lớn hơn $n$, nên không cho số chiều nhỏ hơn nào ở đây. Cận phải đúng với mọi tập gồm $100$ điểm và với xác suất $0.99$, và cả cận hợp lẫn cận cho một vectơ đều có phần chưa chặt.
3. Có $4950$ khoảng cách và hai dấu, nên ta lấy giá trị lớn nhất của $9900$ sai số. Theo @prop:sgv-maximum, kỳ vọng của giá trị lớn nhất không vượt quá $\sqrt{2 \log 9900} = 4.29$ độ lệch chuẩn. Phương trình $\frac15 = 4.29 \sqrt{(1 - m/n)/(2m)}$ với $n = 1000$ có nghiệm $m = 187$. Nghiệm này lớn hơn số $160$ của phần 1, vì $4.29$ chỉ là một cận trên của kỳ vọng. Với kỳ vọng $3.86$ trong bảng của @sec:cms-computing cho $10000$ biến, nghiệm là $157$. Cả hai đều là dự đoán chứ không phải chứng minh, vì các sai số chỉ có phân phối xấp xỉ Gauss.
:::

::: solution exr:cms-lean-direction
Hai vế không âm, nên chỉ cần so sánh các bình phương. Với $a = \lvert x \rvert$, $b = \lvert y \rvert$ và $q = \langle x, y \rangle/(ab) \le 1$, hiệu của hai bình phương là $(a - b)^2 + 2(ab - 1)(1 - q) \ge 0$.

```lean
open scoped RealInnerProductSpace

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {x y : E}
    (hx : 1 ≤ ‖x‖) (hy : 1 ≤ ‖y‖) :
    ‖‖x‖⁻¹ • x - ‖y‖⁻¹ • y‖ ≤ ‖x - y‖ := by
  have ha : 0 < ‖x‖ := by linarith
  have hb : 0 < ‖y‖ := by linarith
  have h1 : ‖‖x‖⁻¹ • x‖ = 1 := by
    rw [norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ ha.ne']
  have h2 : ‖‖y‖⁻¹ • y‖ = 1 := by
    rw [norm_smul, norm_inv, norm_norm, inv_mul_cancel₀ hb.ne']
  have hp : ⟪x, y⟫ ≤ ‖x‖ * ‖y‖ := real_inner_le_norm x y
  have hq : ‖x‖⁻¹ * (‖y‖⁻¹ * ⟪x, y⟫) = ⟪x, y⟫ / (‖x‖ * ‖y‖) := by
    field_simp
  have hab : 1 ≤ ‖x‖ * ‖y‖ := one_le_mul_of_one_le_of_one_le hx hy
  have hr : ⟪x, y⟫ / (‖x‖ * ‖y‖) ≤ 1 := (div_le_one (by positivity)).2 hp
  have hs : ⟪x, y⟫ / (‖x‖ * ‖y‖) * (‖x‖ * ‖y‖) = ⟪x, y⟫ :=
    div_mul_cancel₀ _ (by positivity)
  refine le_of_sq_le_sq ?_ (norm_nonneg _)
  rw [norm_sub_sq_real, norm_sub_sq_real, h1, h2, real_inner_smul_left,
    real_inner_smul_right, hq]
  nlinarith [sq_nonneg (‖x‖ - ‖y‖), mul_nonneg (sub_nonneg.2 hab) (sub_nonneg.2 hr)]
```
:::
