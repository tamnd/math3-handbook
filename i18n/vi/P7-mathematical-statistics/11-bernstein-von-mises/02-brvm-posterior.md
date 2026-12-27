---
title: "Phân phối hậu nghiệm là một độ đo ngẫu nhiên"
source: content/P7-mathematical-statistics/11-bernstein-von-mises/02-brvm-posterior.md
source_hash: "cf403e22"
translator: agent
reviewed_by: ""
---

Cho $\Theta$ là một tập con Borel của $\mathbb{R}^k$, và cho $X_1, X_2, \ldots$ độc lập với mật độ $p_\theta$ đối với một độ đo $\sigma$-hữu hạn $\mu$, trong đó ánh xạ $(\theta, x) \mapsto p_\theta(x)$ đo được theo cặp biến. Tiên nghiệm $\pi$ là một phân phối xác suất trên $\Theta$. Với $L_n(\theta) = \prod_{i=1}^n p_\theta(X_i)$, phân phối hậu nghiệm của @eq:dcsn-posterior là
$$ \Pi_n(B) = \frac{\int_B L_n \, d\pi}{\int_\Theta L_n \, d\pi} \qquad \text{với mọi tập Borel } B \subseteq \Theta . $$ {#eq:brvm-posterior}
Nếu mẫu số không dương hoặc không hữu hạn, ta đặt $\Pi_n = \pi$. Mẫu số hữu hạn với $\mu^n$-hầu hết mọi dữ liệu, vì tích phân của nó theo $\mu^n$ bằng $1$ (@thm:fub-tonelli). Trong các định lý dưới đây, xác suất để mẫu số bằng $0$ tiến tới $0$. Vậy $\Pi_n$ là một phân phối ngẫu nhiên. Khoảng cách $d_{TV}$ của hai phân phối ngẫu nhiên trên $\mathbb{R}^k$ là một biến ngẫu nhiên, vì các hợp hữu hạn của những hình hộp có đỉnh hữu tỉ cho cùng cận trên đúng.

Nếu $\pi(B) = 0$ thì $\Pi_n(B) = 0$ với mọi dữ liệu (@pit:conj-zero-prior). Từ đây trở đi, ta cố định một tham số đúng $\theta_0$ và lấy dữ liệu từ $P_{\theta_0}$.

::: definition def:brvm-consistent (Tính vững của hậu nghiệm)
Phân phối hậu nghiệm có **tính vững của hậu nghiệm** tại $\theta_0$ nếu dưới $P_{\theta_0}$, với mỗi $\varepsilon > 0$,
$$ \Pi_n \{ \theta : \lvert \theta - \theta_0 \rvert \ge \varepsilon \} \to 0 \quad \text{theo xác suất} . $$ {#eq:brvm-consistent}
Phân phối này là vững *mạnh* nếu sự hội tụ xảy ra với xác suất $1$.
:::

::: example ex:brvm-two-priors (Hai tiên nghiệm và cùng những lần tung)
Giả sử $30$ phần trăm các lần tung cho mặt ngửa. Với các tiên nghiệm $\operatorname{Beta}(1, 1)$ và $\operatorname{Beta}(20, 5)$, các kỳ vọng hậu nghiệm là $\frac{0.3n + 1}{n + 2}$ và $\frac{0.3n + 20}{n + 25}$. Với $n = 10$, chúng bằng $0.333$ và $0.657$; với $n = 100$, chúng bằng $0.304$ và $0.400$ (@fig:brvm-two-priors). Theo @prop:conj-concentration, cả hai phân phối hậu nghiệm đều tập trung tại xác suất đúng.
:::

::: figure fig:brvm-two-priors {fig=p7-brvm-two-priors width=0.98 panels=3}
Mật độ của hai phân phối hậu nghiệm cho một đồng xu có $30$ phần trăm mặt ngửa: tiên nghiệm $\operatorname{Beta}(1, 1)$ (nét liền) và tiên nghiệm $\operatorname{Beta}(20, 5)$ (nét đứt). (a) $n = 0$, tức là hai tiên nghiệm. (b) $n = 10$. (c) $n = 100$. Đường nét chấm đánh dấu $0.3$.
:::

## Định lý Schwartz

Nhắc lại [[relative-entropy|entropy tương đối]] $D(P_{\theta_0} \Vert P_\theta) = E_{\theta_0} \ln \frac{p_{\theta_0}(X_1)}{p_\theta(X_1)}$ của @def:ldev-relative-entropy. Với $\varepsilon > 0$, tập
$$ K_\varepsilon = \{ \theta \in \Theta : D(P_{\theta_0} \Vert P_\theta) < \varepsilon \} $$ {#eq:brvm-kl}
là một **lân cận Kullback-Leibler** của $\theta_0$. Tập này đo được theo định lý Tonelli.

Một hàm kiểm định $\phi_n = \phi_n(X_1, \ldots, X_n)$ nhận giá trị trong $[0, 1]$. Với một tập $B \subseteq \Theta$ không chứa $\theta_0$, ta nói đến các **kiểm định có sai lầm nhỏ theo hàm mũ** nếu có các hằng số $C, c > 0$ sao cho
$$ E_{\theta_0} \phi_n \le C e^{-cn} , \qquad \sup_{\theta \in B} E_\theta (1 - \phi_n) \le C e^{-cn} \qquad (n \ge 1) . $$ {#eq:brvm-exponential}

::: theorem thm:brvm-schwartz (Schwartz) {lean="none: không có trong Mathlib"}
Giả sử $\pi(K_\varepsilon) > 0$ với mỗi $\varepsilon > 0$, và giả sử với mỗi $\varepsilon > 0$, tồn tại các kiểm định có sai lầm nhỏ theo hàm mũ đối với tập $\{ \lvert \theta - \theta_0 \rvert \ge \varepsilon \}$. Khi đó phân phối hậu nghiệm là vững mạnh tại $\theta_0$.
:::

::: proof
Cố định $\varepsilon > 0$, đặt $B = \{ \lvert \theta - \theta_0 \rvert \ge \varepsilon \}$, và lấy $\phi_n$, $C$ và $c$ từ @eq:brvm-exponential. Với xác suất $1$, mọi giá trị $p_{\theta_0}(X_i)$ đều dương và hữu hạn. Gọi $N_n$ và $I_n$ là các tích phân của $L_n(\theta)/L_n(\theta_0)$ theo tiên nghiệm trên $B$ và trên $\Theta$. Khi đó $\Pi_n(B) = N_n/I_n$ nếu $0 < I_n < \infty$. Vì $E I_n \le 1$, ta có $I_n < \infty$ với xác suất $1$.

*Mẫu số.* Cho $\delta > 0$ và $\theta \in K_\delta$. Các biến $Y_i = \ln \frac{p_\theta}{p_{\theta_0}}(X_i)$ có kỳ vọng hữu hạn $-D(P_{\theta_0} \Vert P_\theta) > -\delta$. Theo luật mạnh số lớn (@prop:slaw-iid-truncation), $n\delta + \sum_{i \le n} Y_i \to \infty$ với xác suất $1$. Vậy theo @thm:fub-tonelli, với hầu hết mọi dữ liệu, giới hạn này đúng với $\pi$-hầu hết mọi $\theta \in K_\delta$. Với những dữ liệu như vậy, bổ đề Fatou (@thm:mct-fatou) cho ta
$$ \liminf_n \, e^{n\delta} I_n \ge \int_{K_\delta} \liminf_n \, e^{n\delta} \frac{L_n(\theta)}{L_n(\theta_0)} \, \pi(d\theta) = \infty . $$
Do đó, với xác suất $1$, ta có $I_n \ge e^{-n\delta}$ với mọi $n$ đủ lớn.

*Tử số.* Định lý Tonelli biến một kỳ vọng dưới $\theta_0$ thành một kỳ vọng trên các tham số $\theta \in B$. Theo @eq:brvm-exponential,
$$ E [ (1 - \phi_n) N_n ] = \int_B \int_{\{L_n(\theta_0) > 0\}} (1 - \phi_n) L_n(\theta) \, d\mu^n \, \pi(d\theta) \le C e^{-cn} . $$ {#eq:brvm-swap}
Theo bất đẳng thức Markov, biến cố $(1 - \phi_n) N_n > e^{-cn/2}$ có xác suất không vượt quá $C e^{-cn/2}$. Theo @thm:borel-cantelli-first, với xác suất $1$, biến cố này chỉ xảy ra với hữu hạn giá trị $n$. Ngoài ra, từ $E \sum_n \phi_n < \infty$ suy ra $\phi_n \to 0$ với xác suất $1$.

*Kết thúc.* Lấy $\delta = c/4$. Với xác suất $1$, với mọi $n$ đủ lớn,
$$ \Pi_n(B) \le \phi_n + (1 - \phi_n) \frac{N_n}{I_n} \le \phi_n + e^{-cn/2} e^{cn/4} \to 0 . $$
Điều này đúng đồng thời với $\varepsilon = 1, \frac12, \frac13, \ldots$, và do đó đúng với mỗi $\varepsilon > 0$.
:::

::: example ex:brvm-schwartz-coin (Đồng xu)
Cho $\theta_0 \in (0, 1)$. Entropy tương đối liên tục theo $\theta \in (0, 1)$, nên mỗi $K_\varepsilon$ chứa một khoảng quanh $\theta_0$. Chỉ cần tiên nghiệm gán khối lượng dương cho mỗi khoảng như vậy. Để có các kiểm định, đặt $\phi_n = 1$ nếu tỉ lệ mặt ngửa khác $\theta_0$ ít nhất $\frac{\varepsilon}{2}$, và $\phi_n = 0$ nếu trái lại. Theo bất đẳng thức Hoeffding (@thm:hoeffding), cả hai sai lầm đều không vượt quá $2 e^{-n\varepsilon^2/2}$.
:::

*Không cần kiểm định.* Một định lý của Doob đòi hỏi ít hơn và khẳng định ít hơn. Ta phát biểu định lý này mà không chứng minh [@miller2018]. Cho các $X_i$ nhận giá trị trong một không gian Euclid, giả sử $\theta \mapsto P_\theta(A)$ đo được với mỗi $A$, và giả sử $\theta \mapsto P_\theta$ là đơn ánh. Khi đó phân phối hậu nghiệm là vững mạnh tại $\pi$-hầu hết mọi $\theta_0$.

::: check chk:brvm-posterior
1. Vì sao $K_\varepsilon$ có thể có khối lượng tiên nghiệm $0$ ngay cả khi mỗi hình cầu quanh $\theta_0$ có khối lượng dương?
2. Tiên nghiệm cho một đồng xu là phân phối đều trên $(0, \frac12)$, và giá trị đúng là $0.6$. Tính chất @eq:brvm-consistent có thể đúng không?
:::
