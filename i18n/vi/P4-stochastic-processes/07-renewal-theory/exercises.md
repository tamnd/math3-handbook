---
title: Bài tập
source: content/P4-stochastic-processes/07-renewal-theory/exercises.md
source_hash: "bcb60aa3"
translator: agent
reviewed_by: ""
---

::: exercise exr:renw-exponential {level=1}
Cho các khoảng cách có phân phối mũ với cường độ $\lambda$.

1. Hãy dùng @eq:renw-series và các hàm mật độ gamma của các $S_n$ để chứng tỏ rằng $U(t) = \lambda t$.
2. Hãy kiểm tra rằng $U$ là nghiệm của @eq:renw-function-equation.
3. Hãy tìm $\mathbb{E}[R_t]$ từ @eq:renw-count-residual.
:::

::: exercise exr:renw-cost {level=1}
Một bóng đèn giá 3 đơn vị, và người trông coi lấy 12 đơn vị cho mỗi lần đến. Các bóng đèn sống trung bình 2 nghìn giờ và được thay khi hỏng.

1. Hãy tìm chi phí về lâu dài cho mỗi năm gồm $8.76$ nghìn giờ.
2. Một bóng đèn tốt hơn giá 8 đơn vị và có đời sống trung bình 3 nghìn giờ. Về lâu dài, bóng đèn nào rẻ hơn?
:::

::: exercise exr:renw-uniform {level=1}
Các tuổi thọ có phân phối đều trên $[0, 2]$. Hãy tìm các giới hạn khi $t \to \infty$ của các hàm mật độ của $R_t$ và của $L_t$, của $\mathbb{P}(L_t \le 1)$, của các trung bình của $R_t$ và $L_t$, và của $U(t) - t$.
:::

::: exercise exr:renw-stock {level=1}
Hãy dùng @cor:renw-clt-counts cho chiếc đèn với $t = 87.6$. Thay biến cố $\{N_t \le n\}$ bằng $\{N_t < n + \frac12\}$, vì $N_t$ là một số nguyên.

1. Một kho gồm 52 bóng đèn mới đủ dùng trong mười năm với xác suất bao nhiêu?
2. Kho gồm bao nhiêu bóng đèn thì đủ dùng với xác suất $0.99$?
:::

::: exercise exr:renw-finite-zero {level=2}
Cho các khoảng cách thỏa $X \ge 0$ và $r = \mathbb{P}(X = 0) < 1$, sao cho nhiều lần đổi mới có thể xảy ra cùng một thời điểm. Đặt $q = \mathbb{E}[e^{-X}]$.

1. Hãy chứng tỏ rằng các cận của @prop:renw-finite cho $\mathbb{P}(N_t \ge n)$ và $U(t)$ vẫn đúng.
2. Hãy tìm phân phối của $N_0$, và chứng tỏ rằng $U(0) = \frac{r}{1 - r}$.
:::

::: exercise exr:renw-replace-exponential {level=2}
Như trong @ex:renw-replacement, một lần thay theo kế hoạch tốn $1$, một lần hỏng tốn $5$, và các bóng đèn được thay chậm nhất ở tuổi $c$.

1. Hãy tìm chi phí về lâu dài cho mỗi đơn vị thời gian với các tuổi thọ mũ có trung bình $2$. Hãy chứng tỏ rằng nó giảm theo $c$, nên thay theo kế hoạch không bao giờ có lợi.
2. Hãy tìm tuổi $c$ tốt nhất cho các tuổi thọ có phân phối đều trên $[0, 2]$, và mức tiết kiệm so với $c = 2$.
:::

::: exercise exr:renw-pk-wait {level=2}
Trong hàng đợi M/G/1, gọi $W_q = W - \mathbb{E}[B]$ là thời gian trung bình mà một khách phải chờ trước khi được phục vụ.

1. Hãy chứng tỏ rằng
$$ W_q = \frac{\lambda \, \mathbb{E}[B^2]}{2 (1 - \rho)} = \frac{\rho}{1 - \rho} \cdot \frac{\mathbb{E}[B^2]}{2 \, \mathbb{E}[B]} . $$
2. Cho các lần phục vụ có độ dài hằng số. Hãy chứng tỏ rằng số khách trung bình trong hệ thống là $\rho + \frac{\rho^2}{2 (1 - \rho)}$, và các khách chờ bằng một nửa thời gian so với các lần phục vụ mũ có cùng trung bình.
3. Một người phục vụ có cường độ tải $0.8$ và các lần phục vụ có phân phối mũ. Để giảm $W_q$, nên làm cho mọi lần phục vụ dài như nhau, hay nên làm mỗi lần phục vụ ngắn đi 10 phần trăm?
:::

::: exercise exr:renw-last-first {level=2}
Trong hàng đợi M/G/1 với $\rho < 1$ và $\mathbb{E}[B^2] < \infty$, giờ đây người phục vụ luôn nhận khách đến sau cùng. Một lần phục vụ đã bắt đầu thì không bị ngắt.

1. Hãy chứng tỏ rằng $W$ giống như khi phục vụ theo thứ tự đến.
2. Trong một chu kỳ, các khách đến tại các thời điểm $0$, $1$ và $2$, và các lần phục vụ kéo dài $3$, $1$ và $2$ theo thứ tự các khách được phục vụ. Hãy tìm thời gian trong hệ thống của từng khách theo cả hai quy tắc.
:::

::: exercise exr:renw-on-off {level=2}
Một chiếc máy làm việc trong thời gian $Y_n$ rồi được sửa trong thời gian $Z_n$, với $n = 1, 2, \ldots$. Các cặp $(Y_n, Z_n)$ là i.i.d., và $X_n = Y_n + Z_n > 0$ có trung bình $\mu < \infty$. Gọi $p(t)$ là xác suất để chiếc máy làm việc tại thời điểm $t$.

1. Hãy tìm phương trình đổi mới của $p$.
2. Cho phân phối của $X$ không có dạng lưới. Hãy tìm giới hạn của $p(t)$.
3. Điều gì xảy ra khi $Y_n = Z_n = 1$?
:::

::: exercise exr:renw-two-state-check {level=2}
Xét xích hai trạng thái của @ex:renw-two-state.

1. Hãy tính lại $\sigma^2$ bằng các chuyến đi từ trạng thái $1$.
2. Cho xích dừng, và gọi $C_n$ là số lần thăm $1$ tại các thời điểm $0, \ldots, n - 1$. Hãy chứng tỏ rằng hiệp phương sai của $f(X_0)$ và $f(X_k)$ là $\pi_0 \pi_1 \lambda^k$, và
$$ \operatorname{Var}(C_n) = n \, \pi_0 \pi_1 \frac{1 + \lambda}{1 - \lambda} - 2 \pi_0 \pi_1 \frac{\lambda (1 - \lambda^n)}{(1 - \lambda)^2} . $$
3. Số hạng thứ hai làm thay đổi độ lệch chuẩn $5.63$ của số ngày mưa trong 90 ngày bao nhiêu?
:::

::: exercise exr:renw-clt-infinite {level=2}
Cho $X$ là một biến ngẫu nhiên trên $\{1, 2, \ldots\}$ với trung bình $\mu < \infty$ và $\mathbb{P}(X = k) > 0$ với mọi $k$. Một xích trên $\mathbb{N}$ đi từ $0$ tới $k - 1$ với xác suất $\mathbb{P}(X = k)$, và từ $j \ge 1$ tới $j - 1$. Hãy chứng tỏ rằng xích hồi quy dương, và tìm $s^2$ và $\sigma^2$ cho $f = \mathbf{1}_{\{0\}}$. Khi nào chúng vô hạn? Hãy so sánh với @cor:renw-clt-counts.
:::

::: exercise exr:renw-stationary {level=3}
Cho $\mu < \infty$, và cho $S'_0$ độc lập với các khoảng cách và có hàm mật độ $\mathbb{P}(X > s) / \mu$. Đặt $S'_n = S'_0 + S_n$ với $n \ge 1$, và gọi $N'_t$ là số các chỉ số $n \ge 0$ với $S'_n \le t$. Đây là một quá trình đổi mới bắt đầu bằng một thời gian còn lại.

1. Hãy chứng tỏ rằng $V(t) = \mathbb{E}[N'_t]$ thỏa phương trình đổi mới với $z = G$, hàm phân phối của $S'_0$.
2. Hãy chứng tỏ rằng $V(t) = t / \mu$ một cách chính xác, với mọi $t \ge 0$.
3. Gọi $R'_t$ là thời gian từ $t$ tới $S'_n > t$ đầu tiên. Hãy chứng tỏ rằng $R'_t$ có phân phối của $S'_0$ với mỗi $t$. Vậy quá trình trông như nhau khi nhìn từ mọi thời điểm.
:::

::: exercise exr:renw-blackwell-infinite {level=3}
Hãy chứng minh phần 1 của @thm:renw-blackwell khi $\mu = \infty$. Cho bước là $1$, cho $u_n$ như trong chứng minh ở đó, đặt $\alpha = \limsup u_n$, và chọn $n_1 < n_2 < \cdots$ với $u_{n_i} \to \alpha$.

1. Hãy dùng $u_n = \sum_{k=1}^n p_k u_{n-k}$ để chứng tỏ rằng $u_{n_i - k} \to \alpha$ với mỗi $k$ có $p_k > 0$.
2. Hãy chứng tỏ rằng có một số $j_0$ sao cho $u_{n_i - j} \to \alpha$ với mỗi $j \ge j_0$.
3. Hãy chứng tỏ rằng $\sum_{j=0}^{n} \mathbb{P}(X > j) \, u_{n-j} = 1$ với mỗi $n$, và suy ra $\alpha = 0$.
:::

::: exercise exr:renw-uniform-split {level=3}
Cho phân phối của $X$ không có dạng lưới với $\mu < \infty$.

1. Hãy dùng định lý đổi mới then chốt để chứng tỏ rằng với $0 < u < 1$ và $x > 0$,
$$ \mathbb{P}(A_t \le u L_t, \ L_t \le x) \to u \, \frac{\mathbb{E}[X \mathbf{1}_{\{X \le x\}}]}{\mu} . $$
Vậy trong giới hạn, điểm $t$ nằm đều trong khoảng cách chứa nó, độc lập với độ dài của khoảng cách.
2. Hãy suy lại @eq:renw-joint từ khẳng định này.
:::

::: exercise exr:renw-blackwell-coupling {level=4 source=blackwell1948}
Hãy chứng minh phần 2 của @thm:renw-blackwell bằng một phép ghép cặp, cho một khoảng cách $X$ có hàm mật độ và $\mu < \infty$. Cho $(S'_n)$ là quá trình của @exr:renw-stationary với các khoảng cách riêng $X'_1, X'_2, \ldots$, độc lập với $(S_n)$. Hãy lấy hai sự kiện từ Durrett [@durrett2019, Theorems 5.4.8 and 5.4.1]. Một bước ngẫu nhiên trên $\mathbb{R}$ với các bước khả tích có trung bình $0$ là hồi quy. Khi đó nó đến gần mỗi điểm của nhóm đóng nhỏ nhất chứa các bước của nó vô hạn lần.

1. Cố định $\varepsilon > 0$. Hãy chứng tỏ rằng chỉ số $K = \min\{n \ge 0 : |S_n - S'_n| < \varepsilon\}$ hữu hạn hầu chắc chắn.
2. Đặt $S''_n = S'_n$ với $n \le K$, và $S''_n = S'_K + (S_n - S_K)$ với $n > K$. Hãy chứng tỏ rằng $(S''_n)$ có phân phối của $(S'_n)$.
3. Cho $J$ là một cửa sổ $(t, t + h]$. Hãy chứng tỏ rằng số trung bình các chỉ số $n < K$ với $S_n \in J$ tiến tới $0$ khi $t \to \infty$, và điều tương tự cho $S''_n$. Gợi ý: hãy dùng @eq:renw-window sau lần đổi mới đầu tiên trong $J$.
4. Hãy hoàn tất chứng minh bằng cách so sánh các cửa sổ $(t, t + h]$ và $(t - \varepsilon, t + h + \varepsilon]$.
:::

::: exercise exr:renw-smith {level=4 source=smith1958}
Bài tập này mở rộng định lý đổi mới then chốt cho các hàm $z$ không đơn điệu và cho các quá trình tái sinh.

1. Cho $z$ liên tục tại hầu khắp mọi điểm, với $|z| \le g$ cho một hàm giảm $g \ge 0$ có $g(0) < \infty$ và $\int_0^\infty g(s) \, ds < \infty$. Hãy chứng tỏ rằng $z$ khả tích Riemann trực tiếp. Hãy dùng sự kiện rằng một hàm bị chặn trên $[0, b]$ liên tục tại hầu khắp mọi điểm thì khả tích Riemann.
2. Cho $(Q_t)$ là quá trình tái sinh nhận giá trị trong một tập đếm được. Giả sử các quỹ đạo của nó là các hàm bậc thang liên tục phải, với hữu hạn bước nhảy trong mỗi khoảng thời gian bị chặn. Cho phân phối của $X$ không có dạng lưới với $\mu < \infty$. Hãy chứng tỏ rằng với mỗi trạng thái $y$
$$ \mathbb{P}(Q_t = y) \to \frac1\mu \, \mathbb{E}\Big[\int_0^{X_1} \mathbf{1}_{\{Q_s = y\}} \, ds\Big] \quad \text{khi } t \to \infty . $$
3. Hãy chứng tỏ rằng trong hàng đợi M/G/1 với $\rho < 1$, xác suất để hệ thống trống tại thời điểm $t$ tiến tới $1 - \rho$.
:::

::: exercise exr:renw-compute {level=2 compute=true}
Cho các tuổi thọ có phân phối gamma với tham số hình dạng $3$ và cường độ $\frac32$, có trung bình $2$.

1. Hãy giải phương trình đổi mới cho $U$ trên $[0, 10]$ bằng @alg:renw-equation với bước $0.01$. Hãy cho biết $U(1)$, $U(2)$ và $U(10)$.
2. Hãy so sánh với các trung bình của $N_1$, $N_2$ và $N_{10}$ trên $10^6$ quỹ đạo mô phỏng cho mỗi giá trị. Các sai khác có cỡ như bạn chờ đợi không?
3. Hãy so sánh $U(10)$ với giới hạn trong @eq:renw-mean-residual.
:::

::: exercise exr:renw-lean-slln {level=2 lean=true}
Cường độ $1/\mu$ của một quá trình đổi mới dựa trên luật mạnh $S_n / n \to \mu$. Mathlib có luật này cho các biến độc lập từng đôi, dưới tên `ProbabilityTheory.strong_law_ae_real`. Hãy chứng minh nó cho các tổng của các khoảng cách i.i.d. Sau đó hãy chứng minh rằng các thời điểm đổi mới của các khoảng cách có trung bình dương tiến ra vô cùng.

```lean
import Mathlib.Probability.StrongLaw
open MeasureTheory ProbabilityTheory Filter Topology

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} (X : ℕ → Ω → ℝ)
    (hint : Integrable (X 0) P) (hindep : iIndepFun X P)
    (hident : ∀ i, IdentDistrib (X i) (X 0) P P) :
    ∀ᵐ ω ∂P, Tendsto (fun n : ℕ => (∑ i ∈ Finset.range n, X i ω) / n) atTop
      (𝓝 (∫ ω, X 0 ω ∂P)) := by
  sorry

example (S : ℕ → ℝ) (μ : ℝ) (hμ : 0 < μ)
    (h : Tendsto (fun n : ℕ => S n / n) atTop (𝓝 μ)) : Tendsto S atTop atTop := by
  sorry
```
:::
