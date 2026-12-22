---
title: "Công thức Bayes cho một tham số"
source: content/P2-statistics/07-bayesian-inference/01-conj-posterior.md
source_hash: "d9a632be"
translator: agent
reviewed_by: ""
---

Trong các chương trước, tham số $\theta$ là một số cố định chưa biết, và chỉ dữ liệu là ngẫu nhiên. Suy luận Bayes gán cho cả $\theta$ một phân phối. Phân phối này mô tả những gì ta biết về $\theta$, và dữ liệu làm nó thay đổi.

::: definition def:conj-prior (Phân phối tiên nghiệm)
Cho $\{f(x \mid \theta) : \theta \in \Theta\}$ là một mô hình với các hàm khối xác suất hoặc hàm mật độ. Một **phân phối tiên nghiệm** là một phân phối trên $\Theta$ với hàm khối xác suất hoặc hàm mật độ $\pi(\theta)$. Cặp gồm tiên nghiệm và mô hình xác định một phân phối đồng thời của $(\theta, X)$ với mật độ $\pi(\theta) f(x \mid \theta)$.
:::

::: lean def:conj-prior
:::

Ta viết $f(x \mid \theta)$ thay cho $f(x; \theta)$, vì giờ đây mô hình là [[conditional-density|mật độ có điều kiện]] của $X$ khi biết $\theta$. Với một mẫu $x = (x_1, \dots, x_n)$, $f(x \mid \theta) = \prod_i f(x_i \mid \theta)$ là hàm hợp lý $L_n(\theta)$ của @def:mle-likelihood. Phân phối biên của $X$ có mật độ
$$ m(x) = \int_\Theta \pi(\theta) f(x \mid \theta) \, d\theta , $$ {#eq:conj-marginal}
với một tổng thay cho tích phân khi $\Theta$ đếm được.

::: definition def:conj-posterior (Phân phối hậu nghiệm)
**Phân phối hậu nghiệm** là phân phối có điều kiện của $\theta$ khi biết $X = x$. Khi $m(x) > 0$, mật độ của nó là
$$ \pi(\theta \mid x) = \frac{\pi(\theta) f(x \mid \theta)}{m(x)} . $$ {#eq:conj-posterior}
:::

::: lean def:conj-posterior
:::

Khi $\Theta$ hữu hạn, @eq:conj-posterior là công thức Bayes (@thm:bayes) với các biến cố $\{\theta = \theta_j\}$ là các nguyên nhân và $\{X = x\}$ là kết quả. Với các mật độ, nó là định nghĩa của mật độ có điều kiện trong @def:conditional-density. Mẫu số $m(x)$ không phụ thuộc vào $\theta$. Vì vậy ta thường viết
$$ \pi(\theta \mid x) \propto \pi(\theta) \, L(\theta) : $$ {#eq:conj-proportional}
hậu nghiệm tỉ lệ với tiên nghiệm nhân với hàm hợp lý. Để tìm hậu nghiệm, ta nhân, rồi chia cho tích phân. Mọi thừa số của hàm hợp lý không chứa $\theta$ đều bị giản ước. Vì vậy hai hàm hợp lý tỉ lệ với nhau cho cùng một hậu nghiệm.

::: example ex:conj-grid (Một hậu nghiệm trên lưới)
Trong 20 hạt của Minh, 14 hạt nảy mầm. Giả sử $p$ chỉ có thể nhận 11 giá trị $0, 0.1, \dots, 1$, mỗi giá trị với xác suất tiên nghiệm $\frac{1}{11}$. Hàm hợp lý là $\binom{20}{14} p^{14}(1-p)^6$, và hệ số nhị thức bị giản ước. Hậu nghiệm là $\frac{p^{14}(1-p)^6}{\sum_j p_j^{14}(1-p_j)^6}$:

| $p$ | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\pi(p \mid x)$ | 0.0005 | 0.0102 | 0.0776 | 0.2613 | 0.4026 | 0.2292 | 0.0186 |

Bốn giá trị còn lại có xác suất hậu nghiệm dưới $10^{-4}$, và $p = 0$ cùng $p = 1$ có xác suất 0. Xác suất hậu nghiệm của $p \ge 0.6$ là $0.912$. @fig:conj-grid cho thấy các cột.
:::

::: figure fig:conj-grid {fig=p2-conj-grid width=0.8}
Hậu nghiệm trên lưới $p = 0, 0.1, \dots, 1$ sau khi 14 trong 20 hạt nảy mầm, từ một tiên nghiệm phẳng trên lưới (các cột nhạt, chiều cao $\frac{1}{11}$). Hậu nghiệm (các cột đậm) có mốt tại 0.7. Đường cong là mật độ hậu nghiệm $\operatorname{Beta}(15, 7)$ ứng với một tiên nghiệm phẳng trên cả $[0, 1]$, nhân với bước lưới 0.1.
:::

Một lưới dùng được cho một hoặc hai tham số. Với một lưới mịn, nó xấp xỉ được mọi hậu nghiệm, và nó không cần công thức nào. Chi phí của nó tăng theo hàm mũ của số chiều, nên với nhiều tham số các tập sau dùng các phương pháp Monte Carlo. Chương này tìm các tiên nghiệm làm cho tích phân $m(x)$ tính được tường minh.

Bài toán đầu tiên thuộc loại này nằm trong một tiểu luận của Thomas Bayes, mà Richard Price gửi đến Hội Hoàng gia sau khi Bayes mất [@bayes1763]. Một quả bóng được ném ngẫu nhiên lên một mặt bàn phẳng, và vị trí của nó dọc theo một cạnh có phân phối đều. Sau đó một quả bóng thứ hai được ném $n$ lần, và ta đếm số lần nó dừng ở bên trái quả thứ nhất. Bayes tìm xác suất để vị trí của quả bóng thứ nhất nằm giữa hai giới hạn cho trước. Cách bố trí vật lý biến tiên nghiệm đều của ông thành một sự kiện của thí nghiệm, chứ không phải một giả định. Laplace tìm ra cùng loại kết quả năm 1774, mà không biết đến công trình của Bayes, và ông lấy tiên nghiệm đều làm một nguyên lý [@laplace1774; @stigler1986, Chapter 3].

::: pitfall pit:conj-zero-prior (Một tiên nghiệm bằng 0 là vĩnh viễn)
Nếu $\pi(\theta_0) = 0$, thì $\pi(\theta_0 \mid x) = 0$ với mọi dữ liệu, theo @eq:conj-proportional. Không bằng chứng nào có thể dịch chuyển một giá trị mà tiên nghiệm đã loại trừ. Trong @ex:conj-grid, giá trị $p = 0.73$ hoàn toàn không có xác suất. Hãy gán một tiên nghiệm dương cho mọi giá trị mà bạn không biết chắc là không thể xảy ra.
:::

::: check chk:conj-posterior
1. Trong @ex:conj-grid, vì sao ta có thể bỏ thừa số $\binom{20}{14}$?
2. Một xét nghiệm bệnh có độ nhạy 0.9 và tỉ lệ dương tính giả 0.05, và tỉ lệ mắc bệnh là 0.01. Hãy coi trạng thái $\theta \in \{0, 1\}$ là tham số. Tìm xác suất hậu nghiệm của việc mắc bệnh sau một kết quả dương tính.
:::
