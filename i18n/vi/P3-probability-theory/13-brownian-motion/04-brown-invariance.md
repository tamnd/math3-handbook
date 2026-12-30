---
title: Co giãn và các đối xứng khác
source: content/P3-probability-theory/13-brownian-motion/04-brown-invariance.md
source_hash: "97a86cec"
translator: agent
reviewed_by: ""
---

Cắt một quỹ đạo Brown theo cửa sổ $[0, \frac1{16}]$, kéo giãn thời gian theo thừa số $16$ và không gian theo thừa số $\sqrt{16} = 4$. @fig:brown-scaling làm việc này từ hạt giống numpy $4$. Mảnh được kéo giãn trông giống một quỹ đạo Brown mới trên $[0, 1]$: không có đặc điểm nào cho biết ô nào là phần phóng to.

::: figure fig:brown-scaling {fig=p3-brown-scaling width=1.0 panels=2}
Phép co giãn Brown, từ hạt giống numpy $4$. (a) Một quỹ đạo $B$ trên $[0, 1]$ từ cách dựng của Lévy ở mức $16$, vẽ với bước lưới $2^{-10}$, với cửa sổ $[0, \frac1{16}]$ được tô bóng. (b) Bản sao co giãn lại $4 B_{t/16}$ trên $[0, 1]$. Cả hai quỹ đạo được vẽ đều có tổng bình phương các số gia sai khác không quá $0.15$ so với $1$, như @sec:brown-paths dự đoán cho mọi quỹ đạo Brown trên $[0, 1]$.
:::

Công cụ đầu tiên là một luật số lớn cho $B_t$, cùng một cận cho cực đại của quỹ đạo mà ta sẽ dùng lại về sau.

::: proposition prop:brown-lln (Luật số lớn)
Cho $B$ là một chuyển động Brown. Khi đó với mỗi $T > 0$,
$$ \mathbb{E}\Big[\sup_{s \le T} B_s^2\Big] \le 4T , $$ {#eq:brown-doob}
và $B_t / t \to 0$ hầu chắc chắn khi $t \to \infty$.
:::

::: proof
Cố định $j$. Các giá trị $B(kT 2^{-j})$, $k = 0, \ldots, 2^j$, tạo thành một martingale, vì các số gia của chúng độc lập và có trung bình $0$. Bất đẳng thức $L^2$ của Doob (@thm:mart-doob-lp với $p = 2$) cho $\mathbb{E}\big[\max_k B(kT 2^{-j})^2\big] \le 4 \, \mathbb{E}[B_T^2] = 4T$. Khi $j$ tăng, cực đại tăng, và do tính liên tục của các quỹ đạo, giới hạn của nó là $\sup_{s \le T} B_s^2$. Định lý hội tụ đơn điệu (N6, @thm:mct-monotone) cho @eq:brown-doob.

Các số gia $B_n - B_{n-1}$ là các biến $N(0, 1)$ độc lập, nên $B_n / n \to 0$ hầu chắc chắn theo luật mạnh (@thm:slaw-kolmogorov). Đặt $R_n = \sup_{0 \le s \le 1} \lvert B_{n+s} - B_n \rvert$. Quá trình $(B_{n+s} - B_n)_{s \ge 0}$ có các số gia độc lập với các phân phối $N(0, \cdot)$, nên nó là một chuyển động Brown theo @prop:brown-increments. Theo @eq:brown-doob, $\mathbb{E} R_n^2 \le 4$. Với $\varepsilon > 0$, bất đẳng thức Chebyshev cho $\mathbb{P}(R_n > \varepsilon n) \le 4 / (\varepsilon^2 n^2)$, và các số này có tổng hữu hạn. Theo Borel và Cantelli, $R_n / n \to 0$ hầu chắc chắn. Với $n \le t < n + 1$,
$$ \Big\lvert \frac{B_t}{t} \Big\rvert \le \frac{\lvert B_n \rvert + R_n}{n} \to 0 . $$
:::

::: lean prop:brown-lln
:::

## Định lý bất biến

::: theorem thm:brown-invariance (Tính bất biến của chuyển động Brown)
Cho $B$ là một chuyển động Brown. Khi đó mỗi quá trình sau đây là một chuyển động Brown.

1. Tính đối xứng: $(-B_t)_{t \ge 0}$.
2. Co giãn: $(c^{-1/2} B_{ct})_{t \ge 0}$ với mỗi $c > 0$.
3. Phép dịch: $(B_{s+t} - B_s)_{t \ge 0}$ với mỗi $s \ge 0$. Nó độc lập với $\mathcal{F}_s = \sigma(B_u : u \le s)$.
4. Phép nghịch đảo thời gian: $X_0 = 0$ và $X_t = t B_{1/t}$ với $t > 0$.
:::

::: proof
Trong mỗi trường hợp, họ mới là một ảnh tuyến tính của $B$ tại hữu hạn thời điểm, nên nó là một quá trình Gauss có trung bình $0$. Ta kiểm tra các hiệp phương sai và các quỹ đạo.

1. Hiệp phương sai không đổi, và các quỹ đạo liên tục.
2. $c^{-1} \min(cs, ct) = \min(s, t)$, và các quỹ đạo liên tục.
3. $\min(s + t, s + u) - s - s + s = \min(t, u)$, và các quỹ đạo liên tục. Với $u \le s$ và $t \ge 0$, $\operatorname{Cov}(B_u, B_{s+t} - B_s) = u - u = 0$. Vậy với $u_1, \ldots, u_m \le s$ và $t_1, \ldots, t_l$, các vectơ $(B_{u_i})$ và $(B_{s + t_j} - B_s)$ độc lập theo @prop:lind-uncorrelated-independent. Các biến cố của những họ hữu hạn như vậy tạo thành các π-hệ sinh ra $\mathcal{F}_s$ và σ-đại số của quá trình đã dịch. @thm:indep-pi-system cho tính độc lập.
4. Với $s, t > 0$, $st \min(1/s, 1/t) = st / \max(s, t) = \min(s, t)$. Quỹ đạo liên tục với $t > 0$. Tại $0$, đặt $u = 1/t$: khi đó $X_t = B_u / u \to 0$ khi $t \to 0$, hầu chắc chắn, theo @prop:brown-lln.
:::

::: lean thm:brown-invariance
:::

Phần 2 là **phép co giãn Brown**, sự kiện đứng sau @fig:brown-scaling. Nó biến các câu hỏi về thời gian dài thành các câu hỏi trên $[0, 1]$. Chẳng hạn, đặt $M_t = \max_{s \le t} B_s$. Khi đó $M_t = \sqrt{t} \max_{s \le 1} t^{-1/2} B_{ts}$, và cực đại cuối cùng là cực đại của một chuyển động Brown trên $[0, 1]$. Vậy
$$ \mathbb{P}(M_t \ge a) = \mathbb{P}\big(M_1 \ge a / \sqrt{t}\big) . $$ {#eq:brown-max-scaling}
Cũng như vậy, thời điểm $\tau_a = \inf\{t : B_t = a\}$ của lần đầu tiên đến $a > 0$ có phân phối của $a^2 \tau_1$. Một mức xa gấp đôi cần thời gian lâu gấp bốn lần.

Phần 3 nói rằng quỹ đạo bắt đầu lại từ đầu tại mỗi thời điểm cố định $s$. Đây là tính Markov yếu, và Mathlib có nó dưới dạng `IsPreBrownianReal.indepFun_shift`. Tính Markov mạnh, tại các thời điểm dừng, cần nhiều công sức hơn và thuộc về P4.

Phép nghịch đảo thời gian chuyển dáng điệu của $B$ gần $t = 0$ thành dáng điệu của nó gần $t = \infty$, và ngược lại. Khi đó các câu hỏi về thời gian nhỏ có câu trả lời 0-1.

::: proposition prop:brown-blumenthal (Luật 0-1 Blumenthal)
Đặt $\mathcal{F}_{0+} = \bigcap_{t > 0} \sigma(B_s : s \le t)$. Mỗi biến cố trong $\mathcal{F}_{0+}$ có xác suất $0$ hoặc $1$.
:::

::: lean prop:brown-blumenthal
:::

Ta không chứng minh điều này ở đây. Chứng minh dùng tính Markov tại thời điểm $0+$ và nằm trong P4 [@morters2010, Theorem 2.7]. Hãy so sánh nó với luật 0-1 Kolmogorov (@thm:indep-kolmogorov-01), luật nói về các biến độc lập.

Đây là một ứng dụng. Đặt $\tau = \inf\{t > 0 : B_t > 0\}$. Với mỗi $t > 0$, $\mathbb{P}(\tau \le t) \ge \mathbb{P}(B_t > 0) = \frac12$. Vậy $\mathbb{P}(\tau = 0) = \lim_n \mathbb{P}(\tau \le 1/n) \ge \frac12$. Biến cố $\{\tau = 0\}$ nằm trong $\mathcal{F}_{0+}$, nên xác suất của nó là $1$. Do tính đối xứng, quỹ đạo cũng âm tại những thời điểm gần $0$ tùy ý. Giữa một giá trị dương và một giá trị âm, quỹ đạo có một không điểm, nên hầu chắc chắn $B$ có vô hạn không điểm trong mỗi khoảng $(0, \varepsilon)$.

::: check chk:brown-invariance
1. Tìm phân phối của $2 B_{t/4}$, và phân phối của $B_{9} - B_{5}$.
2. Dùng @eq:brown-max-scaling để so sánh $\mathbb{P}(M_4 \ge 2)$ với $\mathbb{P}(M_1 \ge 1)$.
3. $(B_{2t} - B_t)_{t \ge 0}$ có phải là một chuyển động Brown không? Tìm $\operatorname{Var}(B_{2t} - B_t)$ và hiệp phương sai của nó tại $s$ và $t$.
:::
