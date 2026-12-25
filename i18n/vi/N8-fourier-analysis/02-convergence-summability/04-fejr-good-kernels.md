---
title: "Nhân tốt"
source: content/N8-fourier-analysis/02-convergence-summability/04-fejr-good-kernels.md
source_hash: "4564e238"
translator: agent
reviewed_by: ""
---

Ba tính chất làm cho các tích chập với $f$ hội tụ về $f$.

::: definition def:fejr-good-kernel (Đơn vị xấp xỉ)
Một dãy $(K_n)_{n \ge 0}$ các hàm khả tích trên đường tròn là một **đơn vị xấp xỉ**, hay một dãy **nhân tốt**, nếu

1. $\frac{1}{2\pi} \int_{-\pi}^{\pi} K_n(t) \, dt = 1$ với mọi $n$;
2. có một số $A$ với $\frac{1}{2\pi} \int_{-\pi}^{\pi} |K_n(t)| \, dt \le A$ với mọi $n$;
3. với mọi $\delta \in (0, \pi)$, $\int_{\delta \le |t| \le \pi} |K_n(t)| \, dt \to 0$ khi $n \to \infty$.

Các từ này cũng áp dụng cho một họ $(K_r)_{0 \le r < 1}$, với $r \to 1$ thay cho $n \to \infty$.
:::

::: lean def:fejr-good-kernel
:::

Nếu mọi $K_n \ge 0$ thì tính chất 2 suy ra từ tính chất 1 với $A = 1$.

N5, Mục 8.3 đã gặp một họ như vậy, các nhân Poisson $P_r$ (@prop:harm-kernel-properties), và Mục 8.4 đã hứa rằng mô hình này quay lại với chuỗi Fourier. N6 đã chứng minh nó trên $\mathbb{R}^n$ cho các phép co giãn (@prop:ldiff-approximate-identity). Định lý tiếp theo là dạng của nó trên đường tròn.

Với một hàm $f$ trên đường tròn và một số thực $t$, viết $\tau_t f(\theta) = f(\theta - t)$, và $\lVert g \rVert_p = \big( \frac{1}{2\pi} \int_{-\pi}^{\pi} |g|^p \big)^{1/p}$.

::: theorem thm:fejr-good-kernel (Tích chập với nhân tốt) {lean="none: Mathlib has no good kernels on the circle and no convolution on the circle"}
Cho $(K_n)$ là các nhân tốt, với cận $A$ của tính chất 2.

1. Nếu $f$ bị chặn và khả tích, và liên tục tại $\theta$, thì $K_n * f(\theta) \to f(\theta)$.
2. Nếu $f$ liên tục trên đường tròn thì $K_n * f \to f$ đều.
3. Nếu $1 \le p < \infty$ và $f \in L^p(\mathbb{T})$ thì $\lVert K_n * f - f \rVert_p \to 0$.
4. Nếu mọi $K_n$ là hàm chẵn, và $f$ bị chặn, khả tích và có các giới hạn một phía tại $\theta$, thì $K_n * f(\theta) \to \frac12 \big( f(\theta+) + f(\theta-) \big)$.
:::

::: proof
Theo tính chất 1, $f(\theta) = \frac{1}{2\pi} \int K_n(t) f(\theta) \, dt$, nên
$$ K_n * f(\theta) - f(\theta) = \frac{1}{2\pi} \int_{-\pi}^{\pi} K_n(t) \big( f(\theta - t) - f(\theta) \big) \, dt . $$ {#eq:fejr-good-difference}

Phần 1. Cho $\varepsilon > 0$, và chọn $\delta \in (0, \pi)$ sao cho $|f(\theta - t) - f(\theta)| < \varepsilon$ với $|t| < \delta$. Tách @eq:fejr-good-difference tại $|t| = \delta$. Phần bên trong không vượt quá $\varepsilon A$ theo tính chất 2, và phần bên ngoài không vượt quá $\frac{2 \lVert f \rVert_\infty}{2\pi} \int_{\delta \le |t| \le \pi} |K_n|$, đại lượng dần tới $0$ theo tính chất 3. Vậy $\limsup_n |K_n * f(\theta) - f(\theta)| \le \varepsilon A$ với mọi $\varepsilon > 0$.

Phần 2. Một hàm $f$ liên tục trên đường tròn thì liên tục đều, nên một $\delta$ dùng được cho mọi $\theta$ trong phần 1, và cận không phụ thuộc vào $\theta$.

Phần 3. Đặt $\omega(t) = \lVert \tau_t f - f \rVert_p^p$. Với $F$ là tích của hàm tuần hoàn $f$ với hàm chỉ tiêu của $[-2\pi, 2\pi]$, ta có $\omega(t) \le \frac{1}{2\pi} \int_{\mathbb{R}} |F(x - t) - F(x)|^p \, dx$ với $|t| \le \pi$, nên $\omega(t) \to 0$ khi $t \to 0$ theo @prop:lsp-translation. Ngoài ra $\omega(t) \le 2^p \lVert f \rVert_p^p$.

Với $p > 1$, gọi $q$ là số mũ liên hợp và viết $|K_n| = |K_n|^{1/p} |K_n|^{1/q}$. Bất đẳng thức Hölder áp dụng vào @eq:fejr-good-difference cho, với mỗi $\theta$,
$$ |K_n * f(\theta) - f(\theta)|^p \le A^{p-1} \, \frac{1}{2\pi} \int_{-\pi}^{\pi} |K_n(t)| \, |f(\theta - t) - f(\theta)|^p \, dt , $$
và điều này cũng đúng với $p = 1$. Lấy trung bình theo $\theta$ và đổi thứ tự các tích phân theo định lý Tonelli:
$$ \lVert K_n * f - f \rVert_p^p \le A^{p-1} \, \frac{1}{2\pi} \int_{-\pi}^{\pi} |K_n(t)| \, \omega(t) \, dt . $$
Tách tại $|t| = \delta$ như trong phần 1, với $\omega < \varepsilon$ khi $|t| < \delta$ và $\omega$ bị chặn; giới hạn trên không vượt quá $A^p \varepsilon$.

Phần 4. Vì $K_n$ là hàm chẵn, $\frac{1}{2\pi} \int_0^\pi K_n = \frac12$, và phép gập của @eq:fejr-symmetric cho
$$ K_n * f(\theta) - c = \frac{1}{2\pi} \int_0^\pi K_n(t) \varphi(t) \, dt , \qquad c = \tfrac12 \big( f(\theta+) + f(\theta-) \big) , $$
với $\varphi(t) = f(\theta + t) + f(\theta - t) - 2c$. Bây giờ $\varphi(t) \to 0$ khi $t \to 0+$ và $|\varphi| \le 4 \lVert f \rVert_\infty$, và lập luận của phần 1 áp dụng được.
:::

Trên đường tròn, $\cos^2 \frac{t}{2}$ đóng vai trò của $1 - t^2$ trong các nhân Landau (@eq:sw-landau, @fig:fejr-good-kernel).

::: example ex:fejr-landau-kernel (Các nhân Landau trên đường tròn)
Đặt $V_n(t) = \kappa_n \cos^{2n} \frac{t}{2}$, với $\kappa_n > 0$ được chọn sao cho $V_n$ có trung bình $1$. Trong tích phân tính trung bình, đặt $s = \sin \frac{t}{2}$. Khi đó $dt = 2 \, ds / \sqrt{1 - s^2} \ge 2 \, ds$, nên với $c_n$ lấy từ @eq:sw-landau,
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} \cos^{2n} \frac{t}{2} \, dt \ge \frac{1}{2\pi} \int_{-1}^{1} (1 - s^2)^n \, 2 \, ds = \frac{1}{\pi c_n} > \frac{1}{\pi \sqrt n} $$
theo phần 2 của @lem:sw-landau-kernel. Vậy $\kappa_n < \pi \sqrt n$. Các $V_n$ dương với trung bình $1$, và với $\delta \le |t| \le \pi$,
$$ V_n(t) \le \pi \sqrt n \, \cos^{2n} \frac{\delta}{2} \to 0 , $$
vì $\cos \frac{\delta}{2} < 1$. Vậy các $V_n$ là các nhân tốt. Vì $\cos^2 \frac{t}{2} = \frac{1}{4} (2 + e^{it} + e^{-it})$, $V_n$ và $V_n * f$ là các đa thức lượng giác bậc $n$, và phần 2 của @thm:fejr-good-kernel chứng minh lại @cor:sw-trigonometric một lần nữa.
:::

::: figure fig:fejr-good-kernel {fig=n8-fejr-good-kernel width=0.95}
(a) Các nhân Landau $V_5$, $V_{20}$ và $V_{80}$ trên đường tròn, với các đỉnh $\kappa_5 = 4.06$, $\kappa_{20} = 7.98$ và $\kappa_{80} = 15.88$; dải $|t| < 0.5$ được tô bóng. (b) Khối lượng $\frac{1}{2\pi} \int_{\delta \le |t| \le \pi} V_n$ bên ngoài dải, với $\delta = 0.5$ và $\delta = 0.25$ và $n \le 60$. Nó dần tới $0$ với mỗi $\delta$, chậm hơn với $\delta$ nhỏ hơn.
:::

::: check chk:fejr-good-kernels
1. Chứng minh rằng $K_n = (n + 1) \mathbf{1}_{[0, 2\pi/(n+1)]}$ là một dãy nhân tốt. $K_n * f$ có phải là một đa thức lượng giác không?
2. Vì sao tính chất 2 suy ra từ tính chất 1 khi $K_n \ge 0$?
3. Tính chất nào của nhân tốt không thỏa mãn với $K_n(t) = 1 + 2 \cos nt$?
:::
