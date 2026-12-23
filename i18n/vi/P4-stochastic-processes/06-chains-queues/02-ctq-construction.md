---
title: Xích từ các bước nhảy và các đồng hồ
source: content/P4-stochastic-processes/06-chains-queues/02-ctq-construction.md
source_hash: "e261da11"
translator: agent
reviewed_by: ""
---

Cho $S$ là một tập đếm được và $Q$ là một [[q-matrix|ma trận Q]] trên $S$ (@def:mkv-q-matrix). Như vậy $q(x, y) \ge 0$ là tốc độ nhảy từ $x$ đến $y \ne x$, và $q(x) = -q(x, x) = \sum_{y \ne x} q(x, y)$ là hữu hạn. Ta cho phép $\sup_x q(x) = \infty$. Xích nhảy $(Y_n)$ có ma trận $\Pi$, và khi biết xích nhảy, các thời gian lưu $S_1, S_2, \ldots$ độc lập với $S_n \sim \operatorname{Exp}(q(Y_{n-1}))$ (@def:mkv-jump-chain). Các thời điểm nhảy là $J_0 = 0$ và $J_n = S_1 + \cdots + S_n$.

Một trạng thái $x$ với $q(x) = 0$ là trạng thái hấp thụ. Ở đó thời gian lưu bằng $\infty$. Khi đó xích nhảy lặp lại $x$, nhưng các bước này không bao giờ được nhìn thấy.

## Thời điểm bùng nổ {#sec:ctq-explosion-time}

Trên một tập hữu hạn, $J_n \to \infty$. Trên một tập vô hạn, các thời gian lưu có thể có tổng hữu hạn.

::: definition def:ctq-explosion-time (Thời điểm bùng nổ)
**Thời điểm bùng nổ** của xích là
$$ \zeta = \lim_{n \to \infty} J_n = \sum_{n=1}^{\infty} S_n \in (0, \infty] . $$
Quỹ đạo bùng nổ nếu $\zeta < \infty$. Ma trận Q $Q$ được gọi là bùng nổ nếu $\mathbb{P}_x(\zeta < \infty) > 0$ với một $x \in S$ nào đó, và không bùng nổ trong trường hợp ngược lại.
:::

::: lean def:ctq-explosion-time
:::

Tại $\zeta$ đã có vô hạn bước nhảy xảy ra, và các tốc độ không cho biết xích phải đi đâu. Ta dừng xích tại đó (@fig:ctq-construction).

::: definition def:ctq-minimal-chain (Xích tối tiểu)
Cho $\partial$ là một điểm nằm ngoài $S$. **Xích tối tiểu** với ma trận Q $Q$ là quá trình
$$ X_t = Y_n \ \text{ với } J_n \le t < J_{n+1}, \qquad X_t = \partial \ \text{ với } t \ge \zeta . $$
Các ma trận chuyển của nó là $P_t(x, y) = \mathbb{P}_x(X_t = y)$ với $x, y \in S$ và $t \ge 0$.
:::

::: lean def:ctq-minimal-chain
:::

Điểm $\partial$ không phải là một trạng thái, và các ma trận $P_t$ không nhắc đến nó. Vì vậy các tổng hàng có thể nhỏ hơn $1$:
$$ \sum_{y \in S} P_t(x, y) = \mathbb{P}_x(\zeta > t) \le 1 . $$ {#eq:ctq-row-sum}
Mọi tổng hàng đều bằng $1$ với mọi $t$ đúng khi $Q$ không bùng nổ. Chữ “tối tiểu” được giải thích bởi @thm:ctq-backward.

::: figure fig:ctq-construction {fig=p4-ctq-construction width=1.0}
Một quỹ đạo của xích tối tiểu. Xích nhảy $Y_0, Y_1, \ldots$ cho độ cao của các bậc, và các thời gian lưu $S_1, S_2, \ldots$ cho độ dài của chúng. Các chấm tô đặc thuộc về quỹ đạo, vì quỹ đạo liên tục bên phải.
:::

Định nghĩa này là một thuật toán. @alg:mkv-gillespie chạy một xích với một ma trận hữu hạn. Với một tập đếm được, một hàm liệt kê các bước nhảy ra khỏi một trạng thái. Hàm `visit` có thể kết thúc lần chạy, chẳng hạn khi xích đạt một mức cao. Một xích bùng nổ cần điều này, vì vòng lặp sẽ không bao giờ đi đến mốc thời gian cuối.

::: algorithm alg:ctq-gillespie (Chạy một xích trên một tập đếm được)
```go file=examples/P4/queues/queues.go region=gillespie
// Rates lists the states that a chain can jump to from x, and the rate of each jump.
type Rates[S any] func(x S) (to []S, rate []float64)

// Run follows the minimal chain from x. It calls visit with each state, the time of entry and the time of the next
// jump. It stops at the horizon, in a state of rate 0, or when visit returns false.
func Run[S any](rates Rates[S], x S, horizon float64, rng *rand.Rand, visit func(x S, in, out float64) bool) {
    for t := 0.0; t < horizon; {
        to, rate := rates(x)
        q := 0.0
        for _, r := range rate {
            q += r
        }
        out := horizon
        if q > 0 {
            out = min(t+rng.ExpFloat64()/q, horizon)
        }
        if !visit(x, t, out) || out == horizon {
            return
        }
        u := rng.Float64() * q
        i := 0
        for ; i < len(rate)-1 && u >= rate[i]; i++ {
            u -= rate[i]
        }
        t, x = out, to[i]
    }
}
```
:::

::: lean alg:ctq-gillespie
:::

## Tính Markov {#sec:ctq-markov}

Cho $\mathcal{F}_t$ là $\sigma$-đại số sinh bởi các $X_s$ với $s \le t$.

::: lemma lem:ctq-markov (Tính Markov của xích tối tiểu) {lean="none: Mathlib không có xích Markov thời gian liên tục và không có tính Markov cho chúng"}
Cho $s \ge 0$ và $x \in S$. Khi biết $\mathcal{F}_s$ và $X_s = x$, quá trình $(X_{s+t})_{t \ge 0}$ là một xích tối tiểu với ma trận Q $Q$ xuất phát từ $x$. Vậy $P_{s+t} = P_s P_t$. Hơn nữa, với $h \ge 0$ và $x, y \in S$,
$$ P_h(x, x) \ge e^{-q(x) h}, \qquad |P_{t+h}(x, y) - P_t(x, y)| \le 1 - e^{-q(x) h} . $$ {#eq:ctq-continuity}
:::

::: proof
Cho $A$ là một biến cố cố định các giá trị $X_{s_1}, \ldots, X_{s_k}$ tại hữu hạn thời điểm không quá $s$. Các biến cố như vậy sinh ra $\mathcal{F}_s$, và chúng đóng đối với phép giao. Trên $B_n = \{J_n \le s < J_{n+1}, Y_n = x\}$, biến cố $A$ chỉ phụ thuộc vào $Y_0, \ldots, Y_n$ và $S_1, \ldots, S_n$. Khi biết các biến này, với $J_n \le s$ và $Y_n = x$, biến cố $B_n$ nói rằng $S_{n+1} > s - J_n$. Thời gian lưu $S_{n+1}$ có phân phối $\operatorname{Exp}(q(x))$. Theo tính không nhớ (@thm:exponential-memoryless), phần còn lại $S_{n+1} - (s - J_n)$ trên $B_n$ lại có phân phối $\operatorname{Exp}(q(x))$. Nếu $q(x) = 0$, cả hai đều bằng $\infty$. Các bước nhảy và các thời gian lưu về sau không phụ thuộc vào $S_{n+1}$, và chúng tuân theo các quy tắc của cách dựng từ $Y_n = x$. Vậy trên $A \cap B_n$, quá trình sau $s$ là một xích tối tiểu xuất phát từ $x$. Lấy tổng theo $n$.

Với $A$ là toàn không gian và $X_0 = x$, điều này cho $P_{s+t}(x, y) = \sum_z P_s(x, z) P_t(z, y)$. Cận thứ nhất của @eq:ctq-continuity đúng vì một xích với $S_1 > h$ vẫn còn ở $x$ tại thời điểm $h$. Với cận thứ hai, ta viết
$$ P_{t+h}(x, y) - P_t(x, y) = \big(P_h(x, x) - 1\big) P_t(x, y) + \sum_{z \ne x} P_h(x, z) P_t(z, y) . $$
Số hạng thứ nhất nằm trong $[-(1 - P_h(x, x)), 0]$ và số hạng thứ hai nằm trong $[0, 1 - P_h(x, x)]$.
:::

Vậy với mỗi cặp $x, y$, hàm $t \mapsto P_t(x, y)$ liên tục, và $P_t(x, x) > 0$ với mọi $t$. Ta cũng cần khởi động lại xích tại các thời điểm ngẫu nhiên. Cho $H$ là một thời điểm nhảy $J_N$, trong đó $N$ là một [[stopping-time|thời điểm dừng]] của dãy các cặp $(Y_n, S_n)$. Các cặp này tạo thành một xích Markov thời gian rời rạc. Xét trên $\{H < \infty\}$. Theo [[strong-markov-property|tính Markov mạnh]] trong thời gian rời rạc (@thm:mkv-strong-markov), khi biết $X_H$, quá trình sau $H$ là một xích tối tiểu xuất phát từ $X_H$, độc lập với quá khứ cho đến $H$.

::: example ex:ctq-first-rates (Hai xích cần ghi nhớ)
Một xích sinh thuần túy trên $\{1, 2, 3, \ldots\}$ chỉ nhảy từ $n$ đến $n + 1$, với tốc độ $b_n > 0$. Với $b_n = n$, đó là **quá trình Yule** tốc độ $1$, ký hiệu $(N_t)$: mỗi cá thể trong $n$ cá thể tách đôi với tốc độ $1$, độc lập với các cá thể khác. Xích thứ hai có $b_n = n^2$. Trong cả hai trường hợp $Y_n = Y_0 + n$, và mọi tính ngẫu nhiên đều nằm ở các đồng hồ.
:::

::: check chk:ctq-construction
1. Trạng thái $x$ có $q(x) = 0$. Hãy tìm $P_t(x, y)$ với mọi $y$ và $t$.
2. Nếu $Q$ bùng nổ từ $x$, thì với những $t$ nào hàng $x$ của $P_t$ có thể có tổng nhỏ hơn $1$?
3. Một xích có $q(x) = 2$. Thay đổi lớn nhất có thể của $P_t(x, y)$ trong một khoảng thời gian dài $0.1$ là bao nhiêu?
:::
