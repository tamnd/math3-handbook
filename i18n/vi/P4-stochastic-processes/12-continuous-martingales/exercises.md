---
title: "Bài tập"
source: content/P4-stochastic-processes/12-continuous-martingales/exercises.md
source_hash: "26a2e8aa"
translator: agent
reviewed_by: ""
---

::: exercise exr:ctm-max-numbers {level=1}
Hãy tính $\mathbb{P}(M_1 > 1)$, $\mathbb{P}(M_4 > 1)$ và $\mathbb{P}(M_1 > 1 \mid B_1 = 0)$ với $M_t = \max_{s \le t} B_s$.
:::

::: exercise exr:ctm-exit-numbers {level=1}
Cho $X_t = B_t + t$. Hãy tìm thời gian thoát trung bình của $X$ khỏi $(-1, 2)$ với điểm xuất phát $0$, và so sánh nó với thời gian trung bình khi không có độ trôi.
:::

::: exercise exr:ctm-one-martingale {level=1}
Chỉ dùng một martingale, hãy suy ra xác suất để $B_t + \mu t$ với $\mu \ne 0$ đến $a$ trước $-b$. Vì sao $\mu \to 0$ không gây hại gì cho kết quả, mặc dù martingale trở thành hằng số? Hãy tìm các giới hạn khi $b \to \infty$, với cả hai dấu của $\mu$.
:::

::: exercise exr:ctm-hitting {level=2}
Cho $X$ thích nghi và có quỹ đạo liên tục trong $\mathbb{R}^d$.

1. Cho $G$ mở với $\emptyset \ne G \ne \mathbb{R}^d$, và cho $F_n$ là tập các điểm có khoảng cách ít nhất $\frac1n$ đến phần bù của $G$. Hãy chứng minh rằng $T_{F_n} \downarrow T_G$. Hãy suy ra phần 2 của @prop:ctm-hitting-times từ phần 1.
2. Cho $\Omega$ là không gian các quỹ đạo liên tục có giá trị $0$ tại thời điểm $0$, $X_t(w) = w(t)$ và $\mathcal{F}_t = \sigma(X_u : u \le t)$. Hãy chứng minh rằng $T_{(1, \infty)}$ không phải là một thời điểm dừng đối với $(\mathcal{F}_t)$.
:::

::: exercise exr:ctm-drift-passage {level=2}
Cho $\mu > 0$, $X_t = B_t + \mu t$ và $T = \inf\{t : X_t = a\}$ với $a > 0$.

1. Hãy chứng minh rằng $\mathbb{E}[T] = a/\mu$.
2. Hãy chứng minh rằng $\mathbb{E}[e^{-\lambda T}] = e^{-a(\sqrt{\mu^2 + 2 \lambda} - \mu)}$ với $\lambda \ge 0$.
3. Hãy tìm $\operatorname{Var}(T)$.
:::

::: exercise exr:ctm-maximum-process {level=2}
1. Hãy tìm $\mathbb{E}[M_t]$ và $\operatorname{Var}(M_t)$.
2. Hãy chứng minh rằng $M_t - B_t$ có phân phối của $\lvert B_t \rvert$ với mỗi $t$ cố định, bằng cách nhìn quỹ đạo ngược thời gian từ $t$.
3. Hãy tính $\mathbb{E}[M_t (M_t - B_t)]$. Hai biến $M_t$ và $M_t - B_t$ có độc lập không?
:::

::: exercise exr:ctm-cauchy {level=2}
1. Cho $T, T'$ độc lập và có phân phối của $T_1$. Hãy chứng minh rằng $\frac14 (T + T')$ có phân phối của $T_1$. Trung bình của $n$ bản sao độc lập diễn biến ra sao khi $n \to \infty$?
2. Cho $(X, Y)$ là một chuyển động Brown phẳng với điểm xuất phát $0$, và cho $T_a = \inf\{t : X_t = a\}$. Hãy chứng minh rằng $Y_{T_a}$ có mật độ $\frac{a}{\pi (a^2 + y^2)}$.
:::

::: exercise exr:ctm-next-zero {level=2}
1. Hãy chứng minh rằng $\mathbb{P}(B \text{ không triệt tiêu trong } [s, t]) = \frac2\pi \arcsin \sqrt{s/t}$ với $0 < s < t$.
2. Cho $d_1 = \inf\{t \ge 1 : B_t = 0\}$. Hãy tìm phân phối của $1/d_1$, và $\mathbb{E}[d_1]$. Biến $d_1$ có phải là một thời điểm dừng không?
:::

::: exercise exr:ctm-optional-ui {level=3}
Mọi quá trình ở đây đều có quỹ đạo liên tục phải.

1. Cho $M$ là một martingale khả tích đều với giới hạn $M_\infty$, và cho $\sigma \le \tau$ là các thời điểm dừng đối với $(\mathcal{F}_{t+})$ nhận giá trị trong $[0, \infty]$. Hãy chứng minh rằng $\mathbb{E}[M_\tau \mid \mathcal{F}_{\sigma+}] = M_\sigma$ hầu chắc chắn.
2. Cho $X$ thích nghi và khả tích, và giả sử $\mathbb{E}[X_\tau] = \mathbb{E}[X_0]$ với mỗi thời điểm dừng $\tau$ đối với $(\mathcal{F}_t)$ có nhiều nhất hai giá trị. Hãy chứng minh rằng $X$ là một martingale.
:::

::: exercise exr:ctm-not-strong {level=3}
Cho $\xi$ có phân phối mũ với cường độ $1$, và cho $X_t = \max(t - \xi, 0)$ với bộ lọc tự nhiên.

1. Hãy chứng minh rằng với $s < t$, phân phối có điều kiện của $X_t$ theo $\mathcal{F}_s$ chỉ phụ thuộc vào $X_s$, và tìm phân phối đó.
2. Hãy chứng minh rằng $\xi$ là một thời điểm dừng đối với $(\mathcal{F}_{t+})$, và tại thời điểm $\xi$, $X$ không bắt đầu lại từ đầu từ trạng thái $X_\xi$.
3. Bước nào trong chứng minh của @thm:ctm-strong-markov không đúng với $X$?
:::

::: exercise exr:ctm-two-levels {level=3}
Cho $a, b > 0$, và cho $T$ là thời điểm đầu tiên sau $T_a$ mà $B$ bằng $-b$.

1. Hãy chứng minh rằng $T$ có phân phối của $T_{2a+b}$, bằng tính Markov mạnh và bằng một phép phản xạ.
2. Hãy chứng minh rằng $2 \, \mathbb{P}(M_t \ge a) - 2 \, \mathbb{P}(M_t \ge 3a) \le \mathbb{P}(\max_{s \le t} \lvert B_s \rvert \ge a) \le 2 \, \mathbb{P}(M_t \ge a)$.
3. Hãy cho cả hai cận với $a = t = 1$.
:::

::: exercise exr:ctm-closest {level=3}
Cho $B$ là một chuyển động Brown trong $\mathbb{R}^d$ với điểm xuất phát $x \ne 0$.

1. Cho $d = 3$. Hãy chứng minh rằng $\inf_t \lvert B_t \rvert / \lvert x \rvert$ có phân phối đều trên $(0, 1)$.
2. Cho $d = 2$ và $0 < r < \lvert x \rvert$. Khi đó $S_r < \infty$ hầu chắc chắn. Hãy chứng minh rằng $\mathbb{E}_x[S_r] = \infty$.
3. Cho $d = 2$. Hãy chứng minh rằng hầu chắc chắn $\liminf_t \lvert B_t \rvert = 0$ và $\limsup_t \lvert B_t \rvert = \infty$.
:::

::: exercise exr:ctm-hunt {level=4 source=hunt1956}
1. Hãy tra xem Hunt phát biểu tính Markov tại một thời điểm ngẫu nhiên như thế nào trong bài báo của ông [@hunt1956]. Ông cho phép những thời điểm nào, và σ-đại số nào là quá khứ?
2. Cho $X$ là một quá trình Lévy có mọi quỹ đạo càdlàg, và cho $\tau < \infty$ là một thời điểm dừng đối với bộ lọc $(\mathcal{F}_{t+})$ của $X$. Hãy chứng minh rằng $(X_{\tau + t} - X_\tau)_{t \ge 0}$ có phân phối của $X$ và độc lập với $\mathcal{F}_{\tau+}$.
3. Một quá trình Poisson $(N_t)$ cường độ $1$ có bước nhảy đầu tiên tại $J$. Phần 2 nói gì tại $\tau = J$? Vì sao nó không nói gì tại bước nhảy cuối cùng trước thời điểm $1$?
:::

::: exercise exr:ctm-kakutani {level=4 source=kakutani1944}
Cho $U$ là một miền bị chặn trong mặt phẳng, $\tau$ là thời điểm thoát, và $A \subseteq \partial U$ là một tập Borel. Đặt $\omega(z) = \mathbb{P}_z(B_\tau \in A)$ với $z \in U$.

1. Hãy chứng minh rằng $\omega$ thỏa mãn $\omega(z) = \mathbb{E}_z[\omega(B_\sigma)]$ với thời điểm thoát $\sigma$ khỏi mỗi hình tròn đóng trong $U$ có tâm $z$, và $\omega$ liên tục.
2. Hãy chứng minh rằng $\omega$ bằng $0$ trên toàn bộ $U$ hoặc dương trên toàn bộ $U$.
3. Hãy tìm $\omega$ cho hình vành khăn $r < \lvert z \rvert < R$ và $A$ là đường tròn trong. Điều gì xảy ra khi $r \to 0$?
4. Hãy tra bài báo của Kakutani [@kakutani1944]. Ông giả thiết điều gì về miền?
:::

::: exercise exr:ctm-compute {level=2 compute=true}
Hãy mô phỏng $10^5$ quỹ đạo bằng @alg:ctm-last-zero với $100$ bước. Hãy so sánh biểu đồ tần suất của không điểm cuối cùng, chia thành mười lớp, với luật arcsin. Sau đó bỏ lời gọi hàm `Crosses`, và chỉ đếm các lần đổi dấu giữa các thời điểm lưới. Các lớp thay đổi theo hướng nào, và vì sao?
:::

::: exercise exr:ctm-lean {level=2 lean=true}
Hãy chứng minh trong Lean rằng $-B$ là một chuyển động Brown nếu $B$ là một chuyển động Brown. Mathlib có vị từ `IsBrownianReal` và một bổ đề cho việc này.

```lean
import Mathlib.Probability.BrownianMotion.Basic
open MeasureTheory ProbabilityTheory
open scoped NNReal

variable {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}

example (B : ℝ≥0 → Ω → ℝ) (hB : IsBrownianReal B P) :
    IsBrownianReal (-B) P := by
  sorry
```
:::

::: exercise exr:ctm-enlarge {level=2}
Cho $M$ là một martingale đối với $(\mathcal{F}_t)$, và cho mọi quỹ đạo của nó liên tục phải. Hãy chứng minh rằng $M$ cũng là một martingale đối với $(\mathcal{F}_{t+})$, và đối với bộ lọc mở rộng $(\bar{\mathcal{F}}_t)$ của @sec:ctm-filtrations. Vậy với một martingale như thế, các điều kiện thông thường không làm ta mất gì.
:::

::: exercise exr:ctm-second-moment {level=2}
Cho $d = 1$, $a, b > 0$ và $\tau = \inf\{t : B_t \notin (-b, a)\}$.

1. Hãy chứng minh rằng $B_t^4 - 6 t B_t^2 + 3 t^2$ là một martingale, bằng martingale mũ hoặc bằng các mômen.
2. Với $a = b$, hãy suy ra $\mathbb{E}[\tau^2] = \frac53 a^4$, và tìm $\operatorname{Var}(\tau)$.
:::
