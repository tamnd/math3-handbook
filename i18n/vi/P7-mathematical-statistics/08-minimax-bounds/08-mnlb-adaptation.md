---
title: "Một quy tắc không biết độ trơn"
source: content/P7-mathematical-statistics/08-minimax-bounds/08-mnlb-adaptation.md
source_hash: "168646ec"
translator: agent
reviewed_by: ""
---

Phép chiếu của Mục 8.7 cần $\beta$ và $Q$, nhưng không ai biết hai số này. Một **ước lượng thích nghi** cho một họ các lớp không dùng thông tin về lớp, và rủi ro lớn nhất của nó trên mỗi lớp đạt tốc độ minimax.

## Ngưỡng mềm

Cho $y_j = \theta_j + \xi_j$ với $j = 1, \ldots, d$, với các $\xi_j \sim N(0, 1)$ độc lập. Một *ngưỡng mềm* dời mỗi số một đoạn $\lambda$ về phía $0$ và dừng lại tại đó:
$$ s_\lambda(y) = \operatorname{sgn}(y) \, (\lvert y \rvert - \lambda)_+ . $$ {#eq:mnlb-soft}

Giả sử có ai đó mách trước cho ta, với mỗi $j$, nên giữ $y_j$ hay nên lấy $0$. Người mách nước lý tưởng này được gọi là một *oracle*. Sai số của hai cách chọn là $1$ và $\theta_j^2$. Vậy với sự giúp đỡ này, rủi ro là $\sum_j \min(\theta_j^2, 1)$. Một **bất đẳng thức oracle** so sánh rủi ro của một quy tắc thật với rủi ro khi có sự giúp đỡ như vậy.

::: theorem thm:mnlb-oracle (Bất đẳng thức oracle cho ngưỡng mềm) {lean="none: Mathlib có phân phối chuẩn, nhưng không có rủi ro này"}
Cho $d \ge 2$ và $\lambda = \sqrt{2 \ln d}$. Khi đó với mỗi $\theta \in \mathbb{R}^d$
$$ E \sum_{j=1}^d \big( s_\lambda(y_j) - \theta_j \big)^2 \le (2 \ln d + 1) \Big( 1 + \sum_{j=1}^d \min(\theta_j^2, 1) \Big) . $$ {#eq:mnlb-oracle}
:::

::: proof
Đặt $\rho(\theta) = E(s_\lambda(\theta + \xi) - \theta)^2$ cho một tọa độ. Theo tính đối xứng, có thể giả sử $\theta \ge 0$. Ta chỉ ra rằng $\rho(\theta) \le (\lambda^2 + 1) \big( \frac1d + \min(\theta^2, 1) \big)$, rồi lấy tổng theo $j$ để được khẳng định.

*Rủi ro tăng, nhưng không nhanh hơn $\theta^2$.* Với mật độ $\varphi$ của $N(0, 1)$ ta có
$$ \begin{aligned} \rho(\theta) = {} & \int_{\lambda - \theta}^\infty (\xi - \lambda)^2 \varphi(\xi) \, d\xi + \int_{-\infty}^{-\lambda - \theta} (\xi + \lambda)^2 \varphi(\xi) \, d\xi \\ & + \theta^2 P(\lvert \theta + \xi \rvert \le \lambda) . \end{aligned} $$ {#eq:mnlb-soft-risk}
Tại cả hai đầu mút, các hàm dưới dấu tích phân bằng $\theta^2 \varphi$. Vậy trong đạo hàm, mọi số hạng sinh ra từ các đầu mút di động triệt tiêu nhau, và
$$ \rho'(\theta) = 2 \theta \, P(\lvert \theta + \xi \rvert \le \lambda) \in [0, 2\theta] . $$
Do đó $\rho(\theta) \le \rho(0) + \theta^2$. Mặt khác, $\rho(\theta)$ không vượt quá giới hạn của nó khi $\theta \to \infty$, và giới hạn này là $E(\xi - \lambda)^2 = 1 + \lambda^2$.

*Rủi ro tại 0.* Với $\xi = \lambda + t$ và $\varphi(\lambda + t) \le e^{-\lambda^2/2} \varphi(t)$ khi $t \ge 0$, ta có
$$ \rho(0) = 2 \int_0^\infty t^2 \varphi(\lambda + t) \, dt \le 2 e^{-\lambda^2/2} \int_0^\infty t^2 \varphi(t) \, dt = e^{-\lambda^2/2} = \frac1d . $$
Vậy với $\theta^2 \le 1$ ta có $\rho(\theta) \le \frac1d + \theta^2$, và với $\theta^2 > 1$ ta có $\rho(\theta) \le 1 + \lambda^2$. Cả hai cận này đều không vượt quá $(\lambda^2 + 1) \big( \frac1d + \min(\theta^2, 1) \big)$.
:::

Với $d = 1024$, ngưỡng là $\lambda = 3.723$ (@fig:mnlb-threshold). Trong $1024$ giá trị chỉ gồm nhiễu, xác suất để có ít nhất một số vượt ngưỡng này về giá trị tuyệt đối là $0.18$.

::: figure fig:mnlb-threshold {fig=p7-mnlb-threshold width=0.95 panels=2}
Ngưỡng mềm với $d = 1024$ và $\lambda = 3.723$. (a) Hàm $s_\lambda(y)$ (nét liền) và đường thẳng $y$ (đường chấm). (b) Rủi ro chính xác $\rho(\theta)$ cho một tọa độ (nét liền) và rủi ro $\min(\theta^2, 1)$ của oracle (nét đứt). Rủi ro chính xác tiến tới giới hạn $1 + \lambda^2 = 14.86$ (đường chấm).
:::

## Gần như tốc độ của mọi ellipsoid

::: corollary cor:mnlb-adaptive (Một quy tắc cho mọi ellipsoid) {lean="none: Mathlib không có mô hình dãy"}
Trong mô hình @eq:mnlb-sequence, cho $0 < \varepsilon < 1$, và gọi $d$ là số nguyên nhỏ nhất với $d \ge \varepsilon^{-2}$. Đặt $\hat\theta_j = \varepsilon s_\lambda(y_j/\varepsilon)$ với $\lambda = \sqrt{2 \ln d}$ khi $j \le d$, và $\hat\theta_j = 0$ khi $j > d$. Khi đó với mọi $\beta > 0$ và mọi $Q \ge \varepsilon^2$
$$ \sup_{\theta \in \Theta(\beta, Q)} E \sum_{j=1}^\infty (\hat\theta_j - \theta_j)^2 \le 3 (2 \ln d + 1) \, r + Q \varepsilon^{4\beta} , $$ {#eq:mnlb-adaptive}
với $r = Q^{1/(2\beta + 1)} \varepsilon^{4\beta/(2\beta + 1)}$ trong @thm:mnlb-projection.
:::

::: proof
Với $j > d$, tổn thất là $\sum_{j > d} \theta_j^2 \le d^{-2\beta} Q \le Q \varepsilon^{4\beta}$. Với $j \le d$, chia cho $\varepsilon$ và dùng @thm:mnlb-oracle. Phần này của rủi ro không vượt quá $(2 \ln d + 1) \big( \varepsilon^2 + \sum_{j \le d} \min(\theta_j^2, \varepsilon^2) \big)$. Với $N$ trong @thm:mnlb-projection, tổng này không vượt quá $N \varepsilon^2 + \sum_{j > N} \theta_j^2$, và chứng minh của định lý đó cho cận $2r$. Cuối cùng, $\varepsilon^2 \le N \varepsilon^2 \le r$.
:::

Quy tắc này không dùng $\beta$ và cũng không dùng $Q$. Khi $\beta$ và $Q$ cố định, số hạng cuối nhỏ so với $r$. Vậy quy tắc này đạt tốc độ minimax, sai khác thừa số $2 \ln d + 1$, tức là khoảng $4 \ln \frac1\varepsilon$. Đó là nghĩa của từ “gần như” ở đây. Phép chiếu với một $N$ ngẫu nhiên lấy từ dữ liệu tránh được lôgarit cho các lớp này (@exr:mnlb-unbiased-risk).

::: example ex:mnlb-two-signals (Hai tín hiệu)
Cho $\varepsilon = 0.001$ và $d = 10^6$, nên $\lambda = 5.257$. Cả hai tín hiệu đều bằng $0$ với $j > d$. Tín hiệu trơn là $\theta_j = j^{-3/2}$. Tín hiệu kia có $\theta_j = j^{-1/2}$ nếu $j$ là một lũy thừa của $2$, và $\theta_j = 0$ nếu không. Bảng dưới đây ghi các rủi ro chính xác, chia cho $\varepsilon^2$. Phép chiếu dùng $N$ tốt nhất cho tín hiệu đó.

| Tín hiệu | Phép chiếu tốt nhất | Ngưỡng mềm | Oracle |
| --- | --- | --- | --- |
| $j^{-3/2}$ | $149.5$, $N = 99$ | $1367.8$ | $149.5$ |
| các lũy thừa của $2$ | $1998.7$, $N = 1024$ | $483.0$ | $20.0$ |

Với tín hiệu trơn, ngưỡng phải trả giá cho việc không biết gì về tín hiệu. Với tín hiệu thứ hai, chỉ có $20$ hệ số khác $0$, ngưỡng tốt hơn mọi phép chiếu.
:::

Với giá trị của một hàm tại một điểm, cái giá này là có thật. Lấy hai lớp Hölder có số mũ khác nhau. Với mỗi ước lượng, rủi ro lớn nhất tại một điểm không đạt tốc độ minimax của ít nhất một trong hai lớp, và lớn hơn tốc độ đó ít nhất một thừa số là lũy thừa của $\ln n$. Lepskii [@lepskii1991], cũng như Brown và Low [@brownlow1996], đã chứng minh điều này. Ta phát biểu kết quả này mà không chứng minh.

::: check chk:mnlb-adaptation
1. Với $\theta = 0$, @thm:mnlb-oracle cho cận nào, và chứng minh của định lý cho cận nào?
2. Vì sao chứng minh cần $\rho(0) \le \frac1d$, mà không chỉ $\rho(0) \le 1$?
3. Tính $s_\lambda(y)$ với $\lambda = 2$ và $y = -3.5$, $1$, $2.5$.
:::
