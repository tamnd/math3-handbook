---
title: "Khả vi theo trung bình bình phương"
source: content/P7-mathematical-statistics/10-contiguity/05-cgla-dqm.md
source_hash: "8b56d093"
translator: agent
reviewed_by: ""
---

Những mô hình nào đủ trơn để tỉ số hợp lý có một giới hạn chuẩn?

Cho $\{P_\theta : \theta \in \Theta\}$, $\Theta \subseteq \mathbb{R}^k$, là một mô hình có các mật độ $p_\theta$ đối với một độ đo σ-hữu hạn $\mu$ trên $\mathcal{X}$. Giả sử $\Theta$ chứa một hình cầu quanh $\theta_0$. Chuẩn trong $L^2(\mu)$ là $\lVert \cdot \rVert$. Hàm $\sqrt{p_\theta}$ có chuẩn $1$, và $\lVert \sqrt{p_\theta} - \sqrt{p_{\theta_0}} \rVert$ là khoảng cách Hellinger (@def:umpt-hellinger).

::: definition def:cgla-dqm (Đạo hàm theo trung bình bình phương)
Mô hình được gọi là **khả vi theo trung bình bình phương** tại $\theta_0$ nếu có một ánh xạ đo được $s_{\theta_0} \colon \mathcal{X} \to \mathbb{R}^k$ thỏa mãn
$$ \int \Big( \sqrt{p_{\theta_0 + h}} - \sqrt{p_{\theta_0}} - \tfrac12 h^{\mathsf T} s_{\theta_0} \sqrt{p_{\theta_0}} \Big)^2 d\mu = o(\lvert h \rvert^2) , \quad h \to 0 . $$ {#eq:cgla-dqm}
Ánh xạ $s_{\theta_0}$ là [[score-function|hàm điểm]] tại $\theta_0$.
:::

Thừa số $\frac12$ đến từ công thức $\nabla \sqrt{p_\theta} = \frac12 (\nabla \ln p_\theta) \sqrt{p_\theta}$. Nhưng định nghĩa không đòi hỏi có đạo hàm tại bất kỳ điểm $x$ riêng lẻ nào.

*Tính duy nhất.* Nếu $s$ và $\tilde s$ cùng thỏa mãn @eq:cgla-dqm thì $\lVert h^{\mathsf T} (s - \tilde s) \sqrt{p_{\theta_0}} \rVert = o(\lvert h \rvert)$. Vế trái là hàm thuần nhất theo $h$, nên nó bằng $0$. Do đó $s = \tilde s$ đúng $P_{\theta_0}$-hầu chắc chắn, và ngoài điều đó ra không có gì khác được xác định.

*Khối lượng di chuyển.* Trên tập $\{ p_{\theta_0} = 0 \}$, hàm dưới dấu tích phân là $p_{\theta_0 + h}$. Vậy @eq:cgla-dqm chứa điều kiện
$$ P_{\theta_0 + h} ( p_{\theta_0} = 0 ) = o(\lvert h \rvert^2) . $$ {#eq:cgla-new-mass}

::: proposition prop:cgla-dqm-score (Hàm điểm, thông tin và khoảng cách) {lean="none: không có trong Mathlib"}
Cho mô hình khả vi theo trung bình bình phương tại $\theta_0$. Khi đó $E_{\theta_0} \lvert s_{\theta_0} \rvert^2 < \infty$ và $E_{\theta_0} s_{\theta_0} = 0$. Với ma trận thông tin $I(\theta_0) = E_{\theta_0} s_{\theta_0} s_{\theta_0}^{\mathsf T}$,
$$ H^2(P_{\theta_0 + h}, P_{\theta_0}) = \tfrac14 \, h^{\mathsf T} I(\theta_0) \, h + o(\lvert h \rvert^2) , \quad h \to 0 . $$ {#eq:cgla-hellinger}
:::

::: proof
Đặt $r_h = \sqrt{p_{\theta_0 + h}}$, đặt $g_h = \frac12 h^{\mathsf T} s_{\theta_0} r_0$, và đặt $R_h = r_h - r_0 - g_h$. Với $h$ nhỏ, tích phân trong @eq:cgla-dqm hữu hạn, nên $g_h = r_h - r_0 - R_h$ thuộc $L^2(\mu)$. Lấy $h$ dọc theo các trục tọa độ, ta thấy $E_{\theta_0} \lvert s_{\theta_0} \rvert^2$ hữu hạn. Ta có $\lVert g_h \rVert^2 = \frac14 h^{\mathsf T} I(\theta_0) h$ và $\lVert R_h \rVert = o(\lvert h \rvert)$.

*Khoảng cách.* Ta có $H^2 = \lVert r_h - r_0 \rVert^2 = \lVert g_h + R_h \rVert^2 = \lVert g_h \rVert^2 + o(\lvert h \rvert^2)$.

*Kỳ vọng.* Cả $r_h$ và $r_0$ đều có chuẩn $1$. Vậy
$$ 0 = \lVert r_h \rVert^2 - \lVert r_0 \rVert^2 = 2 \langle r_0, g_h \rangle + 2 \langle r_0, R_h \rangle + \lVert r_h - r_0 \rVert^2 . $$
Hai số hạng cuối là $o(\lvert h \rvert)$. Vậy $h^{\mathsf T} E_{\theta_0} s_{\theta_0} = 2 \langle r_0, g_h \rangle = o(\lvert h \rvert)$. Vế trái tuyến tính theo $h$, nên nó bằng $0$.
:::

Thay $h$ bằng $h/\sqrt n$, ta được $n H^2(P_{\theta_0 + h/\sqrt n}, P_{\theta_0}) \to \frac14 h^{\mathsf T} I(\theta_0) h$.

::: proposition prop:cgla-dqm-sufficient (Các điều kiện thông tin là đủ) {lean="none: Mathlib không có mô hình thống kê khả vi"}
Cho mô hình thỏa mãn các điều kiện thông tin (@def:unbi-regular) trên một tập mở $\Theta \subseteq \mathbb{R}^k$. Khi đó mô hình khả vi theo trung bình bình phương tại mọi $\theta_0 \in \Theta$, với hàm điểm là $\nabla_\theta \ln p_\theta$ tại $\theta_0$.
:::

::: proof
Phần 2 của @lem:unbi-interchange nói rằng $\lVert r_{\theta_0 + h} - r_{\theta_0} - h^{\mathsf T} \dot r_{\theta_0} \rVert = o(\lvert h \rvert)$ với $r_\theta = \sqrt{p_\theta}$ và $\dot r_\theta = \frac12 s_\theta \sqrt{p_\theta}$. Đó là căn bậc hai của @eq:cgla-dqm.
:::

::: example ex:cgla-laplace (Một điểm gãy không gây hại)
Đặt $p_\theta(x) = \frac12 e^{-\lvert x - \theta \rvert}$ và $\theta_0 = 0$. Với mỗi $x$, hàm $\theta \mapsto p_\theta(x)$ có một điểm gãy tại $\theta = x$. Vậy các điều kiện thông tin không được thỏa mãn. Đặt $s(x) = \operatorname{sgn} x$. Với $t > 0$, lấy tích phân trên $x < 0$, trên $0 < x < t$ và trên $x > t$, ta được độ tương hợp
$$ \int \sqrt{p_t \, p_0} \, dx = \tfrac12 e^{-t/2} + \tfrac t2 e^{-t/2} + \tfrac12 e^{-t/2} = \big( 1 + \tfrac t2 \big) e^{-t/2} . $$
Khi nhân thêm dấu $s$, tích phân thứ nhất và tích phân thứ ba triệt tiêu nhau, và $\int s \sqrt{p_t \, p_0} \, dx = \frac t2 e^{-t/2}$. Ngoài ra, $\int s \, p_0 \, dx = 0$ và $\int s^2 p_0 \, dx = 1$. Vậy tích phân trong @eq:cgla-dqm là
$$ \begin{aligned} & \lVert \sqrt{p_t} - \sqrt{p_0} \rVert^2 - t \int s \sqrt{p_0} \, \big( \sqrt{p_t} - \sqrt{p_0} \big) \, dx + \tfrac{t^2}{4} \\ & \quad = 2 - (2 + t) e^{-t/2} - \tfrac{t^2}{2} e^{-t/2} + \tfrac{t^2}{4} = O(t^3) . \end{aligned} $$
Với $t < 0$, tính đối xứng của $p_0$ cho cùng kết quả. Vậy mô hình khả vi theo trung bình bình phương, với hàm điểm $\operatorname{sgn} x$ và thông tin $1$ (@fig:cgla-root-density).
:::

::: example ex:cgla-uniform-fails (Một bước nhảy thì gây hại)
Cho $P_\theta$ là phân phối đều trên $(0, \theta)$. Với $h > 0$, ta có $P_{\theta_0 + h}(p_{\theta_0} = 0) = h/(\theta_0 + h)$. Số này không phải là $o(h^2)$, nên @eq:cgla-new-mass sai. Với $h < 0$, không có khối lượng nào mới, nhưng khoảng cách quá lớn do bước nhảy: $H^2 = 2 - 2 \sqrt{(\theta_0 + h)/\theta_0} = \lvert h \rvert/\theta_0 + O(h^2)$. Theo @eq:cgla-hellinger, đáng lẽ nó phải là $O(h^2)$. Vậy mô hình không khả vi theo trung bình bình phương, kể cả khi chỉ xét từ một phía.
:::

::: figure fig:cgla-root-density {fig=p7-cgla-root-density width=0.98 panels=2}
Hàm $\sqrt{p_\theta}$ với $\theta = \theta_0$ (đường liền) và với một tham số ở gần (đường nét đứt), cùng với thay đổi mà đạo hàm dự đoán (đường chấm, đã cộng vào đường liền). (a) Phân phối Laplace với độ dịch chuyển $0.4$. (b) Các phân phối đều trên $(0, 1)$ và trên $(0, 1.2)$, với khối lượng mới được tô màu. Ở đây không có đường chấm, vì không có đạo hàm nào phù hợp.
:::

::: check chk:cgla-dqm
1. Tính $H^2(P_t, P_0)$ của phân phối Laplace đến cấp $t^2$, và kiểm tra kết quả bằng @eq:cgla-hellinger.
2. Một đồng xu có xác suất ngửa $\theta^2$, $-1 < \theta < 1$. Mô hình có khả vi theo trung bình bình phương tại $\theta_0 = 0$ không?
3. Cho mô hình khả vi theo trung bình bình phương tại $\theta_0$, với $k = 1$. Hàm điểm của mô hình $\eta \mapsto P_{\theta_0 + 2 \eta}$ tại $\eta = 0$ là gì?
:::
