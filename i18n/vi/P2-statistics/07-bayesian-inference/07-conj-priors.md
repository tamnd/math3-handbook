---
title: "Chọn tiên nghiệm"
source: content/P2-statistics/07-bayesian-inference/07-conj-priors.md
source_hash: "367ca968"
translator: agent
reviewed_by: ""
---

Hậu nghiệm phụ thuộc vào tiên nghiệm, và hai nhà phân tích với hai tiên nghiệm khác nhau đi đến những kết luận khác nhau từ cùng một dữ liệu. Mục này bàn về nguồn gốc của các tiên nghiệm, về những tiên nghiệm hoàn toàn không phải là phân phối, và về một quy tắc không phụ thuộc vào cách ta viết tham số.

## Tiên nghiệm có thông tin và tiên nghiệm phẳng

Một tiên nghiệm có thông tin tóm tắt hiểu biết có từ trước: các thí nghiệm trước đó với cùng giống hạt, thông số kỹ thuật của một máy đóng bao, hay ý kiến của một chuyên gia. Một tiên nghiệm liên hợp làm việc này trở nên dễ dàng, vì các tham số của nó đóng vai trò dữ liệu trước đó. Tiên nghiệm $\operatorname{Beta}(2, 2)$ của Minh có giá trị bằng 4 hạt. Nếu 200 hạt trước đó của một giống tương tự có tỉ lệ nảy mầm gần 0.6, thì tiên nghiệm $\operatorname{Beta}(60, 40)$ sẽ biểu diễn chúng, với trọng lượng 100 hạt sau khi đã giảm bớt vì sự khác biệt giữa hai giống.

Khi biết ít, một tiên nghiệm phẳng có vẻ tự nhiên. Với $p \in [0, 1]$, đó là $\operatorname{Beta}(1, 1)$. Với một tham số có miền giá trị không bị chặn, chẳng hạn một kỳ vọng của phân phối chuẩn, một tiên nghiệm phẳng không phải là một phân phối.

::: definition def:conj-improper (Tiên nghiệm phi chính quy)
Một **tiên nghiệm phi chính quy** là một hàm $\pi(\theta) \ge 0$ với $\int_\Theta \pi(\theta) \, d\theta = \infty$. Nếu $\int_\Theta \pi(\theta) f(x \mid \theta) \, d\theta < \infty$, thì hậu nghiệm $\pi(\theta \mid x) \propto \pi(\theta) f(x \mid \theta)$ là một phân phối chính quy, và ta dùng nó như trong @def:conj-posterior.
:::

::: lean def:conj-improper
:::

::: example ex:conj-flat-normal (Một tiên nghiệm phẳng cho kỳ vọng của phân phối chuẩn)
Trong @thm:conj-normal-normal, đặt $\pi(\mu) = 1$ trên $\mathbb{R}$. Hậu nghiệm tỉ lệ với $\exp\big(-\frac{n(\mu - \bar x)^2}{2\sigma^2}\big)$, nên $\mu \mid x \sim \operatorname{N}(\bar x, \frac{\sigma^2}{n})$. Đây là giới hạn của định lý khi $\tau_0 \to \infty$. Khoảng tin cậy Bayes 95% $\bar x \pm 1.96 \frac{\sigma}{\sqrt n}$ chính là khoảng tin cậy cho kỳ vọng của phân phối chuẩn khi đã biết $\sigma$.
:::

Một tiên nghiệm phi chính quy chỉ an toàn khi hậu nghiệm là chính quy, và điều này phải được kiểm tra cho từng mô hình và từng bộ dữ liệu.

::: pitfall pit:conj-improper-posterior (Một hậu nghiệm phi chính quy)
Với các số đếm Poisson và tiên nghiệm $\pi(\lambda) = \frac1\lambda$ trên $(0, \infty)$, hậu nghiệm tỉ lệ với $\lambda^{s-1}e^{-n\lambda}$. Với $s \ge 1$, đây là $\operatorname{Gamma}(s, n)$. Với $s = 0$, khi không thấy biến cố nào, tích phân của $\lambda^{-1}e^{-n\lambda}$ phân kỳ tại 0, và không có hậu nghiệm nào. Một chương trình lấy mẫu từ một “hậu nghiệm” như vậy vẫn in ra các con số, và chúng không có ý nghĩa gì.
:::

## Phẳng theo tham số nào?

Một tiên nghiệm phẳng theo $p$ không phẳng theo lôgarit tỉ số odds $\eta = \ln\frac{p}{1-p}$. Nếu $p \sim \operatorname{Unif}(0, 1)$, thì $\eta$ có mật độ logistic $\frac{e^\eta}{(1 + e^\eta)^2}$, mật độ này có một đỉnh tại 0 (@exr:conj-flat-logit). Vậy “phẳng” không phải là một tính chất của hiểu biết của ta. Nó phụ thuộc vào tham số mà ta đã chọn để viết ra. Jeffreys đề xuất một quy tắc cho cùng một câu trả lời theo mọi tham số [@jeffreys1946].

::: definition def:conj-jeffreys (Tiên nghiệm Jeffreys)
Với một mô hình có một tham số thực và thông tin Fisher $I(\theta)$ của @def:mle-fisher-information, **tiên nghiệm Jeffreys** là $\pi_J(\theta) \propto \sqrt{I(\theta)}$.
:::

::: lean def:conj-jeffreys
:::

::: proposition prop:conj-jeffreys-invariant (Tính bất biến của tiên nghiệm Jeffreys)
Cho $\phi = g(\theta)$ với $g$ trơn và đơn điệu ngặt, với $g' \ne 0$. Tiên nghiệm Jeffreys tính theo tham số $\phi$ là phân phối của $g(\theta)$ khi $\theta$ có tiên nghiệm Jeffreys tính theo $\theta$.
:::

::: proof
Viết $\theta = h(\phi)$ với $h = g^{-1}$. Hàm log hợp lý theo $\phi$ là $\ell(h(\phi))$, nên hàm điểm của nó là $\ell'(h(\phi)) h'(\phi)$. Thông tin là phương sai của hàm điểm, nên $I_\phi(\phi) = I_\theta(h(\phi)) h'(\phi)^2$, và
$$ \sqrt{I_\phi(\phi)} = \sqrt{I_\theta(h(\phi))} \, |h'(\phi)| . $$
Vế phải là mật độ của $\phi = g(\theta)$ khi $\theta$ có mật độ $\sqrt{I_\theta}$, theo công thức đổi biến cho mật độ. Cả hai vế có thể phi chính quy; khi đó đẳng thức đúng như một đẳng thức giữa các hàm.
:::

::: lean prop:conj-jeffreys-invariant
:::

::: example ex:conj-jeffreys-cases (Ba tiên nghiệm Jeffreys)
1. Bernoulli. $I(p) = \frac{1}{p(1-p)}$, nên $\pi_J(p) \propto p^{-1/2}(1-p)^{-1/2}$. Đây là phân phối chính quy $\operatorname{Beta}(\frac12, \frac12)$, và sau $k$ lần thành công trong $n$ phép thử, hậu nghiệm là $\operatorname{Beta}(k + \frac12, n - k + \frac12)$ (@fig:conj-jeffreys).
2. Kỳ vọng của phân phối chuẩn khi đã biết $\sigma$. $I(\mu) = \frac{1}{\sigma^2}$ là hằng số, nên $\pi_J$ là tiên nghiệm phẳng của @ex:conj-flat-normal.
3. Độ lệch chuẩn của phân phối chuẩn khi đã biết kỳ vọng. $I(\sigma) = \frac{2}{\sigma^2}$, nên $\pi_J(\sigma) \propto \frac{1}{\sigma}$, một tiên nghiệm phi chính quy phẳng theo $\ln \sigma$.
:::

::: figure fig:conj-jeffreys {fig=p2-conj-jeffreys width=0.8}
Tiên nghiệm Jeffreys $\operatorname{Beta}(\frac12, \frac12)$ (nét liền) bên cạnh tiên nghiệm đều (nét đứt). Tiên nghiệm Jeffreys đặt nhiều trọng lượng hơn ở gần 0 và 1, nơi một vài phép thử cho ta biết nhiều nhất về $p$, vì thông tin Fisher $\frac{1}{p(1-p)}$ lớn nhất ở đó.
:::

Khoảng đuôi bằng nhau từ hậu nghiệm Jeffreys là một khoảng tốt theo quan điểm tần suất cho một tỉ lệ nhị thức. Với 14 trong 20, nó là $[0.483, 0.864]$, gần khoảng $[0.478, 0.854]$ từ tiên nghiệm đều và ngắn hơn khoảng Clopper-Pearson $[0.457, 0.881]$ của @sec:conj-summaries. Với nhiều tham số, Jeffreys dùng $\sqrt{\det I(\theta)}$. Quy tắc này có những vấn đề riêng của nó, và các tập sau bàn về các tiên nghiệm tham chiếu.

## Độ nhạy với tiên nghiệm

Một phân tích cẩn thận lặp lại phép tính với vài tiên nghiệm hợp lý. Nếu các kết luận khớp nhau, tiên nghiệm không quan trọng. Nếu chúng không khớp, dữ liệu quá ít để giải quyết câu hỏi, và báo cáo nên nói rõ điều đó.

::: example ex:conj-sensitivity (Ba tiên nghiệm, hai cỡ mẫu)
Lấy các tiên nghiệm $\operatorname{Beta}(1, 1)$, $\operatorname{Beta}(\frac12, \frac12)$ và $\operatorname{Beta}(10, 10)$. Với 4 lần thành công trong 5 phép thử, các kỳ vọng hậu nghiệm là $0.714$, $0.750$ và $0.560$, và các khoảng 95% là $[0.36, 0.96]$, $[0.37, 0.98]$ và $[0.37, 0.74]$. Với 70 lần thành công trong 100, các kỳ vọng là $0.696$, $0.698$ và $0.667$, và các khoảng là $[0.60, 0.78]$, $[0.61, 0.78]$ và $[0.58, 0.75]$ (@fig:conj-priors). Dữ liệu của 100 phép thử lấn át tiên nghiệm; dữ liệu của 5 phép thử thì không.
:::

::: figure fig:conj-priors {fig=p2-conj-priors width=0.8}
Các hậu nghiệm từ ba tiên nghiệm: đều (nét liền), Jeffreys (nét đứt) và $\operatorname{Beta}(10, 10)$ (nét chấm). (a) Sau 4 lần thành công trong 5 phép thử, ba đường cong khác nhau. (b) Sau 70 lần thành công trong 100 phép thử, chúng gần như trùng nhau.
:::

::: check chk:conj-priors
1. Tiên nghiệm $\pi(\mu) = 1$ cho một kỳ vọng của phân phối chuẩn có chính quy không? Hậu nghiệm của nó có chính quy không?
2. Tìm tiên nghiệm Jeffreys cho cường độ $\lambda$ của một mô hình mũ, trong đó $I(\lambda) = \frac{1}{\lambda^2}$.
:::
