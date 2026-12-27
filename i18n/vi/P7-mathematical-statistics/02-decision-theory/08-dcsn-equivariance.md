---
title: "Tính đối xứng"
source: content/P7-mathematical-statistics/02-decision-theory/08-dcsn-equivariance.md
source_hash: "95c25eb7"
translator: agent
reviewed_by: ""
---

Nếu ta dời điểm không của một thước đo đi $3$ cm thì mọi độ dài đo được tăng thêm $3$, và ước lượng cũng nên tăng thêm $3$. Trong các quy tắc thỏa mãn điều kiện này có một quy tắc tốt nhất.

## Ước lượng đẳng biến

Ta viết $\mathbf{1} = (1, \ldots, 1) \in \mathbb{R}^n$. Cho $f$ là một mật độ xác suất trên $\mathbb{R}^n$. Trong một *họ vị trí*, dữ liệu là $X = \theta \mathbf{1} + \varepsilon$ với $\theta \in \mathbb{R}$, trong đó $\varepsilon$ có mật độ $f$ đã biết. Các tọa độ của $\varepsilon$ có thể phụ thuộc nhau. Mật độ của $P_\theta$ là $f(x - \theta \mathbf{1})$. Tổn thất là $(a - \theta)^2$.

Một **ước lượng đẳng biến** là một hàm đo được $\delta \colon \mathbb{R}^n \to \mathbb{R}$ với $\delta(x + c \mathbf{1}) = \delta(x) + c$ với mọi $x \in \mathbb{R}^n$ và $c \in \mathbb{R}$. Trung bình, trung vị và mỗi tọa độ riêng lẻ là đẳng biến. Với một quy tắc như vậy, $\delta(X) - \theta = \delta(\varepsilon)$, nên rủi ro là số $E_0 \, \delta(X)^2$ với mọi $\theta$.

::: theorem thm:dcsn-pitman (Pitman) {lean="none: Mathlib không có ước lượng đẳng biến"}
Giả sử một ước lượng đẳng biến $\delta_0$ nào đó có rủi ro hữu hạn. Gọi $N$ là tập mọi $x$ mà với nó $\int f(x - \theta \mathbf{1}) \, d\theta$ bằng $0$ hoặc $\int (1 + \theta^2) f(x - \theta \mathbf{1}) \, d\theta$ vô hạn. Khi đó $P_\theta(N) = 0$ với mọi $\theta$. Quy tắc
$$ \begin{aligned} \delta_P(x) &= \frac{\int \theta \, f(x - \theta \mathbf{1}) \, d\theta}{\int f(x - \theta \mathbf{1}) \, d\theta} \ \text{ với } x \notin N , \\ \delta_P(x) &= x_n \ \text{ với } x \in N , \end{aligned} $$ {#eq:dcsn-pitman}
là đẳng biến và có rủi ro nhỏ nhất trong mọi ước lượng đẳng biến. Mỗi ước lượng đẳng biến khác có cùng rủi ro này trùng với $\delta_P$ bên ngoài một tập không đáng kể đối với mọi $P_\theta$.
:::

::: proof
*Mọi quy tắc đẳng biến.* Gọi $D(x) = (x_1 - x_n, \ldots, x_{n - 1} - x_n)$ là vectơ các hiệu. Nếu $\delta$ đẳng biến thì $\delta_0 - \delta$ không đổi qua phép tịnh tiến theo $c\mathbf{1}$. Phép tịnh tiến ứng với $-x_n$ cho thấy nó là một hàm của $D(x)$. Vậy các quy tắc đẳng biến là $\delta_0 - v(D)$ với các hàm đo được $v$.

*Hàm $v$ tốt nhất.* Rủi ro là $E_0 (\delta_0(X) - v(D))^2$. Theo @prop:cexp-best-predictor, nó nhỏ nhất với $v(D) = E_0(\delta_0(X) \mid D)$, và chỉ với $v$ này, sai khác một tập không đáng kể.

*Một công thức cho nó.* Ánh xạ tuyến tính $x \mapsto (D(x), x_n)$ có định thức $1$. Vậy dưới $P_0$, cặp $(D, X_n)$ có mật độ $f(y + t \mathbf{1})$ tại $(u, t)$, trong đó $y = (u, 0)$. Ngoài ra $\delta_0(y + t \mathbf{1}) = \delta_0(y) + t$. Rủi ro hữu hạn cho $\int (\delta_0(y) + t)^2 f(y + t \mathbf{1}) \, dt < \infty$ với hầu mọi $u$, và với hầu mọi $u$ theo nghĩa của phân phối của $D$, tích phân của $f(y + t \mathbf{1})$ là dương và hữu hạn. Với những $u$ này, số $v(u) - \delta_0(y)$ là thương của $\int t \, f(y + t \mathbf{1}) \, dt$ và $\int f(y + t \mathbf{1}) \, dt$. Đặt $x = y + x_n \mathbf{1}$ và đổi biến $t = x_n - \theta$. Khi đó $y + t \mathbf{1} = x - \theta \mathbf{1}$, và
$$ \delta_0(x) - v(D(x)) = x_n - \frac{\int (x_n - \theta) \, f(x - \theta \mathbf{1}) \, d\theta}{\int f(x - \theta \mathbf{1}) \, d\theta} = \delta_P(x) . $$

*Tập $N$.* Tập này không đổi qua các phép tịnh tiến, nên nó được mô tả bằng $D$, và bước trước cho thấy $P_0(N) = 0$. Do đó $P_\theta(N) = P_0(N) = 0$. Theo phép đổi biến $\theta \mapsto \theta + c$, thương trong @eq:dcsn-pitman là đẳng biến bên ngoài $N$, và $x_n$ là đẳng biến. Lập luận tương tự với các phép tịnh tiến đúng cho tập không đáng kể trong khẳng định về tính duy nhất, vì hiệu của hai quy tắc đẳng biến chỉ phụ thuộc vào $D$.
:::

Quy tắc $\delta_P$ là **ước lượng Pitman** [@pitman1939]. Nó là quy tắc Bayes suy rộng đối với độ đo Lebesgue, một độ đo không đổi qua các phép tịnh tiến (@fig:dcsn-shifts).

::: figure fig:dcsn-shifts {fig=p7-dcsn-shifts width=0.8}
Năm giá trị (các điểm trên trục dưới) và hàm hợp lý $\theta \mapsto f(x - \theta \mathbf{1})$ của chúng với các sai số độc lập có mật độ $\frac12 e^{-\lvert t \rvert}$. Cũng năm giá trị đó sau phép tịnh tiến $5$ đơn vị, cùng hàm hợp lý của chúng. Đường cong di chuyển theo dữ liệu, và trọng tâm của nó, tức ước lượng Pitman (các đường thẳng đứng), cũng vậy.
:::

::: example ex:dcsn-pitman-two (Sai số chuẩn và sai số đều)
Với các sai số độc lập có phân phối $N(0, 1)$, $f(x - \theta \mathbf{1})$ là một hằng số đối với $\theta$ nhân với $e^{-n (\theta - \bar x)^2/2}$. Vậy $\delta_P = \bar X$.

Với các sai số độc lập có phân phối đều trên $(-\frac12, \frac12)$, $f(x - \theta \mathbf{1})$ bằng $1$ nếu $\max_i x_i - \frac12 < \theta < \min_i x_i + \frac12$, và bằng $0$ trong các trường hợp khác. Vậy $\delta_P$ là *điểm giữa của khoảng biến thiên* $\frac12 (\min_i X_i + \max_i X_i)$. Rủi ro của nó là $\frac{1}{2(n + 1)(n + 2)}$, còn trung bình có rủi ro $\frac{1}{12 n}$. Với $n = 5$, hai số này là $\frac{1}{84} = 0.0119$ và $\frac{1}{60} = 0.0167$.
:::

## Quy tắc đẳng biến tốt nhất là minimax

::: proposition prop:dcsn-pitman-minimax (Sai số có giá bị chặn) {lean="none: Mathlib không có ước lượng đẳng biến"}
Cho $f = 0$ bên ngoài $[-b, b]^n$ với một $b > 0$ nào đó. Khi đó $\delta_P$ là minimax trong số mọi quy tắc.
:::

::: proof
Quy tắc $X_n$ có rủi ro không quá $b^2$, nên áp dụng được @thm:dcsn-pitman. Gọi $R_0$ là rủi ro hằng của $\delta_P$. Với $M > 2b$, cho $\pi_M$ là tiên nghiệm đều trên $[-M, M]$, và cho $\delta_M$ là trung bình hậu nghiệm của nó. Nếu $\lvert x_n \rvert \le M - b$ thì $f(x - \theta \mathbf{1}) > 0$ đòi hỏi $\lvert x_n - \theta \rvert \le b$, nên $\lvert \theta \rvert \le M$. Với những $x \notin N$ như vậy, mật độ tiên nghiệm là hằng số ở nơi hàm hợp lý dương, và $\delta_M(x) = \delta_P(x)$. Nếu $\lvert \theta \rvert \le M - 2b$ thì $\lvert X_n \rvert \le M - b$ hầu chắc chắn dưới $P_\theta$. Do đó
$$ \begin{aligned} R_0 &\ge r(\pi_M) = \frac{1}{2M} \int_{-M}^{M} R(\theta, \delta_M) \, d\theta \\ &\ge \frac{1}{2M} \int_{-M + 2b}^{M - 2b} R_0 \, d\theta = \Big( 1 - \frac{2b}{M} \Big) R_0 . \end{aligned} $$ {#eq:dcsn-pitman-bound}
Vậy $r(\pi_M) \to R_0$ khi $M \to \infty$, và @thm:dcsn-minimax-limit chứng minh khẳng định.
:::

Điều này cũng đúng với mọi $f$ mà đối với nó một ước lượng đẳng biến nào đó có rủi ro hữu hạn (được phát biểu mà không chứng minh, [@lehmann1998]). Với các kiểm định, định lý Hunt-Stein có cùng ý tưởng này. Định lý đó được phát biểu trong Mục 4.7.

Quy tắc đẳng biến tốt nhất không nhất thiết chấp nhận được. Với dữ liệu chuẩn có phép tịnh tiến trong $\mathbb{R}^3$ và tổng sai số bình phương, đó là trung bình, và @thm:dcsn-james-stein cải thiện nó bằng một quy tắc không đẳng biến.

::: check chk:dcsn-equivariance
1. Những quy tắc nào sau đây là đẳng biến: giá trị lớn nhất, $\frac{1}{n + 1} \sum_i X_i$, trung bình cắt tỉa, quy tắc $\bar X + 1$?
2. Cho $n = 1$ và cho $\varepsilon$ có mômen bậc hai hữu hạn. Khi đó $\delta_P$ là gì?
3. Cho $\varepsilon$ có một mật độ với $\int \lvert t \rvert f(t) \, dt = \infty$ và $n = 1$. Giả thiết nào của @thm:dcsn-pitman không đúng?
:::
