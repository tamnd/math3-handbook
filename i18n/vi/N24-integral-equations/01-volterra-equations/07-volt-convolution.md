---
title: "Tích chập trên nửa đường thẳng"
source: content/N24-integral-equations/01-volterra-equations/07-volt-convolution.md
source_hash: "63cc2ecc"
translator: agent
reviewed_by: ""
---

Trong ví dụ mở đầu, nhân $f(t - s)$ chỉ phụ thuộc vào thời gian đã trôi qua. Bây giờ ta nghiên cứu các nhân $a(t - s)$ với mọi $t \ge 0$. Ta cũng bỏ giả thiết liên tục, vì nhiều mật độ có bước nhảy.

Gọi $L^1_{\mathrm{loc}}$ là tập các hàm đo được trên $(0, \infty)$ khả tích trên $(0, T)$ với mỗi $T > 0$. Hai hàm bằng nhau hầu khắp nơi được coi là một. Với $a, b \in L^1_{\mathrm{loc}}$, đặt
$$ (a * b)(t) = \int_0^t a(t - s) \, b(s) \, ds . $$ {#eq:volt-convolution}
Nếu ta mở rộng $a$ và $b$ bằng 0 với $t < 0$, thì đây là tích chập của N6. Với $t < T$, tích chập chỉ cần các giá trị trên $(0, T)$. Vậy @prop:fub-convolution-l1 cho thấy tích phân tồn tại với hầu khắp $t$ và $a * b \in L^1_{\mathrm{loc}}$. Tích này có tính giao hoán và kết hợp.

::: definition def:volt-laplace (Biến đổi Laplace) {lean="none: Mathlib không có biến đổi Laplace trên một nửa đường thẳng dưới dạng hàm của một số phức"}
Cho $c \in \mathbb{R}$, và cho $e^{-ct} a(t)$ khả tích trên $(0, \infty)$. *Biến đổi Laplace* của $a$ là
$$ \hat a(z) = \int_0^\infty e^{-zt} \, a(t) \, dt , \qquad \operatorname{Re} z \ge c . $$ {#eq:volt-laplace}
:::

Hai quy tắc là đủ cho ta. Nếu $e^{-ct} a$ và $e^{-ct} b$ khả tích, thì $e^{-ct} (a * b)$ cũng khả tích, vì $e^{-ct}(a * b) = (e^{-ct} a) * (e^{-ct} b)$, và
$$ \widehat{a * b}(z) = \hat a(z) \, \hat b(z) \qquad (\operatorname{Re} z \ge c) $$ {#eq:volt-laplace-product}
theo định lý Fubini. Nếu $\hat a = \hat b$ trên đường thẳng $\operatorname{Re} z = c$, thì $a = b$. Đó là @cor:ftr-injective, vì $\hat a(c + 2\pi i \xi)$ là biến đổi Fourier của $e^{-ct} a(t)$ tại $\xi$.

::: proposition prop:volt-convolution-resolvent (Nhân giải của một nhân tích chập) {lean="none: Mathlib không có phương trình Volterra"}
Cho $a \in L^1_{\mathrm{loc}}$.

1. Có đúng một $r \in L^1_{\mathrm{loc}}$ thỏa mãn $r = a + a * r$. Hàm đó là *nhân giải* của $a$.
2. Với mỗi $g \in L^1_{\mathrm{loc}}$, phương trình $u = g + a * u$ có đúng một nghiệm trong $L^1_{\mathrm{loc}}$, và nghiệm đó là $u = g + r * g$. Nếu $g$ liên tục trên $[0, \infty)$, thì $u$ cũng vậy.
3. Cho $c \in \mathbb{R}$ với $\int_0^\infty e^{-ct} |a(t)| \, dt < 1$. Khi đó $e^{-ct} r$ khả tích trên $(0, \infty)$, và
$$ \hat r(z) = \frac{\hat a(z)}{1 - \hat a(z)} \qquad (\operatorname{Re} z \ge c) . $$ {#eq:volt-resolvent-transform}
:::

::: proof
Cho $0 < T \le \infty$ và $c \in \mathbb{R}$, và giả sử $q = \int_0^T e^{-ct} |a(t)| \, dt < 1$. Gọi $X$ là không gian các hàm trên $(0, T)$ có chuẩn $\lVert u \rVert = \int_0^T e^{-ct} |u(t)| \, dt$ hữu hạn. Ánh xạ $u \mapsto e^{-ct} u$ đưa $X$ lên toàn bộ $L^1(0, T)$ và giữ nguyên chuẩn, nên $X$ là một không gian Banach. Theo @prop:fub-convolution-l1 cho các hàm $e^{-ct} a$ và $e^{-ct} u$, ánh xạ $Au = a * u$ thỏa mãn $\lVert Au \rVert \le q \lVert u \rVert$. Vậy chuỗi $\sum \lVert A^n \rVert$ hữu hạn, và theo @prop:cmap-neumann, $I - A$ là một song ánh của $X$.

*Phần 1 và phần 2.* Với $T < \infty$, không gian $X$ là $L^1(0, T)$ với một chuẩn tương đương. Khi $c \to \infty$, ta có $q \to 0$ theo định lý hội tụ bị trội, nên ta có thể chọn $c$ sao cho $q < 1$. Vậy với mỗi $T < \infty$ và mỗi $g \in L^1_{\mathrm{loc}}$, phương trình $u = g + a * u$ có đúng một nghiệm trong $L^1(0, T)$. Hạn chế lên $(0, T)$ của nghiệm ứng với $T' > T$ là nghiệm ứng với $T$. Vậy các nghiệm này ghép lại thành đúng một nghiệm trong $L^1_{\mathrm{loc}}$. Cách chọn $g = a$ cho $r$. Với $u = g + r * g$, ta có $a * u = a * g + (a * r) * g = a * g + (r - a) * g = r * g = u - g$.

Cho $g$ liên tục. Khi $t' \to t$, tích phân $(r * g)(t') = \int_0^\infty r(s) \, g(t' - s) \mathbf{1}_{\{s < t'\}} \, ds$ hội tụ tới $(r * g)(t)$ theo định lý hội tụ bị trội. Vậy $u$ liên tục.

*Phần 3.* Bây giờ lấy $T = \infty$. Phương trình $r = a + a * r$ có một nghiệm trong $X$, và theo phần 1, nghiệm này là nhân giải. Vậy $e^{-ct} r$ khả tích. Quy tắc @eq:volt-laplace-product cho $\hat r = \hat a + \hat a \hat r$ với $\operatorname{Re} z \ge c$. Với các $z$ này, $|\hat a(z)| \le q < 1$, nên ta có thể chia cho $1 - \hat a(z)$.
:::

Nếu $a$ liên tục trên $[0, \infty)$, thì $r(t - s)$ là nhân giải của $a(t - s)$ theo nghĩa của @thm:volt-resolvent. Các nhân lặp là $k_n(t, s) = a^{*n}(t - s)$, trong đó $a^{*n} = a * a * \cdots * a$ có $n$ thừa số.

::: example ex:volt-lamps-transform (Trở lại các bóng đèn)
Đặt $f(t) = t e^{-t}$. Khi đó $\hat f(z) = \frac{1}{(1 + z)^2}$ với $\operatorname{Re} z > -1$. Theo @eq:volt-lamps, hàm $h$ là nhân giải của $f$. Với $c > 0$, giả thiết của phần 3 được thỏa mãn, vì $\int_0^\infty e^{-ct} f = (1 + c)^{-2} < 1$. Vậy với $\operatorname{Re} z > 0$
$$ \hat h(z) = \frac{\hat f(z)}{1 - \hat f(z)} = \frac{1}{(1 + z)^2 - 1} = \frac{1}{z (z + 2)} = \frac12 \Big( \frac1z - \frac{1}{z + 2} \Big) . $$ {#eq:volt-lamps-transform}
Đây là biến đổi của $\frac12 (1 - e^{-2t})$, và biến đổi xác định hàm. Vậy $h(t) = \frac12 (1 - e^{-2t})$. Giới hạn $\frac12$ đến từ cực điểm tại $z = 0$.
:::

::: example ex:volt-exponential-kernel (Một hàm mũ)
Đặt $a(t) = \lambda e^{-t}$ với $\lambda \in \mathbb{C}$. Khi đó $\hat a(z) = \frac{\lambda}{1 + z}$ và $\hat r(z) = \frac{\lambda}{1 + z - \lambda}$, nên $r(t) = \lambda e^{(\lambda - 1) t}$. Với $\lambda = 2$, nhân giải là $2 e^t$, và hàm này tăng. Với $\lambda = -2$, nhân giải là $-2 e^{-3t}$, dù trong cả hai trường hợp $\int_0^\infty |a| = 2$. Vậy độ lớn của $a$ không quyết định $r$ có khả tích hay không. Không điểm của $1 - \hat a$ tại $z = \lambda - 1$ mới quyết định. Ở đây $\hat a$ được hiểu là công thức $\frac{\lambda}{1 + z}$, kể cả ở những chỗ mà tích phân không hội tụ.
:::

::: check chk:volt-convolution
1. Tính $1 * 1$ và $1 * 1 * 1$ trên $(0, \infty)$, và tìm nhân giải của $a = 1$ bằng biến đổi Laplace.
2. Đặt $a(t) = e^{t^2}$. Chỉ ra rằng không có $c$ nào thỏa mãn giả thiết của phần 3. Hàm $a$ có nhân giải không?
3. Cho $a \in L^1_{\mathrm{loc}}$ là hàm thực với $a \ge 0$. Chỉ ra rằng $r \ge a$.
:::
