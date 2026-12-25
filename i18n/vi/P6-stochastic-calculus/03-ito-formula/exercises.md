---
title: Bài tập
source: content/P6-stochastic-calculus/03-ito-formula/exercises.md
source_hash: "5bce4624"
translator: agent
reviewed_by: ""
---

::: exercise exr:itof-cube {level=1}
Viết $B_t^3$ bằng công thức Itô, với một chuyển động Brown $B$ trong $\mathbb{R}$ xuất phát từ $0$. Suy ra $B_t^3 - 3 \int_0^t B_s \, ds$ là một martingale địa phương liên tục, và so sánh với hiệu tìm được trong @exr:itoi-cube.
:::

::: exercise exr:itof-tb {level=1}
Viết $t B_t$ bằng quy tắc tích @eq:itof-product, và suy ra $\int_0^t s \, dB_s = t B_t - \int_0^t B_s \, ds$, đẳng thức của @exr:itoi-parts.
:::

::: exercise exr:itof-exp-b {level=1}
Viết $e^{B_t}$ bằng công thức Itô. Chứng minh rằng $e^{B_t - t/2}$ là một martingale địa phương liên tục, một lần bằng @cor:itof-time và một lần bằng quy tắc tích áp dụng cho $e^{B_t}$ và $e^{-t/2}$.
:::

::: exercise exr:itof-independent {level=1}
Cho $(B^1, B^2)$ là một chuyển động Brown trong $\mathbb{R}^2$ xuất phát từ $0$. Chứng minh rằng $B^1_t B^2_t = \int_0^t B^1_s \, dB^2_s + \int_0^t B^2_s \, dB^1_s$, không có số hạng móc, và chứng minh $\mathbb{E} (B^1_t B^2_t)^2 = t^2$ theo hai cách: từ tính độc lập của $B^1_t$ và $B^2_t$, và từ phép đẳng cự.
:::

::: exercise exr:itof-heat-exp {level=2}
Cho $g(t, x) = \exp(\theta x - \theta^2 t/2)$.

1. Chứng minh rằng $g$ là nghiệm của phương trình truyền nhiệt ngược @eq:itof-backward-heat, và suy ra từ @prop:itof-heat rằng $\mathcal{E}(\theta B)$ là một martingale địa phương liên tục.
2. Chứng minh rằng $f(t, x) = \cos(\theta x) \, e^{\theta^2 t/2}$ cũng là nghiệm của @eq:itof-backward-heat, và $f(t, B_t)$ là một martingale. Suy ra $\mathbb{E} \cos(\theta B_t) = e^{-\theta^2 t/2}$ với $B_0 = 0$, tức hàm đặc trưng của $B_t$.
:::

::: exercise exr:itof-hermite-four {level=2}
Cho $H_4(t, x) = x^4 - 6t x^2 + 3t^2$.

1. Kiểm tra rằng $H_4$ là nghiệm của @eq:itof-backward-heat, và viết $H_4(t, B_t) = \int_0^t (4 B_s^3 - 12 s B_s) \, dB_s$ với $B_0 = 0$.
2. Dùng @prop:itof-moments, chứng minh rằng bốn đa thức không-thời gian $H_n(t, B_t)$, $n = 1, \dots, 4$, là các martingale, và $\mathbb{E} H_4(t, B_t)^2 = 24 t^4$.
:::

::: exercise exr:itof-even-moments {level=2}
Chứng minh $\mathbb{E} B_t^{2k} = (2k - 1)!! \, t^k$ theo cách thứ hai: khai triển cả hai vế của $\mathbb{E} e^{\theta B_t} = e^{\theta^2 t/2}$, từ @prop:itof-moments (2), theo các lũy thừa của $\theta$, và giải thích vì sao có thể đổi thứ tự lấy trung bình và lấy tổng.
:::

::: exercise exr:itof-exp-bounded {level=2}
Cho $H$ đo được lũy tiến với $\lvert H \rvert \le c$, trong đó $c$ là một hằng số, và cho $Z = \mathcal{E}(H \cdot B)$ với một chuyển động Brown $B$ trong $\mathbb{R}$.

1. Chứng minh rằng $Z_t^2 \le e^{c^2 t} \, \mathcal{E}(2 H \cdot B)_t$, và suy ra $\mathbb{E} Z_t^2 \le e^{c^2 t}$.
2. Suy ra $Z = 1 + \int Z H \, dB$ là một martingale.
:::

::: exercise exr:itof-squared-bessel {level=2}
Cho $R$ là một quá trình Bessel có số chiều $d \ge 2$, xuất phát từ $r > 0$, tức là $dR = dW + \frac{d - 1}{2R} \, dt$ với $\langle W \rangle_t = t$. Dùng công thức Itô, rút ra @eq:itof-squared-bessel cho $Z = R^2$ từ phương trình này, mà không quay lại $B$.
:::

::: exercise exr:itof-bessel-mean {level=2}
Cho $B$ là một chuyển động Brown trong $\mathbb{R}^d$ xuất phát từ $x$, và $R = \lvert B \rvert$. Chứng minh rằng $R_t^2 - dt$ là một martingale địa phương liên tục, và nó là một martingale. Suy ra $\mathbb{E} R_t^2 = \lvert x \rvert^2 + dt$, và so sánh với $\mathbb{E} R_1^2 = 4.0277$, với sai số chuẩn $0.0504$, giá trị mà phép thử `TestBesselMean` của `examples/P6/itoformula` tìm được với $d = 3$ và $\lvert x \rvert = 1$.
:::

::: exercise exr:itof-annulus-rd {level=2}
Viết rõ @eq:itof-annulus với $d = 2$ và với $d \ge 3$. Cho $b \to \infty$ và tìm xác suất để $B$ xuất phát từ $x$ có lúc đạt tới mặt cầu bán kính $a < \lvert x \rvert$. So sánh với @prop:ctm-recurrence, và cho giá trị khi $d = 3$, $a = 1/2$ và $\lvert x \rvert = 1$.
:::

::: exercise exr:itof-log {level=2}
Cho $B$ là một chuyển động Brown trong $\mathbb{R}^2$ xuất phát từ $x \ne 0$. Chứng minh rằng $\ln \lvert B_t \rvert$ là một martingale địa phương liên tục. Chứng minh rằng $\mathbb{E} \ln \lvert B_t \rvert - \frac12 \ln t \to \mathbb{E} \ln \lvert Z \rvert$ khi $t \to \infty$, với $Z$ là một vectơ chuẩn tắc trong $\mathbb{R}^2$, và kết luận rằng $\ln \lvert B \rvert$ không phải là martingale.
:::

::: exercise exr:itof-inverse-l2 {level=3}
Cho $B$ là một chuyển động Brown trong $\mathbb{R}^3$ xuất phát từ $x$ với $\lvert x \rvert = 1$, và $N = 1/\lvert B \rvert$. Chứng minh rằng $\sup_{t \ge 0} \mathbb{E} N_t^2 < \infty$, nên $N$ khả tích đều. Vì $N$ không phải là martingale theo @prop:itof-inverse-strict, một martingale địa phương liên tục khả tích đều không nhất thiết là martingale.
:::

::: exercise exr:itof-exp-sup {level=3}
Cho $B$ là một chuyển động Brown trong $\mathbb{R}$ xuất phát từ $0$, và $Z = \mathcal{E}(B)$. Chứng minh rằng $Z_t \to 0$ hầu chắc chắn khi $t \to \infty$, và $\mathbb{P}(\sup_{t \ge 0} Z_t \ge a) = 1/a$ với $a \ge 1$. Dùng thời điểm $T_a$ mà $Z$ đạt tới $a$ lần đầu và martingale bị chặn $Z^{T_a}$.
:::

::: exercise exr:itof-taylor {level=3}
Cho $f \in C^2(\mathbb{R})$ với $f''$ bị chặn, và cho $B$ là một chuyển động Brown trong $\mathbb{R}$. Chứng minh @eq:itof-one từ công thức Taylor dọc theo các phân hoạch của $[0, t]$ có đường kính dần tới $0$. Các tổng bậc nhất hội tụ theo @prop:itoi-riemann. Trong các tổng bậc hai, thay $(\Delta B)^2$ bằng $\Delta t$ gây ra một sai số dần tới $0$ trong $L^2$. Phần dư được kiểm soát bằng môđun liên tục của $f''$ trên miền giá trị của quỹ đạo.
:::

::: exercise exr:itof-c1 {level=4}
Cho $f \in C^1(\mathbb{R})$ có đạo hàm $f'$ liên tục tuyệt đối, mà đạo hàm $f''$ của hàm này, xác định hầu khắp nơi, bị chặn. Chứng minh rằng @eq:itof-one đúng với một chuyển động Brown $B$ trong $\mathbb{R}$, với bất kỳ phiên bản nào của $f''$. Áp dụng cho $f(x) = x \lvert x \rvert / 2$.
:::

::: exercise exr:itof-moments-mc {level=2 compute=true}
Ước lượng $\mathbb{E} B_1^4$ và $\mathbb{E} B_1^6$ từ $n = 10^3$, $10^4$, $10^5$ và $10^6$ biến chuẩn tắc, kèm sai số chuẩn. So sánh các sai số chuẩn với các giá trị $\sqrt{96/n}$ và $\sqrt{10170/n}$ mà @prop:itof-moments dự đoán, và so sánh các trung bình với $3$ và $15$.
:::

::: exercise exr:itof-discrete-product {level=2 lean=true}
Với các dãy số thực $x_0, x_1, \dots$ và $y_0, y_1, \dots$, hãy chứng minh trong Lean, dùng Mathlib, quy tắc tích rời rạc
$$ x_n y_n - x_0 y_0 = \sum_{k < n} \bigl( x_k (y_{k+1} - y_k) + y_k (x_{k+1} - x_k) + (x_{k+1} - x_k)(y_{k+1} - y_k) \bigr) . $$
:::

## Cùng trao đổi

- Quy tắc $(dB)^2 = dt$ thường là điều đầu tiên mà một sinh viên tài chính học về công thức Itô. Ta mất gì nếu đọc nó như một khẳng định về một số gia, chứ không phải về các tổng của nhiều số gia?
- Một cổ phiếu có giá theo $\mathcal{E}(\sigma B)$ có trung bình $1$ tại mọi thời điểm, nhưng hầu hết mọi quỹ đạo dần tới $0$. Bạn sẽ giải thích điều này thế nào cho một người giữ cổ phiếu đó trong thời gian dài?
- Chuyển động Brown trong mặt phẳng không bao giờ chạm một điểm cho trước, nhưng nó đến gần điểm đó tùy ý. Hàm nào của @sec:itof-bessel cho thấy mỗi sự kiện này?
- Dự án: với `BesselPath` của `examples/P6/itoformula`, ước lượng $\mathbb{E} R_t^{-1}$ cho quá trình Bessel $3$ chiều xuất phát từ $1$ tại vài thời điểm, và so sánh với công thức của trung bình của $1/\lvert B_t \rvert$ trong @eq:qvs-inverse-norm-mean.
