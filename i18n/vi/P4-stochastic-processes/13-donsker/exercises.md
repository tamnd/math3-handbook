---
title: "Bài tập"
source: content/P4-stochastic-processes/13-donsker/exercises.md
source_hash: "f6f302d8"
translator: agent
reviewed_by: ""
---

::: exercise exr:dnsk-separable {level=1}
Không dùng định lý Stone-Weierstrass, hãy chứng minh rằng $C[0, 1]$ khả li. Hãy dùng các đường gấp khúc có giá trị hữu tỉ tại các thời điểm $\frac kn$.
:::

::: exercise exr:dnsk-continuous {level=1}
Các phiếm hàm sau trên $C[0, 1]$ liên tục tại những quỹ đạo nào? Hầu chắc chắn $B$ có phải là một quỹ đạo như thế không?

1. $h(x) = \int_0^1 x(t)^2 \, dt$
2. $h(x) = \mathbf{1}\{\max_t x(t) \ge 1\}$
3. $h(x) = \mathbf{1}\{x(t) = 0 \text{ tại một điểm } t \in [\frac12, 1]\}$
:::

::: exercise exr:dnsk-minimum {level=1}
Cho các bước có phân phối đều trên $[-\sqrt 3, \sqrt 3]$. Hãy tìm giới hạn của $\mathbb{P}(\min_{k \le n} S_k \ge -\sqrt n)$ và của $\mathbb{P}(\min_{k \le n} S_k \le -2 \sqrt n)$.
:::

::: exercise exr:dnsk-converse {level=2}
1. Cho $X_n \Rightarrow X$ trên $C[0, 1]$. Bằng định lý ánh xạ liên tục và @thm:dnsk-tightness, hãy chứng minh rằng các phân phối của $X_n$ là chặt.
2. Cho $T$ có phân phối đều trên $[0, 1]$, và cho $X_n(t) = \max(0, 1 - n \lvert t - T \rvert)$. Hãy chứng minh rằng các phân phối hữu hạn chiều hội tụ tới các phân phối hữu hạn chiều của quỹ đạo $0$. Dãy này có chặt không?
:::

::: exercise exr:dnsk-half {level=2}
Cho $\widetilde{W}_n$ như trong @thm:dnsk-donsker.

1. Hãy chứng minh rằng $\mathbb{P}(S_n > 0, \, S_{2n} > 0) \to \frac38$.
2. Hãy chứng minh rằng $\frac{1}{\sigma^2 n^2} \sum_{k=1}^n S_k^2 \Rightarrow \int_0^1 B_t^2 \, dt$, và tìm trung bình của giới hạn.
:::

::: exercise exr:dnsk-etemadi {level=2}
Cho $\xi_1, \ldots, \xi_n$ độc lập, không có điều kiện nào về mômen. Bất đẳng thức Etemadi nói rằng với $\lambda > 0$
$$ \mathbb{P}\big(\max_{k \le n} \lvert S_k \rvert \ge 3 \lambda\big) \le 3 \max_{k \le n} \mathbb{P}(\lvert S_k \rvert \ge \lambda) . $$

1. Hãy chứng minh nó. Hãy chia theo $k$ đầu tiên với $\lvert S_k \rvert \ge 3 \lambda$.
2. Hãy suy ra phần 2 của @lem:dnsk-maximal từ đó.
:::

::: exercise exr:dnsk-joint {level=2}
Cho $\sigma = 1$ và $M_n = \max_{k \le n} S_k$. Hãy chứng minh rằng $(M_n, S_n) / \sqrt n$ hội tụ theo phân phối, và tìm giới hạn của $\mathbb{P}(M_n \ge \sqrt n, \, S_n \le 0)$.
:::

::: exercise exr:dnsk-uniform-embedding {level=2}
Hãy nhúng phân phối đều trên $[-1, 1]$ như trong @thm:dnsk-skorokhod-embedding.

1. Hãy tìm mật độ của $(U, V)$ và kiểm tra rằng tích phân của nó bằng $1$.
2. Hãy tính $\mathbb{P}(V > \frac12)$. Vì sao nó lớn hơn $\frac12$?
3. Hãy chứng minh rằng $\tau$ nhiều nhất bằng thời điểm thoát khỏi $(-1, 1)$. Hãy tìm $\mathbb{E}[\tau]$.
:::

::: exercise exr:dnsk-last-zero {level=2}
Cho $S$ là bước ngẫu nhiên đơn giản với các bước $\pm 1$.

1. Bằng @lem:dnsk-simple-walk, hãy chứng minh rằng $\mathbb{P}(S_1 \ge 0, \ldots, S_{2m} \ge 0) = u_{2m}$, và $\mathbb{P}(S_1 \ne 0, \ldots, S_{2m} \ne 0) = u_{2m}$.
2. Gọi $2k$ là thời điểm của không điểm cuối cùng của $S$ cho đến thời điểm $2n$. Hãy chứng minh rằng phân phối của nó là $u_{2k} u_{2n-2k}$, $0 \le k \le n$.
:::

::: exercise exr:dnsk-bounded-steps {level=3}
1. Cho $X_n$ là các phần tử ngẫu nhiên của $C[0, 1]$ với $X_n(0) = 0$, sao cho với mỗi $\varepsilon > 0$
$$ \lim_{\delta \to 0} \limsup_{n \to \infty} \ \sup_{0 \le s \le 1 - \delta} \frac1\delta \, \mathbb{P}\big(\max_{s \le t \le s + \delta} \lvert X_n(t) - X_n(s) \rvert \ge \varepsilon\big) = 0 . $$
Hãy chứng minh rằng các phân phối của chúng là chặt.
2. Cho $\xi_1, \xi_2, \ldots$ độc lập, có thể có các phân phối khác nhau, với trung bình $0$, phương sai $1$ và $\lvert \xi_k \rvert \le c$. Định nghĩa $\widetilde{W}_n$ từ các tổng của chúng như trong @def:dnsk-rescaled-walk, với $\sigma = 1$. Hãy chứng minh rằng $\widetilde{W}_n \Rightarrow B$.
:::

::: exercise exr:dnsk-exponential-ks {level=3}
Cho $E_1, E_2, \ldots$ là các biến độc lập có phân phối mũ với trung bình $1$, và đặt $T_k = E_1 + \cdots + E_k$.

1. Hãy chứng minh rằng $(T_1, \ldots, T_n) / T_{n+1}$ có phân phối của các thống kê thứ tự $(U_{(1)}, \ldots, U_{(n)})$ của $n$ điểm độc lập có phân phối đều trên $[0, 1]$.
2. Gọi $F_n$ là hàm phân phối thực nghiệm của các điểm này, và đặt $D_n = \sup_t \lvert F_n(t) - t \rvert$. Hãy chứng minh rằng $\lvert D_n - \max_{i \le n} \lvert U_{(i)} - \frac{i}{n+1} \rvert \rvert \le \frac{1}{n+1}$.
3. Từ @thm:dnsk-donsker hãy suy ra rằng $\sqrt n \, D_n \Rightarrow \max_{t \le 1} \lvert B_t - t B_1 \rvert$.
:::

::: exercise exr:dnsk-embedding-rate {level=3}
Cho $\mathbb{E}[\xi_1^4] < \infty$ và $\sigma = 1$, và cho $\tau_n$ như trong @thm:dnsk-skorokhod-embedding.

1. Hãy chứng minh rằng $\mathbb{E}[\tau_1^2] \le 4 \, \mathbb{E}[\xi_1^4]$. Hãy dùng martingale $B_t^4 - 6 t B_t^2 + 3 t^2$ và bất đẳng thức Cauchy-Schwarz.
2. Hãy chứng minh rằng với mỗi $\eta > 0$ có một $C$ sao cho $\mathbb{P}(\lvert B_{\tau_n} - B_n \rvert > C n^{1/4}) \le \eta$ với mọi $n$.
:::

::: exercise exr:dnsk-limit-points {level=3}
Hãy chứng minh rằng hầu chắc chắn tập các điểm giới hạn của $S_n / (\sigma \psi(n))$ là khoảng $[-1, 1]$.
:::

::: exercise exr:dnsk-donsker-paper {level=4 source=donsker1951}
Hãy đọc bài báo của Donsker [@donsker1951].

1. Ông phát biểu định lý của mình cho những phiếm hàm nào và dưới những điều kiện nào về các bước? Hãy so sánh với @cor:dnsk-functionals.
2. Ông có dùng tính chặt không? Bước nào trong bài báo của ông làm công việc của @lem:dnsk-maximal?
:::

::: exercise exr:dnsk-strassen {level=4 source=strassen1964}
1. Cho $\sigma = 1$ và $S_k = B_{\tau_k}$. Hãy chứng minh rằng $\max_{k \le n} \lvert S_k - B_k \rvert / \psi(n) \to 0$ hầu chắc chắn.
2. Cho $x_n$ là quỹ đạo $x_n(t) = \sqrt n \, \widetilde{W}_n(t) / \psi(n)$ trong $C[0, 1]$. Hãy đọc bài báo của Strassen [@strassen1964]. Tập quỹ đạo nào thay cho khoảng trong @exr:dnsk-limit-points?
:::

::: exercise exr:dnsk-distance {level=2 compute=true}
Hãy tính khoảng cách lớn nhất theo $a$ giữa $\mathbb{P}(\max_{k \le n} S_k \le a \sqrt n)$ và $2 \Phi(a) - 1$ với $n = 10, 100, 1000$. Hãy tính chính xác với các bước $\pm 1$, và bằng mô phỏng với các bước $E - 1$. Khoảng cách này giảm nhanh đến đâu, và nó đạt được tại đâu?
:::

::: exercise exr:dnsk-lean {level=2 lean=true}
Hãy chứng minh trong Lean định lý Prokhorov cho các phân phối trên $C[0, 1]$: một tập các phân phối là chặt khi và chỉ khi bao đóng của nó compact. Mathlib có hai chiều của định lý này cho các không gian tổng quát.

```lean
import Mathlib.MeasureTheory.Measure.Prokhorov
import Mathlib.MeasureTheory.Constructions.BorelSpace.ContinuousMap
import Mathlib.Topology.ContinuousMap.Compact
open MeasureTheory

example [MeasurableSpace C(unitInterval, ℝ)] [BorelSpace C(unitInterval, ℝ)]
    (S : Set (ProbabilityMeasure C(unitInterval, ℝ))) :
    IsTightMeasureSet {((μ : ProbabilityMeasure C(unitInterval, ℝ)) :
      Measure C(unitInterval, ℝ)) | μ ∈ S} ↔ IsCompact (closure S) := by
  sorry
```
:::

::: exercise exr:dnsk-change-point {level=2 compute=true}
Cho $x_1, \ldots, x_n$ độc lập cùng phân phối với phương sai $\sigma^2 \in (0, \infty)$, và cho $S_k$ là các tổng riêng của chúng. Đặt $R_n = \max_{k \le n} \lvert S_k - \frac kn S_n \rvert / (\hat\sigma \sqrt n)$, trong đó $\hat\sigma^2 = \frac1n \sum_{k \le n} \big(x_k - \frac1n S_n\big)^2$.

1. Hãy chứng minh rằng $R_n \Rightarrow \max_{t \le 1} \lvert B_t - t B_1 \rvert$. Trung bình không nhất thiết bằng $0$.
2. Hãy lấy $190$ khoảng thời gian giữa các thảm họa mỏ than trong @ex:ppp-coal. Hãy tính $R_n$ và chỉ số $k$ của cực đại. Các khoảng này có cùng một phân phối không?
:::
