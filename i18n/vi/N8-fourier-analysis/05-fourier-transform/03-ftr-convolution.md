---
title: "Tích chập, đạo hàm và sự giảm"
source: content/N8-fourier-analysis/05-fourier-transform/03-ftr-convolution.md
source_hash: "47a3b628"
translator: agent
reviewed_by: ""
---

Với $f, g \in L^1(\mathbb{R}^n)$, tích chập $(f * g)(x) = \int_{\mathbb{R}^n} f(x - y) \, g(y) \, dy$ hội tụ tuyệt đối với hầu hết mọi $x$, và $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$ (@def:fub-convolution, @prop:fub-convolution-l1). Trên đường tròn, tích chập trở thành tích của các hệ số (@thm:fser-convolution). Trên $\mathbb{R}^n$, chứng minh cũng là phép đổi thứ tự tích phân đó, và không có thừa số nào xuất hiện.

::: theorem thm:ftr-convolution (Định lý tích chập)
Cho $f, g \in L^1(\mathbb{R}^n)$. Khi đó $\widehat{f * g}(\xi) = \hat f(\xi) \, \hat g(\xi)$ với mọi $\xi \in \mathbb{R}^n$.
:::

::: proof
Hàm $(x, y) \mapsto f(x - y) g(y) e^{-2\pi i x \cdot \xi}$ khả tích trên $\mathbb{R}^n \times \mathbb{R}^n$, vì theo định lý Tonelli (@thm:fub-tonelli), tích phân của môđun của nó bằng $\lVert f \rVert_1 \lVert g \rVert_1$. Theo @thm:fub-fubini, ta có thể lấy tích phân theo $x$ trước. Viết $e^{-2\pi i x \cdot \xi} = e^{-2\pi i (x - y) \cdot \xi} e^{-2\pi i y \cdot \xi}$ và thế $x = z + y$,
$$ \widehat{f * g}(\xi) = \int_{\mathbb{R}^n} g(y) \, e^{-2\pi i y \cdot \xi} \Big( \int_{\mathbb{R}^n} f(z) \, e^{-2\pi i z \cdot \xi} \, dz \Big) dy = \hat f(\xi) \, \hat g(\xi) . $$
:::

::: lean thm:ftr-convolution
:::

Tích chập không có phần tử đơn vị trong $L^1(\mathbb{R}^n)$. Nếu $f * u = f$ với mọi $f$ thì $\hat f \hat u = \hat f$, và với $f(x) = e^{-\pi |x|^2}$, có biến đổi không có không điểm nào, điều này buộc $\hat u = 1$. Điều đó mâu thuẫn với @thm:ftr-riemann-lebesgue. Mục 5.6 thay phần tử đơn vị bằng một họ các hàm Gauss, như Chương 2 đã thay nó bằng các nhân tốt.

Phép lấy đạo hàm theo $x$ trở thành phép nhân với $2\pi i \xi_j$, và phép nhân với $x_j$ trở thành phép lấy đạo hàm theo $\xi$. Ta viết $\partial_j$ cho $\frac{\partial}{\partial x_j}$.

::: proposition prop:ftr-derivative (Đạo hàm và mômen) {lean="none: thư viện này chỉ có kết quả cho một biến, chưa có cho mọi số chiều"}
Cho $f \in L^1(\mathbb{R}^n)$ và $1 \le j \le n$.

1. Nếu $f$ thuộc lớp $C^1$ và $\partial_j f \in L^1(\mathbb{R}^n)$ thì $\widehat{\partial_j f}(\xi) = 2\pi i \xi_j \, \hat f(\xi)$.
2. Nếu $x_j f \in L^1(\mathbb{R}^n)$ thì $\hat f$ có đạo hàm riêng liên tục theo $\xi_j$, và $\frac{\partial \hat f}{\partial \xi_j}(\xi) = \widehat{g}(\xi)$ với $g(x) = -2\pi i x_j f(x)$.
:::

::: proof
Phần 1. Lấy $j = 1$, và viết $x = (t, x')$ với $t \in \mathbb{R}$. Theo @thm:fub-fubini, với hầu hết mọi $x'$, cả $f(\cdot, x')$ lẫn $\partial_1 f(\cdot, x')$ đều khả tích trên $\mathbb{R}$. Với $x'$ như vậy, $f(t, x') = f(0, x') + \int_0^t \partial_1 f(s, x') \, ds$ có giới hạn khi $t \to \pm \infty$, và các giới hạn này bằng $0$ vì $f(\cdot, x')$ khả tích. Tích phân từng phần trên $[-R, R]$, với $R \to \infty$, cho
$$ \int_{\mathbb{R}} \partial_1 f(t, x') \, e^{-2\pi i t \xi_1} \, dt = 2\pi i \xi_1 \int_{\mathbb{R}} f(t, x') \, e^{-2\pi i t \xi_1} \, dt . $$
Nhân với $e^{-2\pi i x' \cdot \xi'}$ và lấy tích phân theo $x'$.

Phần 2. Đạo hàm của $f(x) e^{-2\pi i x \cdot \xi}$ theo $\xi_j$ là $-2\pi i x_j f(x) e^{-2\pi i x \cdot \xi}$, có môđun $2\pi |x_j f(x)|$, một hàm trội khả tích không phụ thuộc vào $\xi$. Theo @thm:mct-parameter-derivative, ta có thể lấy đạo hàm dưới dấu tích phân. Đạo hàm là $\hat g$, và nó liên tục theo @thm:ftr-riemann-lebesgue.
:::

Lặp lại hai phần này cho các quy tắc với đa chỉ số. Với $\alpha = (\alpha_1, \dots, \alpha_n)$, viết $x^\alpha = x_1^{\alpha_1} \cdots x_n^{\alpha_n}$, $\partial^\alpha = \partial_1^{\alpha_1} \cdots \partial_n^{\alpha_n}$ và $|\alpha| = \alpha_1 + \dots + \alpha_n$. Nếu $f$ thuộc lớp $C^k$ và $\partial^\alpha f \in L^1$ với $|\alpha| \le k$ thì
$$ \widehat{\partial^\alpha f}(\xi) = (2\pi i \xi)^\alpha \hat f(\xi) , \qquad |\xi^\alpha| \, |\hat f(\xi)| \le (2\pi)^{-|\alpha|} \lVert \partial^\alpha f \rVert_1 . $$ {#eq:ftr-decay}
Lấy tổng theo $\alpha = 0$ và các $\alpha$ với $|\alpha| = k$ cho $|\hat f(\xi)| \le C (1 + |\xi|)^{-k}$. Áp dụng cho $\partial^\alpha f$, @thm:ftr-riemann-lebesgue làm mạnh điều này thành $|\xi|^k \hat f(\xi) \to 0$. Nếu $x^\alpha f \in L^1$ với $|\alpha| \le k$ thì $\hat f$ thuộc lớp $C^k$. Đây là cuốn từ điển của Mục 1.4 (@prop:fser-decay): độ trơn của $f$ cho sự giảm của $\hat f$, và sự giảm của $f$ cho độ trơn của $\hat f$.

Các cặp ở Mục 5.1 cho thấy cả hai chiều. Hàm $e^{-|x|}$ không khả vi tại $0$, nhưng nó là tích phân của hàm khả tích $-\operatorname{sign}(x) e^{-|x|}$. Phần 1 đúng cho những hàm như vậy, cũng nhờ phép tích phân từng phần đó, nên $|\xi \hat f(\xi)|$ bị chặn. Biến đổi của nó giảm cỡ $\xi^{-2}$, hơn cận này một lũy thừa. Lý do là đạo hàm nhảy một lượng $-2$ tại $0$, và một bước nhảy tốn thừa số $\frac{1}{\xi}$, như với hàm chỉ thị. @fig:ftr-smoothness so sánh nó với hàm Gauss trên thang lôgarit. Hàm Gauss có mọi đạo hàm khả tích, và biến đổi của nó giảm nhanh hơn mọi lũy thừa. Theo chiều ngược lại, $e^{-|x|}$ giảm nhanh nên biến đổi của nó trơn. Biến đổi $\frac{\sin \pi \xi}{\pi \xi}$ của hàm chỉ thị thậm chí còn giải tích, vì hàm chỉ thị có giá compact.

::: figure fig:ftr-smoothness {fig=n8-ftr-smoothness width=0.95}
(a) $e^{-|x|}$, có góc tại $0$, và $e^{-\pi x^2}$, trơn. (b) Các biến đổi $\frac{2}{1 + 4\pi^2 \xi^2}$ (nét liền) và $e^{-\pi \xi^2}$ (nét đứt) của chúng trên $[0, 3]$, theo thang lôgarit. Tại $\xi = 3$, hàm thứ nhất bằng $0.0056$, cỡ $\xi^{-2}$, còn hàm thứ hai bằng $5.3 \cdot 10^{-13}$, nằm dưới khung hình.
:::

Cùng với @thm:ftr-convolution, các quy tắc này biến phương trình vi phân hệ số hằng thành đại số. Chẳng hạn, $u - u'' = f$ trên $\mathbb{R}$ trở thành $(1 + 4\pi^2 \xi^2) \hat u = \hat f$, nên $\hat u = \frac12 \cdot \frac{2}{1 + 4\pi^2 \xi^2} \hat f$. Theo phần 2 của @ex:ftr-four, đây là biến đổi của $\frac12 e^{-|x|} * f$. Khi Mục 5.6 đã chứng tỏ rằng phép biến đổi là đơn ánh, $u = \frac12 e^{-|x|} * f$ là, với $f$ liên tục và khả tích, nghiệm duy nhất thuộc lớp $C^2$ có $u$, $u'$ và $u''$ khả tích. Chương 8 tìm được chính nhân này trong $\mathbb{R}^3$, dưới dạng $\frac{e^{-|x|}}{4\pi |x|}$.

::: check chk:ftr-convolution
1. Tính $\mathbf{1}_{[-1/2, 1/2]} * \mathbf{1}_{[-1/2, 1/2]}$, và tìm biến đổi của nó theo @thm:ftr-convolution.
2. Dùng phần 2 của @prop:ftr-derivative để tính $\int x^2 e^{-|x|} \, dx$ từ đạo hàm cấp hai của $\frac{2}{1 + 4\pi^2 \xi^2}$ tại $0$.
3. Vì sao @eq:ftr-decay không áp dụng được cho $\mathbf{1}_{[-1/2, 1/2]}$ với $k = 1$?
:::
