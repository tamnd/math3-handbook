---
title: Tính chuẩn tiệm cận
source: content/P2-statistics/04-maximum-likelihood/06-mle-asymptotic.md
source_hash: "eaba792d"
translator: agent
reviewed_by: ""
---

Tính vững nói rằng MLE tiến gần tới $\theta_0$. Để có một sai số chuẩn, ta cần biết gần đến mức nào, và với phân phối nào. Câu trả lời như nhau trong mọi mô hình chính quy: sai số xấp xỉ chuẩn, với phương sai $\frac{1}{n I(\theta_0)}$. Đây là cận Cramér-Rao của @sec:mle-cramer-rao, nên với mẫu lớn không ước lượng không chệch chính quy nào làm tốt hơn.

::: definition def:mle-asymptotic-normal (Ước lượng chuẩn tiệm cận)
Một dãy các ước lượng $\hat\theta_n$ là một **ước lượng chuẩn tiệm cận** của $\theta$ với phương sai tiệm cận $v(\theta) > 0$ khi
$$ \sqrt n \, (\hat\theta_n - \theta) \to \mathcal N(0, v(\theta)) \quad \text{theo phân phối dưới } P_\theta , \text{ với mọi } \theta \in \Theta . $$
:::

::: lean def:mle-asymptotic-normal
:::

Trung bình mẫu của một phân phối có phương sai $\sigma^2$ là chuẩn tiệm cận với $v = \sigma^2$, theo định lý giới hạn trung tâm (@thm:clt). Một ước lượng chuẩn tiệm cận thì vững, vì $\hat\theta_n - \theta = \frac{1}{\sqrt n} \cdot \sqrt n(\hat\theta_n - \theta)$ dần tới 0 theo xác suất.

## Định lý

::: theorem thm:mle-asymptotic-normal (Tính chuẩn tiệm cận của MLE) {lean="none: Mathlib has no asymptotic theory of the likelihood; the proof is long"}
Giả sử các điều kiện chính quy của @sec:mle-information, với $0 < I(\theta_0) < \infty$. Giả sử thêm rằng đạo hàm cấp ba $\frac{\partial^3}{\partial\theta^3} \ln f(x; \theta)$ tồn tại, và có $\delta > 0$ và một hàm $K$ với $E_{\theta_0} K(X) < \infty$ và
$$ \Big| \frac{\partial^3}{\partial\theta^3} \ln f(x; \theta) \Big| \le K(x) \qquad \text{với mọi } x \text{ và mọi } |\theta - \theta_0| < \delta . $$
Cho $\hat\theta_n$ là các ước lượng với $\hat\theta_n \to \theta_0$ theo xác suất và $P_{\theta_0}(S_n(\hat\theta_n) = 0) \to 1$. Khi đó
$$ \sqrt n \, (\hat\theta_n - \theta_0) \to \mathcal N\Big(0, \frac{1}{I(\theta_0)}\Big) \quad \text{theo phân phối dưới } P_{\theta_0} . $$
:::

::: proof
Cho $B_n$ là biến cố $S_n(\hat\theta_n) = 0$ và $|\hat\theta_n - \theta_0| < \delta$. Theo các giả thiết, $P(B_n) \to 1$. Trên $B_n$, định lý Taylor (@thm:taylor-lagrange) cho $S_n$ tại $\theta_0$ cho một điểm $\theta_n^*$ giữa $\theta_0$ và $\hat\theta_n$ với
$$ 0 = S_n(\hat\theta_n) = S_n(\theta_0) + (\hat\theta_n - \theta_0) \, S_n'(\theta_0) + \tfrac12 (\hat\theta_n - \theta_0)^2 \, S_n''(\theta_n^*) . $$
Giải ra sai số, và nhân với $\sqrt n$:
$$ \sqrt n \, (\hat\theta_n - \theta_0) = \frac{ \frac{1}{\sqrt n} S_n(\theta_0) }{ -\frac1n S_n'(\theta_0) - \frac12 (\hat\theta_n - \theta_0) \frac1n S_n''(\theta_n^*) } . $$
Ta tìm giới hạn của từng phần.

1. Tử số là $\frac{1}{\sqrt n} \sum_i S(\theta_0; X_i)$, một tổng đã co giãn của các số hạng i.i.d. có trung bình 0 (@prop:mle-score-mean-zero) và phương sai $I(\theta_0)$. Theo định lý giới hạn trung tâm, nó dần tới $\mathcal N(0, I(\theta_0))$ theo phân phối.
2. Số hạng thứ nhất của mẫu số là trung bình của các số hạng i.i.d. $-\frac{\partial^2}{\partial\theta^2} \ln f(X_i; \theta_0)$. Theo luật yếu và @thm:mle-information-identity, nó dần tới $I(\theta_0)$ theo xác suất.
3. Trên $B_n$, $|\frac1n S_n''(\theta_n^*)| \le \frac1n \sum_i K(X_i)$, dần tới $E K(X)$ theo xác suất. Nó được nhân với $\hat\theta_n - \theta_0 \to 0$, nên số hạng thứ hai của mẫu số dần tới 0 theo xác suất.

Vậy mẫu số dần tới $I(\theta_0) > 0$ theo xác suất. Theo [[slutsky-theorem|định lý Slutsky]] (@thm:sdist-slutsky), tỉ số dần tới $\frac{1}{I(\theta_0)} \mathcal N(0, I(\theta_0)) = \mathcal N(0, \frac{1}{I(\theta_0)})$. Bên ngoài $B_n$ công thức có thể không đúng, nhưng $P(B_n^c) \to 0$, và một thay đổi trên các biến cố có xác suất dần tới 0 không làm thay đổi một giới hạn theo phân phối.
:::

Chứng minh cho thấy cơ chế. Hàm điểm tại giá trị thật là tổng của các số hạng độc lập, nên nó xấp xỉ chuẩn với phương sai $nI$. Hệ số góc của hàm điểm xấp xỉ hằng số $-nI$, nên nghiệm $\hat\theta_n$ của hàm điểm xấp xỉ $\theta_0 + \frac{S_n(\theta_0)}{nI(\theta_0)}$. Sai số là một biến chuẩn chia cho $nI$, với phương sai $\frac{nI}{(nI)^2} = \frac{1}{nI}$.

::: example ex:mle-exponential-asymptotic
Với cường độ của phân phối mũ, $\ln f = \ln\lambda - \lambda x$ và $\frac{\partial^2}{\partial\lambda^2} \ln f = -\frac{1}{\lambda^2}$, nên $I(\lambda) = \frac{1}{\lambda^2}$. Đạo hàm cấp ba là $\frac{2}{\lambda^3}$, bị chặn gần mọi $\lambda_0 > 0$. Vậy MLE $\hat\lambda_n = \frac{1}{\bar X_n}$ có $\sqrt n(\hat\lambda_n - \lambda) \to \mathcal N(0, \lambda^2)$. Với $n = 50$ và $\lambda = 1$, độ lệch chuẩn của $\hat\lambda$ khoảng $\frac{1}{\sqrt{50}} \approx 0.141$.
:::

Ở đây phân phối chính xác đã biết, cho phép ta kiểm tra phép xấp xỉ. Tổng $G = \sum_i X_i$ có phân phối $\operatorname{Gamma}(n, \lambda)$, và $\hat\lambda = \frac nG$. Với $n = 50$ và $\lambda = 1$, trung bình chính xác của $\hat\lambda$ là $\frac{n}{n-1} \approx 1.020$ và độ lệch chuẩn chính xác là $0.147$. @fig:mle-asymptotic so sánh phân phối chính xác của $Z = \sqrt{50}(\hat\lambda - 1)$ với giới hạn chuẩn.

::: figure fig:mle-asymptotic {fig=p2-mle-asymptotic width=1}
Phân phối chính xác của $Z = \sqrt{50}\,(\hat\lambda - 1)$ với MLE của cường độ của một phân phối mũ với $\lambda = 1$ và $n = 50$, theo các nhóm có độ rộng 0.5, tính từ phân phối gamma. Đường cong là giới hạn chuẩn $\mathcal N(0, 1)$. Phân phối chính xác lệch về bên phải.
:::

::: pitfall pit:mle-asymptotic-tails (Giới hạn chuẩn tệ nhất ở các đuôi)
Trong @fig:mle-asymptotic phần giữa khớp tốt, nhưng các đuôi thì không. Các xác suất chính xác là $P(Z > 2) = 0.050$ và $P(Z < -2) = 0.006$, so với $0.023$ cho mỗi đuôi trong giới hạn. Tổng $0.056$ gần với $0.046$ của giới hạn, nhưng cách chia giữa hai phía thì sai. Phép xấp xỉ tốt hơn trên một thang khác: $\ln \hat\lambda$ gần chuẩn hơn $\hat\lambda$, và hàm hợp lý profile của @sec:mle-standard-errors thích nghi với độ xiên.
:::

## Các hàm của tham số

Theo tính bất biến, MLE của $g(\theta)$ là $g(\hat\theta_n)$. Nếu $g$ có đạo hàm liên tục với $g'(\theta_0) \neq 0$, [[delta-method|phương pháp delta]] (@prop:sdist-delta-method) cho
$$ \sqrt n \, \big( g(\hat\theta_n) - g(\theta_0) \big) \to \mathcal N\Big( 0, \frac{g'(\theta_0)^2}{I(\theta_0)} \Big) . $$
Phương sai tiệm cận bằng $n$ lần cận Cramér-Rao cho $g(\theta)$. Với mô hình mũ và trung bình $g(\lambda) = \frac1\lambda$, công thức cho $\frac{\lambda^{-4}}{\lambda^{-2}} = \frac{1}{\lambda^2}$, đúng là phương sai chính xác của $\sqrt n \, \bar X_n$.

Một ước lượng chuẩn tiệm cận có phương sai tiệm cận bằng $\frac{1}{I(\theta)}$ với mọi $\theta$ được gọi là hiệu quả tiệm cận. Định lý nói rằng MLE hiệu quả tiệm cận trong các mô hình chính quy. Nói chung phương pháp mômen thì không. Với tham số hình dạng của phân phối gamma, ước lượng mômen có phương sai tiệm cận lớn hơn MLE; @exr:mle-gamma-compute đo khoảng chênh lệch bằng mô phỏng.

## Nhiều tham số

Với một tham số trong $\mathbb R^k$, cùng chứng minh đó với gradient và ma trận Hesse cho
$$ \sqrt n \, (\hat\theta_n - \theta_0) \to \mathcal N_k\big( 0, I(\theta_0)^{-1} \big) , $$
một phân phối chuẩn trong $\mathbb R^k$ với ma trận hiệp phương sai $I(\theta_0)^{-1}$. Với một tọa độ $\theta_j$, phương sai tiệm cận là phần tử đường chéo $(I^{-1})_{jj}$. Giá trị này ít nhất bằng $\frac{1}{I_{jj}}$, phương sai mà ta sẽ có nếu các tọa độ khác đã biết. Các tham số phiền nhiễu chưa biết làm mất độ chính xác, trừ khi ma trận thông tin là ma trận đường chéo, như trong mô hình chuẩn của @sec:mle-information.

::: check chk:mle-asymptotic
1. Tìm phương sai tiệm cận của MLE của $p$ từ các phép thử Bernoulli, và của MLE của $\ln\frac{p}{1-p}$.
2. Với mô hình Poisson, tìm phân phối tiệm cận của $\sqrt n(e^{-\bar X_n} - e^{-\lambda})$.
3. Vì sao mô hình đều trên $(0, \theta)$ không thỏa mãn @thm:mle-asymptotic-normal?
:::
