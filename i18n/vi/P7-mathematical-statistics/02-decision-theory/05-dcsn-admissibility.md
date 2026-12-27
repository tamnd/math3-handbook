---
title: "Quy tắc chấp nhận được"
source: content/P7-mathematical-statistics/02-decision-theory/05-dcsn-admissibility.md
source_hash: "6e332f58"
translator: agent
reviewed_by: ""
---

Với một quy tắc Bayes suy rộng như trung bình của dữ liệu chuẩn, Colin Blyth đã tìm ra một phương pháp so sánh quy tắc đó với một dãy quy tắc Bayes [@blyth1951].

## Phương pháp Blyth

Ta dùng @eq:dcsn-bayes-risk cả cho các độ đo hữu hạn $\pi$ với $\pi(\Theta) \ne 1$. Nếu ta nhân $\pi$ với $c > 0$ thì $r(\pi, \delta)$ và $r(\pi)$ được nhân với $c$, còn các quy tắc Bayes không đổi.

::: theorem thm:dcsn-blyth (Phương pháp Blyth) {lean="none: Mathlib không có quy tắc chấp nhận được"}
Giả sử mỗi quy tắc có hàm rủi ro hữu hạn đều có hàm rủi ro liên tục. Cho $\delta$ là một quy tắc có hàm rủi ro hữu hạn, và cho $\pi_1, \pi_2, \ldots$ là các độ đo hữu hạn trên $\Theta$ với các tính chất sau.

1. Với mọi $j$, $r(\pi_j, \delta) < \infty$.
2. Với mỗi tập con mở khác rỗng $U$ của $\Theta$, có $c > 0$ và $j_0$ sao cho $\pi_j(U) \ge c$ với mọi $j \ge j_0$.
3. Hiệu $r(\pi_j, \delta) - r(\pi_j) \to 0$ khi $j \to \infty$.

Khi đó $\delta$ chấp nhận được.
:::

::: proof
Giả sử $\delta'$ tốt hơn hẳn $\delta$. Khi đó $\delta'$ cũng có hàm rủi ro hữu hạn, và cả hai hàm rủi ro đều liên tục. Như trong chứng minh của @prop:dcsn-bayes-admissible, có $\varepsilon > 0$ và một tập mở khác rỗng $U$ sao cho $R(\theta, \delta') \le R(\theta, \delta) - \varepsilon$ với $\theta \in U$. Ở mọi nơi khác, $R(\theta, \delta') \le R(\theta, \delta)$. Lấy tích phân đối với $\pi_j$. Với $j \ge j_0$,
$$ r(\pi_j, \delta) - r(\pi_j) \ge r(\pi_j, \delta) - r(\pi_j, \delta') \ge \varepsilon \, \pi_j(U) \ge \varepsilon c > 0 , $$
mâu thuẫn với tính chất 3. Các hiệu này có nghĩa nhờ tính chất 1.
:::

Đây là **phương pháp Blyth**. Tính chất 2 nói rằng các độ đo không mờ dần đi trên bất kỳ phần nào của $\Theta$.

## Trung bình trong một chiều

::: theorem thm:dcsn-mean-admissible (Trung bình của dữ liệu chuẩn chấp nhận được) {lean="none: Mathlib không có quy tắc chấp nhận được"}
Cho $X_1, \ldots, X_n$ là một mẫu từ $N(\theta, \sigma^2)$ với $\theta \in \mathbb{R}$ và $\sigma^2 > 0$ đã biết. Với tổn thất bình phương, $\bar X$ chấp nhận được.
:::

::: proof
*Rút gọn.* Trung bình $\bar X$ là đủ. Theo @prop:dcsn-sufficient-rules, chỉ cần so sánh $\bar X$ với các quy tắc chỉ dùng $\bar X$. Một phép đổi đơn vị độ dài biến $\bar X$ thành một biến có phương sai $1$ và nhân mọi rủi ro với cùng một số. Vậy cho $X$ có phân phối $N(\theta, 1)$, và cho $\delta(X) = X$, với rủi ro $1$.

*Các hàm rủi ro hữu hạn là liên tục.* Cho một quy tắc có rủi ro hữu hạn với mọi $\theta$. Rủi ro của nó là
$$ R(\theta) = \int_{\mathbb{R}} h(\theta, x) \, \varphi_0(x - \theta) \, dx , \qquad h(\theta, x) = \int (a - \theta)^2 \, \delta'(x, da) . $$
Cố định hai số $b < c$, và cho $\theta \in [b, c]$. Với $x$ thực ta có $e^{\theta x} \le e^{bx} + e^{cx}$, nên có một hằng số $C$ chỉ phụ thuộc vào $b$ và $c$ với $\varphi_0(x - \theta) \le C \, (\varphi_0(x - b) + \varphi_0(x - c))$. Ngoài ra $(a - \theta)^2 \le 2 (a - b)^2 + 2 (c - b)^2$, và bất đẳng thức cũng đúng khi thay $b$ bằng $c$ trong số hạng đầu. Vậy hàm dưới dấu tích phân không vượt quá
$$ C \, \big( 2 h(b, x) + 2 (c - b)^2 \big) \varphi_0(x - b) + C \, \big( 2 h(c, x) + 2 (c - b)^2 \big) \varphi_0(x - c) , $$
và hàm này khả tích, vì $R(b)$ và $R(c)$ hữu hạn. Với hầu mọi $x$, hàm $h(\cdot, x)$ là một đa thức theo $\theta$, nên hàm dưới dấu tích phân liên tục theo $\theta$. Theo hội tụ bị trội (@thm:mct-dominated), $R$ liên tục trên $[b, c]$.

*Các độ đo.* Đặt $\pi_j = \sqrt j \cdot N(0, j)$, một độ đo có khối lượng $\sqrt j$. Theo @eq:dcsn-normal-bayes-risk với $d = n = \sigma = 1$ và $\tau^2 = j$, rủi ro Bayes đối với tiên nghiệm $N(0, j)$ là $\frac{j}{1 + j}$. Quy tắc $X$ có rủi ro $1$ ở mọi nơi. Vậy
$$ r(\pi_j, \delta) - r(\pi_j) = \sqrt j \, \Big( 1 - \frac{j}{1 + j} \Big) = \frac{\sqrt j}{1 + j} \to 0 . $$ {#eq:dcsn-blyth-gap}
Độ đo $\pi_j$ có mật độ $\sqrt j \cdot \frac{1}{\sqrt{2 \pi j}} \, e^{-\theta^2/(2j)} = \frac{1}{\sqrt{2\pi}} \, e^{-\theta^2/(2j)}$, trong đó $\pi$ là số pi. Mật độ này tăng theo $j$. Vậy $\pi_j(U) \ge \pi_1(U) > 0$ với mỗi tập mở khác rỗng $U$ và mọi $j$. Mọi giả thiết của @thm:dcsn-blyth đều đúng.
:::

Quy tắc Bayes đối với $N(0, j)$ là $\frac{j}{1 + j} X$. Nó có rủi ro nhỏ hơn $X$ ở gần $0$ và lớn hơn ở xa $0$ (@fig:dcsn-blyth).

::: figure fig:dcsn-blyth {fig=p7-dcsn-blyth width=1.0 panels=2}
(a) Rủi ro của $X$, bằng $1$ (đường đậm), và các rủi ro $(j^2 + \theta^2)/(1 + j)^2$ của các quy tắc Bayes đối với các tiên nghiệm $N(0, j)$ có $j = 1$, $4$ và $16$. (b) Hiệu của các rủi ro Bayes với các độ đo $j^{d/2} \cdot N(0, j \mathbf{1}_d)$, có mật độ tại $0$ là $(2\pi)^{-d/2}$ với mọi $j$. Trong một chiều, hiệu này là $\sqrt j/(1 + j)$ và tiến đến $0$. Trong hai chiều, nó là $2j/(1 + j)$ và tiến đến $2$.
:::

## Hai chiều và nhiều hơn

Với $d = 2$, các độ đo tương tự không còn dùng được. Độ đo bảo toàn mật độ tại $0$ là $j \cdot N(0, j \mathbf{1}_2)$, và hiệu của các rủi ro Bayes là $j \cdot \frac{2}{1 + j} \to 2$. Trung bình vẫn chấp nhận được với $d = 2$. Charles Stein đã chứng minh điều này năm 1956 [@stein1956a]. Một chứng minh bằng phương pháp Blyth cần các tiên nghiệm có mật độ giảm chậm hơn mật độ chuẩn, và @exr:dcsn-plane trình bày đầy đủ chứng minh đó. Với $d \ge 3$, không cách chọn tiên nghiệm nào có thể thành công, vì khẳng định sai.

::: pitfall pit:dcsn-admissible-good (Chấp nhận được không có nghĩa là tốt)
Quy tắc hằng $3$ chấp nhận được và vô dụng. Một quy tắc không chấp nhận được có thể là một lựa chọn hợp lý khi mỗi quy tắc tốt hơn hẳn nó đều khó tính. Để chọn giữa hai quy tắc chấp nhận được, ta cần một tiên nghiệm, rủi ro lớn nhất, hoặc một điều kiện đối xứng như trong @sec:dcsn-equivariance.
:::

::: check chk:dcsn-admissibility
1. Tính rủi ro của quy tắc $\frac{j}{1 + j} X$ với $N(\theta, 1)$. Với $\theta$ nào thì nó nhỏ hơn $1$?
2. Tính chất nào của @thm:dcsn-blyth không đúng với các độ đo xác suất $\pi_j = N(0, j)$? Tính chất nào không đúng với $\pi_j = j \cdot N(0, j)$?
3. Cho $X$ có phân phối $N(\theta, 1)$ với $\Theta = [0, \infty)$. Với tổn thất bình phương, $X$ có chấp nhận được không?
:::
