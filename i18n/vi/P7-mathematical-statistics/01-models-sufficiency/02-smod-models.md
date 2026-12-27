---
title: "Mô hình và mật độ"
source: content/P7-mathematical-statistics/01-models-sufficiency/02-smod-models.md
source_hash: "7367782a"
translator: agent
reviewed_by: ""
---

Một [[statistical-model|mô hình thống kê]] là một họ $\{P_\theta : \theta \in \Theta\}$ các độ đo xác suất trên cùng một không gian đo được $(\mathcal{X}, \mathcal{A})$. Ta nói rằng một tập $N \in \mathcal{A}$ là *không đáng kể đối với mô hình* nếu $P_\theta(N) = 0$ với mọi $\theta \in \Theta$. Một [[statistic|thống kê]] là một ánh xạ đo được $T$ từ $\mathcal{X}$ đến một không gian đo được.

## Một độ đo cho mọi phân phối

::: definition def:smod-dominated (Mô hình bị trội)
Một **mô hình bị trội** là một mô hình $\{P_\theta : \theta \in \Theta\}$ mà với nó có một độ đo σ-hữu hạn $\mu$ trên $\mathcal{A}$ sao cho $P_\theta \ll \mu$ với mọi $\theta \in \Theta$. Ta viết $p_\theta = \frac{dP_\theta}{d\mu}$ cho một mật độ của $P_\theta$ nhận giá trị trong $[0, \infty)$.
:::

Các mật độ tồn tại theo @thm:radn-radon-nikodym. Trên một không gian đếm được, hãy lấy độ đo đếm, với $p_\theta(x) = P_\theta(\{x\})$. Nếu $X = (X_1, \ldots, X_n)$ là một mẫu từ một phân phối có mật độ $p_\theta$ đối với $\mu$, thì $X$ có mật độ $p_\theta(x_1) \cdots p_\theta(x_n)$ đối với độ đo tích $\mu^{\otimes n}$.

Một mật độ chỉ được xác định sai khác một tập $\mu$-không đáng kể, và tập này có thể khác nhau với mỗi $\theta$. Với $\Theta$ không đếm được, hợp của các tập không đáng kể này có thể là cả không gian.

::: pitfall pit:smod-versions (Hàm hợp lý cần một phiên bản)
Cho $P_\theta$ là phân phối chuẩn $N(\theta, 1)$ trên $\mathbb{R}$. Đặt $\tilde p_\theta(x) = \frac{1}{\sqrt{2\pi}} e^{-(x - \theta)^2/2}$ với $x \ne \theta$ và $\tilde p_\theta(\theta) = 0$. Mỗi $\tilde p_\theta$ là một mật độ của $P_\theta$, vì nó chỉ bị thay đổi tại một điểm. Nhưng với mỗi quan sát $x$, hàm $\theta \mapsto \tilde p_\theta(x)$ không có giá trị lớn nhất: nó tiến gần cận trên đúng của nó khi $\theta \to x$, còn tại $\theta = x$ nó bằng $0$. Vậy một phát biểu về hàm hợp lý phải nêu rõ phiên bản của mật độ.
:::

::: example ex:smod-not-dominated (Một mô hình không bị trội)
Với mỗi số thực $\theta$ đặt $X = \theta + \varepsilon$, trong đó $\varepsilon$ bằng $0$ hoặc $1$, mỗi giá trị với xác suất $\frac12$. Khi đó $P_\theta(\{\theta\}) = \frac12$. Giả sử một độ đo σ-hữu hạn $\mu$ trội mọi phân phối này. Khi đó $\mu(\{\theta\}) > 0$ với mọi số thực $\theta$. Đường thẳng là hợp đếm được của các tập $B_i$ với $\mu(B_i) < \infty$, và $B_i$ có không quá $m \, \mu(B_i)$ điểm $\theta$ với $\mu(\{\theta\}) \ge \frac1m$. Vậy chỉ có đếm được điểm có độ đo dương, mâu thuẫn.
:::

## Một họ con đếm được là đủ

Bổ đề tiếp theo tạo một độ đo trội từ chính mô hình. @fig:smod-null-sets cho thấy ý tưởng.

::: figure fig:smod-null-sets {fig=p7-smod-null-sets width=0.95 panels=2}
Các phân phối đều trên $(\theta - \frac12, \theta + \frac12)$ với $0 \le \theta \le 4$. (a) Mỗi đoạn nằm ngang là giá của phân phối có tham số $\theta$. Năm đoạn dày, với $\theta = 0, 1, 2, 3, 4$, phủ cùng một phần của đường thẳng như tất cả các đoạn cộng lại, sai khác bốn đầu mút. (b) Mật độ của hỗn hợp của năm phân phối này với trọng số bằng nhau. Một tập không đáng kể đối với hỗn hợp thì không đáng kể đối với mọi phân phối của mô hình.
:::

::: lemma lem:smod-halmos-savage (Halmos-Savage) {lean="none: Mathlib không có họ phân phối bị trội"}
Cho $\{P_\theta : \theta \in \Theta\}$ là một mô hình khác rỗng bị trội bởi một độ đo σ-hữu hạn $\mu$. Khi đó có một dãy $\theta_1, \theta_2, \ldots$ trong $\Theta$, có thể có phần tử lặp lại, sao cho với mọi $N \in \mathcal{A}$
$$ P_{\theta_j}(N) = 0 \text{ với mọi } j \quad \text{khi và chỉ khi} \quad P_\theta(N) = 0 \text{ với mọi } \theta \in \Theta . $$
Do đó độ đo xác suất
$$ P^* = \sum_{j=1}^\infty 2^{-j} P_{\theta_j} $$ {#eq:smod-pstar}
thỏa mãn $P_\theta \ll P^*$ với mọi $\theta$, và $P^* \ll \mu$. Các tập không đáng kể của nó là các tập không đáng kể của mô hình.
:::

::: proof
Ta có thể thay $\mu$ bằng một độ đo hữu hạn có cùng các tập không đáng kể. Thật vậy, hãy chia $\mathcal{X}$ thành các tập rời nhau $B_1, B_2, \ldots$ có độ đo hữu hạn, và lấy $\sum_i 2^{-i} \mu(A \cap B_i)/(1 + \mu(B_i))$. Vậy ta giả sử $\mu(\mathcal{X}) < \infty$.

Chọn một mật độ $p_\theta$ với mỗi $\theta$, và đặt $S_\theta = \{x : p_\theta(x) > 0\}$. Với một tập đếm được $C \subseteq \Theta$ đặt $S_C = \bigcup_{\theta \in C} S_\theta$, một tập đo được. Gọi $s$ là cận trên đúng của $\mu(S_C)$ trên mọi $C$ đếm được. Khi đó $s \le \mu(\mathcal{X}) < \infty$. Chọn các tập đếm được $C_n$ với $\mu(S_{C_n}) \to s$, và gọi $C$ là hợp của chúng. Tập này đếm được, và $\mu(S_C) = s$. Với mỗi $\theta \in \Theta$
$$ \mu(S_\theta \setminus S_C) = \mu(S_{C \cup \{\theta\}}) - \mu(S_C) \le s - s = 0 . $$ {#eq:smod-largest}

Bây giờ cho $P_c(N) = 0$ với mọi $c \in C$. Khi đó $\int_N p_c \, d\mu = 0$, và $p_c > 0$ trên $S_c$, nên $\mu(N \cap S_c) = 0$. Lấy hợp trên tập đếm được $C$, ta được $\mu(N \cap S_C) = 0$. Với $\theta \in \Theta$ bất kỳ, tập $N \cap S_\theta$ nằm trong $(N \cap S_C) \cup (S_\theta \setminus S_C)$, nên nó là $\mu$-không đáng kể theo @eq:smod-largest. Do đó $P_\theta(N) = P_\theta(N \cap S_\theta) = 0$. Chiều ngược lại đúng vì $C \subseteq \Theta$. Gọi $\theta_1, \theta_2, \ldots$ là một cách liệt kê $C$, có lặp lại nếu $C$ hữu hạn. Một tập $N$ không đáng kể đối với $P^*$ khi và chỉ khi nó không đáng kể đối với mọi $P_{\theta_j}$, nên các tập không đáng kể của $P^*$ là các tập không đáng kể của mô hình. Nếu $\mu(N) = 0$ thì mọi $P_{\theta_j}(N) = 0$, nên $P^* \ll \mu$.
:::

Đây là **bổ đề Halmos-Savage** [@halmossavage1949]. Một phát biểu đúng $P^*$-hầu chắc chắn thì đúng $P_\theta$-hầu chắc chắn với mọi $\theta$.

Nếu mọi phân phối có cùng các tập không đáng kể, như các phân phối chuẩn $N(\theta, 1)$, thì một phân phối là đủ: $P^* = P_{\theta_1}$ với $\theta_1$ bất kỳ.

::: check chk:smod-models
1. Tìm một dãy $\theta_1, \theta_2, \ldots$ như trong @lem:smod-halmos-savage cho các phân phối đều trên $(0, \theta)$ với $\theta > 0$. Một giá trị có đủ không?
2. Họ mọi độ đo xác suất trên $\mathbb{R}$ có bị trội không? Còn trên tập các số nguyên không âm thì sao?
3. Chứng minh của bổ đề dùng việc $\mu$ là σ-hữu hạn ở đâu?
:::
