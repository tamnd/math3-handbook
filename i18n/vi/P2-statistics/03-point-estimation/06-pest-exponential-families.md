---
title: Họ mũ
source: content/P2-statistics/03-point-estimation/06-pest-exponential-families.md
source_hash: "d40b2132"
translator: agent
reviewed_by: ""
---

Trong @ex:pest-factorization-cases, các mô hình Bernoulli, chuẩn và mũ có những thống kê đủ với số chiều cố định: một hoặc hai tổng, dù cỡ mẫu là bao nhiêu. Trong mỗi trường hợp, lôgarit của hàm mật độ là một tổng các tích của một hàm của $\theta$ và một hàm của $x$. Các mô hình có hình dạng này được gọi là họ mũ, và chúng bao gồm phần lớn các phân phối cổ điển của P1.

## Định nghĩa

::: definition def:pest-exponential-family (Họ mũ)
Một mô hình $\{P_\theta : \theta \in \Theta\}$ với các hàm khối xác suất hoặc hàm mật độ $f(x; \theta)$ là một **họ mũ** $k$ tham số khi
$$ f(x; \theta) = h(x) \exp\Big( \sum_{j=1}^k \eta_j(\theta) \, T_j(x) - B(\theta) \Big) $$
với mọi $x$ và $\theta$, với các hàm $h \ge 0$, $T_1, \dots, T_k$ của $x$ và $\eta_1, \dots, \eta_k$, $B$ của $\theta$ nào đó. Khi ta dùng chính $\eta = (\eta_1, \dots, \eta_k)$ làm tham số, họ ở dạng tự nhiên của nó
$$ f(x; \eta) = h(x) \exp\big( \eta \cdot T(x) - A(\eta) \big) , \qquad A(\eta) = \log \int h(x) \, e^{\eta \cdot T(x)} \, dx , $$
với một tổng thay cho tích phân đối với các hàm khối xác suất. Khi đó $\eta$ là **tham số tự nhiên**, và $A$ là **lôgarit hằng số chuẩn hóa**. Không gian tham số tự nhiên là tập các $\eta$ với $A(\eta) < \infty$.
:::

Hàm $A$ không phải là một lựa chọn tự do. Nó là lôgarit của hằng số làm cho $f$ thành một hàm khối xác suất hoặc hàm mật độ, nên nó được xác định bởi $h$ và $T$. Tập mà trên đó $h(x) > 0$ là như nhau với mọi tham số. Đây là một hạn chế mạnh, và ta quay lại nó trong @pit:pest-expfam-support.

::: example ex:pest-expfam-cases
1. Bernoulli. $p^x (1 - p)^{1 - x} = \exp\big( x \log \frac{p}{1 - p} + \log(1 - p) \big)$ với $x \in \{0, 1\}$ và $0 < p < 1$. Vậy $T(x) = x$, $h = 1$, và tham số tự nhiên là lôgarit tỉ số odds $\eta = \log \frac{p}{1-p}$. Khi đó $1 - p = \frac{1}{1 + e^\eta}$ và $A(\eta) = \log(1 + e^\eta)$.
2. Poisson. $e^{-\lambda} \frac{\lambda^x}{x!} = \frac{1}{x!} \exp(x \log \lambda - \lambda)$. Vậy $T(x) = x$, $h(x) = \frac{1}{x!}$, $\eta = \log \lambda$ và $A(\eta) = e^\eta$.
3. Mũ. $\lambda e^{-\lambda x} = \exp(-\lambda x + \log \lambda)$ với $x > 0$. Vậy $T(x) = x$, $\eta = -\lambda$ và $A(\eta) = -\log(-\eta)$ với $\eta < 0$.
4. Chuẩn.
$$ \frac{1}{\sqrt{2\pi}\sigma} e^{-(x - \mu)^2 / (2\sigma^2)} = \frac{1}{\sqrt{2\pi}} \exp\Big( \frac{\mu}{\sigma^2} x - \frac{1}{2\sigma^2} x^2 - \frac{\mu^2}{2\sigma^2} - \log \sigma \Big) . $$
Vậy $k = 2$, $T(x) = (x, x^2)$ và $\eta = \big( \frac{\mu}{\sigma^2}, -\frac{1}{2\sigma^2} \big)$.
5. Gamma. $\frac{\beta^\alpha}{\Gamma(\alpha)} x^{\alpha - 1} e^{-\beta x} = \frac1x \exp\big( \alpha \log x - \beta x + \alpha \log\beta - \log \Gamma(\alpha) \big)$ với $x > 0$, với $T(x) = (\log x, x)$ và $\eta = (\alpha, -\beta)$.
:::

Mô hình nhị thức với số phép thử đã biết là một họ một tham số theo cùng cách như mô hình Bernoulli. Phân phối beta là một họ hai tham số với $T(x) = (\log x, \log(1 - x))$ (@exr:pest-beta-family).

## Thống kê đủ và mômen

Một mẫu từ một họ mũ lại là một họ mũ, và định lý phân tích nhân tử đọc ra thống kê đủ của nó.

::: proposition prop:pest-expfam-sufficient (Thống kê đủ của một họ mũ)
Cho $X_1, \dots, X_n$ là một mẫu từ một họ mũ $k$ tham số như trong @def:pest-exponential-family. Khi đó mẫu có hàm đồng thời
$$ \prod_{i=1}^n f(x_i; \theta) = \Big( \prod_{i=1}^n h(x_i) \Big) \exp\Big( \sum_{j=1}^k \eta_j(\theta) \sum_{i=1}^n T_j(x_i) - n B(\theta) \Big) , $$
và vectơ các tổng $\big( \sum_i T_1(X_i), \dots, \sum_i T_k(X_i) \big)$ đủ cho $\theta$.
:::

::: proof
Tích của các hàm mũ là hàm mũ của tổng, điều này cho công thức. Nó có dạng $g(t(x); \theta) \, h_n(x)$ của @thm:pest-factorization, với $t(x)$ là vectơ các tổng, $h_n(x) = \prod_i h(x_i)$ và $g(t; \theta) = \exp\big( \sum_j \eta_j(\theta) t_j - n B(\theta) \big)$.
:::

Vậy với mọi $n$, dữ liệu được làm gọn về $k$ số: $\sum_i X_i$ cho các mô hình Bernoulli, Poisson và mũ, $(\sum_i X_i, \sum_i X_i^2)$ cho mô hình chuẩn, và $(\sum_i \log X_i, \sum_i X_i)$ cho mô hình gamma. Dưới một số điều kiện về giá, có một chiều đảo: một mô hình với các hàm mật độ liên tục mà thống kê đủ của nó có số chiều cố định với mọi $n$ là một họ mũ. Đây là định lý của Darmois, Koopman và Pitman [@lehmann1998].

Lôgarit hằng số chuẩn hóa mang các mômen của $T$. @fig:pest-expfam biểu diễn nó cho mô hình Poisson.

::: proposition prop:pest-expfam-moments (Mômen từ lôgarit hằng số chuẩn hóa)
Cho $f(x; \eta) = h(x) \exp(\eta \, T(x) - A(\eta))$ là một họ một tham số ở dạng tự nhiên, và cho $\eta$ là một điểm trong của không gian tham số tự nhiên. Khi đó $T$ có hàm sinh mômen gần 0, và
$$ E_\eta T = A'(\eta) , \qquad \operatorname{Var}_\eta T = A''(\eta) . $$
Đặc biệt $A$ lồi trên phần trong của không gian tham số tự nhiên.
:::

::: proof
Ta viết chứng minh cho các hàm mật độ; với các hàm khối xác suất, thay các tích phân bằng các tổng. Với $s$ đủ nhỏ để $\eta + s$ nằm trong không gian tham số tự nhiên,
$$ E_\eta e^{sT} = \int h(x) \, e^{(\eta + s) T(x) - A(\eta)} \, dx = e^{A(\eta + s) - A(\eta)} \int h(x) \, e^{(\eta + s) T(x) - A(\eta + s)} \, dx = e^{A(\eta + s) - A(\eta)} , $$
vì tích phân cuối cùng là tổng khối lượng của phân phối với tham số $\eta + s$. Vậy hàm sinh mômen $M(s) = e^{A(\eta + s) - A(\eta)}$ của $T$ hữu hạn gần $s = 0$ (@def:mgf). Khi đó $M$ có đạo hàm mọi cấp tại 0, và $A(\eta + s) = A(\eta) + \log M(s)$ cũng vậy. Theo @thm:mgf-moments, $E_\eta T = M'(0) = A'(\eta)$ và $E_\eta T^2 = M''(0) = A''(\eta) + A'(\eta)^2$. Vậy $\operatorname{Var}_\eta T = A''(\eta) \ge 0$, và $A$ lồi.
:::

::: figure fig:pest-expfam {fig=p2-pest-expfam width=0.75}
Lôgarit hằng số chuẩn hóa $A(\eta) = e^\eta$ của mô hình Poisson ở dạng tự nhiên. Tại $\eta = \log 2$, tham số của $\operatorname{Poisson}(2)$, tiếp tuyến có hệ số góc $A'(\log 2) = 2$, kỳ vọng của phân phối. Độ cong $A''(\log 2) = 2$ là phương sai.
:::

Với mô hình Poisson, $A(\eta) = e^\eta$, nên $A'(\eta) = A''(\eta) = e^\eta = \lambda$: kỳ vọng và phương sai đều bằng $\lambda$, như trong @thm:poisson-mean-variance. Với mô hình Bernoulli, $A'(\eta) = \frac{e^\eta}{1 + e^\eta} = p$ và $A''(\eta) = \frac{e^\eta}{(1 + e^\eta)^2} = p(1 - p)$. Với mô hình mũ, $A'(\eta) = -\frac1\eta = \frac1\lambda$ và $A''(\eta) = \frac{1}{\eta^2} = \frac{1}{\lambda^2}$. Mỗi lần, các đạo hàm của một hàm cho kỳ vọng và phương sai, không cần tổng hay tích phân nào.

Mệnh đề cũng liên kết họ với phương pháp mômen. Trong một họ một tham số, phương trình mômen cho $T$ là
$$ A'(\hat\eta) = \frac1n \sum_{i=1}^n T(X_i) . $$
Vì $A'' > 0$ khi $T$ không là hằng số, $A'$ tăng, và phương trình này có nhiều nhất một nghiệm. Chương 4 chỉ ra rằng nghiệm này cũng là ước lượng hợp lý cực đại, nên trong các họ mũ hai phương pháp cho cùng kết quả.

::: pitfall pit:pest-expfam-support (Một giá dịch chuyển thì không phải là họ mũ)
Phân phối đều trên $(0, \theta)$ có hàm mật độ $\frac1\theta 1\{0 < x < \theta\}$. Hàm chỉ thị phụ thuộc đồng thời vào $\theta$ và $x$, và không thể viết được dưới dạng $h(x) \exp(\eta(\theta) T(x) - B(\theta))$. Trong một dạng như vậy, tập mà trên đó hàm mật độ dương là tập mà trên đó $h > 0$, vốn không thay đổi theo $\theta$. Vậy mô hình đều không phải là một họ mũ, dù nó có thống kê đủ một chiều $M_n$. Điều tương tự đúng với phân phối mũ dịch chuyển trên $(\theta, \infty)$.
:::

::: check chk:pest-exponential-families
1. Viết phân phối hình học $(1 - p)^{k-1} p$, $k = 1, 2, \dots$, dưới dạng một họ mũ. Chỉ ra $T$, $\eta$ và $A(\eta)$.
2. Dùng $A(\eta) = \log(1 + e^\eta)$ để tìm phương sai của một biến Bernoulli như một hàm của $p$.
3. Mô hình $\{\mathcal{N}(\theta, \theta^2) : \theta > 0\}$ có phải là một họ mũ không? Cho biết $T$.
:::
