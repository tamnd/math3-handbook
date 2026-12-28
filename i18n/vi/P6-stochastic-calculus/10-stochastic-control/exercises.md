---
title: Bài tập
source: content/P6-stochastic-calculus/10-stochastic-control/exercises.md
source_hash: "95e22795"
translator: agent
reviewed_by: ""
---

::: exercise exr:hjb-merton-number {level=1}
Với $\mu = 0.1$, $r = 0.03$, $\sigma = 0.25$ và $\gamma = 3$, tìm tỉ lệ tối ưu $\pi^*$ và tốc độ $\lambda$ của @thm:hjb-merton. $\pi^*$ lớn hơn hay nhỏ hơn tỉ lệ $0.75$ của @ex:hjb-fraction, và vì sao?
:::

::: exercise exr:hjb-write-equation {level=1}
Viết @eq:hjb-hjb cho $dX = u \, dt + dB$ với chi phí $\mathbb{E} \int_t^T (X_s^2 + u_s^2) \, ds$, tìm giá trị $u$ đạt cực tiểu, biểu diễn qua $\partial_x w$, và dùng @thm:hjb-lqr để tìm $v$ và phản hồi tối ưu.
:::

::: exercise exr:hjb-put-level {level=1}
Tìm mức thực hiện $x^*$ và giá trị $V(100)$ của quyền chọn bán kiểu Mỹ vĩnh viễn với $r = 0.03$, $\sigma = 0.3$ và $K = 100$.
:::

::: exercise exr:hjb-smooth-fit {level=1}
Với hàm $w$ của @prop:hjb-perpetual-put, tính $w''(x^*-)$ và $w''(x^*+)$, và chứng minh rằng $w$ không thuộc $C^2$. Sau đó chứng minh rằng với một mức $\ell \ne x^*$ trong $(0, K)$, hàm bằng $K - x$ trên $(0, \ell]$ và bằng $(K - \ell)(x/\ell)^{-\gamma}$ trên $(\ell, \infty)$ không thuộc $C^1$ tại $\ell$.
:::

::: exercise exr:hjb-finite-regulator {level=2}
Cho $dX = u \, dt + dB$ trên $[t, T]$ với chi phí $J(t, x; u) = \mathbb{E}\big[ \int_t^T u_s^2 \, ds + X_T^2 \big]$, và cho $p(s) = 1/(1 + T - s)$. Không dùng @thm:hjb-verification, hãy áp dụng công thức Itô cho $p(s) X_s^2 + \log(1 + T - s)$ để chứng minh rằng $J(t, x; u) = p(t) x^2 + \log(1 + T - t) + \mathbb{E} \int_t^T (u_s + p(s) X_s)^2 \, ds$ với mọi điều khiển chấp nhận được và có chi phí hữu hạn. Từ đó suy ra hàm giá trị và phản hồi tối ưu.
:::

::: exercise exr:hjb-sigma {level=2}
Trong @thm:hjb-lqr, chứng minh rằng phản hồi tối ưu là như nhau với mọi $\sigma$, và rằng với phản hồi này, chi phí từ $(t, x)$ khi có nhiễu $\sigma$ lớn hơn chi phí khi $\sigma = 0$ đúng một lượng $\sigma^2 \int_t^T p(s) \, ds$. Giải thích vì sao người điều khiển không thể giảm phần chi phí thêm này.
:::

::: exercise exr:hjb-log-utility {level=2}
Trong bài toán Merton, thay $\Psi$ bằng $\log y$. Chứng minh trực tiếp từ công thức của tài sản rằng $\mathbb{E} \log X_T = \log x + \mathbb{E} \int_t^T G_1(\pi_s) \, ds$ với $G_1(\pi) = r + \pi (\mu - r) - \frac12 \pi^2 \sigma^2$. Từ đó suy ra rằng tỉ lệ tối ưu là $(\mu - r)/\sigma^2$, giới hạn của $\pi^*$ khi $\gamma \to 1$, và tìm hàm giá trị.
:::

::: exercise exr:hjb-consumption {level=2}
Một nhà đầu tư có tài sản $X$ tiêu dùng với tốc độ $c_s > 0$ và giữ tỉ lệ $\pi_s$ trong cổ phiếu, nên $dX = (X (r + \pi (\mu - r)) - c) \, ds + X \pi \sigma \, dB$. Người đó tìm giá trị lớn nhất của $\mathbb{E} \int_0^\infty e^{-\rho s} \log c_s \, ds$ với $\rho > 0$. Viết phương trình $\rho w = \sup_{c, \pi} (\log c + \mathcal{L}^{c, \pi} w)$ cho một hàm $w(x)$, thử $w = A \log x + B$, và tìm $A$, $B$ cùng quy tắc ứng viên. Chứng minh rằng người đó tiêu dùng một tỉ lệ cố định $\rho$ tài sản của mình trong mỗi đơn vị thời gian, bất kể thị trường ra sao.
:::

::: exercise exr:hjb-perpetual-call {level=2}
Cho $dX = r X \, dt + \sigma X \, dB$ với $r > 0$, và cho $g(x) = (x - K)^+$ với $K > 0$. Chứng minh rằng giá trị $V(x) = \sup_\tau \mathbb{E}[e^{-r\tau} g(X^x_\tau) \mathbf{1}_{\tau < \infty}]$, tức là công thức @eq:hjb-stopping-value dùng cho hàm $g$ không bị chặn này, là $V(x) = x$, và không có thời điểm dừng nào đạt giá trị đó. Vì sao @thm:hjb-stopping-verification không áp dụng được?
:::

::: exercise exr:hjb-zigzag {level=2}
Cho $z(x) = \frac12 - \big\lvert \lvert x \rvert - \frac12 \big\rvert$ trên $(-1, 1)$. Chứng minh rằng $z$ thỏa mãn $\lvert z' \rvert - 1 = 0$ trừ tại ba điểm và triệt tiêu tại $\pm 1$, nhưng không phải là một nghiệm nhớt. Sau đó chứng minh rằng trong các hàm liên tục trên $[-1, 1]$, tuyến tính từng khúc với hữu hạn điểm gãy, có các độ dốc $\pm 1$ và triệt tiêu tại $\pm 1$, chỉ có $1 - \lvert x \rvert$ là một nghiệm nhớt.
:::

::: exercise exr:hjb-classical {level=2}
Chứng minh rằng một nghiệm nhớt $w \in C^2(O)$ của $F = 0$ là một nghiệm cổ điển. Với các hàm thử thuộc $C^{1, 2}$ như trong Mục 10.8, chứng minh điều tương tự cho một nghiệm nhớt $w \in C^{1, 2}((0, T) \times \mathbb{R}^n)$ của @eq:hjb-hjb-viscosity.
:::

::: exercise exr:hjb-cole-hopf {level=2}
Cho $v$ là một hàm trơn, $\varepsilon > 0$ và $\psi = e^{-v/\varepsilon}$. Chứng minh rằng $\partial_s v + \frac{\varepsilon}{2} \Delta v - \frac12 \lvert \nabla v \rvert^2 = 0$ khi và chỉ khi $\partial_s \psi + \frac{\varepsilon}{2} \Delta \psi = 0$. Với $n = 1$ và $g(y) = \frac{k}{2} y^2$, trong đó $k \ge 0$, tính @eq:hjb-cole-hopf và so sánh nó với @thm:hjb-lqr khi $a = 0$, $b = 1$, $q = 0$, $r = \frac12$, $\sigma = \sqrt{\varepsilon}$ và $g_T = k/2$.
:::

::: exercise exr:hjb-dpp-inequality {level=3}
Cho $w$ thỏa mãn các giả thiết của cả hai phần của @thm:hjb-verification, nên $w = v$. Chứng minh rằng với $0 < h < T - t$ và mọi điều khiển $u$ chấp nhận được và có chi phí hữu hạn từ $(t, x)$,
$$ v(t, x) \le \mathbb{E} \Big[ \int_t^{t + h} f(X_s, u_s) \, ds + v(t + h, X_{t + h}) \Big] , $$
và dấu bằng xảy ra với phản hồi $u^*$. Từ đó suy ra @eq:hjb-dpp trong trường hợp này. Giải thích vì sao chứng minh này không cần phép chọn đo được, và vì sao chứng minh của @thm:hjb-dpp cần một phép chọn như vậy khi không biết gì về $v$.
:::

::: exercise exr:hjb-matrix-riccati {level=3}
Cho $dX = (A X + C u) \, dt + \Sigma \, dB$ trong $\mathbb{R}^n$, với các ma trận hằng, các điều khiển trong $\mathbb{R}^k$, chi phí tức thời $x^{\top} Q x + u^{\top} R u$ và chi phí cuối $x^{\top} G x$, trong đó $Q$ và $G$ đối xứng và nửa xác định dương còn $R$ đối xứng và xác định dương. Giả sử phương trình Riccati ma trận $P' = -A^{\top} P - P A + P C R^{-1} C^{\top} P - Q$, $P(T) = G$, có một nghiệm đối xứng trên $[0, T]$. Chứng minh rằng $v(t, x) = x^{\top} P(t) x + \int_t^T \operatorname{tr}(\Sigma \Sigma^{\top} P(s)) \, ds$ và rằng phản hồi $u = -R^{-1} C^{\top} P(t) x$ là tối ưu.
:::

::: exercise exr:hjb-put-convex {level=3}
Trong bối cảnh của @prop:hjb-perpetual-put, cho $0 < \ell \le x$ và gọi $\tau_\ell$ là thời điểm đầu tiên mà $X \le \ell$.

1. Chứng minh rằng $M_t = e^{-r t} X_t^{-\gamma}$ là một martingale, và từ đó suy ra $\mathbb{E}[e^{-r \tau_\ell} \mathbf{1}_{\tau_\ell < \infty}] = (x/\ell)^{-\gamma}$.
2. Với $x \ge x^*$, chứng minh rằng $\ell \mapsto (K - \ell)(x/\ell)^{-\gamma}$ có điểm cực đại duy nhất trên $(0, \min(x, K)]$ tại $\ell = x^*$. Vậy mọi mức khác đều cho giá trị nhỏ hơn.
3. Chứng minh rằng $V$ lồi và giảm.
:::

::: exercise exr:hjb-noisy-exit {level=4}
Cho $\varepsilon > 0$. Một điều khiển là một quá trình đo được lũy tiến $u$ thỏa mãn $\lvert u \rvert \le 1$, trạng thái là $X_s = x + \int_0^s u_r \, dr + \sqrt{\varepsilon} B_s$ với $x \in [-1, 1]$, và $\tau$ là thời điểm đầu tiên mà $\lvert X \rvert = 1$. Đặt
$$ v_\varepsilon(x) = 1 - \lvert x \rvert - \frac{\varepsilon}{2} \big( e^{-2 \lvert x \rvert/\varepsilon} - e^{-2/\varepsilon} \big) . $$

1. Chứng minh rằng $v_\varepsilon \in C^2$, $v_\varepsilon(\pm 1) = 0$ và $\frac{\varepsilon}{2} v_\varepsilon'' - \lvert v_\varepsilon' \rvert + 1 = 0$ trên $(-1, 1)$.
2. Chứng minh rằng $\mathbb{E} \tau \ge v_\varepsilon(x)$ với mọi điều khiển.
3. Với $0 < \delta < \varepsilon/2$, đặt $\alpha_\delta(x) = \max(-1, \min(1, x/\delta))$. Chứng minh rằng phản hồi $u = \alpha_\delta(X)$ cho $\mathbb{E} \tau \le v_\varepsilon(x)/(1 - 2\delta/\varepsilon)$. Từ đó suy ra rằng $v_\varepsilon$ là thời gian thoát trung bình nhỏ nhất.
4. Chứng minh rằng $0 \le (1 - \lvert x \rvert) - v_\varepsilon(x) \le \varepsilon/2$, nên $v_\varepsilon \to 1 - \lvert x \rvert$ đều.
:::

::: exercise exr:hjb-compute {level=2 compute=true}
Dùng `PutStopSim` của `examples/P6/control` và hạt giống $1017$, hãy ước lượng khoản chi trả trung bình đã chiết khấu khi dừng quyền chọn bán của @ex:hjb-put tại các mức $\ell = 60, 65, \dots, 85$, xuất phát từ $x = 100$. Dùng $20000$ quỹ đạo, mỗi quỹ đạo $5000$ bước, cho đến thời hạn $50$. So sánh mỗi ước lượng với khoản chi trả chính xác cho đến thời hạn $50$ và với công thức $(K - \ell)(x/\ell)^{-\gamma}$. Mức nào tốt nhất, và chỉ từ mô phỏng thì có thể chắc chắn đến mức nào?
:::

::: exercise exr:hjb-lean {level=2 lean=true}
Với các số thực $a > 0$, $b > 0$ và $x$, giá trị nhỏ nhất của $a u^2 + b (x + u)^2$ theo $u$ là chi phí của một bước của một bộ điều chỉnh. Chứng minh trong Lean với Mathlib rằng $a u^2 + b (x + u)^2 \ge a b x^2/(a + b)$ với mọi số thực $u$, với dấu bằng tại $u = -b x/(a + b)$.
:::

## Cùng trao đổi

- Định lý kiểm chứng cần đoán trước một nghiệm, còn nguyên lý quy hoạch động cần phép chọn đo được. Với một bài toán mới, bạn muốn dựa vào cái nào hơn, và vì sao?
- Tỉ lệ tối ưu của Merton không phụ thuộc vào thời hạn hay tài sản. Những đặc điểm nào của mô hình làm cho quy tắc đơn giản như vậy, và những đặc điểm nào của thực tế sẽ phá vỡ nó?
- Điều kiện khớp trơn nói rằng giá trị của một quyền chọn kiểu Mỹ gặp khoản chi trả của nó với cùng một độ dốc. Bạn có thể giải thích bằng lời vì sao một điểm gãy tại mức thực hiện sẽ bỏ phí tiền không?
- Một nghiệm nhớt chỉ được thử từ phía trên tại một đỉnh nhọn và chỉ được thử từ phía dưới tại một đáy nhọn. Vì sao một giá trị nhỏ nhất của các chi phí có thể có đỉnh nhọn mà không có đáy nhọn, như $1 - \lvert x \rvert$?
