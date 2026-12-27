---
title: "Lời giải"
source: content/P7-mathematical-statistics/07-empirical-processes/solutions.md
source_hash: "e242c399"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dnkc-opening
1. Với hai thứ tự. Mọi giá trị của một mẫu phải nhỏ hơn mọi giá trị của mẫu kia.
2. Khi đó hai giá trị có thể bằng nhau. Thứ tự không cho biết giá trị nào đứng trước, và cả hai hàm có thể có bước nhảy tại cùng một điểm.
3. Ta được $x = \frac{28}{200} \sqrt{100} = 1.4$.
:::

::: answer chk:dnkc-glivenko
1. Số lớn nhất trong hữu hạn dãy tiến tới $0$ cũng tiến tới $0$. Với vô hạn ngoặc, điều này có thể không đúng.
2. Đó là phân phối đặt khối lượng bằng nhau tại các $X_i$ có $F(X_i) \le M$, trong đó các điểm bằng nhau thì cộng khối lượng. Dưới phân phối này, $\lVert F \rVert_{Q,2} \le M$, nên bán kính $\varepsilon \lVert F \rVert_{Q,2}$ không vượt quá $\varepsilon M$. Dưới $P_n$, một giá trị lớn của $F$ có thể làm cho bán kính lớn.
3. “Có”. Tập $[0, 2\pi]$ là compact, hàm này liên tục theo $\theta$, và giá trị tuyệt đối của nó không vượt quá $1$. Ta áp dụng được @ex:dnkc-criteria.
:::

::: answer chk:dnkc-weak
1. Với mọi ánh xạ mà mỗi $h(X_n)$ đều đo được, chẳng hạn với các ánh xạ đo được Borel.
2. Hữu hạn hình cầu phủ $T$, nên vectơ hữu hạn chiều tại các tâm của chúng gần với toàn bộ quỹ đạo.
3. “Không”. Với $n \delta > 2 \pi$, mỗi khoảng có độ dài nhỏ hơn $\delta$ và gần $\delta$ chứa trọn một chu kỳ sóng, nên $w_\delta(X_n) = 2$.
:::

::: answer chk:dnkc-donsker
1. Ta có $P(f + c)(g + c) - P(f + c) \, P(g + c) = P f g - P f \, P g$, vì mọi số hạng còn lại triệt tiêu.
2. Ở Bước 3, đối với phân phối $R$ có mật độ $F^2 / Q F^2$ đối với $Q$.
3. “Có”. Lớp này có số chiều VC là $4$ (P8, Mục 9.3) và hàm bao $1$. Các hình chữ nhật có cạnh hữu tỉ thu nhỏ dần về một hình chữ nhật cho trước cho thấy lớp này thỏa mãn quy tắc về cận trên đúng.
:::

::: answer chk:dnkc-kolmogorov
1. Từ này bắt đầu bằng $-$ và có độ dài $4$. Đường đi thuộc $B_1, \ldots, B_4$ và thuộc $A_1, A_2, A_3$, tổng cộng là $7$ tập. Tổng các dấu là $0 + 1 = 1$.
2. Khi hai cỡ bằng nhau, tổng các bước là $0$, và mọi đường đi có cùng một xác suất. Vậy phép đếm cho phân phối chính xác. Với một mẫu, không có phép đếm như vậy.
3. Ta được $x = 0.2 \sqrt{80 \cdot 120 / 200} = 1.3856$ và $1 - K(x) = 0.0430$.
:::

::: answer chk:dnkc-functional-delta
1. Trong định lý, $h_n = r_n (T_n - \theta)$ thay đổi theo $n$, và chỉ giới hạn của nó là cố định. Các quỹ đạo $\sqrt n \, (F_n - F)$ có bước nhảy, nên chúng không thuộc $\mathbb{D}_0$.
2. Trong hệ thức $h_j(y) = h(q(u)) + o(1)$: điểm $y$ phụ thuộc vào $j$ và tiến tới $q(u)$ đều theo $u$.
3. Ở đây $f = 1$, nên giới hạn là $-B(\frac12)$ với phương sai $\frac12 - \frac14 = \frac14$.
:::

::: answer chk:dnkc-m-estimators
1. Bước 1, vì @eq:dnkc-size cần $P (\delta L)^2 < \infty$. Khi đó các Bước 2 và 3 cũng không còn đúng.
2. Điều kiện 3. Với $\lvert \theta \rvert \le 1$, đoạn $[\theta - 2, \theta + 2]$ là tập con của $[-3, 3]$, nên $P m_\theta$ là hằng số ở đó và $V = 0$.
3. Chứng minh vẫn cho tốc độ: Bước 2 cho $\sqrt n \, (\hat\theta_n - \theta_0) = O_P(1)$. Chứng minh không cho phân phối giới hạn.
:::

::: answer chk:dnkc-rates
1. Trong tổng của các cận $\frac8c 2^{(\alpha - 2) j}$ trên các lớp vỏ.
2. Đặt $d' = \sqrt d$. Khi đó điều kiện 1 đúng cho $d'$ với bình phương, và tập $d' \le \delta$ là tập $d \le \delta^2$, với cận $\omega_n(\delta^2) = \delta$. Vậy $d'(\hat\theta_n) = O_P(n^{-1/2})$ và $d(\hat\theta_n) = O_P(1/n)$.
3. Mật độ có bước nhảy tại $-1$ và $1$, nên không liên tục ở gần $\theta_0 \pm 1$. Ta có $P m_\theta = 1 - \frac12 \lvert \theta \rvert$ với $\lvert \theta \rvert \le 2$, nên $\theta_0 = 0$. Cực đại này là một điểm gãy, như trong câu hỏi 2.
:::

::: answer chk:dnkc-computing
1. Ta được $\frac{\sqrt{2\pi}}{0.5} e^{-\pi^2 / 2} = 0.0361$.
2. Các giá trị $(X_i - \bar X)/s$ không thay đổi nếu ta tịnh tiến dữ liệu và nhân dữ liệu với một số dương, và $\hat D$ chỉ phụ thuộc vào các giá trị này.
3. Ta được $\sqrt{\ln 40 / 800} = 0.0679$, bằng một nửa của $0.1358$.
:::

## Bài tập

::: solution exr:dnkc-three-atoms
Sai khác những tập không đáng kể, có bốn hàm, ứng với $t < 0$, $0 \le t < 1$, $1 \le t < 2$ và $t \ge 2$. Kỳ vọng của chúng là $0$, $\frac12$, $\frac34$ và $1$. Kỳ vọng của các hàm trong cùng một ngoặc khác nhau nhiều nhất là $P(u - l)$.

Với $\varepsilon = \frac14$, không ngoặc nào chứa hai trong bốn loại, nên ta cần ít nhất $4$ ngoặc. Các ngoặc từ $\mathbf{1}_{(-\infty, a]}$ đến $\mathbf{1}_{(-\infty, b)}$ với $(a, b) = (0, 1)$, $(1, 2)$, $(2, \infty)$ và ngoặc từ $0$ đến $\mathbf{1}_{(-\infty, 0)}$ có $P(u - l) = 0$ và chứa cả lớp. Vậy số ngoặc là $4$.

Với $\varepsilon = 0.3$, ngoặc từ $\mathbf{1}_{(-\infty, 0]}$ đến $\mathbf{1}_{(-\infty, 2)}$ có $P(u - l) = \frac14$ và chứa loại thứ hai và loại thứ ba. Các kỳ vọng $0$, $\frac12$ và $1$ khác nhau hơn $0.3$, nên cần ba ngoặc. Số ngoặc là $3$.
:::

::: solution exr:dnkc-bridge-covariance
Với $s \le t$, ta có $f_s f_t = f_s$, nên hiệp phương sai là $P f_s - P f_s \, P f_t = s - s t$. Nói chung, hiệp phương sai là $\min(s, t) - s t$. Với chuyển động Brown
$$ \operatorname{Cov}(W_s - s W_1, W_t - t W_1) = \min(s, t) - s t - s t + s t = \min(s, t) - s t . $$
Cả hai quá trình là quá trình Gauss có kỳ vọng $0$, nên mọi vectơ của chúng có cùng phân phối. Phương sai $t (1 - t)$ lớn nhất tại $t = \frac12$, ở đó nó bằng $\frac14$.
:::

::: solution exr:dnkc-size-three
Với $\binom63 = 20$, $\binom64 = 15$, $\binom65 = 6$ và $\binom66 = 1$, ta được
$$ \begin{aligned} P(D \ge \tfrac13) &= \tfrac{2}{20} (15 - 6 + 1) = 1 , \\ P(D \ge \tfrac23) &= \tfrac{2}{20} \cdot 6 = 0.6 , \\ P(D \ge 1) &= \tfrac2{20} = 0.1 . \end{aligned} $$
Vậy $D$ bằng $\frac13$, $\frac23$ và $1$ với các xác suất $0.4$, $0.5$ và $0.1$. Khoảng cách bằng $1$ với hai thứ tự $XXXYYY$ và $YYYXXX$.
:::

::: solution exr:dnkc-rational-intervals
Cho $\varepsilon > 0$. Quanh mỗi $X_i$, lấy một khoảng có đầu mút hữu tỉ và có độ dài không vượt quá $\frac\varepsilon n$. Hợp $A$ của $n$ khoảng này có $P_n(A) = 1$ và $P(A) \le \varepsilon$. Vậy cận trên đúng ít nhất là $1 - \varepsilon$ với mọi $\varepsilon$. Số này không vượt quá $1$, vì $P_n(A)$ và $P(A)$ thuộc $[0, 1]$.

Cận trên đúng này không đạt được, trừ trên một tập không đáng kể. Để có giá trị $1$, ta cần $P_n(A) = 1$ và $P(A) = 0$, hoặc $P_n(A) = 0$ và $P(A) = 1$. Trong trường hợp thứ nhất, $A$ là một tập hữu hạn các điểm hữu tỉ và chứa mọi dữ liệu, và biến cố này có xác suất $0$. Trong trường hợp thứ hai, $[0, 1] \setminus A$ là một tập hữu hạn các điểm hữu tỉ, và lập luận như trên cũng đúng.
:::

::: solution exr:dnkc-finite
*Bằng định lý.* Một lớp hữu hạn thỏa mãn quy tắc về cận trên đúng với hàm bao $F = \max_i \lvert f_i \rvert$, và $P F^2 \le \sum_i P f_i^2 < \infty$. Mọi số phủ không vượt quá $m$, nên $H(\varepsilon) \le \ln m$ và $J(1) \le \sqrt{\ln m}$.

*Bằng định lý giới hạn trung tâm.* Không gian $\ell^\infty(\mathcal{F})$ là $\mathbb{R}^m$ với chuẩn là giá trị tuyệt đối lớn nhất. Ánh xạ $G_n$ là một vectơ ngẫu nhiên. Vậy sự hội tụ trong @def:dnkc-weak là sự hội tụ thông thường, và @thm:lind-multivariate cho giới hạn $N(0, \Sigma)$ với $\Sigma_{ij} = P f_i f_j - P f_i \, P f_j$, đây là phân phối của cầu Brown theo $P$. Một tập hữu hạn là hoàn toàn bị chặn đối với khoảng cách bằng $1$ giữa hai điểm khác nhau bất kỳ, và mọi hàm trên tập đó liên tục đều.
:::

::: solution exr:dnkc-union
Đặt $\mathcal{H} = \mathcal{F} \cup \mathcal{G}$. Hợp của hai lớp con đếm được cho quy tắc về cận trên đúng đối với $\mathcal{H}$, và tổng của hai hàm bao là một hàm bao có bình phương khả tích.

Gọi $\rho_1$ và $\rho_2$ là các khoảng cách của $\mathcal{F}$ và $\mathcal{G}$ trong @def:dnkc-donsker. Trên $\mathcal{H}$, đặt $\rho$ bằng $\min(\rho_1, 1)$ với hai điểm của $\mathcal{F}$, bằng $\min(\rho_2, 1)$ với hai điểm của $\mathcal{G} \setminus \mathcal{F}$, và bằng $1$ trong trường hợp còn lại. Đây là một khoảng cách: nếu ba điểm của một bất đẳng thức tam giác không cùng thuộc một phần thì một số hạng ở vế phải bằng $1$, còn vế trái không vượt quá $1$. Tập $\mathcal{H}$ hoàn toàn bị chặn đối với $\rho$, vì cả hai phần đều như vậy.

Theo chiều đảo nêu sau @thm:dnkc-criterion, $G_n$ đồng liên tục tiệm cận trên $\mathcal{F}$ đối với $\rho_1$ và trên $\mathcal{G}$ đối với $\rho_2$. Với $\delta < 1$, hai điểm có $\rho < \delta$ thuộc cùng một phần. Vậy thay đổi lớn nhất trên $\mathcal{H}$ không vượt quá số lớn hơn trong hai thay đổi lớn nhất đó, và $G_n$ đồng liên tục tiệm cận trên $\mathcal{H}$. Các vectơ hội tụ theo @thm:lind-multivariate. Theo @thm:dnkc-criterion, $G_n \Rightarrow G_P$ trong $\ell^\infty(\mathcal{H})$, và các quỹ đạo của $G_P$ thuộc $UC_\rho(\mathcal{H})$.
:::

::: solution exr:dnkc-one-side
1. Trong chứng minh của @thm:dnkc-two-samples, biến cố này là: đường đi chạm đường thẳng ở độ cao $k$. Đây là tập $A_1$. Phản xạ phần của đường đi sau lần chạm thứ nhất. Ta được một song ánh lên tập các đường đi từ $0$ đến $2k$, và có $\binom{2n}{n+k}$ đường đi như vậy.
2. Lấy dữ liệu đều và hai mẫu có cùng cỡ $n$. Như trong chứng minh của @thm:dnkc-kolmogorov, $\sqrt{n/2} \, D^+ \Rightarrow \sup B$, vì $z \mapsto \sup_t z(t)$ liên tục. Với $x > 0$, đặt $k = \lceil x \sqrt{2n} \rceil$. Khi đó $k^2/n \to 2 x^2$, và theo @eq:dnkc-ratio và dòng tiếp sau đó
$$ P \big( \sqrt{n/2} \, D^+ \ge x \big) = \binom{2n}{n+k} \Big/ \binom{2n}{n} \to e^{-2x^2} . $$
Theo @thm:wconv-portmanteau, $P(\sup B \ge x) \ge e^{-2x^2}$ đối với nửa đường thẳng đóng, và đối với nửa đường thẳng mở, $P(\sup B > y) \le e^{-2 y^2}$ với mỗi $y > 0$. Với $y < x$, ta được $P(\sup B \ge x) \le P(\sup B > y) \le e^{-2y^2}$, và khi $y \to x$, ta được $P(\sup B \ge x) = e^{-2x^2}$ với mọi $x > 0$. Hàm này liên tục theo $x$, nên ta cũng có $P(\sup B > x) = e^{-2x^2}$.
:::

::: solution exr:dnkc-discs
*Số chiều.* Phần bù của hình tròn có tâm $c$ và bán kính $r$ là tập các điểm có $\lvert x \rvert^2 - 2 \langle c, x \rangle + \lvert c \rvert^2 - r^2 > 0$. Các hàm này thuộc không gian tuyến tính có số chiều $4$ do $1$, $x_1$, $x_2$ và $\lvert x \rvert^2$ sinh ra. Theo @prop:vcu-linear, lớp các phần bù có số chiều VC không vượt quá $4$, và một lớp tập hợp cùng với lớp các phần bù của nó tách hoàn toàn cùng những tập điểm. Theo phần 1 của @ex:dnkc-vc-classes, các phần dưới đồ thị của các hàm chỉ thị có số chiều không vượt quá $4$.

*Quy tắc về cận trên đúng.* Cho một hình tròn có tâm $c$ và bán kính $r \ge 0$. Chọn các tâm hữu tỉ $c_k$ có $\lvert c_k - c \rvert \le \frac1k$ và các bán kính hữu tỉ $r_k$ thuộc $[r + \frac1k, r + \frac3k]$. Hình tròn ứng với $c_k$ và $r_k$ chứa hình tròn đã cho. Một điểm ở ngoài hình tròn đã cho có khoảng cách $r + \eta$ đến $c$ với $\eta > 0$, nên điểm đó ở ngoài các hình tròn mới khi $\frac4k < \eta$. Vậy các hàm chỉ thị hội tụ tại mọi điểm.

Hàm bao là $1$. Khẳng định suy ra từ @cor:dnkc-vc-donsker.
:::

::: solution exr:dnkc-cramer-mises
Vì $F$ liên tục, các biến $F(X_i)$ có phân phối đều trên $[0, 1]$. Gọi $U_n$ là hàm phân phối thực nghiệm của chúng. Hầu chắc chắn $F_n = U_n \circ F$. Vậy $C_n = \int_0^1 Z_n(t)^2 \, dt$ với $Z_n(t) = \sqrt n \, (U_n(t) - t)$. Các hàm đo được bị chặn tạo thành một không gian con đóng $\mathbb{D}$ của $\ell^\infty([0, 1])$, không gian này chứa mọi quỹ đạo của $Z_n$ và $B$. Sự hội tụ $Z_n \Rightarrow B$ cũng đúng trong $\mathbb{D}$, theo phần 3 của @lem:dnkc-portmanteau. Trên $\mathbb{D}$, ánh xạ $z \mapsto \int_0^1 z(t)^2 \, dt$ liên tục, vì
$$ \Big\lvert \int_0^1 (y^2 - z^2) \, dt \Big\rvert \le \lVert y - z \rVert \, ( \lVert y \rVert + \lVert z \rVert ) . $$
Từ @prop:dnkc-mapping, ta suy ra giới hạn. Với mỗi $t$, biến $n U_n(t)$ có phân phối nhị thức, nên $E Z_n(t)^2 = t (1 - t)$. Theo định lý Tonelli, $E \, C_n = \int_0^1 t (1 - t) \, dt = \frac12 - \frac13 = \frac16$ với mọi $n$. Giới hạn có cùng kỳ vọng, vì $E B(t)^2 = t (1 - t)$.
:::

::: solution exr:dnkc-trimmed-mean
Gọi $\varphi$ là ánh xạ phân vị của @lem:dnkc-quantile với $a = \alpha$ và $b = 1 - \alpha$, và đặt $\Lambda(g) = \frac{1}{1 - 2\alpha} \int_\alpha^{1-\alpha} g(u) \, du$. Đây là một ánh xạ tuyến tính liên tục trên các hàm đo được trong $\ell^\infty([\alpha, 1 - \alpha])$, và $T = \Lambda \circ \varphi$. Vì $\Lambda$ tuyến tính và liên tục, ta có thể áp dụng ánh xạ này cho thương trong @eq:dnkc-hadamard. Vậy $T$ có đạo hàm $\Lambda \circ \varphi_F'$. Với $u = F(y)$, $q = F^{-1}(\alpha)$ và $q' = F^{-1}(1 - \alpha)$
$$ T_F'(h) = - \frac{1}{1 - 2\alpha} \int_\alpha^{1 - \alpha} \frac{h(F^{-1}(u))}{f(F^{-1}(u))} \, du = - \frac{1}{1 - 2\alpha} \int_q^{q'} h(y) \, dy . $$
Theo @thm:dnkc-functional-delta, giới hạn là $T_F'(B \circ F)$, và $\sqrt n \, (T(F_n) - T(F)) - T_F'(\sqrt n \, (F_n - F)) \to 0$ theo xác suất. Với một quan sát $x$, ta có $\int_q^{q'} \mathbf{1}\{x \le y\} \, dy = q' - c(x)$, trong đó $c(x) = \max(q, \min(q', x))$. Vậy
$$ T_F' \big( \sqrt n \, (F_n - F) \big) = \frac{1}{1 - 2\alpha} \, \frac{1}{\sqrt n} \sum_{i=1}^n \big( c(X_i) - E c(X_1) \big) . $$
Phân phối giới hạn là $N(0, \sigma^2)$ với $\sigma^2 = \operatorname{Var} c(X_1) / (1 - 2\alpha)^2$, tức là phương sai của dữ liệu đã được chuyển vào $[q, q']$, chia cho bình phương của tỉ lệ được giữ lại.

Với $N(0, 1)$ và $\alpha = 0.1$, ta có $q' = -q = 1.2816$, và với mật độ $\varphi_0$ của $N(0, 1)$, phương sai là
$$ \sigma^2 = \frac{1 - 2\alpha - 2 q' \varphi_0(q') + 2 \alpha q'^2}{(1 - 2\alpha)^2} = 1.0604 . $$
Đối với trung bình, phương sai này là $1$, và đối với trung vị là $1.5708$.
:::

::: solution exr:dnkc-lipschitz-functions
Cho $0 < \varepsilon \le 1$, đặt $m = \lfloor 1/\varepsilon \rfloor$ và $t_i = i \varepsilon$ với $0 \le i \le m$. Với $f \in \mathcal{F}$, đặt $k_i = \lfloor f(t_i)/\varepsilon \rfloor$. Khi đó $k_0 = 0$. Các số $f(t_i)/\varepsilon$ và $f(t_{i+1})/\varepsilon$ khác nhau nhiều nhất là $1$, nên $\lvert k_{i+1} - k_i \rvert \le 1$. Vậy có nhiều nhất $3^m \le 3^{1/\varepsilon}$ dãy $(k_0, \ldots, k_m)$.

Với mỗi dãy xuất hiện, chọn một hàm $g \in \mathcal{F}$ có dãy đó. Giả sử $f$ có cùng dãy với $g$. Khi đó $\lvert f(t_i) - g(t_i) \rvert < \varepsilon$ với mọi $i$. Với mỗi $t \in [0, 1]$, có một $t_i \le t$ với $t - t_i \le \varepsilon$, nên
$$ \lvert f(t) - g(t) \rvert \le \lvert f(t) - f(t_i) \rvert + \lvert f(t_i) - g(t_i) \rvert + \lvert g(t_i) - g(t) \rvert < 3 \varepsilon . $$
Vậy $3^{1/\varepsilon}$ hình cầu bán kính $3 \varepsilon$ phủ $\mathcal{F}$.

Lớp này có hàm bao $1$, vì $\lvert f(t) \rvert \le t \le 1$. Với mọi phân phối $Q$ trên $[0, 1]$, ta có $\lVert f - g \rVert_{Q,2} \le \sup \lvert f - g \rvert$. Vậy $H(\varepsilon) \le \frac{3 \ln 3}{\varepsilon}$ với $0 < \varepsilon \le 1$, và
$$ J(1) \le \sqrt{3 \ln 3} \int_0^1 \varepsilon^{-1/2} \, d\varepsilon = 2 \sqrt{3 \ln 3} < \infty . $$
Các hàm đã chọn ứng với $\varepsilon = 1, \frac12, \frac13, \ldots$ tạo thành một lớp con đếm được, và mỗi $f \in \mathcal{F}$ là giới hạn đều của một dãy các hàm này. Vậy quy tắc về cận trên đúng được thỏa mãn, và ta áp dụng được @thm:dnkc-donsker. Ở đây, số chiều VC của các phần dưới đồ thị là vô hạn, nên @cor:dnkc-vc-donsker không giúp được gì.
:::

::: solution exr:dnkc-jump
Ở đây $F(t) = 0$ với $t < 0$ và $F(t) = \frac{1 + t}{2}$ với $0 \le t \le 1$. Theo @eq:dnkc-donsker-line và ánh xạ liên tục $z \mapsto \sup_t z(t)$, giới hạn là $S = \sup_t B(F(t))$. Các giá trị của $F$ là $0$ và mọi điểm của $[\frac12, 1]$. Vì $B(0) = B(1) = 0$, giới hạn là $S = \max_{1/2 \le u \le 1} B(u) \ge 0$. Tại bước nhảy $t = 0$, quá trình giới hạn có giá trị $B(\frac12)$ với phân phối $N(0, \frac14)$.

*Một chuyển động Brown.* Quá trình $(1 - u) \, W(u/(1-u))$ trên $[0, 1)$ là một quá trình Gauss có các quỹ đạo liên tục, và với $s \le u$, hiệp phương sai của quá trình này là $(1 - s)(1 - u) \frac{s}{1-s} = s (1 - u)$. Vậy quá trình này có cùng phân phối với $B$ trên $[0, 1)$. Với $r = \frac{u}{1-u}$ và $1 - u = \frac{1}{1 + r}$
$$ \begin{aligned} P(S \le x) &= P \big( W(r) \le x (1 + r) \text{ với mọi } r \ge 1 \big) , \\ P(\sup B > x) &= P \big( W(r) > x (1 + r) \text{ tại một điểm } r \ge 0 \big) . \end{aligned} $$

*Một đường thẳng.* Với $a, x > 0$, quá trình $W(a r / x) \sqrt{x/a}$ cũng là một chuyển động Brown. Vậy với $r = a r'/x$ và theo @exr:dnkc-one-side
$$ \begin{aligned} & P \big( W(r) > a + x r \text{ tại một điểm } r \ge 0 \big) \\ & \quad = P \big( W(r') > \sqrt{a x} \, (1 + r') \text{ tại một điểm } r' \ge 0 \big) = e^{-2 a x} . \end{aligned} $$

*Phân phối.* Đặt $w = W(1)$, biến này có phân phối $N(0, 1)$. Sau thời điểm $1$, quá trình $W(1 + r) - w$ là một chuyển động Brown không phụ thuộc vào $w$. Quá trình này không được vượt quá $x (2 + r) - w = (2x - w) + x r$. Với $w < 2x$, xác suất của biến cố này là $1 - e^{-2x(2x - w)}$, và với $w \ge 2x$, xác suất này là $0$. Với mật độ $\varphi_0$ của $N(0, 1)$
$$ \begin{aligned} P(S \le x) &= \int_{-\infty}^{2x} \varphi_0(w) \big( 1 - e^{-4x^2 + 2xw} \big) \, dw \\ &= \Phi(2x) - e^{-2x^2} \int_{-\infty}^{2x} \varphi_0(w - 2x) \, dw , \end{aligned} $$
vì $\varphi_0(w) e^{2xw} = \varphi_0(w - 2x) e^{2x^2}$. Tích phân cuối cùng bằng $\frac12$. Vậy $P(S \le x) = \Phi(2x) - \frac12 e^{-2x^2}$.

Với một $F$ liên tục, xác suất vượt quá $x = 1.2239$ là $e^{-2x^2} = 0.05$. Ở đây, xác suất này là $1 - \Phi(2x) + \frac12 e^{-2x^2} = 0.0322$. Bảng của các phân phối liên tục cho một xác suất quá lớn.
:::

::: solution exr:dnkc-regression-jump
Đặt $m_\theta(x, y) = - (y - \mathbf{1}\{x > \theta\})^2$. Ước lượng này cực đại hóa $P_n m_\theta$.

*Kỳ vọng.* Với $\theta > \theta_0$, hai tiêu chuẩn chỉ khác nhau khi $\theta_0 < x \le \theta$. Khi đó $y = 1 + e$, và
$$ m_\theta - m_{\theta_0} = - (1 + e)^2 + e^2 = - (1 + 2e) . $$
Với $\theta < \theta_0$, chúng chỉ khác nhau khi $\theta < x \le \theta_0$. Khi đó $y = e$, và $m_\theta - m_{\theta_0} = - (e - 1)^2 + e^2 = - (1 - 2 e)$. Vì $e$ không phụ thuộc vào $X$ và có kỳ vọng $0$, trong cả hai trường hợp ta có $P(m_\theta - m_{\theta_0}) = - \lvert \theta - \theta_0 \rvert = - d(\theta)^2$. Vậy điều kiện 1 của @thm:dnkc-rate được thỏa mãn với $c = 1$ trên toàn bộ $[0, 1]$, và ta có thể lấy $\delta_0 = 1$.

*Quá trình.* Tập $d(\theta) \le \delta$ là $\lvert \theta - \theta_0 \rvert \le \delta^2$. Trước hết xét $\theta > \theta_0$. Các hàm là $g \, \mathbf{1}_{I_\theta}$ với $g = -(1 + 2e)$ và $I_\theta = (\theta_0, \theta]$. Hàm bao là $F_\delta = \lvert g \rvert \, \mathbf{1}_A$ với $A = (\theta_0, \theta_0 + \delta^2]$. Giả sử $Q$ có $\lVert F_\delta \rVert_{Q,2} > 0$, và gọi $R$ là phân phối có mật độ $F_\delta^2 / Q F_\delta^2$ đối với $Q$. Khi đó
$$ \lVert g \mathbf{1}_{I_\theta} - g \mathbf{1}_{I_{\theta'}} \rVert_{Q,2} = \lVert F_\delta \rVert_{Q,2} \, \lVert \mathbf{1}_{I_\theta} - \mathbf{1}_{I_{\theta'}} \rVert_{R,2} . $$
Trong hai khoảng $I_\theta$ bất kỳ, một khoảng chứa khoảng kia, nên số chiều VC của chúng không vượt quá $1$, và theo @eq:dnkc-subgraph-bound, $H(\varepsilon) \le 7 \ln(4/\varepsilon)$ với $\varepsilon < 1$. Theo @eq:dnkc-size, kỳ vọng của cận trên đúng của $\lvert G_n(m_\theta - m_{\theta_0}) \rvert$ không vượt quá một hằng số nhân với $\lVert F_\delta \rVert_{P,2} \le \delta \, (E (1 + 2e)^2)^{1/2}$. Phía bên kia cũng như vậy, với $1 - 2e$. Vậy điều kiện 2 được thỏa mãn với $\omega_n(\delta) = C \delta$ và $\alpha = 1$. Các $\theta$ hữu tỉ giảm dần đến giới hạn của chúng cho quy tắc về cận trên đúng.

*Tốc độ.* Điều kiện 3 được thỏa mãn với $r_n = \sqrt n / C$, trong đó $C \ge 1$ và $n \ge C^2$. Đối với điều kiện 4, ta có $P_n m_{\hat\theta_n} \ge P_n m_{\theta_0}$. Để có tính vững, ta dùng $\delta = 1$: kỳ vọng của $\sup_\theta \lvert (P_n - P)(m_\theta - m_{\theta_0}) \rvert$ không vượt quá $C / \sqrt n$. Cận trên đúng này ít nhất bằng $d(\hat\theta_n)^2$, như ta thấy khi lấy $\theta = \hat\theta_n$, nên $d(\hat\theta_n) \to 0$ theo xác suất. Định lý cho $\sqrt n \, \lvert \hat\theta_n - \theta_0 \rvert^{1/2} = O_P(1)$, tức là $n (\hat\theta_n - \theta_0) = O_P(1)$.
:::

::: solution exr:dnkc-bridge-eigenvalues
1. Gọi $g(t)$ là vế trái. Khi đó
$$ g(t) = (1 - t) \int_0^t s \sin(\pi j s) \, ds + t \int_t^1 (1 - s) \sin(\pi j s) \, ds . $$
Vậy $g(0) = g(1) = 0$. Ta lấy đạo hàm hai lần. Trong $g'$, hai số hạng đến từ các cận của tích phân triệt tiêu nhau, và $g''(t) = - t \sin(\pi j t) - (1 - t) \sin(\pi j t) = - \sin(\pi j t)$. Hàm $\frac{1}{\pi^2 j^2} \sin(\pi j t)$ có cùng đạo hàm bậc hai và có cùng các giá trị tại $0$ và $1$. Vậy hai hàm này bằng nhau.
2. Đặt $\phi_j(t) = \sqrt2 \sin(\pi j t)$ và $Z_j = \pi j \int_0^1 B(t) \phi_j(t) \, dt$. Các tích phân này là giới hạn của các tổng Riemann, nên các biến $Z_j$ có phân phối chuẩn đồng thời với kỳ vọng $0$. Theo phần 1
$$ E Z_i Z_j = \pi^2 i j \int_0^1 \! \int_0^1 (\min(s, t) - s t) \, \phi_i(s) \phi_j(t) \, ds \, dt = \frac{j}{i} \int_0^1 \phi_i(t) \phi_j(t) \, dt . $$
Số này bằng $1$ khi $i = j$ và bằng $0$ khi $i \ne j$, nên các biến $Z_j$ độc lập và có phân phối $N(0, 1)$. Các hàm $\phi_j$ là một hệ trực chuẩn đầy đủ của $L_2([0, 1])$: thác triển một hàm lên $[-1, 1]$ thành một hàm lẻ, và dùng chuỗi Fourier của hàm đó. Đẳng thức Parseval cho quỹ đạo của $B$ là $\int_0^1 B^2 \, dt = \sum_j \big( \int B \phi_j \, dt \big)^2 = \sum_j Z_j^2 / (\pi^2 j^2)$.
3. Vì $\sum_j j^{-2} = \frac{\pi^2}{6}$ và $\sum_j j^{-4} = \frac{\pi^4}{90}$, kỳ vọng là $\frac16$, và phương sai là $\sum_j \frac{2}{\pi^4 j^4} = \frac{1}{45}$. Với $\lambda \ge 0$, ta có $E e^{-\lambda a Z^2} = (1 + 2 \lambda a)^{-1/2}$ khi $Z$ có phân phối $N(0, 1)$. Theo định lý hội tụ trội và tích Euler $\sinh z = z \prod_j \big( 1 + \frac{z^2}{\pi^2 j^2} \big)$
$$ E \exp \Big( - \lambda \int_0^1 B^2 \, dt \Big) = \prod_{j=1}^\infty \Big( 1 + \frac{2 \lambda}{\pi^2 j^2} \Big)^{-1/2} = \Big( \frac{\sqrt{2\lambda}}{\sinh \sqrt{2 \lambda}} \Big)^{1/2} . $$

Anderson và Darling nghiên cứu các thống kê như vậy, có thêm trọng số, theo cách này [@andersondarling1952].
:::

::: solution exr:dnkc-normality-table
Lấy dữ liệu từ $N(0, 1)$, như trong @ex:dnkc-normality. Trong $100{,}000$ mẫu mô phỏng cỡ $20$ (hạt giống $20$, $7$, `TestNormalityExercise`), ta tìm được các điểm trong hàng thứ hai. Hàng thứ ba là một bảng đã công bố [@abdimolin2007].

| | 10 phần trăm | 5 phần trăm | 1 phần trăm |
| --- | --- | --- | --- |
| mô phỏng | $0.1765$ | $0.1920$ | $0.2225$ |
| đã công bố | $0.1764$ | $0.1920$ | $0.2226$ |

Chương trình lần lượt lấy một mẫu chuẩn rồi một mẫu mũ từ cùng một dãy số ngẫu nhiên. Vì vậy, sau mẫu thứ nhất, các mẫu chuẩn không còn là các mẫu của ví dụ, dù hạt giống như nhau. Điểm 5 phần trăm khác $0.1918$ một lượng nhỏ hơn một sai số chuẩn. Với ngưỡng $0.1918$ của ví dụ đó, kiểm định bác bỏ $58.3$ phần trăm số mẫu từ một phân phối mũ.
:::

::: solution exr:dnkc-lean
Dùng các ngoặc ứng với $\frac\varepsilon2$. Với mọi $n$ đủ lớn, trung bình của mỗi đầu trong hữu hạn đầu của các ngoặc khác tích phân của đầu đó một lượng nhỏ hơn $\frac\varepsilon2$. Đây là `Filter.eventually_all_finset`. Phần còn lại là tính đơn điệu và `linarith`.

```lean
open MeasureTheory Filter Topology

example {S : Type*} [MeasurableSpace S] {P : Measure S} (E : ℕ → (S → ℝ) → ℝ)
    (hE : ∀ n, Monotone (E n)) (F : Set (S → ℝ)) (hF : ∀ f ∈ F, Integrable f P)
    (hB : ∀ ε > 0, ∃ B : Finset ((S → ℝ) × (S → ℝ)),
      (∀ b ∈ B, Integrable b.1 P ∧ Integrable b.2 P ∧ ∫ x, b.2 x ∂P < ∫ x, b.1 x ∂P + ε ∧
        Tendsto (E · b.1) atTop (𝓝 (∫ x, b.1 x ∂P)) ∧
        Tendsto (E · b.2) atTop (𝓝 (∫ x, b.2 x ∂P))) ∧
      ∀ f ∈ F, ∃ b ∈ B, b.1 ≤ f ∧ f ≤ b.2) :
    ∀ ε > 0, ∀ᶠ n in atTop, ∀ f ∈ F, |E n f - ∫ x, f x ∂P| < ε := by
  intro ε hε
  obtain ⟨B, hB₁, hB₂⟩ := hB (ε / 2) (by positivity)
  have h : ∀ᶠ n in atTop, ∀ b ∈ B,
      ∫ x, b.1 x ∂P - ε / 2 < E n b.1 ∧ E n b.2 < ∫ x, b.2 x ∂P + ε / 2 := by
    rw [Filter.eventually_all_finset]
    intro b hb
    obtain ⟨-, -, -, h₁, h₂⟩ := hB₁ b hb
    exact (h₁.eventually_const_lt (by linarith)).and (h₂.eventually_lt_const (by linarith))
  filter_upwards [h] with n hn f hf
  obtain ⟨b, hb, hl, hu⟩ := hB₂ f hf
  obtain ⟨i₁, i₂, hw, -, -⟩ := hB₁ b hb
  have a₁ := integral_mono i₁ (hF f hf) hl
  have a₂ := integral_mono (hF f hf) i₂ hu
  have c₁ := hE n hl
  have c₂ := hE n hu
  have := hn b hb
  rw [abs_lt]
  constructor <;> linarith
```
:::
