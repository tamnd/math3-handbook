---
title: "Mẫu lớn và hệ số Bayes"
source: content/P2-statistics/07-bayesian-inference/09-conj-large-samples.md
source_hash: "d6572597"
translator: agent
reviewed_by: ""
---

Trong @ex:conj-sensitivity, ba tiên nghiệm cho hầu như cùng một hậu nghiệm sau 100 phép thử. Mục này chứng minh rằng hậu nghiệm tập trung tại giá trị thật, chỉ ra hình dạng chuẩn mà nó có được, rồi chuyển sang việc so sánh hai mô hình.

## Hậu nghiệm tập trung

::: proposition prop:conj-concentration (Sự tập trung trong mô hình beta-nhị thức)
Cho $X_1, X_2, \dots$ là các phép thử Bernoulli($p_0$) độc lập, đặt $K_n = X_1 + \dots + X_n$, và cho tiên nghiệm là $\operatorname{Beta}(a, b)$. Với mọi $\varepsilon > 0$, với xác suất 1,
$$ P(|p - p_0| > \varepsilon \mid K_n) \to 0 \quad \text{khi } n \to \infty . $$
:::

::: proof
Hậu nghiệm là $\operatorname{Beta}(a + K_n, b + n - K_n)$. Gọi $m_n$ và $v_n$ là kỳ vọng và phương sai của nó. Bất đẳng thức Chebyshev (@thm:chebyshev-inequality), áp dụng cho phân phối hậu nghiệm, cho
$$ P(|p - p_0| > \varepsilon \mid K_n) \le \frac{E((p - p_0)^2 \mid K_n)}{\varepsilon^2} = \frac{v_n + (m_n - p_0)^2}{\varepsilon^2} . $$
Một phân phối beta $\operatorname{Beta}(c, d)$ có phương sai $\frac{c}{c+d}\frac{d}{c+d}\frac{1}{c+d+1} \le \frac{1}{4(c + d + 1)}$, nên $v_n \le \frac{1}{4(a + b + n + 1)} \to 0$. Theo @prop:conj-posterior-mean-weights, $m_n = w_n \frac{K_n}{n} + (1 - w_n)\frac{a}{a+b}$ với $w_n \to 1$. Theo luật mạnh số lớn (@thm:strong-law), $\frac{K_n}{n} \to p_0$ với xác suất 1, nên $m_n \to p_0$. Vậy cận trên dần về 0.
:::

::: lean prop:conj-concentration
:::

Điều tương tự đúng cho một lớp rộng các mô hình và tiên nghiệm, miễn là tiên nghiệm gán khối lượng xác suất dương cho mọi lân cận của giá trị thật. @pit:conj-zero-prior cho thấy vì sao cần điều kiện đó.

## Hình dạng chuẩn

Hậu nghiệm không chỉ tập trung, nó còn trở nên chuẩn. Với tiên nghiệm đều, hậu nghiệm $\operatorname{Beta}(K_n + 1, n - K_n + 1)$ có kỳ vọng $\frac{K_n + 1}{n + 2}$ và một phương sai gần với $\frac{\hat p(1 - \hat p)}{n}$, trong đó $\hat p = \frac{K_n}{n}$. Đây là $\frac{1}{n I(\hat p)}$, với thông tin Fisher $I(p) = \frac{1}{p(1-p)}$. Vậy hậu nghiệm gần với $\operatorname{N}(\hat p, \frac{1}{n I(\hat p)})$ (@fig:conj-bvm). Đây là phân phối mà ước lượng hợp lý cực đại có khi mẫu lớn (@thm:mle-asymptotic-normal), với vai trò của $\hat p$ và $p$ đổi chỗ cho nhau.

::: figure fig:conj-bvm {fig=p2-conj-bvm width=0.8}
Hậu nghiệm của $p$ từ tiên nghiệm đều (nét liền) và phân phối chuẩn $\operatorname{N}(\hat p, \frac{\hat p(1-\hat p)}{n})$ (nét đứt). (a) 6 lần thành công trong 20 phép thử: hậu nghiệm $\operatorname{Beta}(7, 15)$ lệch phải. (b) 60 lần thành công trong 200 phép thử: hai đường cong gần như trùng nhau.
:::

Định lý Bernstein-von Mises làm cho điều này chính xác. Xét một mô hình trơn có tham số hữu hạn chiều và một tiên nghiệm có mật độ liên tục và dương tại giá trị thật $\theta_0$. Giả sử thêm rằng dữ liệu phân biệt được $\theta_0$ với các giá trị ở xa nó. Nghĩa là, với mỗi $\varepsilon > 0$ có các kiểm định $\theta_0$ đối với mọi $\theta$ thỏa mãn $|\theta - \theta_0| \ge \varepsilon$ mà hai xác suất sai lầm đều dần về 0 khi $n \to \infty$. Xác suất thứ hai phải dần về 0 đều theo $\theta$. Với các phép thử Bernoulli, kiểm định bác bỏ khi $|\hat p - p_0| \ge \frac{\varepsilon}{2}$ làm được điều này. Với các điều kiện này, hậu nghiệm và $\operatorname{N}(\hat\theta_n, \frac{1}{n I(\theta_0)})$ gần nhau theo biến phân toàn phần, với xác suất dần về 1. P7 chứng minh định lý này. Một hệ quả là khi mẫu lớn, một khoảng tin cậy Bayes gần với khoảng Wald của Chương 5, và vì thế có độ phủ gần với mức đã nêu.

## Hệ số Bayes

Để so sánh hai mô hình $M_0$ và $M_1$ cho cùng một dữ liệu, mỗi mô hình với tiên nghiệm riêng của nó, ta tính mật độ biên @eq:conj-marginal của dữ liệu dưới mỗi mô hình.

::: definition def:conj-bayes-factor (Hệ số Bayes)
Cho $m_0(x)$ và $m_1(x)$ là các mật độ biên của dữ liệu dưới các mô hình $M_0$ và $M_1$. **Hệ số Bayes** của $M_0$ so với $M_1$ là $B_{01}(x) = \frac{m_0(x)}{m_1(x)}$.
:::

::: lean def:conj-bayes-factor
:::

Nếu các mô hình có các xác suất tiên nghiệm $P(M_0)$ và $P(M_1)$, công thức Bayes cho
$$ \frac{P(M_0 \mid x)}{P(M_1 \mid x)} = B_{01}(x) \cdot \frac{P(M_0)}{P(M_1)} : $$
tỉ số odds hậu nghiệm bằng tỉ số odds tiên nghiệm nhân với hệ số Bayes. Vậy $B_{01}$ đo mức dữ liệu làm dịch chuyển tỉ số odds, bất kể tỉ số odds tiên nghiệm là bao nhiêu. Một giả thuyết điểm $\theta = \theta_0$ là mô hình $M_0$ với toàn bộ khối lượng tiên nghiệm đặt tại $\theta_0$, nên $m_0(x) = f(x \mid \theta_0)$. Theo ngôn ngữ của @sec:hyt-logic, $M_0$ là một [[null-hypothesis|giả thuyết không]], và $B_{01}$ đo bằng chứng ủng hộ nó, trong khi một kiểm định chỉ đo bằng chứng chống lại nó.

::: example ex:conj-bayes-factor-seeds (Tỉ lệ có bằng một nửa không?)
Với 14 hạt nảy mầm trong 20 hạt của Minh, so sánh $M_0: p = \frac12$ với $M_1: p \sim \operatorname{Unif}(0, 1)$. Khi đó $m_0 = \binom{20}{14} 2^{-20}$ và $m_1 = \int_0^1 \binom{20}{14} p^{14}(1-p)^6 \, dp = \frac{1}{21}$. Vậy $B_{01} = 21 \binom{20}{14} 2^{-20} = 0.78$. Với tỉ số odds tiên nghiệm bằng nhau, $P(M_0 \mid x) = \frac{0.78}{1.78} = 0.44$. Dữ liệu nghiêng về $M_1$, nhưng chỉ một chút.
:::

## Nghịch lý Lindley

Một hệ số Bayes và một [[p-value|giá trị p]] có thể mâu thuẫn gay gắt với nhau. Lindley mô tả hiệu ứng này năm 1957 [@lindley1957].

::: example ex:conj-lindley (Nhiều phép thử, một hiệu ứng nhỏ)
Trong $n = 10\,000$ phép thử có $k = 5100$ lần thành công. Thống kê $z = \frac{k - n/2}{\sqrt{n}/2} = 2.0$ cho giá trị p hai phía $0.046$, nên một kiểm định ở [[significance-level|mức]] 5% bác bỏ $p = \frac12$. Với tiên nghiệm đều dưới $M_1$, phép tính của @ex:conj-bayes-factor-seeds cho
$$ B_{01} = (n + 1)\binom{n}{k}2^{-n} = 10.8 . $$
Dữ liệu nghiêng về $p = \frac12$ với hệ số 10.8.
:::

Nghịch lý này có một nguyên nhân đơn giản. Dưới $M_1$, tiên nghiệm đều trải khối lượng của nó trên $[0, 1]$, và phần lớn khối lượng đó nằm trên những giá trị như $0.3$ hay $0.8$ mà dữ liệu đã loại trừ. Điểm $\frac12$ dự báo dữ liệu tốt hơn mức trung bình này. Theo công thức Stirling, $B_{01} \approx \sqrt{\frac{2n}{\pi}} e^{-z^2/2}$ với $z$ cố định. Vậy với một giá trị p cố định, $B_{01}$ tăng như $\sqrt n$, và một mẫu đủ lớn làm cho mọi giá trị p cố định đều ủng hộ $M_0$.

::: pitfall pit:conj-bayes-factor-prior (Một hệ số Bayes phụ thuộc vào tiên nghiệm)
Một hậu nghiệm với tiên nghiệm phẳng thường gần với hàm hợp lý, và tiên nghiệm ít quan trọng. Một hệ số Bayes thì khác: $m_1(x)$ là một trung bình của hàm hợp lý theo tiên nghiệm, và một tiên nghiệm rộng hơn làm nó nhỏ đi. Một tiên nghiệm phi chính quy dưới $M_1$ làm cho $B_{01}$ phụ thuộc vào một hằng số tùy ý, và không thể dùng nó.
:::

::: check chk:conj-large-samples
1. Trong chứng minh của @prop:conj-concentration, sự kiện nào cần đến luật mạnh, và sự kiện nào chỉ cần đại số?
2. Dưới $M_1$ của @ex:conj-bayes-factor-seeds, vì sao $m_1(x) = \frac{1}{21}$ với mọi $k$?
:::
