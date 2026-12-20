---
title: Lời giải
source: content/P3-probability-theory/11-martingale-convergence/solutions.md
source_hash: "3e450227"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mconv-polya
1. Bi đỏ có xác suất $\frac23$, rồi bi xanh có xác suất $\frac14$ từ $(3, 1)$, rồi bi đỏ có xác suất $\frac35$ từ $(3, 2)$, nên dãy có xác suất $\frac23 \cdot \frac14 \cdot \frac35 = \frac{1}{10}$. Công thức cho một dãy với $r = 2$, $b = 1$, $n = 3$ và $k = 2$ cho $B(4, 2) / B(2, 1) = \frac{1}{20} / \frac12 = \frac{1}{10}$. Ba thứ tự cộng lại cho $\mathbb{P}(R_3 = 4) = \frac{3}{10}$, như trong @eq:mconv-beta-binomial.
2. $M_2 = \frac12$ nghĩa là có một lần rút ra bi đỏ trong hai lần rút, nên $\mathbb{P}(R_2 = 2) = \frac13$.
3. Mỗi lần rút làm thay đổi bình. Với $r = b = 1$, lần rút thứ hai ra bi đỏ với xác suất $\frac23$ khi lần rút đầu ra bi đỏ, nhưng với xác suất $\frac12$ nếu tính chung.
:::

::: answer chk:mconv-upcrossings
1. Quỹ đạo tăng từ $0$ lên $2$, giảm xuống $-1$, tăng lên $1$, giảm xuống $0$ và tăng lên $3$. Đó là $3$ lần vượt lên.
2. Ở đây $b - a = 1$ và $(X_n + \frac12)^+ \le \frac32$, nên $\mathbb{E}\big[U_n[-\frac12, \frac12]\big] \le \frac32$ với mỗi $n$.
3. Trong giao dịch đang mở cuối cùng, $X$ có thể giảm xuống rất xa dưới $a$, và khoản lỗ này không bị chặn. Với $Y$, giao dịch đang mở đã có lợi nhuận $Y_n \ge 0$, nên cận vẫn đúng mà không cần số hạng lỗ.
:::

::: answer chk:mconv-doob
1. Không. $\mathbb{E}\lvert S_n \rvert$ tăng như $\sqrt{2n / \pi}$, nên nó không bị chặn. Bước ngẫu nhiên không hội tụ, vì mỗi bước làm nó thay đổi $1$.
2. $(X_n)$ là một martingale không âm (@prop:mart-examples), nên nó hội tụ hầu chắc chắn theo @prop:mconv-supermartingale. Vì $\log x \le x - 1$, với dấu bằng chỉ tại $x = 1$, và $\xi_1$ không phải hằng số, ta có $\mathbb{E}[\log \xi_1] < \mathbb{E}[\xi_1] - 1 = 0$, trong đó giá trị $-\infty$ được cho phép. Đặt $Y_k = \max(\log \xi_k, -K)$. Các $Y_1$ giảm tới $\log \xi_1$ khi $K$ tăng và không vượt quá $\xi_1 - 1$, nên theo hội tụ đơn điệu, $\mathbb{E}[Y_1] < 0$ với $K$ đủ lớn. Luật mạnh cho $\frac1n \sum_{k \le n} Y_k \to \mathbb{E}[Y_1]$, và $\log X_n \le \sum_{k \le n} Y_k$. Vậy $\log X_n \to -\infty$ và $X_n \to 0$.
3. Bước ngẫu nhiên chạm $1$ hầu chắc chắn, nên $X_\infty = 1$ và $\mathbb{E}[X_\infty] = 1 \ne 0$. Sự hội tụ không xảy ra trong $L^1$. Số ít các bước ngẫu nhiên chưa dừng nằm rất xa dưới $0$, và chúng giữ kỳ vọng ở mức $0$.
:::

::: answer chk:mconv-ui
1. $X_n = 2^n$ với xác suất $2^{-n}$ và $X_n = 0$ trong trường hợp còn lại. Vậy $X_n \to 0$ hầu chắc chắn, trong khi $\mathbb{E}[X_n] = 1$. Sự hội tụ không xảy ra trong $L^1$, nên theo @thm:mconv-ui martingale này không khả tích đều và không đóng.
2. Nếu $\lvert X_n \rvert \le c$, thì $\mathbb{E}[\lvert X_n \rvert ; \lvert X_n \rvert > K] = 0$ với $K \ge c$. Vậy martingale khả tích đều, và nó hội tụ trong $L^1$ theo @thm:mconv-ui.
3. Không mệnh đề nào đúng. $X_n \to 1$ hầu chắc chắn, nhưng $\mathbb{E}[X_n] = 0$, nên mệnh đề 2 sai. Khi đó mệnh đề 1 và 3 cũng sai, vì ba mệnh đề tương đương.
:::

::: answer chk:mconv-levy-upward
1. $\mathcal{D}_1$ có các nguyên tử $[0, \frac12)$ và $[\frac12, 1)$. Trên nguyên tử thứ nhất, $\mathbb{E}[U^2 \mid \mathcal{D}_1] = 2 \int_0^{1/2} u^2 \, du = \frac{1}{12}$. Trên nguyên tử thứ hai, nó bằng $2 \int_{1/2}^1 u^2 \, du = \frac{7}{12} = 0.583333$, giá trị tại $U = 0.7$.
2. Khi đó $\mathcal{F}_\infty = \mathcal{F}_0$, và định lý nói rằng dãy hằng $\mathbb{E}[X \mid \mathcal{F}_0]$ hội tụ về chính nó. Nó không nói điều gì mới.
3. Với các $f$ là hằng trên mỗi khoảng nhị phân độ dài $2^{-N}$, sai khác một tập có độ đo không. Đó là các $f$ đo được đối với $\mathcal{D}_N$.
:::

::: answer chk:mconv-zero-one
1. Sau một lần rút ra bi xanh, bình chứa $1$ bi đỏ và $2$ bi xanh, nên $M_\infty$ có mật độ $\beta_{1,2}(\theta) = 2(1 - \theta)$. Khi đó $\mathbb{P}(A \mid \mathcal{F}_1) = \int_{1/2}^1 2(1 - \theta) \, d\theta = \frac14$.
2. Không. $A$ là một biến cố đuôi, nên nó độc lập với $\mathcal{F}_n = \sigma(X_1, \ldots, X_n)$. Khi đó $\mathbb{P}(A \mid \mathcal{F}_n) = \mathbb{P}(A)$, bằng $0$ hoặc $1$.
3. Ở đây $\mathcal{F}_\infty = \sigma(X_1)$ và $\mathbb{P}(A \mid \mathcal{F}_n) = \mathbb{P}(A \mid X_1)$ với mỗi $n$. Đại lượng này bằng $1_A$ khi và chỉ khi $A$ trùng hầu chắc chắn với một biến cố của $\sigma(X_1)$: $\emptyset$, $\Omega$, $\{X_1 = 1\}$ hoặc $\{X_1 = 0\}$.
:::

::: answer chk:mconv-backward
1. Các kết cục có $S_3 = 1$ là $100$, $010$ và $001$, mỗi kết quả có xác suất $\frac18$. $X_1 = 1$ ở một trong số đó, nên $\mathbb{E}[X_1 \mid S_3 = 1] = \frac13$.
2. Một martingale ngược là $X_n = \mathbb{E}[X_0 \mid \mathcal{G}_n]$, đóng bởi số hạng đầu tiên của nó, nên @prop:mconv-cexp-ui áp dụng được. Một martingale xuôi không nhất thiết có một biến đóng nó, như bước ngẫu nhiên dừng tại $1$ cho thấy.
3. Ở khẳng định rằng $(X_k, S_n)$ và $(X_1, S_n)$ có cùng phân phối. Việc đổi chỗ $X_1$ và $X_k$ không làm thay đổi phân phối của dãy khi các $X_k$ độc lập và có cùng một phân phối.
:::

::: answer chk:mconv-likelihood
1. $g_k(1) = 1 + 2\varepsilon_k$ và $g_k(0) = 1 - 2\varepsilon_k$, nên $\rho_k = \frac12 \sqrt{1 + 2\varepsilon_k} + \frac12 \sqrt{1 - 2\varepsilon_k} = 1 - \frac12 \varepsilon_k^2 + O(\varepsilon_k^4)$. Vậy $\prod_k \rho_k > 0$ khi và chỉ khi $\sum_k \varepsilon_k^2 < \infty$.
2. Mỗi $g_k = 1$, nên $L_n = 1$ và $L_\infty = 1$.
3. $M_n \to 0$ hầu chắc chắn nhưng không trong $L^1$, nên $(M_n)$ không khả tích đều. Kỳ vọng của nó nằm trên các quỹ đạo hiếm mà ở đó $M_n$ lớn. Bổ đề Fatou chỉ cho $\mathbb{E}[M_\infty] \le 1$.
:::

## Bài tập

::: solution exr:mconv-urn-one-two
1. Theo @prop:mconv-polya, $M_\infty$ có mật độ $\beta_{1,2}(\theta) = 2(1 - \theta)$, nên $\mathbb{E}[M_\infty] = \int_0^1 2\theta(1 - \theta) \, d\theta = \frac13$.
2. $\int_{1/2}^1 2(1 - \theta) \, d\theta = \frac14$.
3. Tính trực tiếp, $\frac13 \cdot \frac24 = \frac16$. Theo @eq:mconv-mixture, xác suất bằng $\int_0^1 \theta^2 \cdot 2(1 - \theta) \, d\theta = 2\big(\frac13 - \frac14\big) = \frac16$.
:::

::: solution exr:mconv-upcrossing-list
Đánh số các số hạng từ $0$. Với $[0, 2]$ các lần vượt lên là các cặp thời điểm $(1, 2)$, $(3, 4)$ và $(5, 7)$, nên có $3$ lần. Với $[-1, 3]$ chúng là $(1, 2)$ và $(5, 7)$, nên có $2$ lần.
:::

::: solution exr:mconv-bounded
1. Họ này bị trội bởi hằng số $K$, nên nó khả tích đều (@prop:pexp-bounded-lp-ui). @thm:mconv-ui cho cả hai khẳng định.
2. Theo @thm:mconv-doob, $X_n$ hội tụ hầu chắc chắn tới một giới hạn hữu hạn. Một dãy số nguyên hội tụ thì là hằng kể từ một chỉ số nào đó.
:::

::: solution exr:mconv-urn-hit
1. $(M_n)$ bị chặn, nên nó khả tích đều, và phần 2 của @prop:mconv-ui-stopping cho $\mathbb{E}[M_\tau] = \mathbb{E}[M_\infty] = \mathbb{E}[M_0] = \frac12$. Trên $\{\tau < \infty\}$, $M_\tau \ge \frac34$, và trên $\{\tau = \infty\}$, $M_\tau = M_\infty \ge 0$. Vậy $\frac12 \ge \frac34 \, \mathbb{P}(\tau < \infty)$.
2. Trên $\{M_\infty > \frac34\}$, $M_n > \frac34$ với mọi $n$ đủ lớn, nên $\tau < \infty$. Vì $M_\infty$ có phân phối đều, $\mathbb{P}(\tau < \infty) \ge \mathbb{P}(M_\infty > \frac34) = \frac14$.
:::

::: solution exr:mconv-branching-l2
1. Khi biết $\mathcal{F}_n$, $Z_{n+1}$ là tổng của $Z_n$ số con độc lập, nên $\mathbb{E}[Z_{n+1}^2 \mid \mathcal{F}_n] = \sigma^2 Z_n + m^2 Z_n^2$. Chia cho $m^{2n+2}$.
2. Lấy kỳ vọng: $\mathbb{E}[W_{n+1}^2] = \mathbb{E}[W_n^2] + \sigma^2 m^n / m^{2n+2} = \mathbb{E}[W_n^2] + \sigma^2 m^{-n-2}$. Với $W_0 = 1$ và $\mathbb{E}[W_n] = 1$,
$$ \operatorname{Var}(W_n) = \sum_{k=0}^{n-1} \sigma^2 m^{-k-2} = \frac{\sigma^2 (1 - m^{-n})}{m (m - 1)} . $$
3. Vậy $\mathbb{E}[W_n^2] \le 1 + \sigma^2 / (m(m - 1))$, và @prop:mconv-lp cho $W_n \to W$ trong $L^2$, nên cũng trong $L^1$. Khi đó $\mathbb{E}[W] = \lim_n \mathbb{E}[W_n] = 1$, và $W \ge 0$, nên $\mathbb{P}(W > 0) > 0$.
4. Ở đây $m = \frac54$ và $\sigma^2 = \frac94 - \frac{25}{16} = \frac{11}{16}$, nên $\operatorname{Var}(W) = \frac{11}{16} \big/ \frac{5}{16} = \frac{11}{5}$. Khi đó $\operatorname{Var}(W_{30}) = \frac{11}{5}(1 - 0.8^{30}) = 2.1973$, so với $2.2266$ trong lần chạy.
:::

::: solution exr:mconv-double-or-nothing
1. $M_n = 0$ ngay khi có một $\xi_k = 0$, và $\mathbb{P}(\xi_1, \ldots, \xi_n \ne 0) = 2^{-n} \to 0$. Vậy $M_n \to 0$ hầu chắc chắn trong khi $\mathbb{E}[M_n] = 1$. Không có hội tụ trong $L^1$, nên theo @thm:mconv-ui họ này không khả tích đều.
2. $\rho_k = \frac12 \sqrt{2} = 0.7071$, nên $\prod_k \rho_k = 0$, và phần 2 của @thm:mconv-kakutani cho $M_\infty = 0$, như trong phần 1.
3. Nếu nó khả tích đều, @thm:mconv-ui sẽ cho $M_n \to M_\infty$ trong $L^1$, và $\mathbb{E}[M_\infty] = \mathbb{E}[M_0] = 1$.
:::

::: solution exr:mconv-dyadic-square
1. Với $h = 2^{-n}$, trung bình là $\frac1h \int_{jh}^{(j+1)h} u^2 \, du = \frac{h^2}{3} \big(3j^2 + 3j + 1\big)$.
2. Cả $U^2$ và trung bình đều nằm trong $[(jh)^2, ((j+1)h)^2]$, một khoảng có độ dài $(2j + 1) h^2 \le 2h$, vì $(j + 1) h \le 1$. Với $U = 0.7$ và $n = 8$, $j = 179$, trung bình là $96\,661 / 196\,608 = 0.491643$, và sai số $0.001643$ nhỏ hơn $2^{-7} = 0.0078$.
:::

::: solution exr:mconv-l2-cauchy
1. Với $m < n$, tính trực giao của các số gia cho $\mathbb{E}[(X_n - X_m)^2] = \sum_{k=m+1}^n \mathbb{E}[D_k^2]$. Theo @eq:mconv-orthogonal chuỗi $\sum_k \mathbb{E}[D_k^2]$ hội tụ, nên các phần đuôi của nó dần tới $0$.
2. $X_n = \sum_{k \le n} \varepsilon_k / k$ là một martingale với $\mathbb{E}[X_n^2] = \sum_{k \le n} k^{-2} \le \frac{\pi^2}{6}$. Theo @prop:mconv-lp nó hội tụ hầu chắc chắn và trong $L^2$. Tổng có kỳ vọng $0$ và phương sai $\frac{\pi^2}{6}$.
:::

::: solution exr:mconv-polya-general
Gọi $R_n$ và $T_n = r + b + nc$ là số bi đỏ và tổng số bi, và $M_n = R_n / T_n$. Khi đó
$$ \mathbb{E}[R_{n+1} \mid \mathcal{F}_n] = R_n + c M_n = R_n \frac{T_n + c}{T_n} , $$
nên $(M_n)$ là một martingale bị chặn, và nó hội tụ hầu chắc chắn. Một dãy $n$ lần rút với $k$ lần ra bi đỏ có xác suất
$$ \frac{\prod_{i<k} (r + ic) \, \prod_{i<n-k} (b + ic)}{\prod_{i<n} (r + b + ic)} = \frac{B(r/c + k, \, b/c + n - k)}{B(r/c, \, b/c)} , $$
sau khi chia mỗi thừa số cho $c$. Đây là công thức của @sec:mconv-polya với $r/c$ và $b/c$ thay cho $r$ và $b$, và chứng minh của @prop:mconv-polya vẫn đúng với các tham số thực. Vậy giới hạn có mật độ beta $\beta_{r/c, \, b/c}$.
:::

::: solution exr:mconv-levy-borel-cantelli
1. $M_n$ khả tích, và $\mathbb{E}[1_{A_{n+1}} - p_{n+1} \mid \mathcal{F}_n] = 0$ theo định nghĩa của $p_{n+1}$.
2. Mỗi $p_k$ là $\mathcal{F}_{k-1}$-đo được, nên $\{\tau = n\}$ được xác định bởi $p_1, \ldots, p_{n+1}$, các biến này đều $\mathcal{F}_n$-đo được. Cho tới thời điểm $\tau \wedge n$, tổng các $p_k$ không vượt quá $K$, nên $M_{\tau \wedge n} \ge -\sum_{k \le \tau \wedge n} p_k \ge -K$.
3. Martingale dừng $-M_{\tau \wedge n}$ có $(-M_{\tau \wedge n})^+ \le K$, nên nó hội tụ hầu chắc chắn theo @thm:mconv-doob. Trên $\{\sum_n p_n \le K\}$, $\tau = \infty$, nên $M_n$ hội tụ, và $\sum_{k \le n} 1_{A_k} = M_n + \sum_{k \le n} p_k$ vẫn bị chặn. Lấy hợp theo $K = 1, 2, \ldots$.
:::

::: solution exr:mconv-tail-zero-one
1. Quỹ đạo $1, -1, 1, -1, \ldots$ có $S_n = 0$ với mỗi $n$ chẵn. Đổi bước đầu tiên của nó thành $-1$. Khi đó mỗi $S_n$ giảm đi $2$, nên $S_n \in \{-1, -2\}$ với $n \ge 1$ và quỹ đạo mới không thuộc $A$. Hai quỹ đạo trùng nhau từ bước thứ hai trở đi, nên $A \notin \sigma(X_2, X_3, \ldots)$.
2. Một hoán vị của $X_1, \ldots, X_n$ không làm thay đổi $S_m$ với $m \ge n$, nên nó không làm thay đổi $A$. @thm:indep-hewitt-savage áp dụng được.
3. Cố định $k \ge 1$ và đặt $\tau_k = \min\{n : S_n = k\}$. Bước ngẫu nhiên bị dừng $S_{\tau_k \wedge n}$ là một martingale (@prop:mart-stopped) với các giá trị không vượt quá $k$, nên nó hội tụ hầu chắc chắn theo @thm:mconv-doob. Các bước của nó là $\pm 1$ trước $\tau_k$, nên $\tau_k < \infty$. Theo tính đối xứng, bước ngẫu nhiên cũng chạm $-k$. Vậy $\limsup_n S_n = \infty$ và $\liminf_n S_n = -\infty$ hầu chắc chắn. Giữa một giá trị dương và một giá trị âm đến sau, một bước ngẫu nhiên với các bước $\pm 1$ phải đi qua $0$. Vậy $\mathbb{P}(A) = 1$.
:::

::: solution exr:mconv-doob1953
1. Doob đòi hỏi $\sup_n \mathbb{E}\lvert x_n \rvert < \infty$, đó là điều kiện của @thm:mconv-doob.
2. Khi $n \to -\infty$, ông chứng minh sự hội tụ mà không cần điều kiện nào, vì giá trị tại chỉ số trên cùng đóng martingale. Với một martingale, sự hội tụ cũng xảy ra trong $L^1$. Đây là @thm:mconv-backward.
3. Với một $x$ khả tích và một họ đơn điệu các σ-đại số, ông tìm giới hạn của $\mathbb{E}[x \mid \mathcal{F}_n]$: nó là $\mathbb{E}[x \mid \mathcal{F}_\infty]$ với một họ tăng, và là kỳ vọng có điều kiện theo giao của họ với một họ giảm. Đó là @thm:mconv-levy-upward và @thm:mconv-backward.
:::

::: solution exr:mconv-kakutani1948
1. $\int (\sqrt{g} - 1)^2 \, d\mu = \int g \, d\mu - 2 \int \sqrt{g} \, d\mu + 1 = 2 - 2\rho$.
2. Dùng $1 - x \le -\log x$ với $x \in (0, 1]$, và $-\log x \le 2(1 - x)$ với $x \in [\frac12, 1]$. Nếu $\prod_k \rho_k > 0$, thì $\sum_k (1 - \rho_k) \le -\sum_k \log \rho_k < \infty$. Nếu $\sum_k (1 - \rho_k) < \infty$, thì $\rho_k \ge \frac12$ với mọi $k$ đủ lớn, và cận thứ hai cho $-\sum_k \log \rho_k < \infty$.
3. Kakutani chứng minh rằng, với các thừa số tương đương, các độ đo tích vô hạn là tương đương khi $\prod_k \rho(\mu_k, \nu_k) > 0$ và trực giao khi tích này bằng $0$. Đây là @prop:mconv-kakutani-measures. Ông làm việc trực tiếp với các tích phân $\rho$, không dùng martingale.
:::

::: solution exr:mconv-ks-compute
1. Các hạt giống $1$ tới $5$ cho $0.00597$, $0.00292$, $0.00258$, $0.00333$ và $0.00210$. Các giá trị này có cỡ $1/\sqrt{10^5} = 0.0032$ của sai số lấy mẫu. Bản thân phân phối của $M_{1000}$ cách phân phối đều một khoảng $1/1002$.
2. Với hạt giống $3$, khoảng cách tới $\beta_{1,2}$ là $0.00261$ và khoảng cách tới phân phối đều là $0.25074$. Giá trị chính xác là $\max_\theta \big((2\theta - \theta^2) - \theta\big) = \max_\theta \theta(1 - \theta) = \frac14$.
3. $M_{10}$ nhận các giá trị $(k + 1)/12$ với $k = 0, \ldots, 10$, mỗi giá trị với xác suất $\frac{1}{11}$ (@exr:mart-polya). Khoảng cách của nó tới phân phối đều là $\frac{1}{12}$, đạt tại các đầu mút, và cả năm hạt giống đều cho $0.08333$. Tổng quát, khoảng cách là $1/(n + 2)$.
:::

::: solution exr:mconv-lean-convergence
Chặn supremum của các chuẩn bởi $R$, một số hữu hạn, và áp dụng định lý của Mathlib cho martingale dưới $X$.

```lean
open MeasureTheory Filter Topology
open scoped ENNReal NNReal

example {Ω : Type*} [mΩ : MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    {𝒢 : Filtration ℕ mΩ} {X : ℕ → Ω → ℝ} (hX : Martingale X 𝒢 μ) (R : ℝ≥0)
    (hbdd : ∀ n, eLpNorm (X n) 1 μ ≤ R) :
    ∀ᵐ ω ∂μ, ∃ c, Tendsto (fun n => X n ω) atTop (𝓝 c) := by
  have h : ⨆ n, eLpNorm (X n) 1 μ < ∞ := lt_of_le_of_lt (iSup_le hbdd) ENNReal.coe_lt_top
  filter_upwards [hX.submartingale.ae_tendsto_limitProcess h] with ω hω
  exact ⟨_, hω⟩
```
:::
