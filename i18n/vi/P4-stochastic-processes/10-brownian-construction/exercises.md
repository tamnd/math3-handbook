---
title: Bài tập
source: content/P4-stochastic-processes/10-brownian-construction/exercises.md
source_hash: "7e3ae698"
translator: agent
reviewed_by: ""
---

::: exercise exr:bmc-moments {level=1}
Cho $B$ là một chuyển động Brown, và cho $\alpha > 0$.

1. Số gia $B_t - B_s$ có hàm đặc trưng $e^{-\lvert t - s \rvert u^2/2}$. Hãy đọc ra mômen bậc bốn và mômen bậc sáu từ chuỗi lũy thừa của nó.
2. Hãy chứng minh rằng $\mathbb{E} \lvert B_t - B_s \rvert^3 = 2 \sqrt{2/\pi} \; \lvert t - s \rvert^{3/2}$.
3. Với những $\alpha$ nào thì $\mathbb{E} \lvert B_t - B_s \rvert^\alpha$ thỏa mãn @eq:bmc-moment với một $\beta > 0$ nào đó? Nó cho những bậc Hölder nào?
:::

::: exercise exr:bmc-rational-shift {level=1}
Cho $B$ là một chuyển động Brown có mọi quỹ đạo liên tục, và cho $V$ có phân phối đều trên $[0, 1]$ và độc lập với $B$. Đặt $B'_t = B_t + 1$ nếu $t - V$ hữu tỉ, và $B'_t = B_t$ trong trường hợp ngược lại.

1. Hãy chứng minh rằng $B'$ là một bản sửa đổi của $B$.
2. Hãy chứng minh rằng không quỹ đạo nào của $B'$ liên tục tại bất kỳ thời điểm nào.
:::

::: exercise exr:bmc-planar-angle {level=1}
Cho $B$ là một chuyển động Brown phẳng, $\theta$ là một góc, và
$$ W^1_t = B^1_t \cos \theta - B^2_t \sin \theta , \qquad W^2_t = B^1_t \sin \theta + B^2_t \cos \theta . $$

1. Hãy tính các hiệp phương sai của $W^1$ và $W^2$, và suy ra rằng $W$ là một chuyển động Brown phẳng.
2. Với những $\theta$ nào thì quá trình $W^1$ độc lập với $B^1$?
3. Hãy tìm xác suất để $B_1$ nằm trong hình tròn đơn vị.
:::

::: exercise exr:bmc-small-index {level=1}
Cho $X$ là chuyển động Brown phân thứ với chỉ số $H = 0.1$.

1. Mômen bậc chẵn nhỏ nhất mà với nó @thm:bmc-kolmogorov-chentsov cho một bản sửa đổi liên tục là mômen nào? Nó cho những bậc nào?
2. Bạn cần mômen bậc chẵn nào để có bậc $0.05$?
3. Một trường Gauss quy tâm trên $[0, 1]^2$ có $\mathbb{E}(X_t - X_s)^2 = \lvert t - s \rvert^{0.2}$. Hãy trả lời câu hỏi thứ nhất cho trường này.
:::

::: exercise exr:bmc-left-limits {level=2}
Cho $N$ là một quá trình Poisson cường độ $1$ có các quỹ đạo là các hàm bậc thang liên tục phải với vô hạn bước nhảy, và cho $N_{t-} = \lim_{s \uparrow t} N_s$ với $t > 0$ và $N_{0-} = N_0 = 0$.

1. Hãy chứng minh rằng $(N_{t-})$ là một bản sửa đổi của $N$, và hai quá trình này không phải là không phân biệt được.
2. Cho $X$ và $Y$ là bản sửa đổi của nhau trên $[0, \infty)$, và cho hầu hết mọi quỹ đạo của cả hai đều liên tục trái trên $(0, \infty)$. Hãy chứng minh rằng chúng không phân biệt được. Bước nào dùng thời điểm $0$?
:::

::: exercise exr:bmc-scaling {level=2}
Cho $0 < \gamma < \frac12$, cho mọi quỹ đạo của $B$ đều liên tục, và cho $L_T$ là cận trên đúng của $\lvert B_t - B_s \rvert / \lvert t - s \rvert^\gamma$ trên $0 \le s < t \le T$.

1. Hãy chứng minh rằng $L_T$ có phân phối của $T^{1/2 - \gamma} L_1$.
2. Hãy chứng minh rằng hầu chắc chắn $B$ không liên tục Hölder bậc $\gamma$ trên toàn bộ $[0, \infty)$.
:::

::: exercise exr:bmc-linear-image {level=2}
Cho $B$ là một chuyển động Brown $d$ chiều và $A$ là một ma trận cỡ $k \times d$.

1. Hãy chứng minh rằng $AB$ có các số gia độc lập và $A B_t - A B_s \sim N(0, (t - s) A A^{\mathsf T})$. Khi nào $AB$ là một chuyển động Brown $k$ chiều?
2. Với $\rho \in [-1, 1]$, hãy tìm hai chuyển động Brown $X$ và $Y$ trên cùng một không gian với $\operatorname{Cov}(X_s, Y_t) = \rho \min(s, t)$.
3. Hãy chứng minh rằng phân phối của quá trình $(\lvert x + B_t \rvert)_{t \ge 0}$ chỉ phụ thuộc vào $x \in \mathbb{R}^d$ qua $\lvert x \rvert$.
:::

::: exercise exr:bmc-path-functions {level=2}
Cho $C = C[0, \infty)$ với mêtric @eq:bmc-path-metric.

1. Hãy chứng minh rằng $m(w) = \max_{0 \le t \le 1} w(t)$ liên tục trên $C$.
2. Với $a > 0$, cho $T_a(w) = \inf \{t \ge 0 : w(t) = a\}$, với $\inf \emptyset = \infty$. Hãy chứng minh rằng $T_a$ là $\mathcal{C}$-đo được trên $\{w : w(0) = 0\}$ và nó không liên tục ở đó.
3. Cho $H_\gamma$ là tập các $w \in C$ liên tục Hölder bậc $\gamma$ trên $[0, 1]$. Hãy chứng minh rằng $H_\gamma$ là một hợp đếm được của các tập đóng. Giá trị $\mathbb{W}(H_\gamma)$ bằng bao nhiêu với các $\gamma > 0$ khác nhau?
:::

::: exercise exr:bmc-sheet-boxes {level=2}
Cho $X$ là tấm Brown trên $[0, 1]^2$ có các quỹ đạo liên tục.

1. Với $x \le x'$ và $y \le y'$, cho $\Delta = X_{(x', y')} - X_{(x, y')} - X_{(x', y)} + X_{(x, y)}$. Hãy chứng minh rằng $\Delta$ có phân phối $N(0, (x' - x)(y' - y))$. Hãy chứng minh rằng các biến như vậy ứng với các hộp không có điểm trong chung thì độc lập.
2. Hãy chứng minh rằng $u \mapsto X_{(u, u)}$ có phân phối của $u \mapsto B_{u^2}$ trên $[0, 1]$, với một chuyển động Brown $B$.
:::

::: exercise exr:bmc-coefficients {level=2}
Cho $B$ là một chuyển động Brown trên $[0, 1]$ có mọi quỹ đạo liên tục. Cho $\xi_0 = B_1$ và $\xi_k = \sqrt2 \, k \pi \int_0^1 (B_t - t B_1) \sin(k \pi t) \, dt$ với $k \ge 1$.

1. Hãy chứng minh rằng $\xi_0, \xi_1, \ldots$ là các biến $N(0, 1)$ độc lập. Bạn có thể dùng sự kiện rằng giới hạn theo phân phối của các vectơ Gauss là vectơ Gauss.
2. Hãy chứng minh rằng chuỗi Wiener với các hệ số này có tổng là $B$, hầu chắc chắn.
:::

::: exercise exr:bmc-holder-moments {level=3}
Cho $X$ thỏa mãn @eq:bmc-moment trên $[0, 1]$ với hằng số $C$, cho $0 < \gamma < \beta/\alpha$, và cho $L$ là hằng số Hölder bậc $\gamma$ nhỏ nhất của $\tilde X$ trên $[0, 1]$.

1. Hãy chứng minh rằng $\mathbb{E}[L^\alpha] \le A \, C$, trong đó $A$ chỉ phụ thuộc vào $\alpha$, $\beta$ và $\gamma$.
2. Cho $X = B$ và $\gamma < \frac12$. Hãy chứng minh rằng $\mathbb{E}[L^p] < \infty$ với mỗi $p > 0$, và suy ra rằng $\max_{0 \le t \le 1} \lvert B_t \rvert$ có mọi mômen.
:::

::: exercise exr:bmc-fbm-rough {level=3}
Cho $X$ là chuyển động Brown phân thứ với chỉ số $H \in (0, 1)$ có các quỹ đạo liên tục.

1. Cố định $a \ge 0$, $\gamma > H$ và $L > 0$. Hãy chứng minh rằng xác suất của $\lvert X_{a+h} - X_a \rvert \le L h^\gamma$ dần tới $0$ khi $h \downarrow 0$.
2. Hãy chứng minh rằng hầu chắc chắn quỹ đạo không liên tục Hölder với bậc lớn hơn $H$ trên bất kỳ khoảng nào có độ dài dương. Với $H = \frac12$, hãy so sánh với chứng minh của @prop:bmc-not-holder.
3. Cho $Q_n$ là tổng bình phương các bước trên lưới $D_n$ trong $[0, 1]$. Hãy tìm $\mathbb{E}[Q_n]$. Điều gì xảy ra với nó khi $n \to \infty$?
:::

::: exercise exr:bmc-series-speed {level=3}
Cho $S_m(t)$ là tổng riêng của chuỗi Wiener với $m$ hàm sin, và $\lVert \cdot \rVert$ là cận trên đúng trên $[0, 1]$.

1. Cho $\gamma < \frac12$. Hãy chứng minh rằng hầu chắc chắn $\lVert B - S_m \rVert \le m^{-\gamma}$ với mọi $m$ đủ lớn. Gợi ý: dùng mức $2^{-n \delta}$ với $\gamma < \delta < \frac12$ trong các Bước 2 và 3 của chứng minh.
2. Cho $\gamma > \frac12$. Hãy chứng minh rằng hầu chắc chắn cận này sai với vô hạn giá trị $m$. Hãy xét $t = \frac12$.
:::

::: exercise exr:bmc-log-field {level=3}
Cho $d \ge 2$, cho $U$ có phân phối đều trên $[0, 1]^d$, và cho $\varphi(r) = \ln(1 + \ln(\sqrt d / r))$ với $0 < r \le \sqrt d$. Đặt $X_t = \varphi(\lvert t - U \rvert)$ với $t \ne U$ và $X_U = 0$. Trường này chứng tỏ rằng không thể bỏ điều kiện $\beta > 0$ trong @thm:bmc-chentsov-fields.

1. Cho $h = \lvert t - s \rvert > 0$. Hãy chứng minh rằng trên $\{\lvert s - U \rvert \ge 2h\}$ ta có $\lvert X_t - X_s \rvert \le 2h / \big(R \, (1 + \ln(\sqrt d / R))\big)$ với $R = \lvert s - U \rvert$.
2. Cho $r = \min(3h, \sqrt d)$. Hãy chứng minh rằng hầu chắc chắn trên $\{\lvert s - U \rvert < 2h\}$, cả $X_s$ và $X_t$ đều nằm giữa $\varphi(r)$ và $\varphi(r) + \ln(r / r')$, trong đó $r'$ là số nhỏ hơn trong hai số $\lvert s - U \rvert$ và $\lvert t - U \rvert$.
3. Hãy suy ra rằng $\mathbb{E} \lvert X_t - X_s \rvert^d \le C \lvert t - s \rvert^d$ với mọi $s, t$, và không bản sửa đổi nào của $X$ có quỹ đạo liên tục.
:::

::: exercise exr:bmc-chentsov1956 {level=4 source=chentsov1956}
Đây là một tiêu chuẩn mômen cho sự hội tụ theo phân phối của cả quỹ đạo. Cho $X, X^1, X^2, \ldots$ là các quá trình trên $[0, 1]$ có quỹ đạo liên tục. Giả sử các phân phối hữu hạn chiều của $X^n$ hội tụ yếu tới các phân phối hữu hạn chiều của $X$, và có $\alpha, \beta, C > 0$ với $\mathbb{E} \lvert X^n_t - X^n_s \rvert^\alpha \le C \lvert t - s \rvert^{1 + \beta}$ với mọi $s, t$ và $n$.

1. Hãy dùng @exr:bmc-holder-moments để tìm, với mỗi $\varepsilon > 0$, một tập compact $F \subseteq C[0, 1]$ với $\mathbb{P}(X^n \in F) \ge 1 - \varepsilon$ với mọi $n$.
2. Hãy chứng minh rằng các phân phối của $X^n$ trên $C[0, 1]$ hội tụ yếu tới phân phối của $X$.
3. Cho $\zeta_1, \zeta_2, \ldots$ độc lập cùng phân phối với kỳ vọng $0$, phương sai $1$ và $\kappa = \mathbb{E}[\zeta_1^4] < \infty$. Cho $X^n_{k/n} = n^{-1/2} (\zeta_1 + \cdots + \zeta_k)$, và nối các điểm này bằng các đoạn thẳng. Hãy chứng minh rằng $X^n$ hội tụ yếu tới chuyển động Brown trong $C[0, 1]$.
:::

::: exercise exr:bmc-paley1933 {level=4 source=paley1933b}
Paley, Wiener và Zygmund đã chứng minh rằng hầu như không quỹ đạo Brown nào có đạo hàm tại bất kỳ thời điểm nào. Bài tập này xét mọi bậc lớn hơn $\frac12$. Cho $\gamma > \frac12$, và chọn một số nguyên $m$ với $m (\gamma - \frac12) > 1$.

1. Cho $L, \delta > 0$. Giả sử tại một $t \in [0, 1]$ nào đó, một quỹ đạo thỏa mãn $\lvert B_s - B_t \rvert \le L \lvert s - t \rvert^\gamma$ với mọi $s \in [t, t + \delta]$. Hãy chứng minh rằng với mỗi $n$ đủ lớn, lưới có bước lưới $\frac1n$ có $m$ bước liên tiếp, mỗi bước có giá trị tuyệt đối không quá $2L ((m+1)/n)^\gamma$. Ở đây bước đầu tiên bắt đầu trong $[0, 1]$.
2. Hãy chặn xác suất của biến cố trong phần 1 với một $n$ cố định. Hãy chứng minh rằng nó dần tới $0$.
3. Hãy suy ra rằng hầu chắc chắn không có thời điểm $t \ge 0$ nào và không có $\gamma > \frac12$, $L$, $\delta > 0$ nào với $\lvert B_s - B_t \rvert \le L \lvert s - t \rvert^\gamma$ với mọi $s \in [t, t + \delta]$. Vì sao điều này chứa định lý về đạo hàm?
:::

::: exercise exr:bmc-compute {level=2 compute=true}
Hãy mô phỏng ba quỹ đạo Brown với $2^{20}$ bước trên $[0, 1]$.

1. Hãy tính $K_n(\gamma)$ của @eq:bmc-dyadic-quotient với $\gamma = 0.3, 0.4, 0.5, 0.6, 0.7$ và $n = 4, 8, 12, 16, 20$.
2. Với những $\gamma$ nào thì nó ngừng tăng? Hãy so sánh các giá trị tại $n = 20$ với $\gamma \ge \frac12$ với $2^{n(\gamma - 1/2)} \sqrt{2 n \ln 2}$.
:::

::: exercise exr:bmc-lean {level=2 lean=true}
Mathlib gọi một quá trình có các phân phối hữu hạn chiều của chuyển động Brown là một chuyển động tiền Brown. Các thời điểm của nó là các số $t \ge 0$ thuộc kiểu `ℝ≥0`. Hãy chứng minh rằng một quá trình Gauss với kỳ vọng $0$ và hiệp phương sai $\min(s, t)$ là một chuyển động tiền Brown. Hãy chứng minh thêm rằng các số gia của nó có phương sai $\lvert s - t \rvert$, trong Lean là `nndist s t`.

```lean
import Mathlib.Probability.BrownianMotion.Basic
open MeasureTheory ProbabilityTheory
open scoped NNReal

variable {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}

example (X : ℝ≥0 → Ω → ℝ) (hX : IsGaussianProcess X P)
    (hmean : ∀ t, ∫ ω, X t ω ∂P = 0) (hcov : ∀ s t, cov[X s, X t; P] = min s t) :
    IsPreBrownianReal X P := by
  sorry

example (X : ℝ≥0 → Ω → ℝ) (hX : IsPreBrownianReal X P) (s t : ℝ≥0) :
    HasLaw (X s - X t) (gaussianReal 0 (nndist s t)) P := by
  sorry
```
:::
