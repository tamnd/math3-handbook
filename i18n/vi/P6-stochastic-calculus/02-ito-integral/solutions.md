---
title: Lời giải
source: content/P6-stochastic-calculus/02-ito-integral/solutions.md
source_hash: "00228fd2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:itoi-opening
1. $\mathbb{E}[B(t_{k+1}) \Delta_k] = \mathbb{E}[B(t_k) \Delta_k] + \mathbb{E} \Delta_k^2 = 0 + (t_{k+1} - t_k)$, nên $\mathbb{E} R_n = \sum_k (t_{k+1} - t_k) = t$ với mọi phân hoạch.
2. Đoạn duy nhất là $[0, 1]$, với số gia $2$. Vậy $L_1 = 0 \cdot 2 = 0$, $M_1 = 1 \cdot 2 = 2$ và $R_1 = 2 \cdot 2 = 4$.
:::

::: answer chk:itoi-elementary
1. $(H \cdot B)_3 = 2 B_1 - (B_3 - B_1)$, và hai số hạng độc lập. Vậy $\mathbb{E} (H \cdot B)_3^2 = 4 \cdot 1 + 1 \cdot 2 = 6$, đúng như @eq:itoi-elementary-brownian cho.
2. Theo @eq:itoi-elementary-isometry với $M = B$, $\langle H \cdot B \rangle_t = \int_0^t H_s^2 \, ds = \xi^2 ((t \wedge 2) - (t \wedge 1))$. Giá trị này là $0$ với $t \le 1$, là $\xi^2 (t - 1)$ với $1 \le t \le 2$ và là $\xi^2$ với $t \ge 2$.
:::

::: answer chk:itoi-l2
1. $H$ tất định và Borel, nên nó đo được lũy tiến, và $\lVert H \rVert^2 = \int_0^1 s^{-2p} \, ds$. Tích phân này hữu hạn đúng khi $2p < 1$, tức là $p < 1/2$.
2. Theo @cor:itoi-isometry, $\mathbb{E} (\int_0^2 B_s \, dB_s)^2 = \int_0^2 \mathbb{E} B_s^2 \, ds = \int_0^2 s \, ds = 2$.
:::

::: answer chk:itoi-properties
1. Theo phần 2 của @prop:itoi-stopping với $H = K = B$ và $\langle B^1 \rangle_t = t \wedge 1$, $\langle B \cdot B^1 \rangle_t = \int_0^t B_s^2 \, ds$.
2. Cùng quy tắc đó cho $\int_0^1 1 \cdot s \, ds = 1/2$.
:::

::: answer chk:itoi-local
1. Có. Quá trình $e^{B^2}$ liên tục và thích nghi, nên nó bị chặn địa phương, và $\int_0^t e^{2 B_s^2} \, ds < \infty$ trên mọi quỹ đạo. Vậy @eq:itoi-local-condition đúng và @def:itoi-semimartingale-integral áp dụng được với mọi $t$, dù tích phân này không thuộc $\mathbb{H}^2$ trên $[0, T]$ với $T > 1/4$.
2. $X = B + A$ với $A_t = 3t$, nên $\int_0^t s \, dX_s = \int_0^t s \, dB_s + \int_0^t 3s \, ds = \int_0^t s \, dB_s + 3t^2/2$.
:::

::: answer chk:itoi-wiener
1. Theo @prop:itoi-wiener-gaussian, nó có phân phối chuẩn với trung bình $0$ và phương sai $\int_0^2 (1 + s)^2 \, ds = (27 - 1)/3 = 26/3$.
2. Có. $B_1 = \int_0^1 1 \, dB$, nên cặp này là một vectơ Gauss theo @prop:itoi-wiener-gaussian, với hiệp phương sai $\int_0^1 (1 - 2s) \, ds = 0$. Các biến Gauss đồng thời có hiệp phương sai $0$ thì độc lập.
:::

::: answer chk:itoi-stratonovich
1. Hiệu là $\frac12 \langle X, B \rangle_t$ với $X_s = s$. Phần martingale của $X$ là $0$, nên hiệu bằng $0$.
2. $\int_0^1 B \circ dB = B_1^2/2 = 2$ và $\int_0^1 B \, dB = (B_1^2 - 1)/2 = 3/2$.
:::

::: solution exr:itoi-parts
Cho $0 = t_0 < \dots < t_n = t$ là một phân hoạch. Tổng của $t_{k+1} B(t_{k+1}) - t_k B(t_k)$ thu gọn thành $t B_t$, nên đẳng thức đã cho dẫn đến
$$ t B_t = \sum_k t_k \Delta_k + \sum_k B(t_{k+1})(t_{k+1} - t_k) . $$
Khi đường kính dần tới $0$, tổng thứ nhất là một tổng trái của hàm liên tục $s$, và nó dần tới $\int_0^t s \, dB_s$ theo xác suất, nhờ @prop:itoi-riemann. Tổng thứ hai là một tổng Riemann của quỹ đạo liên tục $B$, và nó dần tới $\int_0^t B_s \, ds$ trên mọi quỹ đạo. Vế trái không thay đổi, nên $t B_t = \int_0^t s \, dB_s + \int_0^t B_s \, ds$ hầu chắc chắn.
:::

::: solution exr:itoi-mean-square
Bằng phép đẳng cự, $\mathbb{E} (\int_0^1 B \, dB)^2 = \int_0^1 \mathbb{E} B_s^2 \, ds = \int_0^1 s \, ds = 1/2$. Bằng @eq:itoi-bdb, tích phân là $(B_1^2 - 1)/2$, và $\mathbb{E} B_1^4 = 3$, nên $\mathbb{E} (B_1^2 - 1)^2 / 4 = (3 - 2 + 1)/4 = 1/2$.
:::

::: solution exr:itoi-elementary-martingale
Đặt $X = B_{t \wedge b} - B_{t \wedge a}$. Khi đó $Y_t = \xi X$, và $\mathbb{E} |Y_t| \le (\mathbb{E} \xi^2)^{1/2} (\mathbb{E} X^2)^{1/2} < \infty$. Cho $s \le t$. Nếu $t \le a$, thì $Y_s = Y_t = 0$. Nếu $s \ge a$, thì $\xi$ là $\mathcal{F}_s$-đo được, $Y_t - Y_s = \xi (B_{t \wedge b} - B_{s \wedge b})$, và cả $\xi$ lẫn tích đều khả tích, nên $\mathbb{E}[Y_t - Y_s \mid \mathcal{F}_s] = \xi \, \mathbb{E}[B_{t \wedge b} - B_{s \wedge b} \mid \mathcal{F}_s] = 0$. Nếu $s < a < t$, thì áp dụng trường hợp này với $a$ thay cho $s$, ta được $\mathbb{E}[Y_t \mid \mathcal{F}_a] = Y_a = 0$, và quy tắc tháp cho $\mathbb{E}[Y_t \mid \mathcal{F}_s] = 0 = Y_s$. Vậy $Y$ là một martingale.

Với mômen bậc hai, $X$ độc lập với $\mathcal{F}_a$ và có $\mathbb{E} X^2 = t \wedge b - t \wedge a$, còn $\xi^2$ là $\mathcal{F}_a$-đo được. Vậy $\mathbb{E} Y_t^2 = \mathbb{E} \xi^2 \, \mathbb{E} X^2 = \mathbb{E} \xi^2 \, (t \wedge b - t \wedge a)$. Điều kiện $\xi$ bị chặn trong @def:itoi-elementary chỉ để cho tiện; bình phương khả tích là đủ.
:::

::: solution exr:itoi-stopped-indicator
Quá trình $\mathbf{1}_{[0, \tau]}(s) = \mathbf{1}_{\{ s \le \tau \}}$ thích nghi, vì $\{ s \le \tau \}$ là phần bù của $\{ \tau < s \} \in \mathcal{F}_s$, và nó là giới hạn từng điểm của các quá trình thích nghi liên tục $1 - \min(1, n(s - \tau)^+)$. Vậy nó đo được lũy tiến theo @prop:qvs-continuous-progressive, phần 1, và nó bị chặn, nên nó thuộc $L^2(B^T)$. Tích phân của $1$ theo $B^T$ là $B^T$, vì @eq:itoi-elementary-integral với $H = \mathbf{1}_{(0, T]}$ cho điều đó và giá trị của $H$ tại $s = 0$ không ảnh hưởng gì. Theo phần 3 của @prop:itoi-stopping,
$$ \int_0^T \mathbf{1}_{[0, \tau]}(s) \, dB_s = (1 \cdot B^T)^\tau_T = B_{\tau \wedge T} = B_\tau . $$
Tích phân là giá trị tại $T$ của một martingale trong $\mathbb{H}^2$, nên $\mathbb{E} B_\tau = 0$, và @cor:itoi-isometry cho $\mathbb{E} B_\tau^2 = \mathbb{E} \int_0^T \mathbf{1}_{[0, \tau]}(s) \, ds = \mathbb{E} \tau$.
:::

::: solution exr:itoi-uniqueness
1. Với $X, N \in \mathbb{H}^2$, @eq:qvs-h2-bracket cho $X + N$ và cho $X - N$, cùng với đẳng thức phân cực, dẫn đến $\mathbb{E}[X_\infty N_\infty] = \mathbb{E} \langle X, N \rangle_\infty$. Với $X = H \cdot M$, @eq:itoi-characterization khi $t \to \infty$ cho $\langle X, N \rangle_\infty = \int_0^\infty H \, d\langle M, N \rangle$, nên $X$ thỏa mãn @eq:itoi-riesz. Cho $X'$ cũng thỏa mãn nó. Khi đó $\mathbb{E}[(X_\infty - X'_\infty) N_\infty] = 0$ với mọi $N \in \mathbb{H}^2$. Với $N = X - X'$, điều này cho $\lVert X - X' \rVert = 0$, nên $X = X'$, vì @eq:qvs-h2-norm là một chuẩn trên $\mathbb{H}^2$.
2. Cho $D$ trù mật trong $\mathbb{H}^2$, và cho $X$ thỏa mãn @eq:itoi-characterization với $N \in D$. Cho $N \in \mathbb{H}^2$, và lấy $N^j \in D$ với $N^j \to N$. Theo @prop:qvs-h2-bracket, $\mathbb{E} \langle N - N^j \rangle_\infty \le \lVert N - N^j \rVert^2 \to 0$. Theo @thm:qvs-kunita-watanabe và bất đẳng thức Cauchy-Schwarz, với mỗi $t$,
$$ \mathbb{E} \Bigl| \int_0^t H \, d\langle M, N - N^j \rangle \Bigr| \le \lVert H \rVert_{L^2(M)} (\mathbb{E} \langle N - N^j \rangle_\infty)^{1/2} \to 0 , $$
và tương tự $\mathbb{E} |\langle X, N - N^j \rangle_t| \le (\mathbb{E} \langle X \rangle_\infty)^{1/2} (\mathbb{E} \langle N - N^j \rangle_\infty)^{1/2} \to 0$. Vậy cả hai vế của @eq:itoi-characterization với $N^j$ dần tới các vế tương ứng với $N$ trong $L^1$, và chúng bằng nhau tại mỗi $t$ hầu chắc chắn. Cả hai vế đều liên tục theo $t$, nên chúng không phân biệt được. Cho $t \to \infty$ và lấy kỳ vọng, ta thấy $X$ thỏa mãn @eq:itoi-riesz với mọi $N \in \mathbb{H}^2$, nên $X = H \cdot M$ theo phần 1.
:::

::: solution exr:itoi-associativity
Đặt $X = H \cdot M$. Theo @eq:itoi-characterization với $N = X$ rồi với $N = M$, $\langle X \rangle = \int H \, d\langle M, X \rangle = \int H^2 \, d\langle M \rangle$. Vậy $\mathbb{E} \int K^2 \, d\langle X \rangle = \mathbb{E} \int K^2 H^2 \, d\langle M \rangle < \infty$, và $K \in L^2(X)$. Với $N \in \mathbb{H}^2$, đặc trưng ấy cho $K \cdot X$ rồi cho $X$ dẫn đến
$$ \langle K \cdot X, N \rangle_t = \int_0^t K_s \, d\langle X, N \rangle_s = \int_0^t K_s H_s \, d\langle M, N \rangle_s , $$
vì một tích phân Stieltjes theo $\int H \, dA$ bằng tích phân theo $A$ của tích hai hàm. Vậy $K \cdot X$ thỏa mãn đặc trưng của $(KH) \cdot M$. Tính duy nhất trong @thm:itoi-integral cho $K \cdot X = (KH) \cdot M$.
:::

::: solution exr:itoi-cube
Trên một phân hoạch của $[0, t]$, đẳng thức với $a = B(t_k)$ và $b = B(t_{k+1})$ cho
$$ B_t^3 = 3 \sum_k B(t_k)^2 \Delta_k + 3 \sum_k B(t_k) \Delta_k^2 + \sum_k \Delta_k^3 . $$
Khi đường kính dần tới $0$, tổng thứ nhất dần tới $3 \int_0^t B^2 \, dB$ theo xác suất, nhờ @prop:itoi-riemann. Tổng cuối có giá trị tuyệt đối không vượt quá $\max_k |\Delta_k| \sum_k \Delta_k^2$, và cận này dần tới $0 \cdot t = 0$ theo xác suất. Trong tổng ở giữa, đặt $h_k = t_{k+1} - t_k$. Các số hạng $B(t_k)(\Delta_k^2 - h_k)$ có trung bình $0$ khi biết $\mathcal{F}_{t_k}$, nên chúng trực giao, và
$$ \mathbb{E} \Bigl( \sum_k B(t_k)(\Delta_k^2 - h_k) \Bigr)^2 = \sum_k t_k \cdot 2 h_k^2 \le 2 t^2 \max_k h_k \to 0 . $$
Ngoài ra $\sum_k B(t_k) h_k \to \int_0^t B_s \, ds$ trên mọi quỹ đạo. Vậy
$$ \int_0^t B_s^2 \, dB_s = \frac{B_t^3}{3} - \int_0^t B_s \, ds . $$
Hiệu $\int_0^t B_s \, ds$ có phân phối chuẩn với trung bình $0$ và phương sai $t^3/3$, như trong @ex:itoi-wiener-pair với $t = 1$, nên nó không bằng $0$.
:::

::: solution exr:itoi-exp-variance
Hàm $e^s$ thuộc $L^2([0, 1])$, nên theo @prop:itoi-wiener-gaussian, tích phân có phân phối chuẩn với trung bình $0$ và phương sai $\int_0^1 e^{2s} \, ds = (e^2 - 1)/2 = 3.1945$.
:::

::: solution exr:itoi-sign
Ánh xạ $(s, \omega) \mapsto B_s(\omega)$ trên $[0, t] \times \Omega$ đo được đối với $\mathcal{B}([0, t]) \otimes \mathcal{F}_t$, vì $B$ liên tục và thích nghi (@prop:qvs-continuous-progressive). Hàm $\operatorname{sgn}$ là Borel, nên $\operatorname{sgn}(B)$ đo được lũy tiến. Bình phương của nó là $1$, nên chuẩn của nó trong $L^2(B^t)$ là $(\mathbb{E} \int_0^t 1 \, ds)^{1/2} = t^{1/2}$. Không gian $L^2(M)$ chỉ đòi hỏi một quá trình đo được lũy tiến có chuẩn hữu hạn, chứ không đòi hỏi tính liên tục. Phép đẳng cự cho $\mathbb{E} (\int_0^t \operatorname{sgn}(B_s) \, dB_s)^2 = t$.
:::

::: solution exr:itoi-strat-bb
Theo @def:itoi-stratonovich và @eq:itoi-bdb, $\int_0^t B \circ dB = (B_t^2 - t)/2 + \frac12 \langle B \rangle_t = B_t^2/2$. Với tích phân thứ hai, $B^2 = 2 \int B \, dB + t$ theo @eq:itoi-bdb, và $t$ có biến phân hữu hạn, nên phần 2 của @prop:itoi-stopping cho $\langle B^2, B \rangle_t = 2 \int_0^t B_s \, ds$. Với @exr:itoi-cube,
$$ \int_0^t B^2 \circ dB = \frac{B_t^3}{3} - \int_0^t B_s \, ds + \int_0^t B_s \, ds = \frac{B_t^3}{3} . $$
Đây là quy tắc của phép tính vi tích phân thông thường.
:::

::: solution exr:itoi-ou-covariance
Với $s \le t$, $X_s - e^{-s} x = \int_0^\infty f \, dB$ và $X_t - e^{-t} x = \int_0^\infty g \, dB$ với $f(r) = e^{-(s - r)} \mathbf{1}_{[0, s]}(r)$ và $g(r) = e^{-(t - r)} \mathbf{1}_{[0, t]}(r)$. Theo @eq:itoi-wiener-covariance,
$$ \operatorname{Cov}(X_s, X_t) = \int_0^s e^{-s - t + 2r} \, dr = e^{-s - t} \frac{e^{2s} - 1}{2} = \frac{e^{-(t - s)} (1 - e^{-2s})}{2} . $$
Với $t - s = h$ cố định, $e^{-2s} \to 0$ khi $s \to \infty$, nên hiệp phương sai dần tới $e^{-h}/2$. Đây là hiệp phương sai của quá trình dừng trong @def:gpr-ou với $\lambda = 1$ và $\sigma^2 = 1/2$.
:::

::: solution exr:itoi-stopping-elementary
Cho $H$ như trong @eq:itoi-elementary. Theo @eq:itoi-elementary-integral tại thời điểm $t \wedge \tau$,
$$ (H \cdot M)^\tau_t = \sum_k \xi_k (M_{t \wedge \tau \wedge t_{k+1}} - M_{t \wedge \tau \wedge t_k}) = \sum_k \xi_k (M^\tau_{t \wedge t_{k+1}} - M^\tau_{t \wedge t_k}) = (H \cdot M^\tau)_t , $$
vì $M^\tau_u = M_{u \wedge \tau}$ với mọi $u$.
:::

::: solution exr:itoi-dyadic-as
Đặt $Q_n = \sum_k \Delta_k^2$ trên phân hoạch nhị phân gồm $2^n$ đoạn. Theo @eq:itoi-left-identity, $L_n = B_1^2/2 - Q_n/2$, nên chỉ cần chứng minh $Q_n \to 1$ hầu chắc chắn. Các $\Delta_k^2$ độc lập, có trung bình $2^{-n}$ và phương sai $2 \cdot 4^{-n}$, nên $\mathbb{E} Q_n = 1$ và $\operatorname{Var} Q_n = 2^{1 - n}$. Theo bất đẳng thức Chebyshev, $\mathbb{P}(|Q_n - 1| > \varepsilon) \le 2^{1 - n}/\varepsilon^2$, và tổng theo $n$ hữu hạn. Theo bổ đề Borel-Cantelli, hầu chắc chắn $|Q_n - 1| \le \varepsilon$ với mọi $n$ đủ lớn. Lấy $\varepsilon = 1/m$ với $m = 1, 2, \dots$; giao đếm được của các biến cố này có xác suất $1$, và trên đó $Q_n \to 1$.
:::

::: solution exr:itoi-lambda-point
Đặt $h_k = t_{k+1} - t_k$, $s_k = t_k + \lambda h_k$, $a_k = B(s_k) - B(t_k)$ và $b_k = B(t_{k+1}) - B(s_k)$. Khi đó $\Delta_k = a_k + b_k$, và
$$ S_n = L_n + \sum_k a_k \Delta_k = L_n + \sum_k a_k^2 + \sum_k a_k b_k , $$
trong đó $L_n$ là tổng trái. Theo @eq:itoi-left-identity, $\mathbb{E}(L_n - (B_t^2 - t)/2)^2 = \frac14 \operatorname{Var} \sum_k \Delta_k^2 = \frac12 \sum_k h_k^2$, và đại lượng này dần tới $0$. Các $a_k^2$ độc lập, có trung bình $\lambda h_k$ và phương sai $2 \lambda^2 h_k^2$, nên $\mathbb{E}(\sum_k a_k^2 - \lambda t)^2 = 2 \lambda^2 \sum_k h_k^2 \to 0$. Các tích $a_k b_k$ có trung bình $0$, chúng trực giao, và $\mathbb{E}(\sum_k a_k b_k)^2 = \lambda (1 - \lambda) \sum_k h_k^2 \to 0$. Vì $\sum_k h_k^2 \le t \max_k h_k$, cả ba phần đều hội tụ trong $L^2$, và $S_n \to (B_t^2 - t)/2 + \lambda t$. Giá trị $\lambda = 0$ cho tích phân Itô, và $\lambda = 1/2$ cho $B_t^2/2$, tích phân Stratonovich của @exr:itoi-strat-bb.
:::

::: solution exr:itoi-random-interval
$\mathbf{1}_{(\sigma, \tau]} = \mathbf{1}_{[0, \tau]} - \mathbf{1}_{[0, \sigma]}$, vì $\sigma \le \tau$. Tích phân là tuyến tính, nên @exr:itoi-stopped-indicator cho $B_\tau - B_\sigma$. Theo @cor:itoi-isometry, $\mathbb{E}(B_\tau - B_\sigma)^2 = \mathbb{E} \int_0^T \mathbf{1}_{(\sigma, \tau]}(s) \, ds = \mathbb{E}(\tau - \sigma)$.
:::

::: solution exr:itoi-finite-variation-needed
Mỗi $T_n$ là một dạng tuyến tính trên không gian Banach $C[0, 1]$ với chuẩn supremum. Đặt $V_n = \sum_k |g(t_{k+1}) - g(t_k)|$. Khi đó $|T_n f| \le V_n \lVert f \rVert_\infty$, và hàm $f$ tuyến tính từng đoạn với $f(t_k) = \operatorname{sgn}(g(t_{k+1}) - g(t_k))$ và $f(1) = 1$ có $\lVert f \rVert_\infty = 1$ và $T_n f = V_n$, vì một hiệu bằng $0$ đóng góp $0$ vào cả hai. Vậy $\lVert T_n \rVert = V_n$.

Dãy $T_n f$ hội tụ, nên nó bị chặn với mỗi $f$. Theo nguyên lý bị chặn đều (@thm:omap-banach-steinhaus), $V = \sup_n V_n < \infty$. Bây giờ cho $0 = s_0 < s_1 < \dots < s_m = 1$ là một phân hoạch bất kỳ, và đặt $d_j^n = \lfloor 2^n s_j \rfloor 2^{-n}$. Với mỗi $n$, các $d_j^n$ là những điểm tăng dần của phân hoạch nhị phân thứ $n$, nên bất đẳng thức tam giác cho $\sum_j |g(d_{j+1}^n) - g(d_j^n)| \le V_n \le V$. Khi $n \to \infty$, $d_j^n \to s_j$, và $g$ liên tục, nên $\sum_j |g(s_{j+1}) - g(s_j)| \le V$. Vậy $g$ có biến phân hữu hạn, không vượt quá $V$.

Hầu hết mọi quỹ đạo Brown có biến phân vô hạn trên $[0, 1]$ (@prop:bpth-infinite-variation). Vậy với hầu hết mọi quỹ đạo, có một hàm liên tục $f$, phụ thuộc vào quỹ đạo, mà các tổng Stieltjes nhị phân của nó theo quỹ đạo đó phân kỳ.
:::

::: solution exr:itoi-three-sums-mc
Phép kiểm thử `TestThreeSumsSpread` của `examples/P6/itointegral` làm việc này. Nó sinh $1000$ quỹ đạo với $2000$ bước trên $[0, 1]$ từ hạt giống $19$, tính $L_n$, $M_n$ và $R_n$ bằng `Sums`, và ghi lại trung bình mẫu và độ lệch chuẩn mẫu của mỗi tổng. Kết quả ở bảng dưới đây; các độ lệch chuẩn chính xác là các căn bậc hai $((n - 1)/(2n))^{1/2}$, $((2n + 1)/(4n))^{1/2}$ và $((n + 3)/(2n))^{1/2}$, và các trung bình chính xác là $0$, $1/2$ và $1$.

| $n$ | tổng | trung bình | độ lệch chuẩn | chính xác |
| --- | --- | --- | --- | --- |
| $10$ | $L_n$ | $0.0118$ | $0.6308$ | $0.6708$ |
| $10$ | $M_n$ | $0.5154$ | $0.6927$ | $0.7246$ |
| $10$ | $R_n$ | $1.0101$ | $0.7759$ | $0.8062$ |
| $100$ | $L_n$ | $0.0101$ | $0.6630$ | $0.7036$ |
| $100$ | $M_n$ | $0.5133$ | $0.6705$ | $0.7089$ |
| $100$ | $R_n$ | $1.0118$ | $0.6822$ | $0.7176$ |
| $1000$ | $L_n$ | $0.0117$ | $0.6678$ | $0.7068$ |
| $1000$ | $M_n$ | $0.5122$ | $0.6694$ | $0.7073$ |
| $1000$ | $R_n$ | $1.0102$ | $0.6708$ | $0.7082$ |

Mọi trung bình đều cách giá trị chính xác không quá một sai số chuẩn $s/\sqrt{1000} \approx 0.02$. Các độ lệch chuẩn mẫu thấp hơn khoảng $4$ đến $6$ phần trăm trong cả chín hàng. Chúng sai về cùng một phía vì cùng $1000$ quỹ đạo được dùng cho mọi $n$. Độ lớn của sai số nằm trong phạm vi sai số lấy mẫu. Thật vậy, $(B_1^2 - 1)/2$ có đuôi phải dài, và một độ lệch chuẩn tính từ $1000$ mẫu như thế có sai số tương đối khoảng $6$ phần trăm. Cả ba độ phân tán đều dần tới $(1/2)^{1/2} = 0.7071$, độ lệch chuẩn của $(B_1^2 - 1)/2$. Các tổng khác nhau ở trung bình, cách nhau $\frac12$ và $1$, chứ không khác nhau ở độ phân tán.
:::

::: solution exr:itoi-discrete-ito
Ta chứng minh bằng quy nạp theo $n$. Với $n = 0$, cả hai vế bằng $0$. Ở bước quy nạp, cả hai tổng có thêm một số hạng, và đẳng thức $B_n (B_{n+1} - B_n) = (B_{n+1}^2 - B_n^2)/2 - (B_{n+1} - B_n)^2/2$ là một phép tính đại số.

```lean
import Mathlib

open Finset

example (B : ℕ → ℝ) (n : ℕ) :
    ∑ k ∈ range n, B k * (B (k + 1) - B k) =
      (B n ^ 2 - B 0 ^ 2) / 2 - ∑ k ∈ range n, (B (k + 1) - B k) ^ 2 / 2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ, ih]
    ring
```

Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
