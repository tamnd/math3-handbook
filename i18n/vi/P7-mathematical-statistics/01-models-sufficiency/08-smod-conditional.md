---
title: "Phân phối có điều kiện trong một họ mũ"
source: content/P7-mathematical-statistics/01-models-sufficiency/08-smod-conditional.md
source_hash: "ae047043"
translator: agent
reviewed_by: ""
---

Thường ta quan tâm đến một số, và phần còn lại của tham số gây cản trở. Trong một họ mũ, phép lấy điều kiện loại bỏ phần còn lại đó.

::: theorem thm:smod-conditional-family (Lấy điều kiện loại bỏ một tham số) {lean="none: Mathlib không có họ mũ"}
Cho $\{P_{\theta,\zeta} : (\theta, \zeta) \in \Omega\}$, với $\emptyset \ne \Omega \subseteq \mathbb{R} \times \mathbb{R}^k$, là một họ mũ với các mật độ
$$ \exp\big( \theta \, U(x) + \langle \zeta, T(x) \rangle - A(\theta, \zeta) \big) \, h(x) , \qquad U \colon \mathcal{X} \to \mathbb{R} , \quad T \colon \mathcal{X} \to \mathbb{R}^k . $$
Cố định $(\theta_0, \zeta_0) \in \Omega$, gọi $\Theta_1$ là tập mọi $\theta$ xuất hiện trong $\Omega$, và gọi $\lambda(t, \cdot)$ là một phân phối có điều kiện chính quy của $U$ khi biết $T$ dưới $P_{\theta_0, \zeta_0}$. Đặt $m_\theta(t) = \int e^{(\theta - \theta_0) u} \, \lambda(t, du)$.

1. Có một tập $N \subset \mathbb{R}^k$ sao cho $T \in N$ là không đáng kể đối với mô hình, và $m_\theta(t) < \infty$ với mọi $\theta \in \Theta_1$ và mọi $t \notin N$. Với mỗi $\theta \in \Theta_1$ và mỗi $\zeta$ có $(\theta, \zeta) \in \Omega$, phân phối có điều kiện của $U$ khi biết $T = t$ là, với $t \notin N$,
$$ \kappa_\theta(t, du) = \frac{e^{(\theta - \theta_0) u}}{m_\theta(t)} \, \lambda(t, du) . $$ {#eq:smod-conditional}
Đây là một họ mũ theo $\theta$ không chứa $\zeta$.
2. Với mỗi $\theta \in \Theta_1$ cố định, các phân phối của $T$ dưới $P_{\theta,\zeta}$ tạo thành một họ mũ với tham số tự nhiên $\zeta$.
:::

::: proof
Viết $P_0$ thay cho $P_{\theta_0, \zeta_0}$ và $P_0^T$ cho phân phối của $T$ dưới nó. Hạch $\lambda$ tồn tại theo @thm:cexp-regular-exists. Với $(\theta, \zeta) \in \Omega$, thương của các mật độ là $\frac{dP_{\theta,\zeta}}{dP_0} = c \, e^{(\theta - \theta_0) U + \langle \zeta - \zeta_0, T \rangle}$ với một hằng số $c > 0$. Theo @thm:cexp-disintegration, với các tập Borel $B \subseteq \mathbb{R}$ và $C \subseteq \mathbb{R}^k$,
$$ P_{\theta,\zeta}(U \in B, \, T \in C) = \int_C c \, e^{\langle \zeta - \zeta_0, t \rangle} \Big( \int_B e^{(\theta - \theta_0) u} \, \lambda(t, du) \Big) P_0^T(dt) . $$ {#eq:smod-joint-law}
Với $B = \mathbb{R}$, đẳng thức này nói rằng phân phối của $T$ có mật độ $c \, e^{\langle \zeta - \zeta_0, t \rangle} m_\theta(t)$ đối với $P_0^T$, tức là phần 2. Tích phân của mật độ đó bằng $1$, nên $m_\theta(t) < \infty$ với $P_0^T$-hầu mọi $t$.

Tập không đáng kể này vẫn có thể phụ thuộc vào $\theta$. Với mỗi $t$, tập $\{\theta : m_\theta(t) < \infty\}$ là một khoảng, theo @prop:smod-natural-space áp dụng cho độ đo $\lambda(t, \cdot)$. Chọn một tập đếm được $D \subseteq \Theta_1$ sao cho mỗi điểm của $\Theta_1$ thuộc $D$ hoặc nằm giữa hai điểm của $D$. Gọi $N$ là tập mọi $t$ có $m_\theta(t) = \infty$ với một $\theta \in D$ nào đó. Đó là một tập không đáng kể, và với $t \notin N$, mọi $m_\theta(t)$ với $\theta \in \Theta_1$ đều hữu hạn. Chúng cũng dương. Lấy $\kappa_\theta$ như trong @eq:smod-conditional với $t \notin N$, và là khối lượng điểm tại $0$ với $t \in N$. Theo @eq:smod-joint-law và phần 2,
$$ \begin{aligned} P_{\theta,\zeta}(U \in B, \, T \in C) &= \int_C \kappa_\theta(t, B) \, c \, e^{\langle \zeta - \zeta_0, t \rangle} m_\theta(t) \, P_0^T(dt) \\ &= \int_C \kappa_\theta(t, B) \, P_{\theta,\zeta}^T(dt) . \end{aligned} $$
Vậy $\kappa_\theta$ là một phân phối có điều kiện chính quy của $U$ khi biết $T$, cùng lúc cho mọi $\zeta$.
:::

::: example ex:smod-two-poisson (Hai số đếm Poisson)
Cho $X_1$ và $X_2$ là các số đếm Poisson độc lập với các trung bình $\lambda_1$ và $\lambda_2$. Số mũ là $x_1 \ln \lambda_1 + x_2 \ln \lambda_2 = \theta x_1 + \zeta (x_1 + x_2)$ với $\theta = \ln(\lambda_1/\lambda_2)$ và $\zeta = \ln \lambda_2$. Với $\theta_0 = 0$, phân phối có điều kiện của $X_1$ khi biết tổng $t$ là phân phối nhị thức với $t$ phép thử và xác suất $\frac12$, theo @eq:smod-given-sum với hai hộp. Theo @eq:smod-conditional, các trọng số ứng với $\theta$ tỉ lệ với $\binom{t}{u} e^{\theta u}$. Đây là phân phối nhị thức với $t$ phép thử và xác suất $e^\theta/(1 + e^\theta) = \lambda_1/(\lambda_1 + \lambda_2)$.
:::

::: example ex:smod-table (Một bảng bốn ô)
Giả sử một cách điều trị có tác dụng với $12$ trong $20$ bệnh nhân, còn giả dược có tác dụng với $5$ trong $20$. Cho hai số lần thành công $X$ và $Y$ độc lập và có phân phối nhị thức, với các xác suất $p$ và $p'$. Số mũ là $\theta x + \zeta (x + y)$, trong đó $\zeta = \ln \frac{p'}{1 - p'}$ và $\psi = e^\theta = \frac{p/(1 - p)}{p'/(1 - p')}$ là tỉ số chênh. Khi biết $X + Y = 17$, mọi tổng hàng và tổng cột của bảng đều cố định, và với $0 \le x \le 17$
$$ P(X = x \mid X + Y = 17) = \frac{1}{m(\psi)} \binom{20}{x} \binom{20}{17 - x} \psi^x . $$ {#eq:smod-table}
Với $\psi = 1$, trung bình là $8.5$, giá trị $12$ có xác suất $0.0220$, và một giá trị từ $12$ trở lên có xác suất $0.0268$. @fig:smod-conditional cho thấy phân phối này với ba giá trị của $\psi$.
:::

::: figure fig:smod-conditional {fig=p7-smod-conditional width=0.95 panels=3}
Phân phối của ô đầu tiên của bảng khi biết các tổng hàng và tổng cột, với các tỉ số chênh $\psi = 1$, $3$ và $4.5$. Giá trị $4.5$ là tỉ số chênh của chính bảng này. Cột có màu đậm đánh dấu giá trị quan sát được là $12$. Các trung bình là $8.5$, $11.2$ và $12.1$.
:::

::: example ex:smod-normal-given-squares (Một mẫu chuẩn khi biết tổng bình phương)
Với một mẫu từ $N(m, \sigma^2)$ có $n \ge 2$, số mũ là $\theta U + \zeta T$ với $U = \sum_i x_i$, $\theta = m/\sigma^2$, $T = \sum_i x_i^2$ và $\zeta = -\frac{1}{2\sigma^2}$. Với $m = 0$, phân phối bất biến dưới các phép quay, nên khi biết $T = t$, mẫu có phân phối đều trên mặt cầu bán kính $\sqrt t$. Khi đó $W = U/\sqrt{nT}$ là một tọa độ của một điểm có phân phối đều trên mặt cầu đơn vị, với mật độ tỉ lệ với $(1 - w^2)^{(n-3)/2}$ trên $(-1, 1)$. Với $\theta$ tổng quát, mật độ có điều kiện của $W$ khi biết $T = t$ tỉ lệ với $e^{\theta \sqrt{nt} \, w} (1 - w^2)^{(n-3)/2}$, không có $\zeta$.
:::

Với $\theta = 0$, tức là khi hai cường độ bằng nhau, khi cách điều trị không có tác dụng hoặc khi trung bình là $0$, phân phối của $U$ khi biết $T$ được biết hoàn toàn. Chương 4 xây dựng các kiểm định không chệch tốt nhất từ điều này.

::: check chk:smod-conditional
1. Với hai số đếm Poisson có tổng $6$ và $\theta = \ln 2$, hãy tìm xác suất có điều kiện của $X_1 = 6$.
2. Trong @ex:smod-table, đổi chỗ hai cột, để $X$ đếm số lần thất bại. Điều gì xảy ra với $\psi$?
3. Vì sao $\lambda(t, \cdot)$ trong định lý được lấy dưới một phân phối của mô hình mà không phải dưới $\mu$?
:::
