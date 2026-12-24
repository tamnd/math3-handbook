---
title: "Lời giải"
source: content/P2-statistics/07-bayesian-inference/solutions.md
source_hash: "76562459"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:conj-posterior
1. Nó không chứa $p$, nên nó bị giản ước giữa tử số và $m(x)$.
2. $\frac{0.01 \cdot 0.9}{0.01 \cdot 0.9 + 0.99 \cdot 0.05} = \frac{0.009}{0.0585} = 0.154$.
:::

::: answer chk:conj-beta-binomial
1. $\operatorname{Beta}(11, 5)$, với kỳ vọng $\frac{11}{16} = 0.6875$ và $w_{10} = \frac{10}{20} = 0.5$.
2. Hàm hợp lý $p^k(1-p)^{n-k}$ chỉ phụ thuộc vào các số đếm.
:::

::: answer chk:conj-families
1. $\operatorname{Gamma}(3 + 15, 1 + 5) = \operatorname{Gamma}(18, 6)$, với kỳ vọng 3 cuộc gọi mỗi giờ.
2. $\operatorname{N}(\bar x, \frac{\sigma^2}{n})$: độ chính xác tiên nghiệm dần về 0.
:::

::: answer chk:conj-summaries
1. Độ dài $w(u)$ đối xứng qua $u = \frac\alpha2$ và có một cực tiểu duy nhất, nên cực tiểu nằm tại $\frac\alpha2$.
2. Không phải lúc nào cũng vậy. Nếu mức $c$ cắt cả hai đỉnh, tập này là hợp của hai khoảng.
:::

::: answer chk:conj-decision
1. Phương sai hậu nghiệm.
2. Kỳ vọng hậu nghiệm $\frac{124}{202} = 0.614$.
:::

::: answer chk:conj-predictive
1. $\frac{\mathrm{B}(26, 8)}{\mathrm{B}(16, 8)} = \prod_{i=0}^{9} \frac{16 + i}{24 + i} = 0.035$, lớn hơn một chút so với $0.7^{10} = 0.028$.
2. Giá trị mới có nhiễu riêng $\sigma^2$ của nó, và $\mu$ là bất định, điều này cộng thêm $\tau_n^2$.
:::

::: answer chk:conj-priors
1. Nó phi chính quy, vì $\int_{\mathbb{R}} 1 \, d\mu = \infty$. Hậu nghiệm $\operatorname{N}(\bar x, \frac{\sigma^2}{n})$ của nó chính quy với $n \ge 1$.
2. $\pi_J(\lambda) \propto \frac1\lambda$.
:::

::: answer chk:conj-normal-gamma
1. $\mu_n \to \bar x$ và $\kappa_n \to n$: kỳ vọng tiên nghiệm mất trọng số của nó.
2. Khi biết $\tau$, $\mu$ có phân phối chuẩn, nhưng $\tau$ là bất định. Một hỗn hợp các phân phối chuẩn với độ chính xác có phân phối gamma có đuôi nặng hơn.
:::

::: answer chk:conj-large-samples
1. Cận cho $v_n$ là đại số. Giới hạn $m_n \to p_0$ cần đến luật mạnh.
2. $\int_0^1 \binom nk p^k(1-p)^{n-k}\,dp = \binom nk \mathrm{B}(k + 1, n - k + 1) = \frac{1}{n+1}$ với mọi $k$, theo @prop:cl-beta-function.
:::

## Bài tập

::: solution exr:conj-beta-data
Hậu nghiệm là $\operatorname{Beta}(1 + 7, 4 + 18) = \operatorname{Beta}(8, 22)$. Kỳ vọng của nó là $\frac{8}{30} = 0.267$ và mốt của nó là $\frac{7}{28} = 0.25$. Giá trị ước lượng hợp lý cực đại là $\frac{7}{25} = 0.28$. Tiên nghiệm, với kỳ vọng 0.2, kéo cả hai đại lượng tóm tắt xuống.
:::

::: solution exr:conj-weights
Hậu nghiệm là $\operatorname{Beta}(36, 14)$, với kỳ vọng $\frac{36}{50} = 0.72 = 0.8 \cdot 0.75 + 0.2 \cdot 0.6$. Trọng số của dữ liệu là $\frac{n}{n + 10}$, bằng 0.95 khi $n = 190$.
:::

::: solution exr:conj-gamma-rate
Ở đây $s = 20$ và $n = 5$, nên hậu nghiệm là $\operatorname{Gamma}(24, 6)$, với kỳ vọng 4 email mỗi giờ và độ lệch chuẩn $\frac{\sqrt{24}}{6} = 0.82$.
:::

::: solution exr:conj-bus-more
Theo phần 2 của @prop:conj-gamma-poisson, hậu nghiệm mới là $\operatorname{Gamma}(12 + 5, 105 + 30) = \operatorname{Gamma}(17, 135)$. Kỳ vọng của nó là $\frac{17}{135} = 0.126$ chuyến mỗi phút, và độ lệch chuẩn của nó là $\frac{\sqrt{17}}{135} = 0.031$. Từ tiên nghiệm với cả 15 khoảng thời gian, tổng là $85 + 30 = 115$, và hậu nghiệm là $\operatorname{Gamma}(2 + 15, 20 + 115) = \operatorname{Gamma}(17, 135)$, cùng một phân phối.
:::

::: solution exr:conj-normal-posterior
1. Độ chính xác tiên nghiệm là 1 và độ chính xác của dữ liệu là $\frac{4}{4} = 1$. Vậy $\tau_n^2 = 0.5$ và $\mu_n = \frac{20 + 22.5}{2} = 21.25$ mg. Khoảng 95% là $21.25 \pm 1.96 \sqrt{0.5} = [19.86, 22.64]$ mg.
2. Phương sai hậu nghiệm $\frac{1}{1 + n/4}$ không phụ thuộc vào các số đọc. Nó không vượt quá $0.04$ khi $1 + \frac n4 \ge 25$, tức là khi $n \ge 96$.
:::

::: solution exr:conj-equal-tailed
1. Với $p = \frac{U}{U+V}$, $\frac{p}{1-p} = \frac UV$. Vì $2U \sim \chi^2(2a)$ và $2V \sim \chi^2(2b)$, $\frac{bp}{a(1-p)} = \frac{2U/(2a)}{2V/(2b)}$ có phân phối $F(2a, 2b)$.
2. Hậu nghiệm là $\operatorname{Beta}(5, 7)$, và $X = \frac{7p}{5(1-p)} \sim F(10, 14)$. Phân vị 0.025 của nó là $\frac{1}{F_{14, 10, 0.025}} = 0.2817$, và phân vị 0.975 của nó là $3.147$. Vì $p = \frac{5X}{7 + 5X}$ tăng theo $X$, khoảng cần tìm là $[0.168, 0.692]$.
:::

::: solution exr:conj-predictive-prob
Theo @prop:conj-beta-binomial-predictive với $m = 10$ và $j = 0$, xác suất là $\frac{\mathrm{B}(1, 41)}{\mathrm{B}(1, 31)} = \frac{1/41}{1/31} = \frac{31}{41} = 0.756$. Câu trả lời thế vào là 1, bỏ qua sự bất định về $p$.
:::

::: solution exr:conj-odds
1. $E\big(\frac{p}{1-p}\big) = \frac{1}{\mathrm{B}(a, b)} \int_0^1 p^{a}(1-p)^{b-2} \, dp = \frac{\mathrm{B}(a + 1, b - 1)}{\mathrm{B}(a, b)} = \frac{a}{b-1}$, theo $\mathrm{B}(a, b) = \frac{\Gamma(a)\Gamma(b)}{\Gamma(a+b)}$ và $\Gamma(z + 1) = z\Gamma(z)$. Tích phân hữu hạn vì $b - 1 > 0$.
2. $\frac{16}{7} = 2.29$, so với $\frac{0.667}{0.333} = 2.00$. Kỳ vọng hậu nghiệm của một hàm lồi lớn hơn giá trị của hàm đó tại kỳ vọng hậu nghiệm.
3. Hàm lôgarit tăng, nên khoảng là $[\ln 0.890, \ln 5.11] = [-0.117, 1.630]$.
:::

::: solution exr:conj-median
Cho $a < c$ và $g(\theta) = |\theta - c| - |\theta - a|$. Khi đó $g = c - a$ với $\theta \le a$, $g \ge -(c - a)$ với $a < \theta < c$, và $g = -(c - a)$ với $\theta \ge c$. Vậy $g(\theta) \ge (c - a)\big(\mathbb{1}\{\theta \le a\} - \mathbb{1}\{\theta > a\}\big)$, và
$$ \rho(c \mid x) - \rho(a \mid x) \ge (c - a)\big(2P(\theta \le a \mid x) - 1\big) . $$
Nếu $a$ là một trung vị hậu nghiệm, $P(\theta \le a \mid x) \ge \frac12$, và vế phải không âm. Vậy $\rho(c) \ge \rho(a)$ với $c > a$. Trường hợp $c < a$ tương tự với thứ tự đảo ngược, dùng $P(\theta \ge a \mid x) \ge \frac12$.
:::

::: solution exr:conj-jeffreys-poisson
$\pi_J(\lambda) \propto \lambda^{-1/2}$, một tiên nghiệm phi chính quy. Hậu nghiệm tỉ lệ với $\lambda^{s - 1/2}e^{-n\lambda}$, tức phân phối $\operatorname{Gamma}(s + \frac12, n)$. Tham số hình dạng của nó dương với mọi $s \ge 0$, nên nó chính quy ngay cả khi $s = 0$.
:::

::: solution exr:conj-bus-predictive
1. Hàm sống sót dự báo là $P(Y > t \mid x) = \big(\frac{b}{b+t}\big)^a$, từ tích phân của @sec:conj-predictive. Đạo hàm của nó đổi dấu là $\frac{a b^a}{(b+t)^{a+1}}$.
2. $E(Y \mid x) = \int_0^\infty P(Y > t \mid x) \, dt = \int_0^\infty \big(\frac{b}{b+t}\big)^a dt = \frac{b}{a - 1}$ với $a > 1$. Một cách khác: $E(Y \mid x) = E\big(E(Y \mid \lambda) \mid x\big) = E(\lambda^{-1} \mid x) = \frac{b}{a-1}$.
3. $\frac{105}{11} = 9.55$ phút, so với $\frac{105}{12} = 8.75$ và $8.5$. Vì $\frac1\lambda$ là hàm lồi, $E(\lambda^{-1}) > \frac{1}{E\lambda}$ theo bất đẳng thức Jensen, và kỳ vọng dự báo là lớn nhất trong ba số.
:::

::: solution exr:conj-expfam
1. Hàm hợp lý là $\prod_i h(x_i) \cdot \exp\big(\eta \cdot \sum_i T(x_i) - nA(\eta)\big)$. Nhân với tiên nghiệm, nó tỉ lệ theo $\eta$ với $\exp\big(\eta \cdot (\nu + \sum_i T(x_i)) - (n_0 + n)A(\eta)\big)$. Hậu nghiệm chính quy vì $m(x) > 0$, và nó có dạng đã nêu.
2. $e^{\eta\nu}(1 + e^\eta)^{-n_0} = p^\nu(1-p)^{n_0 - \nu}$, vì $e^\eta = \frac{p}{1-p}$ và $1 + e^\eta = \frac{1}{1-p}$. Với $\frac{d\eta}{dp} = \frac{1}{p(1-p)}$, mật độ của $p$ tỉ lệ với $p^{\nu - 1}(1-p)^{n_0 - \nu - 1}$. Nó chính quy khi $0 < \nu < n_0$.
:::

::: solution exr:conj-normal-gamma-proof
Tiên nghiệm nhân với hàm hợp lý tỉ lệ với
$$ \tau^{a_0 + n/2 - 1} e^{-b_0\tau} \cdot \tau^{1/2} \exp\Big(-\frac\tau2\big(\kappa_0(\mu - \mu_0)^2 + n(\mu - \bar x)^2 + q\big)\Big) . $$
Theo đẳng thức trong gợi ý, biểu thức trong ngoặc là $\kappa_n(\mu - \mu_n)^2 + 2(b_n - b_0)$. Vậy biểu thức trên là $\tau^{a_n - 1}e^{-b_n\tau} \cdot \tau^{1/2}e^{-\kappa_n\tau(\mu - \mu_n)^2/2}$, dạng $\operatorname{NG}(\mu_n, \kappa_n, a_n, b_n)$. Đẳng thức suy ra bằng cách khai triển cả hai vế thành tam thức bậc hai theo $\mu$ và so sánh các hệ số.
:::

::: solution exr:conj-concentration
Khẳng định: với $S_n = X_1 + \dots + X_n$, $P(|\lambda - \lambda_0| > \varepsilon \mid S_n) \to 0$ với xác suất 1. Hậu nghiệm $\operatorname{Gamma}(a + S_n, b + n)$ có kỳ vọng $m_n = \frac{a + S_n}{b + n} \to \lambda_0$ theo luật mạnh, và phương sai $v_n = \frac{a + S_n}{(b+n)^2} = \frac{m_n}{b + n} \to 0$. Bất đẳng thức Chebyshev cho hậu nghiệm cho cận trên $\frac{v_n + (m_n - \lambda_0)^2}{\varepsilon^2} \to 0$.
:::

::: solution exr:conj-flat-logit
1. $p = \frac{e^\eta}{1 + e^\eta}$ và $\frac{dp}{d\eta} = p(1-p) = \frac{e^\eta}{(1 + e^\eta)^2}$. Đây là mật độ của $\eta$. Nó có một đỉnh tại 0 và dần về 0 ở cả hai đầu, nên nó không phẳng.
2. Mật độ là $\frac{p^{-1/2}(1-p)^{-1/2}}{\pi} \, p(1-p) = \frac{\sqrt{p(1-p)}}{\pi} = \frac{1}{\pi}\frac{e^{\eta/2}}{1 + e^\eta}$. Nó bằng $\frac1\pi\sqrt{I(\eta)}$, đúng như mệnh đề khẳng định.
:::

::: solution exr:conj-unbiased-bayes
Lấy điều kiện theo $X$: $E(\delta\theta) = E(\delta E(\theta \mid X)) = E\delta^2$. Lấy điều kiện theo $\theta$: $E(\delta\theta) = E(\theta E(\delta \mid \theta)) = E\theta^2$. Vậy $E(\delta - \theta)^2 = E\delta^2 - 2E(\delta\theta) + E\theta^2 = 0$.
:::

::: hint exr:conj-bayes-essay
1. $P(K = k) = \int_0^1 \binom nk p^k(1-p)^{n-k}\,dp = \binom nk \mathrm{B}(k+1, n-k+1)$.
2. Dùng @thm:conj-beta-binomial với $a = b = 1$.
3. $P(K = n) = E p^n$ với mọi $n$, nên tiên nghiệm có các mômen $\frac{1}{n+1}$. Một phân phối trên $[0, 1]$ được xác định bởi các mômen của nó, vì các đa thức xấp xỉ đều mọi hàm liên tục trên $[0, 1]$.
:::

::: hint exr:conj-jeffreys-essay
1. Ma trận thông tin là ma trận chéo với các phần tử $\frac{1}{\sigma^2}$ và $\frac{2}{\sigma^2}$.
2. Theo $\tau = \sigma^{-2}$, tiên nghiệm là $\tau^{-1/2}$. Khi đó $a_n = \frac n2$, $b_n = \frac q2$ và $\kappa_n = n$ trong @thm:conj-normal-gamma. Khoảng dùng $t_{n, \alpha/2}\frac{\sqrt q}{n}$ thay cho $t_{n-1, \alpha/2}\frac{\sqrt q}{\sqrt{n(n-1)}}$, nên nó ngắn hơn một chút, và độ phủ của nó thấp hơn mức đã nêu.
:::

::: hint exr:conj-lindley
1. $\binom nk 2^{-n} \approx \frac{1}{\sqrt{2\pi n/4}}e^{-z^2/2}$, và $B_{01} = (n+1)\binom nk 2^{-n}$.
2. $\sqrt{\frac{2n}{\pi}} = e^{1.96^2/2} = 6.82$ cho $n \approx 73$. Với $n$ lớn hơn, cùng giá trị $z$ đó nghiêng về $M_0$.
:::

::: hint exr:conj-compute-hpd
1. Trên $C \setminus D$, mật độ ít nhất bằng $c$, còn trên $D \setminus C$ nó nhỏ hơn $c$. Vì $P(D) \ge P(C)$, khối lượng xác suất của $D \setminus C$ ít nhất bằng khối lượng của $C \setminus D$, nên độ dài của nó ít nhất cũng bằng độ dài của $C \setminus D$.
2. Dùng các hàm phân vị của gói `bayes`. Với $\operatorname{Beta}(3, 11)$ ở mức 95%, bạn sẽ tìm được $[0.032, 0.421]$.
:::
