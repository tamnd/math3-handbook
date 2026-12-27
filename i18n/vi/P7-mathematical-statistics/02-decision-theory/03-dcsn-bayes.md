---
title: "Quy tắc Bayes"
source: content/P7-mathematical-statistics/02-decision-theory/03-dcsn-bayes.md
source_hash: "b4407224"
translator: agent
reviewed_by: ""
---

Cách thứ hai để chọn một quy tắc là lấy trung bình của rủi ro với các trọng số. Cho $\Theta$ là một tập con Borel của một không gian Euclid, cho tổn thất $L$ đo được trên $\Theta \times A$, và cho $P_\theta(B)$ đo được theo $\theta$ với mỗi tập đo được $B \subseteq \mathcal{X}$. Với một [[prior-distribution|phân phối tiên nghiệm]] $\pi$, tức một độ đo xác suất trên $\Theta$, [[bayes-risk|rủi ro Bayes]] của một quy tắc $\delta$ là
$$ r(\pi, \delta) = \int_\Theta R(\theta, \delta) \, \pi(d\theta) , \qquad r(\pi) = \inf_\delta r(\pi, \delta) , $$ {#eq:dcsn-bayes-risk}
trong đó cận dưới đúng lấy trên mọi quy tắc, ngẫu nhiên hóa hay không. Một **quy tắc Bayes** đối với $\pi$ là một quy tắc $\delta$ với $r(\pi, \delta) = r(\pi) < \infty$.

## Quy tắc làm tổn thất hậu nghiệm nhỏ nhất

Cho $\vartheta$ là một tham số ngẫu nhiên có phân phối $\pi$, và cho $X$ có phân phối $P_\theta$ khi biết $\vartheta = \theta$. Ta viết $M$ cho phân phối của $X$ trong thí nghiệm này, $M(B) = \int P_\theta(B) \, \pi(d\theta)$. Theo @lem:smod-regular-vector có một phân phối có điều kiện chính quy của $\vartheta$ khi biết $X$, tức một độ đo xác suất $\Pi(d\theta \mid x)$ trên $\Theta$ với mỗi $x$. Đây là [[posterior-distribution|phân phối hậu nghiệm]]. Nếu các phân phối $P_\theta$ có mật độ $p_\theta$ đối với một độ đo σ-hữu hạn $\mu$, và $(\theta, x) \mapsto p_\theta(x)$ đo được, thì
$$ \Pi(d\theta \mid x) = \frac{p_\theta(x) \, \pi(d\theta)}{m(x)} , \qquad m(x) = \int_\Theta p_\theta(x) \, \pi(d\theta) , $$ {#eq:dcsn-posterior}
với $M$-hầu mọi $x$. Thật vậy, $m$ là một mật độ của $M$, nên $0 < m(X) < \infty$ hầu chắc chắn, và định lý Tonelli cho $\mathbb{P}(\vartheta \in D, X \in B) = \int_B \Pi(D \mid x) \, M(dx)$. *Tổn thất hậu nghiệm* của hành động $a$ là
$$ \rho(a \mid x) = \int_\Theta L(\theta, a) \, \Pi(d\theta \mid x) . $$ {#eq:dcsn-posterior-loss}

::: theorem thm:dcsn-bayes (Quy tắc Bayes làm tổn thất hậu nghiệm nhỏ nhất) {lean="none: Mathlib có ProbabilityTheory.IsBayesEstimator cho các ước lượng không ngẫu nhiên hóa, nhưng không có chiều đảo"}
Giả sử một quy tắc nào đó có rủi ro Bayes hữu hạn đối với $\pi$. Cho $\delta_\pi$ là một quy tắc quyết định, tức một ánh xạ đo được từ $\mathcal{X}$ đến $A$, với
$$ \rho(\delta_\pi(x) \mid x) = \inf_{a \in A} \rho(a \mid x) \qquad \text{với } M\text{-hầu mọi } x . $$ {#eq:dcsn-minimizer}
Khi đó $\delta_\pi$ là một quy tắc Bayes đối với $\pi$. Một quy tắc $\delta$ là một quy tắc Bayes đối với $\pi$ khi và chỉ khi $\delta(x, \cdot)$ có toàn bộ khối lượng trên các điểm $a$ mà tại đó $\rho(\cdot \mid x)$ nhỏ nhất, với $M$-hầu mọi $x$.
:::

::: proof
Cho $\delta$ là một quy tắc bất kỳ. Mọi đại lượng đều không âm, nên định lý Tonelli và @thm:cexp-disintegration cho
$$ \begin{aligned} r(\pi, \delta) &= \mathbb{E} \int_A L(\vartheta, a) \, \delta(X, da) \\ &= \int_{\mathcal{X}} \int_A \rho(a \mid x) \, \delta(x, da) \, M(dx) . \end{aligned} $$ {#eq:dcsn-bayes-exchange}
Đặt $\rho^*(x) = \rho(\delta_\pi(x) \mid x)$. Tích phân bên trong ít nhất là $\rho^*(x)$ với hầu mọi $x$, và nó bằng $\rho^*(x)$ với quy tắc $\delta_\pi$. Vậy $r(\pi, \delta) \ge r(\pi, \delta_\pi)$, và vế phải hữu hạn theo giả thiết. Điều này chứng minh rằng $\delta_\pi$ là một quy tắc Bayes.

Hiệu $r(\pi, \delta) - r(\pi, \delta_\pi)$ là tích phân của $\int_A (\rho(a \mid x) - \rho^*(x)) \, \delta(x, da) \ge 0$. Nó bằng $0$ khi và chỉ khi hàm này bằng $0$ với $M$-hầu mọi $x$. Đó là điều kiện trong khẳng định cuối.
:::

Định lý giả thiết rằng có một điểm cực tiểu đo được theo $x$. Với một tập $A$ hữu hạn thì điều này đúng: lấy hành động đầu tiên trong một danh sách mà tại đó $\rho(a \mid x)$ nhỏ nhất.

::: example ex:dcsn-three-losses (Trung bình, trung vị, ngưỡng cắt)
*Tổn thất bình phương.* Cho $A = \mathbb{R}^k \supseteq \Theta$ và $L(\theta, a) = \lvert a - \theta \rvert^2$. Nếu một quy tắc nào đó có rủi ro Bayes hữu hạn thì theo @eq:dcsn-bayes-exchange, với hầu mọi $x$, ta có $\rho(a \mid x) < \infty$ với một $a$ nào đó. Vậy phân phối hậu nghiệm có mômen bậc hai hữu hạn và có trung bình $\bar\theta(x)$, và
$$ \rho(a \mid x) = \lvert a - \bar\theta(x) \rvert^2 + \rho(\bar\theta(x) \mid x) . $$ {#eq:dcsn-posterior-mean}
Trung bình hậu nghiệm là điểm cực tiểu duy nhất. Mọi quy tắc Bayes trùng với nó với $M$-hầu mọi $x$.

*Tổn thất tuyệt đối.* Với $A = \mathbb{R}$ và $L(\theta, a) = \lvert a - \theta \rvert$, mỗi trung vị của phân phối hậu nghiệm là một điểm cực tiểu (@prop:conj-posterior-median). Trung vị nhỏ nhất là một hàm đo được của $x$.

*Một kiểm định.* Cho $c_0, c_1 > 0$. Cho tổn thất là $c_0$ khi bác bỏ $\Theta_0$ mà $\theta \in \Theta_0$, và là $c_1$ với quyết định sai còn lại. Khi đó $\rho(1 \mid x) = c_0 \, \Pi(\Theta_0 \mid x)$ và $\rho(0 \mid x) = c_1 (1 - \Pi(\Theta_0 \mid x))$. Một quy tắc Bayes bác bỏ nếu $\Pi(\Theta_0 \mid x) < \frac{c_1}{c_0 + c_1}$, và không bác bỏ nếu có bất đẳng thức ngặt ngược lại. Khi có dấu bằng, nó có thể làm gì cũng được.
:::

@fig:dcsn-posterior-loss cho thấy ba quyết định đó cho một đồng xu có $2$ mặt ngửa trong $10$ lần tung và một tiên nghiệm đều của $p$. Phân phối hậu nghiệm là $\operatorname{Beta}(3, 9)$, với trung bình $0.25$ và trung vị $0.236$.

::: figure fig:dcsn-posterior-loss {fig=p7-dcsn-posterior-loss width=1.0 panels=2}
(a) Mật độ hậu nghiệm của $p$ sau $2$ mặt ngửa trong $10$ lần tung, với tiên nghiệm đều. Đường thẳng đứng nét liền là trung bình, và đường nét đứt là trung vị. Phần diện tích tô màu bên phải $\frac12$ là xác suất hậu nghiệm $0.033$ của giả thuyết $p \ge \frac12$. Một kiểm định với hai tổn thất bằng nhau bác bỏ giả thuyết này. (b) Tổn thất hậu nghiệm của ước lượng $a$: tổn thất bình phương (nét liền), nhỏ nhất tại trung bình, và tổn thất tuyệt đối (nét đứt), nhỏ nhất tại trung vị.
:::

## Khi nào một quy tắc Bayes chấp nhận được?

Một quy tắc tốt hơn hẳn một quy tắc Bayes có rủi ro Bayes không lớn hơn, nên nó cũng là một quy tắc Bayes. Hai loại giả thiết sau đây loại trừ điều này.

::: proposition prop:dcsn-bayes-admissible (Các quy tắc Bayes chấp nhận được) {lean="none: Mathlib không có quy tắc chấp nhận được"}
Cho $\delta_\pi$ là một quy tắc Bayes đối với tiên nghiệm $\pi$.

1. Giả sử mỗi quy tắc Bayes $\delta$ đối với $\pi$ có $\delta(x, \cdot) = \delta_\pi(x, \cdot)$ với mọi $x$ bên ngoài một tập không đáng kể đối với mọi $P_\theta$, $\theta \in \Theta$. Khi đó $\delta_\pi$ chấp nhận được.
2. Giả sử $\delta_\pi$ có hàm rủi ro hữu hạn, mỗi quy tắc có hàm rủi ro hữu hạn đều có hàm rủi ro liên tục, và $\pi(U) > 0$ với mỗi tập con mở khác rỗng $U$ của $\Theta$. Khi đó $\delta_\pi$ chấp nhận được.
:::

::: proof
Cho $\delta$ tốt hơn hẳn $\delta_\pi$. Khi đó $r(\pi, \delta) \le r(\pi, \delta_\pi) = r(\pi)$, nên $\delta$ là một quy tắc Bayes. Trong phần 1, hai quy tắc trùng nhau bên ngoài một tập không đáng kể đối với mọi $P_\theta$. Vậy chúng có cùng một hàm rủi ro, và $\delta$ không tốt hơn hẳn. Trong phần 2, cả hai hàm rủi ro đều hữu hạn, do đó liên tục. Tại một $\theta_0$ nào đó, hiệu $R(\theta_0, \delta_\pi) - R(\theta_0, \delta)$ là $2\varepsilon > 0$, nên hiệu này ít nhất là $\varepsilon$ trên một tập mở $U$ quanh $\theta_0$ trong $\Theta$. Nó không âm ở mọi nơi. Vậy $r(\pi, \delta_\pi) - r(\pi, \delta) \ge \varepsilon \, \pi(U) > 0$, mâu thuẫn với việc $\delta_\pi$ là một quy tắc Bayes.
:::

Với phần 1, việc quy tắc Bayes là duy nhất sai khác các tập $M$-không đáng kể là chưa đủ. Cho tiên nghiệm của một đồng xu chỉ có khối lượng tại $p = 0$. Mặt ngửa có xác suất $0$ dưới $M$, nên phân phối hậu nghiệm sau một mặt ngửa không được xác định. Nếu các tập không đáng kể đối với $M$ cũng không đáng kể đối với mọi $P_\theta$ thì hai điều kiện là như nhau. Điều này đúng cho các phân phối chuẩn và mọi tiên nghiệm. Với dữ liệu nhị thức, nó đúng cho mọi tiên nghiệm có một phần khối lượng bên trong $(0, 1)$. Vậy với tổn thất bình phương, các trung bình hậu nghiệm $\frac{a + X}{a + b + n}$ ứng với các tiên nghiệm $\operatorname{Beta}(a, b)$ đều chấp nhận được.

## Các độ đo có khối lượng vô hạn

Công thức @eq:dcsn-posterior có nghĩa với một số độ đo không phải là độ đo xác suất. Cho $\pi$ là một độ đo σ-hữu hạn trên $\Theta$ với $\pi(\Theta) = \infty$ và $0 < m(x) < \infty$ với mọi $x$ bên ngoài một tập không đáng kể đối với mọi $P_\theta$. Khi đó @eq:dcsn-posterior xác định một độ đo xác suất với những $x$ này. Một **quy tắc Bayes suy rộng** đối với $\pi$ là một quy tắc làm nhỏ nhất tổn thất hậu nghiệm trong @eq:dcsn-posterior-loss với phân phối này, cũng bên ngoài một tập không đáng kể của mô hình. Với $X$ có phân phối $N(\theta, 1)$ và $\pi$ là độ đo Lebesgue trên $\mathbb{R}$, ta được $m(x) = 1$, và phân phối hậu nghiệm là $N(x, 1)$. Vậy $X$ là một quy tắc Bayes suy rộng với tổn thất bình phương.

Rủi ro Bayes của một quy tắc như vậy có thể vô hạn, nên không áp dụng được @prop:dcsn-bayes-admissible. Thực ra $X$ chấp nhận được với số chiều $1$ (@sec:dcsn-admissibility) và không chấp nhận được với số chiều $3$ (@sec:dcsn-stein).

::: check chk:dcsn-bayes
1. Một đồng xu có xác suất ngửa $\frac13$ hoặc $\frac23$, mỗi giá trị có khối lượng tiên nghiệm $\frac12$. Một lần tung cho mặt ngửa. Tìm phân phối hậu nghiệm, và một quy tắc Bayes với tổn thất bình phương và cho kiểm định với $c_0 = c_1$.
2. Cho $\Theta = \{0, 1\}$, và cho tiên nghiệm có khối lượng $1$ tại $0$. Mô tả mọi quy tắc Bayes với tổn thất bình phương nếu $P_0$ và $P_1$ có cùng các tập không đáng kể. Chúng có chấp nhận được không?
3. Ta được quy tắc Bayes nào với tổn thất tuyệt đối nếu phân phối hậu nghiệm là $N(\bar\theta, v)$? Và quy tắc nào với tổn thất $\lvert a - \theta \rvert^2 + 5$?
:::
