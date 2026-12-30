---
title: Xích thời gian liên tục
source: content/P3-probability-theory/12-markov-processes/06-mkv-continuous-time.md
source_hash: "05bafed7"
translator: agent
reviewed_by: ""
---

Một phân tử chuyển đổi giữa ba dạng $1$, $2$ và $3$. Ở dạng $1$, nó biến thành dạng $2$ với tốc độ $2$ và thành dạng $3$ với tốc độ $1$. Vậy nó chờ một thời gian mũ cường độ $3$, theo @prop:mkv-superposition, rồi chuyển sang $2$ với xác suất $\frac23$ và sang $3$ với xác suất $\frac13$. Các dạng khác hoạt động theo cùng cách, với các tốc độ nằm trong các hàng của
$$ Q = \begin{pmatrix} -3 & 2 & 1 \\ 1 & -2 & 1 \\ 1 & 2 & -3 \end{pmatrix} . $$ {#eq:mkv-q3}
Hàm Go `Gillespie` chạy quy tắc này đến thời điểm $10^4$ với hạt giống $7$. Phân tử thực hiện $24\,902$ bước nhảy, và nó ở trong ba dạng với các tỉ lệ thời gian $0.2513$, $0.5007$ và $0.2480$, gần với $\frac14$, $\frac12$ và $\frac14$.

::: definition def:mkv-q-matrix (Ma trận Q)
Cho $S$ là một tập đếm được. Một **ma trận Q** trên $S$ là một ma trận $Q = (q(x, y))_{x, y \in S}$ với $q(x, y) \ge 0$ khi $x \ne y$ và $\sum_y q(x, y) = 0$ với mỗi $x$. Số $q(x) = -q(x, x) = \sum_{y \ne x} q(x, y)$ là tốc độ rời $x$, và nó hữu hạn.
:::

::: lean def:mkv-q-matrix
:::

::: definition def:mkv-jump-chain (Xích nhảy và thời gian lưu)
Ma trận nhảy của $Q$ có các phần tử $\Pi(x, y) = q(x, y) / q(x)$ với $y \ne x$ và $\Pi(x, x) = 0$ khi $q(x) > 0$, và $\Pi(x, x) = 1$ khi $q(x) = 0$. Một xích Markov $(Y_n)$ với ma trận $\Pi$ là một **xích nhảy** của $Q$. Cho $E_1, E_2, \ldots$ độc lập với phân phối $\operatorname{Exp}(1)$, độc lập với $(Y_n)$. **Thời gian lưu** ở trạng thái $Y_{n-1}$ là $S_n = E_n / q(Y_{n-1})$, với $S_n = \infty$ khi $q(Y_{n-1}) = 0$.
:::

::: lean def:mkv-jump-chain
:::

Vậy $S_n$ có phân phối $\operatorname{Exp}(q(x))$ khi $Y_{n-1} = x$. Các thời điểm nhảy là $J_0 = 0$ và $J_n = S_1 + \cdots + S_n$.

::: definition def:mkv-continuous-chain (Xích Markov thời gian liên tục)
Cho $Q$ là một ma trận Q trên một tập hữu hạn $S$, và cho $(Y_n)$ và $(S_n)$ như trong @def:mkv-jump-chain, với $Y_0 \sim \mu$. Quá trình
$$ X_t = Y_n \quad \text{với } J_n \le t < J_{n+1} $$
là **xích Markov thời gian liên tục** với ma trận Q $Q$ và phân phối ban đầu $\mu$.
:::

::: lean def:mkv-continuous-chain
:::

Vì $S_n \ge E_n / \max_x q(x)$ và $\sum_n E_n = \infty$ theo luật mạnh, ta có $J_n \to \infty$ và $X_t$ được xác định với mọi $t$. Trên một tập vô hạn, các bước nhảy có thể dồn lại trước một thời điểm hữu hạn, và khi đó cần cẩn thận hơn [@norris1997, Chapter 2]. Cách dựng này là thuật toán Gillespie [@gillespie1977].

::: algorithm alg:mkv-gillespie (Một xích thời gian liên tục từ ma trận Q của nó) {lean="none: được các phép thử Go kiểm tra"}
```go file=examples/P3/markov/markov.go region=gillespie
// Gillespie runs the chain in continuous time with the Q-matrix q from the
// state x0 up to the time T. In the state x it waits an exponential time of
// rate -q[x][x], then jumps to y with probability q[x][y] / (-q[x][x]). The
// result holds the jump times (from 0) and the states entered at them.
func Gillespie(rng *rand.Rand, q [][]float64, x0 int, T float64) (times []float64, states []int) {
    t, x := 0.0, x0
    times, states = []float64{0}, []int{x0}
    for {
        rate := -q[x][x]
        if rate <= 0 {
            return times, states
        }
        t += rng.ExpFloat64() / rate
        if t > T {
            return times, states
        }
        u := rng.Float64() * rate
        y := -1
        for z, r := range q[x] {
            if z == x || r <= 0 {
                continue
            }
            y = z
            u -= r
            if u < 0 {
                break
            }
        }
        x = y
        times = append(times, t)
        states = append(states, x)
    }
}

```
:::

@fig:mkv-q-matrix vẽ xích của @eq:mkv-q3 dưới dạng một đồ thị và chạy nó.

::: figure fig:mkv-q-matrix {fig=p3-mkv-q-matrix width=1.0 panels=2}
Xích với ma trận Q @eq:mkv-q3. (a) Ba trạng thái với một mũi tên từ $x$ đến $y$ cho mỗi tốc độ $q(x, y) > 0$. (b) Một quỹ đạo từ trạng thái $1$ đến thời điểm $5$, hạt giống numpy $7$. Các thời gian lưu có phân phối mũ, và các bước nhảy tuân theo ma trận nhảy.
:::

## Hàm mũ ma trận

::: theorem thm:mkv-matrix-exponential (Các xác suất chuyển là $e^{tQ}$) {lean="none: thư viện này chưa tính luật của xích dựng từ xích nhảy và các thời gian lưu"}
Cho $(X_t)$ là một xích Markov thời gian liên tục với ma trận Q $Q$ trên một tập hữu hạn $S$. Khi đó
$$ \mathbb{P}_x(X_t = y) = \big(e^{tQ}\big)(x, y) \quad \text{với mọi } x, y \in S \text{ và } t \ge 0 . $$
Vậy $P(t) = e^{tQ}$ là một ma trận ngẫu nhiên, và $P(s + t) = P(s) P(t)$.
:::

::: proof
Đặt $p_t(x, y) = \mathbb{P}_x(X_t = y)$. Nếu $q(x) = 0$, thì $X_t = x$ với mọi $t$, và hàng $x$ của $Q$ bằng $0$, nên hàng $x$ của $e^{tQ}$ là hàng của $I$. Cho $q(x) > 0$, và tách tại bước nhảy đầu tiên $J_1 = E_1 / q(x)$. Trên $\{J_1 > t\}$, ta có $X_t = x$, và $\mathbb{P}_x(J_1 > t) = e^{-q(x) t}$. Sau $J_1$, quá trình được dựng theo cùng quy tắc từ $(Y_1, Y_2, \ldots)$ và $(E_2, E_3, \ldots)$. Theo tính chất Markov của $(Y_n)$ tại thời điểm $1$ và tính độc lập của các $E_n$, khi $Y_1 = z$ nó là xích xuất phát từ $z$, độc lập với $J_1$. Vậy
$$ p_t(x, y) = e^{-q(x) t} \, \mathbf{1}_{\{x = y\}} + \int_0^t q(x) e^{-q(x) s} \sum_{z \ne x} \Pi(x, z) \, p_{t-s}(z, y) \, ds . $$
Đổi biến $u = t - s$, dùng $q(x) \Pi(x, z) = q(x, z)$, và nhân với $e^{q(x) t}$:
$$ e^{q(x) t} p_t(x, y) = \mathbf{1}_{\{x = y\}} + \int_0^t e^{q(x) u} \sum_{z \ne x} q(x, z) \, p_u(z, y) \, du . $$
Hàm dưới dấu tích phân bị chặn, nên vế phải liên tục theo $t$. Vậy $p_t$ liên tục, hàm dưới dấu tích phân liên tục, và vế phải khả vi. Lấy đạo hàm ta được
$$ \frac{d}{dt} p_t(x, y) = -q(x) p_t(x, y) + \sum_{z \ne x} q(x, z) \, p_t(z, y) = \big(Q P(t)\big)(x, y) . $$
Vậy $P'(t) = Q P(t)$ với $P(0) = I$. Khi đó $\frac{d}{dt}\big(e^{-tQ} P(t)\big) = e^{-tQ}\big(-Q P(t) + Q P(t)\big) = 0$, nên $e^{-tQ} P(t) = I$ và $P(t) = e^{tQ}$ (A1, Chương 9). Các hàng của $P(t)$ là các phân phối, và $e^{(s+t)Q} = e^{sQ} e^{tQ}$.
:::

::: proposition prop:mkv-forward-backward (Phương trình xuôi và phương trình ngược)
Trên một tập hữu hạn, $P(t) = e^{tQ}$ thỏa mãn phương trình ngược $P'(t) = Q P(t)$ và phương trình xuôi $P'(t) = P(t) Q$, với $P(0) = I$. Một phân phối $\pi$ thỏa mãn $\pi P(t) = \pi$ với mọi $t \ge 0$ khi và chỉ khi $\pi Q = 0$.
:::

::: proof
Chuỗi $e^{tQ} = \sum_n t^n Q^n / n!$ có thể lấy đạo hàm từng số hạng, và $Q$ giao hoán với mỗi $Q^n$, nên $P' = QP = PQ$. Nếu $\pi Q = 0$, thì $\frac{d}{dt} \pi P(t) = \pi Q P(t) = 0$, nên $\pi P(t) = \pi P(0) = \pi$. Nếu $\pi P(t) = \pi$ với mọi $t$, đạo hàm tại $t = 0$ cho $\pi Q = 0$.
:::

::: lean prop:mkv-forward-backward
:::

Phương trình ngược đến từ bước nhảy đầu tiên. Phương trình xuôi đến từ bước nhảy cuối cùng trước $t$: $\frac{d}{dt} p_t(x, y) = \sum_z p_t(x, z) q(z, y)$, dòng chảy vào $y$ trừ dòng chảy ra khỏi nó. Kolmogorov đã viết cả hai phương trình năm 1931 [@kolmogorov1931b].

Với @eq:mkv-q3, $\pi = (\frac14, \frac12, \frac14)$ là nghiệm của $\pi Q = 0$. Cho $\Pi_\infty$ là ma trận có ba hàng đều bằng $\pi$. Khi đó $Q = 4(\Pi_\infty - I)$, và $\Pi_\infty^2 = \Pi_\infty$, nên
$$ e^{tQ} = e^{-4t} e^{4t \Pi_\infty} = e^{-4t}\big(I + (e^{4t} - 1) \Pi_\infty\big) = \Pi_\infty + e^{-4t}(I - \Pi_\infty) . $$
Chẳng hạn $\mathbb{P}_1(X_t = 1) = \frac14 + \frac34 e^{-4t}$. Hàm Go `ExpQ` tính $e^{tQ}$ bằng phương pháp chia tỉ lệ và bình phương. Hàng đầu tiên của nó là $(0.3515, 0.4323, 0.2162)$ tại $t = 0.5$ và $(0.2503, 0.4998, 0.2499)$ tại $t = 2$. Hàm `TransitionAt` chạy $10^5$ xích từ trạng thái $1$ đến thời điểm $0.5$ với hạt giống $8$, và tìm được các tỉ lệ $0.3511$, $0.4335$ và $0.2155$. @fig:mkv-matrix-exponential vẽ hàng đầu tiên theo $t$.

::: figure fig:mkv-matrix-exponential {fig=p3-mkv-matrix-exponential width=0.62}
Hàng đầu tiên của $e^{tQ}$ với @eq:mkv-q3, các đường cong $\mathbb{P}_1(X_t = y)$ với $y = 1, 2, 3$ và $t \le 1.5$. Chúng tiến tới $\frac14$, $\frac12$ và $\frac14$ với tốc độ $e^{-4t}$. Các chấm là tỉ lệ của $4000$ lần chạy xích từ trạng thái $1$, hạt giống numpy $8$.
:::

Sự hội tụ này đúng với mọi xích hữu hạn có thể đi từ mỗi trạng thái đến mọi trạng thái khác. Cho $Q$ là một ma trận Q như vậy, và đặt $c = \max_x q(x)$. Ma trận $Q + cI$ không có phần tử âm, và $e^{hQ} = e^{-ch} \sum_n h^n (Q + cI)^n / n!$. Vậy với mỗi $h > 0$, mọi phần tử của $P(h)$ đều dương. Theo P1, @thm:stationary-exists-unique và @thm:markov-convergence, xích $X_0, X_h, X_{2h}, \ldots$ với ma trận $P(h)$ có một phân phối dừng duy nhất $\pi$, và $P(nh) \to \Pi_\infty$, ma trận có các hàng bằng $\pi$. Với $t = nh + s$ trong đó $0 \le s < h$, ta có $P(t) - \Pi_\infty = P(s)\big(P(nh) - \Pi_\infty\big)$, vì $P(s) \Pi_\infty = \Pi_\infty$. Vậy $P(t)(x, y) \to \pi(y)$ khi $t \to \infty$. Vì $P(t)$ và $P(h)$ giao hoán, $\pi P(t)$ là phân phối dừng của $P(h)$, nên $\pi P(t) = \pi$ và $\pi Q = 0$ theo @prop:mkv-forward-backward. Mỗi phân phối với $\pi' Q = 0$ có $\pi' P(h) = \pi'$, nên $\pi' = \pi$.

## Xích sinh tử

Một **xích sinh tử** trên $S = \{0, 1, 2, \ldots\}$, hoặc trên $\{0, \ldots, N\}$, chỉ chuyển sang một trạng thái kề. Nó có các tốc độ $q(k, k + 1) = \lambda_k$ và $q(k, k - 1) = \mu_k$, với $\mu_0 = 0$, và với $\lambda_N = 0$ trên $\{0, \ldots, N\}$. Mọi tốc độ khác ngoài đường chéo đều bằng $0$. Trên một $S$ vô hạn, ta viết $\pi Q = 0$ cho các phương trình $\sum_x \pi(x) q(x, y) = 0$, mỗi phương trình có nhiều nhất ba số hạng.

::: proposition prop:mkv-birth-death-stationary (Phân phối dừng của xích sinh tử)
Cho $\mu_k > 0$ với mỗi $k \ge 1$ trong $S$. Một phân phối $\pi$ trên $S$ thỏa mãn $\pi Q = 0$ khi và chỉ khi
$$ \pi(k) \lambda_k = \pi(k + 1) \mu_{k+1} \quad \text{với mỗi } k \text{ sao cho } k + 1 \in S , $$ {#eq:mkv-detailed-balance}
tức là $\pi(k) = \pi(0) \prod_{j=1}^{k} \lambda_{j-1} / \mu_j$. Vậy một phân phối như thế tồn tại đúng khi $\sum_k \prod_{j=1}^{k} \lambda_{j-1} / \mu_j < \infty$, và khi đó nó duy nhất.
:::

::: proof
Cột $0$ của $\pi Q = 0$ là $-\pi(0) \lambda_0 + \pi(1) \mu_1 = 0$, chính là @eq:mkv-detailed-balance với $k = 0$. Cột $k \ge 1$ là
$$ \pi(k - 1) \lambda_{k-1} - \pi(k) (\lambda_k + \mu_k) + \pi(k + 1) \mu_{k+1} = 0 . $$
Nếu @eq:mkv-detailed-balance đúng với $k - 1$, số hạng đầu tiên triệt tiêu $\pi(k) \mu_k$, và phần còn lại là @eq:mkv-detailed-balance với $k$. Vậy theo quy nạp, $\pi Q = 0$ cho @eq:mkv-detailed-balance. Ngược lại, @eq:mkv-detailed-balance với $k - 1$ và $k$ cho cột $k$. Từ đó suy ra công thức tích, và $\pi(0)$ được xác định bởi $\sum_k \pi(k) = 1$.
:::

::: lean prop:mkv-birth-death-stationary
:::

Phương trình @eq:mkv-detailed-balance nói rằng dòng chảy từ $k$ sang $k + 1$ bằng dòng chảy ngược lại, như trong cân bằng chi tiết của P1, @def:reversible-chain.

::: check chk:mkv-continuous-time
1. Viết ma trận nhảy của @eq:mkv-q3, và tìm thời gian lưu trung bình ở mỗi trạng thái.
2. Từ $e^{tQ} = \Pi_\infty + e^{-4t}(I - \Pi_\infty)$, tìm $\mathbb{P}_1(X_t = 2)$, và đối chiếu với giá trị $0.4323$ tại $t = 0.5$.
3. Với @eq:mkv-q3, chứng minh rằng $\tilde\pi(x) = \pi(x) q(x) / \sum_z \pi(z) q(z)$ là phân phối dừng của ma trận nhảy. Tỉ lệ các bước nhảy đi tới dạng $2$ là bao nhiêu, và vì sao nó nhỏ hơn $\frac12$?
:::
