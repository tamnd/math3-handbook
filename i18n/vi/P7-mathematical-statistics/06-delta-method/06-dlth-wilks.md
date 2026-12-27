---
title: "Định lý Wilks"
source: content/P7-mathematical-statistics/06-delta-method/06-dlth-wilks.md
source_hash: "6537f45b"
translator: agent
reviewed_by: ""
---

Bây giờ đường cong của Mục 6.1 là một hàm của $k$ tham số, và giả thuyết là một mặt.

## Hàm log hợp lý gần như là bậc hai

Cho $X_1, X_2, \ldots$ độc lập có một phân phối trong mô hình $\{P_\theta : \theta \in \Theta\}$, $\Theta \subseteq \mathbb{R}^k$, với hàm điểm $s_\theta$ và thông tin $I(\theta)$. Đặt $\ell_n(\theta) = \sum_i \ln p_\theta(X_i)$. Trong mục này, $\theta_0$ là tham số thật, và mô hình thỏa mãn các điều kiện của @cor:mzes-mle tại $\theta_0$. Vậy $\theta_0$ là một điểm trong, và $I = I(\theta_0)$ khả nghịch.

::: lemma lem:dlth-quadratic (Khai triển bậc hai) {lean="none: không có trong Mathlib"}
Với $h \in \mathbb{R}^k$ sao cho $\theta_0 + h/\sqrt n$ ở gần $\theta_0$, đặt
$$ \ell_n \big( \theta_0 + \tfrac{h}{\sqrt n} \big) - \ell_n(\theta_0) = h^{\mathsf T} G_n s_{\theta_0} - \tfrac12 h^{\mathsf T} I h + \varrho_n(h) . $$ {#eq:dlth-quadratic}
Nếu $h_n$ là các vectơ ngẫu nhiên với $h_n/\sqrt n = o_P(1)$, thì $\varrho_n(h_n) = o_P(\lvert h_n \rvert^2)$.
:::

::: proof
Đặt $u = h/\sqrt n$ và cho $\lvert u \rvert \le \delta$. Với mỗi quan sát, công thức Taylor cho $\ln p_{\theta_0 + u} - \ln p_{\theta_0} = u^{\mathsf T} s_{\theta_0} + \int_0^1 (1 - t) \, u^{\mathsf T} \dot s_{\theta_0 + tu} u \, dt$. Ta lấy tổng trên mọi dữ liệu. Vì $P s_{\theta_0} = 0$, các số hạng đầu cho $h^{\mathsf T} G_n s_{\theta_0}$. Gọi $q_\delta$ là cận trên đúng của $\lvert \dot s_\theta - \dot s_{\theta_0} \rvert$ trên $\lvert \theta - \theta_0 \rvert \le \delta$. Khi đó $\lvert \varrho_n(h) \rvert \le \frac12 \lvert h \rvert^2 ( \lvert P_n \dot s_{\theta_0} + I \rvert + P_n q_\delta )$. Số hạng thứ nhất trong dấu ngoặc tiến tới $0$ theo xác suất, theo luật số lớn và đẳng thức $V = I$ trong @cor:mzes-mle. Kỳ vọng $P q_\delta$ nhỏ khi $\delta$ nhỏ, như trong chứng minh của @eq:mzes-local-lln, và $P_n q_\delta$ nhỏ với xác suất lớn theo bất đẳng thức Markov.
:::

## Ba thống kê

Giả thuyết là $\theta \in \Theta_0$ với $\Theta_0 \subseteq \Theta$. Giả thuyết này *đặt ra $r$ điều kiện* nếu sau một phép đổi tham số trơn, nó cố định $r$ trong $k$ tham số. Nói chính xác hơn, có một ánh xạ $g = (g_1, \ldots, g_k)$ từ một lân cận của $\theta_0$ lên một tập mở của $\mathbb{R}^k$. Ánh xạ $g$ có ánh xạ ngược, cả hai đều khả vi liên tục hai lần, và gần $\theta_0$ tập $\Theta_0$ là tập $g_1 = \cdots = g_r = 0$. Đặt $\gamma = (g_1, \ldots, g_r)$, với đạo hàm $\dot\gamma$ cỡ $r \times k$.

Cho $\hat\theta$ và $\hat\theta^0$ là các ước lượng có giá trị lần lượt trong $\Theta$ và $\Theta_0$. Ta cần hai tính chất:

1. *tính vững*: $\hat\theta \to \theta_0$ và $\hat\theta^0 \to \theta_0$ theo xác suất;
2. *điểm gần cực đại*: với một hình cầu $B$ nào đó quanh $\theta_0$, ta có $\ell_n(\hat\theta) \ge \sup_B \ell_n - o_P(1)$ và $\ell_n(\hat\theta^0) \ge \sup_{B \cap \Theta_0} \ell_n - o_P(1)$.

Các ước lượng hợp lý cực đại vững có cả hai tính chất. Ba thống kê là
$$ \begin{aligned} Q_n^{L} &= 2 \big( \ell_n(\hat\theta) - \ell_n(\hat\theta^0) \big) , \\ Q_n^{W} &= n \, \gamma(\hat\theta)^{\mathsf T} \big( \dot\gamma \, I^{-1} \dot\gamma^{\mathsf T} \big)^{-1} \gamma(\hat\theta) , \\ Q_n^{S} &= n \, \big( P_n s_{\hat\theta^0} \big)^{\mathsf T} I(\hat\theta^0)^{-1} \, P_n s_{\hat\theta^0} . \end{aligned} $$ {#eq:dlth-three}
Trong dòng thứ hai, $\dot\gamma$ và $I$ được lấy tại $\hat\theta$. Ánh xạ $\gamma$ chỉ xác định gần $\theta_0$. Nếu $\hat\theta$ nằm ở nơi khác, ta cho $Q_n^W$ một giá trị tùy ý; xác suất của trường hợp này tiến tới $0$. Thống kê thứ nhất thuộc về kiểm định tỉ số hợp lý (@def:hyt-lrt). **Kiểm định Wald** bác bỏ nếu $Q_n^W$ lớn. Kiểm định này chỉ cần ước lượng trong mô hình đầy đủ, và biểu thức trong dấu ngoặc ước lượng ma trận hiệp phương sai của $\sqrt n \, \gamma(\hat\theta)$. **Kiểm định theo hàm điểm** bác bỏ nếu $Q_n^S$ lớn. Kiểm định này chỉ cần ước lượng dưới giả thuyết.

::: theorem thm:dlth-wilks (Wilks, Wald, Rao) {lean="none: không có trong Mathlib"}
Cho mô hình thỏa mãn các điều kiện của @cor:mzes-mle tại $\theta_0$. Giả sử giả thuyết đúng, $\theta_0 \in \Theta_0$, và đặt ra $r$ điều kiện, $1 \le r \le k$. Cho $\hat\theta$ và $\hat\theta^0$ là các ước lượng vững và là các điểm gần cực đại như trên. Khi đó ba thống kê trong @eq:dlth-three chỉ khác nhau một lượng $o_P(1)$, và mỗi thống kê hội tụ theo phân phối tới $\chi^2_r$.
:::

*Dàn ý của chứng minh.*

1. Ta đổi tham số để giả thuyết trở thành một không gian con tuyến tính.
2. Khai triển bậc hai cho thấy cả hai sai số đều là $O_P(1/\sqrt n)$.
3. Trong các tọa độ $w = I^{1/2} h$, hàm log hợp lý gần bằng $-\frac12 \lvert Z_n - w \rvert^2$ cộng với một hằng số. Vậy $\hat\theta$ ứng với $Z_n$, và $\hat\theta^0$ ứng với hình chiếu của $Z_n$ lên một không gian con (@fig:dlth-wilks-geometry).
4. Cả ba thống kê gần bằng bình phương khoảng cách từ $Z_n$ đến không gian con này.

::: figure fig:dlth-wilks-geometry {fig=p7-dlth-wilks-geometry width=0.95 panels=2}
Ý nghĩa hình học của chứng minh với $k = 2$ và $r = 1$. (a) Điểm $\hat h = \sqrt n \, (\hat\theta - \theta_0)$, đường thẳng của giả thuyết, và hai đường mức của hàm log hợp lý bậc hai. Một đường mức tiếp xúc với đường thẳng tại điểm $\hat h^0$. (b) Cùng hình đó trong các tọa độ $w = I^{1/2} h$. Các đường mức là các đường tròn có tâm $Z_n$, và đường tròn lớn tiếp xúc với đường thẳng tại $\Pi Z_n$. Thống kê $Q_n^L$ gần bằng bình phương độ dài của đoạn nét đứt giữa hai điểm này.
:::

::: proof
*Bước 1.* Gọi $\kappa$ là ánh xạ ngược của $g$, với $\lambda = g(\theta)$; ta có thể giả sử $g(\theta_0) = 0$. Theo @prop:unbi-information-rules, mô hình $P_{\kappa(\lambda)}$ có hàm điểm $\tilde s_\lambda = \dot\kappa^{\mathsf T} s_{\kappa(\lambda)}$ và thông tin $\tilde I = \dot\kappa^{\mathsf T} I \dot\kappa$. Đạo hàm của $\tilde s_\lambda$ gồm $\dot\kappa^{\mathsf T} \dot s \, \dot\kappa$ và các đạo hàm cấp hai của $\kappa$ nhân với các phần tử của $s$. Gần $0$, đạo hàm này liên tục theo $\lambda$ và bị chặn bởi một hằng số nhân với $M + \lvert s_{\theta_0} \rvert$, trong đó $M$ là cận của $\lvert \dot s_\theta \rvert$. Vậy mô hình mới cũng thỏa mãn các điều kiện. Giá trị của $Q_n^L$ không đổi. Với $Q_n^S$, ta có $s^{\mathsf T} \dot\kappa \, (\dot\kappa^{\mathsf T} I \dot\kappa)^{-1} \dot\kappa^{\mathsf T} s = s^{\mathsf T} I^{-1} s$. Với $Q_n^W$, gọi $J = (\mathbf{1}_r \;\, 0)$ là ma trận cỡ $r \times k$ lấy ra $r$ tọa độ đầu tiên. Bây giờ các điều kiện là $J \lambda = 0$, và $J \tilde I^{-1} J^{\mathsf T} = J \dot g \, I^{-1} \dot g^{\mathsf T} J^{\mathsf T} = \dot\gamma \, I^{-1} \dot\gamma^{\mathsf T}$. Vậy từ đây ta có $\theta_0 = 0$, và gần $0$ tập $\Theta_0$ là không gian con $H = \{ h : Jh = 0 \}$ có số chiều $k - r$.

*Bước 2.* Đặt $\hat h = \sqrt n \, \hat\theta$ và $\hat h^0 = \sqrt n \, \hat\theta^0$, đặt $\Delta_n = G_n s_0 \Rightarrow N(0, I)$, và gọi $c > 0$ là trị riêng nhỏ nhất của $I$. Vì $\ell_n(\hat\theta) - \ell_n(0) \ge - o_P(1)$, @lem:dlth-quadratic cho $\frac12 ( c - o_P(1) ) \lvert \hat h \rvert^2 \le \lvert \hat h \rvert \, \lvert \Delta_n \rvert + o_P(1)$. Từ đó, với xác suất tiến tới $1$, ta có $\frac c4 \lvert \hat h \rvert^2 \le \lvert \hat h \rvert \lvert \Delta_n \rvert + 1$. Vì $\Delta_n = O_P(1)$, ta được $\hat h = O_P(1)$. Điểm $0$ thuộc $\Theta_0$, nên cùng lập luận đó cho $\hat h^0 = O_P(1)$.

*Bước 3.* Đặt $Z_n = I^{-1/2} \Delta_n$, nên $Z_n \Rightarrow Z \sim N(0, \mathbf{1}_k)$. Với $h_n = O_P(1)$ và $w_n = I^{1/2} h_n$, khai triển @eq:dlth-quadratic là
$$ \ell_n \big( \tfrac{h_n}{\sqrt n} \big) - \ell_n(0) = \tfrac12 \lvert Z_n \rvert^2 - \tfrac12 \lvert Z_n - w_n \rvert^2 + o_P(1) . $$ {#eq:dlth-square}
Đặt $\hat w = I^{1/2} \hat h$ và $\hat w^0 = I^{1/2} \hat h^0$. Ta so sánh $\hat w$ với điểm $w_n = Z_n$. Vì $\hat\theta$ là một điểm gần cực đại, $\lvert Z_n - \hat w \rvert^2 \le o_P(1)$. Bây giờ gọi $\Pi$ là phép chiếu trực giao lên $I^{1/2} H$. Điểm $\hat w^0$ thuộc $I^{1/2} H$ với xác suất tiến tới $1$, và ta so sánh nó với $\Pi Z_n$. Hai điểm so sánh này ứng với các tham số $h_n/\sqrt n$ với $h_n = O_P(1)$. Vậy với xác suất tiến tới $1$, các tham số này thuộc $B$, và tham số thứ hai cũng thuộc $\Theta_0$. Do đó
$$ \lvert Z_n - \Pi Z_n \rvert^2 + \lvert \Pi Z_n - \hat w^0 \rvert^2 = \lvert Z_n - \hat w^0 \rvert^2 \le \lvert Z_n - \Pi Z_n \rvert^2 + o_P(1) . $$
Từ đó
$$ \hat w = Z_n + o_P(1) , \qquad \hat w^0 = \Pi Z_n + o_P(1) . $$ {#eq:dlth-argmax}

*Bước 4.* Đặt $\Pi' = \mathbf{1}_k - \Pi$. Ma trận này đối xứng, lũy đẳng và có hạng $r$. Ta chỉ ra rằng mỗi thống kê là $\lvert \Pi' Z_n \rvert^2 + o_P(1)$. Khi đó @thm:wconv-mapping và @thm:nlm-idempotent-chi-squared cho phân phối giới hạn $\chi^2_r$.

Theo @eq:dlth-square, $Q_n^L = \lvert Z_n - \hat w^0 \rvert^2 - \lvert Z_n - \hat w \rvert^2 + o_P(1)$, và @eq:dlth-argmax cho khẳng định.

Theo @eq:mzes-segment, $\sqrt n \, P_n s_{\hat\theta^0} = \Delta_n - W_n \hat h^0$ với $W_n \to I$ theo xác suất. Vế phải là $I^{1/2} (Z_n - \hat w^0) + o_P(1) = I^{1/2} \Pi' Z_n + o_P(1)$. Thông tin là hàm liên tục, nên $I(\hat\theta^0)^{-1} \to I^{-1}$. Ta được khẳng định cho $Q_n^S$.

Đặt $K = I^{-1/2} J^{\mathsf T}$, một ma trận cỡ $k \times r$ có hạng $r$. Khi đó $J \hat h = K^{\mathsf T} \hat w = K^{\mathsf T} Z_n + o_P(1)$, và
$$ Q_n^W = (J \hat h)^{\mathsf T} \big( J I(\hat\theta)^{-1} J^{\mathsf T} \big)^{-1} J \hat h = Z_n^{\mathsf T} K (K^{\mathsf T} K)^{-1} K^{\mathsf T} Z_n + o_P(1) . $$
Ma trận $K (K^{\mathsf T} K)^{-1} K^{\mathsf T}$ là phép chiếu trực giao lên không gian cột của $K$. Không gian cột này có số chiều $r$, và nó trực giao với $I^{1/2} H$, vì $K^{\mathsf T} I^{1/2} h = J h = 0$ với $h \in H$. Vậy ma trận này là $\Pi'$.
:::

Ta có thể ước lượng thông tin tại một điểm bất kỳ hội tụ đến $\theta_0$, và $- P_n \dot s$ tại điểm này có thể thay cho $I$, theo @eq:mzes-local-lln. Định lý nói về giới hạn dưới giả thuyết; Mục 10.7 xét các giả thuyết đối. P2 mô tả giả thuyết bằng $r$ phương trình có các gradient độc lập tuyến tính (@thm:hyt-wilks). @exr:dlth-equations chỉ ra rằng hai cách mô tả là như nhau.

## Hai ví dụ

::: example ex:dlth-table (Trở lại với bảng)
Coi $20$ cặp, mỗi cặp gồm một bệnh nhân được điều trị và một người đối chứng, là $20$ quan sát. Ở đây $k = 2$, và giả thuyết $p_1 = p_2$ đặt ra một điều kiện. Khi đó $Q^L = G = 5.134$. Tại ước lượng chung $\hat p = 0.425$, thông tin là ma trận $\mathbf{1}_2/(\hat p (1 - \hat p))$. Các hiệu $0.6 - 0.425$ và $0.25 - 0.425$ là $\pm 0.175$, nên $Q^S = 20 \cdot 2 \cdot 0.175^2/(0.425 \cdot 0.575) = 5.013$. Vậy thống kê Pearson là thống kê theo hàm điểm. Thống kê Wald phụ thuộc vào cách viết giả thuyết. Với $\gamma = p_1 - p_2$, thống kê này là $20 \cdot 0.35^2/(0.6 \cdot 0.4 + 0.25 \cdot 0.75) = 5.731$, còn với lôgarit của tỉ số chênh, nó là $4.763$. Hai thống kê kia không đổi khi ta đổi tham số.
:::

::: example ex:dlth-gamma (Một trong hai tham số gamma)
Các khoảng thời gian có phân phối mũ hay không? Lấy phân phối gamma với tham số hình dạng $a$ và kỳ vọng $\mu$, cả hai chưa biết, và giả thuyết $a = 1$. Với mỗi $a$, giá trị $\mu$ tốt nhất là $\bar x$. Đặt $D = \ln \bar x - \frac1n \sum_i \ln x_i$ và $\psi = (\ln \Gamma)'$. Khi đó
$$ \tfrac1n Q^L = 2 \big( \hat a \ln \hat a - \ln \Gamma(\hat a) - (\hat a - 1)(D + 1) \big) , \qquad \ln \hat a - \psi(\hat a) = D . $$
Thông tin là một ma trận đường chéo với phần tử $\psi'(a) - \frac1a$ ứng với tham số hình dạng. Vậy $Q^W = n (\hat a - 1)^2 (\psi'(\hat a) - 1/\hat a)$. Hàm điểm của tham số hình dạng tại $a = 1$ là $-\psi(1) - D$, trong đó $-\psi(1) = 0.5772$ là hằng số Euler, và $\psi'(1) = \frac{\pi^2}{6}$. Vậy $Q^S = n (0.5772 - D)^2/(\frac{\pi^2}{6} - 1)$. Với $n = 50$ và $D = 0.40$, ta được $\hat a = 1.393$, $Q^L = 3.07$, $Q^W = 2.43$ và $Q^S = 2.43$. Không kiểm định nào bác bỏ ở mức $5$ phần trăm.
:::

*Các tập tin cậy.* Với mỗi giá trị $c$, kiểm định giả thuyết $\gamma(\theta) = c$ bằng $Q_n^L$. Như trong @thm:hyt-duality, các giá trị $c$ không bị bác bỏ tạo thành một tập tin cậy cho $\gamma(\theta)$. Xác suất phủ của tập này là xác suất để giá trị thật không bị bác bỏ, và xác suất đó tiến tới $1 - \alpha$.

::: check chk:dlth-wilks
1. Một giả thuyết nói rằng ba trong năm kỳ vọng bằng nhau. Có bao nhiêu bậc tự do?
2. Với giả thuyết đơn $\theta = \theta_0$, viết ra ba thống kê.
3. Chứng minh dùng điều kiện giả thuyết đúng ở chỗ nào?
:::
