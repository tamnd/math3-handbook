---
title: Tóm tắt
source: content/N4-ordinary-differential-equations/05-variable-coefficients/summary.md
source_hash: "7d8e30ae"
translator: agent
reviewed_by: ""
---

- Một hệ tuyến tính $\mathbf{x}' = A(t)\mathbf{x} + \mathbf{b}(t)$ với các hệ số liên tục trên một khoảng $J$ có đúng một nghiệm trên toàn bộ $J$ với mỗi giá trị ban đầu, với chặn @eq:lvar-bound (@thm:lvar-global). Không có bùng nổ bên trong $J$.
- Các nghiệm của hệ thuần nhất lập thành một không gian số chiều $n$, và việc lấy giá trị tại một thời điểm là một đẳng cấu lên $\mathbb{R}^n$ (@thm:lvar-dimension). Một cơ sở là một hệ nghiệm cơ bản, và ma trận nghiệm chính $\Phi(t, s) = X(t) X(s)^{-1}$ đưa trạng thái tại thời điểm $s$ tới trạng thái tại thời điểm $t$ (@def:lvar-fundamental-matrix, @prop:lvar-principal). Nói chung $\Phi(t, s) \ne \exp \int_s^t A$ (@ex:lvar-noncommuting).
- Định thức Wronski $W = \det X$ thỏa mãn công thức Abel $W(t) = W(s) \exp \int_s^t \operatorname{tr} A$ (@thm:lvar-abel). Với $y'' + py' + qy = 0$, nó có dạng $W = C e^{-\int p}$. Định thức Wronski của các nghiệm hoặc không bao giờ bằng không, hoặc luôn bằng không (@prop:lvar-wronskian-zero).
- Biến thiên hằng số cho nghiệm của hệ cưỡng bức dưới dạng $\mathbf{x}_p(t) = \int_{t_0}^t \Phi(t, s) \mathbf{b}(s) \, ds$ (@thm:lvar-variation). Với một phương trình cấp hai, đó là tích phân với nhân $G(t, s)$ của @eq:lvar-green.
- Một nghiệm không có không điểm cho một nghiệm thứ hai bằng phương pháp hạ bậc (@prop:lvar-reduction). Phương trình Euler-Cauchy $t^2 y'' + a t y' + b y = 0$ có các nghiệm $t^r$ với các nghiệm của $r(r - 1) + ar + b = 0$, kèm $\ln t$ với nghiệm kép và $\cos(\beta \ln t)$, $\sin(\beta \ln t)$ với nghiệm phức (@prop:lvar-euler-cauchy).
- Với một ma trận có chu kỳ $T$, ma trận đơn đạo $M = \Phi(T, 0)$ đẩy mỗi nghiệm đi một chu kỳ (@def:lvar-monodromy). Mọi ma trận khả nghịch đều có một lôgarit phức (@lem:lvar-log), và định lý Floquet viết $\Phi(t) = P(t) e^{tB}$ với $P$ có chu kỳ $T$ (@thm:lvar-floquet).
- Các trị riêng của $M$ là các nhân tử Floquet, với tích $\exp \int_0^T \operatorname{tr} A$ (@def:lvar-floquet-multiplier). Chúng quyết định tính ổn định như các trị riêng của $e^{TA}$ với một ma trận hằng (@prop:lvar-multiplier-stability), nhưng các trị riêng của các ma trận đóng băng $A(t)$ thì không (@ex:lvar-frozen).
- Với phương trình Hill $y'' + Q(t) y = 0$, các nghiệm bị chặn khi $|\operatorname{tr} M| < 2$ và có nghiệm tăng khi $|\operatorname{tr} M| > 2$ (@thm:lvar-hill). Biểu đồ ổn định của phương trình Mathieu có các lưỡi không ổn định tại $a = k^2$, giải thích cộng hưởng tham số và con lắc ngược ổn định (@fig:lvar-mathieu-chart).
