---
title: "Dự báo"
source: content/P2-statistics/07-bayesian-inference/06-conj-predictive.md
source_hash: "9f1e732f"
translator: agent
reviewed_by: ""
---

Ta thường quan tâm đến các quan sát tiếp theo hơn là đến $\theta$. Minh muốn biết bao nhiêu trong 10 hạt tiếp theo của anh sẽ nảy mầm. Khi biết $\theta$, mô hình trả lời được câu hỏi này. Vì $\theta$ là bất định, ta lấy trung bình mô hình theo hậu nghiệm.

::: definition def:conj-predictive (Phân phối dự báo hậu nghiệm)
Cho $Y$ là một quan sát mới, độc lập với $X$ khi biết $\theta$, với hàm khối xác suất hoặc hàm mật độ $g(y \mid \theta)$. **Phân phối dự báo hậu nghiệm** của $Y$ có hàm khối xác suất hoặc hàm mật độ
$$ p(y \mid x) = \int_\Theta g(y \mid \theta) \, \pi(\theta \mid x) \, d\theta . $$
:::

::: lean def:conj-predictive
:::

Đây là phân phối của $Y$ khi biết $X = x$ dưới phân phối đồng thời của $(\theta, X, Y)$. Quy tắc kế tiếp (@prop:conj-rule-of-succession) là trường hợp một phép thử Bernoulli.

::: proposition prop:conj-beta-binomial-predictive (Phân phối beta-nhị thức)
Cho hậu nghiệm là $\operatorname{Beta}(a, b)$, và cho $Y$ khi biết $p$ có phân phối $\operatorname{Bin}(m, p)$. Khi đó với $j = 0, \dots, m$,
$$ P(Y = j \mid x) = \binom{m}{j} \frac{\mathrm{B}(a + j, b + m - j)}{\mathrm{B}(a, b)} . $$
Đây là **phân phối beta-nhị thức** $\operatorname{BetaBin}(m, a, b)$. Kỳ vọng của nó là $\frac{ma}{a+b}$, và phương sai của nó là $m \frac{ab}{(a+b)^2} \frac{a + b + m}{a + b + 1}$.
:::

::: proof
Theo định nghĩa,
$$ P(Y = j \mid x) = \int_0^1 \binom mj p^j (1-p)^{m-j} \frac{p^{a-1}(1-p)^{b-1}}{\mathrm{B}(a, b)} \, dp = \binom mj \frac{\mathrm{B}(a + j, b + m - j)}{\mathrm{B}(a, b)} , $$
vì tích phân của $p^{a+j-1}(1-p)^{b+m-j-1}$ là $\mathrm{B}(a + j, b + m - j)$. Khi biết $p$, $Y$ có kỳ vọng $mp$ và phương sai $mp(1-p)$. Theo quy tắc tháp, $E(Y \mid x) = m E(p \mid x) = \frac{ma}{a+b}$. Theo công thức phương sai toàn phần, $\operatorname{Var}(Y \mid x) = m E(p(1-p) \mid x) + m^2 \operatorname{Var}(p \mid x)$. Với $E(p(1-p)) = \frac{ab}{(a+b)(a+b+1)}$ và $\operatorname{Var} p = \frac{ab}{(a+b)^2(a+b+1)}$, đây là phương sai đã nêu.
:::

::: lean prop:conj-beta-binomial-predictive
:::

So với một phân phối nhị thức với $p = \frac{a}{a+b}$, phương sai có thêm thừa số $\frac{a+b+m}{a+b+1} > 1$. Độ phân tán thêm này đến từ sự bất định về $p$. Khi $a + b \to \infty$ với kỳ vọng cố định, thừa số này dần về 1, và phân phối dự báo dần về phân phối nhị thức.

::: example ex:conj-next-seeds (Mười hạt tiếp theo)
Với hậu nghiệm $\operatorname{Beta}(16, 8)$, số hạt nảy mầm $Y$ trong 10 hạt mới có phân phối $\operatorname{BetaBin}(10, 16, 8)$. Kỳ vọng của nó là $6.67$ và phương sai của nó là $3.02$. Phân phối nhị thức $\operatorname{Bin}(10, 0.7)$ tại giá trị ước lượng hợp lý cực đại có phương sai $2.10$. Xác suất để ít nhất 8 hạt nảy mầm là $0.339$ dưới phân phối dự báo và $0.383$ dưới phân phối nhị thức. Phân phối dự báo đặt nhiều khối lượng xác suất hơn vào cả hai đuôi (@fig:conj-predictive).
:::

::: figure fig:conj-predictive {fig=p2-conj-predictive width=0.8}
Số hạt nảy mầm trong 10 hạt mới. Các cột đậm: phân phối dự báo $\operatorname{BetaBin}(10, 16, 8)$. Các cột nhạt: phân phối nhị thức $\operatorname{Bin}(10, 0.7)$ thế giá trị ước lượng vào. Phân phối dự báo rộng hơn, với nhiều khối lượng xác suất hơn tại 0 đến 4 và ít hơn tại 7 và 8.
:::

## Dự báo trong mô hình chuẩn

Trong @thm:conj-normal-normal, cho giá trị mới là $Y = \mu + \varepsilon$, với $\varepsilon \sim \operatorname{N}(0, \sigma^2)$ độc lập với $\mu$ và với dữ liệu. Khi biết dữ liệu, $\mu \sim \operatorname{N}(\mu_n, \tau_n^2)$, và tổng của hai biến chuẩn độc lập là một biến chuẩn. Vậy
$$ Y \mid x \sim \operatorname{N}(\mu_n, \, \sigma^2 + \tau_n^2) . $$
Hai phương sai cộng lại: $\sigma^2$ cho nhiễu của giá trị mới, và $\tau_n^2$ cho sự bất định về $\mu$. Với bao gạo tiếp theo của Ana (@ex:conj-rice), độ lệch chuẩn dự báo là $\sqrt{16 + 1.485} = 4.18$ g, và $1003.51 \pm 8.20$ g chứa bao tiếp theo với xác suất 0.95. Đây là một [[prediction-interval|khoảng dự báo]] Bayes. Khi $n \to \infty$, $\tau_n^2 \to 0$, và khoảng này dần về $\mu \pm 1.96\sigma$.

## Dự báo trong mô hình mũ

Với các chuyến xe buýt của Lan (@ex:conj-bus), cho $Y$ là khoảng thời gian tiếp theo. Khi biết $\lambda$, $P(Y > t \mid \lambda) = e^{-\lambda t}$. Lấy trung bình theo hậu nghiệm $\operatorname{Gamma}(a, b)$:
$$ P(Y > t \mid x) = \int_0^\infty e^{-\lambda t} \frac{b^a}{\Gamma(a)} \lambda^{a-1} e^{-b\lambda} \, d\lambda = \Big(\frac{b}{b + t}\Big)^a . $$
Với $a = 12$ và $b = 105$, xác suất phải chờ lâu hơn 15 phút là $\big(\frac{105}{120}\big)^{12} = 0.201$. Phân phối thế giá trị ước lượng vào $\operatorname{Exp}(0.118)$ cho $e^{-15 \cdot 10/85} = 0.171$. Đuôi dự báo nặng hơn, như với các hạt giống: sự bất định về $\lambda$ làm cho những lần chờ lâu dễ xảy ra hơn (@fig:conj-bus). Đuôi giảm như một lũy thừa của $t$ chứ không như một hàm mũ, nên phân phối thế vào đánh giá thấp nhất những lần chờ lâu.

::: figure fig:conj-bus {fig=p2-conj-bus width=0.8}
Xác suất $P(Y > t)$ để chờ chuyến xe buýt tiếp theo của Lan lâu hơn $t$ phút, trên thang lôgarit. Phân phối dự báo $\big(\frac{105}{105 + t}\big)^{12}$ (nét liền) cong tách khỏi phân phối thế vào $e^{-10t/85}$ (nét đứt), một đường thẳng. Tại $t = 15$, hai xác suất là $0.201$ và $0.171$; tại $t = 60$, chúng là $0.0044$ và $0.0009$.
:::

## Kiểm tra một mô hình bằng các dự báo của nó

Phân phối dự báo cũng kiểm tra mô hình. Nếu dữ liệu trông không giống dữ liệu điển hình từ phân phối dự báo, thì mô hình hoặc tiên nghiệm đáng ngờ. Với những cú ngựa đá, cùng phép tính như trong @prop:conj-beta-binomial-predictive, với tích phân gamma, cho phân phối dự báo của số ca tử vong trong một quân đoàn-năm: $P(Y = j \mid x) = \frac{\Gamma(a + j)}{\Gamma(a) \, j!} \big(\frac{b}{b+1}\big)^a \big(\frac{1}{b+1}\big)^j$ với $a = 124$ và $b = 202$, một phân phối nhị thức âm. Dưới hậu nghiệm $\operatorname{Gamma}(124, 202)$, 200 quân đoàn-năm sẽ cho trung bình các số quân đoàn-năm có $j$ ca tử vong như sau:

| $j$ | 0 | 1 | 2 | 3 | 4 | 5 trở lên |
| --- | --- | --- | --- | --- | --- | --- |
| quan sát | 109 | 65 | 22 | 3 | 1 | 0 |
| dự báo | 108.4 | 66.2 | 20.4 | 4.2 | 0.7 | 0.1 |

Hai hàng khớp nhau sát, và mô hình Poisson vượt qua phép kiểm tra này. Một [[goodness-of-fit-test|kiểm định độ phù hợp]] cho độ chênh lệch là chủ đề của @sec:hyt-chi-squared. Lưu ý rằng cùng một dữ liệu đã được dùng để khớp và để kiểm tra, nên phép kiểm tra này nhẹ: nó phát hiện sự không khớp thô, chứ không phát hiện những sai lệch nhỏ.

::: check chk:conj-predictive
1. Xác suất dự báo để cả 10 hạt tiếp theo của Minh đều nảy mầm là bao nhiêu? Hãy so sánh nó với $0.7^{10}$.
2. Vì sao phương sai dự báo trong mô hình chuẩn lớn hơn $\sigma^2$?
:::
