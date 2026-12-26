---
title: Các martingale địa phương và semimartingale
source: content/P6-stochastic-calculus/02-ito-integral/05-itoi-local.md
source_hash: "ca32d0ab"
translator: agent
reviewed_by: ""
---

Chuyển động Brown không thuộc $\mathbb{H}^2$, và hàm dưới dấu tích phân của $\int_0^t e^{B_s^2} \, dB_s$ không thuộc $L^2(M)$ với bất kỳ $M = B^T$ nào có $T > 1/4$, vì $\mathbb{E} e^{2 B_s^2} = \infty$ với $s \ge 1/4$. Phép dừng bỏ được cả hai hạn chế. Mục này mở rộng tích phân cho các martingale địa phương liên tục và các semimartingale liên tục, và chứng minh rằng các tổng trái hội tụ tới nó.

Cho $M$ là một martingale địa phương liên tục với $M_0 = 0$, và cho $H$ là một quá trình đo được lũy tiến với
$$ \int_0^t H_s^2 \, d\langle M \rangle_s < \infty \quad \text{với mọi } t, \text{ hầu chắc chắn}. $$ {#eq:itoi-local-condition}
Đặt $T_n = \inf \{ t : |M_t| \ge n \text{ hoặc } \int_0^t H_s^2 \, d\langle M \rangle_s \ge n \}$. Đây là các thời điểm dừng, chúng tăng tới $\infty$ theo @eq:itoi-local-condition, $M^{T_n}$ là một martingale bị chặn (@prop:qvs-supermartingale), do đó thuộc $\mathbb{H}^2$, và $\lVert H \rVert_{L^2(M^{T_n})}^2 \le n$. Với $m > n$, @prop:itoi-stopping (3) cho $(H \cdot M^{T_m})^{T_n} = H \cdot M^{T_n}$. Vậy có một quá trình liên tục $H \cdot M$ duy nhất với
$$ (H \cdot M)^{T_n} = H \cdot M^{T_n} \quad \text{với mọi } n . $$ {#eq:itoi-localization}
Nó là một martingale địa phương liên tục thỏa mãn $\langle H \cdot M, N \rangle = \int H \, d\langle M, N \rangle$ với mọi martingale địa phương liên tục $N$, theo @eq:itoi-characterization sau khi dừng cả $N - N_0$ (biến phân bậc hai chéo không phụ thuộc vào $N_0$). Nó là quá trình duy nhất như vậy có giá trị ban đầu $0$, và các quy tắc của @prop:itoi-stopping đúng cho nó, nhờ phép dừng. Với $M \in \mathbb{H}^2$ và $H \in L^2(M)$, nó trùng với quá trình của @thm:itoi-integral. Một giá trị ban đầu $M_0 \neq 0$ không làm thay đổi tích phân: $H \cdot M = H \cdot (M - M_0)$.

Một quá trình đo được lũy tiến $H$ là bị chặn địa phương nếu $\sup_{s \le t} |H_s| < \infty$ với mọi $t$, hầu chắc chắn. Các quá trình thích nghi liên tục là bị chặn địa phương, và với chúng @eq:itoi-local-condition đúng với mọi $M$, vì $\int_0^t H^2 \, d\langle M \rangle \le \sup_{s \le t} H_s^2 \, \langle M \rangle_t$. Nhiều cuốn sách lại đòi hỏi có các thời điểm dừng $T_n \uparrow \infty$ sao cho $H \mathbf{1}_{(0, T_n]}$ bị chặn. Điều kiện đó kéo theo điều kiện ở đây, và các chứng minh dưới đây chỉ dùng @eq:itoi-local-condition, vốn đúng dưới cả hai điều kiện.

::: definition def:itoi-semimartingale-integral (Tích phân theo một semimartingale)
Cho $X = X_0 + M + A$ là một semimartingale liên tục (@def:qvs-semimartingale), và cho $H$ là một quá trình đo được lũy tiến, bị chặn địa phương. Tích phân của $H$ theo $X$ là
$$ (H \cdot X)_t = \int_0^t H_s \, dX_s = (H \cdot M)_t + \int_0^t H_s \, dA_s , $$ {#eq:itoi-semimartingale-integral}
trong đó tích phân cuối là tích phân Stieltjes trên từng quỹ đạo (@prop:qvs-stieltjes-pathwise), một quá trình thích nghi có biến phân hữu hạn theo @prop:qvs-continuous-progressive, phần 2.
:::

Theo @prop:qvs-unique-decomposition, các phần $M$ và $A$ là duy nhất, nên $H \cdot X$ được xác định tốt. Nó là một semimartingale liên tục với phần martingale $H \cdot M$ và phần có biến phân hữu hạn $\int H \, dA$. Tính kết hợp @eq:itoi-associativity đúng dưới dạng sau: $K \cdot (H \cdot X) = (KH) \cdot X$ với $H$ và $K$ bị chặn địa phương, theo trường hợp địa phương và cùng quy tắc đó cho các tích phân Stieltjes.

::: theorem thm:itoi-dominated (Hội tụ bị trội cho các tích phân ngẫu nhiên)
Cho $X$ là một semimartingale liên tục, và cho $H^n$ và $H$ là các quá trình đo được lũy tiến với $H^n_s(\omega) \to H_s(\omega)$ với mọi $s$ và $\omega$. Nếu $|H^n| \le K$ với mọi $n$, trong đó $K$ đo được lũy tiến và bị chặn địa phương, thì với mọi $t$
$$ \sup_{s \le t} |(H^n \cdot X)_s - (H \cdot X)_s| \to 0 \quad \text{theo xác suất}. $$
:::

::: proof
Viết $X = X_0 + M + A$ và đặt $D^n = H^n - H$, nên $|D^n| \le 2K$ và $D^n \to 0$. Với phần $A$, $\sup_{s \le t} |\int_0^s D^n \, dA| \le \int_0^t |D^n| \, d|A|$, và vế phải dần tới $0$ với hầu hết $\omega$ theo định lý hội tụ bị trội (@thm:mct-dominated) cho độ đo hữu hạn $d|A|$ trên $[0, t]$ và cận $2 \sup_{s \le t} K_s$.

Với phần $M$, đặt $T_p = \inf \{ s : |M_s| \ge p \text{ hoặc } \int_0^s K_r^2 \, d\langle M \rangle_r \ge p \}$. Khi đó $M^{T_p} \in \mathbb{H}^2$, và theo @eq:itoi-localization, bất đẳng thức Doob (@prop:ctm-doob) và phép đẳng cự,
$$ \mathbb{E} \sup_{s \le t} |(D^n \cdot M)_{s \wedge T_p}|^2 \le 4 \, \mathbb{E} \int_0^{t \wedge T_p} (D^n_s)^2 \, d\langle M \rangle_s . $$
Hàm dưới dấu tích phân ở vế phải dần tới $0$ và không vượt quá $4 K^2$, và $\mathbb{E} \int_0^{T_p} 4 K^2 \, d\langle M \rangle \le 4p$, nên vế phải dần tới $0$ theo định lý hội tụ bị trội cho độ đo $\mu_M$. Do đó với $\varepsilon > 0$
$$ \limsup_n \mathbb{P}\Bigl( \sup_{s \le t} |(D^n \cdot M)_s| > \varepsilon \Bigr) \le \mathbb{P}(T_p < t) , $$
và $\mathbb{P}(T_p < t) \to 0$ khi $p \to \infty$.
:::

::: proposition prop:itoi-riemann (Các tổng trái hội tụ)
Cho $X$ là một semimartingale liên tục và $H$ là một quá trình thích nghi liên tục. Với các phân hoạch $0 = t_0 < \dots < t_n = t$ của $[0, t]$ có đường kính dần tới $0$,
$$ \sup_{s \le t} \Bigl| \sum_{k=0}^{n-1} H_{t_k} (X_{t_{k+1} \wedge s} - X_{t_k \wedge s}) - \int_0^s H_r \, dX_r \Bigr| \to 0 \quad \text{theo xác suất}. $$
:::

::: proof
Đặt $H^n = \sum_k H_{t_k} \mathbf{1}_{(t_k, t_{k+1}]}$ trên $(0, t]$ và $H^n = H$ ở những chỗ khác. Do tính liên tục của $H$, $H^n \to H$ tại mọi điểm, và $|H^n_s| \le K_s = \sup_{r \le s} |H_r|$, một quá trình thích nghi liên tục. Vậy @thm:itoi-dominated cho $H^n \cdot X \to H \cdot X$ đều trên $[0, t]$ theo xác suất, và còn phải chứng minh rằng $(H^n \cdot X)_s$ là tổng trong phát biểu với $s \le t$. Với phần $A$, đây là tích phân Stieltjes của một hàm bậc thang. Với phần $M$, đặt $\rho_p = \inf \{ r : |H_r| \ge p \}$, và đặt $E = \sum_k \xi_k \mathbf{1}_{(t_k, t_{k+1}]}$ với $\xi_k = H_{t_k} \mathbf{1}_{\{\rho_p > t_k\}}$. Đây là một quá trình sơ cấp, vì $|\xi_k| \le p$ và $\xi_k$ là $\mathcal{F}_{t_k}$-đo được. Trên $(0, t]$, $H^n \mathbf{1}_{[0, \rho_p]} = E \mathbf{1}_{[0, \rho_p]}$, vì $s \in (t_k, t_{k+1}]$ và $s \le \rho_p$ cho $\rho_p > t_k$. Hai vế khác nhau nhiều nhất là tại $s = 0$, nơi có $\mu_M$-độ đo $0$. Vậy @prop:itoi-stopping (3) với $\tau = t \wedge \rho_p$, dưới dạng địa phương của @eq:itoi-localization, cho
$$ (H^n \cdot M)^\tau = (H^n \mathbf{1}_{[0, \tau]}) \cdot M = (E \mathbf{1}_{[0, \tau]}) \cdot M = (E \cdot M)^\tau . $$
Theo @cor:itoi-isometry, $E \cdot M$ là tổng @eq:itoi-elementary-integral. Trên biến cố $\{\rho_p > t\}$, $\tau = t$ và $\xi_k = H_{t_k}$ với mọi $k$, nên $H^n \cdot M$ bằng tổng trong phát biểu trên $[0, t]$. Các biến cố này tăng tới $\Omega$ khi $p \to \infty$.
:::

Sự hội tụ ở đây là theo xác suất. Dọc theo các phân hoạch nhị phân của $[0, 1]$, các tổng trái của $\int B \, dB$ hội tụ hầu chắc chắn (@ex:bpth-stieltjes và @exr:itoi-dyadic-as), nhưng với các phân hoạch tổng quát có đường kính dần tới $0$ thì chúng không nhất thiết như vậy. @fig:itoi-riemann-error cho thấy tốc độ hội tụ theo trung bình bình phương.

::: figure fig:itoi-riemann-error {fig=p6-itoi-riemann-error width=0.62}
Sai số bình phương trung bình của tổng trái cho $\int_0^1 B \, dB$ với $n$ bước bằng nhau, từ $20000$ quỹ đạo cho mỗi $n$ (các chấm), và giá trị chính xác $1/(2n)$ (đường thẳng), trên các trục logarit.
:::

::: example ex:itoi-bdb (Tích phân của $B$ theo $B$)
Theo @prop:itoi-riemann với các tổng trái, và đẳng thức @eq:itoi-left-identity của Mục 2.1, ta có
$$ \int_0^t B_s \, dB_s = \frac{B_t^2 - t}{2} . $$ {#eq:itoi-bdb}
Sai số của tổng trái với $n$ bước bằng nhau là $(t - \sum_k \Delta_k^2)/2$, có trung bình bình phương $\frac14 \cdot n \cdot 2 (t/n)^2 = t^2/(2n)$, vì các $\Delta_k^2$ độc lập, có phương sai $2 (t/n)^2$.
:::

Cũng phép tính ấy dùng được cho mọi semimartingale liên tục $X = X_0 + M + A$. Đẳng thức @eq:itoi-left-identity đúng với $X$ thay cho $B$ và $X_t^2 - X_0^2$ thay cho $B_t^2$. Các tổng trái dần tới $\int_0^t X \, dX$ theo @prop:itoi-riemann, và các tổng bình phương số gia dần tới $\langle X \rangle_t = \langle M \rangle_t$ theo xác suất, nhờ @thm:qvs-semimartingale-bracket. Vậy
$$ X_t^2 = X_0^2 + 2 \int_0^t X_s \, dX_s + \langle X \rangle_t . $$ {#eq:itoi-square}
Với chuyển động Brown có độ trôi $X_t = B_t + \mu t$, điều này cho $\int_0^t X \, dX = (X_t^2 - t)/2$, cùng số hạng hiệu chỉnh như với $B$. Với $X$ có biến phân hữu hạn, $\langle X \rangle = 0$, và @eq:itoi-square là quy tắc $d(X^2) = 2 X \, dX$ của phép tính vi tích phân thông thường. Với một martingale địa phương liên tục $M$ có $M_0 = 0$, nó cho thấy $M^2 - \langle M \rangle = 2 \int M \, dM$, một martingale địa phương, đúng như @thm:qvs-bracket đòi hỏi. Chương 3 mở rộng @eq:itoi-square từ $x^2$ sang mọi hàm thuộc $C^2$, và kết quả là công thức Itô.

::: check chk:itoi-local
1. $\int_0^t e^{B_s^2} \, dB_s$ có được định nghĩa như một martingale địa phương với mọi $t$ không?
2. Viết $\int_0^t s \, dX_s$ với $X_t = B_t + 3t$ thành tổng của một martingale và một quá trình có biến phân hữu hạn.
:::
