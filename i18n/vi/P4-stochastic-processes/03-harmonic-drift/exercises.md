---
title: Bài tập
source: content/P4-stochastic-processes/03-harmonic-drift/exercises.md
source_hash: "6d5d9453"
translator: agent
reviewed_by: ""
---

::: exercise exr:drift-two-servers {level=1}
Với hai người phục vụ, hàng đợi là $X_{n+1} = \max(X_n - 2, 0) + A_{n+1}$, trong đó số khách đến có phân phối Poisson với trung bình $\rho$.

1. Hãy tìm độ trôi của $V(x) = x$ tại $0$, tại $1$ và tại $x \ge 2$ khi $\rho = 1.5$.
2. Hãy chứng tỏ rằng xích hồi quy dương khi $\rho < 2$.
3. Cho $\rho = 1.5$ và $F = \{0, 1\}$. Hãy dùng đẳng thức Wald để chứng tỏ rằng $\mathbb{E}_{10}[\tau_F]$ nằm giữa $18$ và $20$.
:::

::: exercise exr:drift-walk-numbers {level=1}
Cho $p = 0.7$ trong bước ngẫu nhiên phản xạ. Hãy tìm xác suất để bước ngẫu nhiên chạm $0$ từ $4$, xác suất để nó quay lại $0$ từ $0$, và số lần quay lại $0$ trung bình.
:::

::: exercise exr:drift-maximum {level=1}
Cho $P$ tối giản trên một tập hữu hạn $S$.

1. Hãy chứng tỏ rằng mỗi hàm điều hòa đều là hằng, không dùng martingale. Hãy xét một trạng thái tại đó hàm đạt giá trị lớn nhất.
2. Hãy chứng tỏ rằng mỗi hàm siêu điều hòa đều là hằng.
3. Bước nào thất bại khi $S$ là một tập vô hạn?
:::

::: exercise exr:drift-walk-mean {level=1}
Cho $p < \frac12$ trong bước ngẫu nhiên phản xạ @eq:cmc-reflected-walk. Hãy dùng $V(x) = x^2$ và @thm:drift-comparison để chặn trung bình của phân phối dừng của nó. Hãy so sánh cận này với trung bình chính xác, và tính cả hai khi $p = 0.4$.
:::

::: exercise exr:drift-uniqueness {level=2}
Cho $A \subseteq S$ khác rỗng. Với một hàm bị chặn $\varphi$ trên $A$, xét các hàm bị chặn $f$ trên $S$ điều hòa ngoài $A$ với $f = \varphi$ trên $A$. Hãy chứng tỏ rằng với mọi $\varphi$ bị chặn có đúng một hàm $f$ như vậy khi và chỉ khi $\mathbb{P}_x(\tau_A < \infty) = 1$ với mọi $x$.
:::

::: exercise exr:drift-outward-bounded {level=2}
Xét bước ngẫu nhiên hướng ra ngoài của @ex:drift-outward, với hàm $h$ của @eq:drift-outward.

1. Hãy chứng tỏ rằng mọi hàm điều hòa của bước ngẫu nhiên này đều có dạng $\alpha + \beta h$. Như vậy mọi hàm điều hòa của nó đều bị chặn.
2. Hãy tìm xác suất để bước ngẫu nhiên từ $-3$ đi ra $+\infty$.
3. Bước ngẫu nhiên trên $\mathbb{Z}$ với xác suất không đổi $p = 0.6$ có hàm điều hòa $(\frac23)^x$. Vì sao điều này không mâu thuẫn với tính chất Liouville của nó?
:::

::: exercise exr:drift-least {level=2}
Cho $F \subseteq S$ hữu hạn và khác rỗng.

1. Hãy chứng tỏ rằng $V(x) = \mathbb{E}_x[\tau_F]$ là hàm $V : S \to [0, \infty]$ nhỏ nhất với $PV \le V - 1$ ngoài $F$.
2. Với bước ngẫu nhiên phản xạ có $p = 0.4$ và $F = \{0\}$, hãy tìm mọi hàm $V \ge 0$ với $PV = V - 1$ ngoài $F$. Hàm nào nhỏ nhất?
:::

::: exercise exr:drift-general-arrivals {level=2}
Trong hàng đợi @eq:drift-queue, cho số khách đến có một phân phối bất kỳ trên $\mathbb{N}$ với trung bình $\rho < 1$ và phương sai $\sigma^2 < \infty$, sao cho xích tối giản trên $\mathbb{N}$.

1. Hãy chứng tỏ rằng $\pi(0) = 1 - \rho$ và
$$ \sum_x x \, \pi(x) \le \frac{\rho}{2} + \frac{\sigma^2}{2 (1 - \rho)} . $$ {#eq:drift-general-mean}
2. Cho $\mathbb{E}[A_1^3] < \infty$. Hãy dùng $V(x) = x^3$ để chứng tỏ rằng $\sum_x x^2 \pi(x) < \infty$, và suy ra rằng @eq:drift-general-mean là một đẳng thức.
3. Cho $A_1$ bằng $2$ với xác suất $0.4$ và bằng $0$ với xác suất $0.6$. Hãy so sánh độ dài trung bình của hàng chờ với trường hợp Poisson có cùng cường độ tải.
:::

::: exercise exr:drift-tail {level=2}
Với hàng đợi @eq:drift-queue có $\rho < 1$, hãy dùng $V(x) = \rho^{-x}$ và @eq:drift-queue-geometric để chứng tỏ rằng
$$ \sum_x \rho^{-x} \pi(x) \le \frac{(1 - \rho)^2 e^{1 - \rho}}{1 - \rho \, e^{1 - \rho}} . $$
Hãy suy ra một cận cho $\pi(\{k, k + 1, \ldots\})$, và tính cận đó khi $\rho = 0.8$ và $k = 20$.
:::

::: exercise exr:drift-plane {level=3}
Đặt $V(x) = (\log |x|)^{1/2}$ với $x \in \mathbb{Z}^2$, $x \ne 0$, và $V(0) = 0$. Hãy chứng tỏ rằng độ trôi của $V$ đối với bước ngẫu nhiên đơn giản là âm với mọi $|x|$ đủ lớn. Hãy suy ra rằng bước ngẫu nhiên trên $\mathbb{Z}^2$ là hồi quy, không cần đếm đường đi. Vì sao $\log |x|$ là một lựa chọn kém hơn?
:::

::: exercise exr:drift-green {level=3}
Cho $P$ tối giản và tạm thời, và gọi $G(x, y) = \sum_{n \ge 0} P^n(x, y)$ là số lần thăm $y$ trung bình xuất phát từ $x$.

1. Hãy chứng tỏ rằng $x \mapsto G(x, y)$ bị chặn, điều hòa ngoài $y$, siêu điều hòa và không phải hằng.
2. Hãy suy ra rằng một xích tối giản hồi quy khi và chỉ khi mọi hàm siêu điều hòa bị chặn đều là hằng. Hãy so sánh điều này với @prop:drift-liouville, mệnh đề có chiều đảo sai.
3. Với bước ngẫu nhiên trên $\mathbb{Z}$ có xác suất bước lên không đổi $p = 0.6$, hãy tìm $G(x, 0)$ với mỗi $x$. Hãy kiểm tra độ trôi tại $0$.
:::

::: exercise exr:drift-finite-range {level=3}
Cho $\xi_1, \xi_2, \ldots$ là các bước độc lập cùng phân phối trong $\mathbb{Z}^d$, nhận hữu hạn giá trị, có trung bình $0$ và ma trận hiệp phương sai $\sigma^2 I$ với $\sigma^2 > 0$. Giả sử bước ngẫu nhiên $X_n = x + \xi_1 + \cdots + \xi_n$ tối giản trên $\mathbb{Z}^d$, với $d \ge 3$. Hãy chứng tỏ rằng nó là tạm thời.
:::

::: exercise exr:drift-reducible {level=3}
Cho $F$, $V$ và $\varepsilon$ thỏa mãn @eq:drift-foster, nhưng $P$ là một ma trận chuyển bất kỳ, không nhất thiết tối giản.

1. Hãy chứng tỏ rằng có ít nhất một lớp đóng gồm các trạng thái hồi quy dương.
2. Hãy chứng tỏ rằng có nhiều nhất $|F|$ lớp đóng, và mỗi lớp đó đều hồi quy dương.
3. Hãy chứng tỏ rằng từ mọi điểm xuất phát, xích hầu chắc chắn đi vào một trong các lớp đó.
:::

::: exercise exr:drift-log-correction {level=3}
Giả sử xích của @prop:drift-birth-death có xác suất bước lên, với mọi $x$ đủ lớn, là
$$ p_x = \frac12 + \frac{1}{4x} + \frac{c}{x \log x} . $$
Hãy dùng $V(x) = (\log x)^\beta$ để chứng tỏ rằng xích hồi quy khi $c < \frac14$ và tạm thời khi $c > \frac14$.
:::

::: exercise exr:drift-foster-queue {level=4 source=foster1953}
Cho số khách đến trong @eq:drift-queue có phân phối $a_k = \mathbb{P}(A_1 = k)$ với $a_0 > 0$, $a_0 + a_1 < 1$ và trung bình hữu hạn $\rho$. Đặt $a(s) = \sum_k a_k s^k$ với $0 \le s \le 1$.

1. Hãy chứng tỏ rằng xích tối giản, và rằng nó hồi quy dương khi $\rho < 1$, hồi quy không khi $\rho = 1$ và tạm thời khi $\rho > 1$.
2. Với $\rho < 1$, hãy chứng tỏ rằng $a(s) > s$ với $0 \le s < 1$, và rằng hàm sinh của phân phối dừng là
$$ \sum_x \pi(x) s^x = (1 - \rho) \, \frac{(1 - s) \, a(s)}{a(s) - s} , \qquad 0 \le s < 1 . $$ {#eq:drift-generating}
3. Với số khách đến có phân phối Poisson, hãy suy ra $\pi(1) = (1 - \rho)(e^\rho - 1)$, và tính giá trị này khi $\rho = 0.8$.
:::

::: exercise exr:drift-general-state {level=4 source=meyn2009}
Các điều kiện độ trôi cũng dùng được cho các xích trên một không gian trạng thái tổng quát. Khi đó một tập $C$ mà từ đó xích quên điểm xuất phát của nó thay cho tập hữu hạn. Đây là một trường hợp trên $\mathbb{R}$. Cho $0 < |a| < 1$, cho $\xi_1, \xi_2, \ldots$ là các biến ngẫu nhiên độc lập có phân phối chuẩn tắc, và đặt $X_{n+1} = a X_n + \xi_{n+1}$.

1. Với $V(x) = 1 + x^2$, hãy chứng tỏ rằng $\mathbb{E}_x[V(X_1)] = a^2 V(x) + 2 - a^2$.
2. Cho $a^2 < \lambda < 1$ và $C = \{x : V(x) \le (2 - a^2)/(\lambda - a^2)\}$. Hãy chứng tỏ rằng $\mathbb{E}_x[V(X_1)] \le \lambda V(x) + (2 - a^2) \mathbf{1}_C(x)$ và $\mathbb{E}_x[\lambda^{-\tau_C}] \le V(x)$.
3. Hãy chứng tỏ rằng có $\delta > 0$ và một độ đo xác suất $\nu$ trên $\mathbb{R}$ với $\mathbb{P}_x(X_1 \in B) \ge \delta \nu(B)$ với mọi $x \in C$ và mọi tập Borel $B$.
4. Hãy chứng tỏ rằng phân phối chuẩn $\pi$ với trung bình $0$ và phương sai $1/(1 - a^2)$ là dừng, và rằng phân phối của $X_n$ hội tụ yếu về $\pi$ từ mọi điểm xuất phát. Hãy so sánh $\int V \, d\pi$ với cận $(2 - a^2)/(1 - \lambda)$ mà @thm:drift-comparison gợi ý.
:::

::: exercise exr:drift-compute {level=2 compute=true}
Xét hàng đợi với $\rho = 0.95$ từ $x = 50$.

1. Hãy dùng `MeanTimeToEmpty` của `examples/P4/drift` với $10^4$ lần chạy để ước lượng $\mathbb{E}_{50}[\tau_0]$, và so sánh với @eq:drift-queue-empty.
2. Hãy chứng tỏ rằng phương sai của $\tau_0$ dưới $\mathbb{P}_x$ là $x \rho / (1 - \rho)^3$. Độ chênh lệch trong phần 1 có điển hình không?
3. Cần bao nhiêu lần chạy để có sai số chuẩn $1$ bước?
:::

::: exercise exr:drift-lean-supermartingale {level=2 lean=true}
Chứng minh của @lem:drift-supermartingale dùng sự hội tụ của các martingale trên không âm. Mathlib phát biểu định lý hội tụ cho các martingale dưới bị chặn trong $L^1$, dưới tên `MeasureTheory.Submartingale.exists_ae_tendsto_of_bdd`. Hãy suy ra phiên bản cho các martingale trên không âm.

```lean
import Mathlib.Probability.Martingale.Convergence
open MeasureTheory Filter Topology

example {Ω : Type*} {m0 : MeasurableSpace Ω} {μ : Measure Ω} [IsFiniteMeasure μ]
    {ℱ : Filtration ℕ m0} {f : ℕ → Ω → ℝ} (hf : Supermartingale f ℱ μ)
    (h0 : ∀ n ω, 0 ≤ f n ω) :
    ∀ᵐ ω ∂μ, ∃ c, Tendsto (fun n => f n ω) atTop (𝓝 c) := by
  sorry
```
:::
