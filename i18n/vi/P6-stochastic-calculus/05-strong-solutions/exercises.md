---
title: Bài tập
source: content/P6-stochastic-calculus/05-strong-solutions/exercises.md
source_hash: "d9841dcb"
translator: agent
reviewed_by: ""
---

::: exercise exr:ssde-ou-solve {level=1}
Giải $dX_t = -X_t \, dt + dB_t$ xuất phát từ $X_0 = x$ bằng quy tắc tích cho $e^t X_t$, mà không dùng @prop:ssde-ou, và tìm $\mathbb{E} X_t$.
:::

::: exercise exr:ssde-gbm-median {level=1}
Với chuyển động Brown hình học @eq:ssde-gbm-solution xuất phát từ $S_0 = s$, chứng minh rằng trung vị của $S_t$ là $s e^{(\mu - \sigma^2/2) t}$, và rằng $\mathbb{P}(S_t > \mathbb{E} S_t) \to 0$ khi $t \to \infty$ với mọi $\sigma \ne 0$.
:::

::: exercise exr:ssde-ou-variance {level=1}
Với nghiệm của $dX_t = -\theta X_t \, dt + \sigma \, dB_t$ xuất phát từ $x$, tính $\operatorname{Cov}(X_s, X_t)$ với $s \le t$, và kiểm tra rằng nó dần tới $\frac{\sigma^2}{2\theta} e^{-\theta (t - s)}$ khi $s \to \infty$ và $t - s$ cố định.
:::

::: exercise exr:ssde-bridge-half {level=1}
Từ @eq:ssde-bridge và phép đẳng cự Itô, chứng minh rằng $\operatorname{Var} X_{1/2} = \frac14$, và so sánh với hiệp phương sai của @def:gpr-bridge.
:::

::: exercise exr:ssde-linear-gronwall {level=2}
Cho $X$ và $X'$ là hai nghiệm của $dX = (\alpha X + \beta) \, dt + \gamma X \, dB$ xuất phát từ cùng một $\xi$. Áp dụng công thức Itô cho $\Delta^2$ với $\Delta = X - X'$, dừng khi $\lvert \Delta \rvert$ đạt tới $N$, và chứng minh $X = X'$ bằng @lem:ssde-gronwall.
:::

::: exercise exr:ssde-picard-hermite {level=2}
Với $dX = X \, dB$ xuất phát từ $1$, tính các phần tử lặp Picard $X^1$ và $X^2$ của @thm:ssde-existence. Với các đa thức không-thời gian $H_k$ của @ex:itof-space-time, chứng minh rằng $\partial_x H_{k + 1} = (k + 1) H_k$ và $\int_0^t H_k(s, B_s) \, dB_s = H_{k + 1}(t, B_t)/(k + 1)$. Suy ra $X^n_t = \sum_{k \le n} H_k(t, B_t)/k!$, và xác định giới hạn.
:::

::: exercise exr:ssde-linear-noise {level=2}
Chứng minh rằng nghiệm của @eq:ssde-linear xuất phát từ $\xi$ là
$$ X_t = U_t \Big( \xi + (\beta - \gamma \delta) \int_0^t U_s^{-1} \, ds + \delta \int_0^t U_s^{-1} \, dB_s \Big) , $$
với $U$ như trong Mục 5.6. Số hạng $-\gamma \delta$ từ đâu mà có?
:::

::: exercise exr:ssde-cir-moments {level=2}
Cho $X \ge 0$ là một nghiệm của @eq:ssde-cir với điểm xuất phát $x$, và giả sử $\mathbb{E} \sup_{s \le t} X_s^2 < \infty$ với mọi $t$. Tìm $\mathbb{E} X_t$ và $\mathbb{E} X_t^2$, và các giới hạn khi $t \to \infty$.
:::

::: exercise exr:ssde-cubic {level=2}
Dùng $V(x) = 1 + x^2$, chứng minh rằng $dX = -X^3 \, dt + dB$ không bùng nổ, dù độ trôi của nó tăng nhanh hơn mọi hàm tuyến tính. $dX = X^3 \, dt + dB$ có thỏa mãn tiêu chuẩn đó không?
:::

::: exercise exr:ssde-flow-constant {level=2}
Tìm luồng của $dX = b \, dt + dB$ với một hằng số $b$, và của $dX = -X \, dt + dB$. Chứng minh rằng trong cả hai trường hợp, $x \mapsto X^x_t$ là một phép đồng phôi của $\mathbb{R}$ với mọi $t$ và mọi $\omega$.
:::

::: exercise exr:ssde-em-gbm-formula {level=2}
Với lược đồ Euler-Maruyama gồm $n$ bước có độ dài $h = T/n$ cho @eq:ssde-gbm-equation, chứng minh $S^h_T = S_0 \prod_k (1 + \mu h + \sigma \Delta B_k)$ và
$$ \mathbb{E} \lvert S_T - S^h_T \rvert^2 = S_0^2 \Big( e^{(2\mu + \sigma^2) T} - 2 e^{\mu T} \big( 1 + (\mu + \sigma^2) h \big)^n + \big( (1 + \mu h)^2 + \sigma^2 h \big)^n \Big) . $$
Suy ra rằng sai số là $S_0 \sigma^2 e^{(\mu + \sigma^2/2) T} \sqrt{T h/2} \, (1 + O(h))$.
:::

::: exercise exr:ssde-lamperti {level=2}
Cho $d = m = 1$, cho $\sigma > 0$ thuộc $C^1$, đặt $F(x) = \int_0^x dy/\sigma(y)$, và cho $X$ là một nghiệm của $dX = b(X) \, dt + \sigma(X) \, dB$. Chứng minh rằng $Y = F(X)$ giải một phương trình với hệ số khuếch tán $1$, và tìm độ trôi của nó. Với chuyển động Brown hình học, trong đó $\sigma(x) = \sigma x$ bằng không tại $0$, hãy thực hiện phép tính tương tự trên $(0, \infty)$ với $F(x) = (\log x)/\sigma$.
:::

::: exercise exr:ssde-cube {level=3}
Chứng minh rằng $X = 0$ và $X = B^3$ đều giải $dX = 3 X^{1/3} \, dt + 3 X^{2/3} \, dB$ xuất phát từ $0$, với các căn bậc ba thực. Giả thiết nào của @thm:ssde-yamada không đúng?
:::

::: exercise exr:ssde-cir-feller {level=3}
Cho $X$ là một nghiệm của @eq:ssde-cir với điểm xuất phát $x > 0$ và $\nu = 2\kappa\theta/\sigma^2 \ge 1$, và giả sử $X \ge 0$. Với $0 < a < x < b$, cho $T_a$ và $T_b$ là các thời điểm chạm $a$ và $b$. Chứng minh rằng $T_a \wedge T_b < \infty$ hầu chắc chắn, rằng $\mathbb{P}(T_a < T_b) = (s(b) - s(x))/(s(b) - s(a))$ với hàm $s$ của @ex:ssde-cir, và rằng $X$ không bao giờ đạt tới $0$.
:::

::: exercise exr:ssde-ou-markov {level=3}
Chứng minh tính Markov của quá trình Ornstein-Uhlenbeck trực tiếp từ @eq:ssde-ou: viết $X_{t + s}$ thành $e^{-\theta s} X_t$ cộng với một tích phân trên $[t, t + s]$, và tìm $P_s f(x)$ dưới dạng tường minh.
:::

::: exercise exr:ssde-holder-alpha {level=4}
Cho $\sigma(x) = \lvert x \rvert^\alpha$ với $0 < \alpha < 1$, và xét $dX = \sigma(X) \, dB$ xuất phát từ $0$.

1. Với $\alpha \ge \frac12$, chứng minh rằng $X = 0$ là nghiệm duy nhất.
2. Với $\alpha < \frac12$, cho $W$ là một chuyển động Brown xuất phát từ $0$, và đặt $A_t = \int_0^t \lvert W_s \rvert^{-2\alpha} \, ds$ và $X_t = W_{A^{-1}(t)}$. Chứng minh rằng $X$ giải phương trình ứng với chuyển động Brown $\beta = \int \lvert X \rvert^{-\alpha} \mathbf{1}_{X \ne 0} \, dX$, và kết luận rằng tính duy nhất theo quỹ đạo không đúng.
:::

::: exercise exr:ssde-em-gbm-mc {level=2 compute=true}
Với `GBMErrors` trong `examples/P6/sde`, ước lượng các sai số mạnh tại $T = 1$ của các lược đồ Euler-Maruyama và Milstein cho chuyển động Brown hình học với $\mu = 1$, $\sigma = 1$ và $S_0 = 1$. Dùng $h = 2^{-4}, \dots, 2^{-10}$, $4000$ quỹ đạo và hạt giống $6$. So sánh với `EulerGBMError`, và khớp đường thẳng để tìm các độ dốc.
:::

::: exercise exr:ssde-gronwall-lean {level=2 lean=true}
Cho $f : \mathbb{R} \to \mathbb{R}$ là một hàm khả vi thỏa mãn $\lvert f'(t) \rvert \le K \lvert f(t) \rvert$ với mọi $t$. Chứng minh trong Lean với Mathlib rằng $\lvert f(t) \rvert \le \lvert f(0) \rvert e^{K t}$ với $t \in [0, T]$, dùng `norm_le_gronwallBound_of_norm_deriv_right_le`.
:::

## Cùng trao đổi

- Một mô hình giá nói rằng trung bình tăng như $e^{\mu t}$, còn hầu hết mọi quỹ đạo dần tới $0$ khi $\mu < \frac12 \sigma^2$. Bạn sẽ báo điều nào trong hai điều đó cho một người giữ cổ phiếu trong ba mươi năm?
- Phép lặp Picard chứng minh sự tồn tại cho cả phương trình vi phân thường và phương trình vi phân ngẫu nhiên. Bước nào trong chứng minh của @thm:ssde-existence không có bước tương ứng trong trường hợp phương trình vi phân thường?
- Nhiễu $\sqrt{\lvert x \rvert}$ không gây hại trong @thm:ssde-yamada, còn độ trôi $\sqrt{\lvert x \rvert}$ phá vỡ tính duy nhất. Làm thế nào mà nhiễu lại có thể làm cho một bài toán dễ xử lý hơn?
- Dự án: với `EulerMaruyama` trong `examples/P6/sde`, mô phỏng phương trình Cox-Ingersoll-Ross với $\kappa = \theta = 1$ và $\sigma = 2$. Điều gì xảy ra khi một bước đi xuống dưới $0$, và bạn sẽ thay đổi lược đồ thế nào?
