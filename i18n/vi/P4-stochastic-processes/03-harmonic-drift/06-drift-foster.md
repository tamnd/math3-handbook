---
title: Tiêu chuẩn Foster
source: content/P4-stochastic-processes/03-harmonic-drift/06-drift-foster.md
source_hash: "0ecd4eed"
translator: agent
reviewed_by: ""
---

Hàng đợi với $\rho = 1$ và hàng đợi với $\rho < 1$ đều hồi quy. Ở hàng đợi thứ nhất, độ trôi của $x$ bằng $0$, còn ở hàng đợi thứ hai nó là một hằng số âm. Một lực kéo không đổi về phía một tập hữu hạn cho một thời gian trung bình hữu hạn để đến được tập đó, và do đó cho một phân phối dừng.

::: theorem thm:drift-foster (Tiêu chuẩn Foster) {lean="none: thư viện này có cận cho nghiệm nhỏ nhất, nhưng chưa có tính hồi quy dương"}
Cho $F \subseteq S$ hữu hạn và khác rỗng, cho $V : S \to [0, \infty)$ và $\varepsilon > 0$, và giả sử
$$ PV(x) \le V(x) - \varepsilon \quad (x \notin F) , \qquad PV(x) < \infty \quad (x \in F) . $$ {#eq:drift-foster}
Khi đó $\mathbb{E}_x[\tau_F] \le V(x) / \varepsilon$ với mỗi $x \in S$. Nếu $P$ tối giản thì nó hồi quy dương.
:::

::: proof
Kế hoạch: @thm:drift-minimal-solution chặn thời gian để đến $F$; sau đó ta quan sát xích tại các lần nó thăm $F$, một tập hữu hạn.

Bước 1: cận. Hàm $w = V/\varepsilon$ thỏa mãn $w \ge 0$ trên $F$ và $w \ge 1 + Pw$ ngoài $F$. Theo @thm:drift-minimal-solution với $c = 1$ và $\varphi = 0$, ta có $w(x) \ge \mathbb{E}_x[\tau_F]$. Bước này không dùng tính tối giản.

Bước 2: sự quay lại $F$. Đặt $\sigma_0 = 0$, và gọi $\sigma_{j+1}$ là thời điểm đầu tiên sau $\sigma_j$ mà tại đó xích ở trong $F$. Với $x \in F$, tính Markov tại thời điểm $1$ cho
$$ \mathbb{E}_x[\sigma_1] = 1 + \sum_y P(x, y) \, \mathbb{E}_y[\tau_F] \le 1 + \frac{PV(x)}{\varepsilon} \le B , \qquad B = 1 + \frac1\varepsilon \max_F PV < \infty . $$
Vậy từ một điểm xuất phát trong $F$, mọi $\sigma_j$ đều hữu hạn hầu chắc chắn.

Bước 3: sự quay lại một trạng thái. Bây giờ cho $P$ tối giản, và xuất phát trong $F$. Theo tính Markov mạnh, $Y_j = X_{\sigma_j}$ là một xích Markov trên tập hữu hạn $F$. Xích này tối giản: với $x, y \in F$, xích $X$ có một đường đi với xác suất dương từ $x$ đến $y$, và các trạng thái của đường đi này nằm trong $F$ tạo thành một đường đi của $Y$. Cố định $a \in F$, và đặt $\kappa = \inf\{j \ge 1 : Y_j = a\}$. Một xích hữu hạn tối giản có các thời gian quay lại trung bình hữu hạn (@thm:stationary-exists-unique), nên $\mathbb{E}_a[\kappa] < \infty$.

Thời điểm quay lại $a$ là $\tau_a^+ = \sigma_\kappa = \sum_{j \ge 0} (\sigma_{j+1} - \sigma_j) \mathbf{1}_{\{\kappa > j\}}$. Biến cố $\{\kappa > j\}$ đã được biết tại thời điểm $\sigma_j$. Theo tính Markov mạnh tại $\sigma_j$ và Bước 2,
$$ \mathbb{E}_a[\tau_a^+] = \sum_{j=0}^{\infty} \mathbb{E}_a\big[ \mathbf{1}_{\{\kappa > j\}} \, \mathbb{E}_{Y_j}[\sigma_1] \big] \le B \sum_{j=0}^{\infty} \mathbb{P}_a(\kappa > j) = B \, \mathbb{E}_a[\kappa] < \infty . $$ {#eq:drift-foster-return}
Vậy $a$ hồi quy dương, và theo @thm:cmc-positive-recurrence mọi trạng thái đều hồi quy dương.
:::

Định lý này là **tiêu chuẩn Foster-Lyapunov**, và @eq:drift-foster là điều kiện độ trôi của nó. Chỉ Bước 3 cần tính tối giản. Một bước ngẫu nhiên trên $\{0, \ldots, 20\}$ dừng lại ở cả hai đầu thỏa mãn @eq:drift-foster với $F = \{0, 20\}$ và $V(x) = \mathbb{E}_x[\tau_F]$, và nó có hai lớp hồi quy. @exr:drift-reducible xét trường hợp này.

## Hàng đợi

::: corollary cor:drift-queue (Hàng đợi ổn định khi và chỉ khi cường độ tải nhỏ hơn một) {lean="none: chứng minh cần phần hồi quy dương của tiêu chuẩn Foster, mà Lean chưa có"}
Hàng đợi @eq:drift-queue hồi quy dương khi $\rho < 1$, hồi quy không khi $\rho = 1$ và tạm thời khi $\rho > 1$. Với $\rho < 1$,
$$ \mathbb{E}_x[\tau_0] = \frac{x}{1 - \rho} \ (x \ge 0) , \qquad m_0 = \frac{1}{1 - \rho} , \qquad \pi(0) = 1 - \rho . $$ {#eq:drift-queue-empty}
:::

::: proof
Cho $\rho < 1$. Theo @eq:drift-queue-x, hàm $V(x) = x$ thỏa mãn @eq:drift-foster với $F = \{0\}$ và $\varepsilon = 1 - \rho$, và $PV(0) = \rho$. Vậy hàng đợi hồi quy dương, và $\mathbb{E}_x[\tau_0] \le x/(1 - \rho) < \infty$. Dưới $\mathbb{P}_x$ ta có $X_{\tau_0} = 0 = x + \sum_{i \le \tau_0} (A_i - 1)$, vì mỗi bước hàng chờ giảm nhiều nhất $1$ và hàng chờ không trống trước $\tau_0$. Đẳng thức Wald (@thm:mart-wald) cho $-x = (\rho - 1) \, \mathbb{E}_x[\tau_0]$, tức là công thức thứ nhất. Khi đó $m_0 = 1 + \mathbb{E}[A_1]/(1 - \rho) = 1/(1 - \rho)$ theo tính Markov tại thời điểm $1$, và $\pi(0) = 1/m_0$ theo @eq:cmc-kac.

Cho $\rho = 1$. Hàng đợi hồi quy theo @ex:drift-recurrent-walks. Nếu nó hồi quy dương thì $m_0 = 1 + \sum_y P(0, y) \, \mathbb{E}_y[\tau_0]$ sẽ hữu hạn. Vì hàng đợi rời khỏi $0$, có một $y \ge 1$ với $P(0, y) > 0$, và $\mathbb{E}_y[\tau_0]$ sẽ hữu hạn. Khi đó đẳng thức Wald sẽ cho $-y = 0 \cdot \mathbb{E}_y[\tau_0]$, điều này sai. Với $\rho > 1$, hàng đợi tạm thời theo @eq:drift-queue-below.
:::

Chứng minh chỉ dùng trung bình của $A_1$ và tính tối giản, không dùng phân phối Poisson. Với $V(x) = x$, cận của @thm:drift-foster là một đẳng thức, vì hàng chờ không thể nhảy qua $0$. Trong @fig:drift-foster ta còn thấy một lựa chọn thứ hai, $V(x) = x^2$. Lựa chọn này cần một tập $F$ lớn hơn, và nó cho nhiều thông tin hơn, như Mục 3.7 cho thấy.

::: figure fig:drift-foster {fig=p4-drift-foster width=1.0 panels=2}
Độ trôi của hai hàm cho hàng đợi với $\rho = 0.8$. (a) Với $V(x) = x$, độ trôi là $\rho - 1 = -0.2$ tại mỗi $x \ge 1$, và $F = \{0\}$ được tô bóng. (b) Với $V(x) = x^2$, độ trôi là $0.84 - 0.4 x$ tại $x \ge 1$, và nó không vượt quá $-1$ bên ngoài tập được tô bóng $F = \{0, \ldots, 4\}$.
:::

::: example ex:drift-simulated-empty (Thời gian để hàng chờ trống, bằng mô phỏng)
Hàm Go `MeanTimeToEmpty` chạy hàng đợi từ $x$ cho đến khi hàng chờ trống. Với $\rho = 0.5$ từ $x = 10$, trung bình chính xác là $20$, và $10^5$ lần chạy với hạt giống $1$ cho $19.994$ với sai số chuẩn $0.020$. Với $\rho = 0.8$ từ $10$, trung bình chính xác là $50$, và $10^5$ lần chạy với hạt giống $2$ cho $50.13$ với sai số chuẩn $0.10$. @fig:drift-bound so sánh hai đại lượng này với nhiều giá trị hơn.
:::

::: figure fig:drift-bound {fig=p4-drift-bound width=1.0}
Thời gian trung bình để hàng đợi trống từ $x$ khách hàng. Các đường là các giá trị chính xác $x/(1 - \rho)$, và mỗi chấm là trung bình của $2000$ lần chạy từ hạt giống numpy $13$. Gần cường độ tải bằng một, thời gian tăng nhanh: từ $\rho = 0.8$ đến $\rho = 0.9$ nó tăng gấp đôi.
:::

Hàm $V$ không cần tiến ra vô cùng trong @thm:drift-foster. Trong xích của @exr:cmc-dry-counter, xích đếm số ngày khô kể từ ngày mưa gần nhất, mỗi ngày khô được tiếp nối bởi một ngày mưa với xác suất $a = 269/2148$. Đặt $V(0) = 0$ và $V(k) = 1/a$ với $k \ge 1$. Khi đó $PV(k) = (1 - a)/a = V(k) - 1$ với $k \ge 1$. Vậy thời gian trung bình đến ngày mưa kế tiếp không vượt quá $1/a \approx 7.985$ ngày từ mỗi $k \ge 1$, và thực ra nó bằng đúng $1/a$.

::: pitfall pit:drift-finite-on-f (Điều kiện trên F)
Cho một xích trên $\mathbb{N}$ đi từ $x \ge 1$ đến $x - 1$, và từ $0$ đến $k \ge 1$ với xác suất $b_k > 0$. Hàm $V(x) = x$ có độ trôi $-1$ ngoài $F = \{0\}$. Nhưng nếu $\sum_k k b_k = \infty$ thì $PV(0) = \infty$, và @eq:drift-foster không đúng tại $0$. Trong trường hợp này $m_0 = 1 + \sum_k k b_k = \infty$. Xích là hồi quy không, dù từ mỗi trạng thái nó đi xuống trong một thời gian trung bình hữu hạn.
:::

## Chiều đảo

::: proposition prop:drift-foster-converse (Hàm độ trôi luôn tồn tại) {lean="none: chứng minh dựa vào lý thuyết hồi quy cho xích, mà Lean chưa có"}
Cho $P$ tối giản và hồi quy dương, và cho $F \subseteq S$ hữu hạn và khác rỗng. Khi đó $V(x) = \mathbb{E}_x[\tau_F]$ hữu hạn, và nó thỏa mãn @eq:drift-foster với $\varepsilon = 1$, với dấu bằng ngoài $F$.
:::

::: proof
Cố định $a \in F$ và $x \ne a$. Một đường đi ngắn nhất có xác suất dương từ $a$ đến $x$ không quay lại $a$, nên $\delta = \mathbb{P}_a(\tau_x < \tau_a^+) > 0$. Sau $\tau_x$, xích vẫn cần thời gian để đến $a$. Theo tính Markov mạnh, $m_a \ge \delta \, \mathbb{E}_x[\tau_a]$, nên $\mathbb{E}_x[\tau_F] \le \mathbb{E}_x[\tau_a] < \infty$. Theo @eq:drift-system với $c = 1$ và $\varphi = 0$, ta có $V = 1 + PV$ ngoài $F$. Với $x \in F$, thời điểm quay lại $F$ lần đầu có trung bình $1 + PV(x)$, và lần quay lại này không muộn hơn lần quay lại $x$. Vậy $PV(x) \le m_x - 1 < \infty$.
:::

Vậy một xích tối giản là hồi quy dương khi và chỉ khi có một hàm $V$ nào đó thỏa mãn @eq:drift-foster. Mệnh đề này ít giúp ích cho việc tìm $V$, vì $\mathbb{E}_x[\tau_F]$ chính là điều ta chưa biết. Trong thực hành, ta thử các hàm đơn giản như $x$, $x^2$, $\log x$ hoặc $z^x$.

::: check chk:drift-foster
1. Với bước ngẫu nhiên phản xạ có $p < \frac12$, hãy dùng $V(x) = x$ để chặn $\mathbb{E}_x[\tau_0]$.
2. Với những giá trị $c$ nào thì $V(x) = x^2$ chứng minh được rằng bước ngẫu nhiên của @prop:drift-birth-death là hồi quy dương?
3. Một hàng đợi có $\rho = 0.95$. Trung bình một hàng chờ gồm $50$ khách hàng cần bao lâu để trống?
:::
