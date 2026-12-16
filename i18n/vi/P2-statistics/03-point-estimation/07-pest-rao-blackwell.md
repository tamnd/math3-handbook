---
title: Rao-Blackwell và Lehmann-Scheffé
source: content/P2-statistics/03-point-estimation/07-pest-rao-blackwell.md
source_hash: "3ceabdd9"
translator: agent
reviewed_by: ""
---

Một bàn hỗ trợ nhận các cuộc gọi một cách ngẫu nhiên, và số cuộc gọi trong các phút khác nhau độc lập với phân phối $\operatorname{Poisson}(\lambda)$. Tom muốn biết xác suất để một phút trôi qua mà không có cuộc gọi nào, $g(\lambda) = P_\lambda(X = 0) = e^{-\lambda}$. Cậu có các số đếm $X_1, \dots, X_n$ của $n$ phút. Một ước lượng không chệch thô sơ chỉ nhìn vào phút đầu tiên:
$$ \delta = 1\{X_1 = 0\} , \qquad E_\lambda \delta = P_\lambda(X_1 = 0) = e^{-\lambda} . $$
Nó không chệch, nhưng nó chỉ nhận các giá trị 0 và 1, và nó bỏ qua $n - 1$ phút dữ liệu. Phương sai của nó là $e^{-\lambda}(1 - e^{-\lambda})$, không giảm khi $n$ tăng.

## Lấy điều kiện theo một thống kê đủ

Cho $T$ đủ cho $\theta$, và cho $\delta$ là một ước lượng bất kỳ của $g(\theta)$ với $E_\theta \delta^2 < \infty$. Đặt
$$ \delta^*(T) = E_\theta(\delta \mid T) . $$
Nói chung một [[conditional-expectation|kỳ vọng có điều kiện]] dưới $P_\theta$ phụ thuộc vào $\theta$. Ở đây thì không, vì phân phối có điều kiện của dữ liệu khi biết $T$ là như nhau với mọi $\theta$ (@def:pest-sufficient). Vậy $\delta^*$ chỉ là một hàm của dữ liệu: nó là một ước lượng.

::: theorem thm:pest-rao-blackwell (Định lý Rao-Blackwell)
Cho $T$ là một thống kê đủ, cho $\delta$ là một ước lượng của $g(\theta)$ với $E_\theta \delta^2 < \infty$ với mọi $\theta$, và cho $\delta^* = E(\delta \mid T)$. Khi đó với mọi $\theta$:

1. $E_\theta \delta^* = E_\theta \delta$, nên $\delta^*$ có cùng độ chệch với $\delta$;
2. $\operatorname{MSE}_{\delta^*}(\theta) = \operatorname{MSE}_\delta(\theta) - E_\theta \operatorname{Var}_\theta(\delta \mid T) \le \operatorname{MSE}_\delta(\theta)$;
3. dấu bằng trong 2 chỉ xảy ra nếu $\delta = \delta^*$ với xác suất 1 dưới $P_\theta$.
:::

::: proof
Cố định $\theta$. Quy tắc tháp (@thm:tower-rule) cho $E_\theta \delta^* = E_\theta E_\theta(\delta \mid T) = E_\theta \delta$, đó là 1. Theo công thức phương sai có điều kiện (@thm:total-variance),
$$ \operatorname{Var}_\theta \delta = E_\theta \operatorname{Var}_\theta(\delta \mid T) + \operatorname{Var}_\theta E_\theta(\delta \mid T) = E_\theta \operatorname{Var}_\theta(\delta \mid T) + \operatorname{Var}_\theta \delta^* . $$
Vì $\delta$ và $\delta^*$ có cùng độ chệch, @thm:pest-bias-variance biến đẳng thức này của các phương sai thành đẳng thức của các sai số bình phương trung bình trong 2. Số hạng $\operatorname{Var}_\theta(\delta \mid T) = E_\theta\big( (\delta - \delta^*)^2 \mid T \big)$ không âm (@def:conditional-variance), nên bất đẳng thức đúng. Dấu bằng nghĩa là $E_\theta(\delta - \delta^*)^2 = 0$, nên $\delta = \delta^*$ với xác suất 1.
:::

Đây là **định lý Rao-Blackwell**. Kết quả xuất hiện trong một bài báo của C. R. Rao năm 1945 và trong một bài báo của David Blackwell năm 1947 [@rao2008; @blackwell1947]. Lehmann và Scheffé đặt cho nó cái tên chung năm 1950 [@rao2008].

::: example ex:pest-poisson-rao-blackwell
Trong mô hình Poisson, $T = X_1 + \dots + X_n$ đủ (@ex:pest-poisson-sufficient). Khi biết $T = t$, các số đếm được rải trên $n$ phút như $t$ quả bóng được thả ngẫu nhiên vào $n$ cái hộp. Vậy $X_1$ khi biết $T = t$ có phân phối $\operatorname{Bin}(t, \frac1n)$ (@def:binomial), và
$$ \delta^*(t) = P(X_1 = 0 \mid T = t) = \Big( 1 - \frac1n \Big)^t . $$
Ước lượng đã cải thiện là $(1 - \frac1n)^T$. Với $s = 1 - \frac1n$ và $T \sim \operatorname{Poisson}(n\lambda)$, công thức $E s^T = e^{n\lambda(s - 1)}$ cho $E_\lambda \delta^* = e^{-\lambda}$, như định lý hứa hẹn, và
$$ E_\lambda (\delta^*)^2 = E_\lambda \big( s^2 \big)^T = e^{n\lambda(s^2 - 1)} = e^{-2\lambda + \lambda/n} , \qquad \operatorname{Var}_\lambda \delta^* = e^{-2\lambda} \big( e^{\lambda/n} - 1 \big) . $$
Với $n = 10$ và $\lambda = 1$, ước lượng thô có phương sai $e^{-1}(1 - e^{-1}) \approx 0.2325$, và ước lượng đã cải thiện có $e^{-2}(e^{0.1} - 1) \approx 0.01423$, nhỏ hơn khoảng 16 lần. @fig:pest-rao-blackwell biểu diễn hai phân phối mẫu. Khi $n \to \infty$, $n \operatorname{Var}_\lambda \delta^* \to \lambda e^{-2\lambda}$, nên sai số giảm như $\frac{1}{\sqrt n}$.
:::

::: figure fig:pest-rao-blackwell {fig=p2-pest-rao-blackwell width=1}
Các phân phối mẫu của hai ước lượng không chệch của $e^{-\lambda}$ với các số đếm Poisson với $n = 10$ và $\lambda = 1$. Ước lượng thô $1\{X_1 = 0\}$ (xám) chỉ nhận các giá trị 0 và 1. Phiên bản Rao-Blackwell của nó $(1 - \frac{1}{10})^T$ (màu) nhận các giá trị $0.9^t$, gần mục tiêu $e^{-1} \approx 0.37$ (nét đứt).
:::

Ước lượng tự nhiên $e^{-\bar X_n} = e^{-T/n}$ bị chệch lên trên, vì $E_\lambda e^{-\bar X_n} = e^{n\lambda(e^{-1/n} - 1)} > e^{-\lambda}$. Nó chỉ khác $(1 - \frac1n)^T$ ở nhân tử $-\frac1n$ so với $\log(1 - \frac1n)$ trong số mũ.

::: pitfall pit:pest-rb-needs-sufficiency (Chỉ lấy điều kiện theo một thống kê đủ)
Nếu $T$ không đủ thì $E_\theta(\delta \mid T)$ phụ thuộc vào $\theta$, và nó không phải là một ước lượng. Trong mô hình Poisson, lấy điều kiện của $\delta = 1\{X_1 = 0\}$ theo $U = X_2$, vốn không đủ. Khi đó $X_1$ và $U$ độc lập, và $E_\lambda(\delta \mid U) = e^{-\lambda}$: chính mục tiêu chưa biết. Bất đẳng thức phương sai vẫn đúng, nhưng đại lượng này không thể tính được.
:::

## Thống kê đầy đủ và ước lượng không chệch tốt nhất

Định lý Rao-Blackwell cải thiện một ước lượng, nhưng những điểm xuất phát khác nhau có thể dẫn tới những hàm khác nhau của $T$. Để chứng minh rằng kết quả là tốt nhất, ta cần một tính chất của $T$ chỉ cho phép một hàm không chệch duy nhất của nó.

::: definition def:pest-complete (Thống kê đầy đủ)
Một thống kê $T$ là đầy đủ cho mô hình, hay là một **thống kê đầy đủ**, khi với mọi hàm $\phi$ với $E_\theta |\phi(T)| < \infty$ với mọi $\theta$,
$$ E_\theta \phi(T) = 0 \ \text{ với mọi } \theta \in \Theta \quad \text{kéo theo} \quad P_\theta\big( \phi(T) = 0 \big) = 1 \ \text{ với mọi } \theta \in \Theta . $$
:::

Vậy không hàm nào của $T$ khác 0 là một ước lượng không chệch của 0. Một cách tương đương, hai hàm của $T$ cùng không chệch cho một $g(\theta)$ trùng nhau với xác suất 1, vì hiệu của chúng không chệch cho 0.

::: example ex:pest-complete-cases
1. Poisson. $T = \sum_i X_i$ có phân phối $\operatorname{Poisson}(n\lambda)$. Nếu $E_\lambda \phi(T) = e^{-n\lambda} \sum_t \phi(t) \frac{(n\lambda)^t}{t!} = 0$ với mọi $\lambda > 0$ thì chuỗi lũy thừa $\sum_t \phi(t) \frac{n^t}{t!} \lambda^t$ bằng 0 trên $(0, \infty)$. Vậy mọi hệ số của nó bằng 0, và $\phi(t) = 0$ với mọi $t$. Thống kê $T$ đầy đủ.
2. Đều trên $(0, \theta)$. $M_n$ có hàm mật độ $n m^{n-1} \theta^{-n}$. Nếu $\int_0^\theta \phi(m) m^{n-1} \, dm = 0$ với mọi $\theta > 0$ và $\phi$ liên tục thì đạo hàm theo $\theta$ cho $\phi(\theta) \theta^{n-1} = 0$, nên $\phi = 0$. Không có tính liên tục, điều tương tự đúng với hầu hết $\theta$, và $M_n$ đầy đủ.
3. Không đầy đủ. Với một mẫu Bernoulli với $n = 2$, toàn bộ dữ liệu $(X_1, X_2)$ đủ, nhưng $\phi(X_1, X_2) = X_1 - X_2$ có kỳ vọng 0 với mọi $p$ và không bằng 0.
:::

Với các họ mũ có một kết quả tổng quát. Nếu không gian tham số tự nhiên của một họ $k$ tham số chứa một tập mở của $\mathbb{R}^k$ thì vectơ các tổng của @prop:pest-expfam-sufficient đầy đủ [@lehmann1998, Section 1.6]. Điều này bao gồm các mô hình Bernoulli, Poisson, mũ, chuẩn và gamma của @ex:pest-expfam-cases.

Một ước lượng không chệch $\delta^*$ của $g(\theta)$ là một **ước lượng không chệch phương sai nhỏ nhất** khi $\operatorname{Var}_\theta \delta^* \le \operatorname{Var}_\theta \delta$ với mọi ước lượng không chệch $\delta$ của $g(\theta)$ và mọi $\theta \in \Theta$. Nhiều sách nói ước lượng không chệch phương sai nhỏ nhất đều, hay UMVU, vì bất đẳng thức đúng tại mỗi $\theta$.

::: theorem thm:pest-lehmann-scheffe (Định lý Lehmann-Scheffé)
Cho $T$ là một thống kê đủ đầy đủ, và cho $\psi(T)$ là một ước lượng không chệch của $g(\theta)$ với $E_\theta \psi(T)^2 < \infty$ với mọi $\theta$. Khi đó $\psi(T)$ là một ước lượng không chệch phương sai nhỏ nhất của $g(\theta)$. Nó là ước lượng duy nhất như vậy: mọi ước lượng không chệch có cùng phương sai tại mọi $\theta$ bằng $\psi(T)$ với xác suất 1.
:::

::: proof
Cho $\delta$ là một ước lượng không chệch bất kỳ của $g(\theta)$ với phương sai hữu hạn, và cho $\delta^* = E(\delta \mid T)$, một hàm của $T$. Theo @thm:pest-rao-blackwell, $\delta^*$ không chệch và $\operatorname{Var}_\theta \delta^* \le \operatorname{Var}_\theta \delta$. Cả $\delta^*$ và $\psi(T)$ đều là những hàm không chệch của $T$, nên $E_\theta\big( \delta^* - \psi(T) \big) = 0$ với mọi $\theta$. Tính đầy đủ cho $\delta^* = \psi(T)$ với xác suất 1. Do đó $\operatorname{Var}_\theta \psi(T) = \operatorname{Var}_\theta \delta^* \le \operatorname{Var}_\theta \delta$ với mọi $\theta$. Nếu dấu bằng xảy ra với mọi $\theta$ thì phần 3 của @thm:pest-rao-blackwell cho $\delta = \delta^* = \psi(T)$ với xác suất 1.
:::

Định lý đến từ bài báo của Lehmann và Scheffé năm 1950 [@lehmann1950]. Nó cho một công thức: tìm một thống kê đủ đầy đủ $T$, rồi giải $E_\theta \psi(T) = g(\theta)$, hoặc lấy điều kiện của một ước lượng không chệch bất kỳ theo $T$.

::: example ex:pest-umvu-cases
1. Poisson. $(1 - \frac1n)^T$ là ước lượng không chệch phương sai nhỏ nhất của $e^{-\lambda}$, và $\bar X_n = \frac Tn$ là ước lượng như vậy cho $\lambda$.
2. Đều. $\frac{n+1}{n} M_n$ là một hàm không chệch của thống kê đủ đầy đủ $M_n$, nên nó là ước lượng không chệch phương sai nhỏ nhất của $\theta$. Đặc biệt nó thắng $2\bar X_n$, như @prop:pest-uniform-max đã tìm ra bằng tính toán trực tiếp.
3. Chuẩn. $(\sum_i X_i, \sum_i X_i^2)$ đầy đủ và đủ, và $\bar X_n$ và $S_n^2$ là những hàm không chệch của nó. Vậy $\bar X_n$ là ước lượng không chệch phương sai nhỏ nhất của $\mu$, và $S_n^2$ là ước lượng như vậy cho $\sigma^2$.
:::

Trường hợp thứ ba cùng với @prop:pest-s2-mse cho thấy giới hạn của lý thuyết. $S_n^2$ là ước lượng không chệch tốt nhất của $\sigma^2$, và $\hat\sigma_n^2$ bị chệch vẫn có sai số bình phương trung bình nhỏ hơn. Định lý chỉ xếp hạng các ước lượng không chệch.

::: check chk:pest-rao-blackwell
1. Với một mẫu Bernoulli, bắt đầu từ $\delta = X_1$ và lấy điều kiện theo $T = \sum_i X_i$. $E(X_1 \mid T)$ là gì?
2. Với một mẫu Bernoulli với $n \ge 2$, chứng minh rằng $\frac{T(T - 1)}{n(n - 1)}$ không chệch cho $p^2$. Vì sao nó là ước lượng không chệch phương sai nhỏ nhất?
3. Với $n = 10$ phút Poisson và $T = 4$ cuộc gọi, tính $(1 - \frac1n)^T$ và $e^{-\bar X_n}$.
:::
