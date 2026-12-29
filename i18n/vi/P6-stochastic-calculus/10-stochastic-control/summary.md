---
title: Tóm tắt
source: content/P6-stochastic-calculus/10-stochastic-control/summary.md
source_hash: "5c8c6e24"
translator: agent
reviewed_by: ""
---

- Với $r = 0.02$, $\mu = 0.08$, $\sigma = 0.2$ và hàm thỏa dụng $-1/y$, tỉ lệ cố định tốt nhất trong cổ phiếu là $\pi = 0.75$ ở mọi thời hạn (@ex:hjb-fraction).
- Một điều khiển là một quá trình đo được lũy tiến có giá trị trong $U$. Dưới @eq:hjb-lipschitz, mọi điều khiển bị chặn và mọi phản hồi Lipschitz đều cho một nghiệm mạnh duy nhất có mọi mômen (@def:hjb-controlled-diffusion, @prop:hjb-state). Hàm giá trị là $v = \inf_u J$ (@def:hjb-value-function).
- Nguyên lý quy hoạch động cắt một bài toán tại $t + h$ (@thm:hjb-dpp, chỉ phát biểu). Nếu $v$ thuộc $C^{1, 2}$, nguyên lý này và công thức Itô cho phương trình Hamilton-Jacobi-Bellman $\partial_t v + \inf_u (\mathcal{L}^u v + f) = 0$, $v(T) = g$ (@def:hjb-equation, @prop:hjb-derivation).
- Một nghiệm $w$ tăng trưởng đa thức không vượt quá bất kỳ chi phí nào, và một điều khiển Markov đạt cận dưới đúng là tối ưu, với giá trị $w$ (@thm:hjb-verification). Chứng minh không dùng nguyên lý quy hoạch động.
- Với bộ điều chỉnh $dX = (a X + b u) \, dt + \sigma \, dB$ có các chi phí $q x^2 + r u^2$ và $g_T x^2$, hàm giá trị là $p(t) x^2 + \sigma^2 \int_t^T p$ với phương trình Riccati $p' = -2 a p + b^2 p^2 / r - q$, và phản hồi $-(b/r) p(t) x$ không phụ thuộc vào $\sigma$ (@thm:hjb-lqr). Với suất chiết khấu $1$ và $a = 0$, $b = q = r = 1$, hàm giá trị là $0.618 x^2 + 0.618 \sigma^2$ (@ex:hjb-golden).
- Với hàm thỏa dụng $y^{1 - \gamma}/(1 - \gamma)$, tỉ lệ tối ưu là hằng số $\pi^* = (\mu - r)/(\gamma \sigma^2)$, và hàm giá trị là $e^{\lambda (T - t)} \Psi(x)$ (@thm:hjb-merton). Các số của mục mở đầu cho $\pi^* = 0.75$ và $\lambda = -0.0425$ (@ex:hjb-merton-value).
- Công thức Itô đúng cho các hàm $C^1$ thuộc $C^2$ từng khúc (@lem:hjb-ito-c1). Một nghiệm bị chặn của bất đẳng thức biến phân là hàm giá trị của bài toán dừng, và thời điểm thoát đầu tiên khỏi $\{w > g\}$ là tối ưu (@thm:hjb-stopping-verification).
- Quyền chọn bán vĩnh viễn với $r = 0.05$, $\sigma = 0.2$ và $K = 100$ được thực hiện tại $x^* = \gamma K/(1 + \gamma) = 71.43$ và có giá trị $12.32$ tại $100$ (@prop:hjb-perpetual-put, @ex:hjb-put). Việc dừng tại một mức khác $\ell \le x$ cho $(K - \ell)(x/\ell)^{-\gamma}$ (@exr:hjb-put-convex).
- Thời gian nhỏ nhất $1 - \lvert x \rvert$ để ra khỏi $(-1, 1)$ có một điểm gãy. Nó là một nghiệm nhớt của $\lvert v' \rvert - 1 = 0$, còn $\lvert x \rvert - 1$ thì không (@def:hjb-viscosity-solution, @ex:hjb-kink). Hàm giá trị là nghiệm nhớt bị chặn và liên tục đều duy nhất (@thm:hjb-value-viscosity, @thm:hjb-comparison, cả hai chỉ phát biểu).
- Khi không có nhiễu, với $b = u$ và $f = \frac12 \lvert u \rvert^2$, hàm giá trị là công thức Hopf-Lax. Khi có nhiễu $\sqrt{\varepsilon} \, dB$, phép biến đổi Cole-Hopf cho $v_\varepsilon$, hàm này dần tới giá trị Hopf-Lax khi $\varepsilon \to 0$ (@eq:hjb-cole-hopf, @ex:hjb-vanishing).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $U$ | tập điều khiển, một tập con đóng của $\mathbb{R}^k$ | @sec:hjb-controlled |
| $b(x, u)$, $\sigma(x, u)$ | độ trôi và ma trận khuếch tán của trạng thái có điều khiển | @sec:hjb-controlled |
| $f(x, u)$, $g(x)$ | chi phí tức thời và chi phí cuối | @sec:hjb-controlled |
| $X^{t, x, u}$ | trạng thái xuất phát từ $x$ tại thời điểm $t$ dưới điều khiển $u$ | @sec:hjb-controlled |
| $J(t, x; u)$ | chi phí trung bình $\mathbb{E} [\int_t^T f(X_s, u_s) \, ds + g(X_T)]$ | @sec:hjb-controlled |
| $v(t, x)$ | hàm giá trị $\inf_u J(t, x; u)$ | @sec:hjb-controlled |
| $\alpha$ | một điều khiển Markov, một phản hồi $u_s = \alpha(s, X_s)$ | @sec:hjb-controlled |
| $\mathcal{L}^u$ | toán tử sinh $b(x, u) \cdot \nabla + \frac12 \operatorname{tr}(\sigma \sigma^{\top}(x, u) D^2)$ | @sec:hjb-dpp |
| $H(x, p, A)$ | hàm Hamilton $\inf_u (b \cdot p + \frac12 \operatorname{tr}(\sigma \sigma^{\top} A) + f)$ | @sec:hjb-dpp |
| $p(t)$, $c(t)$ | nghiệm của phương trình Riccati và $c(t) = \sigma^2 \int_t^T p(s) \, ds$ | @sec:hjb-lqr |
| $\Psi(y)$ | hàm thỏa dụng $y^{1 - \gamma}/(1 - \gamma)$ | @sec:hjb-merton |
| $\gamma$ | hệ số ngại rủi ro tương đối trong Mục 10.6, và $2 r / \sigma^2$ trong Mục 10.7 | @sec:hjb-merton |
| $\pi$, $\pi^*$ | tỉ lệ tài sản trong cổ phiếu, và tỉ lệ tối ưu $(\mu - r)/(\gamma \sigma^2)$ | @sec:hjb-merton |
| $\lambda$ | tốc độ $(1 - \gamma)(r + (\mu - r)^2/(2 \gamma \sigma^2))$ trong hàm giá trị của Merton | @sec:hjb-merton |
| $V(x)$ | hàm giá trị của một bài toán dừng | @sec:hjb-stopping |
| $x^*$ | mức thực hiện $\gamma K/(1 + \gamma)$ của quyền chọn bán vĩnh viễn | @sec:hjb-stopping |
| $v_\varepsilon$ | hàm giá trị khi có nhiễu $\sqrt{\varepsilon} \, dB$, cho bởi phép biến đổi Cole-Hopf | @sec:hjb-link-hamilton-jacobi |
