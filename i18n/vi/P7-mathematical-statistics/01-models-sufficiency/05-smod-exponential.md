---
title: "Họ mũ"
source: content/P7-mathematical-statistics/01-models-sufficiency/05-smod-exponential.md
source_hash: "b9416835"
translator: agent
reviewed_by: ""
---

Ở đây tham số của một [[exponential-family|họ mũ]] là một vectơ ở dạng tự nhiên.

::: definition def:smod-exponential (Họ mũ ở dạng tự nhiên)
Cho $\mu$ là một độ đo σ-hữu hạn trên $\mathcal{X}$, cho $T \colon \mathcal{X} \to \mathbb{R}^k$ và $h \colon \mathcal{X} \to [0, \infty)$ đo được, và cho $\int h \, d\mu > 0$. **Không gian tham số tự nhiên** là
$$ \begin{aligned} \Xi &= \Big\{ \eta \in \mathbb{R}^k : \int e^{\langle \eta, T \rangle} h \, d\mu < \infty \Big\} , \\ A(\eta) &= \ln \int e^{\langle \eta, T \rangle} h \, d\mu . \end{aligned} $$ {#eq:smod-natural}
Với $\eta \in \Xi$, gọi $P_\eta$ là phân phối có mật độ $p_\eta(x) = \exp(\langle \eta, T(x) \rangle - A(\eta)) \, h(x)$. Một họ mũ là một mô hình $\{P_\eta : \eta \in \Xi_0\}$ với $\emptyset \ne \Xi_0 \subseteq \Xi$.

1. Nó là một **họ mũ đủ hạng** nếu $\Xi_0$ có một điểm trong và không có $\langle a, T \rangle$ nào với $a \ne 0$ là hằng hầu chắc chắn.
2. Nó là một **họ mũ cong** nếu $\Xi_0$ là một đường cong trơn hoặc một mặt trơn có số chiều nhỏ hơn $k$ và không nằm trong siêu phẳng afin nào.
:::

Theo @thm:smod-factorization, $T$ là đủ. Mọi $P_\eta$ có cùng các tập không đáng kể: $N$ không đáng kể khi và chỉ khi $\int_N h \, d\mu = 0$. Vậy “hầu chắc chắn” không phụ thuộc vào $\eta$. Với một mẫu cỡ $n$, các mật độ nhân với nhau, và mẫu có mật độ $\exp\big( \langle \eta, \sum_i T(x_i) \rangle - n A(\eta) \big) \prod_i h(x_i)$. Đây lại là một họ mũ, với cùng $\Xi$, thống kê $\sum_i T(x_i)$ và lôgarit hằng số chuẩn hóa $n A$.

| Họ | $\eta$ | $T(x)$ | $A(\eta)$ | $\Xi$ |
|---|---|---|---|---|
| nhị thức, $n$ đã biết | $\ln \frac{p}{1 - p}$ | $x$ | $n \ln(1 + e^\eta)$ | $\mathbb{R}$ |
| Poisson | $\ln \lambda$ | $x$ | $e^\eta$ | $\mathbb{R}$ |
| mũ, cường độ $b$ | $-b$ | $x$ | $-\ln(-\eta)$ | $(-\infty, 0)$ |
| $N(m, \sigma^2)$ | $\big( \frac{m}{\sigma^2}, -\frac{1}{2\sigma^2} \big)$ | $(x, x^2)$ | $-\frac{\eta_1^2}{4\eta_2} - \frac12 \ln(-2\eta_2)$ | $\mathbb{R} \times (-\infty, 0)$ |
| $N_k(m, \Sigma)$, $\Sigma$ đã biết | $\Sigma^{-1} m$ | $x$ | $\frac12 \langle \eta, \Sigma \eta \rangle$ | $\mathbb{R}^k$ |
| $k + 1$ ô với các xác suất $p_j$ | $\big( \ln \frac{p_j}{p_0} \big)_{j \le k}$ | $(\mathbf{1}\{x = j\})_{j \le k}$ | $\ln\big( 1 + \sum_j e^{\eta_j} \big)$ | $\mathbb{R}^k$ |
| gamma, tham số hình dạng $a$, cường độ $b$ | $(a, -b)$ | $(\ln x, x)$ | $\ln \Gamma(\eta_1) - \eta_1 \ln(-\eta_2)$ | $(0, \infty) \times (-\infty, 0)$ |

Nhân tử $h(x)$ là $\binom nx$ với phân phối nhị thức, $1/x!$ với phân phối Poisson, $1/\sqrt{2\pi}$ với $N(m, \sigma^2)$, mật độ của $N_k(0, \Sigma)$ với $N_k(m, \Sigma)$, $1/x$ với phân phối gamma, và $1$ với hai phân phối còn lại.

## Không gian tham số tự nhiên là lồi

::: proposition prop:smod-natural-space (Tính lồi) {lean="none: Mathlib có ProbabilityTheory.convex_integrableExpSet chỉ cho một tham số thực"}
Tập $\Xi$ và hàm $A$ trên nó là lồi. Cho $\eta \ne \eta'$ thuộc $\Xi$ và $0 < s < 1$. Khi đó $A(s \eta + (1 - s) \eta') = s A(\eta) + (1 - s) A(\eta')$ đúng khi và chỉ khi $\langle \eta - \eta', T \rangle$ là hằng hầu chắc chắn, và điều này đúng khi và chỉ khi $P_\eta = P_{\eta'}$.
:::

::: proof
Đặt $u = e^{\langle \eta, T \rangle} h$ và $v = e^{\langle \eta', T \rangle} h$. Bất đẳng thức Hölder (@thm:lsp-holder) với các số mũ $\frac1s$ và $\frac{1}{1 - s}$ cho
$$ \begin{aligned} \int e^{\langle s\eta + (1 - s)\eta', T \rangle} h \, d\mu &= \int u^s v^{1 - s} \, d\mu \\ &\le \Big( \int u \, d\mu \Big)^s \Big( \int v \, d\mu \Big)^{1 - s} < \infty . \end{aligned} $$ {#eq:smod-holder}
Lấy lôgarit. Dấu bằng xảy ra khi và chỉ khi $u = c v$ hầu khắp nơi với một hằng số $c > 0$. Ở nơi $h > 0$, điều này nói rằng $\langle \eta - \eta', T \rangle = \ln c$, và nó cũng nói rằng các mật độ chuẩn hóa $p_\eta$ và $p_{\eta'}$ trùng nhau.
:::

@fig:smod-natural-space cho thấy hai không gian như vậy. Họ $N(\theta, \theta^2)$ của @ex:smod-normal-curve có $\eta = \big( \frac1\theta, -\frac{1}{2\theta^2} \big)$, nên các tham số của nó lấp đầy đường cong $\eta_2 = -\frac12 \eta_1^2$ với $\eta_1 > 0$. Đó là một họ cong.

::: figure fig:smod-natural-space {fig=p7-smod-natural-space width=0.9 panels=2}
(a) Không gian $\Xi$ của họ gamma là một góc phần tư mở. Các điểm là phân phối mũ với cường độ $1$, có $\eta = (1, -1)$, và phân phối gamma với tham số hình dạng $3$ và cường độ $2$. (b) Không gian $\Xi$ của họ chuẩn là nửa mặt phẳng dưới mở. Đường cong chứa các phân phối $N(\theta, \theta^2)$, với các điểm tại $\theta = 1$ và $\theta = \frac12$.
:::

## Trung bình và hiệp phương sai từ lôgarit hằng số chuẩn hóa

::: theorem thm:smod-cumulants (Lôgarit hằng số chuẩn hóa) {lean="none: Mathlib có ProbabilityTheory.analyticAt_cgf chỉ cho một tham số thực"}
Cho $\Xi$ có phần trong $\Xi^\circ$ khác rỗng.

1. Trên $\Xi^\circ$, hàm $A$ có các đạo hàm riêng liên tục mọi cấp. Dưới $P_\eta$ với $\eta \in \Xi^\circ$, mọi mômen của $T$ là hữu hạn, và
$$ \nabla A(\eta) = E_\eta T , \qquad \nabla^2 A(\eta) = \operatorname{Cov}_\eta T . $$ {#eq:smod-cumulants}
2. Hàm $A$ lồi ngặt trên $\Xi$ khi và chỉ khi không có $\langle a, T \rangle$ nào với $a \ne 0$ là hằng hầu chắc chắn.
3. Trong trường hợp này **ánh xạ trung bình** $\eta \mapsto E_\eta T$ là đơn ánh trên $\Xi^\circ$, ảnh của nó là mở, và ánh xạ ngược của nó khả vi liên tục.
:::

::: proof
1. Đặt $F(\eta) = \int e^{\langle \eta, T \rangle} h \, d\mu$. Cố định $\eta_0 \in \Xi^\circ$ và $\varepsilon > 0$ sao cho $\eta_0 + 2\varepsilon\sigma \in \Xi$ với mỗi vectơ $\sigma$ trong số $2^k$ vectơ các dấu. Đặt $T^\beta = T_1^{\beta_1} \cdots T_k^{\beta_k}$, đặt $\lVert t \rVert_1 = \sum_i \lvert t_i \rvert$, và cho không tọa độ nào của $\eta - \eta_0$ có độ lớn vượt quá $\varepsilon$. Khi đó $\langle \eta - \eta_0, T \rangle \le \varepsilon \lVert T \rVert_1$. Với một hằng số $C_\beta$, ta có
$$ \lvert T^\beta \rvert \, e^{\langle \eta, T \rangle} \le C_\beta \, e^{\langle \eta_0, T \rangle + 2\varepsilon \lVert T \rVert_1} \le C_\beta \sum_\sigma e^{\langle \eta_0 + 2\varepsilon\sigma, T \rangle} . $$ {#eq:smod-envelope}
Vế phải nhân với $h$ là khả tích và không phụ thuộc vào $\eta$. Theo @thm:mct-parameter-derivative, lấy lần lượt từng đạo hàm riêng, ta được $\partial^\beta F(\eta) = \int T^\beta e^{\langle \eta, T \rangle} h \, d\mu$ ở gần $\eta_0$. Theo định lý hội tụ bị trội, hàm này liên tục theo $\eta$. Bây giờ $A = \ln F$ và $F > 0$. Vậy $\partial_i A = \partial_i F / F = E_\eta T_i$, và
$$ \partial_i \partial_j A = \frac{\partial_i \partial_j F}{F} - \frac{\partial_i F}{F} \cdot \frac{\partial_j F}{F} = E_\eta (T_i T_j) - E_\eta T_i \, E_\eta T_j . $$

2. Nếu không có $\langle a, T \rangle$ nào là hằng, thì @prop:smod-natural-space loại trừ dấu bằng với hai điểm bất kỳ của $\Xi$. Nếu $\langle a, T \rangle$ là hằng, hãy lấy $\eta \in \Xi^\circ$ và $\eta' = \eta + \varepsilon a \in \Xi$. Khi đó $A$ là hàm afin trên đoạn thẳng từ $\eta$ đến $\eta'$.

3. Cho $\eta \ne \eta'$ thuộc $\Xi^\circ$. Hàm $g(s) = A(\eta' + s(\eta - \eta'))$ khả vi và lồi ngặt trên $[0, 1]$, nên $g'(1) > g'(0)$. Điều này nói rằng
$$ \langle \eta - \eta', \, \nabla A(\eta) - \nabla A(\eta') \rangle > 0 , $$
và ánh xạ trung bình là đơn ánh. Đạo hàm của nó là $\operatorname{Cov}_\eta T$. Với $a \ne 0$, ta có $\langle a, (\operatorname{Cov}_\eta T) a \rangle = \operatorname{Var}_\eta \langle a, T \rangle > 0$, nên ma trận này khả nghịch. Theo @thm:inverse-function, ảnh chứa một hình cầu quanh mỗi điểm của nó, và ánh xạ ngược thuộc lớp $C^1$.
:::

::: example ex:smod-gamma (Họ gamma)
Từ bảng, $A(\eta) = \ln \Gamma(\eta_1) - \eta_1 \ln(-\eta_2)$. Vậy
$$ \begin{aligned} E X &= \partial_2 A = -\frac{\eta_1}{\eta_2} = \frac{a}{b} , \\ \operatorname{Var} X &= \partial_2^2 A = \frac{\eta_1}{\eta_2^2} = \frac{a}{b^2} , \\ \operatorname{Cov}(\ln X, X) &= \partial_1 \partial_2 A = -\frac{1}{\eta_2} = \frac1b . \end{aligned} $$
:::

::: example ex:smod-truncated (Poisson không có giá trị 0)
Một máy dò chỉ ghi lại những giây có ít nhất một hạt sẽ cho các số đếm có $P(x) = \frac{1}{e^\lambda - 1} \frac{\lambda^x}{x!}$ với $x \ge 1$. Với $\eta = \ln \lambda$, đây là một họ mũ với $T(x) = x$, $\Xi = \mathbb{R}$ và
$$ \begin{aligned} A(\eta) &= \ln\big( e^{e^\eta} - 1 \big) , \\ A'(\eta) &= \frac{\lambda}{1 - e^{-\lambda}} , \\ A''(\eta) &= A'(\eta) \, \big( 1 + \lambda - A'(\eta) \big) . \end{aligned} $$ {#eq:smod-truncated}
@fig:smod-mean-map cho thấy $A$ và ánh xạ trung bình. Ảnh của ánh xạ trung bình là $(1, \infty)$.
:::

::: figure fig:smod-mean-map {fig=p7-smod-mean-map width=0.9 panels=2}
Họ Poisson không có giá trị $0$. (a) Hàm $A$ và tiếp tuyến của nó tại $\eta = 0.8027$. Hệ số góc của tiếp tuyến là $2.5$. (b) Ánh xạ trung bình $A'$ tăng từ $1$ đến $\infty$, nên mỗi trung bình lớn hơn $1$ ứng với đúng một $\eta$. Các đường nét đứt cho phép đọc ra giá trị của $\eta$ ứng với trung bình $2.5$.
:::

::: check chk:smod-exponential
1. Tìm $\operatorname{Var} X$ của phân phối nhị thức từ bảng.
2. Viết các phân phối $N(\theta, 1)$, $\theta \in \mathbb{R}$, với $T(x) = (x, 2x)$. Dạng này có đủ hạng không? Điều gì xảy ra với ánh xạ $\eta \mapsto P_\eta$?
3. Vì sao phần 3 của @thm:smod-cumulants nói về $\Xi^\circ$ chứ không phải về $\Xi$?
:::
