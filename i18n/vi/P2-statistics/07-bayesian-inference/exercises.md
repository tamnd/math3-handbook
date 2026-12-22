---
title: "Bài tập"
source: content/P2-statistics/07-bayesian-inference/exercises.md
source_hash: "04e75a0f"
translator: agent
reviewed_by: ""
---

::: exercise exr:conj-beta-data {level=1}
Lan theo dõi 25 bệnh nhân dùng một loại thuốc mới, và 7 người trong số đó báo bị đau đầu. Tiên nghiệm của cô cho tỉ lệ $p$ là $\operatorname{Beta}(1, 4)$. Hãy tìm hậu nghiệm, kỳ vọng và mốt của nó, và so sánh chúng với giá trị ước lượng hợp lý cực đại.
:::

::: exercise exr:conj-weights {level=1}
Một tiên nghiệm $\operatorname{Beta}(6, 4)$ gặp 30 lần thành công trong 40 phép thử. Hãy viết kỳ vọng hậu nghiệm dưới dạng một trung bình có trọng số của kỳ vọng tiên nghiệm và $\frac kn$. Cần bao nhiêu phép thử để trọng số của dữ liệu bằng 0.95?
:::

::: exercise exr:conj-gamma-rate {level=1}
Tom đếm số email đến trong năm giờ: 3, 5, 2, 4 và 6. Anh mô hình hóa các số đếm này bằng phân phối Poisson với cường độ $\lambda$ mỗi giờ và lấy tiên nghiệm $\operatorname{Gamma}(4, 1)$. Hãy tìm hậu nghiệm, kỳ vọng và độ lệch chuẩn của nó.
:::

::: exercise exr:conj-bus-more {level=1}
Lan của @ex:conj-bus đo thêm 5 khoảng thời gian, với tổng 30 phút. Hãy cập nhật hậu nghiệm $\operatorname{Gamma}(12, 105)$ của cô, và cho biết kỳ vọng hậu nghiệm và độ lệch chuẩn hậu nghiệm mới của $\lambda$. Kiểm tra rằng kết quả giống với một lần cập nhật duy nhất từ tiên nghiệm $\operatorname{Gamma}(2, 20)$ với cả 15 khoảng thời gian.
:::

::: exercise exr:conj-normal-posterior {level=2}
Sara cân một mẫu vật trên một chiếc cân có sai số chuẩn với độ lệch chuẩn 2 mg. Tiên nghiệm của cô cho khối lượng thật là $\operatorname{N}(20, 1)$ mg. Bốn lần đọc có trung bình 22.5 mg.

1. Hãy tìm hậu nghiệm và một khoảng tin cậy Bayes 95%.
2. Cần bao nhiêu lần đọc để độ lệch chuẩn hậu nghiệm không vượt quá 0.2 mg, bất kể các số đọc là gì?
:::

::: exercise exr:conj-equal-tailed {level=2}
1. Cho $p \sim \operatorname{Beta}(a, b)$. Chứng minh rằng $\frac{b\,p}{a(1 - p)}$ có phân phối $F(2a, 2b)$. (Viết $p = \frac{U}{U + V}$ với $U \sim \operatorname{Gamma}(a, 1)$ và $V \sim \operatorname{Gamma}(b, 1)$ độc lập.)
2. Kenji thấy 4 lần thành công trong 10 phép thử, với tiên nghiệm đều. Dùng phần 1 và các điểm $F_{10, 14, 0.025} = 3.147$ và $F_{14, 10, 0.025} = 3.550$ để tìm khoảng đuôi bằng nhau 95%.
:::

::: exercise exr:conj-predictive-prob {level=2}
Trong @pit:conj-succession-zero, 30 bệnh nhân không có tác dụng phụ nào, và hậu nghiệm là $\operatorname{Beta}(1, 31)$. Hãy tìm xác suất dự báo để 10 bệnh nhân tiếp theo cũng không có tác dụng phụ nào. So sánh nó với câu trả lời thế vào từ $\hat p = 0$.
:::

::: exercise exr:conj-odds {level=2}
Hậu nghiệm của $p$ là $\operatorname{Beta}(a, b)$ với $b > 1$.

1. Chứng minh rằng $E\big(\frac{p}{1-p} \bigm| x\big) = \frac{a}{b - 1}$.
2. Với $\operatorname{Beta}(16, 8)$ của Minh, hãy so sánh kỳ vọng hậu nghiệm này của tỉ số odds với tỉ số odds $\frac{E(p \mid x)}{1 - E(p \mid x)}$ của kỳ vọng hậu nghiệm.
3. Hãy đưa ra khoảng đuôi bằng nhau 95% cho lôgarit tỉ số odds $\ln\frac{p}{1-p}$ từ khoảng của @ex:conj-odds.
:::

::: exercise exr:conj-median {level=2}
Chứng minh @prop:conj-posterior-median. (Với $a < c$, so sánh $|\theta - c| - |\theta - a|$ với $c - a$ trên ba phần $\theta \le a$, $a < \theta < c$ và $\theta \ge c$.)
:::

::: exercise exr:conj-jeffreys-poisson {level=2}
Với mô hình Poisson, $I(\lambda) = \frac1\lambda$. Hãy tìm tiên nghiệm Jeffreys và hậu nghiệm sau các số đếm $x_1, \dots, x_n$ với tổng $s$. Chứng minh rằng hậu nghiệm chính quy với mọi $s$, khác với hậu nghiệm của @pit:conj-improper-posterior.
:::

::: exercise exr:conj-bus-predictive {level=2}
Cho các thời gian chờ có phân phối $\operatorname{Exp}(\lambda)$ và cho hậu nghiệm của $\lambda$ là $\operatorname{Gamma}(a, b)$, như trong @ex:conj-bus.

1. Chứng minh rằng mật độ dự báo của thời gian chờ tiếp theo là $\frac{a b^a}{(b + t)^{a+1}}$ với $t > 0$.
2. Chứng minh rằng kỳ vọng của nó là $\frac{b}{a - 1}$ với $a > 1$.
3. Với hậu nghiệm $\operatorname{Gamma}(12, 105)$ của Lan, hãy so sánh kỳ vọng này với $\frac{1}{E(\lambda \mid x)}$ và với khoảng thời gian trung bình của mẫu là $8.5$ phút.
:::

::: exercise exr:conj-expfam {level=3}
1. Chứng minh @thm:conj-expfam-conjugate.
2. Với mô hình Bernoulli với $\eta = \ln\frac{p}{1-p}$ và $A(\eta) = \ln(1 + e^\eta)$, hãy đổi biến từ $\eta$ sang $p$ trong tiên nghiệm $\pi(\eta \mid \nu, n_0)$, và chứng minh rằng $p \sim \operatorname{Beta}(\nu, n_0 - \nu)$. Với những $(\nu, n_0)$ nào thì tiên nghiệm này chính quy?
:::

::: exercise exr:conj-normal-gamma-proof {level=3}
Chứng minh phần 1 của @thm:conj-normal-gamma. (Dùng $\kappa_0(\mu - \mu_0)^2 + n(\mu - \bar x)^2 = \kappa_n(\mu - \mu_n)^2 + \frac{\kappa_0 n}{\kappa_n}(\bar x - \mu_0)^2$.)
:::

::: exercise exr:conj-concentration {level=3}
Hãy phát biểu và chứng minh kết quả tương tự @prop:conj-concentration cho dữ liệu Poisson($\lambda_0$) và một tiên nghiệm $\operatorname{Gamma}(a, b)$.
:::

::: exercise exr:conj-flat-logit {level=3}
1. Cho $p \sim \operatorname{Unif}(0, 1)$. Chứng minh rằng $\eta = \ln\frac{p}{1-p}$ có mật độ $\frac{e^\eta}{(1 + e^\eta)^2}$ trên $\mathbb{R}$. Tiên nghiệm này có phẳng không?
2. Cho $p \sim \operatorname{Beta}(\frac12, \frac12)$. Hãy tìm mật độ của $\eta$, và kiểm tra @prop:conj-jeffreys-invariant với $I(\eta) = \frac{e^\eta}{(1 + e^\eta)^2}$.
:::

::: exercise exr:conj-unbiased-bayes {level=3}
Cho $\delta(X) = E(\theta \mid X)$ với $E\theta^2 < \infty$, và giả sử $\delta$ không chệch: $E(\delta(X) \mid \theta) = \theta$. Hãy tính $E(\delta(X)\theta)$ theo hai cách, bằng quy tắc tháp với điều kiện theo $X$ và theo $\theta$, và chứng minh rằng rủi ro Bayes $E(\delta(X) - \theta)^2$ bằng 0.
:::

::: exercise exr:conj-bayes-essay {level=4 source=bayes1763}
Trong tiểu luận của Bayes, một quả bóng $W$ được ném lên một mặt bàn phẳng, và vị trí $p$ của nó dọc theo một cạnh có phân phối đều trên $[0, 1]$. Sau đó một quả bóng thứ hai được ném $n$ lần, và mỗi lần ném rơi vào bên trái $W$ với xác suất $p$, độc lập với nhau.

1. Gọi $K$ là số lần ném rơi vào bên trái. Chứng minh rằng $P(K = k) = \frac{1}{n+1}$ với $k = 0, \dots, n$.
2. Chứng minh rằng, khi biết $K = k$, vị trí $p$ có phân phối $\operatorname{Beta}(k + 1, n - k + 1)$.
3. Bayes lập luận theo chiều ngược lại: nếu, trước mọi lần ném, mọi giá trị $k$ đều có khả năng như nhau, thì tiên nghiệm đều là tiên nghiệm đúng. Chứng minh rằng một tiên nghiệm với $P(K = k) = \frac{1}{n+1}$ với mọi $n$ và $k$ có mọi mômen bằng các mômen của phân phối đều, và kết luận rằng nó là phân phối đều.
:::

::: exercise exr:conj-jeffreys-essay {level=4 source=jeffreys1946}
Bài báo của Jeffreys mở rộng quy tắc cho nhiều tham số với $\pi(\theta) \propto \sqrt{\det I(\theta)}$.

1. Với $\operatorname{N}(\mu, \sigma^2)$ khi cả hai tham số đều chưa biết, chứng minh rằng $\det I(\mu, \sigma) = \frac{2}{\sigma^4}$, nên quy tắc cho $\pi(\mu, \sigma) \propto \frac{1}{\sigma^2}$.
2. Chứng minh rằng tiên nghiệm này cho $\frac{\mu - \bar x}{\sqrt{q}/n} \sim t(n)$, với $q = \sum_i(x_i - \bar x)^2$. Hãy so sánh khoảng thu được với khoảng $t$ mà tiên nghiệm $\frac1\sigma$ cho trong @cor:conj-flat-t.
:::

::: exercise exr:conj-lindley {level=4 source=lindley1957}
Trong bối cảnh của @ex:conj-lindley, cho $k = \frac n2 + \frac z2 \sqrt n$ với một $z$ cố định.

1. Dùng xấp xỉ chuẩn của xác suất nhị thức $\binom nk 2^{-n}$ để chứng minh rằng $B_{01} \approx \sqrt{\frac{2n}{\pi}} e^{-z^2/2}$.
2. Với $z = 1.96$, hãy tìm $n$ mà tại đó $B_{01} \approx 1$. Hãy giải thích khẳng định rằng một giá trị p cố định mang ít bằng chứng hơn trong một mẫu lớn hơn.
:::

::: exercise exr:conj-compute-hpd {level=3 compute=true}
(Tính trên máy)

1. Cho $\pi$ là một mật độ liên tục, và cho $C = \{\theta : \pi(\theta) \ge c\}$ có xác suất $1 - \alpha$. Chứng minh rằng mọi tập $D$ với $P(\theta \in D) \ge 1 - \alpha$ có độ dài ít nhất bằng độ dài của $C$. (So sánh $\pi$ trên $C \setminus D$ và trên $D \setminus C$.)
2. Hãy lập trình @alg:conj-hpd. Tìm các khoảng HPD 90% và 95% của $\operatorname{Beta}(3, 11)$ và của $\operatorname{Gamma}(124, 202)$, và so sánh chúng với các khoảng đuôi bằng nhau. Kiểm tra rằng mật độ tại hai đầu mút bằng nhau.
:::

## Cùng trao đổi

- Hai bác sĩ với hai tiên nghiệm khác nhau cùng xem một thử nghiệm. Khi nào các hậu nghiệm của họ nên khớp nhau, và họ nên báo cáo gì khi chúng không khớp?
- Một khoảng tin cậy Bayes và một khoảng tin cậy cho cùng các con số với dữ liệu giấc ngủ. Việc một bài báo dùng cách đọc nào có quan trọng không?
- Một cơ quan quản lý có nên chấp nhận một thử nghiệm thuốc được phân tích với một tiên nghiệm có thông tin không?
