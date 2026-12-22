---
title: Bài tập
source: content/P4-stochastic-processes/02-countable-chains/exercises.md
source_hash: "ebbe134b"
translator: agent
reviewed_by: ""
---

::: exercise exr:cmc-rain-spells-law {level=1}
Trong xích mưa @eq:cmc-rain-chain, một đợt mưa là một chuỗi ngày mưa liên tiếp cực đại.

1. Hãy tìm phân phối của độ dài một đợt mưa, và kỳ vọng của nó. Hãy so sánh kỳ vọng đó với trung bình $1.97$ của $263$ đợt mưa trọn vẹn trong bản ghi.
2. Hãy làm tương tự với các đợt khô, với trung bình $7.17$ của $241$ đợt khô trọn vẹn.
3. Đợt khô dài nhất của bản ghi có $44$ ngày. Hãy tìm xác suất để một đợt khô của xích có từ $44$ ngày trở lên, và số đợt như vậy trung bình trong $241$ đợt.
:::

::: exercise exr:cmc-walk-transient {level=1}
Cho $0 < p < 1$ với $p \ne \frac12$, và cho $q = 1 - p$. Với bước ngẫu nhiên trên $\mathbb{Z}$ với $P(x, x + 1) = p$ và $P(x, x - 1) = q$, hãy chứng tỏ rằng $P^{2n}(0, 0) = \binom{2n}{n} (pq)^n \le (4pq)^n$. Từ đó, cùng với P1, @thm:recurrence-criterion, hãy suy ra rằng bước ngẫu nhiên là tạm thời mà không dùng luật mạnh.
:::

::: exercise exr:cmc-two-step {level=1}
Cho $(X_n)$ là xích mưa @eq:cmc-rain-chain. Hãy chứng tỏ rằng $Y_n = X_{2n}$ là một xích Markov với ma trận $P^2$. Hãy tìm $P^2(0, 1)$ và $P^2(1, 1)$, và chứng tỏ rằng $Y$ có cùng phân phối dừng với $X$.
:::

::: exercise exr:cmc-finite-recurrent {level=1}
Cho $P$ là một xích trên một tập hữu hạn $S$.

1. Hãy chứng tỏ rằng có một trạng thái hồi quy.
2. Hãy chứng tỏ rằng mỗi lớp đóng là hồi quy.
3. Từ @thm:cmc-positive-recurrence và P1, @thm:stationary-exists-unique, hãy suy ra rằng một xích tối giản trên $S$ là hồi quy dương.
:::

::: exercise exr:cmc-reflected-walk {level=2}
Cho $P$ là bước ngẫu nhiên phản xạ @eq:cmc-reflected-walk.

1. Cho $p > \frac12$. Hãy chạy bước ngẫu nhiên trên $\mathbb{Z}$ của @prop:cmc-transient-invariant với cùng các bước. Hãy chứng tỏ rằng bước ngẫu nhiên phản xạ luôn ở cao ít nhất bằng nó, và suy ra rằng bước ngẫu nhiên phản xạ là tạm thời.
2. Cho $p = \frac12$, và cho $(S_n)$ là bước ngẫu nhiên đơn giản trên $\mathbb{Z}$. Đặt $g(x) = x$ với $x \ge 0$ và $g(x) = -1 - x$ với $x < 0$. Hãy chứng tỏ rằng $g(S_n)$ là bước ngẫu nhiên phản xạ.
3. Hãy suy ra rằng khi $p = \frac12$, bước ngẫu nhiên phản xạ là hồi quy, và độ đo đếm là bất biến. Hãy chứng tỏ rằng nó là hồi quy không.
:::

::: exercise exr:cmc-ehrenfest {level=3 source=ehrenfest1907}
Trong xích Ehrenfest với $N$ quả bóng, trạng thái là số quả bóng trong bình thứ nhất. Ở mỗi bước, một trong $N$ quả bóng được chọn ngẫu nhiên đều và được chuyển sang bình kia. Phân phối dừng của xích là $\pi(k) = \binom{N}{k} 2^{-N}$ (P1, @ex:markov-ehrenfest-stationary).

1. Hãy tìm thời gian quay lại trung bình về $N$ và về $N/2$, với $N$ chẵn.
2. Với $N = 10$, hãy so sánh chúng với các trung bình mô phỏng $1023.0$ qua $3000$ lần quay lại $10$ và $4.06$ qua $10^5$ lần quay lại $5$.
3. Với $N = 100$ và một bước mỗi giây, thời gian quay lại trung bình về $N$ dài bao nhiêu năm?
:::

::: exercise exr:cmc-dry-counter {level=2}
Cho $(X_n)$ là xích mưa xuất phát từ một ngày mưa, $X_0 = 1$, và cho $Z_n$ là số ngày khô kể từ ngày mưa gần nhất, với $Z_n = 0$ khi ngày $n$ là ngày mưa.

1. Hãy chứng tỏ rằng $(Z_n)$ là một xích Markov trên $\mathbb{N}$, với $P(0, 0) = 1 - b$, $P(0, 1) = b$, $P(k, 0) = a$ và $P(k, k + 1) = 1 - a$ với $k \ge 1$.
2. Hãy tìm phân phối dừng của nó, và kiểm tra rằng $\pi(0) = 269/1343$.
3. Hãy tìm kỳ vọng dừng của $Z_n$.
:::

::: exercise exr:cmc-all-invariant {level=2}
Với bước ngẫu nhiên trên $\mathbb{Z}$ của @prop:cmc-transient-invariant với $p \ne \frac12$, hãy chứng tỏ rằng mỗi độ đo bất biến có dạng $\alpha \lambda_1 + \beta \lambda_2$ với $\alpha, \beta \ge 0$. Điều gì thay đổi khi $p = \frac12$?
:::

::: exercise exr:cmc-lazy {level=2}
Cho $P$ tối giản trên $S$.

1. Hãy chứng tỏ rằng nếu $P(x, x) > 0$ với một $x$ thì $P$ không tuần hoàn.
2. Đặt $Q = \frac12 (I + P)$. Hãy chứng tỏ rằng $Q$ tối giản và không tuần hoàn, và rằng $\pi Q = \pi$ khi và chỉ khi $\pi P = \pi$.
3. Cho $P$ hồi quy dương với phân phối dừng $\pi$. Hãy suy ra rằng $Q^n(x, y) \to \pi(y)$ với mọi $x, y$, kể cả khi $P$ tuần hoàn.
:::

::: exercise exr:cmc-descent {level=2}
Cho $P$ là bước ngẫu nhiên phản xạ @eq:cmc-reflected-walk với $p < \frac12$, và cho $k \ge 1$.

1. Hãy chứng tỏ rằng trước $\tau_0$, bước ngẫu nhiên xuất phát từ $k$ di chuyển như bước ngẫu nhiên trên $\mathbb{Z}$ với cùng các bước.
2. Hãy dùng đẳng thức Wald (P3, @thm:mart-wald) để chứng tỏ rằng $\mathbb{E}_k[\tau_0] = k / (1 - 2p)$.
3. Hãy kiểm tra rằng kết quả này khớp với @eq:cmc-reflected-m0, và với $200$ bước của @pit:cmc-slow-start.
:::

::: exercise exr:cmc-pairs {level=3}
Cho $P$ tối giản và hồi quy dương trên $S$ với phân phối dừng $\pi$, và cho $S_2 = \{(x, y) : P(x, y) > 0\}$.

1. Hãy chứng tỏ rằng $Y_k = (X_k, X_{k+1})$ là một xích tối giản trên $S_2$, với phân phối dừng $\pi_2(x, y) = \pi(x) P(x, y)$.
2. Hãy suy ra rằng $\frac1n \sum_{k < n} g(X_k, X_{k+1}) \to \sum_{x, y} \pi(x) P(x, y) \, g(x, y)$ hầu chắc chắn với mỗi $g$ bị chặn, từ mọi điểm xuất phát.
3. Cho $N_n(x, y)$ đếm các bước $k < n$ từ $x$ sang $y$, và $N_n(x) = \sum_y N_n(x, y)$. Hãy chứng tỏ rằng $N_n(x, y) / N_n(x) \to P(x, y)$. Hãy giải thích vì sao điều này biện minh cho các ước lượng $a$ và $b$ của @sec:cmc-opening.
4. Với xích mưa, hãy so sánh $\pi_2(0, 0)$ với tỉ lệ các cặp khô trong $2678$ cặp của bản ghi. Vì sao sự khớp này không phải là một phép kiểm định mô hình?
:::

::: exercise exr:cmc-birth-death-recurrence {level=3}
Cho $P$ là xích sinh tử @eq:cmc-birth-death với $p_k > 0$ khi $k \ge 0$ và $q_k > 0$ khi $k \ge 1$. Đặt $\rho_0 = 1$ và $\rho_j = \prod_{i=1}^{j} q_i / p_i$.

1. Đặt $\varphi(k) = \sum_{j < k} \rho_j$. Hãy chứng tỏ rằng $P\varphi(k) = \varphi(k)$ với $k \ge 1$.
2. Cho $0 < k < n$. Hãy chứng tỏ rằng $\mathbb{P}_k(\tau_0 < \tau_n) = 1 - \varphi(k) / \varphi(n)$.
3. Hãy suy ra rằng xích là hồi quy khi và chỉ khi $\sum_j \rho_j = \infty$.
4. Hãy áp dụng điều này cho bước ngẫu nhiên phản xạ, và so sánh với @exr:cmc-reflected-walk.
:::

::: exercise exr:cmc-product-walks {level=3}
Cho $X^1, X^2, X^3$ là các bước ngẫu nhiên đơn giản độc lập trên $\mathbb{Z}$ xuất phát từ $0$, và đặt $u_n = \binom{2n}{n} 4^{-n}$.

1. Hãy chứng tỏ rằng $(X^1_n, X^2_n)$ là một xích Markov trên $\mathbb{Z}^2$, và xác suất để nó ở tại $(0, 0)$ tại thời điểm $2n$ là $u_n^2$.
2. Hãy dùng @eq:cmc-srw-tail để chứng tỏ rằng xích này hồi quy trên lớp của nó.
3. Hãy chứng tỏ rằng $(X^1_n, X^2_n, X^3_n)$ là tạm thời.
4. Xích cặp không tối giản trên $\mathbb{Z}^2$. Hãy tìm lớp của $(0, 0)$.
5. Hãy chứng tỏ rằng xích cặp trên lớp này tối giản và hồi quy không, nhưng xích tích của hai bản sao độc lập của nó là tạm thời. Vậy tích của hai xích hồi quy không có thể là tạm thời.
:::

::: exercise exr:cmc-ratio-limit {level=3}
Cho $P$ tối giản và hồi quy, dương hoặc không, và cố định $x$. Cho $V_y(n)$ đếm các thời điểm $k < n$ với $X_k = y$.

1. Hãy chứng tỏ rằng $V_y(n) / V_x(n) \to \mu_x(y)$ $\mathbb{P}_x$-hầu chắc chắn, với độ đo chuyến đi @eq:cmc-excursion-measure.
2. Với bước ngẫu nhiên đơn giản trên $\mathbb{Z}$, hãy suy ra rằng $V_y(n) / V_0(n) \to 1$ với mỗi $y$, mặc dù $V_y(n) / n \to 0$.
3. Cho $P$ hồi quy không. Từ phần 1, hãy suy ra rằng $V_x(n)/n \to 0$ $\mathbb{P}_x$-hầu chắc chắn, mà không dùng P3, @prop:slaw-infinite-mean.
:::

::: exercise exr:cmc-doeblin1938 {level=4 source=doeblin1938}
Lập luận ghép cặp cho các xích hữu hạn thường được ghi công cho Doeblin [@doeblin1938]. Cho $P$ là một xích trên một tập hữu hạn với phân phối dừng $\pi$, và giả sử có một lũy thừa $P^m$ mà mọi phần tử đều dương. Hãy chạy hai bản sao của xích một cách độc lập, một bản từ $x$ và một bản từ $\pi$, cho đến khi chúng gặp nhau lần đầu. Sau đó hãy cho chúng đi cùng nhau. Hãy chứng minh rằng $d_{TV}(P^n(x, \cdot), \pi) \le (1 - \varepsilon)^{\lfloor n/m \rfloor}$ với một $\varepsilon > 0$ nào đó. Bước nào của chứng minh cần không gian trạng thái hữu hạn, và chứng minh của @thm:cmc-convergence dùng gì thay cho bước đó?
:::

::: exercise exr:cmc-kac1947 {level=4 source=kac1947}
Công thức của bài tập này là của Kac [@kac1947]. Cho $X_0, X_1, \ldots$ là một dãy dừng nhận giá trị trong một tập đếm được $S$, và cho $A \subseteq S$ với $\mathbb{P}(X_0 \in A) > 0$. Giả sử hầu hết mọi quỹ đạo đều thăm $A$. Đặt $r = \min\{n \ge 1 : X_n \in A\}$.

1. Hãy chứng minh rằng $\mathbb{E}[r \mid X_0 \in A] = 1/\mathbb{P}(X_0 \in A)$. Hãy dùng $b_n = \mathbb{P}(X_0 \notin A, \ldots, X_{n-1} \notin A)$.
2. Hãy chứng tỏ rằng công thức sai nếu bỏ giả thiết hầu hết mọi quỹ đạo đều thăm $A$. Hãy dùng một hỗn hợp cân đối của hai dãy hằng $0$ và $1$, với $A = \{1\}$.
3. Hãy suy ra @eq:cmc-kac, và áp dụng công thức cho @exr:cmc-ehrenfest.
:::

::: exercise exr:cmc-winters-compute {level=2 compute=true}
Hãy dùng `SimulateWinters`, `Spells` và `Mean` của `examples/P4/chains` với $a = 269/2148$ và $b = \frac12$. Hãy lấy độ dài của $30$ mùa đông của bản ghi, mỗi mùa $90$ hoặc $91$ ngày.

1. Hãy rút $1000$ bộ gồm $30$ mùa đông với hạt giống $11$, và tìm trung bình của các đợt khô trọn vẹn trong mỗi bộ. Hãy tìm trung bình và độ lệch chuẩn của $1000$ số này.
2. Hãy tìm tỉ lệ các bộ có trung bình không vượt quá $7.17$. Bản ghi có bất thường đối với mô hình không?
3. Hãy giải thích vì sao trung bình của các đợt khô trọn vẹn nhỏ hơn $1/a$.
:::

::: exercise exr:cmc-lean-reversible {level=2 lean=true}
Mathlib định nghĩa một hạch khả nghịch dưới tên `ProbabilityTheory.Kernel.IsReversible`, và chứng minh bằng `Kernel.IsReversible.invariant` rằng một độ đo khả nghịch là bất biến. Đây là P1, @prop:detailed-balance-stationary cho các hạch. Hãy chứng minh rằng một độ đo khả nghịch là bất biến đối với hạch hai bước, và viết tính bất biến dưới dạng một tích phân.

```lean
import Mathlib.Probability.Kernel.Invariance
open MeasureTheory ProbabilityTheory

example {α : Type*} [MeasurableSpace α] (κ : Kernel α α) [IsMarkovKernel κ] (π : Measure α)
    (h : κ.IsReversible π) : (κ ∘ₖ κ).Invariant π := by
  sorry

example {α : Type*} [MeasurableSpace α] (κ : Kernel α α) [IsMarkovKernel κ] (π : Measure α)
    (h : κ.IsReversible π) (s : Set α) (hs : MeasurableSet s) : ∫⁻ x, κ x s ∂π = π s := by
  sorry
```
:::
