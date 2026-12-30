---
title: "Ước lượng thô"
source: content/C13-monte-carlo-methods/01-monte-carlo-integration/02-mcin-crude.md
source_hash: "de783470"
translator: agent
reviewed_by: ""
---

Trong @sec:mcin-opening, đại lượng cần tìm là một diện tích hoặc một tích phân trên một hình lập phương. Mọi bài toán như vậy có cùng một dạng: kỳ vọng của một hàm theo một phân phối mà ta lấy mẫu được.

::: definition def:mcin-integration-problem (Bài toán tích phân và ước lượng thô) {lean="none: the integral is MeasureTheory.integral; Mathlib has no name for the estimator"}
Cho $\pi$ là một độ đo xác suất trên một không gian đo được $(E, \mathcal{E})$, và cho $f \colon E \to \mathbb{R}$ đo được với $\pi(\lvert f \rvert) < \infty$. Bài toán tích phân hỏi giá trị của

$$ \theta = \pi(f) = \int_E f \, d\pi . $$

Cho $X_1, X_2, \dots$ độc lập với phân phối $\pi$. *Ước lượng thô* từ $n$ mẫu là $\hat{\theta}_n = \frac{1}{n} \sum_{i=1}^{n} f(X_i)$. Khi $\pi(f^2) < \infty$, ta viết $\sigma^2 = \operatorname{Var}_\pi f = \pi(f^2) - \theta^2$.
:::

Đây là [[monte-carlo-estimator|ước lượng Monte Carlo]] của P1 (@def:monte-carlo-estimator), với $h = f$ và $X \sim \pi$. P1 đòi $\pi(f^2) < \infty$ ngay từ đầu; ở đây ta chỉ đòi $\pi(\lvert f \rvert) < \infty$, và ta thêm mômen bậc hai khi một phát biểu cần đến nó. Một tích phân $\int_A g(x) \, dx$ trên một tập $A$ có thể tích hữu hạn $\lvert A \rvert$ có dạng này, với $\pi$ là phân phối đều trên $A$ và $f = \lvert A \rvert g$. Trong @sec:mcin-opening, $A$ là hình vuông đơn vị và $f$ là hàm chỉ thị của phần tư hình tròn.

P1 đã chứng minh các kết quả chính cho $f \in L^2(\pi)$ (@thm:monte-carlo-error): ước lượng không chệch, phương sai của nó là $\sigma^2/n$, và sai số chia cho $\sigma/\sqrt{n}$ tiến tới một phân phối chuẩn. Kết quả tiếp theo nói rằng mômen bậc nhất đủ cho sự hội tụ.

::: proposition prop:mcin-consistency (Tính vững và phương sai của ước lượng thô) {lean="none: part 1 is ProbabilityTheory.strong_law_ae and part 2 is ProbabilityTheory.IndepFun.variance_sum; the statement for the estimator is not in Mathlib"}
Cho $\theta = \pi(f)$ và $\hat{\theta}_n$ như trong @def:mcin-integration-problem.

1. Nếu $\pi(\lvert f \rvert) < \infty$, thì $\hat{\theta}_n \to \theta$ hầu chắc chắn.
2. Nếu $\pi(f^2) < \infty$, thì $\mathbb{E} \hat{\theta}_n = \theta$ và $\mathbb{E} (\hat{\theta}_n - \theta)^2 = \operatorname{Var} \hat{\theta}_n = \sigma^2/n$.
:::

::: proof
Đặt $Y_i = f(X_i)$. Các $Y_i$ độc lập, vì mỗi biến là một hàm đo được của một biến $X_i$. Chúng có cùng phân phối, là ảnh của $\pi$ qua $f$. Theo công thức kỳ vọng của một độ đo ảnh, $\mathbb{E} \lvert Y_1 \rvert = \pi(\lvert f \rvert)$ và $\mathbb{E} Y_1 = \pi(f) = \theta$.

1. Các $Y_i$ độc lập, có cùng một phân phối, và $\mathbb{E} \lvert Y_1 \rvert < \infty$. Theo [[kolmogorov-strong-law|luật mạnh số lớn]] ở dạng @prop:slaw-iid-truncation (hoặc @thm:strong-law của P1), $\frac{1}{n} \sum_{i \le n} Y_i \to \mathbb{E} Y_1 = \theta$ hầu chắc chắn.
2. Bây giờ $\mathbb{E} Y_1^2 = \pi(f^2) < \infty$, nên $\operatorname{Var} Y_1 = \pi(f^2) - \theta^2 = \sigma^2$. Theo tính tuyến tính, $\mathbb{E} \hat{\theta}_n = \theta$, nên sai số bình phương trung bình bằng phương sai. Phương sai của một tổng các biến độc lập là tổng các phương sai (@thm:variance-of-sum), nên $\operatorname{Var} \sum_{i \le n} Y_i = n \sigma^2$ và $\operatorname{Var} \hat{\theta}_n = n\sigma^2/n^2 = \sigma^2/n$.
:::

Căn sai số bình phương trung bình là $\sigma/\sqrt{n}$, [[standard-error|sai số chuẩn]] của ước lượng. Số chiều của $E$ chỉ ảnh hưởng qua $\sigma$. Đây là câu trả lời đầu tiên cho câu hỏi của @sec:mcin-opening. Với hàm dưới dấu tích phân @eq:mcin-exp-product, $\sigma_d^2 = (\pi(f_1^2))^d - 1$ với thừa số một biến $f_1(t) = e^t/(e - 1)$, vì các thừa số độc lập dưới phân phối đều. Điều này cho $\sigma_d^2 = 1.081977^d - 1$, hằng số của bảng trong @sec:mcin-opening.

## Một kỳ vọng không có phương sai

Phần 1 đòi ít hơn phần 2, và khoảng cách đó quan trọng. Cho $\pi$ là phân phối đều trên $(0, 1]$ và $f(x) = x^{-3/4}$. Khi đó

$$ \pi(f) = \int_0^1 x^{-3/4} \, dx = 4 , \qquad \pi(f^2) = \int_0^1 x^{-3/2} \, dx = \infty . $$

Vậy $\hat{\theta}_n \to 4$ hầu chắc chắn, nhưng $\sigma^2 = \infty$, và @thm:monte-carlo-error không nói gì. Sự hội tụ nhanh đến mức nào? Chương trình chạy 200 bản sao độc lập cho mỗi $n$, với các hạt giống $(34, r)$ cho $r = 0, \dots, 199$, và lấy trung vị của $\lvert \hat{\theta}_n - 4 \rvert$.

| $n$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ |
| --- | --- | --- | --- | --- |
| trung vị của $\lvert \hat{\theta}_n - 4 \rvert$ | $0.89$ | $0.52$ | $0.27$ | $0.17$ |
| $n^{1/4}$ nhân trung vị | $2.8$ | $2.9$ | $2.7$ | $3.1$ |

Sai số giảm như $n^{-1/4}$, không phải như $n^{-1/2}$. Đây là một lý do trực quan. Điểm nhỏ nhất trong $n$ điểm đều có cỡ $1/n$, nên giá trị lớn nhất của $f$ có cỡ $n^{3/4}$. Riêng giá trị này đã làm trung bình dịch đi $n^{3/4}/n = n^{-1/4}$. Một điểm hiếm duy nhất điều khiển sai số.

Tệ hơn, khoảng thông thường thất bại. Khoảng $\hat{\theta}_n \pm 1.96 s_n/\sqrt{n}$ dùng phương sai mẫu $s_n^2$ của @def:monte-carlo-estimator. Trong 10000 lần chạy với các hạt giống $(36, r)$, tỉ lệ các lần chạy mà khoảng chứa giá trị 4 là $0.49$, $0.59$, $0.62$ và $0.65$ với $n = 10$, $10^2$, $10^3$ và $10^4$. Các số này còn xa $0.95$. Trong gần như mọi lần trượt, cả khoảng nằm dưới 4. Phần lớn các mẫu bỏ lỡ các giá trị lớn hiếm gặp, nên cả $\hat{\theta}_n$ và $s_n$ đều ra quá nhỏ.

Một lần chạy cho thấy dấu hiệu cảnh báo. Với hạt giống $(35, 0)$, chương trình tìm được $s_n = 6.4$, $21.6$ và $159.1$ với $n = 10^2$, $10^4$ và $10^6$. Một độ lệch chuẩn mẫu cứ tăng mãi theo $n$ gợi ý rằng $\sigma = \infty$.

::: pitfall pit:mcin-infinite-variance (Kỳ vọng hữu hạn chưa đủ cho một khoảng)
Ước lượng hội tụ mỗi khi $\pi(\lvert f \rvert) < \infty$, nhưng một khoảng cần $\pi(f^2) < \infty$. Một chương trình không thể kiểm tra điều này từ một mẫu. Hãy kiểm tra nó bằng giải tích trước khi tin một khoảng, chẳng hạn bằng cách chặn $f$ gần các điểm kỳ dị của nó.
:::

::: check chk:mcin-crude

1. Viết $\int_0^2 \sin^2(x^3) \, dx$ thành $\pi(f)$ với $\pi$ là phân phối đều trên $[0, 2]$. Hàm $f$ là gì?
2. Với những $a > 0$ nào thì ước lượng thô của $\int_0^1 x^{-a} \, dx$ hội tụ hầu chắc chắn? Với những $a$ nào thì phương sai của nó hữu hạn?
3. Nếu $\sigma = 2$, bao nhiêu mẫu cho căn sai số bình phương trung bình $0.01$?
:::
