---
title: "Hiệu ứng ngẫu nhiên"
source: content/P7-mathematical-statistics/03-unbiased-estimation/09-unbi-random-effects.md
source_hash: "a57a7544"
translator: agent
reviewed_by: ""
---

Từ mỗi lô trong sáu lô của một sản phẩm trung gian, người ta đã làm năm mẻ thuốc nhuộm. Các sản lượng dưới đây tính bằng gam chất màu chuẩn, xác định qua một phép nhuộm thử (@fig:unbi-batches). Dữ liệu lấy từ cuốn sách của Davies và Goldsmith [@davies1972]. Ta lấy chúng từ gói `lme4` của ngôn ngữ R [@bates2015].

| lô | sản lượng |
| --- | --- |
| $1$ | $1545, 1440, 1440, 1520, 1580$ |
| $2$ | $1540, 1555, 1490, 1560, 1495$ |
| $3$ | $1595, 1550, 1605, 1510, 1560$ |
| $4$ | $1445, 1440, 1595, 1465, 1545$ |
| $5$ | $1595, 1630, 1515, 1635, 1625$ |
| $6$ | $1520, 1455, 1450, 1480, 1445$ |

::: figure fig:unbi-batches {fig=p7-unbi-batches width=0.8}
Các sản lượng theo lô (các chấm), với trung bình của mỗi lô (các vạch). Đường nét đứt là trung bình $1527.5$ của mọi giá trị.
:::

## Mô hình

Sáu lô này là một mẫu lấy từ mọi lô, nên mỗi lô có một hiệu ứng ngẫu nhiên.

::: definition def:unbi-random-effects (Mô hình hiệu ứng ngẫu nhiên)
Cho $k \ge 2$ và $m \ge 2$. Trong **mô hình hiệu ứng ngẫu nhiên** một nhân tố cân bằng
$$ X_{ij} = \mu + A_i + \varepsilon_{ij} , \qquad i = 1, \ldots, k , \quad j = 1, \ldots, m , $$ {#eq:unbi-random-effects}
mọi $A_i$ và $\varepsilon_{ij}$ độc lập, $A_i$ có phân phối $N(0, \sigma_A^2)$, và $\varepsilon_{ij}$ có phân phối $N(0, \sigma^2)$. Các tham số là $\mu \in \mathbb{R}$, $\sigma_A^2 \ge 0$ và $\sigma^2 > 0$. Các số $\sigma_A^2$ và $\sigma^2$ là các **thành phần phương sai**.
:::

Gọi $\bar X_i$ là trung bình của lô $i$ và $\bar X$ là trung bình của mọi giá trị. Như trong P2, đặt
$$ S_B = m \sum_{i=1}^k (\bar X_i - \bar X)^2 , \qquad S_W = \sum_{i=1}^k \sum_{j=1}^m (X_{ij} - \bar X_i)^2 , $$
và gọi $M_B = \frac{S_B}{k - 1}$ và $M_W = \frac{S_W}{k(m - 1)}$ là các bình phương trung bình.

::: theorem thm:unbi-variance-components (Các ước lượng tốt nhất của các thành phần phương sai) {lean="none: Mathlib không có thống kê đầy đủ"}
Trong mô hình @eq:unbi-random-effects, đặt $\tau^2 = \sigma^2 + m \sigma_A^2$.

1. Các thống kê $\bar X$, $S_B$ và $S_W$ độc lập. Thống kê $\bar X$ có phân phối $N(\mu, \frac{\tau^2}{km})$, thống kê $\frac{S_B}{\tau^2}$ có phân phối $\chi^2(k - 1)$, và $\frac{S_W}{\sigma^2}$ có phân phối $\chi^2(k(m - 1))$.
2. Thống kê $(\bar X, S_B, S_W)$ là đủ và đầy đủ.
3. Các ước lượng không chệch tốt nhất của $\mu$, $\sigma^2$ và $\sigma_A^2$ là $\bar X$, $M_W$ và $\frac1m (M_B - M_W)$.
:::

::: proof
1. Gọi $\bar\varepsilon_i$ là trung bình của các sai số trong lô $i$. Theo @thm:sdist-normal-sample, $\bar\varepsilon_i$ độc lập với $\sum_j (\varepsilon_{ij} - \bar\varepsilon_i)^2$, và tổng này chia cho $\sigma^2$ có phân phối $\chi^2(m - 1)$. Các lô và các hiệu ứng độc lập. Vậy $S_W$ độc lập với mọi $\bar X_i = \mu + A_i + \bar\varepsilon_i$, và $\frac{S_W}{\sigma^2}$ có phân phối $\chi^2(k(m - 1))$. Các $\bar X_i$ độc lập có phân phối $N(\mu, \frac{\tau^2}{m})$. Áp dụng chính định lý đó cho chúng.
2. Trong mỗi lô, quay các tọa độ để tọa độ đầu tiên là $\sqrt m \, \bar X_i$. Nó có phân phối $N(\sqrt m \, \mu, \tau^2)$. Còn $m - 1$ tọa độ kia có phân phối $N(0, \sigma^2)$, và tổng các bình phương của chúng là $\sum_j (X_{ij} - \bar X_i)^2$. Tất cả độc lập. Vì $\sum_i m (\bar X_i - \mu)^2 = S_B + km (\bar X - \mu)^2$, mật độ của dữ liệu là một hằng số nhân với
$$ \frac{1}{\sigma^{k(m - 1)} \tau^k} \exp \Big( -\frac{S_W}{2 \sigma^2} - \frac{S_B + km (\bar X - \mu)^2}{2 \tau^2} \Big) . $$ {#eq:unbi-random-density}
Vậy các phân phối này tạo thành một họ mũ với thống kê $(S_W, \, S_B + km \bar X^2, \, km \bar X)$ và các tham số $\eta = ( -\frac{1}{2 \sigma^2}, -\frac{1}{2\tau^2}, \frac{\mu}{\tau^2} )$. Khi $\mu$, $\sigma_A^2$ và $\sigma^2$ thay đổi, $\eta$ nhận mọi giá trị với $\eta_1 \le \eta_2 < 0$ và $\eta_3 \in \mathbb{R}$. Tập này chứa tập mở $\{\eta_1 < \eta_2 < 0\}$, nên thống kê là đầy đủ (@thm:smod-full-rank-complete). Nó là đủ theo @thm:smod-factorization. Nó là một hàm đơn ánh của $(\bar X, S_B, S_W)$ với hàm ngược đo được.
3. Theo phần 1, trung bình của ba ước lượng là $\mu$, $\sigma^2$ và $\frac1m (\tau^2 - \sigma^2) = \sigma_A^2$, và phương sai của chúng hữu hạn. Áp dụng @thm:unbi-convex-loss.
:::

Với thuốc nhuộm, $M_B = 11271.5$ và $M_W = 2451.25$. Ước lượng của $\sigma_A^2$ là $\frac{11271.5 - 2451.25}{5} = 1764.05$. Vậy độ lệch chuẩn khoảng $42.0$ gam giữa các lô và $49.5$ gam trong một lô.

## Một ước lượng âm của một phương sai

Ước lượng không chệch tốt nhất của $\sigma_A^2$ là âm nếu $M_B < M_W$. Theo phần 1, thương $\frac{M_B/\tau^2}{M_W/\sigma^2}$ có phân phối $F(k - 1, k(m - 1))$, nên
$$ P(M_B < M_W) = P \Big( F < \frac{\sigma^2}{\tau^2} \Big) = P \Big( F < \frac{1}{1 + m \sigma_A^2/\sigma^2} \Big) . $$ {#eq:unbi-negative}
Với sáu lô, mỗi lô năm giá trị, và $\sigma_A^2 = 0.1 \sigma^2$, xác suất này là $0.35$.

*Ước lượng bằng $0$.* Đặt $\delta = \frac1m (M_B - M_W)$ và $\delta^+ = \max(\delta, 0)$. Nếu $\delta < 0$, thì $\lvert \delta^+ - \sigma_A^2 \rvert < \lvert \delta - \sigma_A^2 \rvert$, vì $\sigma_A^2 \ge 0$. Xác suất của điều này là dương. Vậy $\delta^+$ có sai số bình phương trung bình nhỏ hơn của $\delta$ với mọi tham số. Nó không còn là không chệch, vì $E \, \delta^+ > E \, \delta = \sigma_A^2$.

*Hàm hợp lý của các phần dư.* Phân phối của $(S_B, S_W)$ không phụ thuộc vào $\mu$. Hàm hợp lý của nó với $\sigma^2 \le \tau^2$ tỉ lệ với
$$ \Big( \frac{1}{\tau^2} \Big)^{(k - 1)/2} e^{-S_B/(2\tau^2)} \cdot \Big( \frac{1}{\sigma^2} \Big)^{k(m - 1)/2} e^{-S_W/(2\sigma^2)} . $$ {#eq:unbi-residual-likelihood}
Thừa số thứ nhất tăng cho đến $\tau^2 = M_B$ rồi giảm, và thừa số thứ hai cũng vậy với $\sigma^2 = M_W$. Nếu $M_B \ge M_W$, cả hai điểm cực đại đều được phép, và ta lại được các ước lượng không chệch tốt nhất. Nếu $M_B < M_W$ và $\sigma^2 < \tau^2$, ta có thể dời một trong hai số về phía số kia và làm tăng hàm hợp lý. Vậy điểm cực đại có $\sigma^2 = \tau^2$, tức là $\hat\sigma_A^2 = 0$ và $\hat\sigma^2 = \frac{S_B + S_W}{km - 1}$. Phương pháp này được gọi là hợp lý cực đại hạn chế (restricted maximum likelihood, REML). Gói `lme4` dùng nó nếu không có yêu cầu nào khác.

::: check chk:unbi-random-effects
1. Hai lô, mỗi lô hai giá trị, là $1, 3$ và $4, 8$. Tính $M_B$, $M_W$ và các ước lượng của các thành phần phương sai.
2. Ước lượng độ lệch chuẩn của $\bar X$ với dữ liệu thuốc nhuộm. So sánh với ba mươi giá trị độc lập có phương sai $M_W$.
3. Cho $\sigma_A^2 = 0$, và cho $k$ lớn. Xác suất của một ước lượng âm là khoảng bao nhiêu?
:::
