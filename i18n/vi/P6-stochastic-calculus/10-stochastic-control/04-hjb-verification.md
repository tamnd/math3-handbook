---
title: "Định lý kiểm chứng"
source: content/P6-stochastic-calculus/10-stochastic-control/04-hjb-verification.md
source_hash: "89b477dc"
translator: agent
reviewed_by: ""
---

Để giải một bài toán điều khiển, hãy đoán một hàm $w$, kiểm tra rằng nó là nghiệm của @eq:hjb-hjb, và đọc ra điều khiển từ cận dưới đúng. Định lý tiếp theo nói rằng hàm đoán được này chính là hàm giá trị. Nó chỉ giả sử @eq:hjb-lipschitz, nên các điều khiển và các chi phí có thể không bị chặn, như trong bài toán của bộ điều chỉnh và bài toán danh mục đầu tư.

::: theorem thm:hjb-verification (Định lý kiểm chứng)
Giả sử @eq:hjb-lipschitz, và cho $f$ và $g$ liên tục. Cho $w \in C^{1, 2}([0, T) \times \mathbb{R}^n)$ liên tục trên $[0, T] \times \mathbb{R}^n$ và thỏa mãn $\lvert w(s, y) \rvert \le C (1 + \lvert y \rvert^\ell)$, trong đó $C$ và $\ell$ là các hằng số.

1. Nếu $\partial_t w + \mathcal{L}^u w + f(\cdot, u) \ge 0$ trên $[0, T) \times \mathbb{R}^n$ với mọi $u \in U$, và $w(T, \cdot) = g$, thì $w(t, x) \le J(t, x; u)$ với mọi điều khiển $u$ chấp nhận được và có chi phí hữu hạn từ $(t, x)$. Vậy $w \le v$.
2. Nếu thêm vào đó $\alpha^*$ là một điều khiển Markov thỏa mãn $\partial_t w(s, y) + \mathcal{L}^{\alpha^*(s, y)} w(s, y) + f(y, \alpha^*(s, y)) = 0$ với mọi $(s, y)$, và phản hồi $u^*_s = \alpha^*(s, X^*_s)$ chấp nhận được và có chi phí hữu hạn từ $(t, x)$, thì $w(t, x) = J(t, x; u^*) = v(t, x)$, và $u^*$ là tối ưu.

Định lý cũng đúng khi thay $\mathbb{R}^n$ bằng một tập mở $O \subseteq \mathbb{R}^n$, cho các điểm xuất phát trong $O$ và các điều khiển có trạng thái ở lại trong $O$. Khi đó cận của $w$ được thay bằng điều kiện $\mathbb{E} \sup_{t \le s \le T} \lvert w(s, X_s) \rvert < \infty$ cho các trạng thái này.
:::

Phần thứ nhất nói rằng một nghiệm trên trơn của @eq:hjb-hjb nằm dưới mọi chi phí. Giả thiết trong phần 2 nói rằng $\alpha^*(s, y)$ đạt cận dưới đúng trong @eq:hjb-hjb. Ta gọi một kết quả loại này là một **định lý kiểm chứng**: nó kiểm chứng rằng một ứng viên chính là hàm giá trị.

::: proof
Cho $u$ chấp nhận được và có chi phí hữu hạn từ $(t, x)$, với trạng thái $X$. Cận của $w$ và các mômen của $X$ cho $\mathbb{E} \sup_s \lvert w(s, X_s) \rvert \le C (1 + \mathbb{E} \sup_s \lvert X_s \rvert^\ell) < \infty$, nên chỉ cần chứng minh dạng có $O$, trong đó cho phép $O = \mathbb{R}^n$.

*Địa phương hóa.* Với $k \ge 1$ và $1/k < T - t$, gọi $\tau_k$ là thời điểm đầu tiên $s \ge t$ mà tại đó $\lvert X_s \rvert \ge k$, hoặc khoảng cách từ $X_s$ đến phần bù của $O$ không quá $1/k$, hoặc $\int_t^s \lvert \sigma(X_r, u_r) \rvert^2 \, dr \ge k$. Nếu thời điểm này muộn hơn $T - 1/k$, đặt $\tau_k = T - 1/k$. Đây là các thời điểm dừng (@def:ctm-stopping-time). Các quỹ đạo của $X$ liên tục và ở lại trong $O$, và $\int_t^T \lvert \sigma(X_r, u_r) \rvert^2 \, dr < \infty$ hầu chắc chắn, vì tích phân ngẫu nhiên trong @eq:hjb-state tồn tại. Vậy với hầu hết mọi $\omega$, $\tau_k = T - 1/k$ với mọi $k$ đủ lớn, và $\tau_k \to T$.

*Công thức Itô.* Trên $[0, T - 1/k] \times O$, hàm $w$ trùng với một hàm thuộc $C^{1, 2}(\mathbb{R} \times O)$. Để có hàm đó, hãy phản xạ $w$ theo thời gian tại $0$ và tại $T - 1/k$, như trong Mục 3.4. Sau đó nhân nó với một hàm trơn của thời gian, bằng $1$ trên $[0, T - 1/k]$ và triệt tiêu gần hai đầu của khoảng lớn hơn. Vậy @cor:itof-time, áp dụng cho các quá trình sau thời điểm $t$, cho
$$ w(\tau_k, X_{\tau_k}) = w(t, x) + \int_t^{\tau_k} \big( \partial_t w + \mathcal{L}^{u_s} w \big)(s, X_s) \, ds + \int_t^{T} \mathbf{1}_{s \le \tau_k} \nabla w(s, X_s)^{\top} \sigma(X_s, u_s) \, dB_s , $$
trong đó ta đã dùng @prop:itoi-stopping (3) cho số hạng cuối. Cho đến $\tau_k$, trạng thái nằm trong tập compact gồm các điểm của $O$ thỏa mãn $\lvert y \rvert \le k$ và cách phần bù một khoảng ít nhất bằng $1/k$; trên tập này $\lvert \nabla w \rvert$ bị chặn khi thời gian thuộc $[0, T - 1/k]$, chẳng hạn bởi $A_k$. Vậy hàm dưới dấu tích phân thỏa mãn $\mathbb{E} \int_t^T \mathbf{1}_{s \le \tau_k} \lvert \nabla w^{\top} \sigma \rvert^2 \, ds \le A_k^2 \, k$, và tích phân ngẫu nhiên có trung bình $0$ (@thm:itoi-integral). Lấy trung bình và dùng giả thiết của phần 1, ta được
$$ \mathbb{E} \, w(\tau_k, X_{\tau_k}) \ge w(t, x) - \mathbb{E} \int_t^{\tau_k} f(X_s, u_s) \, ds . $$ {#eq:hjb-verification-step}

*Giới hạn.* Khi $k \to \infty$, $w(\tau_k, X_{\tau_k}) \to w(T, X_T) = g(X_T)$ hầu chắc chắn, vì $w$ liên tục trên $[0, T] \times O$ và $X$ liên tục. Các biến này bị chặn bởi $\sup_s \lvert w(s, X_s) \rvert$, là một biến khả tích. Các tích phân $\int_t^{\tau_k} f(X_s, u_s) \, ds$ dần tới $\int_t^T f(X_s, u_s) \, ds$ và bị chặn bởi $\int_t^T \lvert f(X_s, u_s) \rvert \, ds$, là một biến khả tích vì chi phí hữu hạn. Áp dụng hội tụ bị trội (@thm:mct-dominated) trong @eq:hjb-verification-step, ta được $\mathbb{E} \, g(X_T) \ge w(t, x) - \mathbb{E} \int_t^T f(X_s, u_s) \, ds$, tức là $w(t, x) \le J(t, x; u)$. Lấy cận dưới đúng trên mọi $u$, ta được $w \le v$.

Với phần 2, hãy làm lại các bước trên với $u^*$. Theo giả thiết của phần 2, số hạng độ trôi bằng $-\int_t^{\tau_k} f(X^*_s, u^*_s) \, ds$, nên @eq:hjb-verification-step đúng với dấu bằng, và giới hạn của nó cũng vậy: $w(t, x) = J(t, x; u^*)$. Cùng với phần 1, $v(t, x) \le J(t, x; u^*) = w(t, x) \le v(t, x)$.
:::

Chứng minh này không cần tính liên tục của $v$ và không cần nguyên lý quy hoạch động. Cái giá phải trả là phải đoán được một nghiệm trơn.

::: example ex:hjb-verification-simple (Một điều khiển tối ưu hằng số)
Cho $n = m = 1$, $U = \mathbb{R}$, $dX = u \, dt + dB$, $f(x, u) = u^2$ và $g(x) = x$. Phương trình @eq:hjb-hjb có dạng $\partial_t w + \frac12 \partial_{xx} w + \inf_u (u \, \partial_x w + u^2) = 0$, và cận dưới đúng là $-(\partial_x w)^2/4$, tại $u = -\partial_x w/2$. Thử $w = x + c(t)$: phương trình trở thành $c' - \frac14 = 0$, nên $c(t) = -(T - t)/4$. Điều khiển Markov $\alpha^* = -\frac12$ là hằng số, nên chấp nhận được, và định lý cho $v(t, x) = x - (T - t)/4$. Đẩy xuống với tốc độ $\frac12$ tốn $\frac14$ và tiết kiệm $\frac12$ cho mỗi đơn vị thời gian.
:::

::: check chk:hjb-verification
1. Trong @ex:hjb-verification-simple, tính $J(t, x; u)$ cho điều khiển hằng số $u = -1$, và kiểm tra rằng nó lớn hơn $v(t, x)$.
2. Vì sao chứng minh dừng lại ở $T - 1/k$ mà không ở $T$?
:::
