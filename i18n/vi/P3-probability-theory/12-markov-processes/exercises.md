---
title: Bài tập
source: content/P3-probability-theory/12-markov-processes/exercises.md
source_hash: "cccc3ca6"
translator: agent
reviewed_by: ""
---

::: exercise exr:mkv-ar1-square {level=1}
Cho $P$ là hạch của xích AR(1) của @ex:mkv-ar1, và cho $f(y) = y^2$ và $g(y) = y^4$.

1. Tìm $P^n f$ bằng cách áp dụng $Pf(x) = a^2 x^2 + 1$ $n$ lần, và đối chiếu với phân phối $P^n(x, \cdot)$.
2. Tìm $Pg$.
:::

::: exercise exr:mkv-no-arrival {level=1}
Cho $(N_t)$ là một quá trình Poisson cường độ $\lambda$, và cố định $s, t > 0$.

1. Tìm xác suất không có lần đến nào trong $[s, s + t]$.
2. Chứng minh rằng $\mathbb{P}(N_t \ge 2) / t \to 0$ khi $t \to 0$.
:::

::: exercise exr:mkv-order-mean {level=1}
Khi $N_t = n$, tìm $\mathbb{E}[T_k]$ với $k = 1, \ldots, n$.
:::

::: exercise exr:mkv-two-state-q {level=1}
Một cái máy hoạt động trong một thời gian có phân phối $\operatorname{Exp}(\alpha)$, rồi được sửa trong một thời gian có phân phối $\operatorname{Exp}(\beta)$, và cứ thế tiếp tục. Viết ma trận Q của nó trên $\{0, 1\}$, với $0$ là trạng thái hoạt động. Tìm ma trận nhảy và phân phối dừng.
:::

::: exercise exr:mkv-ar1-stationary {level=2}
Trong xích AR(1) của @ex:mkv-ar1, cho $\pi = \mathcal{N}(0, 1/(1 - a^2))$ với $\lvert a \rvert < 1$.

1. Dùng @thm:chf-levy-continuity để chứng minh rằng $P^n(x, \cdot)$ hội tụ yếu đến $\pi$ với mỗi $x$.
2. Suy ra rằng $\pi$ là phân phối dừng duy nhất.
3. Chứng minh rằng không có phân phối dừng khi $a = 1$.
:::

::: exercise exr:mkv-superposition-race {level=2}
Cho $N^1$ và $N^2$ là các quá trình Poisson độc lập với cường độ $\lambda_1$ và $\lambda_2$. Chứng minh rằng số $K$ lần đến của $N^1$ trước lần đến đầu tiên của $N^2$ có $\mathbb{P}(K = k) = r^k (1 - r)$, $k \ge 0$, với $r = \lambda_1 / (\lambda_1 + \lambda_2)$.
:::

::: exercise exr:mkv-two-state-exp {level=2}
Với ma trận Q của @exr:mkv-two-state-q, chứng minh rằng $Q^2 = -(\alpha + \beta) Q$. Suy ra
$$ e^{tQ} = I + \frac{1 - e^{-(\alpha + \beta) t}}{\alpha + \beta} Q , $$
và tìm $P_{00}(t)$ cùng giới hạn của nó.
:::

::: exercise exr:mkv-mm1-line {level=2}
Trong hàng đợi M/M/1 với $\rho < 1$, cho $L_q$ là số trung bình dừng của các khách hàng đang chờ, không kể người đang được phục vụ. Tìm $L_q$ và thời gian chờ trung bình $W_q$ trước khi sự phục vụ bắt đầu. Kiểm tra rằng $L_q = \lambda W_q$, và tính cả hai với $\lambda = 2$ và $\mu = 3$.
:::

::: exercise exr:mkv-expected-exit {level=2}
Với bước ngẫu nhiên trên $\{0, \ldots, 6\}$ có bước lên với xác suất $p = 0.4$, đặt $g(i) = \mathbb{E}_i[H_A]$ với $A = \{0, 6\}$. Dùng @prop:mkv-chain-martingale để chứng minh rằng một hàm bị chặn $g$ với $g(0) = g(6) = 0$ và $g - Pg = 1$ trên $\{1, \ldots, 5\}$ bằng giá trị trung bình này. Tìm $g$ và $g(3)$.
:::

::: exercise exr:mkv-inspection-limit {level=2}
Cho $L_t$ là khoảng cách phủ $t$, như trong @prop:mkv-inspection, và cho $g(x) = \lambda e^{-\lambda x}$ là hàm mật độ của một khoảng cách điển hình.

1. Chứng minh rằng $L_t$ hội tụ theo phân phối, khi $t \to \infty$, đến phân phối có hàm mật độ $\lambda^2 x e^{-\lambda x}$.
2. Chứng minh rằng hàm mật độ giới hạn này bằng $x g(x) / \int_0^\infty y g(y) \, dy$, và giải thích thừa số $x$.
:::

::: exercise exr:mkv-restart-route {level=3}
Cho $S$ đếm được, và cho $\tau$ là một thời điểm dừng, chẳng hạn thời điểm chạm đầu tiên $H_B$ của một tập $B$. Hãy chứng minh tính Markov mạnh cho $\tau$ từ P1, @prop:markov-restart, không dùng không gian chính tắc: chứng minh rằng với $A \in \mathcal{F}_\tau$ và các trạng thái $y, z_1, \ldots, z_m$,
$$ \mathbb{P}(A, \tau < \infty, X_\tau = y, X_{\tau + i} = z_i \text{ với } 1 \le i \le m) = \mathbb{P}(A, \tau < \infty, X_\tau = y) \, \mathbb{P}_y(X_i = z_i \text{ với } 1 \le i \le m) . $$
:::

::: exercise exr:mkv-grid-route {level=3}
Bài tập này chứng minh @thm:mkv-poisson-increments theo một cách thứ hai, từ lưới Bernoulli của P1, Chương 5. Với $m \ge 1$, tung một đồng xu với xác suất thành công $\lambda / m$ trong mỗi khe $((j-1)/m, j/m]$. Cho $N^{(m)}_t$ đếm số lần thành công trong các khe nằm trong $[0, t]$, và cho $T^{(m)}_n$ là đầu mút phải của khe chứa lần thành công thứ $n$.

1. Chứng minh rằng với $0 = t_0 < t_1 < \cdots < t_k$, các số gia của $N^{(m)}$ hội tụ theo phân phối đến các biến $\operatorname{Poisson}(\lambda (t_i - t_{i-1}))$ độc lập (P1, @thm:poisson-limit).
2. Chứng minh rằng $(T^{(m)}_1, \ldots, T^{(m)}_K)$ hội tụ theo phân phối đến các thời điểm đến $(T_1, \ldots, T_K)$ của @eq:mkv-gaps, với mỗi $K$.
3. Suy ra phần 2 và phần 3 của @def:mkv-poisson-process cho quá trình dựng từ @eq:mkv-gaps, bằng @thm:wconv-portmanteau.
:::

::: exercise exr:mkv-colouring {level=3}
Hãy chứng minh định lý tô màu. Mỗi điểm của một quá trình Poisson cường độ $\lambda$ nhận một trong $m$ màu, với các xác suất $p_1, \ldots, p_m$, một cách độc lập. Chứng minh rằng các điểm của $m$ màu tạo thành các quá trình Poisson độc lập với cường độ $p_1 \lambda, \ldots, p_m \lambda$.
:::

::: exercise exr:mkv-finite-queue {level=3}
1. Cho $Q$ là một ma trận Q trên một tập hữu hạn $S$ và cho $\pi Q = 0$. Chứng minh rằng với mỗi $C \subseteq S$, dòng chảy ra khỏi $C$ bằng dòng chảy vào: $\sum_{x \in C, \, y \notin C} \pi(x) q(x, y) = \sum_{x \notin C, \, y \in C} \pi(x) q(x, y)$. Suy ra @prop:mkv-birth-death-stationary trên $\{0, \ldots, N\}$ với $C = \{0, \ldots, k\}$.
2. Hàng đợi M/M/1/N từ chối các khách hàng gặp $N$ khách trong hệ thống. Tìm phân phối dừng $\pi_N$ của nó, xác suất dừng để nó từ chối một lần đến, và giới hạn của $\pi_N$ khi $N \to \infty$ với $\rho < 1$. Phân phối là gì khi $\lambda = \mu$?
:::

::: exercise exr:mkv-erlang1909 {level=4 source=erlang1909}
Hãy đọc bài báo năm 1909 của Erlang về các cuộc gọi điện thoại. Ông giả thiết gì về thời điểm của các cuộc gọi, và ông chứng minh gì về số cuộc gọi trong một khoảng? Phát biểu lại kết quả của ông bằng @def:mkv-poisson-process và @thm:mkv-poisson-increments.
:::

::: exercise exr:mkv-kolmogorov1931 {level=4 source=kolmogorov1931b}
Bài báo năm 1931 của Kolmogorov thiết lập các quá trình thời gian liên tục qua các hàm chuyển của chúng. Hãy tìm các phương trình xuôi và ngược trong đó, và so sánh chúng với @prop:mkv-forward-backward. Ông đặt những điều kiện nào lên các hàm chuyển?
:::

::: exercise exr:mkv-gillespie-compute {level=2 compute=true}
Dùng `Gillespie`, `TimeFractions` và `Stationary` của `examples/P3/markov` với ma trận Q của @eq:mkv-q3.

1. Chạy xích từ trạng thái $1$ (chỉ số $0$ trong Go) đến $T = 10^4$ với các hạt giống $1$ đến $5$, và so sánh các tỉ lệ thời gian với $\pi$.
2. Đếm số bước nhảy trên một đơn vị thời gian, và so sánh với $\sum_x \pi(x) q(x)$.
3. Lặp lại phần 1 với $T = 10^2$, $10^3$ và $10^5$. Sai số lớn nhất thay đổi thế nào theo $T$?
:::

::: exercise exr:mkv-lean-poisson-sum {level=2 lean=true}
Mathlib chứng minh rằng tổng của hai biến Poisson độc lập là một biến Poisson, dưới tên `ProbabilityTheory.IndepFun.hasLaw_add_poissonMeasure`. Theo @prop:mkv-superposition, đây là số đếm tại thời điểm $1$ của hai quá trình được gộp. Hãy chứng minh trường hợp các cường độ $2$ và $3$.

```lean
open MeasureTheory ProbabilityTheory Real
open scoped NNReal Nat

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} {X Y : Ω → ℕ}
    (hXY : IndepFun X Y P) (hX : HasLaw X Po(2) P) (hY : HasLaw Y Po(3) P) (k : ℕ) :
    P.real {ω | X ω + Y ω = k} = exp (-5) * 5 ^ k / k ! := by
  sorry
```
:::
