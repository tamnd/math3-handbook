---
title: "Hiện tượng Stein"
source: content/P7-mathematical-statistics/02-decision-theory/06-dcsn-stein.md
source_hash: "5b04e3e9"
translator: agent
reviewed_by: ""
---

Cho $X$ có phân phối $N(\theta, \mathbf{1}_d)$ với $\theta \in \mathbb{R}^d$, và cho tổn thất là tổng sai số bình phương $\lvert a - \theta \rvert^2 = \sum_i (a_i - \theta_i)^2$. Quy tắc $X$ có rủi ro $d$. Năm 1956 Charles Stein chứng minh rằng nó không chấp nhận được với $d \ge 3$ [@stein1956a]. Về sau ông và Willard James đưa ra công thức của một quy tắc tốt hơn hẳn. Ta chứng minh định lý của họ bằng một đồng nhất thức của Stein [@stein1981].

## Đồng nhất thức Stein

Với $d = 1$, đồng nhất thức này là một lần tích phân từng phần: $\varphi_0'(x) = -x \, \varphi_0(x)$, nên $\int x \, g(x) \, \varphi_0(x) \, dx = \int g'(x) \, \varphi_0(x) \, dx$. Ta cần nó cho một hàm không trơn tại một điểm của $\mathbb{R}^d$, vì vậy các giả thiết là quan trọng.

::: lemma lem:dcsn-stein-identity (Đồng nhất thức Stein) {lean="none: Mathlib có tích phân từng phần, nhưng không có đồng nhất thức này cho phân phối chuẩn"}
Cho $X$ có phân phối $N(\theta, \mathbf{1}_d)$, và cho $g \colon \mathbb{R}^d \to \mathbb{R}^d$ đo được. Giả sử với mỗi $i = 1, \ldots, d$:

1. trên hầu mọi đường thẳng song song với trục thứ $i$, $g_i$ [[absolutely-continuous-function|liên tục tuyệt đối]] trên mỗi khoảng bị chặn;
2. $\partial_i g_i(X)$ và $(X_i - \theta_i) \, g_i(X)$ khả tích.

Khi đó, với độ phân kỳ $\operatorname{div} g = \sum_i \partial_i g_i$,
$$ E_\theta \langle X - \theta, g(X) \rangle = E_\theta \operatorname{div} g(X) . $$ {#eq:dcsn-stein-identity}
Nếu ngoài ra $E_\theta \lvert g(X) \rvert^2 < \infty$ thì nửa sau của điều kiện 2 tự động đúng, và
$$ E_\theta \lvert X + g(X) - \theta \rvert^2 = d + E_\theta \big( 2 \operatorname{div} g(X) + \lvert g(X) \rvert^2 \big) . $$ {#eq:dcsn-stein-risk}
:::

::: proof
Theo 1, đạo hàm riêng $\partial_i g_i$ tồn tại tại hầu mọi điểm của $\mathbb{R}^d$.

*Một đường thẳng.* Cho $h \colon \mathbb{R} \to \mathbb{R}$ liên tục tuyệt đối trên mỗi khoảng bị chặn, cho $s \in \mathbb{R}$ và $w(t) = \varphi_0(t - s)$, và cho $h' w$ và $(t - s) h w$ khả tích trên $\mathbb{R}$. Khi đó $hw$ liên tục tuyệt đối trên các khoảng bị chặn, với đạo hàm $h' w - (t - s) h w$. Vậy với $a < b$, @thm:ldiff-ftc cho
$$ h(b) w(b) - h(a) w(a) = \int_a^b \big( h'(t) - (t - s) h(t) \big) w(t) \, dt . $$ {#eq:dcsn-one-line}
Khi $b \to \infty$, vế phải hội tụ, nên $h(b) w(b)$ có giới hạn. Nếu giới hạn khác $0$ thì $\lvert (t - s) h(t) w(t) \rvert$ lớn hơn một hằng số dương với mọi $t$ đủ lớn, và nó không khả tích. Vậy giới hạn là $0$. Tương tự, $h(a) w(a) \to 0$ khi $a \to -\infty$. Do đó $\int h' w = \int (t - s) h w$.

*Mọi đường thẳng.* Cố định $i$. Mật độ của $X$ là tích của các $\varphi_0(x_k - \theta_k)$. Theo 2 và định lý Fubini (@thm:fub-fubini), trên hầu mọi đường thẳng song song với trục thứ $i$, hàm $h(t) = g_i(x_1, \ldots, t, \ldots, x_d)$ thỏa mãn các giả thiết của bước đầu với $s = \theta_i$. Vậy hai tích phân trên đường thẳng đó bằng nhau. Lấy tích phân theo các tọa độ khác, ta được $E_\theta (X_i - \theta_i) g_i(X) = E_\theta \, \partial_i g_i(X)$, rồi cộng theo $i$.

*Rủi ro.* Nếu $E_\theta \lvert g(X) \rvert^2 < \infty$ thì $(X_i - \theta_i) g_i(X)$ là tích của hai biến có mômen bậc hai hữu hạn, nên nó khả tích. Khai triển $\lvert (X - \theta) + g(X) \rvert^2$ và dùng @eq:dcsn-stein-identity cho số hạng ở giữa.
:::

Không thể rút gọn điều kiện 2 của **đồng nhất thức Stein** thành tính khả tích của $\partial_i g_i(X)$. Với $d = 2$ và $g(x) = (c(x_2), 0)$, độ phân kỳ bằng $0$. Nếu $c(X_2)$ không khả tích, chẳng hạn $c(x_2) = e^{x_2^2}$, thì vế trái của @eq:dcsn-stein-identity không có nghĩa.

Vế phải của @eq:dcsn-stein-risk là trung bình của $d + 2 \operatorname{div} g(X) + \lvert g(X) \rvert^2$, và đại lượng này không chứa $\theta$. Vậy dữ liệu cho một ước lượng không chệch của rủi ro của quy tắc.

## Định lý James-Stein

Rủi ro nhỏ hơn $d$ nếu $2 \operatorname{div} g + \lvert g \rvert^2 < 0$ ở mọi nơi. Điều này đúng với một hàm $g$ thích hợp có dạng $-c x/\lvert x \rvert^2$.

::: theorem thm:dcsn-james-stein (James và Stein) {lean="none: Mathlib không có ước lượng cho trung bình chuẩn"}
Cho $X$ có phân phối $N(\theta, \mathbf{1}_d)$ với $d \ge 3$. Quy tắc
$$ \delta_{JS}(X) = \Big( 1 - \frac{d - 2}{\lvert X \rvert^2} \Big) X , \qquad \delta_{JS}(0) = 0 , $$ {#eq:dcsn-james-stein}
có rủi ro
$$ R(\theta, \delta_{JS}) = d - (d - 2)^2 \, E_\theta \lvert X \rvert^{-2} < d \qquad \text{với mọi } \theta \in \mathbb{R}^d . $$ {#eq:dcsn-james-stein-risk}
Vậy $X$ không chấp nhận được. Tại $\theta = 0$, rủi ro của $\delta_{JS}$ là $2$, với mọi $d \ge 3$.
:::

::: proof
*Một trung bình hữu hạn.* Mật độ của $X$ không vượt quá $1$. Trong tọa độ cực, tích phân của $\lvert x \rvert^{-2}$ trên hình cầu đơn vị là một hằng số nhân với $\int_0^1 r^{d - 3} \, dr$, và tích phân này hữu hạn với $d \ge 3$. Bên ngoài hình cầu, $\lvert x \rvert^{-2} \le 1$. Vậy $E_\theta \lvert X \rvert^{-2} < \infty$, và nó dương.

*Các giả thiết của bổ đề.* Đặt $g(x) = -(d - 2) x/\lvert x \rvert^2$ và $g(0) = 0$. Một đường thẳng song song với một trục và không chứa $0$ nằm trong tập mà trên đó $g$ trơn, nên điều kiện 1 đúng. Với $x \ne 0$,
$$ \begin{aligned} \partial_i g_i(x) &= -(d - 2) \Big( \frac{1}{\lvert x \rvert^2} - \frac{2 x_i^2}{\lvert x \rvert^4} \Big) , \\ \operatorname{div} g(x) &= -\frac{(d - 2)^2}{\lvert x \rvert^2} , \\ \lvert g(x) \rvert^2 &= \frac{(d - 2)^2}{\lvert x \rvert^2} . \end{aligned} $$
Mọi hàm này đều có giá trị tuyệt đối không quá $(d - 2)^2/\lvert x \rvert^2$. Vậy $\partial_i g_i(X)$ khả tích, và $E_\theta \lvert g(X) \rvert^2 < \infty$. Bây giờ @eq:dcsn-stein-risk trở thành @eq:dcsn-james-stein-risk.

*Giá trị tại $0$.* Cho $\theta = 0$ và dùng @eq:dcsn-stein-identity cho $x/\lvert x \rvert^2$. Vế trái là $E_0 \, 1 = 1$, và vế phải là $(d - 2) E_0 \lvert X \rvert^{-2}$. Vậy $E_0 \lvert X \rvert^{-2} = \frac{1}{d - 2}$, và rủi ro là $d - (d - 2) = 2$.
:::

Đây là **ước lượng James-Stein**. Một **ước lượng co** là một ước lượng dời dữ liệu về phía một điểm cố định hoặc về phía một tập, ở đây là về phía $0$. Với mỗi $v \in \mathbb{R}^d$, quy tắc $v + \delta_{JS}(X - v)$ có rủi ro dưới $d$ với mọi $\theta$, và phần lợi lớn nếu $\theta$ ở gần $v$.

Để tính rủi ro, ta dùng việc $\lvert X \rvert^2$ có [[noncentral-chi-squared-distribution|phân phối khi bình phương không trung tâm]], là một hỗn hợp theo một biến Poisson $K$ có trung bình $\frac12 \lvert \theta \rvert^2$ (@prop:nlm-noncentral-mean). Khi biết $K = k$, đó là một phân phối khi bình phương với $d + 2k$ bậc tự do, và bước cuối của chứng minh, với $d + 2k$ thay cho $d$, cho trung bình của nghịch đảo của nó. Vậy
$$ E_\theta \lvert X \rvert^{-2} = E \, \frac{1}{d - 2 + 2K} \ge \frac{1}{d - 2 + \lvert \theta \rvert^2} , $$ {#eq:dcsn-poisson}
trong đó bất đẳng thức là bất đẳng thức Jensen. Bảng sau cho rủi ro với $d = 10$ theo công thức này. Quy tắc $X$ có rủi ro $10$.

| $\lvert \theta \rvert^2$ | $0$ | $5$ | $10$ | $20$ | $40$ | $100$ |
| --- | --- | --- | --- | --- | --- | --- |
| rủi ro của $\delta_{JS}$ | $2.00$ | $4.78$ | $6.21$ | $7.59$ | $8.62$ | $9.40$ |

Với $d = 3$, rủi ro là $2.00$ tại $\theta = 0$ và $2.59$ tại $\lvert \theta \rvert^2 = 3$.

Thừa số này từ đâu mà có? Giả sử $\theta$ có tiên nghiệm $N(0, \tau^2 \mathbf{1}_d)$. Quy tắc Bayes là $\big( 1 - \frac{1}{1 + \tau^2} \big) X$. Nếu không biết $\tau^2$, ta có thể ước lượng nó. Dưới tiên nghiệm này $X$ có phân phối $N(0, (1 + \tau^2) \mathbf{1}_d)$, và theo giá trị tại $0$, trung bình của $\frac{d - 2}{\lvert X \rvert^2}$ là $\frac{1}{1 + \tau^2}$. Vậy $\delta_{JS}$ là quy tắc Bayes với một ước lượng không chệch của thừa số chưa biết.

## Một thừa số không bao giờ âm

Nếu $\lvert X \rvert^2 < d - 2$ thì thừa số trong @eq:dcsn-james-stein âm. Tốt hơn là dừng ở $0$.

::: proposition prop:dcsn-positive-part (Phần dương) {lean="none: Mathlib không có ước lượng cho trung bình chuẩn"}
Cho $d \ge 3$, và đặt $\delta_+(X) = \max\big( 0, \, 1 - \frac{d - 2}{\lvert X \rvert^2} \big) X$. Khi đó $R(\theta, \delta_+) < R(\theta, \delta_{JS})$ với mọi $\theta \in \mathbb{R}^d$.
:::

::: proof
Đặt $u(x) = \frac{d - 2}{\lvert x \rvert^2} - 1$ và $B = \{x : 0 < \lvert x \rvert^2 < d - 2\}$. Trên $B$ ta có $u > 0$, $\delta_{JS}(x) = -u(x) x$ và $\delta_+(x) = 0$. Bên ngoài $B$, hai quy tắc trùng nhau hầu khắp nơi. Vậy
$$ \begin{aligned} R(\theta, \delta_{JS}) - R(\theta, \delta_+) &= E_\theta \, \mathbf{1}_B(X) \big( \lvert u(X) X + \theta \rvert^2 - \lvert \theta \rvert^2 \big) \\ &= E_\theta \, \mathbf{1}_B(X) \big( u(X)^2 \lvert X \rvert^2 + 2 u(X) \langle X, \theta \rangle \big) . \end{aligned} $$
Mọi số hạng đều khả tích, vì $u(x) \lvert x \rvert \le (d - 2)/\lvert x \rvert$ trên $B$. Số hạng thứ nhất có trung bình dương. Với số hạng thứ hai, $B$ và $u$ không đổi qua $x \mapsto -x$. Mật độ $p_\theta$ của $X$ thỏa mãn $p_\theta(x) = q(x) \, e^{\langle x, \theta \rangle}$ với một hàm chẵn $q > 0$. Lấy trung bình của tích phân theo $x$ và theo $-x$:
$$ E_\theta \, \mathbf{1}_B(X) \, u(X) \langle X, \theta \rangle = \frac12 \int_B u(x) \, q(x) \, \langle x, \theta \rangle \big( e^{\langle x, \theta \rangle} - e^{-\langle x, \theta \rangle} \big) \, dx \ge 0 , $$
vì $s (e^s - e^{-s}) \ge 0$ với mỗi số thực $s$. Vậy hiệu của hai rủi ro là dương, kể cả khi $\theta = 0$.
:::

Tại $\theta = 0$, rủi ro giảm từ $2$ xuống $1.26$ với $d = 10$ và xuống $1.60$ với $d = 3$. @fig:dcsn-stein-risk cho thấy cả hai quy tắc. Quy tắc $\delta_+$ cũng không chấp nhận được (được phát biểu mà không chứng minh, theo [@brown1971a]): một quy tắc chấp nhận được cho bài toán này là một hàm trơn của $x$, còn $\delta_+$ bị gãy tại $\lvert x \rvert^2 = d - 2$.

::: figure fig:dcsn-stein-risk {fig=p7-dcsn-stein-risk width=1.0 panels=2}
Rủi ro của ba quy tắc cho một trung bình chuẩn trong $\mathbb{R}^d$, theo $\lvert \theta \rvert^2$: quan sát $X$ (đường thẳng ở độ cao $d$), quy tắc James-Stein (nét liền) và phần dương của nó (nét đứt). (a) $d = 3$. (b) $d = 10$.
:::

## Mười tám cầu thủ đánh bóng

::: example ex:dcsn-players (Tỉ lệ đánh trúng)
Bradley Efron và Carl Morris lấy tỉ lệ đánh trúng của 18 cầu thủ bóng chày sau 45 lượt đánh đầu tiên của họ trong mùa giải 1970 [@efronmorris1975]. Bài toán là dự đoán tỉ lệ $p_i$ của mỗi cầu thủ trong phần còn lại của mùa. Tỉ lệ đánh trúng là số lần đánh trúng chia cho số lượt đánh. Nếu một cầu thủ có xác suất đánh trúng $q_i$ trong mỗi lượt thì $y_i$ có phương sai $q_i(1 - q_i)/45$, và gần có phân phối chuẩn. Tỉ lệ $p_i$ trong rất nhiều lượt đánh về sau được dùng thay cho $q_i$ chưa biết.

Trung bình của 18 tỉ lệ là $\bar y = 0.265$. Với $v = \bar y (1 - \bar y)/45$ làm phương sai của mọi $y_i$, các giá trị đã co lại là
$$ z_i = \bar y + c \, (y_i - \bar y) , \qquad c = 1 - \frac{(18 - 3) \, v}{\sum_i (y_i - \bar y)^2} = 0.212 . $$ {#eq:dcsn-players}
Số $d - 2$ được thay bằng $d - 3$, vì $\bar y$ đến từ chính dữ liệu đó (@exr:dcsn-common-mean). Đây là phép tính trong bài báo năm 1977 của họ [@efronmorris1977]. Với Roberto Clemente, người có $0.400$, phép tính cho $0.294$, và ông đạt $0.346$ trong phần còn lại của mùa. Với Thurman Munson, $0.178$ trở thành $0.247$, và ông đạt $0.316$.

Tổng các sai số bình phương là $\sum_i (y_i - p_i)^2 = 0.075$ với các tỉ lệ ban đầu và $\sum_i (z_i - p_i)^2 = 0.021$ với các tỉ lệ đã co lại. (Bài báo in $0.077$ và $0.022$. Ta tính từ bảng có ba chữ số thập phân.) Số $z_i$ gần $p_i$ hơn $y_i$ với 16 trong 18 cầu thủ. @fig:dcsn-players cho thấy tất cả.
:::

::: figure fig:dcsn-players {fig=p7-dcsn-players width=0.75}
Ba số cho mỗi cầu thủ trong 18 cầu thủ, được nối bằng các đoạn thẳng: tỉ lệ $y_i$ sau 45 lượt đánh (trên), giá trị đã co lại $z_i$ (giữa), và tỉ lệ $p_i$ trong phần còn lại của mùa (dưới). Đường thẳng đứng nét chấm là trung bình chung $0.265$. Hai cầu thủ mà với họ $y_i$ gần $p_i$ hơn có các đoạn nét đứt. Các cầu thủ có cùng $y_i$ dùng chung một điểm.
:::

::: pitfall pit:dcsn-one-coordinate (Phần lợi nằm ở tổng)
Hiện tượng Stein là một khẳng định về tổng sai số bình phương. Sai số của một tọa độ có thể tăng. Cho $d = 10$ và $\theta = (3, 0, \ldots, 0)$. Rủi ro $E_\theta (\delta_{JS}(X)_1 - \theta_1)^2$ của tọa độ thứ nhất là $2.84$, còn $X_1$ có rủi ro $1$. Một tọa độ ở xa $0$, trong khi các tọa độ khác ở gần $0$, phải trả giá cho phần lợi của các tọa độ còn lại.
:::

::: check chk:dcsn-stein
1. Dùng @eq:dcsn-stein-risk để tìm rủi ro của $cX$ với một số thực $c$. So sánh với phép tính trực tiếp.
2. Với $d = 2$, công thức @eq:dcsn-james-stein cho điều gì? Vì sao định lý không nói gì về $d = 2$?
3. Cho $X$ có phân phối $N(\theta, \sigma^2 \mathbf{1}_d)$ với $\sigma^2$ đã biết. Viết quy tắc James-Stein và rủi ro của nó tại $\theta = 0$.
:::
