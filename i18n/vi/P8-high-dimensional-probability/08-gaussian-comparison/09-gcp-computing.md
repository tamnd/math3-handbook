---
title: "Tính một độ rộng"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/09-gcp-computing.md
source_hash: "3ad557a7"
translator: agent
reviewed_by: ""
---

Với hầu hết các tập, không có công thức cho $w(T)$. Nhưng nếu $T$ là một tập hữu hạn thì mỗi mẫu của $g$ cho một giá trị của $\sup_{t \in T} \langle g, t \rangle$ sau một lần duyệt qua các điểm. Trung bình của nhiều giá trị như vậy gần với $w(T)$, và sự tập trung cho độ lớn của sai số.

::: algorithm alg:gcp-width (Độ rộng của một tập hữu hạn hoặc của một đa diện lồi)
1. cho các điểm $t_1, \ldots, t_V \in \mathbb{R}^n$, số mẫu $K$ và $0 < \delta < 1$
2. đặt $y$ là tâm của hình hộp nhỏ nhất có các cạnh song song với các trục và chứa mọi $t_i$
3. đặt $r = \max_i \lvert t_i - y \rvert$ và $s = 0$
4. lặp lại $K$ lần
5. | lấy một vectơ Gauss chuẩn tắc $g$ trong $\mathbb{R}^n$
6. | cộng $\max_i \langle g, t_i - y \rangle$ vào $s$
7. trả về ước lượng $s/K$ và cận sai số $r \sqrt{2 \log(2/\delta)/K}$
:::

Các điểm có thể là các đỉnh của một đa diện lồi, vì độ rộng của đa diện bằng độ rộng của tập các đỉnh (@prop:gcp-width). Chi phí là khoảng $K V n$ phép nhân.

::: proposition prop:gcp-error-bar (Cận sai số) {lean="none: dựa trên thm:lsi-herbst"}
Với xác suất ít nhất là $1 - \delta$, kết quả của @alg:gcp-width thỏa mãn $\lvert s/K - w(T) \rvert \le r \sqrt{2 \log(2/\delta)/K}$.
:::

::: proof
Với $r = 0$, mọi điểm trùng nhau, và hai vế bằng $0$. Giả sử $r > 0$. Hàm $q(x) = \max_i \langle x, t_i - y \rangle$ là $r$-Lipschitz, và $\mathbb{E} q(g) = w(T)$ theo quy tắc 2 của @prop:gcp-width. Ước lượng là $\frac1K \sum_{k=1}^K q(x_k)$, một hàm của $(x_1, \ldots, x_K) \in \mathbb{R}^{nK}$. Khi mỗi $x_k$ thay đổi một lượng $z_k$, ước lượng thay đổi không quá $\frac rK \sum_k \lvert z_k \rvert \le \frac r{\sqrt K} \big( \sum_k \lvert z_k \rvert^2 \big)^{1/2}$. Vậy ước lượng là một hàm $\frac r{\sqrt K}$-Lipschitz. Theo @thm:lsi-herbst, xác suất để sai số lớn hơn $\eta$ không vượt quá $2 e^{-K \eta^2/(2 r^2)}$, và cận này bằng $\delta$ khi $\eta$ là cận sai số.
:::

Cận sai số không chứa số điểm và số chiều. Bảng dưới đây cho kết quả của một lần chạy với $K = 10000$ và $\delta = 0.01$, cho mỗi tập trong bốn tập đã biết độ rộng. Cận dưới là @eq:gcp-separated cho tất cả các điểm, với $\varepsilon$ là khoảng cách nhỏ nhất. Cận trên là $r \sqrt{2 \log V}$ trong @prop:gcp-width-table.

| Tập | $V$ | Cận dưới | $w(T)$ | Ước lượng | Cận sai số | Cận trên |
|---|---|---|---|---|---|---|
| Cơ sở trực chuẩn của $\mathbb{R}^{10}$ | $10$ | $1.539$ | $1.539$ | $1.561$ | $0.051$ | $3.393$ |
| Các đỉnh của hình cầu $\ell^1$ trong $\mathbb{R}^{100}$ | $200$ | $2.746$ | $2.747$ | $2.745$ | $0.033$ | $3.255$ |
| Các đỉnh của $[-1, 1]^{10}$ | $1024$ | $4.594$ | $7.979$ | $7.980$ | $0.103$ | $11.774$ |
| Các điểm chia đều đường tròn | $100$ | $0.111$ | $1.253$ | $1.262$ | $0.033$ | $3.035$ |

Hai cận dưới đầu tiên là các cận tốt, vì ở đó tất cả hoặc gần như tất cả các khoảng cách giữa hai điểm bằng nhau. Các điểm trên đường tròn có cả khoảng cách nhỏ và khoảng cách lớn. Ba điểm trong số đó với các khoảng cách ít nhất là $1.72$ cho cận tốt hơn, bằng $1.030$.

::: check chk:gcp-computing
1. Cần bao nhiêu mẫu để có cận sai số $0.01$ với $r = 1$ và $\delta = 0.01$?
2. Một chương trình tính $\max_i \langle g, t_i \rangle$ mà không dùng tâm $y$. Kỳ vọng có còn là $w(T)$ không? Cận sai số thay đổi thế nào khi các điểm nằm xa $0$?
:::
