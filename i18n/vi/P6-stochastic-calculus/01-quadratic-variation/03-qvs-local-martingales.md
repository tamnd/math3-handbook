---
title: Martingale địa phương
source: content/P6-stochastic-calculus/01-quadratic-variation/03-qvs-local-martingales.md
source_hash: "4b0d35a2"
translator: agent
reviewed_by: ""
---

Với một quá trình $M$ và một [[stopping-time|thời điểm dừng]] $T$ (@def:ctm-stopping-time), quá trình được dừng là $M^T_t = M_{T \wedge t}$. Nó đi theo $M$ cho đến thời điểm $T$ rồi giữ nguyên giá trị $M_T$. Nhiều quá trình trong cuốn sách này chỉ trở thành martingale sau khi được dừng lại, và các tích phân của Chương 2 là ví dụ chính. Mục này đặt tên cho chúng và cho thấy chúng giống các martingale đến mức nào.

::: lemma lem:qvs-stopped (Martingale dừng)
Cho $M$ là một martingale liên tục và $T$ là một thời điểm dừng. Khi đó $M^T$ là một martingale liên tục.
:::

::: proof
Cho $s < t$. Biến $M_{T \wedge s}$ là $\mathcal{F}_s$-đo được: nó là hợp của quá trình đo được lũy tiến $M$ (@prop:qvs-continuous-progressive) với ánh xạ $\omega \mapsto (T(\omega) \wedge s, \omega)$, và ánh xạ này đo được từ $\mathcal{F}_s$ vào $\mathcal{B}([0, s]) \otimes \mathcal{F}_s$. Trên $\{T \le s\}$ ta có $M_{T \wedge t} = M_{T \wedge s}$. Thời điểm $T' = (T \wedge t) \vee s$ là một thời điểm dừng với $s \le T' \le t$, và $M_{T \wedge t} = M_{T'}$ trên $\{T > s\}$. Theo định lý dừng tùy chọn (@thm:ctm-optional-stopping), $\mathbb{E}[M_{T'} \mid \mathcal{F}_s] = M_s$. Vì $\{T > s\} \in \mathcal{F}_s$,
$$ \mathbb{E}[M_{T \wedge t} \mid \mathcal{F}_s] = \mathbf{1}_{\{T \le s\}} M_{T \wedge s} + \mathbf{1}_{\{T > s\}} M_s = M_{T \wedge s} . $$
Biến $M_{T \wedge t}$ khả tích theo @thm:ctm-optional-stopping với thời điểm dừng bị chặn $T \wedge t$.
:::

::: definition def:qvs-local-martingale (Martingale địa phương)
Một quá trình thích nghi liên tục $M$ là một **martingale địa phương** liên tục nếu có các thời điểm dừng $T_1 \le T_2 \le \cdots$ với $T_n \to \infty$ hầu chắc chắn sao cho $M^{T_n} - M_0$ là một martingale với mỗi $n$. Một dãy $(T_n)$ như vậy là một **dãy địa phương hóa** (localizing sequence) của $M$.
:::

Biến $M_0$ không cần khả tích; nó được trừ đi trước khi ta đòi hỏi tính chất martingale. Một martingale liên tục là một martingale địa phương, với $T_n = n$. Nếu $(T_n)$ địa phương hóa $M$, thì $(T_n \wedge S_n)$ cũng vậy với mọi dãy thời điểm dừng $S_n \uparrow \infty$, theo @lem:qvs-stopped áp dụng cho $M^{T_n} - M_0$. Vậy tổng của hai martingale địa phương liên tục là một martingale địa phương liên tục, với dãy địa phương hóa là cực tiểu của hai dãy địa phương hóa, và một martingale địa phương liên tục dừng $M^S$ cũng là một martingale địa phương liên tục.

::: lemma lem:qvs-reduce (Đưa về các martingale bị chặn)
Cho $M$ là một martingale địa phương liên tục.

1. Nếu $S$ là một thời điểm dừng với $\lvert M^S_t - M_0 \rvert \le c$ với mọi $t$, trong đó $c$ là một hằng số, thì $M^S - M_0$ là một martingale.
2. Các thời điểm $T_n = \inf\{t \ge 0 : \lvert M_t - M_0 \rvert \ge n\}$ tạo thành một dãy địa phương hóa của $M$, và $\lvert M^{T_n} - M_0 \rvert \le n$.
:::

::: proof
1. Cho $(R_k)$ địa phương hóa $M$, và cho $s < t$. Theo @lem:qvs-stopped, $M^{R_k \wedge S} - M_0$ là một martingale, nên $\mathbb{E}[M_{R_k \wedge S \wedge t} - M_0 \mid \mathcal{F}_s] = M_{R_k \wedge S \wedge s} - M_0$. Khi $k \to \infty$, $R_k \wedge S \wedge t \to S \wedge t$, và do tính liên tục $M_{R_k \wedge S \wedge t} \to M_{S \wedge t}$. Hiệu của mỗi biến này với $M_0$ có giá trị tuyệt đối không vượt quá $c$, nên định lý hội tụ bị trội có điều kiện (@prop:cexp-convergence) cho $\mathbb{E}[M_{S \wedge t} - M_0 \mid \mathcal{F}_s] = M_{S \wedge s} - M_0$.
2. $T_n$ là thời điểm quá trình thích nghi liên tục $\lvert M - M_0 \rvert$ chạm tập đóng $[n, \infty)$, nên nó là một thời điểm dừng (@prop:ctm-hitting-times). Các thời điểm này tăng theo $n$. Một quỹ đạo liên tục bị chặn trên mỗi đoạn $[0, t]$, nên $T_n > t$ với $n$ đủ lớn, và $T_n \to \infty$. Do tính liên tục $\lvert M^{T_n} - M_0 \rvert \le n$, và phần 1 kết thúc chứng minh.
:::

@fig:qvs-localizing cho thấy các thời điểm $T_n$ trên một quỹ đạo.

::: figure fig:qvs-localizing {fig=p6-qvs-localizing width=0.95}
Một quỹ đạo liên tục $M$ với $M_0 = 0$ và các mức $\pm 1$, $\pm 2$, $\pm 3$ (nét chấm). Các dấu cho thấy các thời điểm đầu tiên $T_1 < T_2 < T_3$ mà $\lvert M \rvert$ đạt tới $1$, $2$ và $3$. Quỹ đạo dừng $M^{T_2}$ (nét liền) giữ nguyên giá trị của nó tại $T_2$ sau thời điểm đó, còn phần còn lại của $M$ vẽ bằng nét đứt.
:::

::: proposition prop:qvs-supermartingale (Martingale địa phương bị chặn và martingale địa phương bị chặn dưới)
Cho $M$ là một martingale địa phương liên tục.

1. Nếu có một biến khả tích $Y$ với $\lvert M_t \rvert \le Y$ với mọi $t$, thì $M$ là một martingale. Nói riêng, một martingale địa phương liên tục bị chặn là một martingale.
2. Nếu $M_0$ khả tích và $M_t \ge -c$ với mọi $t$, trong đó $c$ là một hằng số, thì $M$ là một martingale trên.
:::

Cả hai phần đều qua giới hạn trong $\mathbb{E}[M_{T_n \wedge t} \mid \mathcal{F}_s] = M_{T_n \wedge s}$, phần 1 bằng định lý hội tụ bị trội và phần 2 bằng bổ đề Fatou. @exr:qvs-bounded-martingale và @exr:qvs-bounded-below cho các chi tiết. Định lý tiếp theo là lý do vì sao có thể phân biệt một martingale địa phương với một quá trình có biến phân hữu hạn.

::: theorem thm:qvs-fv-constant (Martingale địa phương có biến phân hữu hạn)
Một martingale địa phương liên tục đồng thời là một quá trình có biến phân hữu hạn thì không đổi: $M_t = M_0$ với mọi $t$.
:::

::: proof
$M - M_0$ vẫn là một martingale địa phương liên tục có biến phân hữu hạn, nên ta có thể coi $M_0 = 0$. Cho $V$ là quá trình biến phân của $M$, và đặt $S_n = \inf\{t \ge 0 : \lvert M_t \rvert + V_t \ge n\}$. Như trong @lem:qvs-reduce, $S_n$ là một thời điểm dừng, $S_n \to \infty$, và $N = M^{S_n}$ là một martingale với $\lvert N_t \rvert \le n$ và $V_t(N) \le n$ với mọi $t$.

Cố định $t$ và một phân hoạch $0 = t_0 < \cdots < t_m = t$, và viết $\Delta_k = N_{t_k} - N_{t_{k-1}}$. Với $k \ge 1$, $\mathbb{E}[N_{t_{k-1}} \Delta_k] = \mathbb{E}\big[N_{t_{k-1}} \, \mathbb{E}[\Delta_k \mid \mathcal{F}_{t_{k-1}}]\big] = 0$, nên $\mathbb{E}[N_{t_k}^2 - N_{t_{k-1}}^2] = \mathbb{E}[\Delta_k^2]$. Cộng theo $k$,
$$ \mathbb{E}[N_t^2] = \mathbb{E}\Big[\sum_{k=1}^m \Delta_k^2\Big] \le \mathbb{E}\Big[\max_k \lvert \Delta_k \rvert \sum_{k=1}^m \lvert \Delta_k \rvert\Big] \le n \, \mathbb{E}\big[\max_k \lvert \Delta_k \rvert\big] . $$
Mỗi quỹ đạo của $N$ liên tục đều trên $[0, t]$, nên $\max_k \lvert \Delta_k \rvert \to 0$ khi đường kính dần tới $0$. Giá trị lớn nhất này không vượt quá $2n$, nên theo định lý hội tụ bị trội $\mathbb{E}[N_t^2] = 0$. Do đó $M_{S_n \wedge t} = 0$ hầu chắc chắn với mỗi $t$, và khi cho $n \to \infty$, $M_t = 0$ hầu chắc chắn. Xét đồng thời mọi $t$ hữu tỉ và dùng tính liên tục, ta được: hầu chắc chắn $M_t = 0$ với mọi $t$.
:::

Vậy một martingale địa phương liên tục khác hằng, với xác suất dương, có các quỹ đạo với biến phân vô hạn, giống như các quỹ đạo Brown trong @prop:bpth-infinite-variation.

::: definition def:qvs-strict (Martingale địa phương ngặt)
Một martingale địa phương liên tục không phải là martingale là một **martingale địa phương ngặt** (strict local martingale).
:::

Một martingale có trung bình không đổi. Ví dụ tiếp theo có trung bình giảm về $0$, nên nó là ngặt.

::: example ex:qvs-inverse-norm (Nghịch đảo khoảng cách của chuyển động Brown trong không gian ba chiều)
Cho $B$ là một chuyển động Brown trong $\mathbb{R}^3$ (@def:bmc-brownian-rd) xuất phát từ $x$ với $\lvert x \rvert = 1$. Theo @prop:ctm-recurrence, hầu chắc chắn $B_t \ne 0$ với mọi $t$ và $\lvert B_t \rvert \to \infty$. Vậy $M_t = 1/\lvert B_t \rvert$ là một quá trình thích nghi liên tục với $M_0 = 1$ và $M_t \to 0$. @sec:itof-bessel chứng minh rằng $M$ là một martingale địa phương. Ở đây ta tính trung bình của nó.

Do tính bất biến với phép quay của mật độ Gauss, ta có thể lấy $x = (1, 0, 0)$. Trong tọa độ cầu, $y$ có độ dài $\rho$ và tạo với $x$ góc $\theta$, nên $\lvert y - x \rvert^2 = \rho^2 - 2\rho \cos\theta + 1$, và
$$ \mathbb{E}[M_t] = \frac{1}{(2\pi t)^{3/2}} \int_0^\infty \int_0^\pi \frac{1}{\rho} \, e^{-(\rho^2 - 2\rho\cos\theta + 1)/2t} \, 2\pi \rho^2 \sin\theta \, d\theta \, d\rho . $$
Tích phân bên trong là $\int_0^\pi e^{\rho \cos\theta / t} \sin\theta \, d\theta = \frac{t}{\rho} (e^{\rho/t} - e^{-\rho/t})$. Do đó
$$ \mathbb{E}[M_t] = \frac{1}{\sqrt{2\pi t}} \int_0^\infty \big( e^{-(\rho - 1)^2/2t} - e^{-(\rho + 1)^2/2t} \big) \, d\rho = 2\Phi\big(1/\sqrt t\big) - 1 , $$ {#eq:qvs-inverse-norm-mean}
vì hai tích phân là $\mathbb{P}(\sqrt t Z > -1) = \Phi(1/\sqrt t)$ và $\mathbb{P}(\sqrt t Z > 1) = 1 - \Phi(1/\sqrt t)$ với một biến chuẩn tắc $Z$ có hàm phân phối $\Phi$. Tại $t = 1$ trung bình là $2\Phi(1) - 1 = 0.6827$, và tại $t = 4$ là $2\Phi(\frac12) - 1 = 0.3829$. Gói Go cho các trung bình mẫu $0.6823$ và $0.3832$ của $200000$ lần lấy mẫu $B_t$ (hạt giống $7$). Trung bình giảm từ $1$ về $0$, nên $M$ là một martingale địa phương ngặt. Theo @prop:qvs-supermartingale nó là một martingale trên, vì $M \ge 0$.
:::

::: algorithm alg:qvs-inverse-norm (Trung bình của nghịch đảo khoảng cách)
Hàm `InverseNormMean` tính @eq:qvs-inverse-norm-mean với điểm xuất phát ở khoảng cách $r$; khi đó công thức trở thành $(2\Phi(r/\sqrt t) - 1)/r$ theo tính co giãn của chuyển động Brown.

```go file=examples/P6/paths/paths.go region=strict
// Phi is the standard normal distribution function.
func Phi(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// InverseNormMean returns the mean of 1/|B_t| for a Brownian motion in R^3
// that starts at the distance r from 0, which is (2 Phi(r/sqrt(t)) - 1)/r.
func InverseNormMean(t, r float64) float64 {
    return (2*Phi(r/math.Sqrt(t)) - 1) / r
}
```
:::

@fig:qvs-strict vẽ trung bình theo $t$.

::: figure fig:qvs-strict {fig=p6-qvs-strict width=0.95}
Trung bình $2\Phi(1/\sqrt t) - 1$ của $1/\lvert B_t \rvert$ với một chuyển động Brown trong $\mathbb{R}^3$ xuất phát ở khoảng cách $1$ tới $0$, với $0 \le t \le 10$ (nét liền), nằm dưới trung bình không đổi $1$ mà một martingale sẽ giữ (nét đứt). Các chấm là các trung bình mẫu tại $t = 1$ và $t = 4$.
:::

::: check chk:qvs-local-martingales
1. Cho $M$ là một martingale địa phương liên tục với $M_0 = 0$ và $\lvert M_t \rvert \le 5$ với mọi $t$. Hãy tìm $\mathbb{E}[M_7]$.
2. Dùng @eq:qvs-inverse-norm-mean để tìm $\mathbb{E}[1/\lvert B_{1/4} \rvert]$ với chuyển động của @ex:qvs-inverse-norm.
:::
