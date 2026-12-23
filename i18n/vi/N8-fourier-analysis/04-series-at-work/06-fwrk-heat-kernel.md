---
title: "Nhân nhiệt trên đường tròn"
source: content/N8-fourier-analysis/04-series-at-work/06-fwrk-heat-kernel.md
source_hash: "ed7d1412"
translator: agent
reviewed_by: ""
---

Nghiệm @eq:fwrk-heat-series nhân các hệ số của $f$ với $e^{-n^2 t}$. Theo phần 2 của @thm:fser-convolution, nhân các hệ số chính là tích chập các hàm. Vậy $u(\cdot, t)$ hẳn là tích chập của $f$ với hàm có các hệ số $e^{-n^2 t}$.

## Nhân

::: definition def:fwrk-heat-kernel (Nhân nhiệt trên đường tròn)
Với $t > 0$, ta gọi hàm sau là **nhân nhiệt trên đường tròn**:
$$ H_t(\theta) = \sum_{n \in \mathbb{Z}} e^{-n^2 t} e^{in\theta} = 1 + 2 \sum_{n=1}^{\infty} e^{-n^2 t} \cos n\theta . $$ {#eq:fwrk-heat-kernel}
:::

::: lean def:fwrk-heat-kernel
:::

Chuỗi hội tụ đều, với các cận $e^{-n^2 t}$, nên $H_t$ liên tục, thực và chẵn. Tích phân từng số hạng cho $\hat H_t(n) = e^{-n^2 t}$. Với $f \in L^1(\mathbb{T})$, sự hội tụ đều cũng cho phép ta tích phân từng số hạng trong
$$ (H_t * f)(\theta) = \frac{1}{2\pi} \int_{-\pi}^{\pi} H_t(\theta - \varphi) f(\varphi) \, d\varphi = \sum_{n} e^{-n^2 t} e^{in\theta} \, \frac{1}{2\pi} \int_{-\pi}^{\pi} f(\varphi) e^{-in\varphi} \, d\varphi . $$
Vậy $H_t * f$ là chuỗi @eq:fwrk-heat-series. Nói nôm na, $H_t(\theta)$ là nhiệt độ xuất phát từ một đơn vị nhiệt tập trung tại $\theta = 0$. @fig:fwrk-heat-kernel vẽ nó.

::: figure fig:fwrk-heat-kernel {fig=n8-fwrk-heat-kernel panels=1 width=0.8}
Nhân nhiệt trên đường tròn $H_t$ trên $[-\pi, \pi]$ với $t = 0.01$, $0.1$ và $1$. Các đỉnh $H_t(0)$ là $17.72454$, $5.60499$ và $1.77264$, và các giá trị tại $\theta = \pi$ là $0.00000$, $0.00000$ và $0.30063$. Mỗi đường cong có trung bình $1$ trên đường tròn.
:::

Đỉnh $H_1(0) = \sum_n e^{-n^2} = 1.7726372$ gần với $\sqrt\pi = 1.7724539$, và $H_{0.01}(0)$ và $H_{0.1}(0)$ khớp với $\sqrt{\pi/t}$ đến mọi chữ số được hiển thị. Chương 7 chứng minh, bằng công thức tổng Poisson, rằng $\sum_n e^{-n^2 t} = \sqrt{\pi/t} \sum_k e^{-\pi^2 k^2/t}$. Tại $t = 1$, các số hạng $k = \pm 1$ thêm một lượng tương đối $2 e^{-\pi^2} = 0.00010$.

## Một nhân tốt

::: proposition prop:fwrk-heat-kernel-good (Nhân nhiệt trên đường tròn là một nhân tốt) {lean="none: Mathlib has no heat kernel on the circle and no good kernels"}
Họ $(H_t)_{t > 0}$ là một họ các nhân tốt khi $t \to 0$, theo nghĩa của @def:fejr-good-kernel với $t \to 0$ thay cho $n \to \infty$. Cụ thể hơn, với mọi $t > 0$:

1. $\frac{1}{2\pi} \int_{-\pi}^{\pi} H_t = 1$;
2. $H_t \ge 0$, do đó $\frac{1}{2\pi} \int_{-\pi}^{\pi} |H_t| = 1$;
3. với $0 < \delta < \pi$, $\int_{\delta \le |\theta| \le \pi} H_t(\theta) \, d\theta \le \frac{2\pi (1 - e^{-t})}{1 - \cos\delta}$, và đại lượng này tiến về $0$ khi $t \to 0$.
:::

::: proof
Phần 1 chính là $\hat H_t(0) = 1$.

Phần 2. Với $N \ge 0$, nhân Fejér $F_N$ là một đa thức lượng giác với $F_N \ge 0$, theo @prop:fejr-fejer-formula. Các hệ số của nó khả tổng, vì chỉ có hữu hạn hệ số khác không. Theo phần 3 của @thm:fwrk-heat, nhiệt độ $H_t * F_N$ xuất phát từ $F_N$ lớn hơn hoặc bằng $\min F_N \ge 0$. Ngoài ra $H_t * F_N = F_N * H_t$, và $F_N * H_t \to H_t$ đều khi $N \to \infty$ theo @thm:fejr-fejer, vì $H_t$ liên tục. Vậy $H_t \ge 0$, và khi đó $|H_t| = H_t$ có trung bình $1$ theo phần 1.

Phần 3. Vì $1 - \cos\theta = 1 - \frac12 (e^{i\theta} + e^{-i\theta})$, các hệ số cho
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} H_t(\theta) (1 - \cos\theta) \, d\theta = \hat H_t(0) - \frac12 \big( \hat H_t(1) + \hat H_t(-1) \big) = 1 - e^{-t} . $$
Trên $\delta \le |\theta| \le \pi$ ta có $1 - \cos\theta \ge 1 - \cos\delta$, và hàm dưới dấu tích phân lớn hơn hoặc bằng $0$ ở mọi nơi theo phần 2. Vậy $(1 - \cos\delta) \frac{1}{2\pi} \int_{\delta \le |\theta| \le \pi} H_t \le 1 - e^{-t}$.
:::

Nhân này tập trung: với $\delta = \frac12$ và $t = 0.01$, cận của phần 3 là $0.51$, so với tổng $2\pi$.

## Mọi nhiệt độ ban đầu liên tục

Nhờ nhân này, @thm:fwrk-heat mở rộng cho mọi $f$ liên tục. Đặt $u(\cdot, t) = H_t * f$ với $t > 0$ và $u(\cdot, 0) = f$.

1. Phần 1 của @thm:fwrk-heat vẫn đúng, như với sóng vuông.
2. $u(\cdot, t) \to f$ đều, theo phần 2 của @thm:fejr-good-kernel.
3. Với $f$ thực, $\min f \le u \le \max f$, vì $H_t \ge 0$ có trung bình $1$.
4. Chứng minh phần 4 của @thm:fwrk-heat chỉ dùng tính liên tục của $f$, nên $u$ là nghiệm duy nhất.

Với $f$ khả tích bị chặn, nhiệt độ tiến về $f(\theta)$ tại mỗi điểm liên tục, theo phần 1 của @thm:fejr-good-kernel. Tại một bước nhảy, nó tiến về trung bình của hai giới hạn một phía, theo phần 4, vì $H_t$ chẵn. Vậy các đường cong của @fig:fwrk-heat đi qua $0$ tại các bước nhảy của $w$.

## Định lý Weierstrass bằng nhiệt

Trong @exr:sw-heat, N3 đã theo chứng minh của chính Weierstrass cho định lý xấp xỉ của ông, trong đó một hàm được làm trơn bằng nhân $e^{-x^2/s}$ trên đường thẳng. Cùng ý tưởng đó trên đường tròn chứng minh dạng lượng giác. Cho $f$ liên tục trên $\mathbb{T}$ và $\varepsilon > 0$. Chọn $t$ sao cho $|H_t * f - f| < \varepsilon$ ở mọi nơi. Các hệ số $e^{-n^2 t} \hat f(n)$ của $H_t * f$ khả tổng, nên theo @thm:fser-absolute-convergence các tổng riêng của nó hội tụ đều về nó. Một tổng riêng $P$ với $|P - H_t * f| < \varepsilon$ là một đa thức lượng giác với $|P - f| < 2\varepsilon$.

::: check chk:fwrk-heat-kernel
1. Tính $\hat H_t(n)$ và dùng nó để chứng minh $H_s * H_t = H_{s + t}$ với $s, t > 0$.
2. Vì sao phần 3 của @prop:fwrk-heat-kernel-good cần $H_t \ge 0$?
3. Tìm $H_t * f$ với $f(\theta) = \cos 2\theta$.
:::
