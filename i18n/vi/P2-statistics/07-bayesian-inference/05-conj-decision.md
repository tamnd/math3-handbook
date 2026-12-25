---
title: "Tổn thất và ước lượng Bayes"
source: content/P2-statistics/07-bayesian-inference/05-conj-decision.md
source_hash: "cceba06a"
translator: agent
reviewed_by: ""
---

Con số duy nhất nào nên tóm tắt một hậu nghiệm? Câu trả lời phụ thuộc vào cái giá của một sai lầm. Một hàm tổn thất nêu ra cái giá này, và giá trị ước lượng tốt nhất là giá trị có tổn thất kỳ vọng nhỏ nhất.

::: definition def:conj-loss (Tổn thất và rủi ro)
Một **hàm tổn thất** là một hàm $L(\theta, a) \ge 0$ cho cái giá của giá trị ước lượng $a$ khi tham số là $\theta$. Tổn thất bình phương là $(\theta - a)^2$, và tổn thất tuyệt đối là $|\theta - a|$. Với một ước lượng $\delta$, rủi ro là $R(\theta, \delta) = E_\theta L(\theta, \delta(X))$. Khi biết dữ liệu, tổn thất kỳ vọng hậu nghiệm của $a$ là $\rho(a \mid x) = E(L(\theta, a) \mid x)$.
:::

::: lean def:conj-loss
:::

Với tổn thất bình phương, rủi ro là sai số bình phương trung bình của @def:pest-mse. Rủi ro là một hàm của $\theta$, và rủi ro của hai ước lượng thường cắt nhau. Một tiên nghiệm biến rủi ro thành một con số.

::: definition def:conj-bayes-estimator (Rủi ro Bayes và ước lượng Bayes)
**Rủi ro Bayes** của một ước lượng $\delta$ dưới tiên nghiệm $\pi$ là
$$ r(\pi, \delta) = \int_\Theta R(\theta, \delta) \, \pi(\theta) \, d\theta = E\, L(\theta, \delta(X)) , $$
trong đó kỳ vọng thứ hai lấy theo phân phối đồng thời của $(\theta, X)$. Một ước lượng làm cực tiểu $r(\pi, \delta)$ trên mọi ước lượng là một **ước lượng Bayes** ứng với $\pi$ và $L$.
:::

::: lean def:conj-bayes-estimator
:::

::: theorem thm:conj-posterior-mean-optimal (Kỳ vọng hậu nghiệm là ước lượng Bayes cho tổn thất bình phương)
Giả sử $E(\theta^2) < \infty$.

1. Với mỗi $x$, $\rho(a \mid x) = E((\theta - a)^2 \mid x)$ nhỏ nhất tại $a = E(\theta \mid x)$, và giá trị nhỏ nhất của nó là phương sai hậu nghiệm.
2. Ước lượng $\delta^*(x) = E(\theta \mid x)$ là một ước lượng Bayes cho tổn thất bình phương: $r(\pi, \delta^*) \le r(\pi, \delta)$ với mọi ước lượng $\delta$ có rủi ro Bayes hữu hạn.
:::

::: proof
1. Đặt $m = E(\theta \mid x)$. Khi đó $\theta - a = (\theta - m) + (m - a)$, và $E(\theta - m \mid x) = 0$, nên
$$ E((\theta - a)^2 \mid x) = \operatorname{Var}(\theta \mid x) + (m - a)^2 . $$
Vế phải nhỏ nhất tại $a = m$.

2. Theo quy tắc tháp (@thm:tower-rule), $r(\pi, \delta) = E\big(E((\theta - \delta(X))^2 \mid X)\big) = E \rho(\delta(X) \mid X)$. Theo phần 1, $\rho(\delta(x) \mid x) \ge \rho(\delta^*(x) \mid x)$ với mọi $x$. Lấy kỳ vọng theo $X$.
:::

::: lean thm:conj-posterior-mean-optimal
:::

Chứng minh cho một cách làm chung. Để cực tiểu hóa rủi ro Bayes, hãy cực tiểu hóa tổn thất kỳ vọng hậu nghiệm riêng cho từng $x$. Cùng cách làm đó cho các ước lượng khác ứng với các hàm tổn thất khác.

::: proposition prop:conj-posterior-median (Trung vị hậu nghiệm cho tổn thất tuyệt đối)
Nếu $E|\theta| < \infty$, thì $\rho(a \mid x) = E(|\theta - a| \mid x)$ nhỏ nhất khi $a$ là một trung vị của hậu nghiệm. Vậy một trung vị hậu nghiệm là một ước lượng Bayes cho tổn thất tuyệt đối.
:::

::: lean prop:conj-posterior-median
:::

Chứng minh là @exr:conj-median. Với tổn thất $L(\theta, a) = 1$ khi $|\theta - a| > \varepsilon$, và bằng 0 trong trường hợp còn lại, giá trị ước lượng Bayes dần về mốt hậu nghiệm khi $\varepsilon \to 0$. Vậy ba đại lượng tóm tắt của @sec:conj-summaries là các câu trả lời cho ba hàm tổn thất.

::: example ex:conj-loss (Hai hàm tổn thất cho một hậu nghiệm lệch)
Với hậu nghiệm $\operatorname{Beta}(3, 11)$ của Kenji, tổn thất bình phương kỳ vọng là $0.01122$ tại kỳ vọng $0.214$ và $0.01142$ tại trung vị $0.200$. Tổn thất tuyệt đối kỳ vọng là $0.08428$ tại trung vị và $0.08497$ tại kỳ vọng. Mỗi giá trị ước lượng thắng dưới hàm tổn thất của chính nó (@fig:conj-loss).
:::

::: figure fig:conj-loss {fig=p2-conj-loss width=0.8}
Các tổn thất kỳ vọng hậu nghiệm của $\operatorname{Beta}(3, 11)$, như các hàm của giá trị dự đoán $a$. (a) Tổn thất bình phương là một parabol với cực tiểu tại kỳ vọng hậu nghiệm 0.214. (b) Tổn thất tuyệt đối là một đường cong lồi trơn với cực tiểu tại trung vị hậu nghiệm 0.200. Đại lượng tóm tắt còn lại được đánh dấu bằng một chấm trên mỗi đường cong.
:::

## Ước lượng Bayes bị chệch

Kỳ vọng hậu nghiệm của @thm:conj-beta-binomial là $\delta(K) = \frac{a + K}{a + b + n}$. Kỳ vọng của nó dưới $p$ là $\frac{a + np}{a + b + n}$, nên độ chệch của nó (@def:pest-bias) là $\frac{a - (a + b)p}{a + b + n}$. Độ chệch bằng 0 chỉ tại $p = \frac{a}{a+b}$. Điều này đúng tổng quát: một ước lượng Bayes cho tổn thất bình phương với rủi ro Bayes hữu hạn chỉ không chệch khi rủi ro Bayes của nó bằng 0 (@exr:conj-unbiased-bayes).

Độ chệch là cái giá cho một phương sai nhỏ hơn. Với $a = b = 2$ và $n = 20$, sai số bình phương trung bình của $\delta$ là $\frac{20p(1-p) + (2 - 4p)^2}{576}$. Hãy so sánh nó với $\frac{p(1-p)}{20}$ của $\hat p = \frac{K}{20}$:

| $p$ | 0.5 | 0.7 | 0.9 |
| --- | --- | --- | --- |
| Ước lượng Bayes | 0.0087 | 0.0084 | 0.0076 |
| $\hat p$ | 0.0125 | 0.0105 | 0.0045 |

Ước lượng Bayes tốt hơn khi $p$ gần kỳ vọng tiên nghiệm và kém hơn ở gần hai đầu. Rủi ro Bayes của nó là $\frac{20 \cdot 0.2 + 16 \cdot 0.05}{576} = 0.0083$, nhỏ hơn rủi ro Bayes $\frac{0.2}{20} = 0.01$ của $\hat p$, đúng như @thm:conj-posterior-mean-optimal khẳng định. Ở đây $0.2 = E\,p(1-p)$ và $0.05 = \operatorname{Var} p$ dưới $\operatorname{Beta}(2, 2)$.

::: pitfall pit:conj-bayes-risk-average (Rủi ro Bayes là một trung bình)
Một ước lượng Bayes có rủi ro trung bình nhỏ nhất dưới tiên nghiệm của nó, chứ không có rủi ro nhỏ nhất tại mọi $\theta$. Nếu tiên nghiệm sai, ước lượng có thể kém hơn $\hat p$ tại giá trị thật, như tại $p = 0.9$ ở trên.
:::

::: check chk:conj-decision
1. Dưới tổn thất bình phương, tổn thất kỳ vọng hậu nghiệm của giá trị ước lượng Bayes là bao nhiêu?
2. Với hậu nghiệm $\operatorname{Gamma}(124, 202)$, giá trị ước lượng nào làm cực tiểu tổn thất bình phương kỳ vọng?
:::
