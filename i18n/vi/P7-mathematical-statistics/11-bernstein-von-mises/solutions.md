---
title: "Lời giải"
source: content/P7-mathematical-statistics/11-bernstein-von-mises/solutions.md
source_hash: "a3b0d3fd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:brvm-opening
1. Nhiều nhất là $0.0074$, khoảng cách với $n = 1000$.
2. Đối với Ann. Cô ấy gán xác suất cho các giá trị của $\theta$, và đối với cô ấy, xác suất của khoảng này gần bằng $0.95$. Đối với Bob, $\theta$ là một số cố định. Số $0.95$ là một tính chất của phương pháp đã tạo ra khoảng đó.
:::

::: answer chk:brvm-posterior
1. Entropy tương đối có thể vô hạn ở gần $\theta_0$ bao nhiêu tùy ý. Với các phân phối đều trên $(\theta, \theta + 1)$, nó vô hạn với mỗi $\theta \ne \theta_0$. Khi đó $K_\varepsilon = \{ \theta_0 \}$, và mỗi tiên nghiệm có mật độ gán cho tập này khối lượng $0$.
2. “Không”. Phân phối hậu nghiệm gán khối lượng $1$ cho $(0, \frac12)$ với mọi dữ liệu, và ở đó $\lvert \theta - 0.6 \rvert \ge 0.1$.
:::

::: answer chk:brvm-tests
1. Ta chỉ có @eq:brvm-cut-score khi $\theta \to \theta_0$. Ở xa, kỳ vọng của hàm điểm bị cắt có thể lại gần $0$.
2. Với $\theta$ gần $1$, góc này gần góc $0$, nên $P_\theta$ gần $P_{\theta_0}$, nhưng $\lvert \theta - \theta_0 \rvert$ gần $1$. Với mỗi $n$ và mỗi kiểm định, $E_\theta (1 - \psi_n)$ tiến tới $1 - E_{\theta_0} \psi_n$ khi $\theta \to 1$. Vậy hai sai lầm không thể cùng tiến tới $0$.
:::

::: answer chk:brvm-theorem
1. Các trọng số $w_n$ chứa $\pi(\theta)/\pi(\theta_0)$, và cận của mẫu số ở bước 3 cũng vậy. Với mật độ $\frac32 \theta^2$, mật độ của $h$ gần như tỉ lệ với $h^2 \exp(h \Delta_n - \frac12 I h^2)$. Mật độ này bằng $0$ tại $h = 0$ và có hai đỉnh. Đây không phải là một phân phối chuẩn.
2. “Có”. Ở gần $0.3$, tiên nghiệm có mật độ hằng $\frac12$, và các kiểm định cho đồng xu tồn tại. Điểm $0.9$ ở xa $\theta_0$, và ở đó tiên nghiệm có thể là một phân phối bất kỳ.
:::

::: answer chk:brvm-consequences
1. Phần 2. Khoảng cách biến phân toàn phần chỉ thấy khối lượng ở xa mà không thấy khối lượng đó xa bao nhiêu. Một phân phối hậu nghiệm có một khối lượng nhỏ ở xa có thể có kỳ vọng vô hạn.
2. Tới $1$. Theo @eq:brvm-consistent, khối lượng tập trung ở gần giá trị đúng $\theta < \theta_0$.
:::

::: answer chk:brvm-misspecified
1. Bây giờ $\bar X$ có độ lệch chuẩn $\frac{1}{2 \sqrt n}$. Xác suất phủ là $2 \Phi(2 \cdot 1.96) - 1 = 0.9999$.
2. Với $\eta = 1$, các xác suất phủ là $0.95$ và $0.673$, còn với $\eta = \frac14$, chúng là $0.9999$ và $0.95$. Không có $\eta$ nào đúng cho cả hai.
:::

::: answer chk:brvm-laplace
1. Đỉnh có độ rộng $n^{-1/2}$ theo mỗi chiều trong $k$ chiều. Chỉ có hình hộp nhỏ này là đáng kể đối với tích phân.
2. Số $\ln B_{10}$ giảm đi $\ln 10 = 2.30$. Tiêu chuẩn không chứa tiên nghiệm nên không thay đổi.
:::

::: answer chk:brvm-failures
1. Tính khả vi theo trung bình bình phương. Với $h > 0$, phân phối $P_{\theta_0 + h}$ gán xác suất $\frac{h}{\theta_0 + h}$ cho $\{ p_{\theta_0} = 0 \}$, và theo @eq:cgla-new-mass, xác suất này phải là $o(h^2)$.
2. Xác suất đó là $0.9^{20} = 0.1216$.
:::

::: answer chk:brvm-computing
1. Bước ngẫu nhiên chỉ dùng hiệu $f(y) - f(x)$, và lôgarit của bằng chứng là một hằng số trong $f$.
2. Xác suất đó là $0.95^{20} = 0.358$. Khi đó khoảng của Bob là điểm $0$ và không chứa $0.05$. Vậy xác suất phủ nhiều nhất là $0.642$.
:::

## Bài tập

::: solution exr:brvm-poisson
Hàm hợp lý là một bội của $\theta^{30} e^{-10 \theta}$. Vậy mật độ hậu nghiệm là một bội của $\theta^{31} e^{-11 \theta}$. Đây là phân phối gamma với hình dạng $32$ và cường độ $11$. Kỳ vọng của nó là $\frac{32}{11} = 2.909$ và độ lệch chuẩn là $\frac{\sqrt{32}}{11} = 0.514$. Ước lượng hợp lý cực đại là $3$, và thông tin là $I(\theta) = \frac1\theta$. Với $\hat I_n = \frac13$, phân phối chuẩn là $N(3, 0.3)$ với độ lệch chuẩn $0.548$. Phương pháp của Mục 11.9 cho khoảng cách $0.101$ giữa hai phân phối.
:::

::: solution exr:brvm-three-of-twenty
Tâm là $0.15$ và sai số chuẩn là $\sqrt{0.15 \cdot 0.85/20} = 0.0798$. Vậy khoảng này là $0.15 \pm 1.96 \cdot 0.0798 = (-0.006, 0.306)$. Nó chứa các số âm, mà số âm không phải là xác suất. Phân phối hậu nghiệm $\operatorname{Beta}(4, 18)$ bị lệch và có nhiều khối lượng hơn về bên phải. Với ít dữ liệu như vậy, ta báo cáo khoảng chính xác $(0.054, 0.363)$ cùng với tiên nghiệm của nó.
:::

::: solution exr:brvm-shrink
Theo @thm:conj-normal-normal, phân phối hậu nghiệm có độ chính xác $n + 1$ và kỳ vọng $\frac{n \bar X}{n + 1}$. Với $n = 4$, đó là $N(0.8, 0.2)$. Định lý thay nó bằng $N(1, 0.25)$. Hai tâm khác nhau $\frac{\bar X}{n + 1}$, và độ lệch chuẩn là $(n + 1)^{-1/2}$. Với $\bar X = 1$, thương là $(n + 1)^{-1/2}$, và nó nhỏ hơn $\frac{1}{10}$ nếu $n \ge 100$.
:::

::: solution exr:brvm-stirling
Với $x = nu$ và $f(u) = \ln u - u + 1$, ta được $n! = n^{n + 1} e^{-n} \int_0^\infty e^{n f(u)} \, du$. Ta có $f(1) = f'(1) = 0$ và $f''(1) = -1$. Với $u = 1 + s/\sqrt n$, ta có
$$ \sqrt n \int_0^\infty e^{n f(u)} \, du = \int_{-\sqrt n}^\infty e^{n f(1 + s/\sqrt n)} \, ds . $$
Với $s$ cố định, số mũ tiến tới $-\frac{s^2}{2}$. Với $0 < u \le 2$, ta có $f''(u) = -u^{-2} \le -\frac14$, nên $f(u) \le -\frac18 (u - 1)^2$. Với $u \ge 2$, hàm này lõm và $f(1) = 0$, nên $f(u) \le (u - 1) f(2) \le -\frac18 (u - 1)$, vì $f(2) = -0.307$. Do đó số mũ không vượt quá $-\frac18 \min(s^2, \lvert s \rvert)$ với mọi $n \ge 1$. Theo định lý hội tụ trội, tích phân tiến tới $\int e^{-s^2/2} \, ds = \sqrt{2\pi}$. Vậy $n! = n^{n + 1} e^{-n} \sqrt{2 \pi/n} \, (1 + o(1))$, và đây là điều phải chứng minh.
:::

::: solution exr:brvm-two-normals
Ánh xạ $x \mapsto \Sigma^{-1/2} x$ và một phép quay không làm thay đổi khoảng cách. Vậy ta có thể lấy $\Sigma = \mathbf{1}_k$, $b = 0$ và $a = \delta e_1$ với $\delta = \lvert \Sigma^{-1/2} (a - b) \rvert$. Thương của hai mật độ là $\exp(\delta x_1 - \frac{\delta^2}{2})$. Thương này lớn hơn $1$ khi $x_1 > \frac\delta2$. Vậy khoảng cách là hiệu các xác suất của tập này,
$$ \Phi \big( \tfrac\delta2 \big) - \Phi \big( {-\tfrac\delta2} \big) = 2 \Phi \big( \tfrac\delta2 \big) - 1 . $$
Với $\delta = 0.1$, khoảng cách là $0.0399$. Đặt $t_n = \sqrt n \, (T_n - \theta_0) - I^{-1} \Delta_n$. Nếu cả hai phần của @thm:brvm-main đều đúng thì khoảng cách giữa $N(0, I^{-1})$ và $N(t_n, \hat I_n^{-1})$ tiến tới $0$ theo xác suất. Với $t_n \ne 0$, nửa không gian $\{ x : t_n^{\mathsf T} I x \le t_n^{\mathsf T} I t_n \}$ có khối lượng $\Phi(\lvert I^{1/2} t_n \rvert)$ dưới phân phối thứ nhất và $\frac12$ dưới phân phối thứ hai. Vậy $t_n \to 0$ theo xác suất. Do đó điều kiện đối với $T_n$ cũng là điều kiện cần.
:::

::: solution exr:brvm-no-mean
*Phần 1.* Ta có $\frac14 < g(\theta) < \frac34$, nên $L_n(\theta) \ge 4^{-n}$ với mọi dữ liệu. Do đó $\int \lvert \theta \rvert L_n \, d\pi \ge 4^{-n} \int \lvert \theta \rvert \, d\pi = \infty$.

*Phần 2.* Hàm $g$ có đạo hàm liên tục $g'(\theta) = \frac{1}{4 (1 + \lvert \theta \rvert)^2} > 0$. Không gian mẫu có hai điểm. Các hàm $\sqrt g$ và $\sqrt{1 - g}$ khả vi, nên tích phân trong @eq:cgla-dqm là tổng của hai số hạng $o(h^2)$. Thông tin $I = \frac{g'^2}{g (1 - g)}$ dương. Cho $\varepsilon > 0$, và gọi $2d$ là số nhỏ hơn trong hai số $g(\theta_0 + \varepsilon) - g(\theta_0)$ và $g(\theta_0) - g(\theta_0 - \varepsilon)$. Vì $g$ tăng, từ $\lvert \theta - \theta_0 \rvert \ge \varepsilon$ suy ra $\lvert g(\theta) - g(\theta_0) \rvert \ge 2d$. Kiểm định bác bỏ khi tỉ lệ mặt ngửa khác $g(\theta_0)$ ít nhất $d$ có các sai lầm không vượt quá $2 e^{-2nd^2}$ theo @thm:hoeffding. Vậy $\theta_0$ là tách biệt. Mật độ Cauchy liên tục và dương. Theo @thm:brvm-bayes-estimators, trung vị hậu nghiệm có phân phối giới hạn chuẩn.

*Phần 3.* Hàm hợp lý là một bội của $e^{-n (\theta - \bar X)^2/2}$, và $\frac{\lvert \theta \rvert}{1 + \theta^2} \le 1$. Vậy tích phân của $\lvert \theta \rvert L_n$ theo tiên nghiệm là hữu hạn.
:::

::: solution exr:brvm-point
*Phần 1.* Hàm hợp lý chia cho giá trị của nó tại $0$ là $\exp(n \bar X \theta - \frac n2 \theta^2)$. Tích phân của thương này theo $N(0, 1)$ là
$$ \int \frac{1}{\sqrt{2\pi}} \, e^{n \bar X \theta - (n + 1) \theta^2/2} \, d\theta = \frac{1}{\sqrt{n + 1}} \exp \Big( \frac{n^2 \bar X^2}{2 (n + 1)} \Big) , $$
và $n^2 \bar X^2 = n Z^2$. Đây là $1/B_{01}$. Với các xác suất tiên nghiệm $\frac12$, xác suất hậu nghiệm của $M_0$ là $\frac{B_{01}}{1 + B_{01}}$. Với $Z = 1.96$, xác suất này là $0.367$ khi $n = 10$, $0.823$ khi $n = 1000$ và $0.993$ khi $n = 10^6$. Giá trị p lần nào cũng là $0.05$.

*Phần 2.* Bây giờ $Z \sim N(h, 1)$ với mỗi $n$. Vậy $Z^2$ bị chặn theo xác suất, và $B_{01} \ge \sqrt{1 + n} \, e^{-Z^2/2} \to \infty$ theo xác suất. Dưới $h = 5$, kiểm định bác bỏ khi $\lvert Z \rvert \ge 1.96$ có lực $0.999$ với mỗi $n$, nhưng hệ số Bayes sẽ ưu tiên $M_0$. Hệ số Bayes chỉ thấy các hiệu ứng mà $Z^2$ ít nhất vào khoảng $\ln n$.
:::

::: solution exr:brvm-price-one
Ở đây $\hat\ell_1 - \hat\ell_0 = \frac n2 \bar X^2$. Dưới $M_0$, biến $n \bar X^2$ có phân phối $\chi^2_1$ với mỗi $n$. Với $c_n = 1$, quy tắc chọn $M_1$ nếu $n \bar X^2 > 2$, và điều này có xác suất $2 \Phi(-\sqrt 2) = 0.1573$.

Tổng quát, quy tắc chọn $M_1$ nếu $n \bar X^2 > 2 c_n$. Dưới $M_0$, điều này có xác suất tiến tới $0$ khi và chỉ khi $c_n \to \infty$. Cho $\theta \ne 0$. Khi đó $\bar X^2 \to \theta^2$ theo xác suất. Nếu $\frac{c_n}{n} \to 0$ thì quy tắc chọn $M_1$ với xác suất tiến tới $1$. Giả sử $c_n \to \infty$, là điều mà $M_0$ đòi hỏi. Nếu $\frac{c_n}{n}$ không tiến tới $0$ thì nó lớn hơn một số $c > 0$ với vô hạn giá trị $n$. Với $0 < \theta^2 < 2c$ và các $n$ này, xác suất chọn $M_1$ tiến tới $0$. Vậy quy tắc tìm được mô hình đúng dưới mọi phân phối khi và chỉ khi $c_n \to \infty$ và $\frac{c_n}{n} \to 0$. Cái giá $c_n = \frac12 \ln n$ thỏa mãn cả hai điều kiện.
:::

::: solution exr:brvm-finite
Đặt $S_j = \sum_{i \le n} \ln \frac{p_{\theta_j}(X_i)}{p_{\theta_0}(X_i)}$ và $D_j = D(P_{\theta_0} \Vert P_{\theta_j})$. Khi đó $D_j > 0$ với $j \ge 1$, và
$$ \Pi_n \{ \theta_j \} = \frac{\pi_j e^{S_j}}{\pi_0 + \sum_{l=1}^m \pi_l e^{S_l}} . $$
Nếu $D_j$ hữu hạn thì $\frac1n S_j \to -D_j$ với xác suất $1$ (@prop:slaw-iid-truncation). Nếu $D_j = \infty$, ta lấy các biến $\max(Y_i, -K)$ thay cho $Y_i = \ln \frac{p_{\theta_j}}{p_{\theta_0}}(X_i)$. Kỳ vọng của chúng hữu hạn, vì $E e^{Y_i} \le 1$, và tiến tới $-\infty$ khi $K \to \infty$. Vậy $\frac1n S_j \to -\infty$ với xác suất $1$. Trong cả hai trường hợp, $S_j \to -\infty$ với $j \ge 1$, nên mẫu số tiến tới $\pi_0 > 0$. Do đó $\frac1n \ln \Pi_n \{ \theta_j \}$ có cùng giới hạn với $\frac1n S_j$. Giới hạn này là $-D_j$, kể cả khi $D_j = \infty$.
:::

::: solution exr:brvm-jeffreys
*Phần 1.* Ta có $\pi(\hat\theta_n)/\sqrt{\det I} = \frac1C \sqrt{\det I(\hat\theta_n)/\det I(\theta_0)}$, và số này tiến tới $\frac1C$. Vậy bằng chứng là
$$ \frac1C \Big( \frac{2\pi}{n} \Big)^{k/2} L_n(\hat\theta_n) \, (1 + o_P(1)) . $$
Thông tin đã biến mất. Hằng số trong bằng chứng là như nhau tại mỗi $\theta_0$.

*Phần 2.* Với một đồng xu, $C = \int_0^1 (\theta (1 - \theta))^{-1/2} \, d\theta = \pi$, ở đây là số pi. Lôgarit của thương giữa giá trị lớn nhất của hàm hợp lý và $2^{-100}$ là $36 \ln 0.72 + 64 \ln 1.28 = 3.9729$. Vậy $\ln B_{10}$ gần bằng $3.9729 + \frac12 \ln \frac{2\pi}{100} - \ln \pi = 1.4445$. Giá trị chính xác với tiên nghiệm $\operatorname{Beta}(\frac12, \frac12)$ là $1.4419$.

*Phần 3.* “Không”. Mật độ này liên tục và dương tại $\theta_0$, và phân phối giới hạn không phụ thuộc vào một tiên nghiệm như vậy. Theo một tham số khác $\eta = g(\theta)$ với $g' \ne 0$, tiên nghiệm Jeffreys lại là tiên nghiệm Jeffreys (@prop:conj-jeffreys-invariant).
:::

::: solution exr:brvm-start
*Phần 1.* Hàm hợp lý là một bội của $e^{n \theta}$ với $\theta < m_n$ và bằng $0$ với $\theta > m_n$. Ta có $P(m_n > \theta_0 + \varepsilon) = e^{-n \varepsilon}$, nên $m_n \to \theta_0$ với xác suất $1$. Cố định dữ liệu như vậy, và chọn $\varrho$ sao cho $\pi \le 2 \pi(\theta_0)$ trên hình cầu tâm $\theta_0$ bán kính $\varrho$. Với $t = n (m_n - \theta)$ và $n$ lớn, mật độ trên $0 < t < n \varrho$ tỉ lệ với
$$ w_n(t) = \frac{\pi(m_n - t/n)}{\pi(\theta_0)} \, e^{-t} \le 2 e^{-t} , $$
và $w_n(t) \to e^{-t}$. Theo định lý hội tụ trội và @eq:brvm-weights, phân phối của $t$, thu hẹp trên $t < n \varrho$, tiến tới phân phối mũ. Phần còn lại của tích phân, theo cùng đơn vị đó, không vượt quá $\frac{n}{\pi(\theta_0)} e^{-n \varrho} \to 0$. Như trong chứng minh của @prop:brvm-uniform, việc thu hẹp không làm thay đổi gì trong giới hạn.

*Phần 2.* Biến $n (m_n - \theta_0)$ có phân phối đúng bằng phân phối mũ với kỳ vọng $1$. Khoảng này chứa $\theta_0$ nếu biến đó không vượt quá $c$, với xác suất $1 - e^{-c}$. Vậy $c = \ln \frac1\alpha$. Theo phần 1, khối lượng hậu nghiệm cũng tiến tới $1 - \alpha$.

*Phần 3.* Bây giờ phân phối hậu nghiệm của $t$ đúng bằng phân phối mũ. Kỳ vọng hậu nghiệm là $m_n - \frac1n$ và trung vị là $m_n - \frac{\ln 2}{n}$. Với $Y = n (m_n - \theta_0)$, ước lượng $m_n - \frac cn$ có sai số bình phương trung bình $\frac{1}{n^2} E (Y - c)^2 = \frac{1 + (1 - c)^2}{n^2}$. Với $c = 0$, $1$ và $\ln 2$, sai số này gấp $2$, $1$ và $1.094$ lần $\frac{1}{n^2}$.
:::

::: solution exr:brvm-boundary
*Phần 1.* Ta lấy $\varrho$ nhỏ đến mức $\pi \le 2 \pi(0)$ trên $[0, \varrho]$. Cho $z = \sqrt n \, \bar X$ là một số cố định. Với $h = \sqrt n \, \theta$, hàm hợp lý chia cho giá trị của nó tại $0$ là $v(h) = e^{zh - h^2/2}$. Trên $0 \le h \le \varrho \sqrt n$, mật độ của $h$ tỉ lệ với $w_n(h) = \frac{\pi(h/\sqrt n)}{\pi(0)} v(h) \le 2 v(h)$, và $w_n \to v$ tại mỗi $h$. Vậy $\int \lvert w_n - v \rvert \, dh \to 0$, với $w_n = 0$ khi $h$ lớn hơn. Từ $\sqrt n \, \theta z \le z^2 + \frac14 n \theta^2$ suy ra phần còn lại không vượt quá
$$ \frac{\sqrt n}{\pi(0)} \int_{\{\theta > \varrho\}} e^{\sqrt n \theta z - n \theta^2/2} \, \pi(d\theta) \le \frac{\sqrt n}{\pi(0)} \, e^{z^2 - n \varrho^2/4} \to 0 . $$
Theo @eq:brvm-weights và @eq:brvm-condition, khoảng cách $F_n(z)$ tiến tới $0$ với mỗi $z$. Dưới $P_{\theta_0}$, biến $Z$ có phân phối $N(0, 1)$ với mỗi $n$. Vậy $P(F_n(Z) > \varepsilon) \to 0$ theo định lý hội tụ trội.

*Phần 2.* Tiên nghiệm không có khối lượng tại điểm $0$, nên phân phối hậu nghiệm cũng vậy. Phân vị $\beta$ với $\beta > 0$, ký hiệu là $q$, thỏa mãn $\Pi_n [0, q] \ge \beta > 0$. Vậy $q > 0$, và đầu mút dưới của khoảng là số dương.

*Phần 3.* Phân phối của $\sqrt n \, \theta$ đúng bằng $Q_Z$. Mật độ của nó giảm theo khoảng cách đến $Z$. Vậy theo đơn vị này, khoảng cần xét là $[Z - r, Z + r] \cap [0, \infty)$. Với $Z \le 0$, khoảng này bắt đầu tại $0$. Với $Z > 0$, nó chứa $0$ khi và chỉ khi $r \ge Z$, tức là khi khối lượng của $[0, 2Z]$ không vượt quá $1 - \alpha$. Khối lượng này là
$$ \frac{\Phi(Z) - \Phi(-Z)}{\Phi(Z)} = 2 - \frac{1}{\Phi(Z)} . $$
Vậy điều kiện là $\Phi(Z) \le \frac{1}{1 + \alpha}$, và nó cũng đúng với $Z \le 0$. Vì $\Phi(Z)$ có phân phối đều nên xác suất là $\frac{1}{1 + \alpha}$. Với $\alpha = 0.05$, xác suất này là $0.952$.
:::

::: solution exr:brvm-regression
Đặt $\hat\theta = \sum_i x_i Y_i / \sum_i x_i^2$. Hàm hợp lý là một bội của $\exp(-\frac12 \sum_i x_i^2 (\theta - \hat\theta)^2)$, nên phân phối hậu nghiệm là $N(\hat\theta, 1/\sum_i x_i^2)$. Thực ra
$$ \sqrt n \, (\hat\theta - \theta_0) = \frac{n^{-1/2} \sum_i x_i \sigma(x_i) e_i}{\frac1n \sum_i x_i^2} \Rightarrow N \Big( 0, \frac{S}{V^2} \Big) $$
với $V = E x^2 = 0.9 + 0.9 = 1.8$ và $S = E x^2 \sigma(x)^2 = 0.9 + 0.1 \cdot 9 \cdot 4 = 4.5$. Khoảng này là $\hat\theta \pm 1.96/\sqrt{\sum_i x_i^2}$, và $\frac1n \sum_i x_i^2 \to V$. Vậy giới hạn của xác suất phủ là
$$ 2 \Phi \Big( 1.96 \sqrt{V/S} \Big) - 1 = 2 \Phi(1.2396) - 1 = 0.785 . $$
Với lũy thừa $\eta$ của hàm hợp lý, phương sai hậu nghiệm là $1/(\eta \sum_i x_i^2)$, gần bằng $\frac{1}{n \eta V}$. Phương sai này phải bằng $\frac{S}{n V^2}$. Vậy $\eta = \frac VS = 0.4$.
:::

::: solution exr:brvm-sequence
Đặt $v_i = \frac{1}{n + i^{2a + 1}}$, $c_i = n v_i$ và $N = n^{1/(2a + 1)}$.

*Phần 1.* Các cặp $(\theta_i, X_i)$ độc lập. Theo @thm:conj-normal-normal, dưới phân phối hậu nghiệm, các $\theta_i$ độc lập với các phân phối $N(c_i X_i, v_i)$. Với $i \le N$, ta có $v_i \le \frac1n$, và với $i > N$, ta có $v_i \le i^{-2a - 1}$. Vậy
$$ \sum_i v_i \le \frac Nn + N^{-2a - 1} + \int_N^\infty x^{-2a - 1} \, dx \le \Big( 2 + \frac{1}{2a} \Big) \, n^{-2a/(2a + 1)} , $$
vì $\frac Nn = N^{-2a}$ và $N^{-2a - 1} \le N^{-2a}$. Dưới phân phối hậu nghiệm, $\sum_i (\theta_i - \hat\theta_i)^2$ có kỳ vọng $\sum_i v_i$. Theo bất đẳng thức Markov, nó lớn hơn $20 \sum_i v_i$ với xác suất nhiều nhất $0.05$. Do đó $r_n^2 \le 20 \sum_i v_i$.

*Phần 2.* Độ chệch của $\hat\theta_i$ là $-(1 - c_i) \theta_{0, i}$. Với $i \ge N$, ta có $1 - c_i \ge \frac12$. Vậy bình phương độ chệch ít nhất là
$$ \frac14 \sum_{i \ge N} i^{-2b - 1} \ge \frac14 \int_{N + 1}^\infty x^{-2b - 1} \, dx \ge \frac{(2N)^{-2b}}{8b} = c \, n^{-2b/(2a + 1)} . $$

*Phần 3.* Ta có $\hat\theta - \theta_0 = B + R$ với độ chệch $B$ và phần ngẫu nhiên $R_i = c_i n^{-1/2} e_i$. Vì $E R_i^2 = \frac{c_i^2}{n} \le v_i$, phần 1 cho ta $E \lvert R \rvert^2 \le C n^{-2a/(2a + 1)}$. Nếu hình cầu chứa giá trị đúng thì $\lvert B \rvert \le r_n + \lvert R \rvert$. Vì $b < a$, cả $r_n/\lvert B \rvert$ và $\lvert R \rvert/\lvert B \rvert$ đều tiến tới $0$ theo xác suất. Vậy xác suất của biến cố này tiến tới $0$.
:::

::: solution exr:brvm-rare
Với mỗi số đếm $j = 0, \ldots, 50$, ta tính khoảng tương ứng, rồi cộng các xác suất nhị thức của những $j$ mà khoảng đó chứa $\theta$.

| $\theta$ | $\operatorname{Beta}(1, 1)$ | $\operatorname{Beta}(\frac12, \frac12)$ | $\operatorname{Beta}(1, 19)$ | Bob |
| --- | --- | --- | --- | --- |
| $0.005$ | $0.974$ | $0.974$ | $0.974$ | $0.222$ |
| $0.01$ | $0.911$ | $0.986$ | $0.986$ | $0.395$ |
| $0.02$ | $0.922$ | $0.982$ | $0.982$ | $0.635$ |
| $0.03$ | $0.937$ | $0.983$ | $0.983$ | $0.781$ |
| $0.05$ | $0.962$ | $0.885$ | $0.988$ | $0.920$ |

Chỉ có $51$ khoảng. Nếu $\theta$ đi qua một đầu mút của một trong các khoảng đó thì xác suất của số đếm tương ứng lập tức được thêm vào tổng hoặc bị bớt khỏi tổng. Giữa hai điểm liên tiếp như vậy, xác suất phủ là một đa thức theo $\theta$.
:::

::: solution exr:brvm-lean
Ta chặn mỗi số hạng bằng $w_t \lvert \frac1W - \frac1V \rvert + \frac1V \lvert w_t - v_t \rvert$, như trong bài. Tổng của các phần thứ nhất là $\frac1V \lvert V - W \rvert$.

```lean
example {Θ : Type*} [Fintype Θ] (w v : Θ → ℝ) (hw : ∀ t, 0 ≤ w t)
    (hW : 0 < ∑ t, w t) (hV : 0 < ∑ t, v t) :
    (∑ t, |w t / (∑ s, w s) - v t / (∑ s, v s)|) / 2 ≤
      (∑ t, |w t - v t|) / ∑ s, v s := by
  set W := ∑ s, w s with hWdef
  set V := ∑ s, v s with hVdef
  -- one point: the bound by two parts
  have h1 : ∀ t, |w t / W - v t / V| ≤ w t * |1 / W - 1 / V| + |w t - v t| / V := by
    intro t
    have e : w t / W - v t / V = w t * (1 / W - 1 / V) + (w t - v t) / V := by ring
    rw [e]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_of_nonneg (hw t), abs_div, abs_of_pos hV]
  -- the first part has the sum |V - W| / V
  have h2 : W * |1 / W - 1 / V| = |V - W| / V := by
    have e : 1 / W - 1 / V = (V - W) / (W * V) := by field_simp
    rw [e, abs_div, abs_of_pos (mul_pos hW hV)]
    field_simp
  have h3 : |V - W| ≤ ∑ t, |w t - v t| := by
    rw [abs_sub_comm, hWdef, hVdef, ← Finset.sum_sub_distrib]
    exact Finset.abs_sum_le_sum_abs _ _
  have h4 : ∑ t, |w t / W - v t / V| ≤ |V - W| / V + (∑ t, |w t - v t|) / V := by
    refine (Finset.sum_le_sum fun t _ => h1 t).trans (le_of_eq ?_)
    rw [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_div, ← hWdef, h2]
  have h5 : |V - W| / V ≤ (∑ t, |w t - v t|) / V :=
    div_le_div_of_nonneg_right h3 hV.le
  linarith
```
:::
