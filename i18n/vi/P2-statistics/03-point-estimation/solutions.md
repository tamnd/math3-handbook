---
title: Lời giải
source: content/P2-statistics/03-point-estimation/solutions.md
source_hash: "1578f3cf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pest-models
1. Dữ liệu là số mặt ngửa $X$, với $\mathcal{X} = \{0, 1, \dots, 20\}$. Mô hình là $\{\operatorname{Bin}(20, p) : p \in [0, 1]\}$, nên $\theta = p$ và $\Theta = [0, 1]$.
2. Không: $\theta$ và $-\theta$ cho cùng phân phối $\mathcal{N}(\theta^2, 1)$. Trên $[0, \infty)$ ánh xạ $\theta \mapsto \theta^2$ là một đối một, nên mô hình khả định.
3. $\frac{nM}{k} = \frac{600}{7} \approx 85.7$ không phải số nguyên, nên xác suất lớn nhất tại $N = 85$, phần nguyên.
:::

::: answer chk:pest-estimators
1. $E \frac{X_1 + 3X_2}{4} = \frac{\mu + 3\mu}{4} = \mu$, nên nó không chệch. Phương sai của nó là $\frac{1 + 9}{16}\sigma^2 = 0.625\,\sigma^2$, lớn hơn phương sai $0.5\,\sigma^2$ của $\bar X_2$.
2. $0.2^2 + 0.3^2 = 0.13$, theo @thm:pest-bias-variance.
3. $M = 41$ và $n = 3$ cho $\frac43 \cdot 41 - 1 \approx 53.7$. Trung bình là $\frac{73}{3}$, nên $2\bar X - 1 \approx 47.7$.
:::

::: answer chk:pest-consistency
1. Không, trừ khi $X_1$ là hằng số. Xác suất $P(|X_1 - \mu| > \varepsilon)$ không phụ thuộc vào $n$, nên nó không dần tới 0.
2. $\bar X_n \to p$ theo xác suất theo luật yếu, và $h(u) = u(1 - u)$ liên tục, nên @lem:pest-continuous-map cho $\bar X_n(1 - \bar X_n) \to p(1 - p)$.
3. Độ chệch là $-\frac{3\mu}{n+3} + \frac5n \to 0$ và phương sai là $\frac{n^2}{(n+3)^2} \cdot \frac{\sigma^2}{n} \to 0$. Áp dụng @prop:pest-mse-consistent.
:::

::: answer chk:pest-moments
1. $\frac{1}{\hat p} = \bar X_n$, nên $\hat p = \frac{1}{\bar X_n}$.
2. $\frac{\hat\alpha}{\hat\alpha + 1} = \bar X_n$ cho $\hat\alpha = \frac{\bar X_n}{1 - \bar X_n}$.
3. $\hat\alpha = \frac{9}{4.5} = 2$ và $\hat\beta = \frac{3}{4.5} \approx 0.67$ trên mỗi milimét.
:::

::: answer chk:pest-sufficiency
1. $P_p(X = (1, 0) \mid X_1 = 1) = P_p(X_2 = 0) = 1 - p$, phụ thuộc vào $p$. Vậy $X_1$ không đủ.
2. $\prod_i (1 - p)^{x_i - 1} p = p^n (1 - p)^{\sum_i x_i - n}$, nên $\sum_i X_i$ đủ.
3. Hàm mật độ đồng thời là $(2\pi\sigma^2)^{-n/2} \exp\big( -\frac{1}{2\sigma^2} \sum_i (x_i - \mu)^2 \big)$, nên $\sum_i (X_i - \mu)^2$ đủ.
:::

::: answer chk:pest-exponential-families
1. $(1 - p)^{k-1} p = \exp\big( k \log(1 - p) + \log\frac{p}{1-p} \big)$. Vậy $T(k) = k$, $h = 1$ trên $\{1, 2, \dots\}$, $\eta = \log(1 - p) < 0$, và $A(\eta) = \log\frac{1-p}{p} = \eta - \log(1 - e^\eta)$.
2. $A'(\eta) = \frac{e^\eta}{1 + e^\eta} = p$ và $A''(\eta) = \frac{e^\eta}{(1 + e^\eta)^2} = p(1 - p)$.
3. Có. Hàm mật độ là $\frac{1}{\sqrt{2\pi}} \exp\big( \frac x\theta - \frac{x^2}{2\theta^2} - \frac12 - \log\theta \big)$, với $T(x) = (x, x^2)$ và $\eta = (\frac1\theta, -\frac{1}{2\theta^2})$. Tham số tự nhiên chạy trên một đường cong, không phải một tập mở của $\mathbb{R}^2$.
:::

::: answer chk:pest-rao-blackwell
1. Theo tính đối xứng, $E(X_i \mid T)$ như nhau với mọi $i$, và $n$ giá trị cộng lại bằng $E(T \mid T) = T$. Vậy $E(X_1 \mid T) = \frac Tn = \bar X_n$.
2. $E_p T(T - 1) = \operatorname{Var} T + (E T)^2 - E T = np(1 - p) + n^2 p^2 - np = n(n - 1)p^2$. Thống kê $T$ đầy đủ và đủ, theo kết quả về họ mũ, nên @thm:pest-lehmann-scheffe áp dụng được.
3. $0.9^4 \approx 0.656$ và $e^{-0.4} \approx 0.670$.
:::

::: answer chk:pest-comparison
1. $0.81 + 0.01\,\theta^2 < 1$ đúng khi $|\theta| < \sqrt{19} \approx 4.36$.
2. Khoảng $101 \cdot \frac2\pi \approx 64$ quan sát.
3. $f(0) = \frac14$, nên hiệu quả là $4 \cdot \frac{1}{16} \cdot \frac{\pi^2}{3} = \frac{\pi^2}{12} \approx 0.82$.
:::

## Bài tập

::: solution exr:pest-three-biases
1. $T_1$ và $T_2$ không chệch, với các phương sai $\sigma^2$ và $\frac{\sigma^2}{2}$. $T_3 = \frac{n}{n+1}\bar X_n$ có trung bình $\frac{n}{n+1}\mu$, nên có độ chệch $-\frac{\mu}{n+1}$, và phương sai $\frac{n\sigma^2}{(n+1)^2}$.
2. Các sai số bình phương trung bình là $\sigma^2$, $\frac{\sigma^2}{2}$, $\frac{n\sigma^2 + \mu^2}{(n+1)^2}$ và $\frac{\sigma^2}{n}$ với $\bar X_n$.
3. Với $n = 9$ và $\sigma = 1$, $T_3$ có sai số $\frac{9 + \mu^2}{100}$ và $\bar X_9$ có $\frac19$. Sai số thứ nhất nhỏ hơn khi $\mu^2 < \frac{100}{9} - 9 = \frac{19}{9}$, tức là $|\mu| < 1.45$.
:::

::: solution exr:pest-mse-mean
1. $\bar X_n$ không chệch, nên sai số của nó là phương sai $\frac{p(1 - p)}{n}$.
2. $p(1 - p)$ lớn nhất tại $p = \frac12$, nên sai số lớn nhất là $\frac{1}{4n}$.
3. $\frac{1}{4n} \le 0.001$ khi $n \ge 250$.
:::

::: solution exr:pest-poisson-moments
1. Tổng là 16, nên $\hat\lambda = \bar X = 2$.
2. Tổng các bình phương là 44, nên $\hat m_2 = 5.5$ và $\hat\sigma_n^2 = 5.5 - 4 = 1.5$. Cân bằng phương sai cho $\hat\lambda = 1.5$, không phải 2. Phương pháp mômen phụ thuộc vào cách chọn các mômen.
3. $e^{-2} \approx 0.135$.
:::

::: solution exr:pest-s2-normal-mse
1. Ở đây $\sigma^4 = 81$, $E W = 81$ và $\operatorname{Var} W = 2 \cdot 9 \cdot 81 = 1458$. Với $\frac W9$: độ chệch 0, phương sai 18, sai số 18. Với $\frac{W}{10}$: độ chệch $-0.9$, phương sai 14.58, sai số 15.39. Với $\frac{W}{11}$: độ chệch $\frac{81}{11} - 9 \approx -1.64$, phương sai $\frac{1458}{121} \approx 12.05$, sai số $\frac{162}{11} \approx 14.73$.
2. $1 - \frac{14.73}{18} \approx 18$ phần trăm.
3. Theo @prop:pest-s2-mse các sai số là $\frac{2\sigma^4}{n+1}$ và $\frac{2\sigma^4}{n-1}$, với tỉ số $\frac{n-1}{n+1}$.
:::

::: solution exr:pest-uniform-multiple
1. $E(cM_n - \theta)^2 = c^2 \frac{n}{n+2}\theta^2 - 2c \frac{n}{n+1}\theta^2 + \theta^2$. Tam thức bậc hai theo $c$ này nhỏ nhất tại $c = \frac{n+2}{n+1}$, với giá trị $\theta^2 \big( 1 - \frac{n(n+2)}{(n+1)^2} \big) = \frac{\theta^2}{(n+1)^2}$. Vì $(n + 1)^2 > n(n + 2)$, giá trị này hơi nhỏ hơn $\frac{\theta^2}{n(n+2)}$.
2. $\operatorname{Var} M = E M(M+1) - E M - (E M)^2 = \frac{n(N+1)(N+2)}{n+2} - \frac{n(N+1)}{n+1} - \frac{n^2(N+1)^2}{(n+1)^2}$. Đặt $\frac{n(N+1)}{(n+1)^2(n+2)}$ ra ngoài. Phần còn lại là $(N + 2)(n + 1)^2 - (n + 1)(n + 2) - n(n + 2)(N + 1) = N - n$. Khi đó $\operatorname{Var}\big( (1 + \frac1n)M - 1 \big) = \frac{(n+1)^2}{n^2} \operatorname{Var} M = \frac{(N+1)(N-n)}{n(n+2)}$.
:::

::: solution exr:pest-factorization-four
1. $\prod_i \varphi(x_i - \mu) = (2\pi)^{-n/2} e^{-\sum_i x_i^2/2} \cdot e^{\mu \sum_i x_i - n\mu^2/2}$, nên $\sum_i X_i$ đủ.
2. $(2\pi\sigma^2)^{-n/2} e^{-\sum_i x_i^2/(2\sigma^2)}$, nên $\sum_i X_i^2$ đủ.
3. $\prod_i \frac{\beta^\alpha}{\Gamma(\alpha)} x_i^{\alpha-1} e^{-\beta x_i} = \frac{\prod_i x_i^{\alpha - 1}}{\Gamma(\alpha)^n} \cdot \beta^{n\alpha} e^{-\beta \sum_i x_i}$, nên $\sum_i X_i$ đủ.
4. Hàm mật độ đồng thời là $1\{\theta < \min_i x_i\} \, 1\{\max_i x_i < \theta + 1\}$, một hàm của $\theta$ và cặp $(\min_i X_i, \max_i X_i)$, và cặp này đủ.
:::

::: solution exr:pest-beta-family
1. $f(x) = \frac{1}{x(1 - x)} \exp\big( \alpha \log x + \beta \log(1 - x) - \log B(\alpha, \beta) \big)$ trên $(0, 1)$. Vậy $h(x) = \frac{1}{x(1-x)}$, $T(x) = (\log x, \log(1 - x))$, $\eta = (\alpha, \beta)$ và $B(\theta) = \log B(\alpha, \beta)$.
2. $\big( \sum_i \log X_i, \sum_i \log(1 - X_i) \big)$, theo @prop:pest-expfam-sufficient.
3. Với $\beta = 1$, $f(x) = \alpha x^{\alpha - 1} = \frac1x \exp(\alpha \log x + \log\alpha)$, nên $A(\eta) = -\log\eta$. Khi đó $E \log X = A'(\alpha) = -\frac1\alpha$.
:::

::: solution exr:pest-s2-consistent
1. $S_n^2$ không chệch, và phương sai của nó dần tới 0, nên sai số của nó dần tới 0 và @prop:pest-mse-consistent áp dụng được.
2. Với $\mu_4 = 3\sigma^4$, biểu thức trong ngoặc là $\big( 3 - \frac{n-3}{n-1} \big)\sigma^4 = \frac{2n}{n-1}\sigma^4$, và phương sai là $\frac{2\sigma^4}{n-1}$, như trong @prop:pest-s2-mse.
:::

::: solution exr:pest-identifiable
1. $(\mu_1, \mu_2)$ và $(\mu_1 + 1, \mu_2 - 1)$ cho cùng phân phối của dữ liệu.
2. Chỉ những hàm của $\mu_1 + \mu_2$. Nếu $g$ nhận những giá trị khác nhau tại hai điểm có cùng tổng thì lập luận của @sec:pest-consistency cho thấy không ước lượng nào của $g$ vững. Các hàm $g = k(\mu_1 + \mu_2)$ với $k$ liên tục được ước lượng bởi $k(\bar X_n)$.
3. Phân phối đồng thời xác định các trung bình $\mu_1 + \mu_2$ và $1 + \mu_2$, và chúng xác định $\mu_2$ rồi $\mu_1$. Khi cả hai cỡ mẫu tăng, $\bar Y - 1 \to \mu_2$ và $\bar X - \bar Y + 1 \to \mu_1$.
:::

::: solution exr:pest-capture-bias
1. $P_N(K = 0) = \binom{N - M}{n} / \binom Nn > 0$ khi $N - M \ge n$. Trên biến cố này $\hat N = \frac{nM}{0}$ là vô hạn, nên trung bình của nó vô hạn hoặc không xác định.
2. $E_N \frac{1}{K+1} = \frac{1}{(M+1)\binom Nn} \sum_k \binom{M+1}{k+1}\binom{N-M}{n-k}$. Với $j = k + 1$, tổng theo $j \ge 1$ của $\binom{M+1}{j}\binom{N-M}{n+1-j}$ là $\binom{N+1}{n+1} - \binom{N-M}{n+1}$, theo đẳng thức Vandermonde. Nhân với $(M + 1)(n + 1)$ và dùng $(n + 1)\binom{N+1}{n+1} = (N + 1)\binom Nn$.
3. Nếu $M + n \ge N$ thì $N - M < n + 1$ và $\binom{N - M}{n + 1} = 0$. Với Minh, $\tilde N = \frac{51 \cdot 41}{9} - 1 \approx 231.3$. Ở đây $M + n = 90$ thấp hơn nhiều so với giá trị $N$ có khả năng, nên $\tilde N$ không đúng là không chệch. Nhưng số hạng cuối của phần 2 rất nhỏ: với $N = 250$ độ chệch khoảng $-0.009$.
:::

::: solution exr:pest-compute
Ước lượng $2\bar X_n$ là hàm `func(x []float64) float64 { return 2 * estimate.Mean(x) }`, và các bội của $M_n$ dùng `estimate.Max` theo cùng cách. Mỗi ước lượng được truyền cho `MonteCarlo` với `Uniform(1)`, $n = 10$ và $\theta = 1$.

1. Các giá trị chính xác với $n = 10$: $2\bar X_n$ có độ chệch 0 và sai số $\frac{1}{30} \approx 0.0333$. $M_n$ có độ chệch $-\frac{1}{11} \approx -0.091$, phương sai $\frac{10}{121 \cdot 12} \approx 0.0069$ và sai số $\frac{2}{132} \approx 0.0152$. $\frac{11}{10}M_n$ có độ chệch 0 và sai số $\frac{1}{120} \approx 0.00833$. $\frac{12}{11}M_n$ có độ chệch $-\frac{1}{121}$ và sai số $\frac{1}{121} \approx 0.00826$. Một chênh lệch lớn hơn 4 sai số chuẩn cho thấy có lỗi trong mã.
2. Với $n = 100$ sai số của $2\bar X_n$ là $\frac{1}{300}$, nhỏ hơn khoảng 10 lần. Sai số của các bội của $M_n$ cỡ $\frac{1}{n^2}$, nhỏ hơn khoảng 100 lần.
3. Tỉ số của các phương sai của $\bar X_{11}$ và trung vị phải gần giá trị chính xác $0.66$, hơi trên giới hạn $0.64$.
:::

::: hint exr:pest-rb-convex
Với 1, áp dụng bất đẳng thức Jensen có điều kiện cho $Y = \delta - g(\theta)$, và lấy trung bình bằng quy tắc tháp. Với 2, dùng $L(u) = u^2$. Với 3, lấy $n = 2$, $\delta = X_1$, $\delta^* = \frac{X_1 + X_2}{2}$, $c = 0.4$ và $p = 0.95$: tính $P(|\delta - p| > c)$ và $P(|\delta^* - p| > c)$.
:::

::: hint exr:pest-order-sufficient
Hàm khối xác suất đồng thời $\prod_i f(x_i; \theta)$ không đổi khi hoán vị các $x_i$, nên nó là một hàm của các giá trị đã sắp xếp. Khi biết các giá trị đã sắp xếp phân biệt, mỗi cách sắp đặt trong $n!$ cách có xác suất có điều kiện $\frac{1}{n!}$. Khi có lặp lại, hãy đếm các cách sắp đặt phân biệt, bằng hệ số đa thức.
:::

::: hint exr:pest-mvu-poisson-one
Khi biết $T = t$, $X_1$ có phân phối $\operatorname{Bin}(t, \frac1n)$, như trong @ex:pest-poisson-rao-blackwell. $T$ đầy đủ (@ex:pest-complete-cases). Với 3, lấy đạo hàm $E s^T = e^{n\lambda(s - 1)}$ theo $s$ để được $E\, T s^{T-1}$, và thay $s = 1 - \frac1n$.
:::

::: hint exr:pest-gamma-consistency
Dùng @thm:pest-moments-consistent với ảnh $U$ của ánh xạ mômen đã tìm trong @sec:pest-moments; phân phối gamma có mômen mọi cấp. Với 2, $\sum_i X_i$ có phân phối gamma với hình dạng $n$ và tốc độ $\lambda$, và $\int_0^\infty \frac1s \frac{\lambda^n s^{n-1}}{(n-1)!} e^{-\lambda s} \, ds = \frac{\lambda}{n-1}$. Với 3, tổng là đầy đủ và đủ trong một họ mũ.
:::

::: hint exr:pest-pearson-crabs
Phương sai của $Y$ là $\lambda(1 - \lambda)d^2$, và mômen trung tâm bậc ba của $Y$ bằng mômen của một biến Bernoulli nhân với $d^3$. Với $u = 2\lambda - 1$, hai phương trình cho $\frac{u^2}{1 - u^2} = \frac{k_3^2}{4(v - 1)^3}$, và dấu của $u$ là dấu của $k_3$. Vậy điều kiện $\mu < \nu$ để lại một nghiệm. Với 4, mômen bậc sáu của mẫu bản thân nó là một giá trị ước lượng, với sai số riêng của nó.
:::

::: hint exr:pest-tanks
Với 1, $M = 140$ cho $\frac54 \cdot 140 - 1 = 174$, và trung bình $88.75$ cho $176.5$. Thay các giá trị ước lượng vào các phương sai của @prop:pest-uniform-max. Với 2, hàm khối xác suất đồng thời là $1/\binom Nn$ trên các tập có giá trị lớn nhất không vượt quá $N$. Với 3, $E_n \phi(M) = \phi(n)$ vì $M = n$ khi $N = n$; tiếp tục đi lên, dùng $P_N(M = N) > 0$.
:::
