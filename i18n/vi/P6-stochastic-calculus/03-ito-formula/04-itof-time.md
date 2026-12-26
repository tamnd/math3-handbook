---
title: Thời gian và phương trình truyền nhiệt
source: content/P6-stochastic-calculus/03-ito-formula/04-itof-time.md
source_hash: "79537fcf"
translator: agent
reviewed_by: ""
---

Nhiều hàm ta quan tâm phụ thuộc cả vào thời gian, chẳng hạn $B_t^2 - t$ hay $e^{\theta B_t - \theta^2 t/2}$. Với chúng, một đạo hàm theo $t$ là đủ, vì $dt \, dt = 0$ và $dt \, dX = 0$. Ta viết $C^{1,2}(\mathbb{R} \times U)$ cho tập các hàm $f(t, x)$ có các đạo hàm riêng $\partial_t f$, $\partial_i f$ và $\partial_{ij} f$ liên tục. Một hàm thuộc $C^{1,2}([0, \infty) \times U)$ mở rộng được thành một hàm trên $\mathbb{R} \times U$ bằng $f(t, x) = 2 f(0, x) - f(-t, x)$ với $t < 0$, nên việc xét mọi $t$ thực không làm mất tính tổng quát.

::: corollary cor:itof-time (Công thức Itô với biến thời gian)
Cho $U \subseteq \mathbb{R}^d$ là một tập mở, $f \in C^{1,2}(\mathbb{R} \times U)$, và cho $X$ như trong @thm:itof-ito. Khi đó, hầu chắc chắn, với mọi $t \ge 0$,
$$ f(t, X_t) = f(0, X_0) + \int_0^t \partial_t f(s, X_s) \, ds + \sum_i \int_0^t \partial_i f(s, X_s) \, dX^i_s + \frac12 \sum_{i, j} \int_0^t \partial_{ij} f(s, X_s) \, d\langle X^i, X^j \rangle_s . $$ {#eq:itof-time}
:::

::: proof
Với một đa thức $f$ theo $(t, x)$, áp dụng @thm:itof-ito trong $\mathbb{R}^{d+1}$ cho semimartingale $(t, X_t)$. Thành phần thứ nhất của nó có biến phân hữu hạn, nên các biến phân bậc hai chéo của thành phần này với mọi thành phần đều triệt tiêu, và @eq:itof-ito trở thành @eq:itof-time. Với $f$ tổng quát, chọn các đa thức theo phần thứ hai của @lem:itof-approx, với $\partial_t p_k$, $\partial_i p_k$ và $\partial_{ij} p_k$ cách các đạo hàm tương ứng của $f$ không quá $1/k$ trên $[-k, k] \times K_k$. Rồi chuyển qua giới hạn như trong Bước 2 của chứng minh @thm:itof-ito. Tích phân mới $\int_0^t \partial_t p_k(s, X_s) \, ds$ hội tụ với mọi quỹ đạo, nhờ sự hội tụ đều.
:::

Với một chuyển động Brown trong $\mathbb{R}^d$ và $U = \mathbb{R}^d$, @eq:itof-time trở thành
$$ f(t, B_t) = f(0, B_0) + \int_0^t \nabla f(s, B_s) \cdot dB_s + \int_0^t \Big( \partial_t f + \frac12 \Delta f \Big)(s, B_s) \, ds , $$
trong đó $\nabla$ và $\Delta$ tác động lên $x$. Tích phân thứ nhất là một martingale địa phương. Vậy độ trôi của $f(t, B_t)$ được cho bởi toán tử $\partial_t + \frac12 \Delta$, và nó triệt tiêu với các nghiệm của phương trình truyền nhiệt ngược.

::: proposition prop:itof-heat (Martingale và phương trình truyền nhiệt ngược)
Cho $f \in C^{1,2}(\mathbb{R} \times \mathbb{R}^d)$, và cho $B$ là một chuyển động Brown trong $\mathbb{R}^d$ xuất phát từ $x$. Khi đó $f(t, B_t)$ là một martingale địa phương liên tục khi và chỉ khi
$$ \partial_t f + \frac12 \Delta f = 0 \quad \text{trên } [0, \infty) \times \mathbb{R}^d . $$ {#eq:itof-backward-heat}
:::

::: proof
Đặt $g = \partial_t f + \frac12 \Delta f$, một hàm liên tục. Nếu $g = 0$ thì công thức ngay trên mệnh đề cho thấy $f(t, B_t)$ là $f(0, x)$ cộng với một tích phân ngẫu nhiên theo $B$, một martingale địa phương liên tục. Ngược lại, nếu $f(t, B_t)$ là một martingale địa phương liên tục thì $\int_0^t g(s, B_s) \, ds$ cũng vậy, vì nó là hiệu của hai martingale địa phương liên tục. Nó liên tục và có biến phân hữu hạn, nên nó bằng $0$ theo @thm:qvs-fv-constant: hầu chắc chắn $\int_0^t g(s, B_s) \, ds = 0$ với mọi $t$, do đó $g(s, B_s) = 0$ với mọi $s$ nhờ tính liên tục. Với $s > 0$, phân phối của $B_s$ có mật độ dương trên $\mathbb{R}^d$, và $g(s, \cdot)$ liên tục, nên $g(s, \cdot) = 0$ ở mọi nơi. Tính liên tục theo $s$ cho $g(0, \cdot) = 0$.
:::

@fig:itof-heat vẽ hàm $f(t, x) = x^2 - t$, một nghiệm của @eq:itof-backward-heat trong một chiều, cùng với một quỹ đạo Brown trong mặt phẳng $(t, x)$. Dọc theo quỹ đạo, giá trị của $f$ là một martingale: quỹ đạo cắt các đường mức theo cả hai chiều lên và xuống mà không có xu hướng nào.

::: figure fig:itof-heat {fig=p6-itof-heat width=0.95}
(a) Các đường mức $x^2 - t = c$ với $c = -1, -\frac12, 0, \frac12, 1, 2$ trong mặt phẳng $(t, x)$, là các parabol, và một quỹ đạo Brown $(t, B_t)$ với $0 \le t \le 2$. (b) Giá trị $B_t^2 - t$ dọc theo cùng quỹ đạo. Nó bắt đầu từ $0$, và trung bình của nó là $0$ tại mọi thời điểm.
:::

::: example ex:itof-space-time (Các đa thức không-thời gian)
Hàm $e^{\theta x - \theta^2 t/2}$ là nghiệm của @eq:itof-backward-heat với mỗi $\theta$ thực: $\partial_t$ cho nhân tử $-\theta^2/2$ và $\frac12 \partial_{xx}$ cho $\theta^2/2$. Khai triển nó theo các lũy thừa của $\theta$,
$$ e^{\theta x - \theta^2 t/2} = \sum_{n \ge 0} \frac{\theta^n}{n!} H_n(t, x) . $$ {#eq:itof-space-time}
Chuỗi này hội tụ cùng với mọi đạo hàm của nó, đều địa phương theo $(t, x, \theta)$, nên mỗi hệ số $H_n$ cũng là nghiệm của @eq:itof-backward-heat. Nhân hai chuỗi của $e^{\theta x}$ và $e^{-\theta^2 t/2}$, ta được bốn đa thức đầu:
$$ H_1 = x , \quad H_2 = x^2 - t , \quad H_3 = x^3 - 3tx , \quad H_4 = x^4 - 6tx^2 + 3t^2 . $$
Theo @prop:itof-heat, $B_t$, $B_t^2 - t$, $B_t^3 - 3t B_t$ và $B_t^4 - 6t B_t^2 + 3t^2$ là các martingale địa phương liên tục; chúng là các martingale theo @exr:itof-hermite-four và @sec:itof-moments. Đây là các đa thức không-thời gian (space-time polynomials). Tại $t = 1$, $H_n(1, x)$ là đa thức Hermite của xác suất, bằng $x^n$ cộng với các số hạng bậc thấp hơn, có trong Mathlib dưới tên `Polynomial.hermite`, và $H_n(t, x) = t^{n/2} H_n(1, x/\sqrt t)$ với $t > 0$ theo phép co giãn. @fig:itof-hermite vẽ hai trong các martingale này dọc theo bốn quỹ đạo.
:::

::: figure fig:itof-hermite {fig=p6-itof-hermite width=0.95}
Các martingale $B_t^2 - t$ (a) và $B_t^3 - 3t B_t$ (b) trên $[0, 2]$ dọc theo bốn quỹ đạo Brown, cùng với mức $0$. Mỗi martingale bắt đầu từ $0$ và luôn có trung bình $0$; $B_t^2 - t \ge -t$ bị chặn dưới bởi đường nét đứt $-t$.
:::

Các hàm điều hòa là các nghiệm không phụ thuộc thời gian. Nếu $h \in C^2(\mathbb{R}^d)$ có $\Delta h = 0$ thì $h(B_t)$ là một martingale địa phương liên tục theo @prop:itof-heat. Các hàm như $\ln \lvert x \rvert$ trong $\mathbb{R}^2$ và $\lvert x \rvert^{2-d}$ trong $\mathbb{R}^d$ chỉ điều hòa ở ngoài $0$, và mệnh đề tiếp theo xử lý trường hợp này.

::: proposition prop:itof-harmonic (Hàm điều hòa của chuyển động Brown)
Cho $U \subseteq \mathbb{R}^d$ là một tập mở và $h \in C^2(U)$ với $\Delta h = 0$ trên $U$. Cho $D$ là một tập mở bị chặn với $\overline{D} \subset U$, cho $B$ xuất phát từ $x \in D$, và đặt $\sigma = \inf \{ t : B_t \notin D \}$. Khi đó $\mathbb{E}_x \sigma < \infty$, quá trình $h(B_{t \wedge \sigma})$ là một martingale bị chặn, và $h(x) = \mathbb{E}_x h(B_\sigma)$. Nếu mọi quỹ đạo của $B$ luôn ở trong $U$ thì $h(B)$ là một martingale địa phương liên tục.
:::

::: proof
Khẳng định cuối là @thm:itof-ito với $\Delta h = 0$. Với phần còn lại, nhờ hàm cắt trong chứng minh của @lem:itof-approx, tồn tại $g \in C^2(\mathbb{R}^d)$ có giá compact sao cho $g = h$ trên một lân cận của $\overline{D}$. Theo @eq:itof-brownian cho $g$ và quy tắc dừng @prop:itoi-stopping (3),
$$ g(B_{t \wedge \sigma}) = h(x) + \int_0^{t \wedge \sigma} \nabla g(B_s) \cdot dB_s + \frac12 \int_0^{t \wedge \sigma} \Delta g(B_s) \, ds . $$
Với $s < \sigma$, điểm $B_s$ thuộc $D$, nơi $\Delta g = \Delta h = 0$, nên tích phân cuối triệt tiêu. Hàm dưới dấu tích phân $\nabla g(B)$ bị chặn, nên tích phân ngẫu nhiên là một martingale, và $h(B_{t \wedge \sigma}) = g(B_{t \wedge \sigma})$ là một martingale bị chặn. Với trung bình của $\sigma$, áp dụng cùng lập luận cho $\lvert x \rvert^2$ nhân với một hàm cắt, dùng phần 2 của @ex:itof-powers: $\lvert B_{t \wedge \sigma} \rvert^2 - d (t \wedge \sigma)$ là một martingale, nên $d \, \mathbb{E}_x (t \wedge \sigma) \le \sup_{y \in \overline D} \lvert y \rvert^2$, và $\mathbb{E}_x \sigma < \infty$ theo định lý hội tụ đơn điệu. Cuối cùng, cho $t \to \infty$ trong $h(x) = \mathbb{E}_x h(B_{t \wedge \sigma})$, và dùng định lý hội tụ bị chặn.
:::

Công thức Dynkin của P4 (@thm:ctm-dynkin) là trường hợp của @eq:itof-brownian với $f \in C^2$ có giá compact. Quá trình @eq:ctm-dynkin-martingale là $f(x) + \int_0^t \nabla f(B) \cdot dB$, một martingale vì hàm dưới dấu tích phân bị chặn, và @eq:ctm-dynkin suy ra từ phép dừng tùy chọn và hội tụ bị trội, như trong P4. P4 chứng minh công thức này từ phương trình truyền nhiệt cho mật độ Gauss. Với mọi $f \in C^{1,2}$, công thức Itô cho quá trình này dưới dạng một martingale địa phương viết thành tích phân. Công thức Dynkin suy ra được mỗi khi tích phân đó, sau khi dừng tại $\tau$, là một martingale khả tích đều (chẳng hạn một martingale bị chặn trong $L^2$) và $\mathbb{E} \int_0^\tau \lvert \partial_t f + \frac12 \Delta f \rvert (s, B_s) \, ds < \infty$. Điều này đúng, chẳng hạn, khi $\nabla f$ bị chặn, $\partial_t f + \frac12 \Delta f$ bị chặn và $\mathbb{E} \tau < \infty$. Chương 12 làm điều tương tự cho các quá trình khuếch tán.

::: check chk:itof-time
1. Với hằng số $c$ nào thì $e^{B_t + ct}$ là một martingale địa phương?
2. $h(x) = x_1^2 - x_2^2$ có điều hòa trên $\mathbb{R}^2$ không? Trung bình của $(B^1_t)^2 - (B^2_t)^2$ với $B$ xuất phát từ $0$ là bao nhiêu?
:::
