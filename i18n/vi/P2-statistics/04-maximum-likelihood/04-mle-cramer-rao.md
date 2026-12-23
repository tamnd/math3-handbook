---
title: Cận Cramér-Rao
source: content/P2-statistics/04-maximum-likelihood/04-mle-cramer-rao.md
source_hash: "38903bc4"
translator: agent
reviewed_by: ""
---

Chương 3 đã so sánh các ước lượng không chệch qua phương sai của chúng, và tìm ra ước lượng tốt nhất trong một số mô hình bằng định lý Lehmann-Scheffé. Mục này cho một cận dưới cho phương sai của mọi [[unbiased-estimator|ước lượng không chệch]]. Cận này chỉ phụ thuộc vào mô hình, qua thông tin Fisher. Khi một ước lượng đạt cận đó, không ước lượng không chệch nào làm tốt hơn.

## Cận

::: theorem thm:mle-cramer-rao (Cận Cramér-Rao)
Giả sử các điều kiện chính quy của @sec:mle-information, với $0 < I(\theta) < \infty$. Cho $T = t(X_1, \dots, X_n)$ là một ước lượng không chệch của $g(\theta)$ với $\operatorname{Var}_\theta T < \infty$, và giả sử $\frac{d}{d\theta} \int t(x) f_n(x; \theta) \, dx = \int t(x) \frac{\partial}{\partial\theta} f_n(x; \theta) \, dx$, trong đó $f_n$ là hàm mật độ đồng thời của mẫu. Khi đó $g$ khả vi, và
$$ \operatorname{Var}_\theta T \ge \frac{g'(\theta)^2}{n \, I(\theta)} \qquad \text{với mọi } \theta \in \Theta . $$
:::

::: proof
Cho $S_n = S_n(\theta)$ là hàm điểm của mẫu. Như trong @prop:mle-score-mean-zero, $S_n f_n = \frac{\partial}{\partial\theta} f_n$. Theo giả thiết về $T$,
$$ g'(\theta) = \frac{d}{d\theta} E_\theta T = \int t(x) \frac{\partial}{\partial\theta} f_n(x; \theta) \, dx = E_\theta (T S_n) . $$
Vì $E_\theta S_n = 0$, $E_\theta(T S_n) = \operatorname{Cov}_\theta(T, S_n) = E_\theta[(T - g(\theta)) S_n]$. Bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz-expectation) cho
$$ g'(\theta)^2 = \big( E_\theta[(T - g(\theta)) S_n] \big)^2 \le E_\theta (T - g(\theta))^2 \; E_\theta S_n^2 = \operatorname{Var}_\theta T \cdot n I(\theta) , $$
theo @prop:mle-information-additive. Chia cho $n I(\theta) > 0$.
:::

::: lean thm:mle-cramer-rao
:::

Số $\frac{g'(\theta)^2}{n I(\theta)}$ là **cận Cramér-Rao** cho $g(\theta)$. Với $g(\theta) = \theta$ nó bằng $\frac{1}{n I(\theta)}$, nghịch đảo của thông tin của mẫu. Cận chỉ dùng tính không chệch qua đạo hàm $g'(\theta)$ của trung bình. Với một ước lượng có độ chệch $b(\theta)$, cùng chứng minh đó cho $\operatorname{Var}_\theta T \ge \frac{(g'(\theta) + b'(\theta))^2}{n I(\theta)}$ (@exr:mle-biased-bound).

::: example ex:mle-poisson-bound
Với các số đếm Poisson, $I(\lambda) = \frac1\lambda$, nên mọi ước lượng không chệch của $\lambda$ từ $n$ số đếm có phương sai ít nhất là $\frac{\lambda}{n}$. Trung bình mẫu có phương sai $\frac{\operatorname{Var} X}{n} = \frac\lambda n$, nên nó đạt cận. Phương sai mẫu $S^2$ cũng không chệch cho $\lambda$, vì trung bình và phương sai của phân phối đều bằng $\lambda$. Phương sai của nó là $\frac{\lambda}{n} + \frac{2\lambda^2}{n-1}$, từ mômen trung tâm bậc bốn của phân phối Poisson. @fig:mle-cramer-rao so sánh hai ước lượng này, và trung bình của chúng, với $n = 10$. Tại $\lambda = 2$, ba phương sai là $0.2$, $0.42$ và $1.09$.
:::

::: figure fig:mle-cramer-rao {fig=p2-mle-cramer-rao width=1}
Phương sai của ba ước lượng không chệch của một trung bình Poisson từ $n = 10$ số đếm: trung bình mẫu $\bar X$, phương sai mẫu $S^2$ và trung bình của chúng. Trung bình mẫu có phương sai $\frac\lambda n$, chính là cận Cramér-Rao.
:::

## Ước lượng hiệu quả

::: definition def:mle-efficient (Ước lượng hiệu quả)
Một ước lượng không chệch $T$ của $g(\theta)$ là một **ước lượng hiệu quả** khi phương sai của nó bằng cận Cramér-Rao $\frac{g'(\theta)^2}{n I(\theta)}$ với mọi $\theta \in \Theta$.
:::

::: lean def:mle-efficient
:::

Một ước lượng hiệu quả là ước lượng không chệch phương sai nhỏ nhất của Chương 3, nhưng điều ngược lại không đúng: ước lượng không chệch tốt nhất không nhất thiết đạt cận. Chứng minh của @thm:mle-cramer-rao cho biết khi nào cận được đạt. Dấu bằng trong bất đẳng thức Cauchy-Schwarz chỉ xảy ra khi hai biến ngẫu nhiên tỉ lệ với nhau.

::: corollary cor:mle-efficiency (Khi nào cận được đạt)
Dưới các giả thiết của @thm:mle-cramer-rao, với $g'(\theta) \neq 0$, một ước lượng không chệch $T$ của $g(\theta)$ là hiệu quả khi và chỉ khi có một hàm $a(\theta) \neq 0$ với
$$ S_n(\theta) = a(\theta) \, \big( T - g(\theta) \big) \qquad \text{với xác suất 1, với mọi } \theta . $$
Nếu điều này đúng thì mô hình là một họ mũ với thống kê đủ $T$.
:::

::: proof
Dấu bằng trong bất đẳng thức Cauchy-Schwarz xảy ra đúng khi $S_n$ và $T - g(\theta)$ phụ thuộc tuyến tính với xác suất 1. Không cái nào bằng 0 với xác suất 1: $\operatorname{Var} S_n = nI(\theta) > 0$, và $\operatorname{Var} T > 0$ theo cận. Vậy dấu bằng xảy ra đúng khi $S_n = a(\theta)(T - g(\theta))$ với một số $a(\theta) \neq 0$. Nếu điều này đúng với mọi $\theta$, lấy một điểm $\theta_0$ và tích phân theo $\theta$:
$$ \ln f_n(x; \theta) - \ln f_n(x; \theta_0) = T(x) \int_{\theta_0}^\theta a(u) \, du - \int_{\theta_0}^\theta a(u) g(u) \, du . $$
Vậy $f_n(x; \theta) = f_n(x; \theta_0) \exp(\eta(\theta) T(x) - B(\theta))$, đúng là dạng của @def:pest-exponential-family.
:::

::: lean cor:mle-efficiency
:::

Hệ quả này giải thích @ex:mle-information-examples. Trong các mô hình Bernoulli, Poisson và chuẩn với $T = \bar X$, hàm điểm là $a(\theta)(\bar X - \theta)$, với $a = \frac{n}{p(1-p)}$, $\frac{n}{\lambda}$ và $\frac{n}{\sigma^2}$. Vậy $\bar X$ hiệu quả, phương sai của nó là $\frac{1}{nI}$, và $I$ là nghịch đảo của phương sai của một quan sát.

Tính hiệu quả hiếm gặp bên ngoài các họ mũ, và ngay cả bên trong chúng, nó chỉ đúng với một hàm $g$, sai khác một phép biến đổi afin. Với mô hình Poisson và $g(\lambda) = e^{-\lambda}$, cận là $\frac{\lambda e^{-2\lambda}}{n}$. Hàm điểm $\frac{n}{\lambda}(\bar X - \lambda)$ không có dạng $a(\lambda)(T - e^{-\lambda})$ với bất kỳ thống kê $T$ nào, nên không ước lượng không chệch nào của $e^{-\lambda}$ đạt cận, dù theo Chương 3 vẫn có một ước lượng tốt nhất.

::: pitfall pit:mle-cr-regularity (Cận cần các điều kiện chính quy)
Trong mô hình đều trên $(0, \theta)$, ước lượng $T = \frac{n+1}{n} \max_i X_i$ không chệch với phương sai $\frac{\theta^2}{n(n+2)}$. Phương sai này giảm như $\frac{1}{n^2}$, nhanh hơn mọi cận có dạng $\frac{c(\theta)}{n}$. Không có mâu thuẫn nào: giá $(0, \theta)$ di chuyển theo $\theta$, và phép đổi chỗ đạo hàm và tích phân không còn đúng. “Thông tin” hình thức $E S^2 = \frac{1}{\theta^2}$, tính từ $\ln f = -\ln\theta$ trên giá, cho một cận $\frac{\theta^2}{n}$ mà $T$ vượt qua với mọi $n$. Hãy kiểm tra các điều kiện trước khi trích dẫn cận.
:::

::: check chk:mle-cramer-rao
1. Tìm cận Cramér-Rao cho $p$ từ $n$ phép thử Bernoulli. Ước lượng nào đạt cận đó?
2. Với một mẫu chuẩn có $\sigma = 2$ đã biết, cận cho $\mu$ với $n = 25$ là bao nhiêu?
3. $X_1$ có phải là một ước lượng hiệu quả của một trung bình Poisson khi $n = 5$ không? So sánh phương sai của nó với cận.
:::
