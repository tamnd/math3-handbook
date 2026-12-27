---
title: "Định lý cho ta điều gì"
source: content/P7-mathematical-statistics/11-bernstein-von-mises/05-brvm-consequences.md
source_hash: "9bdc469b"
translator: agent
reviewed_by: ""
---

Theo @thm:brvm-main, phân phối hậu nghiệm của Ann và phân phối chuẩn của Bob gần như trùng nhau.

::: corollary cor:brvm-credible (Những tập tin cậy Bayes là tập tin cậy) {lean="none: dựa trên thm:brvm-main"}
Giả sử các điều kiện của @thm:brvm-main được thỏa mãn, và cho $0 < \alpha < 1$.

1. Với $a \ne 0$ trong $\mathbb{R}^k$, đặt $\psi = a^{\mathsf T} \theta$, $\psi_0 = a^{\mathsf T} \theta_0$ và $\sigma_a^2 = a^{\mathsf T} I^{-1} a$, và gọi $q_n(\beta)$ là phân vị $\beta$ của $\psi$ dưới $\Pi_n$. Với mỗi $\beta \in (0, 1)$
$$ \sqrt n \, ( q_n(\beta) - \psi_0 ) = a^{\mathsf T} I^{-1} \Delta_n + \sigma_a \Phi^{-1}(\beta) + o_P(1) . $$ {#eq:brvm-quantile}
Vậy khoảng $[q_n(\frac\alpha2), q_n(1 - \frac\alpha2)]$ chứa $\psi_0$ với xác suất tiến tới $1 - \alpha$.
2. Cho $T_n$ và $\hat I_n$ như trong @thm:brvm-main, đặt $Q_n(\theta) = n (\theta - T_n)^{\mathsf T} \hat I_n (\theta - T_n)$, và gọi $r_n$ là phân vị $(1 - \alpha)$ của $Q_n(\theta)$ dưới $\Pi_n$. Khi đó ellipsoid $\{ \theta : Q_n(\theta) \le r_n \}$ chứa $\theta_0$ với xác suất tiến tới $1 - \alpha$.
:::

::: proof
Gọi $\delta_n$ là khoảng cách trong phần 1 của @thm:brvm-main, và $\delta_n'$ là khoảng cách trong phần 2.

*Phần 1.* Đặt $z_n = a^{\mathsf T} I^{-1} \Delta_n$. Dưới phân phối chuẩn của định lý, $a^{\mathsf T} h$ có phân phối $N(z_n, \sigma_a^2)$. Vậy dưới $\Pi_n$, hàm phân phối của $\sqrt n \, (\psi - \psi_0)$ khác $\Phi((t - z_n)/\sigma_a)$ nhiều nhất $\delta_n$, với mọi $t$. Tại phân vị $\beta$ của nó, ký hiệu là $t_n$, ta được $\lvert \Phi((t_n - z_n)/\sigma_a) - \beta \rvert \le \delta_n$. Từ đó suy ra @eq:brvm-quantile. Khoảng ở phần 1 chứa $\psi_0$ nếu biểu thức trong @eq:brvm-quantile không vượt quá $0$ với $\beta = \frac\alpha2$ và ít nhất bằng $0$ với $1 - \frac\alpha2$. Vì $z_n/\sigma_a \Rightarrow N(0, 1)$, xác suất tiến tới $1 - \alpha$ (@thm:wconv-slutsky).

*Phần 2.* Dưới $N(T_n, (n \hat I_n)^{-1})$, biến $Q_n(\theta)$ có phân phối $\chi^2_k$. Vậy hàm phân phối của nó dưới $\Pi_n$ khác hàm phân phối của $\chi^2_k$ nhiều nhất $\delta_n'$, và $r_n$ tiến tới phân vị $(1 - \alpha)$ của $\chi^2_k$ theo xác suất. Ngoài ra, $Q_n(\theta_0) = \Delta_n^{\mathsf T} I^{-1} \Delta_n + o_P(1) \Rightarrow \chi^2_k$ theo @thm:lind-multivariate.
:::

::: pitfall pit:brvm-any-set (Không phải mọi tập tin cậy Bayes)
Hệ quả này sai đối với các tập tổng quát có khối lượng hậu nghiệm $1 - \alpha$. Lấy khoảng của phần 1 cho một đồng xu và bỏ đi điểm $\frac12$. Khối lượng hậu nghiệm không thay đổi, nhưng với một đồng xu cân đối, tập này không bao giờ chứa giá trị đúng.
:::

## Các ước lượng từ phân phối hậu nghiệm

::: theorem thm:brvm-bayes-estimators (Trung vị hậu nghiệm và kỳ vọng hậu nghiệm) {lean="none: dựa trên thm:brvm-main"}
Giả sử các điều kiện của @thm:brvm-main được thỏa mãn, và cho $\psi = a^{\mathsf T} \theta$ và $\psi_0$ như trong @cor:brvm-credible.

1. Trung vị hậu nghiệm $m_n$ của $\psi$ thỏa mãn $\sqrt n \, (m_n - \psi_0) = a^{\mathsf T} I^{-1} \Delta_n + o_P(1)$.
2. Nếu $\int \lvert \theta \rvert \, d\pi < \infty$ thì kỳ vọng hậu nghiệm $\bar\theta_n = \int \theta \, d\Pi_n$ thỏa mãn
$$ \sqrt n \, (\bar\theta_n - \theta_0) = I^{-1} \Delta_n + o_P(1) \Rightarrow N(0, I^{-1}) . $$ {#eq:brvm-mean}
:::

::: proof
*Phần 1* là @eq:brvm-quantile với $\beta = \frac12$.

*Phần 2.* Tích phân của $\int \lvert \theta \rvert L_n \, d\pi$ theo $\mu^n$ hữu hạn, nên $\bar\theta_n$ tồn tại với xác suất $1$. Cho $\delta_n$ như ở trên. Như trong bước 2 của chứng minh của @thm:brvm-main, có một dãy $M_n \to \infty$ với $M_n \le \varrho \sqrt n$ và $M_n \delta_n \to 0$ theo xác suất. Đặt $N_n = N(I^{-1} \Delta_n, I^{-1})$. Các kỳ vọng của $\tilde\Pi_n$ và của $N_n$ khác nhau nhiều nhất
$$ 2 M_n \delta_n + \int_{\lvert h \rvert \ge M_n} \lvert h \rvert \, \tilde\Pi_n(dh) + \int_{\lvert h \rvert \ge M_n} \lvert h \rvert \, N_n(dh) . $$
Số hạng cuối tiến tới $0$, vì $\Delta_n$ bị chặn theo xác suất. Với số hạng ở giữa, ta lặp lại bước 3 của chứng minh đó với thêm thừa số $\lvert h \rvert$. Thay cho biểu thức trong ngoặc ở đó, ta có
$$ 2 \pi(\theta_0) \int_{\lvert h \rvert \ge M_n} \lvert h \rvert \, e^{-c \lvert h \rvert^2} \, dh + n^{(k + 1)/2} \, e^{-cn \varrho^2} \int \lvert \theta - \theta_0 \rvert \, d\pi \to 0 . $$
Ngoài ra, $\phi_n = 0$ với xác suất tiến tới $1$. Vậy số hạng ở giữa tiến tới $0$ theo xác suất.
:::

Ước lượng hợp lý cực đại có cùng phân phối giới hạn này dưới các điều kiện của @cor:mzes-mle.

## Các giả thuyết

*Một nửa đường thẳng.* Cho $k = 1$, và giả sử giá trị đúng $\theta_0$ là biên của giả thuyết $\theta \le \theta_0$. Theo phần 1 của @thm:brvm-main, $\Pi_n \{ \theta \le \theta_0 \} = \Phi(-\Delta_n/\sqrt I) + o_P(1)$. Số hạng thứ nhất là giá trị p của kiểm định một phía dùng thống kê theo hàm điểm $\Delta_n/\sqrt I$ và phân phối giới hạn chuẩn của nó. Với $59$ mặt ngửa trong $100$ lần tung và tiên nghiệm đều, xác suất hậu nghiệm của $\theta \le \frac12$ là $0.0364$. Giá trị p tính từ hàm điểm là $\Phi(-1.8) = 0.0359$.

*Một điểm.* Giả thuyết $\theta = \theta_0$ cần một tiên nghiệm có khối lượng dương tại điểm $\theta_0$. Khi đó ta không áp dụng được @thm:brvm-main, và giá trị p và xác suất hậu nghiệm đi theo hai hướng khác nhau. Đây là nghịch lý Lindley (@ex:conj-lindley).

::: check chk:brvm-consequences
1. Phần nào của @thm:brvm-bayes-estimators cần $\int \lvert \theta \rvert \, d\pi < \infty$, và vì sao $\bar\theta_n$ có thể không tồn tại nếu thiếu điều kiện này?
2. Dưới một tham số cố định $\theta < \theta_0$, đại lượng $\Pi_n \{ \theta \le \theta_0 \}$ tiến tới đâu?
:::
