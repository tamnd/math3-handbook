---
title: "Lời giải"
source: content/P7-mathematical-statistics/02-decision-theory/solutions.md
source_hash: "ace9c03d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dcsn-opening
1. Tại $p = \frac12$, độ chệch là $0$ và phương sai là $\frac{10/4}{144}$, nên sai số là $0.0174$. Tại $p = 0$, ước lượng luôn là $\frac{1}{12}$, và sai số là $\frac{1}{144} = 0.0069$.
2. Tại $p = \frac12$, sai số của nó là $0$. Một ước lượng không nơi nào kém hơn cũng có sai số $0$ tại đó, nên nó bằng $\frac12$ với mỗi $x$ trong $0, \ldots, 10$. Đó là cùng một ước lượng.
3. Như trong @eq:dcsn-ten-tosses, nó không phụ thuộc vào $p$: $\frac{100 \cdot \frac14}{110^2} = \frac{1}{484} = 0.00207$.
:::

::: answer chk:dcsn-risk
1. Theo @eq:dcsn-test-risk, $R(p) = p^n$ với $p \le \frac12$ và $R(p) = 1 - p^n$ với $p > \frac12$.
2. Khi biết $X$, mọi thứ tự của các mặt ngửa và mặt sấp có cùng xác suất, nên lần tung đầu tiên là ngửa với xác suất $X/n$. Quy tắc thu được là $X/n$. Rủi ro của nó là $\frac{p(1 - p)}{n}$, còn lần tung đầu tiên có rủi ro $p(1 - p)$.
3. Từ $\lvert a \rvert \le \lvert \theta \rvert + 1 + \lvert a - \theta \rvert^2$ và rủi ro hữu hạn, ta được $\int \int \lvert a \rvert \, \delta(x, da) \, P_\theta(dx) < \infty$. Tổn thất bình phương là lồi, và $A = \mathbb{R}^k$ cũng vậy.
:::

::: answer chk:dcsn-bayes
1. Phân phối hậu nghiệm có khối lượng $\frac23$ tại xác suất $\frac23$ và $\frac13$ tại $\frac13$. Với tổn thất bình phương, quy tắc Bayes cho trung bình của nó, $\frac49 + \frac19 = \frac59$. Kiểm định chọn xác suất $\frac23$.
2. Phân phối hậu nghiệm là khối lượng điểm tại $0$, và tổn thất hậu nghiệm của $a$ là $a^2$. Vậy các quy tắc Bayes là các quy tắc có $\delta(X) = 0$ $P_0$-hầu chắc chắn. Điều này cũng đúng $P_1$-hầu chắc chắn, vì các tập không đáng kể là như nhau. Theo phần 1 của @prop:dcsn-bayes-admissible chúng chấp nhận được, mặc dù chúng vô dụng với $\theta = 1$.
3. Trung vị của $N(\bar\theta, v)$ là $\bar\theta$. Một hằng số trong tổn thất không làm dời điểm cực tiểu, nên quy tắc thứ hai là trung bình hậu nghiệm.
:::

::: answer chk:dcsn-minimax
1. Không. Hàm $p(1 - p)$ tăng trên $[0, \frac14]$, nên rủi ro lớn nhất là $\frac{3}{16n}$. Chứng minh cho $\delta_n$ không còn dùng được, vì tiên nghiệm của nó có khối lượng bên ngoài $[0, \frac14]$. Với $n \ge 42$, số $\frac{3}{16n}$ nhỏ hơn $\frac{1}{4(\sqrt n + 1)^2}$, nên $\delta_n$ không phải là minimax ở đó.
2. Rủi ro Bayes là $0.3$, và rủi ro không nơi nào lớn hơn. Theo @thm:dcsn-minimax, quy tắc này là minimax, và $\pi$ là bất lợi nhất.
3. Phương sai và bình phương độ chệch cho $\frac{c^2 d \sigma^2}{n} + (1 - c)^2 \lvert \theta \rvert^2$. Biểu thức này không bị chặn với $c \ne 1$. Vậy chỉ $c = 1$ cho quy tắc minimax.
:::

::: answer chk:dcsn-admissibility
1. Phương sai là $\frac{j^2}{(1 + j)^2}$ và độ chệch là $-\frac{\theta}{1 + j}$. Rủi ro $\frac{j^2 + \theta^2}{(1 + j)^2}$ nhỏ hơn $1$ khi và chỉ khi $\theta^2 < 1 + 2j$.
2. Với $N(0, j)$, tính chất 2 không đúng: khối lượng của một tập bị chặn $U$ tiến đến $0$. Với $j \cdot N(0, j)$, tính chất 3 không đúng: hiệu là $\frac{j}{1 + j} \to 1$.
3. Không. Quy tắc $\max(X, 0)$ tốt hơn hẳn: với $\theta \ge 0$ nó không bao giờ xa $\theta$ hơn $X$, và nó gần hơn khi $X < 0$.
:::

::: answer chk:dcsn-stein
1. Lấy $g(x) = (c - 1) x$. Khi đó $\operatorname{div} g = (c - 1) d$ và $E_\theta \lvert g(X) \rvert^2 = (c - 1)^2 (d + \lvert \theta \rvert^2)$. Rủi ro là $d + 2(c - 1) d + (c - 1)^2 (d + \lvert \theta \rvert^2) = c^2 d + (1 - c)^2 \lvert \theta \rvert^2$, đúng như phương sai và độ chệch cho.
2. Số $d - 2$ là $0$, và quy tắc là chính $X$. Rủi ro của nó là $2$. Chứng minh dùng $E_\theta \lvert X \rvert^{-2} < \infty$, và điều này sai với $d = 2$. Không chứng minh nào khác giúp được, vì $X$ chấp nhận được với $d = 2$ (@exr:dcsn-plane).
3. Dùng định lý cho $X/\sigma$ rồi nhân với $\sigma$. Quy tắc là $\big( 1 - \frac{(d - 2) \sigma^2}{\lvert X \rvert^2} \big) X$, và rủi ro của nó tại $0$ là $2 \sigma^2$.
:::

::: answer chk:dcsn-finite
1. Tiên nghiệm $(\frac23, \frac13)$. Tại $X = 2$, hai tích của khối lượng tiên nghiệm và xác suất là $\frac23 \cdot \frac{6}{27}$ và $\frac13 \cdot \frac{12}{27}$, và chúng bằng nhau, nên cả hai câu trả lời đều tốt nhất. Tại $X = 3$, câu trả lời $\frac23$ tốt nhất, còn tại $X \le 1$ là câu trả lời $\frac13$. Cả hai quy tắc có rủi ro Bayes $\frac{7}{27}$.
2. Đó là các quy tắc với câu trả lời ngược lại, “nói $\frac23$ nếu $X < m$”. Điểm $(1, 1)$ không thuộc $S$. Một quy tắc có $R_1 = 1$ nói $\frac23$ với mọi $X$, và khi đó $R_2 = 0$.
3. Một quy tắc có thể chọn các câu trả lời trên hai giá một cách riêng biệt. Vậy $S = [0, 1]^2$ và $V = 0$. Mọi tiên nghiệm có $r(\pi) = 0 = V$, nên mọi tiên nghiệm đều bất lợi nhất.
:::

::: answer chk:dcsn-equivariance
1. Giá trị lớn nhất, trung bình cắt tỉa và $\bar X + 1$ là đẳng biến. Phép tịnh tiến theo $c$ chỉ thêm $\frac{n c}{n + 1}$ vào $\frac{1}{n + 1} \sum_i X_i$.
2. Các quy tắc đẳng biến là $X + c$. Quy tắc tốt nhất không có độ chệch, nên $\delta_P = X - \mathbb{E} \, \varepsilon$.
3. Mọi quy tắc đẳng biến là $X + c$, và $\mathbb{E}(\varepsilon + c)^2 = \infty$. Vậy không quy tắc đẳng biến nào có rủi ro hữu hạn.
:::

::: answer chk:dcsn-computing
1. Ta cần $\frac{\ln 2}{2N} \le 10^{-6}$, nên $N \ge 346{,}574$.
2. Chia mọi rủi ro cho $5$, và cuối cùng nhân $V_-$ và $V_+$ với $5$. Cận cho khoảng cách là $5 \sqrt{\ln k/(2N)}$.
3. Ta có $\lvert \tanh u \rvert < 1$ và $\tanh(u)/u \to 1$ khi $u \to 0$. Vậy $\delta_m(x)/x = m^2 \, \frac{\tanh(mx)}{mx} \to m^2$. Thừa số tốt nhất $c = \frac{m^2}{1 + m^2}$ gần bằng $m^2$ với $m$ nhỏ, nên hai quy tắc gần như trùng nhau với $m$ nhỏ và $x$ vừa phải.
:::

## Bài tập

::: solution exr:dcsn-half
Rủi ro là $(p - \frac12)^2$. Đặt $t = (p - \frac12)^2$, nên $p(1 - p) = \frac14 - t$. Khi đó $t < \frac{1}{n}(\frac14 - t)$ có nghĩa là $t < \frac{1}{4(n + 1)}$. Hằng số có rủi ro nhỏ hơn khi và chỉ khi $\lvert p - \frac12 \rvert < \frac{1}{2 \sqrt{n + 1}}$.
:::

::: solution exr:dcsn-weighted
Sau khi $X = x$, mật độ hậu nghiệm là một hằng số nhân với $p^x (1 - p)^{n - x}$. Vậy tổn thất hậu nghiệm của $a$ là một hằng số nhân với
$$ \int_0^1 (p - a)^2 \, p^{x - 1} (1 - p)^{n - x - 1} \, dp . $$
Với $1 \le x \le n - 1$, đây là một hằng số nhân với trung bình của $(p - a)^2$ dưới $\operatorname{Beta}(x, n - x)$. Nó nhỏ nhất tại trung bình $\frac{x}{n}$ của phân phối này.

Với $x = 0$, thừa số $p^{-1}$ làm tích phân vô hạn nếu $a \ne 0$. Với $a = 0$, tích phân là $\int_0^1 p (1 - p)^{n - 1} \, dp < \infty$. Vậy $a = 0 = \frac{x}{n}$ là điểm cực tiểu duy nhất. Tương tự, $a = 1$ là điểm cực tiểu duy nhất với $x = n$. Rủi ro của $X/n$ là $\frac{p(1 - p)/n}{p(1 - p)} = \frac1n$, nên rủi ro Bayes của nó hữu hạn, và theo @thm:dcsn-bayes nó là quy tắc Bayes.
:::

::: solution exr:dcsn-plus-one
Quy tắc $X$ có rủi ro $1$ với mọi $\theta$. Quy tắc $X + 1$ có phương sai $1$ và độ chệch $1$, nên rủi ro của nó là $2$ với mọi $\theta$.
:::

::: solution exr:dcsn-risk-set
Gọi $\phi_i$ là xác suất nói $2$ tại điểm $i$. Khi đó $R_1 = \frac12 (\phi_1 + \phi_2)$ và $R_2 = 1 - \frac12 (\phi_2 + \phi_3)$. Tám quy tắc không rút ngẫu nhiên cho các điểm $(0, 1)$, $(\frac12, 1)$, $(0, \frac12)$, $(\frac12, \frac12)$ hai lần, $(1, \frac12)$, $(\frac12, 0)$ và $(1, 0)$. Vậy $S$ là hình lục giác có các đỉnh $(0, \frac12)$, $(\frac12, 0)$, $(1, 0)$, $(1, \frac12)$, $(\frac12, 1)$ và $(0, 1)$.

Với $\phi_1 = 0$, $\phi_3 = 1$ và $\phi_2 = \frac12$, cả hai rủi ro là $\frac14$. Đối với tiên nghiệm $(\frac12, \frac12)$, rủi ro Bayes của một quy tắc là $\frac12 + \frac14 (\phi_1 - \phi_3) \ge \frac14$. Vậy giá trị là $\frac14$ và tiên nghiệm này là bất lợi nhất (@thm:dcsn-minimax). Quy tắc minimax nói $1$ tại điểm thứ nhất và $2$ tại điểm thứ ba, còn tại điểm thứ hai nó tung một đồng xu cân đối.
:::

::: solution exr:dcsn-weighted-minimax
Rủi ro của $X/n$ là $\frac1n$ với mọi $p \in (0, 1)$. Vậy nó bằng rủi ro Bayes của $X/n$ đối với tiên nghiệm đều, và $X/n$ là quy tắc Bayes đối với tiên nghiệm này. Theo @thm:dcsn-minimax, nó là minimax.
:::

::: solution exr:dcsn-constant-risk
Cho $\delta$ có rủi ro hằng $c < \infty$, và giả sử nó không phải là minimax. Khi đó có một quy tắc $\delta'$ với $\sup_\theta R(\theta, \delta') < c$. Vậy $R(\theta, \delta') < R(\theta, \delta)$ với mọi $\theta$. Khi đó $\delta'$ tốt hơn hẳn $\delta$, và $\delta$ không chấp nhận được.
:::

::: solution exr:dcsn-uniform-prior
Rủi ro Bayes của $X/n$ là $\int_0^1 \frac{p(1 - p)}{n} \, dp = \frac{1}{6n}$. Rủi ro Bayes của $\delta_n$ là rủi ro hằng $\frac{1}{4(\sqrt n + 1)^2}$ của nó. Số thứ nhất nhỏ hơn khi và chỉ khi $2 (\sqrt n + 1)^2 < 3 n$, tức là $\sqrt n \, (\sqrt{1.5} - 1) > 1$. Điều này có nghĩa là $\sqrt n > 4.449$ và $n > 19.8$, nên $n \ge 20$. Quy tắc tốt nhất đối với tiên nghiệm này là trung bình hậu nghiệm $\frac{X + 1}{n + 2}$.
:::

::: solution exr:dcsn-linex
Phân phối hậu nghiệm ứng với độ đo Lebesgue là $N(x, 1)$. Với $\vartheta$ có phân phối này, $\mathbb{E} \, e^{a - \vartheta} = e^{a - x + \frac12}$, nên tổn thất hậu nghiệm là
$$ \rho(a \mid x) = e^{a - x + \frac12} - (a - x) - 1 . $$
Đạo hàm $e^{a - x + \frac12} - 1$ của nó bằng $0$ tại $a = x - \frac12$ và tăng, nên đây là điểm cực tiểu.

Đặt $Z = X - \theta$, có phân phối $N(0, 1)$. Quy tắc $X - \frac12$ có rủi ro $\mathbb{E} \, e^{Z - \frac12} + \frac12 - 1 = \frac12$. Quy tắc $X$ có rủi ro $\mathbb{E} \, e^Z - 1 = e^{\frac12} - 1 = 0.649$. Cả hai số đều không phụ thuộc vào $\theta$, nên $X - \frac12$ tốt hơn hẳn, và $X$ không chấp nhận được.
:::

::: solution exr:dcsn-affine
Rủi ro là $a^2 + \big( (a - 1) \theta + b \big)^2$. Với $a > 1$, nó ít nhất là $a^2 > 1$, nên $X$ tốt hơn hẳn.

Cho $a < 0$ và $c = \frac{b}{1 - a}$. Khi đó $(a - 1) \theta + b = -(1 - a)(\theta - c)$, và $1 - a > 1$. Vậy rủi ro là $a^2 + (1 - a)^2 (\theta - c)^2 > (\theta - c)^2$, trong đó vế phải là rủi ro của quy tắc hằng $c$.
:::

::: solution exr:dcsn-quantile
Cho $q$ là một $\alpha$-phân vị của phân phối hậu nghiệm $\Pi$: $\Pi(\theta \le q) \ge \alpha$ và $\Pi(\theta \ge q) \ge 1 - \alpha$. Mọi tổn thất hậu nghiệm đều hữu hạn, vì $\Pi$ có trung bình. Cho $a > q$. Hiệu $L(\theta, a) - L(\theta, q)$ là $(1 - \alpha)(a - q)$ với $\theta \le q$. Với $\theta > q$, nó ít nhất là $-\alpha (a - q)$: khi $q < \theta < a$ nó là $(a - \theta) - \alpha (a - q)$, và khi $\theta \ge a$ nó là $-\alpha(a - q)$. Vậy
$$ \begin{aligned} \rho(a) - \rho(q) &\ge (a - q) \big( (1 - \alpha) \, \Pi(\theta \le q) - \alpha \, \Pi(\theta > q) \big) \\ &= (a - q) \big( \Pi(\theta \le q) - \alpha \big) \ge 0 . \end{aligned} $$
Với $a < q$, lập luận như trên với hai phía đổi chỗ cho nhau, ta được $\rho(a) - \rho(q) \ge (q - a) \big( \Pi(\theta \ge q) - (1 - \alpha) \big) \ge 0$.
:::

::: solution exr:dcsn-common-mean
Cho $O$ là một ma trận trực giao có hàng đầu là $\frac{1}{\sqrt d} (1, \ldots, 1)$, và đặt $U = OX$. Khi đó $U$ có phân phối $N(O \theta, \mathbf{1}_d)$. Tọa độ thứ nhất của $U$ là $U_1 = \sqrt d \, \bar X$, và $O(\bar X \mathbf{1}) = (U_1, 0, \ldots, 0)$. Vậy $OY = (0, U')$ với $U' = (U_2, \ldots, U_d)$, và $\lvert Y \rvert = \lvert U' \rvert$.

Phép quay $O$ bảo toàn tổng sai số bình phương. Nó biến quy tắc thành $U_1$ cho tọa độ thứ nhất và $\big( 1 - \frac{d - 3}{\lvert U' \rvert^2} \big) U'$ cho $d - 1$ tọa độ còn lại. Phần thứ nhất có rủi ro $1$. Phần thứ hai là quy tắc James-Stein với số chiều $d - 1 \ge 3$, vì $(d - 1) - 2 = d - 3$. Theo @thm:dcsn-james-stein, rủi ro của nó là $(d - 1) - (d - 3)^2 E_\theta \lvert U' \rvert^{-2}$. Tổng là $d - (d - 3)^2 E_\theta \lvert Y \rvert^{-2} < d$.
:::

::: solution exr:dcsn-exponential
Đặt $x_{(1)} = \min_i x_i$. Hàm hợp lý là $e^{n \theta - \sum_i x_i}$ với $\theta < x_{(1)}$ và $0$ trong các trường hợp khác. Chia cho tích phân của nó, ta được $n \, e^{-n (x_{(1)} - \theta)}$. Vậy $x_{(1)} - \theta$ có phân phối mũ với trung bình $\frac1n$ dưới phân phối này, và $\delta_P = X_{(1)} - \frac1n$.

Dưới $P_\theta$, biến $X_{(1)} - \theta$ là giá trị nhỏ nhất của $n$ biến độc lập có phân phối mũ. Nó có phân phối mũ với trung bình $\frac1n$ và phương sai $\frac{1}{n^2}$. Vậy rủi ro của $\delta_P$ là $\frac{1}{n^2}$. Quy tắc $\bar X - 1$ đẳng biến và có rủi ro $\frac1n$, lớn gấp $n$ lần.
:::

::: solution exr:dcsn-not-closed
Cho $\Theta = \{1, 2\}$, $A = (0, 1]$, $L(1, a) = 1 + a$ và $L(2, a) = 1$, và cho $P_1 = P_2$. Nếu trung bình của hành động của một quy tắc là $s$ thì vectơ rủi ro của nó là $(1 + s, 1)$. Ở đây $s \in (0, 1]$, và mọi $s$ như vậy đều có thể xảy ra. Vậy $S = \{(1 + s, 1) : 0 < s \le 1\}$, và tập này không đóng.

Rủi ro lớn nhất là $1 + s$. Cận dưới đúng của nó là $V = 1$, và không quy tắc nào đạt được. Quy tắc hằng $\frac{s}{2}$ tốt hơn hẳn một quy tắc có trung bình $s$. Vậy không quy tắc nào chấp nhận được.
:::

::: solution exr:dcsn-plane
*Phần 1.* Nếu $h = 0$ thì cả hai vế là $0$. Trong trường hợp còn lại, $m > 0$ ở mọi nơi. Ta được phép lấy đạo hàm dưới dấu tích phân, vì $h$ bị chặn và bằng $0$ bên ngoài một hình tròn. Từ $\nabla_x \varphi(x - \theta) = (\theta - x) \, \varphi(x - \theta)$ ta được
$$ \nabla m(x) = \int (\theta - x) \, \varphi(x - \theta) \, h(\theta)^2 \, d\theta = m(x) \big( \delta_\pi(x) - x \big) , $$
trong đó $\delta_\pi$ là trung bình hậu nghiệm. Vậy $\delta_\pi(x) = x + \frac{\nabla m(x)}{m(x)}$. Theo @eq:dcsn-posterior-mean, tổn thất hậu nghiệm của $x$ lớn hơn tổn thất hậu nghiệm của $\delta_\pi(x)$ một lượng $\lvert x - \delta_\pi(x) \rvert^2$. Lấy tích phân với mật độ $m$ như trong @eq:dcsn-bayes-exchange:
$$ r(\pi, X) - r(\pi) = \int \frac{\lvert \nabla m(x) \rvert^2}{m(x)} \, dx . $$

Hàm $h^2$ là Lipschitz và bằng $0$ bên ngoài một hình tròn. Tích phân từng phần theo mỗi tọa độ chuyển đạo hàm từ $\varphi$ sang $h^2$:
$$ \nabla m(x) = \int \varphi(x - \theta) \, \nabla (h^2)(\theta) \, d\theta = 2 \int \varphi(x - \theta) \, h(\theta) \, \nabla h(\theta) \, d\theta . $$
Theo bất đẳng thức Cauchy-Schwarz, $\lvert \nabla m(x) \rvert^2 \le 4 \, m(x) \int \varphi(x - \theta) \lvert \nabla h(\theta) \rvert^2 \, d\theta$. Chia cho $m(x)$ và lấy tích phân theo $x$. Vì $\int \varphi(x - \theta) \, dx = 1$, định lý Tonelli cho cận $4 \int \lvert \nabla h \rvert^2 \, d\theta$.

*Phần 2.* Cho $j \ge 2$, và cho $\pi_j$ có mật độ $h_j^2$. Hàm $h_j$ là Lipschitz, với $\lvert \nabla h_j(\theta) \rvert = \frac{1}{\lvert \theta \rvert \ln j}$ khi $1 < \lvert \theta \rvert < j$, và $0$ khi $\lvert \theta \rvert < 1$ và khi $\lvert \theta \rvert > j$. Trong tọa độ cực,
$$ r(\pi_j, X) - r(\pi_j) \le 4 \int_1^j \frac{2 \pi r}{r^2 (\ln j)^2} \, dr = \frac{8 \pi}{\ln j} \to 0 . $$
Đây là tính chất 3 của @thm:dcsn-blyth. Tính chất 1 đúng, vì rủi ro của $X$ là $2$ và $\pi_j$ có khối lượng hữu hạn. Với $\theta$ cố định, số $h_j(\theta)$ tăng theo $j$ và tiến đến $1$. Cho $U$ mở và khác rỗng. Khi đó $\pi_{j_0}(U) > 0$ với một $j_0$ nào đó, và $\pi_j(U) \ge \pi_{j_0}(U)$ với $j \ge j_0$. Đây là tính chất 2.

Còn phải chứng tỏ rằng các hàm rủi ro hữu hạn là liên tục. Chứng minh của @thm:dcsn-mean-admissible cũng dùng được ở đây. Với $\theta$ trong một hình vuông, hàm lồi $\theta \mapsto e^{\langle \theta, x \rangle}$ không vượt quá tổng các giá trị của nó tại bốn đỉnh. Vậy hàm dưới dấu tích phân của rủi ro tại $\theta$ không vượt quá một hằng số nhân với tổng các hàm dưới dấu tích phân tại các đỉnh, cộng với một hàm khả tích. Hội tụ bị trội cho tính liên tục, và $X$ chấp nhận được.
:::

::: solution exr:dcsn-three-points
Hàm `ThreePoints(1.5)` tìm $w$ bằng phương pháp chia đôi, với các rủi ro từ `MeanRisk`. Kết quả là $w = 0.3117$. Khi đó các rủi ro tại $0$ và tại $\pm 1.5$ đều là $0.5562$. Trên một lưới gồm $601$ điểm của $[0, 1.5]$, không có rủi ro nào lớn hơn, và theo tính đối xứng, điều này cũng đúng trên $[-1.5, 0]$.

Vậy rủi ro không nơi nào vượt quá rủi ro Bayes $0.5562$. Theo @thm:dcsn-minimax, quy tắc này là minimax và tiên nghiệm là bất lợi nhất, trong chừng mực mà một phép tính trên lưới có thể chỉ ra. Quy tắc $cX$ tốt nhất có rủi ro lớn nhất $0.6923$.
:::

::: solution exr:dcsn-lean
Vế trái của `hd` là $c$, vì tiên nghiệm có tổng $1$. Vế phải là một trung bình của các rủi ro của `e`, nên nó không vượt quá rủi ro lớn nhất.

```lean
example {Θ D : Type*} [Fintype Θ] [Nonempty Θ] (R : Θ → D → ℝ) (p : Θ → ℝ)
    (hp : ∀ t, 0 ≤ p t) (hsum : ∑ t, p t = 1) (d : D) (c : ℝ) (hc : ∀ t, R t d = c)
    (hd : ∀ e, ∑ t, p t * R t d ≤ ∑ t, p t * R t e) (e : D) :
    ⨆ t, R t d ≤ ⨆ t, R t e := by
  have h1 : ∑ t, p t * R t d = c := by simp [hc, ← Finset.sum_mul, hsum]
  have h2 : ∀ t, R t e ≤ ⨆ t, R t e := le_ciSup (Set.finite_range _).bddAbove
  have h3 : ∑ t, p t * R t e ≤ ⨆ t, R t e := by
    calc ∑ t, p t * R t e ≤ ∑ t, p t * ⨆ t, R t e :=
          Finset.sum_le_sum fun t _ ↦ mul_le_mul_of_nonneg_left (h2 t) (hp t)
      _ = _ := by rw [← Finset.sum_mul, hsum, one_mul]
  calc ⨆ t, R t d = c := by simp [hc]
    _ ≤ _ := h1 ▸ (hd e).trans h3
```
:::
