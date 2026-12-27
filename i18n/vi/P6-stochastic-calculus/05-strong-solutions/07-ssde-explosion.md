---
title: Sự bùng nổ
source: content/P6-stochastic-calculus/05-strong-solutions/07-ssde-explosion.md
source_hash: "133211b6"
translator: agent
reviewed_by: ""
---

Điều kiện tăng trưởng trong @eq:ssde-lipschitz không thể bỏ được: ngay cả khi không có nhiễu, một nghiệm có thể tới vô cùng trong thời gian hữu hạn.

::: example ex:ssde-blowup (Một nghiệm bùng nổ)
Phương trình $x' = x^2$ với $x(0) = x_0 > 0$ có nghiệm $x(t) = x_0/(1 - x_0 t)$, vì $x' = x_0^2/(1 - x_0 t)^2 = x^2$. Nghiệm này dần tới $\infty$ khi $t \uparrow 1/x_0$, nên nghiệm bùng nổ tại thời điểm $1/x_0$. Độ trôi $x^2$ là Lipschitz trên các tập bị chặn; điều kiện tăng trưởng thì không đúng.
:::

Các hệ số như vậy là Lipschitz địa phương: với mỗi $N$ có một hằng số $K_N$ sao cho $\lvert b(x) - b(y) \rvert + \lvert \sigma(x) - \sigma(y) \rvert \le K_N \lvert x - y \rvert$ với $\lvert x \rvert, \lvert y \rvert \le N$. Trong mục này, $b$ và $\sigma$ không phụ thuộc vào $t$, và điểm xuất phát là một điểm cố định $x \in \mathbb{R}^d$.

::: proposition prop:ssde-local (Nghiệm cho tới lúc bùng nổ)
Cho $b$ và $\sigma$ là Lipschitz địa phương. Có các thời điểm dừng $\tau_N \uparrow \zeta$ và một quá trình liên tục và thích nghi $(X_t)_{t < \zeta}$ với $X_0 = x$ sao cho, với mọi $N > \lvert x \rvert$, $\tau_N = \inf \{ t < \zeta : \lvert X_t \rvert \ge N \}$ và
$$ X_{t \wedge \tau_N} = x + \int_0^{t \wedge \tau_N} b(X_s) \, ds + \int_0^{t \wedge \tau_N} \sigma(X_s) \, dB_s \quad \text{với mọi } t . $$
Trên biến cố $\{ \zeta < \infty \}$, $\sup_{t < \zeta} \lvert X_t \rvert = \infty$. Mọi quá trình khác có các tính chất này trùng với $X$ trên $[0, \tau_N]$ với mọi $N$.
:::

::: proof
Đặt $\pi_N(y) = y$ khi $\lvert y \rvert \le N$ và $\pi_N(y) = N y/\lvert y \rvert$ trong trường hợp còn lại; đây là phép chiếu xuyên tâm lên hình cầu đóng bán kính $N$. Nó là $1$-Lipschitz. Các hệ số $b \circ \pi_N$ và $\sigma \circ \pi_N$ là Lipschitz với hằng số $K_N$ và bị chặn, nên chúng thỏa mãn @eq:ssde-lipschitz. Cho $X^N$ là nghiệm của @thm:ssde-existence ứng với chúng, xuất phát từ $x$, và cho $\tau_N$ là thời điểm đầu tiên có $\lvert X^N_t \rvert \ge N$. Với $M > N$, các hệ số ứng với $M$ và ứng với $N$ trùng nhau trên hình cầu bán kính $N$. Vậy cho tới $\tau_N$, cả $X^M$ và $X^N$ đều giải phương trình được dừng với các hệ số ứng với $N$, và lập luận của Bước 3 trong @thm:ssde-existence cho thấy $X^M = X^N$ trên $[0, \tau_N]$. Nói riêng, thời điểm đầu tiên có $\lvert X^M \rvert \ge N$ là $\tau_N$, và $\tau_N \le \tau_M$. Đặt $\zeta = \lim_N \tau_N$, và $X = X^N$ trên $[0, \tau_N]$. Định nghĩa này nhất quán, và quá trình có các tính chất đã nêu. Trên $\{ \zeta < \infty \}$, $\lvert X_{\tau_N} \rvert = N$ và $\tau_N < \zeta$ với mọi $N$, nên $\sup_{t < \zeta} \lvert X_t \rvert = \infty$. Cũng Bước 3 đó cho tính duy nhất.
:::

Thời điểm $\zeta$ là thời điểm bùng nổ. Nếu $\zeta = \infty$ hầu chắc chắn, thì $X$ là nghiệm mạnh (@def:ssde-strong-solution). Có một tiêu chuẩn dùng toán tử mà công thức Itô gắn với phương trình. Với $a = \sigma \sigma^{\mathsf T}$ và $f \in C^2(\mathbb{R}^d)$, đặt
$$ \mathcal{L} f(x) = \frac12 \sum_{i, j} a_{ij}(x) \, \partial_{ij} f(x) + \sum_i b_i(x) \, \partial_i f(x) . $$ {#eq:ssde-generator}
Theo @thm:itof-ito và $d\langle X^i, X^j \rangle = a_{ij}(X) \, dt$, quá trình $f(X_t) - \int_0^t \mathcal{L} f(X_s) \, ds$ là một martingale địa phương liên tục.

::: theorem thm:ssde-khasminskii (Tiêu chuẩn Khasminskii)
Cho $b$ và $\sigma$ là Lipschitz địa phương, và cho $V \ge 0$ là một hàm trong $C^2(\mathbb{R}^d)$ với $v_N = \inf_{\lvert y \rvert = N} V(y) \to \infty$ khi $N \to \infty$ và
$$ \mathcal{L} V \le c V \quad \text{với một hằng số } c \ge 0 . $$
Khi đó $\mathbb{P}(\tau_N \le t) \le e^{ct} V(x)/v_N$ với mọi $t$ và $N > \lvert x \rvert$, và $\zeta = \infty$ hầu chắc chắn.
:::

::: proof
Áp dụng @cor:itof-time cho $f(s, y) = e^{-cs} V(y)$ và quá trình $X^N$ của chứng minh trên, được dừng tại $\tau_N$:
$$ e^{-c (t \wedge \tau_N)} V(X_{t \wedge \tau_N}) = V(x) + \int_0^{t \wedge \tau_N} e^{-cs} (\mathcal{L} V - c V)(X_s) \, ds + \int_0^{t \wedge \tau_N} e^{-cs} \nabla V(X_s)^{\mathsf T} \sigma(X_s) \, dB_s . $$
Trước $\tau_N$, quỹ đạo ở trong hình cầu bán kính $N$, và ở đó $\nabla V^{\mathsf T} \sigma$ bị chặn. Vậy tích phân cuối là một martingale với trung bình $0$ theo @cor:itoi-isometry, và tích phân ở giữa không lớn hơn $0$. Lấy trung bình, ta được $\mathbb{E} \, e^{-c (t \wedge \tau_N)} V(X_{t \wedge \tau_N}) \le V(x)$. Trên $\{ \tau_N \le t \}$, biến ở vế trái không nhỏ hơn $e^{-ct} v_N$, vì $\lvert X_{\tau_N} \rvert = N$, và ở những chỗ khác $V \ge 0$. Vậy $e^{-ct} v_N \, \mathbb{P}(\tau_N \le t) \le V(x)$. Cuối cùng, $\{ \zeta \le t \} \subseteq \{ \tau_N \le t \}$ với mọi $N$, và cận dần tới $0$ khi $N \to \infty$.
:::

Hàm $V$ là một hàm Lyapunov, và $\mathcal{L} V \le c V$ nói rằng $\mathbb{E} V(X_t)$ tăng không nhanh hơn $e^{ct}$. Nếu $\lvert b(x) \rvert + \lvert \sigma(x) \rvert \le K (1 + \lvert x \rvert)$, lấy $V(x) = 1 + \lvert x \rvert^2$. Khi đó $\mathcal{L} V = 2 x \cdot b(x) + \lvert \sigma(x) \rvert^2 \le 2K \lvert x \rvert (1 + \lvert x \rvert) + K^2 (1 + \lvert x \rvert)^2 \le c V$ với $c = 3K + 2K^2$, vì $2 \lvert x \rvert \le 1 + \lvert x \rvert^2$. Vậy các hệ số Lipschitz địa phương có tăng trưởng tuyến tính không bao giờ gây ra sự bùng nổ. Một độ trôi hướng vào trong có thể tăng nhanh: với cùng hàm $V$ đó, @exr:ssde-cubic cho thấy $dX = -X^3 \, dt + dB$ không bùng nổ. @fig:ssde-explosion cho thấy cả hai dáng điệu.

::: figure fig:ssde-explosion {fig=p6-ssde-explosion width=0.95}
(a) Năm quỹ đạo của lược đồ Euler-Maruyama cho $dX = X^2 \, dt + 0.5 \, dB$ xuất phát từ $1$ (nét mảnh), mỗi quỹ đạo được vẽ cho tới khi nó rời $[-5, 20]$, và nghiệm $1/(1 - t)$ của $x' = x^2$ xuất phát từ $1$ (nét đứt), nghiệm này bùng nổ tại $t = 1$. (b) Năm quỹ đạo của $dX = -X^3 \, dt + dB$ xuất phát từ $3$ trên $[0, 10]$. Độ trôi đưa chúng về đoạn $[-2, 2]$ trong một thời gian ngắn, và chúng ở lại gần đoạn đó.
:::

::: check chk:ssde-explosion
1. $x' = x^2$ có bùng nổ khi xuất phát từ $x_0 < 0$ không?
2. Với chuyển động Brown hình học $dX = X \, dt + X \, dB$ và $V(x) = 1 + x^2$, tính $\mathcal{L} V$ và tìm $c$ nhỏ nhất sao cho $\mathcal{L} V \le c V$.
:::
