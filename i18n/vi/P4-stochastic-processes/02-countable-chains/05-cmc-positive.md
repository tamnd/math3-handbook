---
title: Hồi quy dương và hồi quy không
source: content/P4-stochastic-processes/02-countable-chains/05-cmc-positive.md
source_hash: "7130b5cd"
translator: agent
reviewed_by: ""
---

Một trạng thái hồi quy quay lại với xác suất $1$, nhưng thời gian trung bình để quay lại có thể vô hạn. P1 gọi một trạng thái hồi quy là hồi quy dương khi thời gian quay lại trung bình $m_x$ của nó hữu hạn (@def:positive-recurrent). Trường hợp còn lại được đặt tên riêng ở đây, vì trên một tập đếm được nó xảy ra với cả những xích đơn giản như bước ngẫu nhiên trên $\mathbb{Z}$.

::: definition def:cmc-null-recurrent (Trạng thái hồi quy không)
Một trạng thái hồi quy $x$ là một **trạng thái hồi quy không** nếu $m_x = \mathbb{E}_x[\tau_x^+] = \infty$.
:::

::: lean def:cmc-null-recurrent
:::

Theo @eq:cmc-visit-fraction, một trạng thái hồi quy không được thăm vô hạn lần, nhưng với một tần suất tiến đến $0$. Định lý của mục này gắn tính hồi quy dương với các phân phối dừng.

::: theorem thm:cmc-positive-recurrence (Phân phối dừng và tính hồi quy dương) {lean="none: chứng minh cần lý thuyết hồi quy và tính Markov mạnh cho xích, mà Mathlib không có"}
Cho $P$ tối giản. Các điều sau là tương đương.

1. Có một trạng thái hồi quy dương.
2. Mọi trạng thái đều hồi quy dương.
3. Xích $P$ có một phân phối dừng.

Khi đó phân phối dừng $\pi$ là duy nhất, và
$$ \pi(x) = \frac{1}{m_x} \quad \text{với mỗi } x \in S . $$ {#eq:cmc-kac}
:::

::: proof
Cho $x$ là hồi quy dương. Theo @prop:markov-recurrence-class mọi trạng thái đều hồi quy. Theo @thm:cmc-invariant-measure, $\mu_x$ là bất biến, và theo @eq:cmc-excursion-mass tổng khối lượng của nó là $m_x < \infty$. Vậy $\mu_x / m_x$ là một phân phối dừng, và 1 kéo theo 3.

Cho $\pi$ là một phân phối dừng. Trước hết giả sử xích là tạm thời. Với mọi $x$ và $y$, phân tích theo lần đến đầu tiên (@eq:mkv-first-passage) cho $\sum_n P^n(x, y) \le 1 + \sum_n P^n(y, y)$, và tổng này hữu hạn theo @thm:recurrence-criterion. Vậy $P^n(x, y) \to 0$ khi $n \to \infty$. Trong $\pi(y) = \sum_x \pi(x) P^n(x, y)$, mỗi số hạng không vượt quá $\pi(x)$, và $\sum_x \pi(x) = 1$. Theo định lý hội tụ bị trội cho tổng, $\pi(y) = 0$ với mỗi $y$, điều này không thể xảy ra. Vậy xích là hồi quy. Cố định $x$. Theo @thm:cmc-invariant-measure, $\pi = \pi(x) \mu_x$ với $\pi(x) > 0$. Lấy tổng trên $S$ cùng với @eq:cmc-excursion-mass: $1 = \pi(x) m_x$. Vậy $m_x = 1/\pi(x) < \infty$ với mỗi $x$, và 3 kéo theo 2. Cũng đẳng thức đó cho @eq:cmc-kac và tính duy nhất. Khẳng định 2 kéo theo ngay khẳng định 1.
:::

Công thức @eq:cmc-kac là **công thức Kac**: thời gian quay lại trung bình về một trạng thái là nghịch đảo của xác suất dừng của nó. P1 đã chứng minh công thức này cho các xích hữu hạn (@thm:stationary-exists-unique). Với xích mưa, nó cho $m_{\text{mưa}} = 1343/269 \approx 4.993$, như @ex:cmc-rain-excursions đã tính từ các chuyến đi, và $m_{\text{khô}} = 1343/1074 \approx 1.2505$.

Theo @thm:cmc-positive-recurrence, tính hồi quy dương là một tính chất của lớp, và tính hồi quy không cũng vậy. Vậy một xích tối giản thuộc đúng một trong ba loại: tạm thời, hồi quy không hoặc hồi quy dương. Định lý cũng cho một phép thử. Một xích tối giản hồi quy là hồi quy dương khi và chỉ khi một độ đo bất biến của nó có tổng khối lượng hữu hạn. Lý do là mọi độ đo bất biến của nó đều là bội của một độ đo (@thm:cmc-invariant-measure).

## Bước ngẫu nhiên đơn giản

Với bước ngẫu nhiên đơn giản trên $\mathbb{Z}$, độ đo bất biến $\lambda(x) = 1$ có tổng khối lượng vô hạn, nên bước ngẫu nhiên là hồi quy không, như trong @ex:markov-walk-null. Đuôi của thời điểm quay lại cho thấy nó quay lại chậm đến mức nào.

::: proposition prop:cmc-srw-null (Thời điểm quay lại của bước ngẫu nhiên trên Z) {lean="none: thư viện này chưa phát biểu tính hồi quy không và phân phối của thời gian quay lại"}
Với bước ngẫu nhiên đơn giản trên $\mathbb{Z}$ và mỗi $n \ge 1$,
$$ \mathbb{P}_0(\tau_0^+ > 2n) = \binom{2n}{n} 4^{-n} , \qquad \frac{1}{2 \sqrt{n}} \le \binom{2n}{n} 4^{-n} \le \frac{1}{\sqrt{2n + 1}} . $$ {#eq:cmc-srw-tail}
Nói riêng, $m_0 = \infty$, và $0$ là hồi quy không.
:::

::: proof
Đặt $u_n = P^{2n}(0, 0) = \binom{2n}{n} 4^{-n}$ và $g_n = \mathbb{P}_0(\tau_0^+ = 2n)$. Thời điểm quay lại là số chẵn, và phân tích theo lần đến đầu tiên (@eq:mkv-first-passage) có dạng $u_n = \sum_{m=1}^{n} g_m u_{n-m}$ với $n \ge 1$. Với $U(s) = \sum_{n \ge 0} u_n s^n$ và $G(s) = \sum_{n \ge 1} g_n s^n$ khi $0 \le s < 1$, điều này nói rằng $U = 1 + G U$. Chuỗi nhị thức Newton cho $\binom{2n}{n} 4^{-n} = (-1)^n \binom{-1/2}{n}$, nên $U(s) = (1 - s)^{-1/2}$ và $G(s) = 1 - (1 - s)^{1/2}$. Đặt $t_n = \mathbb{P}_0(\tau_0^+ > 2n) = 1 - g_1 - \cdots - g_n$. Khi đó
$$ \sum_{n \ge 0} t_n s^n = \frac{1 - G(s)}{1 - s} = (1 - s)^{-1/2} = U(s) , $$
và các hệ số bằng nhau: $t_n = u_n$.

Để có các cận, ta viết $u_n = \prod_{k=1}^{n} \frac{2k - 1}{2k}$. Vì $(2k - 1)(2k + 1) \le (2k)^2$, mỗi thừa số của $u_n^2$ thỏa mãn $\big(\frac{2k - 1}{2k}\big)^2 \le \frac{2k - 1}{2k + 1}$, và tích của các vế phải thu gọn thành $\frac{1}{2n + 1}$. Vì $(2k - 1)^2 \ge 2k (2k - 2)$, mỗi thừa số với $k \ge 2$ ít nhất bằng $\frac{2k - 2}{2k} = \frac{k - 1}{k}$, và thừa số với $k = 1$ bằng $\frac14$. Vậy $u_n^2 \ge \frac14 \cdot \frac1n$. Nói riêng, $\mathbb{P}_0(\tau_0^+ = \infty) = \lim_n t_n = \lim_n u_n = 0$, nên $0$ là hồi quy. Cuối cùng $m_0 = \sum_{k \ge 0} \mathbb{P}_0(\tau_0^+ > k) \ge \sum_{n \ge 1} \frac{1}{2\sqrt{n}} = \infty$.
:::

Công thức Stirling cho $\binom{2n}{n} 4^{-n} \sim 1/\sqrt{\pi n}$ (@fig:cmc-return-tail). Vậy sau $2n$ bước, bước ngẫu nhiên vẫn còn ở xa $0$ với xác suất khoảng $1/\sqrt{\pi n}$. Một nửa số chuyến đi đã quay lại trước thời điểm $2$, nhưng khoảng một trong $56$ chuyến đi vẫn chưa quay lại sau $2000$ bước.

::: figure fig:cmc-return-tail {fig=p4-cmc-return-tail width=1.0}
Đuôi $\mathbb{P}_0(\tau_0^+ > 2n)$ của thời điểm quay lại của bước ngẫu nhiên đơn giản, trên thang lôgarit ở cả hai trục. Đường liền là giá trị chính xác $\binom{2n}{n} 4^{-n}$, với $n$ lớn nó tiến gần tới $1/\sqrt{\pi n}$, một đường thẳng có hệ số góc $-\frac12$. Các chấm là tỉ lệ của $10^5$ chuyến đi từ hạt giống numpy $6$ kéo dài hơn $2n$.
:::

## Xích sinh tử

Một xích sinh tử trên $\mathbb{N}$ di chuyển nhiều nhất $1$ ở mỗi bước. Nó có
$$ P(k, k + 1) = p_k , \qquad P(k, k - 1) = q_k , \qquad P(k, k) = 1 - p_k - q_k , $$ {#eq:cmc-birth-death}
với $q_0 = 0$, $p_k > 0$ khi $k \ge 0$, $q_k > 0$ khi $k \ge 1$ và $p_k + q_k \le 1$ với mọi $k$ (@fig:cmc-birth-death). Xích này tối giản. Bước ngẫu nhiên phản xạ @eq:cmc-reflected-walk là trường hợp $p_k = p$, $q_k = 1 - p$. P3 đã tìm các phân phối dừng của cùng các xích đó trong thời gian liên tục (@prop:mkv-birth-death-stationary).

::: figure fig:cmc-birth-death {fig=p4-cmc-birth-death width=1.0}
Một xích sinh tử trên $\mathbb{N}$. Từ $k$, nó bước lên với xác suất $p_k$, bước xuống với xác suất $q_k$, và đứng yên với xác suất $r_k = 1 - p_k - q_k$.
:::

::: proposition prop:cmc-birth-death (Tính hồi quy dương của xích sinh tử) {lean="none: thư viện này chưa phát biểu phần về tính hồi quy dương"}
Đặt $w_0 = 1$ và $w_k = \prod_{j=1}^{k} p_{j-1} / q_j$ với $k \ge 1$. Khi đó $w$ là một độ đo bất biến của @eq:cmc-birth-death. Xích là hồi quy dương khi và chỉ khi $\sum_k w_k < \infty$, và khi đó $\pi(k) = w_k / \sum_j w_j$.
:::

::: proof
Theo định nghĩa, $w_k p_k = w_{k+1} q_{k+1}$ với mỗi $k \ge 0$. Tại $y \ge 1$, tổng trong @eq:cmc-invariant bằng
$$ w_{y-1} p_{y-1} + w_y (1 - p_y - q_y) + w_{y+1} q_{y+1} = w_y q_y + w_y (1 - p_y - q_y) + w_y p_y = w_y , $$
và tại $y = 0$ nó bằng $w_0 (1 - p_0) + w_1 q_1 = w_0$. Vậy $w$ là bất biến. Nếu $\sum_k w_k < \infty$ thì $w / \sum_k w_k$ là một phân phối dừng, và xích là hồi quy dương theo @thm:cmc-positive-recurrence. Ngược lại, giả sử xích là hồi quy dương với phân phối dừng $\pi$. Nó hồi quy, nên theo @thm:cmc-invariant-measure ta có $w = c \pi$ với một $c > 0$ nào đó, và $\sum_k w_k = c$.
:::

Với bước ngẫu nhiên phản xạ, $w_k = r^k$ với $r = p/(1 - p)$. Vậy nó hồi quy dương khi và chỉ khi $p < \frac12$, với $\pi(k) = (1 - r) r^k$, và phân phối này là $\frac13 (\frac23)^k$ khi $p = 0.4$. Theo @eq:cmc-kac, $m_0 = 1/(1 - r) = (1 - p)/(1 - 2p)$, như @eq:cmc-reflected-m0 đã tìm được từ các chuyến đi.

Khi tổng các $w_k$ không có dạng đóng, ta cắt nó tại một trạng thái $K$. Nếu $p_k / q_{k+1} \le r < 1$ với mỗi $k \ge K$ thì $w_{k+1} \le r \, w_k$ ở đó, và đuôi $\sum_{k > K} w_k$ không vượt quá $T = w_K r / (1 - r)$. Đặt $W = w_0 + \cdots + w_K$, và cho $\pi_K$ là phân phối $w_k / W$ trên $\{0, \ldots, K\}$. Khi đó $\pi_K \ge \pi$ trên $\{0, \ldots, K\}$, và khoảng cách biến phân toàn phần là $d_{TV}(\pi_K, \pi) = 1 - W / \sum_j w_j \le T / (W + T)$.

::: algorithm alg:cmc-stationary-truncated (Phân phối dừng của một xích sinh tử, cắt cụt)
```go file=examples/P4/chains/chains.go region=stationary-truncated
// StationaryTruncated returns the stationary law of the birth and death chain on {0, 1, 2, ...} with the up
// probabilities p(k) and the down probabilities q(k), cut at the state K, and a bound on its total variation
// distance from the true law. The caller gives r < 1 with p(k) / q(k+1) <= r for each k >= K. The weights are
// w_0 = 1 and w_k = w_{k-1} p(k-1) / q(k); their tail beyond K is at most T = w_K r / (1 - r), and the distance is
// at most T / (W + T), where W = w_0 + ... + w_K.
func StationaryTruncated(p, q func(k int) float64, K int, r float64) (pi []float64, bound float64) {
    w := make([]float64, K+1)
    w[0] = 1
    W := 1.0
    for k := 1; k <= K; k++ {
        w[k] = w[k-1] * p(k-1) / q(k)
        W += w[k]
    }
    for k := range w {
        w[k] /= W
    }
    T := w[K] * W * r / (1 - r)
    return w, T / (W + T)
}
```
:::

::: lean alg:cmc-stationary-truncated
:::

::: example ex:cmc-birth-death-truncated (Một xích bị kéo về)
Đặt $p_k = 1/(k + 2)$ với $k \ge 0$ và $q_k = \frac12$ với $k \ge 1$. Khi đó $w_k = 2^k / (k + 1)!$, và $\sum_k w_k = (e^2 - 1)/2$, nên $\pi(0) = 2/(e^2 - 1) \approx 0.31304$. Với $k \ge 10$ ta có $p_k / q_{k+1} = 2/(k + 2) \le \frac16$. Với $K = 10$ và $r = \frac16$, hàm `StationaryTruncated` cho $\pi_K(0) \approx 0.31304$, và cận của khoảng cách nhỏ hơn $2 \cdot 10^{-6}$. Với bước ngẫu nhiên phản xạ với $p = 0.4$ và $r = \frac23$, cận bằng $(\frac23)^{K+1}$, và đây chính là khoảng cách chính xác.
:::

::: check chk:cmc-positive
1. Hãy dùng @eq:cmc-kac để tìm thời gian quay lại trung bình về $0$ của bước ngẫu nhiên phản xạ với $p = 0.25$.
2. Cho $p_k = p$ và $q_k = q$ với $k \ge 1$, với $p_0 = p$ và $p + q \le 1$. Với những $p$ và $q$ nào thì xích @eq:cmc-birth-death là hồi quy dương?
3. Từ @eq:cmc-srw-tail, hãy cho một cận trên của $\mathbb{P}_0(\tau_0^+ > 200)$ với bước ngẫu nhiên đơn giản.
:::
