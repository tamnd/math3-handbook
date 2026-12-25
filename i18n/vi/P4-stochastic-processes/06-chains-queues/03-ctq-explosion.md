---
title: Sự bùng nổ
source: content/P4-stochastic-processes/06-chains-queues/03-ctq-explosion.md
source_hash: "1d0cec58"
translator: agent
reviewed_by: ""
---

Trung bình của thời gian lưu ở $x$ là $1 / q(x)$. Ta so sánh $\zeta$ với tổng của các trung bình này dọc theo xích nhảy, và quy ước $1/0 = \infty$.

::: theorem thm:ctq-explosion (Sự bùng nổ và xích nhảy) {lean="none: tiêu chuẩn tổng các nghịch đảo của cường độ nhảy là vô hạn cần biến đổi Laplace của các thời gian lưu, mà Lean chưa có"}
Đặt $R = \sum_{n=0}^{\infty} 1 / q(Y_n)$. Với mỗi phân phối ban đầu, các biến cố $\{\zeta < \infty\}$ và $\{R < \infty\}$ chỉ khác nhau một tập có độ đo không. Vậy xích bùng nổ với xác suất dương đúng khi $R < \infty$ với xác suất dương.
:::

::: proof
Cố định quỹ đạo $(y_n)$ của xích nhảy. Các đồng hồ $E_n = q(Y_{n-1}) S_n$ độc lập với xích nhảy. Vậy khi biết quỹ đạo, $\zeta$ là tổng của các biến độc lập $S_n$ với các phân phối $\operatorname{Exp}(q(y_{n-1}))$. Theo định lý Fubini, chỉ cần chứng minh với mỗi quỹ đạo cố định rằng $\zeta < \infty$ hầu chắc chắn nếu $R < \infty$, và $\zeta = \infty$ hầu chắc chắn nếu $R = \infty$.

Cho $R < \infty$. Theo định lý hội tụ đơn điệu, trung bình của $\zeta$ là $\sum_n 1/q(y_{n-1}) = R$, nên $\zeta < \infty$ hầu chắc chắn.

Cho $R = \infty$. Nếu có một $q(y_n) = 0$, thì $\zeta = \infty$. Trong trường hợp ngược lại, một biến có phân phối $\operatorname{Exp}(q)$ thỏa mãn $\mathbb{E}[e^{-S}] = q/(q+1) = (1 + 1/q)^{-1}$. Theo tính độc lập và định lý hội tụ bị trội,
$$ \mathbb{E}[e^{-\zeta}] = \prod_{n=0}^{\infty} \Big( 1 + \frac{1}{q(y_n)} \Big)^{-1} \le \Big( 1 + \sum_{n=0}^{\infty} \frac{1}{q(y_n)} \Big)^{-1} = 0 , $$
vì một tích các thừa số $1 + a_n$ với $a_n \ge 0$ không nhỏ hơn $1 + \sum_n a_n$. Vậy $e^{-\zeta} = 0$ hầu chắc chắn.
:::

::: proposition prop:ctq-nonexplosion (Các điều kiện loại trừ sự bùng nổ) {lean="none: chứng minh dựa vào tiêu chuẩn bùng nổ qua xích nhảy, mà Lean chưa có"}
Xích xuất phát từ $x$ hầu chắc chắn không bùng nổ trong mỗi trường hợp sau:

1. các tốc độ bị chặn, $\sup_y q(y) < \infty$, nói riêng khi $S$ hữu hạn;
2. trạng thái $x$ hồi quy đối với xích nhảy.
:::

::: proof
Trong trường hợp thứ nhất, mỗi số hạng của $R$ không nhỏ hơn $1 / \sup_y q(y) > 0$, nên $R = \infty$. Trong trường hợp thứ hai, xích nhảy thăm $x$ vô hạn lần hầu chắc chắn, nên $R$ có vô hạn số hạng bằng $1/q(x)$. Một lần nữa $R = \infty$. Bây giờ dùng @thm:ctq-explosion.
:::

Số người gọi ở tổng đài hỗ trợ có các tốc độ không quá $\lambda + 3 \mu$, nên nó không thể bùng nổ.

::: example ex:ctq-births (Sinh với tốc độ n và tốc độ n bình phương)
Với quá trình Yule xuất phát từ $1$, ta có $R = \sum_n 1/n = \infty$, nên nó không bùng nổ. Với các tốc độ sinh $n^2$, ta có $R = \sum_n 1/n^2 = \pi^2 / 6$. Xích này bùng nổ hầu chắc chắn (@fig:ctq-explosion), và $\mathbb{E}_1[\zeta] = \pi^2/6 \approx 1.645$. Trong một lần chạy $4000$ quỹ đạo cho đến trạng thái $1000$, với hạt giống $1$, trung bình của thời điểm nhảy cuối cùng là $1.623$. Một tỉ lệ $0.737$ các quỹ đạo kết thúc trước thời điểm $2$.
:::

::: figure fig:ctq-explosion {fig=p4-ctq-explosion width=1.0}
Tám quỹ đạo mô phỏng của xích sinh thuần túy với các tốc độ $n^2$ xuất phát từ $1$, hạt giống numpy $5$, trên thang lôgarit. Mỗi quỹ đạo tiến ra vô cùng tại thời điểm bùng nổ riêng của nó, được đánh dấu bằng một đường chấm. Sáu trong tám quỹ đạo bùng nổ trước thời điểm $2$, được đánh dấu bằng đường màu xám.
:::

Số $N_t$ trong quá trình Yule xuất phát từ $1$ có phân phối hình học với trung bình $e^t$ (@exr:ctq-yule-geometric). Các quỹ đạo của nó tăng như $e^t$ nhân với một thừa số ngẫu nhiên.

::: proposition prop:ctq-yule (Sự tăng trưởng của quá trình Yule) {lean="none: phân phối của quá trình Yule cần các phương trình tiến, mà Lean chưa có"}
Cho $N$ là quá trình Yule tốc độ $1$ xuất phát từ $1$. Khi đó $e^{-t} N_t \to W$ hầu chắc chắn khi $t \to \infty$, trong đó $W \sim \operatorname{Exp}(1)$.
:::

Chứng minh là @exr:ctq-yule-limit. Vài lần sinh đầu tiên quyết định thừa số ngẫu nhiên $W$. Sau đó, nhiều cá thể làm tính ngẫu nhiên bị trung bình hóa (@fig:ctq-yule).

::: figure fig:ctq-yule {fig=p4-ctq-yule width=1.0 panels=2}
Sáu quỹ đạo Yule mô phỏng xuất phát từ $1$, hạt giống numpy $2$. (a) Số $N_t$ trên thang lôgarit, với trung bình $e^t$ vẽ nét đứt. (b) Tỉ số $e^{-t} N_t$ của cùng các quỹ đạo đó, ổn định dần tại một giới hạn ngẫu nhiên.
:::

Một hàm thử quyết định được tính không bùng nổ khi khó theo dõi xích nhảy. Giả sử rằng với mỗi cận, hàm $V \ge 0$ chỉ nhận giá trị dưới cận đó tại hữu hạn trạng thái, và
$$ \sum_{y} q(x, y) V(y) \le c \, V(x) \quad \text{với mọi } x \in S , $$ {#eq:ctq-drift-condition}
với một hằng số $c > 0$. Khi đó xích không bùng nổ (@exr:ctq-explosion-drift). Đây là phiên bản liên tục của các điều kiện độ trôi trong Chương 3.

::: check chk:ctq-explosion
1. Xích sinh thuần túy với $b_n = n^{3/2}$ có bùng nổ không? Với $b_n = 5n + 7$ thì sao?
2. Hãy cho một xích bùng nổ mà với xác suất dương, quỹ đạo không bùng nổ.
3. Một xích tối giản có xích nhảy hồi quy và các tốc độ không bị chặn. Nó có thể bùng nổ không?
:::
