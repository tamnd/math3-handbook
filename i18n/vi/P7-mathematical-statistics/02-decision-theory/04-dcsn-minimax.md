---
title: "Quy tắc minimax"
source: content/P7-mathematical-statistics/02-decision-theory/04-dcsn-minimax.md
source_hash: "1f062ab1"
translator: agent
reviewed_by: ""
---

Cách thứ ba xét rủi ro lớn nhất $\sup_\theta R(\theta, \delta)$ và không cần tiên nghiệm. Một **quy tắc minimax** là một quy tắc $\delta$ có rủi ro lớn nhất nhỏ nhất có thể: $\sup_\theta R(\theta, \delta) \le \sup_\theta R(\theta, \delta')$ với mỗi quy tắc $\delta'$, ngẫu nhiên hóa hay không. Các tiên nghiệm cho một cận dưới cho rủi ro lớn nhất của mọi quy tắc, vì một trung bình không vượt quá giá trị lớn nhất:
$$ \begin{aligned} \sup_{\theta \in \Theta} R(\theta, \delta') &\ge \int_\Theta R(\theta, \delta') \, \pi(d\theta) = r(\pi, \delta') \ge r(\pi) \\ &\qquad \text{với mỗi quy tắc } \delta' \text{ và mỗi tiên nghiệm } \pi . \end{aligned} $$ {#eq:dcsn-prior-bound}
Ta dùng các giả thiết về $\Theta$ và $L$ trong @sec:dcsn-bayes.

## Một tiên nghiệm

Cận dưới tốt nhất đến từ một tiên nghiệm có $r(\pi)$ lớn nhất. Một tiên nghiệm $\pi$ là một **tiên nghiệm bất lợi nhất** nếu $r(\pi') \le r(\pi)$ với mọi tiên nghiệm $\pi'$.

::: theorem thm:dcsn-minimax (Quy tắc Bayes đồng thời là minimax) {lean="none: Mathlib có bất đẳng thức ProbabilityTheory.iSup_bayesRisk_le_minimaxRisk, nhưng không có quy tắc minimax"}
Cho $\delta_\pi$ là một quy tắc Bayes đối với tiên nghiệm $\pi$, và giả sử $R(\theta, \delta_\pi) \le r(\pi, \delta_\pi)$ với mọi $\theta \in \Theta$.

1. Quy tắc $\delta_\pi$ là minimax, và $\pi$ là bất lợi nhất.
2. Nếu mỗi quy tắc Bayes đối với $\pi$ trùng với $\delta_\pi$ bên ngoài một tập không đáng kể đối với mọi $P_\theta$, thì $\delta_\pi$ là quy tắc minimax duy nhất, sai khác các tập như vậy.
:::

::: proof
Theo giả thiết, $\sup_\theta R(\theta, \delta_\pi) \le r(\pi)$, và theo @eq:dcsn-prior-bound mọi quy tắc có rủi ro lớn nhất ít nhất là $r(\pi)$. Vậy $\delta_\pi$ là minimax. Với một tiên nghiệm khác $\pi'$, ta có $r(\pi') \le r(\pi', \delta_\pi) \le \sup_\theta R(\theta, \delta_\pi) \le r(\pi)$.

Cho $\delta'$ cũng là minimax. Khi đó $r(\pi, \delta') \le \sup_\theta R(\theta, \delta') \le r(\pi)$, nên $\delta'$ là một quy tắc Bayes đối với $\pi$, và phần 2 được suy ra.
:::

Giả thiết này đúng, nói riêng, khi rủi ro của $\delta_\pi$ là hằng số.

::: proposition prop:dcsn-binomial-minimax (Ước lượng minimax của một tỉ lệ) {lean="none: Mathlib không có ước lượng minimax cho dữ liệu nhị thức"}
Cho $X$ có phân phối nhị thức với $n \ge 1$ phép thử và xác suất $p \in [0, 1]$. Với tổn thất bình phương, với $A = \mathbb{R}$ hoặc $A = [0, 1]$, quy tắc
$$ \delta_n(X) = \frac{X + \frac12 \sqrt n}{n + \sqrt n} $$ {#eq:dcsn-binomial-rule}
có rủi ro hằng $\frac{1}{4(\sqrt n + 1)^2}$. Nó là quy tắc minimax duy nhất, và $\operatorname{Beta}(\frac12 \sqrt n, \frac12 \sqrt n)$ là bất lợi nhất.
:::

::: proof
Theo @thm:conj-beta-binomial, phân phối hậu nghiệm ứng với tiên nghiệm $\operatorname{Beta}(a, a)$ có $a = \frac12 \sqrt n$ là $\operatorname{Beta}(a + X, a + n - X)$, với trung bình $\frac{a + X}{2a + n} = \delta_n(X)$. Vậy $\delta_n$ là quy tắc Bayes với tổn thất bình phương. Tử số của $\delta_n - p$ là $(X - np) + \sqrt n (\frac12 - p)$. Vậy
$$ R(p, \delta_n) = \frac{n \, p(1 - p) + n \, (\frac12 - p)^2}{(n + \sqrt n)^2} = \frac{\frac14 n}{n (\sqrt n + 1)^2} = \frac{1}{4 (\sqrt n + 1)^2} . $$
Rủi ro Bayes của nó cũng là số này, và ta áp dụng được @thm:dcsn-minimax. Mỗi $x \in \{0, \ldots, n\}$ có xác suất dương dưới $M$, nên quy tắc Bayes là duy nhất tại mọi $x$, và $\delta_n$ là quy tắc minimax duy nhất.
:::

Điều này chứng minh khẳng định mà P2 đã nêu với $n = 10$. @fig:dcsn-beta-priors cho thấy các tiên nghiệm bất lợi nhất. Chúng tập trung lại gần $p = \frac12$ khi $n$ tăng.

::: figure fig:dcsn-beta-priors {fig=p7-dcsn-beta-priors width=0.75}
Mật độ của các tiên nghiệm bất lợi nhất $\operatorname{Beta}(\frac12 \sqrt n, \frac12 \sqrt n)$ cho một tỉ lệ sau $n = 4$, $16$ và $100$ lần tung. Với $n = 4$, tiên nghiệm là phân phối đều. Với $n = 100$, nó là $\operatorname{Beta}(5, 5)$.
:::

Một quy tắc minimax có thể là một lựa chọn tồi trong thực tế. Với $n = 100$, rủi ro hằng là $0.002066$, chỉ thấp hơn một chút so với rủi ro lớn nhất $0.0025$ của $X/n$. Cái giá là $\delta_n$ có rủi ro lớn hơn với mọi $p$ bên ngoài khoảng $(0.29, 0.71)$.

Quy tắc này dùng được cho mọi dữ liệu trong $[0, 1]$.

::: corollary cor:dcsn-bounded-laws (Trung bình của một phân phối chưa biết trên khoảng đơn vị) {lean="none: Mathlib không có ước lượng minimax cho dữ liệu nhị thức"}
Cho $Y_1, \ldots, Y_n$ là một mẫu từ một phân phối $Q$ chưa biết trên $[0, 1]$, và đặt $S = Y_1 + \cdots + Y_n$. Với tổn thất bình phương, với $A = \mathbb{R}$ hoặc $A = [0, 1]$, quy tắc $\delta_n(S)$ là minimax cho trung bình của $Q$ trên lớp mọi phân phối $Q$ trên $[0, 1]$.
:::

::: proof
Ở đây tham số là phân phối $Q$. Chứng minh chỉ cần các tiên nghiệm trên những phân phối trên $\{0, 1\}$. Gọi $p$ là trung bình của $Q$. Vì $0 \le Y_1 \le 1$, ta có $Y_1^2 \le Y_1$, nên $\operatorname{Var} Y_1 \le p - p^2$, với dấu bằng khi và chỉ khi $Q$ là phân phối trên $\{0, 1\}$ có trung bình $p$. Tử số của $\delta_n(S) - p$ là $(S - np) + \sqrt n (\frac12 - p)$, và
$$ E \, (\delta_n(S) - p)^2 = \frac{n \operatorname{Var} Y_1 + n (\frac12 - p)^2}{(n + \sqrt n)^2} \le \frac{1}{4 (\sqrt n + 1)^2} . $$
Mặt khác, các phân phối trên $\{0, 1\}$ thuộc lớp này. Với chúng, dữ liệu là $n$ lần tung riêng lẻ, $S$ là đủ, và theo @prop:dcsn-sufficient-rules mỗi quy tắc có cùng hàm rủi ro với một quy tắc chỉ dùng $S$. Theo @prop:dcsn-binomial-minimax, rủi ro lớn nhất của nó ít nhất là $\frac{1}{4(\sqrt n + 1)^2}$, ngay cả khi chỉ xét các phân phối này.
:::

## Một dãy tiên nghiệm

Với một tham số trong $\mathbb{R}$, thường không có tiên nghiệm bất lợi nhất, nhưng một dãy tiên nghiệm có thể thay cho nó.

::: theorem thm:dcsn-minimax-limit (Quy tắc minimax từ một dãy tiên nghiệm) {lean="none: Mathlib có bất đẳng thức ProbabilityTheory.iSup_bayesRisk_le_minimaxRisk, nhưng không có quy tắc minimax"}
Cho $\delta$ là một quy tắc, và cho $\pi_1, \pi_2, \ldots$ là các tiên nghiệm với $\lim_j r(\pi_j) = \sup_\theta R(\theta, \delta)$. Khi đó $\delta$ là minimax.
:::

::: proof
Với mọi quy tắc $\delta'$ và mọi $j$, @eq:dcsn-prior-bound cho $\sup_\theta R(\theta, \delta') \ge r(\pi_j)$. Cho $j \to \infty$.
:::

::: proposition prop:dcsn-mean-minimax (Trung bình của dữ liệu chuẩn) {lean="none: Mathlib không có ước lượng minimax cho trung bình chuẩn"}
Cho $X_1, \ldots, X_n$ là một mẫu từ $N(\theta, \sigma^2 \mathbf{1}_d)$ với $\theta \in \mathbb{R}^d$ và $\sigma^2 > 0$ đã biết. Với tổn thất $\lvert a - \theta \rvert^2$, trung bình $\bar X$ là minimax, với mọi số chiều $d$. Rủi ro của nó là $d \sigma^2/n$ với mọi $\theta$.
:::

::: proof
Mỗi tọa độ của $\bar X - \theta$ có phương sai $\sigma^2/n$, và từ đó ta có rủi ro. Với $\tau > 0$, cho $\pi_\tau$ là tiên nghiệm $N(0, \tau^2 \mathbf{1}_d)$. Khi đó các cặp (tọa độ $i$ của $\vartheta$, tọa độ $i$ của dữ liệu) độc lập với $i = 1, \ldots, d$. Theo @thm:conj-normal-normal, phân phối hậu nghiệm của tọa độ $i$ có phương sai $\big( \frac{1}{\tau^2} + \frac{n}{\sigma^2} \big)^{-1}$ với mọi dữ liệu. Trung bình hậu nghiệm là quy tắc Bayes, và rủi ro Bayes của nó là tổng của các phương sai hậu nghiệm,
$$ r(\pi_\tau) = d \, \Big( \frac{1}{\tau^2} + \frac{n}{\sigma^2} \Big)^{-1} . $$ {#eq:dcsn-normal-bayes-risk}
Khi $\tau \to \infty$, biểu thức này tiến đến $d \sigma^2/n$, rủi ro của $\bar X$. Bây giờ ta dùng @thm:dcsn-minimax-limit.
:::

Với $d \ge 3$ và tổn thất này, trung bình không phải là quy tắc minimax duy nhất, và nó không chấp nhận được (@sec:dcsn-stein).

::: check chk:dcsn-minimax
1. Giả sử biết rằng $p$ thuộc $[0, \frac14]$. Rủi ro lớn nhất của $X/n$ có còn là $\frac{1}{4n}$ không? Theo chứng minh của ta, $\delta_n$ có còn là một quy tắc minimax không?
2. Một quy tắc Bayes đối với $\pi$ có rủi ro $0.3$ tại hai điểm mang toàn bộ khối lượng tiên nghiệm, và có rủi ro không quá $0.3$ ở những nơi khác. Ta suy ra điều gì?
3. Tính rủi ro của $c \bar X$ với một số thực $c$ trong @prop:dcsn-mean-minimax. Với $c$ nào thì quy tắc này là minimax?
:::
