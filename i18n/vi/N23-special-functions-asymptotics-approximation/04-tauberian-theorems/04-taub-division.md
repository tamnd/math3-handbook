---
title: "Phép chia trên một tập compact các tần số"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/04-taub-division.md
source_hash: "9c587162"
translator: agent
reviewed_by: ""
---

## Các nhân có biến đổi với giá compact

Định lý Wiener bắt đầu từ một trung bình $k * h$ và cần các trung bình $g * h$ khác, với $h$ là một hàm đo được bị chặn và $k, g \in L^1(\mathbb{R})$. Nếu $g = k * u$ với $u \in L^1(\mathbb{R})$ thì $g * h = u * (k * h)$, và ta biết đủ. Vậy câu hỏi là: những hàm $g$ nào trong $L^1(\mathbb{R})$ có dạng $k * u$? Đối với các biến đổi, phương trình là $\hat g = \hat k \hat u$, nên ta phải chia cho $\hat k$ mà vẫn ở trong tập các biến đổi của các hàm thuộc $L^1(\mathbb{R})$. Mục này thực hiện phép chia khi $\hat g$ bằng 0 ở ngoài một đoạn compact. Trước hết ta cần các hàm có biến đổi là hình tam giác và hình thang.

::: definition def:taub-fejer-kernel (Nhân Fejér trên đường thẳng) {lean="none: Mathlib không có nhân Fejér"}
Với $\lambda > 0$, đặt
$$ F_\lambda(x) = \lambda \Big( \frac{\sin \pi \lambda x}{\pi \lambda x} \Big)^2 \quad (x \ne 0) , \qquad F_\lambda(0) = \lambda . $$
:::

Đây là hàm trên $\mathbb{R}$ tương tự với [[fejer-kernel|nhân Fejér]] trên đường tròn. Hàm này thỏa mãn
$$ F_\lambda \ge 0 , \qquad \int_{\mathbb{R}} F_\lambda \, dx = 1 , \qquad \hat F_\lambda(\xi) = \max \Big( 0, 1 - \frac{|\xi|}{\lambda} \Big) . $$ {#eq:taub-triangle}
Để chứng minh, đặt $\Delta(x) = \max(0, 1 - |x|)$. Đây là tích chập của hàm chỉ thị của $[-\frac12, \frac12]$ với chính nó. Vậy biến đổi của $\Delta$ là $\big( \frac{\sin \pi \xi}{\pi \xi} \big)^2 = F_1(\xi)$, theo @ex:ftr-four và @thm:ftr-convolution. Cả $\Delta$ và $F_1$ đều khả tích, chẵn và liên tục, và phép nghịch đảo (@thm:ftr-inversion) cho $\hat F_1 = \Delta$. Khi đó $F_\lambda(x) = \lambda F_1(\lambda x)$ có biến đổi là $\Delta(\xi/\lambda)$ theo @prop:ftr-rules. Tích phân của $F_\lambda$ là $\hat F_\lambda(0) = 1$.

Cho $g \in L^1(\mathbb{R})$. Biến đổi của $F_\lambda * g$ là $\hat F_\lambda \hat g$, và biến đổi này bằng 0 ở ngoài $[-\lambda, \lambda]$. Với $\lambda$ lớn, hàm $F_\lambda * g$ gần với $g$:
$$ \lVert F_\lambda * g - g \rVert_1 \to 0 \qquad (\lambda \to \infty) . $$ {#eq:taub-fejer-approximation}
Thật vậy, $F_\lambda$ có tích phân bằng 1, nên theo @thm:fub-tonelli, chuẩn này không vượt quá
$$ \int F_\lambda(y) \, \lVert g(\cdot - y) - g \rVert_1 \, dy = \int F_1(y) \, \Big\lVert g \Big( \cdot - \frac y\lambda \Big) - g \Big\rVert_1 \, dy . $$
Chuẩn dưới dấu tích phân không vượt quá $2 \lVert g \rVert_1$, và tiến tới 0 với mỗi $y$ theo @prop:lsp-translation. Định lý hội tụ bị trội (@thm:mct-dominated) kết thúc chứng minh.

Biến đổi của $F_\lambda$ chỉ bằng 1 tại một điểm. Để chia, ta cần một biến đổi bằng 1 trên cả một đoạn. Với $r > 0$, đặt
$$ V_r = 2 F_{2r} - F_r , \qquad V_{r, \xi_0}(x) = e^{2\pi i x \xi_0} V_r(x) . $$ {#eq:taub-trapezoid}
Hàm thứ nhất tương tự với [[vallee-poussin-kernel|nhân de la Vallée Poussin]]. Từ @eq:taub-triangle ta thấy rằng $\hat V_r(\xi) = 1$ với $|\xi| \le r$, rằng $\hat V_r(\xi) = 0$ với $|\xi| \ge 2r$, và rằng $\hat V_r$ tuyến tính ở khoảng giữa (@fig:taub-trapezoid). Biến đổi của $V_{r, \xi_0}$ là $\hat V_r(\xi - \xi_0)$, chính là hình thang đó đặt quanh $\xi_0$. Ngoài ra $\lVert V_{r, \xi_0} \rVert_1 = \lVert V_r \rVert_1 \le 3$ với mỗi $r$, và $V_r(x) = r V_1(rx)$.

::: figure fig:taub-trapezoid {fig=n23-taub-trapezoid width=0.8}
Tam giác $\hat F_r$ (nét chấm), tam giác $2 \hat F_{2r}$ (nét đứt), và hiệu $\hat V_r$ của chúng (nét liền). Hình thang bằng 1 trên $[-r, r]$ và bằng 0 ở ngoài $[-2r, 2r]$.
:::

## Biến đổi gần như không đổi ở gần một điểm

Hàm $\hat k$ liên tục, nên trên một khoảng ngắn quanh $\xi_0$, hàm này gần với hằng số $\hat k(\xi_0)$. Ta cần điều đó theo một nghĩa mạnh hơn: theo chuẩn của $L^1$, chứ không chỉ cho các giá trị của các biến đổi.

::: lemma lem:taub-local (Một hình thang hẹp) {lean="none: Mathlib không có các nhân có biến đổi Fourier là hình thang"}
Cho $k \in L^1(\mathbb{R})$ và $\xi_0 \in \mathbb{R}$. Khi đó
$$ \lVert k * V_{r, \xi_0} - \hat k(\xi_0) V_{r, \xi_0} \rVert_1 \to 0 \qquad (r \to 0+) . $$
:::

::: proof
Với $x \in \mathbb{R}$ ta có
$$ (k * V_{r, \xi_0})(x) - \hat k(\xi_0) V_{r, \xi_0}(x) = \int k(y) \, e^{2\pi i (x - y) \xi_0} \big( V_r(x - y) - V_r(x) \big) \, dy . $$
Đặt $\omega(a) = \int |V_1(x - a) - V_1(x)| \, dx$. Vì $V_r(x) = r V_1(rx)$, tích phân của $|V_r(x - y) - V_r(x)|$ theo $x$ là $\omega(ry)$. Theo @thm:fub-tonelli, chuẩn trong bổ đề không vượt quá $\int |k(y)| \, \omega(ry) \, dy$. Ở đây $\omega \le 6$, và với mỗi $y$, $\omega(ry) \to 0$ khi $r \to 0+$ theo @prop:lsp-translation. Vậy định lý hội tụ bị trội với cận $6 |k|$ cho giới hạn 0.
:::

Chứng minh dùng sự kiện là $V_r$ trở nên rộng và thoải khi $r \to 0$. Một hàm rộng thay đổi ít khi bị tịnh tiến, và $k * V_r$ là một trung bình của các bản tịnh tiến.

## Phép chia

::: lemma lem:taub-division (Bổ đề chia của Wiener) {lean="none: Mathlib không có định lý chia nào cho biến đổi Fourier của các hàm khả tích"}
Cho $A \ge 0$, và cho $g \in L^1(\mathbb{R})$ với $\hat g(\xi) = 0$ khi $|\xi| > A$.

1. Cho $k \in L^1(\mathbb{R})$ thỏa mãn $\hat k(\xi) \ne 0$ với mọi $\xi \in [-A, A]$. Khi đó có $u \in L^1(\mathbb{R})$ sao cho $g = k * u$.
2. Cho $\mathcal{K} \subseteq L^1(\mathbb{R})$ là một tập sao cho với mỗi $\xi \in [-A, A]$ có $k \in \mathcal{K}$ thỏa mãn $\hat k(\xi) \ne 0$. Khi đó có hữu hạn hàm $k_1, \dots, k_J \in \mathcal{K}$ và $u_1, \dots, u_J \in L^1(\mathbb{R})$ sao cho $g = k_1 * u_1 + \dots + k_J * u_J$.
:::

::: proof
Phần 1 là phần 2 cho tập $\mathcal{K} = \{k\}$, với $u = u_1 + \dots + u_J$. Ta chứng minh phần 2. Trước hết ta chia ở gần một điểm bằng một chuỗi hình học. Sau đó ta phủ $[-A, A]$ bằng hữu hạn khoảng ngắn và cắt $g$ thành các mảnh.

*Bước 1. Cho $\hat k(\xi_0) \ne 0$. Khi đó có $r > 0$ sao cho mỗi $G \in L^1(\mathbb{R})$ với $\hat G = 0$ ở ngoài $[\xi_0 - r, \xi_0 + r]$ có dạng $G = k * u$ với $u \in L^1(\mathbb{R})$.* Đặt $V = V_{r, \xi_0}$ và
$$ w = V - \frac{1}{\hat k(\xi_0)} \, k * V . $$
Theo @lem:taub-local, ta chọn được $r$ sao cho $q = \lVert w \rVert_1 < 1$. Gọi $w^{*n}$ là tích chập của $n$ bản của $w$, và đặt
$$ E = G + w * G + w^{*2} * G + w^{*3} * G + \cdots . $$
Chuẩn của số hạng với $w^{*n}$ không vượt quá $q^n \lVert G \rVert_1$ (@prop:lsp-young-convolution). Vậy chuỗi hội tụ trong $L^1(\mathbb{R})$ (@thm:lsp-riesz-fischer), và $E = G + w * E$. Đối với các biến đổi, đẳng thức này nói rằng $(1 - \hat w) \hat E = \hat G$, trong đó $|\hat w| \le q < 1$.

Với $|\xi - \xi_0| \le r$ ta có $\hat V(\xi) = 1$, nên $1 - \hat w(\xi) = \hat k(\xi) / \hat k(\xi_0)$, và $\hat k(\xi) \hat E(\xi) = \hat k(\xi_0) \hat G(\xi)$. Với $|\xi - \xi_0| > r$ ta có $\hat G(\xi) = 0$, nên $\hat E(\xi) = 0$, và cùng đẳng thức đó vẫn đúng. Đặt $u = E / \hat k(\xi_0)$. Khi đó $k * u$ và $G$ có cùng một biến đổi, nên $k * u = G$ theo @cor:ftr-injective.

*Bước 2.* Nếu $A = 0$ thì $\hat g$ liên tục và bằng 0, có thể trừ một điểm. Vậy $\hat g = 0$ và $g = 0$, và ta lấy $J = 1$, $u_1 = 0$. Cho $A > 0$. Với mỗi $c \in [-A, A]$, chọn $k_c \in \mathcal{K}$ thỏa mãn $\hat k_c(c) \ne 0$, và gọi $r_c$ là số $r$ của bước 1 ứng với $k_c$ và $\xi_0 = c$. Các khoảng mở có tâm $c$ và nửa độ dài $\frac12 r_c$ phủ tập compact $[-A, A]$. Vậy hữu hạn khoảng trong số đó, với các tâm $c_1, \dots, c_J$, đã phủ được tập này. Chọn một số nguyên $N \ge 1$ sao cho $\eta = \frac AN$ không vượt quá $\frac12 r_{c_j}$ với mỗi $j$.

Với $m = -N, \dots, N$, đặt $G_m = \big( e^{2\pi i x m \eta} F_\eta \big) * g$. Biến đổi của hàm này là
$$ \hat G_m(\xi) = \max \Big( 0, 1 - \frac{|\xi - m \eta|}{\eta} \Big) \, \hat g(\xi) . $$ {#eq:taub-pieces}
Với $|\xi| \le A$, điểm $\xi$ nằm giữa hai điểm kề nhau $m\eta$ và $(m + 1)\eta$. Hai tam giác ứng với hai điểm đó có tổng bằng 1, và mọi tam giác khác bằng 0 tại $\xi$ (@fig:taub-division). Vậy $\sum_m \hat G_m = \hat g$, và $\sum_m G_m = g$ theo @cor:ftr-injective.

Mỗi điểm $m \eta$ thuộc một trong các khoảng đã chọn, nên $|m \eta - c_j| < \frac12 r_{c_j}$ với một chỉ số $j = j(m)$ nào đó. Khi đó $\hat G_m$ bằng 0 ở ngoài $[c_j - r_{c_j}, c_j + r_{c_j}]$, vì $\eta \le \frac12 r_{c_j}$. Theo bước 1, $G_m = k_{c_j} * v_m$ với $v_m \in L^1(\mathbb{R})$. Ta cộng theo $m$ và gom các số hạng có cùng $j$. Như vậy ta được khẳng định với $k_j = k_{c_j}$ và $u_j = \sum_{j(m) = j} v_m$.
:::

::: figure fig:taub-division {fig=n23-taub-division width=0.85}
Phép chia đối với $\hat k(\xi) = \frac{2}{1 + 4\pi^2 \xi^2}$ (nét đậm) và một biến đổi $\hat g$ (nét mảnh) bằng 0 ở ngoài $[-A, A]$ với $A = \frac12$. Các tam giác ở phía dưới có tâm $m\eta$ với $\eta = \frac A4$, và tổng của chúng bằng 1 trên $[-A, A]$. Mỗi tích của $\hat g$ với một tam giác được chia riêng cho $\hat k$.
:::

Đây là **bổ đề chia của Wiener** (division lemma). Bổ đề này có liên hệ với [[wiener-lemma|bổ đề Wiener]] của N7, và chuỗi hình học là cùng một ý tưởng. Bổ đề Wiener nói về đường tròn. Bổ đề ấy nói rằng $1/f$ có chuỗi Fourier hội tụ tuyệt đối nếu $f$ có chuỗi như vậy và $f$ không có không điểm, nên ta chia được ở mọi nơi cùng một lúc. Trên đường thẳng, ta không thể làm như vậy. Biến đổi $\hat k$ tiến tới 0 tại vô cùng theo @thm:ftr-riemann-lebesgue, nên $1/\hat k$ không bị chặn. Không gian $L^1(\mathbb{R})$ không có phần tử đơn vị đối với tích chập, và hằng số 1 không phải là một biến đổi. Vì vậy bổ đề đòi hỏi $\hat g$ bằng 0 ở ngoài một đoạn compact.

::: example ex:taub-exponential (Chia cho biến đổi của $e^{-|x|}$)
Đặt $k(x) = e^{-|x|}$. Biến đổi $\hat k(\xi) = \frac{2}{1 + 4 \pi^2 \xi^2}$ của hàm này không có không điểm (@ex:ftr-four). Chia cho $\hat k$ là nhân với $\frac12 (1 + 4 \pi^2 \xi^2)$, và đây là một toán tử vi phân. Nếu $g$ có hai đạo hàm liên tục và $g, g', g''$ khả tích thì $g = k * u$ với
$$ u = \tfrac12 (g - g'') . $$
Vậy ở đây $\hat g$ không nhất thiết có giá compact. Nhưng ta vẫn cần một điều kiện nào đó. Với $g(x) = e^{-2|x|}$ ta có $\hat g(\xi) = \frac{1}{1 + \pi^2 \xi^2}$ và
$$ \frac{\hat g(\xi)}{\hat k(\xi)} = \frac{1 + 4 \pi^2 \xi^2}{2 (1 + \pi^2 \xi^2)} = 2 - \frac{3}{2 (1 + \pi^2 \xi^2)} \to 2 \qquad (|\xi| \to \infty) . $$
Không có $u \in L^1(\mathbb{R})$ nào nhận hàm này làm biến đổi, theo @thm:ftr-riemann-lebesgue. Sau khi làm trơn thì phép chia thực hiện được: $F_\lambda * g = k * u_\lambda$ với $u_\lambda = 2 F_\lambda - \frac32 F_\lambda * g$. Khi $\lambda \to \infty$, ta có $F_\lambda * g \to g$ trong $L^1(\mathbb{R})$, còn $u_\lambda$ không hội tụ trong $L^1(\mathbb{R})$.
:::

::: check chk:taub-division
1. Số $\hat V_r \big( \frac{3r}{2} \big)$ bằng bao nhiêu?
2. Cho $k$ là hàm chỉ thị của $[0, 1]$. Với những $A$ nào thì ta dùng được phần 1 của @lem:taub-division?
3. Bước 1 của chứng minh dùng điều kiện $\hat G = 0$ ở ngoài $[\xi_0 - r, \xi_0 + r]$ ở chỗ nào?
:::
